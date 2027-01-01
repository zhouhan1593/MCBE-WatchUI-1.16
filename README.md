# MCBE-WatchUI-1.16

专为 **Minecraft Bedrock Edition 1.16.221（Android 智能手表 / 小屏 / 方屏设备）** 设计的模块化 JSON UI 资源包套件，同样支持手机、平板与 WSA 多分辨率自适应。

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

[MIT](LICENSE)
