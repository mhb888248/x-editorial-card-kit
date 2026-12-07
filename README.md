# x-editorial-card-kit

> **高收藏、杂志编辑部级 X (Twitter) 信息图卡本地生成器**
> 暖白纸感 × 瑞士网格排版 × 矢量流程图/对比表｜**零 Photoshop · 零付费 API · 10 秒本地出图**

[![Author X](https://img.shields.io/badge/X-@maohaibo8248-000000?style=flat&logo=x)](https://x.com/maohaibo8248)
[![Website](https://img.shields.io/badge/Studio-mhb888248.github.io-2563eb?style=flat)](https://mhb888248.github.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-059669.svg)](LICENSE)

---

## 为什么做这个工具？

在 2026 年的 X 推荐算法下，点赞的权重远低于 **「复制链接分享（20 分）」** 和 **「高停留/高书签」**。
但大多数创作者和独立开发者在 X 上发干货时，要么纯文字没人停下来看，要么用千篇一律的黑底 AI 模板让人审美疲劳。

`x-editorial-card-kit` 把我们自己实战打磨出的 **9 套暖白纸感瑞士编辑部信息图卡模板** 全部 MIT 开源：改几行 HTML 文案，用本机已有的 Chrome / Edge 10 秒批量渲染成高清 PNG，直接配图发 X。

## 实拍效果图预览

| X 主页头图（1500×500 · 预留头像安全区） | X Article 长文封面（2500×1000） |
| --- | --- |
| ![Banner](examples/banner_1500x500.png) | ![Cover](examples/article_cover_2500x1000.png) |

| 双栏避坑排雷对照卡 | 80/20 算力省钱决策卡 |
| --- | --- |
| ![Pitfalls](examples/card_01_5pitfalls.png) | ![LocalVsCloud](examples/card_02_local_vs_cloud.png) |

| 4 文件资产沉淀架构卡 | 6 问防坑自检打分卡 |
| --- | --- |
| ![TeamSOP](examples/card_03_team_sop.png) | ![Checklist](examples/card_06_roi_checklist.png) |

## 30 秒快速上手

```bash
git clone https://github.com/mhb888248/x-editorial-card-kit.git
cd x-editorial-card-kit

# 零额外依赖：直接调用本机 Chrome / Edge 渲染全部模板为高清 PNG
python render.py
```

输出的高清 PNG 会保存在 `output/` 目录。只需用任意编辑器修改 `templates/*.html` 里的文字，重新跑 `python render.py` 即可生成你自己的高收藏图卡。

## 模板清单

- `banner.html` (`1500×500`) — X 个人主页背景头图（左侧预留 340px 避开头像遮挡）
- `article_cover.html` (`2500×1000`) — X Articles 长文标准封面 + 三层架构卡片
- `card_00_pinned_hero.html` (`1200×900`) — 置顶自我介绍三轨卡片
- `card_01_5pitfalls.html` (`1200×1500`) — 红×/绿✓ 双栏避坑排雷对照表
- `card_02_local_vs_cloud.html` (`1200×1350`) — 80/20 可视化分流条 + 双栏决策表
- `card_03_team_sop.html` (`1200×1350`) — 四象限资产沉淀架构卡
- `card_04_training_vs_real.html` (`1200×1300`) — 传统方案 vs 实战方案左右对比卡
- `card_05_content_matrix.html` (`1200×1280`) — 4 步业务流水线 + 多端分发收口卡
- `card_06_roi_checklist.html` (`1200×1420`) — 6 问打分自检清单卡

---

## 作者与持续更新

- **X (Twitter)**：[@maohaibo8248](https://x.com/maohaibo8248)（持续公开 AI 工作流、本地算力降本与 X 实战运营记录）
- **工作室官网**：[https://mhb888248.github.io/](https://mhb888248.github.io/)

如果这套模板帮你省下了作图时间、提高了书签率，欢迎顺手点个 **Star ⭐** 支持持续更新！
