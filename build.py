"""Package the public plugin without copying project settings or user plugins."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parent
plugin = root / "plugins/mega-pack-studio"
manifest = json.loads((plugin / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
target = root / "dist" / f"mega-pack-studio-{manifest['version']}.zip"
target.parent.mkdir(exist_ok=True)
with ZipFile(target, "w") as archive:
    for source in sorted(plugin.rglob("*")):
        path = source.relative_to(plugin)
        if source.is_symlink() or ".mega-pack" in path.parts:
            raise ValueError(f"Unexpected private or linked path: {path}")
        if source.is_file() and "__pycache__" not in path.parts and source.name not in {".env", ".DS_Store"}:
            entry = ZipInfo(path.as_posix())
            entry.external_attr = (0o100755 if source.stat().st_mode & 0o111 else 0o100644) << 16
            archive.writestr(entry, source.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=1)
print(target)
