<div align="center">

# Fold Card Studio

**Inspired by Apple — even a single card deserves to be crafted to perfection.**

An orthographic, tactile horizontal tri-fold packaging card built in **pure HTML, CSS, and SVG** — zero React, zero Three.js, zero external dependencies.

[![Live Demo](https://img.shields.io/badge/▶%20Live%20Demo-Fold%20It%20Now-0071e3?style=for-the-badge)](https://robertstarry-gif.github.io/fold-card-studio/)
[![License: MIT](https://img.shields.io/badge/License-MIT-1d1d1f?style=for-the-badge)](./LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-34c759?style=for-the-badge)](./starter-template/)
[![Follow on X](https://img.shields.io/badge/Follow-@MarkAIVid-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/MarkAIVid)

[中文文档 (Chinese README)](./README.zh-CN.md) · [**▶ Try Live Online**](https://robertstarry-gif.github.io/fold-card-studio/) · [Inspiration](#-inspiration--origin-story) · [Quick Start](#-30-second-quick-start)

</div>

<p align="center">
  <a href="https://robertstarry-gif.github.io/fold-card-studio/">
    <img src="./docs/hub-media/readme/apple-flagship-preview.jpg" alt="Fold Card Studio — Apple Pure-White 350g Cotton Paper Tri-Fold Card" width="100%" />
  </a>
</p>

## ▶ Live Online Experience

Click any link below to **fold, flip, pull out the keepsake card, and zoom up to 600%** right in your browser (desktop & mobile touch):

| Edition | Live Interactive Demo | Highlights |
| :--- | :--- | :--- |
| **Interactive Gallery (EN / 中文)** | [**Open Full Studio →**](https://robertstarry-gif.github.io/fold-card-studio/) | Live stage switcher across all 4 editions |
| **Flagship · Apple Product Family** | [**Fold Apple Card →**](https://robertstarry-gif.github.io/fold-card-studio/apple/) | 350g white cotton paper · **1983 Blind-Deboss Pirate Flag back** · 8 products · Steve Jobs · Pull-out Emoji card |
| **01 · QĪNGHUĀ 青花瓷** | [**Fold Porcelain Card →**](https://robertstarry-gif.github.io/fold-card-studio/qinghua/) | Full-pattern Ming & Qing cobalt porcelain · 8 custom 3D PBR vessels · Ming Xuande blue-ground keepsake card |
| **02 · SĒRA Fragrance** | [**Fold Fragrance Card →**](https://robertstarry-gif.github.io/fold-card-studio/sera/) | Kyoto sanctuary cover · *"Scent is unseen architecture"* · Olfactory pyramid · Cotton scent blotter |
| **03 · KŌHĪ Coffee** | [**Fold Coffee Card →**](https://robertstarry-gif.github.io/fold-card-studio/kohi/) | Kyoto clay roastery cover · Single-origin story · 92°C brew specs · 5-axis flavor radar card |

---

## Inspiration & Origin Story

I stumbled upon the folded paper insert inside an **Apple Watch Ultra** box and thought it was genuinely fascinating. That sparked a simple question: **could I use AI to recreate this folding card right in the browser — not just as a visual demo, but with accurate print geometry so you can actually export and print it as a real physical card?**

I went down the rabbit hole and iterated through **29 versions** — refining the fold pacing, millimeter crease buffers, 350g pure-white cotton paper feel, pull-out card interaction, and flat print layouts until it finally matched the exact experience I had in mind. Once the Apple version felt right, I kept going and built three original editions on the same structure: **QĪNGHUĀ Porcelain**, **SĒRA Fragrance**, and **KŌHĪ Coffee**.

- **Back-Cover Easter Egg (1983 Pirate Flag)**: On the back of the Apple edition, I wanted to add Apple's iconic **1983 Macintosh Pirate Flag** (*"It's more fun to be a pirate than to join the navy"*). Since both the flag and the 350g cotton stock are white, I went with a **blind-debossed impression** directly into the paper fibers — leaving only the classic **6-color vector Rainbow Apple** in the right eye.

<p align="center">
  <a href="https://robertstarry-gif.github.io/fold-card-studio/apple/">
    <img src="./docs/hub-media/apple/panorama-web.jpg" alt="1983 Blind-Deboss Macintosh Pirate Flag Back Cover & Pure-White Apple Inc Front Cover" width="100%" />
  </a>
</p>

---

## Product Architecture & Highlights

1. **True Print Geometry (`210 → 425 → 638 mm`)**: No gimmicky 3D page curls — strict orthographic folding with dedicated **`5 mm` outer** and **`3 mm` inner** scored crease buffers, razor-flush edges, and live millimeter rulers.
2. **Unified 350g Cold-Press White Cotton Paper**: Procedurally lit multi-scale cotton pulp heightfield & fibers shared consistently across covers, spines, inner spreads, and pockets of all 4 editions.
3. **Interactive Pull-Out Keepsake Card (`180 × 95 mm`)**: Fully open the rightmost panel, tap the tucked card inside the cotton pocket, watch it glide out, and flip it 180° to inspect both sides.
4. **Print-Grade Inspection & Sharing**:
   - Cursor-anchored wheel zoom up to **`600%`** (plus two-finger mobile pinch & pan)
   - **13-tab flat print artboard viewer** (cover, back, spread, die-line structure, and live lossless 4K overview)
   - **1-click self-contained offline HTML** download (send one file to anyone — works with zero internet)
   - **Client-side `3840 × 2160` 4K PNG** presentation board export

---

## 3 Original 3D PBR Multi-Domain Editions

Beyond the non-commercial Apple tribute, this repository showcases **3 completely original, copyright-safe industry editions** featuring 24 custom 3D PBR studio-rendered objects:

<p align="center">
  <a href="https://robertstarry-gif.github.io/fold-card-studio/">
    <img src="./docs/hub-media/readme/four-domains-preview.jpg" alt="Three Original Multi-Domain 3D PBR Editions — Porcelain, Fragrance, Coffee" width="100%" />
  </a>
</p>

<p align="center">
  <img src="./docs/hub-media/apple/overview-web.jpg" alt="4K Presentation Overview Board" width="100%" />
</p>

---

## ⚡ 30-Second Quick Start

The MIT-licensed [`starter-template/`](./starter-template/) needs **zero npm packages** — only Python 3 stdlib + vanilla HTML/CSS/SVG:

```bash
git clone https://github.com/robertstarry-gif/fold-card-studio.git
cd fold-card-studio/starter-template

# 1. Edit copy and product names in content.json
# 2. Drop your own cover and product images into assets/
python3 build_starter.py

# 3. Open dist/index.html in any modern browser
```

---

## Follow & Support

If this craft made you smile or inspired your next project, a **★ Star** on GitHub means a lot!

- **X (Twitter)**: [@MarkAIVid](https://x.com/MarkAIVid) — sharing tactile web experiments & AI visual craft
- **Email**: [robertstarry@outlook.com](mailto:robertstarry@outlook.com)

---

## License & Disclaimer

- The interactive folding engine and `starter-template/` are 100% open source under the **MIT License** ([LICENSE](./LICENSE)).
- The **Apple Product Family** edition is a personal, non-commercial design tribute and interaction craft study; all trademarks belong to their respective owners. `QĪNGHUĀ 青花瓷`, `SĒRA`, and `KŌHĪ` are 100% original demonstration assets.
