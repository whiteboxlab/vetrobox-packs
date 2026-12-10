"""Build clean VetroPack v2 release ZIPs (with bundled phrases.json), preview cards,
SHA256SUMS.txt, and registry.json.

Usage:
    uv run --no-project --with pillow python scripts/build_release.py \
        --source-dir /path/to/packs --version 2.0.0 --tag v2.0.0
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parent.parent
REPO_SLUG = "whiteboxlab/vetrobox-packs"

PACK_META = {
    "dafeiyu": {
        "tags": ["vetropack-v2", "bundled-phrases", "2k-wallpaper", "vp9-live-pet", "5-states", "deepseek"],
        "credit": "原设 ZipZipPipe（胖次狐 / 上善无形）· Q版参考 pa-cafe · VetroBox 2K 动态壁纸、5 态透明桌宠与全套台词衍生",
    },
    "hajimi": {
        "tags": ["vetropack-v2", "bundled-phrases", "2k-wallpaper", "vp9-live-pet", "5-states", "gemini"],
        "credit": "原设 ZipZipPipe（胖次狐 / 上善无形）· 立绘/Q版参考 DesktopGeminiGirl & pa-cafe · VetroBox 2K 动态壁纸、5 态透明桌宠与全套台词衍生",
    },
    "daxiaojie": {
        "tags": ["vetropack-v2", "bundled-phrases", "2k-wallpaper", "vp9-live-pet", "5-states", "claude"],
        "credit": "原设 ZipZipPipe（胖次狐 / 上善无形）· Q版参考 pa-cafe / aklnaaw · VetroBox 2K 动态壁纸、5 态透明桌宠与全套台词衍生",
    },
    "xiaobailong": {
        "tags": ["vetropack-v2", "bundled-phrases", "2k-wallpaper", "vp9-live-pet", "5-states", "gpt"],
        "credit": "原设 ZipZipPipe（胖次狐 / 上善无形）· Q版参考 pa-cafe / gpt-niang · VetroBox 2K 动态壁纸、5 态透明桌宠与全套台词衍生",
    },
}

PACK_ORDER = ["dafeiyu", "hajimi", "daxiaojie", "xiaobailong"]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def referenced_files(cfg: dict) -> list[str]:
    files: list[str] = []
    if isinstance(cfg.get("avatar"), str) and cfg["avatar"].strip():
        files.append(cfg["avatar"].strip())

    # VetroPack v2 open states dictionary
    states = cfg.get("states")
    if isinstance(states, dict):
        for spec in states.values():
            if not isinstance(spec, dict):
                continue
            for sk in ("image", "video"):
                v = spec.get(sk)
                if isinstance(v, str) and v.strip():
                    files.append(v.strip())

    # Legacy v1 flat fields (if present)
    for k in (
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
        v = cfg.get(k)
        if isinstance(v, str) and v.strip():
            files.append(v.strip())

    for bg in cfg.get("backgrounds") or []:
        for bk in ("file", "video"):
            v = bg.get(bk)
            if isinstance(v, str) and v.strip():
                files.append(v.strip())

    # Bundled phrases.json
    pf = cfg.get("phrases_file")
    if isinstance(pf, str) and pf.strip():
        files.append(pf.strip())

    # Deduplicate preserving order
    seen: set[str] = set()
    out: list[str] = []
    for f in files:
        if f not in seen:
            seen.add(f)
            out.append(f)
    return out


def build_preview_card(pack_dir: Path, cid: str, out_jpg: Path) -> None:
    """Create a crisp 960x540 gallery card combining the 2K scene backdrop + 5-state chibis."""
    bg_path = pack_dir / "bg_v6.webp"
    if not bg_path.exists():
        bg_path = pack_dir / "bg_sword.jpg"
    bg = Image.open(bg_path).convert("RGBA")
    bg = bg.resize((960, 540), Image.Resampling.LANCZOS)

    overlay = Image.new("RGBA", (960, 540), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(290, 540):
        a = int(((y - 290) / 250.0) ** 1.3 * 165)
        od.line([(0, y), (960, y)], fill=(12, 14, 20, a))
    card = Image.alpha_composite(bg, overlay)

    chibi_names = ["chibi.png", "chibi_focus.png", "chibi_remind.png", "chibi_pout.png", "chibi_sleep.png"]
    for idx, fname in enumerate(chibi_names):
        cp = pack_dir / fname
        if cp.exists():
            cim = Image.open(cp).convert("RGBA").resize((132, 132), Image.Resampling.LANCZOS)
            card.alpha_composite(cim, (16 + idx * 112, 402))

    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    card.convert("RGB").save(out_jpg, quality=90, optimize=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--source-dir",
        type=Path,
        default=Path(os.environ.get("VETROBOX_PACKS_SRC", "")),
        help="Directory containing dafeiyu/, hajimi/, daxiaojie/, xiaobailong/ folders",
    )
    ap.add_argument("--version", default="2.0.0")
    ap.add_argument("--tag", default="v2.0.0")
    ap.add_argument("--out-dir", type=Path, default=REPO_ROOT / "dist")
    args = ap.parse_args()

    if not args.source_dir or not args.source_dir.is_dir():
        raise SystemExit("Please pass --source-dir <packs_dir> or set VETROBOX_PACKS_SRC.")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    manifest_packs: list[dict] = []
    checksum_lines: list[str] = []

    for cid in PACK_ORDER:
        pdir = args.source_dir / cid
        pj = pdir / "pack.json"
        if not pj.is_file():
            raise SystemExit(f"Missing {pj}")

        raw_cfg = json.loads(pj.read_text(encoding="utf-8"))
        meta = PACK_META[cid]

        # Normalize release VetroPack v2 manifest (5-state VP9 video + bundled phrases.json, zero unused portrait bloat)
        clean_cfg = dict(raw_cfg)
        clean_cfg["schema_version"] = 2
        clean_cfg["id"] = cid
        clean_cfg["renderer"] = "video"
        clean_cfg["portrait"] = None
        clean_cfg["credit"] = meta["credit"]
        clean_cfg["license"] = "CC BY-NC-SA 4.0"
        if not clean_cfg.get("phrases_file") and (pdir / "phrases.json").is_file():
            clean_cfg["phrases_file"] = "phrases.json"

        asset_files = referenced_files(clean_cfg)
        for rel in asset_files:
            full = pdir / rel
            if not full.is_file():
                raise SystemExit(f"[{cid}] Referenced file missing: {full}")

        zip_name = f"{cid}-v{args.version}.zip"
        zip_path = args.out_dir / zip_name

        with zipfile.ZipFile(zip_path, "w") as zf:
            zi = zipfile.ZipInfo(f"{cid}/pack.json", date_time=(2026, 12, 10, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(zi, (json.dumps(clean_cfg, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))

            for rel in asset_files:
                src = pdir / rel
                ext = src.suffix.lower()
                zi = zipfile.ZipInfo(f"{cid}/{rel}", date_time=(2026, 12, 10, 0, 0, 0))
                zi.compress_type = (
                    zipfile.ZIP_STORED
                    if ext in {".mp4", ".webm", ".webp", ".jpg", ".jpeg", ".png"}
                    else zipfile.ZIP_DEFLATED
                )
                zf.writestr(zi, src.read_bytes())

        digest = sha256_file(zip_path)
        size_mb = round(zip_path.stat().st_size / (1024 * 1024), 2)
        checksum_lines.append(f"{digest}  {zip_name}")

        preview_rel = f"previews/{cid}-preview.jpg"
        build_preview_card(pdir, cid, REPO_ROOT / preview_rel)

        manifest_packs.append(
            {
                "id": cid,
                "name": clean_cfg["name"],
                "subtitle": clean_cfg.get("subtitle", ""),
                "version": args.version,
                "license": "CC BY-NC-SA 4.0",
                "credit": meta["credit"],
                "source_url": f"https://github.com/{REPO_SLUG}",
                "size_mb": size_mb,
                "sha256": digest,
                "download_url": f"https://github.com/{REPO_SLUG}/releases/download/{args.tag}/{zip_name}",
                "preview_url": f"https://raw.githubusercontent.com/{REPO_SLUG}/main/{preview_rel}",
                "tags": meta["tags"],
            }
        )
        print(f"[PACK] {zip_name:24s} | {len(asset_files)+1:2d} files | {size_mb:5.2f} MB | sha256={digest[:16]}...")

    manifest = {
        "schema_version": 2,
        "registry_name": "VetroBox Community Packs v2 (CC BY-NC-SA 4.0)",
        "license_notice": "所有角色扩展形象包均遵循 CC BY-NC-SA 4.0 协议（原设 ZipZipPipe / 胖次狐），仅限个人非商用自用与署名共享。",
        "packs": manifest_packs,
    }
    reg_path = REPO_ROOT / "registry.json"
    reg_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    sums_path = args.out_dir / "SHA256SUMS.txt"
    sums_path.write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")
    print(f"\nWrote {reg_path} and {sums_path}")


if __name__ == "__main__":
    main()
