<div align="center">

# Fold Card Studio · 交互包裹卡

**灵感来源于 Apple — 哪怕只是一张卡片，也值得做到极致。**

纯原生 **HTML / CSS / SVG** 构建的物理拟真横向三折包裹卡引擎，零 React、零 Three.js、零外部依赖，打开浏览器即可亲手翻折、抽卡与 600% 放大赏玩。

[![在线体验](https://img.shields.io/badge/▶%20在线直玩-4%20套展厅-0071e3?style=for-the-badge)](https://robertstarry-gif.github.io/fold-card-studio/)
[![MIT 开源](https://img.shields.io/badge/License-MIT%20开源免费-1d1d1f?style=for-the-badge)](./LICENSE)
[![零依赖](https://img.shields.io/badge/Dependencies-零框架依赖-34c759?style=for-the-badge)](./starter-template/)
[![关注 X](https://img.shields.io/badge/X-@MarkAIVid-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/MarkAIVid)

[English README](./README.md) · [**▶ 立即在线体验**](https://robertstarry-gif.github.io/fold-card-studio/) · [灵感来源](#-灵感来源与创作过程) · [30 秒上手](#-30-秒快速上手mit-免费开源)

</div>

<p align="center">
  <a href="https://robertstarry-gif.github.io/fold-card-studio/">
    <img src="./docs/hub-media/readme/apple-flagship-preview.jpg" alt="Fold Card Studio — Apple 纯白 350g 棉纹纸交互包裹卡" width="100%" />
  </a>
</p>

## ▶ 在线交互体验（支持电脑 & 手机触控）

无需下载和配置环境，点击即可亲手**翻折、翻看背面、抽出双面夹卡、滚轮/双指放大至 600%**：

| 版本 | 在线直玩链接 | 核心亮点 |
| :--- | :--- | :--- |
| **完整交互展厅（中 / EN 双语）** | [**进入全部 4 套展厅 →**](https://robertstarry-gif.github.io/fold-card-studio/) | 首页实时舞台一键切换全部版本 |
| **旗舰原作 · Apple 产品家族** | [**体验 Apple 版 →**](https://robertstarry-gif.github.io/fold-card-studio/apple/) | 350g 纯白棉纸 · **封底 1983 海盗旗无墨盲压** · 8 款产品 · Steve Jobs 初心 · Emoji 抽卡 |
| **01 · QĪNGHUĀ 青花瓷** | [**体验青花瓷版 →**](https://robertstarry-gif.github.io/fold-card-studio/qinghua/) | 通体青花蓝暗纹封面 · 8 件 3D PBR 满工青花重器 · 明宣德蓝地白花典藏卡 |
| **02 · SĒRA 东方植萃香氛** | [**体验香氛版 →**](https://robertstarry-gif.github.io/fold-card-studio/sera/) | 京都晨雾水庭封面 · 「气味，是看不见的建筑。」+ 气味金字塔 · 棉纸试香卡 |
| **03 · KŌHĪ 焙序精品咖啡** | [**体验咖啡版 →**](https://robertstarry-gif.github.io/fold-card-studio/kohi/) | 京都暖光土墙封面 · 沃卡产地故事 + 92°C 萃取参数 · 五维风味雷达卡 |

---

## 灵感来源与创作过程

最初只是偶然看到了 **Apple Watch Ultra** 包装盒里的那张折叠卡，觉得特别有意思，于是突发奇想：**能不能用 AI 把这种交互折叠卡在线做出来，而且不只停留在网页效果，还能严格按真实尺寸导出平面稿，直接打印成真正的实物？**

带着这个想法，我前前后后迭代了 **29 个版本**，一路打磨翻折手感、毫米级折痕缓冲、350g 纯白棉纹纸质感、抽卡交互与平面稿输出，终于做出了自己想要的交互和展示方式。顺手打通这套结构后，我又紧接着设计了 **青花瓷、香氛、咖啡** 三个原创系列。

- **封底的 1983 海盗旗彩蛋**：在 Apple 版的背面，我想加入苹果经典的 **1983 初代 Mac 海盗旗**（*"It's more fun to be a pirate than to join the navy."*）。因为海盗旗本身是白的、纸也是纯白的，最后做了**无墨盲压凹雕（Blind Deboss）**压进棉纸纤维里，只保留右眼那颗矢量六色彩虹苹果。

<p align="center">
  <a href="https://robertstarry-gif.github.io/fold-card-studio/apple/">
    <img src="./docs/hub-media/apple/panorama-web.jpg" alt="Apple 封底 1983 海盗旗无墨盲压与纯白棉纸正面展开" width="100%" />
  </a>
</p>

---

## 产品介绍与核心特性

1. **严格尊重实体印刷物理结构（`210 → 425 → 638 mm`）**
   不做失真的 3D 翻书特效，内置 `5 mm` 外折缓冲带与 `3 mm` 内折缓冲带，四边齐整收口、配实时动态毫米标尺。
2. **全系列统一 350g 纯白冷压棉纹纸肌理**
   通过多尺度纸浆高度场与斜向微浮雕打光生成的无缝纯白棉纹纸，从封面、折脊到 4 套版本的全部内页完全统一。
3. **180 × 95 mm 可抽拉双面纪念卡**
   完全展开最右页内置棉纹纸卡袋，轻点即可丝滑抽出卡片并 180° 翻转查看正反面。
4. **极客级交互与一键离线交付**
   - 桌面端光标锚点无级放大至 **`600%`**，移动端支持双指捏合与单指平移；
   - **13 标签平面稿检视器**（封面、封底、展开稿、刀版结构与实时无损 4K 矢量综合图）；
   - **一键导出离线单页 HTML**（单个文件发给任何人，断网也能丝滑翻折）与 **`3840 × 2160` 4K PNG 综合图**。

---

## 3 套 100% 原创跨领域 3D PBR 演示

除 Apple 致敬研究版外，项目还构建了 **3 套完全原创、无版权风险的跨行业演示**（全部 24 件器物与产品均由本地 3D PBR 棚拍渲染），验证这套结构在不同行业的落地效果：

<p align="center">
  <a href="https://robertstarry-gif.github.io/fold-card-studio/">
    <img src="./docs/hub-media/readme/four-domains-preview.jpg" alt="3 套跨领域 3D PBR 原创包裹卡展示" width="100%" />
  </a>
</p>

<p align="center">
  <img src="./docs/hub-media/apple/overview-web.jpg" alt="Apple 4K 综合展示图" width="100%" />
</p>

---

## ⚡ 30 秒快速上手（MIT 免费开源）

[`starter-template/`](./starter-template/) 采用 MIT 协议完全开源，**零 npm 依赖**，仅需系统自带 Python 3：

```bash
git clone https://github.com/robertstarry-gif/fold-card-studio.git
cd fold-card-studio/starter-template

# 1. 修改 content.json 中的品牌文案与 8 件产品名称
# 2. 替换 assets/ 目录中的封面图与产品图
python3 build_starter.py

# 3. 直接用浏览器打开 dist/index.html 体验交互
```

---

## 关注作者与交流

如果这个作品有惊艳到你或给你带来一点灵感，欢迎顺手在右上角点一颗 **★ Star** 支持一下！

- **X (Twitter)**：[@MarkAIVid](https://x.com/MarkAIVid)（持续分享极简交互网页与 AI 视觉实验）
- **邮箱**：[robertstarry@outlook.com](mailto:robertstarry@outlook.com)

---

## 开源许可与声明

- 核心折叠交互引擎与 `starter-template/` 采用 **MIT License** 100% 免费开源（见 [LICENSE](./LICENSE)）。
- **Apple 产品家族**演示为个人设计致敬与交互结构研究作品（非商用展示），相关商标归原权利人所有；`QĪNGHUĀ 青花瓷`、`SĒRA`、`KŌHĪ` 全部为 100% 原创演示素材。
