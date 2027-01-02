# MCBE-WatchUI

[![MCBE-WatchUI 宣传头图](docs/images/banner.png)](https://www.bilibili.com/video/BV1uemgz2EJP/)

> 📺 **Bilibili 1080P 60FPS 完整演示视频**：[点击观看 `BV1uemgz2EJP`](https://www.bilibili.com/video/BV1uemgz2EJP/)

专为 **Minecraft Bedrock Edition（Android 智能手表 / 小屏 / 方屏设备）** 设计的模块化 JSON UI 资源包套件（当前首发适配 **1.16.221**，后续将持续扩展更多基岩版版本适配），同样支持手机、平板与 WSA 多分辨率自适应。

---

## 演示视频

[![点击前往 Bilibili 观看 MCBE-WatchUI 60FPS 演示视频](docs/images/video_cover.png)](https://www.bilibili.com/video/BV1uemgz2EJP/)

👉 [前往 Bilibili 观看完整 60FPS 演示视频（BV1uemgz2EJP）](https://www.bilibili.com/video/BV1uemgz2EJP/)

---

## 模块总览（4 个独立包，按需组合）

每个资源包职责单一、独立 UUID，通过基岩版原生 **⚙️ 齿轮子包（`subpacks`）** 切换档位，互不冲突：

| 序号 | 资源包名称 | 文件名 | ⚙️ 齿轮滑块选项 | 作用说明 |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **WatchStatusBar 1.16 (底部状态条)** | `WatchStatusBar_116.mcpack` | 无滑块 | 将携带版 UI 顶部左右角的血量、护甲、饥饿、氧气泡、坐骑血量/跳跃条迁移到快捷栏与经验条正上方；自动检测下方是否启用原版 / 单排 5 格 / 双排 5×2 与右移偏移，并处理携带版穿甲下移防重叠 |
| 2 | **WatchHotbarOffset 1.16 (快捷栏右移)** | `WatchHotbarOffset_116.mcpack` | `+0.5` / `+1.0` / `+1.5` / `+2.0` 格 | 专为 320×320 等小屏设备避开左下角方向键；按快捷栏真实单格宽百分比动态右移（单排 6 列按 `1/6`，双排 5 列按 `1/5`），快捷栏、经验条、物品名与状态条整体同步移动 |
| 3 | **WatchHotbar 1.16 (快捷栏)** | `WatchHotbar_116.mcpack` | `单排 5 格` / `双层 5×2`（默认） | 原生 `grid + grid_position` 网格实现多屏自适应大格快捷栏（5×2 容纳 9 槽位 + `...` 背包按钮；单排 5 格容纳前 5 槽位 + `...`），内置 `input_panel` 防触控穿透盾（彻底解决十字准星模式下点上排顺带放方块/回弹），经典 UI 状态条同步自适应 |
| 4 | **WatchClassicUI 1.16 (经典UI放大)** | `WatchClassicUI_116.mcpack` | `方案 2 (单格 28)` / `方案 1 (单格 24，默认)` | 经典 UI **全容器自适应放大**：背包与工作台支持齿轮切换方案 1（24）/ 方案 2（28），修复三态布局切换（配方书+背包 / 纯背包居中 / 创造全宽与底部快捷栏）；箱子/大箱/末影箱/潜影盒/木桶、熔炉/高炉/烟熏炉、漏斗/发射器/投掷器、铁砧、附魔台、酿造台、砂轮、锻造台、信标、马/驴/羊驼物品栏、制图台、切石机、织布机、村民交易全部自适应铺满屏幕 |

---

## 效果展示

### 1. 快捷栏布局模式（`WatchHotbar_116`）

通过齿轮自由切换 **单排 5 格**（视野更开阔）与 **双层 5×2**（保留全部 9 槽位 + 更大单格触控面积）：

| 单排 5 格快捷栏 | 双层 5×2 快捷栏 |
| :---: | :---: |
| ![单排5格快捷栏](docs/images/01_hotbar_5slot.png) | ![双层5x2快捷栏](docs/images/02_hotbar_5x2.png) |
| 保留前 5 格 + `...` 背包按钮，减少底部高度占用 | 5 列 × 2 行容纳 9 槽位 + `...`，防触控穿透不误触 |

### 2. 小屏快捷栏右移对比（`WatchHotbarOffset_116`）

在 `320×320` 等小方屏设备上，左下角方向键容易与快捷栏和血量条重叠；开启「快捷栏右移」后，快捷栏、经验条与状态条按单格宽度比例整体右移（支持 `+0.5` / `+1.0` / `+1.5` / `+2.0` 格四档调节，单排/双层通用）：

| 未开启快捷栏右移（320×320） | 开启 WatchHotbarOffset 后（320×320） |
| :---: | :---: |
| ![未开启快捷栏右移](docs/images/03_hotbar_offset_before.png) | ![开启快捷栏右移](docs/images/03_hotbar_offset.png) |
| 方向键「下」与左侧快捷栏槽位、血量条重叠，容易误触 | 快捷栏、经验条与状态条同步右移，完全避开左下角方向键 |

### 3. 经典 UI 放大对比（`WatchClassicUI_116`）

放大经典 UI 背包/工作台单格尺寸并拉满配方书区域（同时覆盖箱子、熔炉、信标、马、切石机、织布机、村民交易等全部经典容器），大幅提升小屏与触控点击精度：

| 原版经典 UI | 启用 WatchClassicUI 后 |
| :---: | :---: |
| ![经典UI原版](docs/images/04_classic_ui_before.png) | ![经典UI放大](docs/images/05_classic_ui_after.png) |
| 四周留白过多，格子偏小容易点错 | 背包与配方书充分铺开，单格更大更易操作 |

### 4. 携带版 UI 状态条下移对比（`WatchStatusBar_116`）

在保留携带版（Pocket）UI 体验的同时，将原本分散在屏幕顶部左右两角的血量、护甲与饥饿条迁移至经验条与快捷栏正上方，并自动适配当前快捷栏高度与右移距离：

| 原版携带版 UI（状态条在顶部两角） | 启用 WatchStatusBar 后（状态条下移至底部） |
| :---: | :---: |
| ![携带版状态条原版](docs/images/06_statusbar_before.png) | ![携带版状态条下移](docs/images/07_statusbar_after.png) |
| 血量与饥饿值贴在顶部左右角，小屏不易兼顾 | 血量与饥饿值紧贴经验条正上方，视线集中一目了然 |

---

## 推荐安装与启用顺序

从 [Releases](../../releases) 下载 4 个 `.mcpack` 文件，在设备或 WSA 上点击用 Minecraft 导入即可（若手动拷贝目录，可将 `packs/` 下对应文件夹放入 `games/com.mojang/resource_packs/`）。

在游戏内 **设置 → 全局资源**（或存档资源包）中，按如下**从上到下**的顺序启用：

```text
1. WatchStatusBar 1.16 (底部状态条)   ← 【必须】放在快捷栏包上方
2. WatchHotbarOffset 1.16 (快捷栏右移) ← 放在快捷栏包上方（不需要避让方向键时可关闭）
3. WatchHotbar 1.16 (快捷栏)          ← ⚙️ 切 单排5格 / 双层5x2
4. WatchClassicUI 1.16 (经典UI放大)   ← 位置任意，⚙️ 切 方案2(28) / 方案1(24)
```

---

## 技术特性与兼容性

- **目标版本**：Minecraft Bedrock Edition **1.16.221**（`min_engine_version: [1, 16, 200]`），理论上兼容 1.16.200+ 及部分后续 1.17+ 旧版触控 HUD。
- **最小覆写**：仅覆写必要控件，不复制整份原版 UI JSON；`ui_common.json` 仅新增独立的 `watch_*` 辅助控件，不修改原版 `common.*` 控件。
- **真自适应比例**：快捷栏外框按屏宽百分比 + `min_size` / `max_size` 限幅 + `%x` 严格锁定 `1:1` 正方形单格，已在 `320×320`、`408×496`、`496×408` 及常规宽屏手机/WSA 上实测通过。
- **触控穿透防护**：在 `hotbar_panel` 底层（`layer: 0`）使用 `type: "input_panel"` + `prevent_touch_input: true` + `consume_event: true`，避免分离控制（十字准星）下点击上排快捷栏穿透触发放置/使用物品。
- **跨包自动联动**：通过 `root_panel` 变量（`$watch_hotbar_active`、`$watch_hotbar_is_5slot`、`$watch_5slot_shift`、`$watch_5x2_shift`）与 `watch_status_bar_slot` 挂点实现零冲突跨包协作。

---

## 本地校验与打包

仓库内附带一键 JSON 校验与 `.mcpack` 打包脚本（需要 Python 3.8+）：

```bash
python scripts/build_mcpacks.py
```

脚本会校验 `packs/` 下全部 JSON（UTF-8 无 BOM、无注释、UUID v4 唯一性），并在 `dist/` 目录生成对应的 4 个 `.mcpack` 文件。

---

## License

本项目采用极其宽松的 **[MIT License](LICENSE)** 开源协议：欢迎任何人自由使用、修改、二次整合、分发或移植适配更多 Minecraft 基岩版版本。

---

## Credits

- **创意设计 / 实机测试 / 维护**：[zhouhan1593](https://github.com/zhouhan1593)（Bilibili：周涵Ryzen）
- **AI 协作开发 / 图标设计 / 宣传片与封面制作**：**✨ Proudly co-created with Gemini 4**
