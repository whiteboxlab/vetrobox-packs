# VetroBox Community Packs

[English](README.en.md) · [Credits & Attribution](CREDITS.md) · [主程序 VetroBox (MIT)](https://github.com/whiteboxlab/vetrobox)

[VetroBox](https://github.com/whiteboxlab/vetrobox) 的独立社区扩展形象包仓库（**VetroPack v2**）。每套形象包均为自包含角色包，包含 **2K `2560×1440 @ 24fps` 无缝循环动态壁纸** + **经典静图背景** + **五态 `512×512 @ 24fps` 透明 VP9 动态桌宠**（待机 / 专注敲键盘 / 摇铃提醒 / 傲娇生气 / 夜间闭眼打盹）+ **77 句原厂专属人设台词（`phrases.json`，19 类全覆盖）**。

> **自制角色打样推荐**：安装任意一套包后，直接对已接入 VetroBox Skill 的 AI 说「用 `vb pack show dafeiyu --json` 看看官方包结构，帮我做一个自己的专属角色包」，即可参考本仓库的标准 v2 结构快速生成自己的桌宠（支持无限自定义动作状态与专属台词）。

> **协议隔离说明**：主程序 `whiteboxlab/vetrobox` 采用纯 MIT 协议且不包含任何第三方二创素材；本仓库全部角色包基于社区同人设定衍生制作，遵循 **[CC BY-NC-SA 4.0](LICENSE)**，**仅限个人学习与非商用自用**。详细原作者署名见 [CREDITS.md](CREDITS.md)。

---

## 收录角色包（`v2.0.0` · VetroPack v2 含原厂台词）

<table>
  <tr>
    <td width="50%">
      <img src="previews/dafeiyu-preview.jpg" alt="大肥鱼（DeepSeek）" /><br />
      <strong>大肥鱼（dafeiyu）</strong> · DeepSeek 深海鲸鱼娘<br />
      <sub>2K 动态壁纸「深海玻璃廊」+ 经典静图 + 5 态透明 VP9 桌宠</sub>
    </td>
    <td width="50%">
      <img src="previews/hajimi-preview.jpg" alt="哈基米（Gemini）" /><br />
      <strong>哈基米（hajimi）</strong> · Gemini 四角星猫耳<br />
      <sub>2K 动态壁纸「雨夜摩天窗」+ 经典静图 + 5 态透明 VP9 桌宠</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="previews/daxiaojie-preview.jpg" alt="大小姐（Claude）" /><br />
      <strong>大小姐（daxiaojie）</strong> · Claude 橘发星芒学者<br />
      <sub>2K 动态壁纸「日暮书院回廊」+ 经典静图 + 5 态透明 VP9 桌宠</sub>
    </td>
    <td width="50%">
      <img src="previews/xiaobailong-preview.jpg" alt="小白龙（GPT）" /><br />
      <strong>小白龙（xiaobailong）</strong> · GPT 银发紫晶白龙娘<br />
      <sub>2K 动态壁纸「苍穹镜殿」+ 经典静图 + 5 态透明 VP9 桌宠</sub>
    </td>
  </tr>
</table>

---

## 如何在 VetroBox 中安装

### 方式一：应用内一键安装（默认已内置本源）

1. 打开 VetroBox 左侧 **外观与设置**，点击右上角 **获取扩展形象包**。
2. 清单默认自动读取本仓库的 `registry.json`。
3. 点击对应角色包的 **安装**，客户端会自动下载对应 Release ZIP、核对 SHA-256 哈希并安全解压到 `%LOCALAPPDATA%\whiteboxlab\VetroBox\data\packs\`，装完立刻可用。

### 方式二：离线导入 ZIP

前往本仓库 [Releases](https://github.com/whiteboxlab/vetrobox-packs/releases) 下载任意 `*-v2.0.0.zip`，直接运行 `vb pack install <zip路径> --activate`（或解压至 `%LOCALAPPDATA%\whiteboxlab\VetroBox\data\packs\`），在 VetroBox 刷新或重新进入外观页即可识别。

---

## 托管你自己的 VetroPack 形象包源

VetroBox 使用开放的 `registry.json` 协议。你可以 Fork 本仓库或自己搭任何 HTTPS 静态仓库，按下面字段托管原创或个人收藏的桌宠与动态壁纸：

```json
{
  "schema_version": 1,
  "registry_name": "My Custom Packs",
  "license_notice": "Your license notice",
  "packs": [
    {
      "id": "my_pack",
      "name": "My Pack",
      "subtitle": "2K live wallpaper + 4-state pet",
      "version": "1.0.0",
      "license": "CC BY-NC-SA 4.0",
      "credit": "Original Artist",
      "size_mb": 26.5,
      "sha256": "<64-char-hex>",
      "download_url": "https://example.com/releases/my_pack-v1.0.0.zip",
      "tags": ["2k-wallpaper", "vp9-live-pet"]
    }
  ]
}
```

仓库内自带打包脚本 [scripts/build_release.py](scripts/build_release.py)，自动剔除未引用的冗余文件、校验资产完整性、生成预览卡片并更新 `registry.json` 与 `SHA256SUMS.txt`：

```powershell
uv run --no-project --with pillow python scripts/build_release.py --source-dir <your-packs-dir> --version 2.0.0 --tag v2.0.0
```

---

## License

角色衍生素材与 Release 压缩包统一遵循 [CC BY-NC-SA 4.0](LICENSE)（署名-非商业性使用-相同方式共享），严禁商用。
