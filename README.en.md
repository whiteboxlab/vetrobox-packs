# VetroBox Community Packs

[简体中文](README.md) · [Credits & Attribution](CREDITS.md) · [Main App: VetroBox (MIT)](https://github.com/whiteboxlab/vetrobox)

Independent community character pack registry for [VetroBox](https://github.com/whiteboxlab/vetrobox) (**VetroPack v2**). Each pack is a self-contained bundle with a **2K `2560×1440 @ 24fps` seamless live wallpaper**, a classic static backdrop, **5-state `512×512 @ 24fps` transparent VP9 animated desktop pets** (idle, focus, remind, pout, sleep), and **77 bundled persona dialogue lines (`phrases.json` across all 19 categories)**.

> **Live Sample Reference for AI Pack Authoring**: After installing any sample pack, ask your AI agent to inspect it via `vb pack show <id> --json` alongside the VetroBox skill's `references/pack-authoring.md` to create your own custom character with arbitrary custom states and persona dialogue.

> **License Separation**: The main `whiteboxlab/vetrobox` application repository is pure MIT and contains zero fan-art. All character packs in this repository are non-commercial derivative adaptations licensed under **[CC BY-NC-SA 4.0](LICENSE)** for personal, non-commercial use only. See [CREDITS.md](CREDITS.md) for full artist attribution.

---

## Included Packs (`v2.0.0` · VetroPack v2 + Bundled Phrases)

<table>
  <tr>
    <td width="50%">
      <img src="previews/dafeiyu-preview.jpg" alt="Dafeiyu (DeepSeek)" /><br />
      <strong>Dafeiyu (`dafeiyu`)</strong> · Deep-Sea Whale Maid<br />
      <sub>2K live wallpaper + static backdrop + 5-state transparent VP9 pet</sub>
    </td>
    <td width="50%">
      <img src="previews/hajimi-preview.jpg" alt="Hajimi (Gemini)" /><br />
      <strong>Hajimi (`hajimi`)</strong> · Star Cat-Ear Companion<br />
      <sub>2K live wallpaper + static backdrop + 5-state transparent VP9 pet</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="previews/daxiaojie-preview.jpg" alt="Daxiaojie (Claude)" /><br />
      <strong>Daxiaojie (`daxiaojie`)</strong> · Amber Scholar Companion<br />
      <sub>2K live wallpaper + static backdrop + 5-state transparent VP9 pet</sub>
    </td>
    <td width="50%">
      <img src="previews/xiaobailong-preview.jpg" alt="Xiaobailong (GPT)" /><br />
      <strong>Xiaobailong (`xiaobailong`)</strong> · Silver Dragon Companion<br />
      <sub>2K live wallpaper + static backdrop + 5-state transparent VP9 pet</sub>
    </td>
  </tr>
</table>

---

## Install in VetroBox

### Option 1: One-Click Install In-App

1. Open **Studio & Settings** in VetroBox and click **Get Extension Packs**.
2. VetroBox fetches `registry.json` from this repository by default.
3. Click **Install** on any pack. VetroBox downloads the Release ZIP, verifies its SHA-256 digest, guards against zip-slip/zip-bomb payloads, and installs it directly into `%LOCALAPPDATA%\whiteboxlab\VetroBox\data\packs\`.

### Option 2: Offline ZIP Import

Download any `*-v2.0.0.zip` from [Releases](https://github.com/whiteboxlab/vetrobox-packs/releases) and run `vb pack install <path-to-zip> --activate` (or extract `<pack-id>/` under `%LOCALAPPDATA%\whiteboxlab\VetroBox\data\packs\`).

---

## Host Your Own Registry

Fork this repository or host any HTTPS `registry.json` following the schema above, then paste your URL in VetroBox's registry input bar. Use [scripts/build_release.py](scripts/build_release.py) to package clean ZIP archives, generate preview cards, and refresh `registry.json` + `SHA256SUMS.txt`:

```powershell
uv run --no-project --with pillow python scripts/build_release.py --source-dir <your-packs-dir> --version 2.0.0 --tag v2.0.0
```

---

## License

All derivative character assets and Release archives are licensed under [CC BY-NC-SA 4.0](LICENSE) (Attribution-NonCommercial-ShareAlike). Commercial use is strictly prohibited.
