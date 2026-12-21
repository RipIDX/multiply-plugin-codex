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


def read(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return data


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


def validate(root):
    manifest = read(root / ".codex-plugin/plugin.json")
    name = plugin_name(manifest.get("name"))
    for field in ("skills", "mcpServers", "hooks", "apps", "agents"):
        value = manifest.get(field)
        for ref in value if isinstance(value, list) else [value]:
            if isinstance(ref, str) and not (root / relative(ref)).exists():
                raise ValueError(f"Missing {field} resource: {ref}")
    return name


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
        name = validate(root)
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
        if root.is_symlink() or validate(root) != name:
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
