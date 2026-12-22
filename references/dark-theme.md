# 诸葛盘深色主题规范（Ant Design 5 darkAlgorithm）

> 来源：Ant Design 5 `theme.darkAlgorithm` 官方 Design Token（`components/theme/themes/dark/`、`@ant-design/colors` 暗色色板），经 2026-12-22 用户确认采用。
> 适用：形态 B（独立 HTML 预览/原型）直接使用；形态 A（仓库 Vue SFC）按 §4 落地，仓库未定义的 SCSS 变量标注「待仓库确认」。
> 强制原则：深色主题**必须全链路适配**，禁止只改局部（例如只改抽屉不改表格合计行）。

## 1. Ant Design 5 深色基础 Token

| 语义 | antd Token | 值 |
|---|---|---|
| 布局底色 | `colorBgLayout` | `#000000` |
| 容器背景 | `colorBgContainer` | `#141414` |
| 浮层背景 | `colorBgElevated` | `#1f1f1f` |
| 遮罩背景 | `colorBgMask` | `rgba(0,0,0,0.45)` |
| 高亮底（Tooltip） | `colorBgSpotlight` | `#424242` |
| 默认边框 | `colorBorder` | `#424242` |
| 次级边框 / 分割线 | `colorBorderSecondary` | `#303030` |
| 主文字 | `colorText` | `rgba(255,255,255,0.85)` |
| 次级文字 | `colorTextSecondary` | `rgba(255,255,255,0.65)` |
| 辅助文字 | `colorTextTertiary` | `rgba(255,255,255,0.45)` |
| 占位 / 禁用 | `colorTextQuaternary` | `rgba(255,255,255,0.25)` |
| 悬停填充 | `colorFillTertiary` | `rgba(255,255,255,0.08)` |
| 主色（blue-6） | `colorPrimary` | `#1668dc` |
| 主色悬停（blue-7） | `colorPrimaryHover` | `#3c89e8` |
| 强调蓝（blue-8） | 暗色色板 | `#65a9f3` |
| 浅蓝文字（blue-9） | 暗色色板 | `#8dc5f8` |
| 成功（green-6 / 文本 green-7） | `colorSuccess` | `#49aa19` / `#6abe39` |
| 错误（red-6 / 文本 red-7） | `colorError` | `#d32029` / `#e84749` |
| 警告（orange-6 / 文本 orange-7） | `colorWarning` | `#d87a16` / `#e89a3c` |
| 抽屉右阴影 | `boxShadowDrawerRight` | `-6px 0 16px 0 rgba(255,255,255,0.08), -3px 0 6px -4px rgba(255,255,255,0.12), -9px 0 28px 8px rgba(255,255,255,0.05)` |

## 2. 页面 CSS 变量映射（形态 B 直接使用）

以 `body.dark` 集中覆盖 CSS 变量；所有组件只引用变量，不在使用处写死色值。

| 变量 | 值 | 对应 antd Token |
|---|---|---|
| `--primary` / `--primary-dark` | `#1668dc` | `colorPrimary` |
| `--primary-light` / `--primary-text` | `#65a9f3` | blue-8（深色底链接与数字强调） |
| `--bg-all` | `#000000` | `colorBgLayout` |
| `--bg-header-top` / `--bg-surface` | `#141414` | `colorBgContainer` |
| `--bg-panel` / `--bg-content` / `--bg-table-head` / `--bg-card` / `--bg-empty` | `#1f1f1f` | `colorBgElevated` |
| `--bg-section-head` / `--bg-rel-tag` / `--bg-hover` | `#262626` | `colorFillTertiary` over container |
| `--bg-menu-active` / `--bg-tab-active` | `rgba(22,104,220,0.22)` / `rgba(22,104,220,0.12)` | `colorPrimaryBg` 派生 |
| `--border` / `--border-section` | `#303030` | `colorBorderSecondary` |
| `--border-strong` / `--border-card` | `#424242` | `colorBorder` |
| `--t1` | `rgba(255,255,255,0.85)` | `colorText` |
| `--t2` | `rgba(255,255,255,0.65)` | `colorTextSecondary` |
| `--t3` | `rgba(255,255,255,0.45)` | `colorTextTertiary` |
| `--t4` | `rgba(255,255,255,0.25)` | `colorTextQuaternary` |
| `--green` / `--red` / `--orange` | `#6abe39` / `#e84749` / `#e89a3c` | green-7 / red-7 / orange-7（文本可读） |
| `--mask-bg` | `rgba(0,0,0,0.45)` | `colorBgMask` |
| `--shadow-drawer` | 见 §1 `boxShadowDrawerRight` | 白色低透明度阴影 |
| `--shadow-content` | `none` | 深色下不发光 |

## 3. 表格底部合计行（重点易错项）

深色模式下**禁止沿用浅色主题的浅黄底**（约 `#FDF6E3`）+ 浅色文字，否则与深色表格对比度不足、看不清。

按 Ant Design 深色中性色：

```css
html.dark .el-table__footer-wrapper td {
  background: #1f1f1f !important;
  color: rgba(255, 255, 255, 0.85) !important;
  border-top: 1px solid #424242 !important;
}
html.dark .el-table__footer-wrapper .cell {
  color: inherit;
}
```

- 合计行数字强调 `#65a9f3`（blue-8），不要用 `#0583F8` 或 `#1668dc`，深色底上偏暗。
- 备注：分页「共 N 条」仍为普通 `<span>` 不加粗，深浅主题一致。

## 4. 形态 A（仓库 Vue SFC）

- 基于 Element Plus 暗黑模式 `html.dark` 与仓库 SCSS 变量体系；页面本身不写死深色色值。
- 需覆盖的 Element Plus 变量（与 §1 / §2 对齐，具体变量名以仓库 `element.scss` 现状为准）：
  - 背景：`--el-bg-color: #141414`、`--el-bg-color-overlay: #1f1f1f`、`--el-fill-color-blank: #1f1f1f`、`--el-fill-color-light: #262626`
  - 文字：`--el-text-color-primary: rgba(255,255,255,0.85)`、`--el-text-color-regular: rgba(255,255,255,0.65)`、`--el-text-color-secondary: rgba(255,255,255,0.45)`
  - 边框：`--el-border-color: #424242`、`--el-border-color-light: #303030`
  - 抽屉：`--el-drawer-bg-color: #1f1f1f`；遮罩 `.is-drawer.el-overlay` 仍保持 `top: 94px`、无暗化背景，由内容区遮罩层承担
  - 主色：`--el-color-primary: #1668dc`；链接/数字强调使用 `#65a9f3`
- **待仓库确认**：仓库 `variable.scss` / `element.scss` 目前未定义成套深色变量；新增深色令牌前先与仓库确认变量命名与存放位置，不私自在页面内联整套色板。

## 5. 生成约束

- 深色主题不得只覆盖抽屉或局部容器；外壳、列表、合计行、分页、抽屉必须同时可读。
- 深色配色以 Ant Design 5 `darkAlgorithm` 为唯一基准，不混用自发明暗灰蓝色板。
- 深色合计行必须按 §3 配色，禁止浅黄底。
- 全站最小宽度 1000px、分页总数不加粗、抽屉悬浮覆盖三条规则在深色下同样生效。
