"""Build the full plugin or an import ZIP with bounded upload and unpacked sizes."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parent
plugin = root / "plugins/mega-pack-studio"
media = {"b-audio-library", "b10", "b6", "b8", "b5", "b4"}
formats = {".mp4", ".wav", ".mp3", ".png", ".jpg", ".ogg", ".m4a", ".flac"}
limits = (100_000_000, 512_000_000)


def optional_media(path):
    return (path.parts[:3] == ("skills", "stickman-video-director", "assets")
            and path.parts[3] in media and path.suffix.lower() in formats)


def build(mode):
    manifest = json.loads((plugin / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
    suffix = "" if mode == "full" else "-" + mode
    target = root / "dist" / f"mega-pack-studio-{manifest['version']}{suffix}.zip"
    target.parent.mkdir(exist_ok=True)
    temp = target.with_suffix(".tmp")
    size = 0
    try:
        with ZipFile(temp, "w") as archive:
            for source in sorted(plugin.rglob("*")):
                path = source.relative_to(plugin)
                if source.is_symlink() or ".mega-pack" in path.parts:
                    raise ValueError(f"Unexpected private or linked path: {path}")
                if not source.is_file() or "__pycache__" in path.parts or path.name in {".env", ".DS_Store"}:
                    continue
                if mode != "full" and optional_media(path):
                    continue
                if mode == "skills" and path.parts[0] in {"hooks", "hooks.json", ".mcp.json"}:
                    continue
                data = source.read_bytes()
                if mode != "full":
                    if path.as_posix() == ".codex-plugin/plugin.json":
                        if mode == "skills":
                            del manifest["hooks"], manifest["mcpServers"]
                        manifest["interface"]["longDescription"] = (
                            "Goal router and 88 bundled skills. Large optional Stickman media files are available separately on GitHub."
                            + (" Includes five MCP configurations and five hooks." if mode == "compact" else " No server connections or hooks."))
                        data = (json.dumps(manifest, indent=2) + "\n").encode()
                    elif path.as_posix() == "skills/goal-router/SKILL.md":
                        data = data.replace(b"Stickman media collections are included under the sibling stickman-video-director/assets directory.",
                            b"Large Stickman media files are optional. Check local assets first. Missing collections are available from https://github.com/RipIDX/multiply-plugin-codex/archive/refs/tags/mega-pack-studio-3.0.0.zip")
                size += len(data)
                entry = ZipInfo(path.as_posix())
                entry.external_attr = (0o100755 if source.stat().st_mode & 0o111 else 0o100644) << 16
                archive.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=1)
        if mode != "full" and (temp.stat().st_size > limits[0] or size > limits[1]):
            raise ValueError(f"Import limits exceeded: {temp.stat().st_size} compressed, {size} extracted")
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    print(f"{target}: {target.stat().st_size} bytes, {size} unpacked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["full", "compact", "skills"], default="full")
    build(parser.parse_args().mode)
