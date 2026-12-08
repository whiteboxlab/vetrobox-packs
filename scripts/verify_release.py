"""Verify registry.json, SHA256SUMS.txt, previews, and all built Release ZIP archives."""
from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 280 * 1024 * 1024
MAX_FILES = 128

reg = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
assert reg.get("schema_version") == 1, "Invalid schema_version"
packs = reg.get("packs") or []
assert len(packs) == 4, f"Expected 4 packs, got {len(packs)}"

sums_text = (ROOT / "dist" / "SHA256SUMS.txt").read_text(encoding="utf-8").strip().splitlines()
sums_map = {}
for line in sums_text:
    h, name = line.split(None, 1)
    sums_map[name.strip()] = h.strip()

for p in packs:
    cid = p["id"]
    zip_name = Path(p["download_url"]).name
    zp = ROOT / "dist" / zip_name
    assert zp.is_file(), f"Missing release zip: {zp}"

    actual_sha = hashlib.sha256(zp.read_bytes()).hexdigest()
    assert actual_sha == p["sha256"], f"{zip_name}: registry sha256 mismatch"
    assert sums_map.get(zip_name) == actual_sha, f"{zip_name}: SHA256SUMS.txt mismatch"

    preview_name = Path(p["preview_url"]).name
    assert (ROOT / "previews" / preview_name).is_file(), f"Missing preview: {preview_name}"

    with zipfile.ZipFile(zp) as zf:
        infos = zf.infolist()
        assert len(infos) == 15, f"{zip_name}: expected 15 files, got {len(infos)}"
        assert len(infos) <= MAX_FILES
        total_uncomp = sum(i.file_size for i in infos)
        assert total_uncomp < MAX_BYTES, f"{zip_name}: exceeds 280MB ceiling"
        names = set(zf.namelist())
        for n in names:
            assert not n.startswith("/") and ".." not in n and "\\" not in n, f"Unsafe entry: {n}"
        cfg = json.loads(zf.read(f"{cid}/pack.json").decode("utf-8"))
        assert cfg["id"] == cid and cfg["renderer"] == "video" and cfg["portrait"] is None
        for k in (
            "avatar",
            "chibi",
            "chibi_focus",
            "chibi_remind",
            "chibi_sleep",
            "chibi_pout",
            "chibi_video",
            "chibi_focus_video",
            "chibi_remind_video",
            "chibi_sleep_video",
            "chibi_pout_video",
        ):
            assert f"{cid}/{cfg[k]}" in names, f"{zip_name}: missing {k}"
        for bg in cfg["backgrounds"]:
            assert f"{cid}/{bg['file']}" in names, f"{zip_name}: missing bg file"
            if bg.get("video"):
                assert f"{cid}/{bg['video']}" in names, f"{zip_name}: missing bg video"

    print(f"[OK] {zip_name:22s} | 15/15 files | {total_uncomp/1048576:5.2f} MB | sha256={actual_sha[:12]}... MATCH")

print("ALL_4_VETROPACK_RELEASES_VERIFIED!")
