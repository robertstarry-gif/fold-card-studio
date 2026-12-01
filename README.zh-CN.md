<div align="center">

# Fold Card Studio · 交互包裹卡

**灵感来源于 Apple — 哪怕只是一张卡片，也值得做到极致。**

纯原生 HTML / CSS / SVG 构建的物理拟真横向三折包裹卡引擎，零前端框架依赖，打开浏览器即可亲手翻折、缩放与抽卡。

[English README](./README.md) · [**▶ 立即在线体验（5 套直玩）**](https://robertstarry-gif.github.io/fold-card-studio/) · [产品理念](#-产品理念) · [联系与合作](#-开源边界与商业合作)

</div>

<p align="center">
  <a href="https://robertstarry-gif.github.io/fold-card-studio/">
    <img src="./docs/hub-media/readme/apple-flagship-preview.jpg" alt="Apple 产品家族三折交互包裹卡主展" width="100%" />
  </a>
</p>

## ▶ 在线交互体验地址

无需下载与配置环境，点击下方链接即可在手机或电脑上亲手翻折体验：

- **完整交互展厅（首页默认直玩旗舰原作）**：[https://robertstarry-gif.github.io/fold-card-studio/](https://robertstarry-gif.github.io/fold-card-studio/)
- **旗舰原作主展 · Apple 产品家族**：[https://robertstarry-gif.github.io/fold-card-studio/apple/](https://robertstarry-gif.github.io/fold-card-studio/apple/)
- **01 · FORMA 工业器物（中页：创始人理念）**：[https://robertstarry-gif.github.io/fold-card-studio/forma/](https://robertstarry-gif.github.io/fold-card-studio/forma/)
- **02 · SĒRA 东方植萃香氛（中页：产品 Slogan + 气味金字塔）**：[https://robertstarry-gif.github.io/fold-card-studio/sera/](https://robertstarry-gif.github.io/fold-card-studio/sera/)
- **03 · KŌHĪ 焙序精品咖啡（中页：产地故事 + 92°C 萃取参数）**：[https://robertstarry-gif.github.io/fold-card-studio/kohi/](https://robertstarry-gif.github.io/fold-card-studio/kohi/)
- **04 · MUSEUM 留白建筑陶瓷展（中页：策展表达 + 四展厅动线）**：[https://robertstarry-gif.github.io/fold-card-studio/museum/](https://robertstarry-gif.github.io/fold-card-studio/museum/)

---

## 产品理念

大多数产品包装盒里的说明卡片，在开箱后只会被匆匆扫一眼。但当你拆开类似 Apple Watch Ultra 这样的极简包装时，那张包裹着产品的白色三折纸卡却带着令人屏息的克制与秩序——恰到好处的棉纸厚度、分步展开的阅读节奏、清晰的家族陈列，以及最后一层藏在卡袋里的惊喜。

**Fold Card Studio** 源于一个很纯粹的想法：**哪怕只是一张卡片，也值得打磨到极致。**

1. **尊重真实印刷物理结构**
   不做花哨失真的 3D 翻书特效，而是严格按真实刀版尺寸构建：合拢 `210 × 115 mm` → 首次打开 `425 × 115 mm` → 完全展开 `638 × 115 mm`，内置 `5 mm` 外折缓冲带与 `3 mm` 内折缓冲带，封面与封底跨过 5 mm 折脊无缝衔接，配实时动态毫米标尺。
2. **三段式品牌叙事节奏**
   - **合拢状态**：一整幅静谧的连续全景画面，克制呈现品牌标识；
   - **第一折打开**：左右双页一次性览阅 8 款核心产品家族；
   - **完全展开中页**：成为整个品牌的灵魂主场，按行业灵活承载 **创始人理念 / 品牌 Slogan / 产地产品故事 / 策展空间导览**；
   - **最右页卡袋礼遇**：内置棉纹卡袋，点击即可丝滑抽出 `180 × 95 mm` 双面纪念卡（贴纸卡、试香卡、风味档案卡或 VIP 邀请函）并 180° 翻转查看。
3. **兼顾线上互动与线下审稿交付**
   支持滚轮光标锚点无级放大（最高 `600%`）、移动端双指捏合平移、13 标签平面稿检视器、一键下载离线单文件 HTML 发给客户审稿，以及浏览器内直接导出 `3840 × 2160` 4K 综合提案图。

---

## 4 套 100% 原创跨领域 3D 棚拍演示

除个人致敬的 Apple 产品家族主展外，项目还构建了 **4 套完全原创、零版权风险的跨行业演示**，全部 32 件产品均由本地物理光线追踪引擎（3D PBR）棚拍渲染，展示这套结构在不同行业的落地效果：

<p align="center">
  <a href="https://robertstarry-gif.github.io/fold-card-studio/">
    <img src="./docs/hub-media/readme/four-domains-preview.jpg" alt="4 套跨领域 3D PBR 原创包裹卡展示" width="100%" />
  </a>
</p>

| 版本 | 行业领域 | 完全展开中页主题 | 随卡双面抽拉夹卡（180 × 95 mm） |
| :--- | :--- | :--- | :--- |
| **Apple 产品家族** | 旗舰致敬原作 | **创始人的初心**（人物手记 + Leadership 时间轴） | Emoji 创意贴纸卡 + 收藏背面 *（非商用研究）* |
| **01 · FORMA** | 工业器物 / 硬件 | **创始人理念**（器物的初心 + 三级工艺信条） | 材质收藏贴纸卡 + `Forma Lens 01` |
| **02 · SĒRA** | 东方植萃香氛 | **产品 Slogan**（「气味，是看不见的建筑。」+ 气味金字塔） | 天然棉纸试香卡 + 桧木香精与蜡烛双品 |
| **03 · KŌHĪ 焙序** | 精品手冲咖啡 | **产品故事**（沃卡产地风土 + 92°C 萃取参数卡） | 五维风味雷达档案卡 + V60 滤杯与分享壶 |
| **04 · MUSEUM 留白** | 建筑与陶瓷特展 | **策展表达**（「当光停留在器物表面」+ 四展厅平面动线） | VIP 开幕邀请函票根 + 月白瓶与洞石拱 |

<p align="center">
  <img src="./docs/hub-media/apple/overview-web.jpg" alt="4K 综合提案展示图效果" width="100%" />
</p>

---

## 30 秒快速上手（开源基础框架 · MIT 协议）

[`starter-template/`](./starter-template/) 提供零 npm 依赖的单版基础入门源码（仅需系统自带 Python 3）：

```bash
git clone https://github.com/robertstarry-gif/fold-card-studio.git
cd fold-card-studio/starter-template

# 1. 修改 content.json 中的品牌文案与 8 件产品名称
# 2. 替换 assets/ 目录中的封面图与产品图
python3 build_starter.py

# 3. 直接用浏览器打开 dist/index.html 体验交互
```

---

## 开源边界与商业合作

| 方式 | 包含内容与边界说明 | 费用 |
| :--- | :--- | :--- |
| **01 · 开源基础框架** | GitHub 公开 5 套在线成品演示（`docs/`）与 **1 套极简单版入门源码**（`starter-template/`，不含 4 套行业精装源码），适合学习与自行二开 | **免费 · MIT** |
| **02 · 品牌专属交互包裹卡定制** | 按品牌调性定制 4–8 件产品视觉与连续全景封面、中页定制编排（理念 / Slogan / 故事 / 导览），交付可部署网页 + 离线单页 HTML + 4K 提案图 | **¥1,200 起** |
| **03 · 精装行业源码 & AI Skill** | 解锁 GitHub 未公开的 **4 套行业精装完整可编辑源码**（气味金字塔、萃取参数、展厅动线、VIP 票根等）、完整 AI 自动生成 Skill 与本地 3D 棚拍渲染管线 | **¥199 / $29** *（预约获取）* |

---

## 联系作者

- **微信**：`robertstarry_`
- **X (Twitter)**：[@MarkAIVid](https://x.com/MarkAIVid)
- **邮箱**：[robertstarry@outlook.com](mailto:robertstarry@outlook.com)

---

## 许可与声明

- 核心折叠交互框架与 `starter-template/` 采用 **MIT License**（见 [LICENSE](./LICENSE)）。
- **Apple 产品家族**演示为个人设计致敬与交互结构研究作品（非商用展示），相关商标与标识归原权利人所有；其余 4 套行业演示（`FORMA` / `SĒRA` / `KŌHĪ` / `MUSEUM 留白`）全部为 100% 原创演示素材。
