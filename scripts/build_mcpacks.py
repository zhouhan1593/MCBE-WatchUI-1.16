#!/usr/bin/env python3
"""Validate all JSON UI files under packs/ and build .mcpack archives into dist/."""

import json
import pathlib
import uuid
import zipfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
PACKS_DIR = REPO_ROOT / "packs"
DIST_DIR = REPO_ROOT / "dist"


def validate_pack(pack_dir: pathlib.Path, seen_uuids: set) -> dict:
    manifest_path = pack_dir / "manifest.json"
    assert manifest_path.is_file(), f"Missing manifest.json in {pack_dir}"
    manifest = json.loads(manifest_path.read_text("utf-8"))
    assert manifest.get("format_version") == 2, f"Invalid format_version in {pack_dir}"

    for u in (manifest["header"]["uuid"], manifest["modules"][0]["uuid"]):
        parsed = uuid.UUID(u)
        assert parsed.version == 4, f"UUID is not v4: {u}"
        assert u not in seen_uuids, f"Duplicate UUID: {u}"
        seen_uuids.add(u)

    for sp in manifest.get("subpacks", []):
        sp_dir = pack_dir / "subpacks" / sp["folder_name"]
        assert sp_dir.is_dir(), f"Missing subpack folder: {sp_dir}"

    for jf in sorted(pack_dir.rglob("*.json")):
        raw = jf.read_bytes()
        assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {jf}"
        text = raw.decode("utf-8")
        assert "//" not in text and "/*" not in text, f"Comment found in {jf}"
        json.loads(text)

    return manifest


def build_mcpack(pack_dir: pathlib.Path, out_path: pathlib.Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(pack_dir.rglob("*")):
            if file_path.is_file():
                zf.write(file_path, file_path.relative_to(pack_dir).as_posix())


def main() -> None:
    seen_uuids = set()
    pack_dirs = sorted(p for p in PACKS_DIR.iterdir() if p.is_dir())
    assert pack_dirs, f"No packs found in {PACKS_DIR}"

    for pack_dir in pack_dirs:
        manifest = validate_pack(pack_dir, seen_uuids)
        out_file = DIST_DIR / f"{pack_dir.name}.mcpack"
        build_mcpack(pack_dir, out_file)
        print(
            f"OK  {pack_dir.name:24s} v{manifest['header']['version']} -> "
            f"{out_file.relative_to(REPO_ROOT)} ({out_file.stat().st_size} bytes)"
        )

    print(f"\nBuilt {len(pack_dirs)} .mcpack files ({len(seen_uuids)} unique UUID v4s).")


if __name__ == "__main__":
    main()
