"""Static checks only. Never load plugin code, run hooks or contact a service."""
import json
import re
from pathlib import Path, PureWindowsPath

try:
    import yaml
except ImportError:
    yaml = None


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc
    require(isinstance(data, dict), f"Expected a JSON object in {path}")
    return data


def resource(root, ref):
    require(isinstance(ref, str) and ref and "\\" not in ref and ":" not in ref
            and not PureWindowsPath(ref).is_reserved() and not Path(ref).is_absolute()
            and ".." not in Path(ref).parts, f"Invalid package path: {ref}")
    path = root / ref
    require(path.exists() and path.resolve().is_relative_to(root.resolve()),
            f"{root.name}: missing or external resource {ref}")
    return path


def skill_name(path):
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*\n(.*)$", text, re.S)
    require(match and match[2].strip(), f"{path}: expected YAML front matter and instructions")
    if yaml:
        try:
            meta = yaml.safe_load(match[1])
        except yaml.YAMLError as exc:
            raise ValueError(f"{path}: invalid YAML: {exc}") from exc
    else:
        # Basic scalar and block fields for environments without PyYAML.
        meta = {}
        for field in ("name", "description"):
            value = re.search(rf"^{field}:[ \t]*(.*(?:\n[ \t]+.*)*)", match[1], re.M)
            if value:
                lines = value[1].splitlines()
                if lines and lines[0].startswith((">", "|")):
                    lines.pop(0)
                meta[field] = " ".join(lines).strip().strip("\"'")
    require(isinstance(meta, dict), f"{path}: expected YAML mapping")
    for field in ("name", "description"):
        value = meta.get(field)
        require(isinstance(value, str) and value.strip(), f"{path}: missing or invalid {field}")
    require(len(meta["description"]) <= 1024, f"{path}: description exceeds 1024 characters")
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", meta["name"]) and len(meta["name"]) <= 64,
            f"{path}: use a lowercase skill name with single hyphens")
    return meta["name"]


def component(root, manifest, field, default):
    ref = manifest.get(field, default if (root/default).is_file() else {})
    data = read(resource(root, ref)) if isinstance(ref, str) else ref
    require(isinstance(data, dict), f"{root}: invalid {field}")
    data = data.get(field, data)
    require(isinstance(data, dict), f"{root}: expected {field} mapping")
    return data


class Compatibility:
    def __init__(self):
        self.plugins = set()
        self.skills = {}
        self.servers = {}
        self.events = {}
        self.warnings = []

    def skill(self, path, owner):
        name = skill_name(path)
        if owner != "standalone" and len(owner + ":" + name) > 64:
            self.warnings.append(f"{owner}:{name} exceeds the 64-character directory submission limit.")
        owners = self.skills.setdefault(name, set())
        require(owner not in owners, f"{path}: duplicate skill {owner}:{name}")
        if owners:
            self.warnings.append(f"Skill {name} also occurs in {', '.join(sorted(owners))}. "
                                 f"Use the qualified name {owner}:{name}.")
        owners.add(owner)

    def plugin(self, root, owner):
        require(owner.lower() not in self.plugins, f"Duplicate plugin name: {owner}")
        self.plugins.add(owner.lower())
        require(not root.is_symlink() and not any(p.is_symlink() for p in root.rglob("*")),
                f"{root}: symlinks are unsupported")
        manifest = read(root/".codex-plugin/plugin.json")
        refs = manifest.get("skills", ["skills"] if (root/"skills").exists() else [])
        paths = set()
        for ref in refs if isinstance(refs, list) else [refs]:
            folder = resource(root, ref)
            files = list(folder.rglob("SKILL.md"))
            require(files, f"{folder}: no SKILL.md found")
            paths.update(files)
        for path in sorted(paths):
            self.skill(path, owner)
        for field in ("apps", "agents"):
            val = manifest.get(field)
            for ref in val if isinstance(val, list) else [val]:
                if isinstance(ref, str):
                    resource(root, ref)
        servers = component(root, manifest, "mcpServers", ".mcp.json")
        hooks = component(root, manifest, "hooks", "hooks.json")
        require(paths or servers or hooks or manifest.get("apps") or manifest.get("agents"),
                f"{owner}: no skills, servers, hooks, apps or agents found")
        for key, cfg in servers.items():
            require(key.strip() and isinstance(cfg, dict), f"{owner}: invalid MCP server {key}")
            endpoints = [cfg.get(k) for k in ("command", "url") if k in cfg]
            require(len(endpoints) == 1 and isinstance(endpoints[0], str) and endpoints[0].strip(),
                    f"{owner}: MCP {key} needs one command or URL")
            args = cfg.get("args", [])
            require(isinstance(args, list) and all(isinstance(a, str) for a in args),
                    f"{owner}: MCP {key} args must be a list of strings")
            require(key not in self.servers, f"MCP {key} conflicts in {self.servers.get(key)} and {owner}")
            self.servers[key] = owner
        for event, groups in hooks.items():
            require(isinstance(groups, list) and all(isinstance(g, dict) and isinstance(g.get("hooks"), list)
                                                     for g in groups), f"{owner}: invalid hook {event}")
            if event in self.events:
                self.warnings.append(f"{event} hooks in {self.events[event]} and {owner}. Review matchers and order.")
            self.events[event] = owner

    def report(self):
        if not yaml and self.skills:
            self.warnings.append("Basic front matter checks only. Install PyYAML for YAML parsing.")
        for message in self.warnings:
            print("WARNING:", message)
        print(f"OK: {len(self.plugins)} plugins, {sum(map(len, self.skills.values()))} skills, "
              f"{len(self.servers)} MCP servers, {len(self.events)} hook events.")
