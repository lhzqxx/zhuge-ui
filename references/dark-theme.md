# 诸葛盘深色主题规范

> 来源：2026-12-21 用户在 K1 实机与侧滑抽屉原型评审中确认的深色配色，已在 `contact-detail-customer-info-v1.1/v1.2.html` 验证。
> 适用：形态 B（独立 HTML 预览/原型）直接使用；形态 A（仓库 Vue SFC）按 §4 落地，仓库未定义的 SCSS 变量标注「待仓库确认」。
> 强制原则：深色主题**必须全链路适配**，禁止只改局部（例如只改抽屉不改表格合计行）。

## 1. 深色令牌（与浅色令牌一一对应）

以 `body.dark` 集中覆盖 CSS 变量；所有组件只引用变量，不在使用处写死色值。

| 语义 | 变量 | 浅色 | 深色 |
|---|---|---|---|
| 主色 | `--primary` | `#0583F8` | `#3B8FE8` |
| 主按钮底色 | `--primary-dark` | `#1845CC` | `#2C7AD0` |
| 链接 / 数字强调 | `--primary-text` / `--primary-light` | `#0583F8` / `#4998FA` | `#6CB4FF` |
| 页面底色 | `--bg-all` | `#F1F7FE` | `#121417` |
| 顶部栏渐变 | `--bg-header-top` | `#FBFDFF → #F4F9FF` | `#1C2026 → #171A20` |
| 表面 / 面板 / 内容区 | `--bg-surface` / `--bg-panel` / `--bg-content` | `#FFFFFF` | `#181B20` / `#1B1E24` / `#1B1E24` |
| 表头 | `--bg-table-head` | `#FAFAFA` | `#222730` |
| 分组头 | `--bg-section-head` | `#F5F8FC` | `#232831` |
| 卡片 / 统计行 / 空态 | `--bg-card` / `--bg-empty` | `#FBFDFF` | `#1F2B3D` |
| 悬停行 | `--bg-hover` | `#F7FBFF` | `#242A33` |
| 激活菜单底 | `--bg-menu-active` | `rgba(5,131,248,0.2)` | `rgba(108,180,255,0.16)` |
| 当前页签底 | `--bg-tab-active` | `rgba(5,131,248,0.05)` | `rgba(108,180,255,0.09)` |
| 普通边框 | `--border` | `#EBEBEB` | `#2B3038` |
| 强调边框 / 合计行上边框 | `--border-strong` / `--border-card` | `#D9EEFF` | `#2C4A6B` |
| 主文字 | `--t1` | `#333333` | `#E6E8EC` |
| 次级文字 | `--t2` | `#666666` | `#B0B8C4` |
| 辅助文字 | `--t3` / `--t4` | `#888888` / `#999999` | `#909AA8` / `#788390` |
| 成功 / 危险 / 警告 | `--green` / `--red` / `--orange` | `#26BA09` / `#F60E0E` / `#FF8C00` | `#4ECB3D` / `#FF5C5C` / `#FFA940` |
| 内容区外框阴影 | `--shadow-content` | `0 0 4px 1px #E4F2FF` | `none` |
| 抽屉左阴影 | `--shadow-drawer` | `-6px 0 18px rgba(0,0,0,0.14)` | `-8px 0 28px rgba(0,0,0,0.55)` |
| 抽屉遮罩 | `--mask-bg` | `rgba(0,0,0,0.06)` | `rgba(0,0,0,0.34)` |
| 空态图标 | `--empty-icon` | `#C8D8EA` | `#4F6380` |

## 2. 表格底部合计行（重点易错项）

深色模式下**禁止沿用浅色主题的浅黄底**（约 `#FDF6E3`）+ 浅色文字，否则与深色表格对比度不足、看不清。

```css
html.dark .el-table__footer-wrapper td {
  background: #1F2B3D !important;
  color: #CFD8E3 !important;
  border-top: 1px solid #2C4A6B !important;
}
html.dark .el-table__footer-wrapper .cell {
  color: inherit;
}
```

- 合计行主文字 `#CFD8E3`（对比度约 7:1），数字强调 `#6CB4FF`；**不要**用 `#0583F8`，它在深色底上偏暗。
- 备注：分页「共 N 条」仍为普通 `<span>` 不加粗，深浅主题一致。

## 3. 形态 B（独立 HTML 预览 / 原型）

- 以 `body.dark` 切换整套变量；页面提供「浅色 / 深色」切换入口，默认浅色。
- 全链路覆盖：全局外壳（品牌、租户、状态条、页签、左侧两级菜单）、工具栏、表格与合计行、分页、空态、表单输入与标签、状态标签、操作文本链接、侧滑抽屉与遮罩。
- 抽屉仍严格遵守 `references/overrides/el-drawer.md`：悬浮覆盖完整列表，不并排分栏、不遮挡全局顶部 94px 与左侧菜单。
- 禁止在组件内部用 `body.dark .xxx` 逐个补丁改色；统一走变量。

## 4. 形态 A（仓库 Vue SFC）

- 基于 Element Plus 暗黑模式 `html.dark` 与仓库 SCSS 变量体系；页面本身不写死深色色值。
- 需覆盖的 Element Plus 变量（与 §1 令牌对齐，具体变量名以仓库 `element.scss` 现状为准）：
  - 背景：`--el-bg-color`（`#181B20`）、`--el-bg-color-overlay`（`#1B1E24`）、`--el-fill-color-blank`（`#1B1E24`）、`--el-fill-color-light`（`#222730`）
  - 文字：`--el-text-color-primary`（`#E6E8EC`）、`--el-text-color-regular`（`#B0B8C4`）、`--el-text-color-secondary`（`#909AA8`）
  - 边框：`--el-border-color`（`#2B3038`）、`--el-border-color-light`（`#2B3038`）
  - 抽屉：`--el-drawer-bg-color`（`#1B1E24`）；遮罩 `.is-drawer.el-overlay` 仍保持 `top: 94px`、无暗化背景，由内容区遮罩层承担
  - 主色亮化：`--el-color-primary: #6CB4FF`（深色底上链接/数字强调），主按钮可用 `#2C7AD0`
- **待仓库确认**：仓库 `variable.scss` / `element.scss` 目前未定义成套深色变量；新增深色令牌前先与仓库确认变量命名与存放位置，不私自在页面内联整套色板。

## 5. 生成约束

- 深色主题不得只覆盖抽屉或局部容器；外壳、列表、合计行、分页、抽屉必须同时可读。
- 深色下主色链接与数字强调使用 `#6CB4FF`，不用 `#0583F8`。
- 深色合计行必须按 §2 配色，禁止浅黄底。
- 全站最小宽度 1000px、分页总数不加粗、抽屉悬浮覆盖三条规则在深色下同样生效。
