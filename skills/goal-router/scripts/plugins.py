"""Manage private goal rules and a project-local Codex marketplace."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import shutil
import stat
import subprocess
import tempfile
import zipfile

from compatibility import Compatibility, read

HOME = Path.cwd() / ".mega-pack"
ROUTES = HOME / "routes.json"
PLUGINS = HOME / "plugins"
CATALOG = HOME / ".agents/plugins/marketplace.json"
MARKET = "mega-local-" + hashlib.sha256(str(HOME).encode()).hexdigest()[:10]


def plugin_name(value):
    if (not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", value)
            or value.lower() == "mega-pack-studio" or PureWindowsPath(value).is_reserved()):
        raise ValueError(f"Invalid or reserved plugin name: {value!r}")
    return value


def relative(value):
    if (not isinstance(value, str) or not value or "\\" in value or ":" in value
            or PurePosixPath(value).is_absolute() or ".." in PurePosixPath(value).parts
            or PureWindowsPath(value).is_reserved()):
        raise ValueError(f"Invalid package path: {value!r}")
    return Path(value)


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as out:
        json.dump(data, out, ensure_ascii=False, indent=2)
        out.write("\n")
    os.replace(out.name, path)


def unpack(source, stage):
    if source.is_dir():
        def ignore(folder, names):
            skipped = {".git", ".mega-pack", "__pycache__", "node_modules"}
            for name in set(names) - skipped:
                path = Path(folder) / name
                if path.is_symlink() or not (path.is_dir() or path.is_file()):
                    raise ValueError(f"Unsupported file: {path}")
            return skipped
        shutil.copytree(source, stage, ignore=ignore)
    else:
        with zipfile.ZipFile(source) as archive:
            items = archive.infolist()
            if len(items) > 5000 or sum(i.file_size for i in items) > 512 * 1024**2:
                raise ValueError("ZIP exceeds 5,000 entries or 512 MiB extracted")
            for item in items:
                path = relative(item.filename)
                mode = item.external_attr >> 16
                if stat.S_IFMT(mode) not in (0, stat.S_IFREG, stat.S_IFDIR):
                    raise ValueError(f"Unsupported ZIP entry: {path}")
                if item.is_dir():
                    continue
                target = stage / path
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(item) as src, target.open("xb") as dest:
                    shutil.copyfileobj(src, dest)
                if mode & 0o111:
                    target.chmod(0o755)
    roots = [p.parent.parent for p in stage.rglob(".codex-plugin/plugin.json")]
    if len(roots) != 1:
        raise ValueError("Choose a single plugin containing .codex-plugin/plugin.json")
    return roots[0]


def check(candidate=None, standalone=None):
    audit = Compatibility()
    audit.plugin(Path(__file__).resolve().parents[3], "mega-pack-studio")
    for path in sorted(PLUGINS.glob("*")):
        name = plugin_name(path.name)
        if path.is_symlink() or read(path/".codex-plugin/plugin.json").get("name") != name:
            raise ValueError(f"Staged plugin name mismatch: {path}")
        audit.plugin(path, name)
    name = None
    if candidate:
        name = plugin_name(read(candidate/".codex-plugin/plugin.json").get("name"))
        audit.plugin(candidate, name)
    if standalone:
        audit.skill(standalone, "standalone")
    audit.report()
    return name


def preview(source):
    if not source:
        return check()
    if source.is_symlink():
        raise ValueError("Select the original file or folder")
    if source.name == "SKILL.md":
        return check(standalone=source)
    if (source/"SKILL.md").is_file() and not (source/".codex-plugin/plugin.json").exists():
        return check(standalone=source/"SKILL.md")
    if source.is_dir():
        if source.resolve() == Path(__file__).resolve().parents[3] or source.resolve().parent == PLUGINS.resolve():
            return check()
        return check(source)
    with tempfile.TemporaryDirectory() as temp:
        return check(unpack(source, Path(temp)/"bundle"))


def catalog():
    entries = []
    for path in sorted(PLUGINS.glob("*")):
        name = plugin_name(path.name)
        entries.append(dict(name=name, source=dict(source="local", path=f"./plugins/{name}"),
                            category="Productivity", policy=dict(installation="AVAILABLE", authentication="ON_USE")))
    return dict(name=MARKET, plugins=entries)


def add(source, routes):
    if source.is_symlink() or source.resolve() == HOME.resolve():
        raise ValueError("Choose the original plugin directory or ZIP outside the staging root")
    HOME.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=HOME) as temp:
        root = unpack(source, Path(temp) / "bundle")
        name = check(root)
        dest = PLUGINS / name
        if name in routes or dest.exists():
            raise ValueError("Already registered. Use link to change routing or install to enable a staged plugin.")
        dest.parent.mkdir(exist_ok=True)
        root.rename(dest)
        try:
            write(CATALOG, catalog())
        except Exception:
            dest.rename(root)
            raise
    print(f"Staged {name}. Review its files before running install {name}.")
    return name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("check").add_argument("source", nargs="?", type=Path)
    for action in ("add", "link", "install", "list", "unlink"):
        cmd = sub.add_parser(action)
        if action == "add":
            cmd.add_argument("source", type=Path)
        elif action != "list":
            cmd.add_argument("name")
        if action in ("add", "link"):
            cmd.add_argument("--when", required=True, help="Intended outcome in your language")
            cmd.add_argument("--exclude", default="", help="Cases the plugin must skip")
    args = parser.parse_args()
    for path in (HOME, PLUGINS, HOME/".agents", CATALOG.parent, ROUTES, CATALOG):
        if path.is_symlink():
            raise ValueError(f"Expected a local path: {path}")
    if args.action == "check":
        return preview(args.source)
    routes = read(ROUTES) if ROUTES.exists() else {}
    if args.action == "list":
        print(json.dumps(routes, ensure_ascii=False, indent=2))
        return
    if args.action in ("link", "add"):
        if not args.when.strip():
            raise ValueError("Describe the intended outcome")
        name = add(args.source, routes) if args.action == "add" else plugin_name(args.name)
        routes[name] = {"when": args.when.strip(), "exclude": args.exclude.strip()}
    elif args.action == "unlink":
        name = plugin_name(args.name)
        if name not in routes:
            raise ValueError(f"Unknown rule: {name}")
        del routes[name]
    else:
        name = plugin_name(args.name)
        root = PLUGINS / name
        check()
        if not root.is_dir():
            raise ValueError("Staged plugin name mismatch")
        write(CATALOG, catalog())
        subprocess.run(["codex", "plugin", "marketplace", "add", str(HOME)], check=True)
        subprocess.run(["codex", "plugin", "add", f"{name}@{MARKET}"], check=True)
        return
    write(ROUTES, routes)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, RuntimeError, zipfile.BadZipFile, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
