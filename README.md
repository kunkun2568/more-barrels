# More Barrels — 多管火力强化包

> 《终结者：黑暗命运-反抗》/ *Terminator: Dark Fate – Defiance* (Steam app 1839950)
> 官方 1.09.1231 数据重建 · 3 个可独立启用的模组 · 多管火力 / 载具升级卡 / 部队五卡 / 经验成长

![宣传图](docs/宣传图-天启多管火力.png)

## 这是什么 / What is this

**中文**：给《终结者：黑暗命运-反抗》做的整合强化模组「多管火力强化包」。在官方 1.09.1231 原版数据基础上重建，拆成 3 个文件互不重叠的模组：
想全都要就三个全勾（完整版），想要哪块就只勾哪块。

**English**: *More Barrels* is a rebuilt enhancement pack for *Terminator: Dark Fate – Defiance*, based on official 1.09.1231 data. It is split into three file-disjoint mods. Enable all three for the full pack, or just the ones you want.

## 三个模组 / The three mods

| 文件夹 / folder | 名称 / name | 内容 / contents |
|---|---|---|
| `mods/TDFD09_Vehicle` | 多管火力强化包 - 载具与武器 / Vehicles & Weapons | **多管火力**（10 把新武器）、载具五类升级卡、商店 ×4、武器槽放宽 |
| `mods/TDFD09_Infantry` | 多管火力强化包 - 部队训练 / Infantry Training | 单位五卡、抵抗军专属后勤卡、回血强化、通用重武器槽 |
| `mods/TDFD09_Growth` | 多管火力强化包 - 经验成长 / Growth | 27 个成长档位改值，经验门槛下调 |

### 多管火力（重点）Multi-barrel firepower (the highlight)

- 120mm 双 / 三 / 四管主炮（艾布拉姆斯 / Abrams Tank）— 齐射 2 / 3 / 4 发
- 三管 25mm 加农炮（布拉德利 / Bradley IFV）
- 轻型平台 105mm、重型平台 155mm 榴弹炮（三 / 四管）
- 双管加特林（车载 + 步兵 + 终结者）、双管 Mk19 榴弹发射器（车载 + 步兵 + 终结者）

### 载具升级卡 Vehicle upgrade cards
引擎增压 I/II、通用弹药扩容 ×3（含火控瞄准）、通用备件扩容 ×3、通用复合装甲 I/II、态势感知卡。

### 部队训练 Infantry training
单位五卡（全能驾驶 / 战术技能 / 体能生存 / 火力专精 / 后勤协同；14 个单位）、抵抗军 5 张专属后勤卡（民兵 8→12、RPG 4→6、射手 2→3、重武器 3→5、传教士 3→5）、回血强化（10→3 秒、1.5→8 HP/s）、7 个步兵特殊武器槽改为通用重武器槽。

### 经验成长 Growth
27 个成长档位改值，升级经验门槛下调。

全部新物品有新图标和中英双语说明。原版物品全部保留。
All vanilla items are kept; every new item has a new icon and full Chinese/English descriptions.

## 安装 / Install

1. 下载 `release/More-Barrels-v1.0.0.zip` 并解压 / Download and extract the release zip.
2. 把 `TDFD09_Growth`、`TDFD09_Infantry`、`TDFD09_Vehicle` 三个文件夹放进游戏的 `mods\` 目录（和 `mod_example_1` 并列）。
   Copy the three folders into the game's `mods\` folder.
3. 进游戏「模组 / Mods」菜单勾选想启用的包（可全选或任选），重启生效。
   Enable them in the in-game Mods menu, then restart.
4. 不要同时启用旧的整包 `TDFD09_Core`（同路径文件会被覆盖）。

要求 / Requires：Terminator: Dark Fate – Defiance 1.09.1231。

## 仓库结构 / Repo layout

```
mods/       三个模组的实际文件（可直接用）/ the three mods, ready to use
release/    打包好的 zip / packaged release zip
docs/       物品说明（中英定稿）、验证清单、宣传图 / item texts, verification checklist, poster
tools/      拆分构建脚本 / split builder scripts (reference; paths are local)
```

## 已知限制 / Known limits

- 不含「双管等离子重机枪」「双管 30mm 重转管炮」——启动崩溃未定位，已回滚移除。
  Not included: twin plasma heavy MG, twin 30mm rotary cannon (startup crash, rolled back).
- 只改 `mods\`，不覆盖游戏本体；不修改存档。 / Only writes `mods\`; the game install and saves are untouched.

## 来源 / Provenance

- 全部数据基于官方 1.09.1231 pak 重建（见各模组内 `baseline_manifest.json`）。/ All data rebuilt from official 1.09.1231 game files.
- 图标：武器图标为原版图标抠图 + 多份全彩复制；载具升级卡 7 张为本机 AI（ComfyFlash/H3）参考原版图片编辑生成；步兵五卡中 3 张为本机 AI 文生图剪影、2 张为代码绘制。宣传图左侧天启坦克为本机 AI 生成的插画，右侧为作者实机截图裁切。
- Icons: weapon icons are cut out from vanilla icons and duplicated; the 7 vehicle cards were edited by a local AI image model (ComfyFlash/H3) using vanilla icons as reference; 3 of the 5 infantry cards are local AI text-to-image silhouettes and 2 are code-drawn. The Apocalypse tank on the poster is a local AI illustration; the tile wall is cut from the author's own gameplay screenshots.
- 模型工具：Terminator Dark Fate Defiance Blender Plugin by rinvespap（1.0.4 更新 by Ank）。
  Model tool: Terminator Dark Fate Defiance Blender Plugin by rinvespap (1.0.4 updates by Ank).
- 页面文案与构建脚本由 AI 编程助手协助。 / Page copy and build tooling were written with AI coding assistance (disclosed on Nexus Mods).

## 许可 / License

[MITNC-1.0](https://github.com/the-shop/mitnc) (MIT + NO CLAUDE) — see `LICENSE`.

MIT-style permissive terms for everyone, except Anthropic, PBC and its affiliates (no training/evaluation permission; text-and-data-mining rights reserved). Source-available, not an OSI-approved licence. SPDX: `LicenseRef-MITNC-1.0`.

获取 / Game page: https://www.nexusmods.com/terminatordarkfatedefiance/mods/113
