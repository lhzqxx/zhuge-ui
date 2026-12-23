---
name: zhuge-ui
description: "This skill should be used when building or reviewing Vue 3 + Element Plus + TypeScript UI for 诸葛盘, including 客服会话、工单、营销任务, ERP 客户管理, 诸葛盘 K1 租户的页面布局与交互样式. It applies calibrated repository conventions, live product UI patterns, product screenshots, design tokens, existing components, table choices, API helpers, permissions, and theme variables on top of element-plus-skills. Global header and left menu must reuse the real HomeView / AsideMenu / HeaderRightInfo components; never redesign them. Any generated standalone HTML preview must reuse assets/zhuge-global-shell.html verbatim as the 诸葛盘 · 全局外壳: only menu display content may change by feature, everything else stays untouched. See references/global-shell.md."
agent_created: true
metadata:
  author: 诸葛盘-Hawk
  version: "1.5.14"
  upstream: element-plus-skills
  upstream_repo: "https://github.com/jiaiyan/element-plus-skills"
  team_repo: "http://gitlab.k1.xiquess.com/zhaohainan/zhugepan.git"
  calibrated_commit: "edc695cfce2a3ae77d7deefc0ca115fedcf924db"
  calibrated_at: "2026-12-02"
  status: "repository-product-visual-calibrated"
---

# 诸葛盘 UI 规范

## 目的

在 Element Plus 官方组件知识之上，应用 `zhugepan` 仓库的真实约定与 K1 租户实机产品形态。生成或审查 Vue 3 + TypeScript 页面时，优先复用团队组件、请求层、权限、Store、设计变量与真实页面布局。

## 依赖

- 需要用户级 `element-plus-skills`，路径为 `../element-plus-skills/`。
- 若上游缺失，使用 Element Plus 官方文档作为后备，并在输出中说明未加载上游组件知识。
- 本 skill 不复制上游内容，避免升级冲突。

## 强制读取顺序

1. 读取 `references/team-conventions.md`，应用仓库校准后的团队规范。
2. 读取 `references/repository-calibration.md`，确认校准版本与冲突处理规则。
3. 读取 `references/product-ui.md` §1 与 `references/global-shell.md`，确认头部、左侧菜单、页面标签由 `HomeView.vue` / `AsideMenu.vue` / `HeaderRightInfo.vue` 原生提供，业务页面只读引用、禁止重造；独立 HTML 必须以 `assets/zhuge-global-shell.html` 为唯一外壳、只调整菜单展示内容。
4. 读取 `references/design-tokens.md`，对齐颜色、间距、控件尺寸与视觉密度；涉及深色主题时一并读取 `references/dark-theme.md`。
5. 查阅 `assets/screenshots/README.md`，按当前页面模式选 1–2 张实机截图作为视觉基准。
6. 按用户意图读取 `references/overrides/` 下的对应规则。
7. 读取 `../element-plus-skills/SKILL.md`，定位组件知识。
8. 按需读取上游组件文件，例如 `../element-plus-skills/components/el-form/SKILL.md`。
9. 按需读取 `references/scenarios/` 下的场景文件。
10. 输出代码前，执行文末检查清单。

## 意图路由

| 用户意图 | 场景文件 | 覆盖规则 | 上游组件 |
|---|---|---|---|
| 头部 / 左侧菜单 / 页面标签 / 全局外壳 | `references/global-shell.md`；`references/product-ui.md` §1 | 写仓库代码复用真实组件；输出独立 HTML 整体复用 `assets/zhuge-global-shell.html`，禁止重画 | 无 |
| 独立 HTML 预览页 / 原型 / 演示 | `references/global-shell.md`；`assets/zhuge-global-shell.html` | 外壳原封不动，仅按功能调整菜单展示内容与 `#app-content` | 无 |
| 所有产品页面、导航、布局、视觉与交互 | `references/product-ui.md`；`references/design-tokens.md`；`assets/screenshots/README.md` | 对应 override | 对应组件 `SKILL.md` |
| 客户/联系人/线索/站点等标准列表 | `references/scenarios/customer-service-list.md`；`references/product-ui.md` | `references/overrides/vxe-grid.md`；`references/overrides/pagination.md`；`references/overrides/table-search.md` | 筛选组件；表格使用 `vxe-grid` |
| 工单中心、分类树、状态页签、空状态 | `references/product-ui.md`（对照 `04-ticket-center.png`） | `references/overrides/vxe-grid.md`；`references/overrides/pagination.md` | 表格、页签、日期选择器 |
| 在线客服工作台 | `references/product-ui.md`（对照 `06-service-workbench.png`） | 无 | 会话列表、消息区、页签 |
| 新建/编辑工单、客户表单、模板卡片或抽屉 | `references/scenarios/ticket-form.md`；`references/product-ui.md`（对照 `03` / `05` / `07` 截图） | `references/overrides/el-form.md`；`references/overrides/fields-customer.md`；`references/overrides/el-select.md`；`references/overrides/el-drawer.md` | `el-form`、`el-drawer`、`el-select` |
| 详情抽屉 / 侧滑窗口 / 联系人或客户详情面板 | `references/product-ui.md` §3.5、§3.6 | `references/overrides/el-drawer.md` | `el-drawer`、`el-image-viewer` |
| 复杂筛选浮层 | `references/product-ui.md`（对照 `02-advanced-filter.png`） | `references/overrides/el-select.md` | `el-popover`、`el-select`、`el-input` |
| 视觉密度、尺寸、颜色、间距对齐 | `references/design-tokens.md`；`assets/screenshots/README.md` | 无 | 无 |
| 深色 / 暗黑主题、深色合计行、深浅切换 | `references/dark-theme.md`；`references/design-tokens.md` | 对应组件 override（含 `references/overrides/el-drawer.md`） | `el-table`、`el-drawer` |
| 营销任务、标签、字典配置 | `references/team-conventions.md`；`references/product-ui.md` | `references/overrides/el-form.md`；`references/overrides/el-select.md` | `el-form`、`el-select`、`el-input-number` |
| 页面标题、导入导出 | 无 | `references/overrides/page-title.md` | `PageTitle` 团队组件 |
| 通用 Element Plus 组件 | 无 | 同名 override，存在时读取 | 对应组件 `SKILL.md` |

## 仓库关键约定

- 技术栈：Vue 3.3、Element Plus 2.11、TypeScript 5.2、Vite 4、Yarn workspaces、Pinia。
- 页面同时存在 `<script setup lang="ts">` 与 Options API；遵循所在页面风格，不强制迁移。
- 表格新增/重构统一使用 `vxe-grid`，包括客户、工单、看板、内容中心及简单页面；不强制迁移本次未触及的历史 `ag-grid-vue` / `AgGrid` / `el-table`。
- 请求统一使用 `@utils/api` 与 `@utils/axios` 的 `$httpGET` / `$httpPOST`。
- 按钮权限使用 `@utils/util.js` 的 `$handleButton`。
- 客户自定义文案从 `useBasicStore().callLabel` 读取。
- 主题色为 `#0583F8`；SCSS 变量由 Vite 自动注入，Element Plus 主题在 `src/assets/scss/element.scss` 覆盖。
- 产品外壳由 `HomeView.vue`（容器/头部左侧/页面标签）、`AsideMenu.vue`（左侧两级菜单）、`HeaderRightInfo.vue`（头部右侧）原生提供；业务页面只读引用，禁止重造、仿造或硬编码导航文案。详见 `references/product-ui.md` §1。
- 全局尺寸：顶栏 + 标签栏 ≈ 94px，左侧导航 ≈ 290px（折叠 ≈ 100px），表格行高 ≈ 40px，控件 ≈ 32px，小圆角 2–4px；详见 `references/design-tokens.md`。
- 抽屉宽度不统一：客户类窄抽屉 ≈ 470px，详情/联系人 ≈ 920px，工单类宽抽屉 ≈ 950px；生成前对照同模块截图。
- 抽屉必须悬浮覆盖在完整列表之上（配遮罩层，不遮挡全局顶部 94px 与左侧菜单），禁止与列表并排分栏；独立 HTML 预览同样遵守。详见 `references/overrides/el-drawer.md`。
- 列表页主操作在左，搜索/筛选/导出/设置在右；表格操作列固定右侧；复杂筛选使用浮层；表单编辑使用右侧抽屉。

## 全局外壳硬约束（诸葛盘 · 全局外壳）

> 详细规则见 `references/global-shell.md`，本段为最高优先级摘要。

- **唯一来源**：`assets/zhuge-global-shell.html`（线上真实 iconfont + 实机菜单 + 1:1 尺寸校准，零依赖单文件）。凡通过本 skill 生成的界面，全局外壳**必须使用这个**，不得重画、仿造、裁剪、拆分或另写一份。
- **唯一可变项**：根据功能**调整菜单展示的内容**——当前高亮业务域、二级菜单展开/折叠分组、选中菜单项、页签标题，以及 `#app-content` 内容区 HTML。
- **其它保持原封不动**：CSS/尺寸/颜色/Logo/图标/字体/圆角/间距/滚动条/阴影/页签样式/头部工具栏/状态条/主题变量/内嵌 base64 资源/`ZhugeShell` API 实现，一律不得增删改。
- 业务样式只写入内容 HTML 且限定作用域，不覆盖外壳类名，不写 `<header>` / `.aside-menu` / `@font-face`。
- 通过 `ZhugeShell.setPage()` / `setContent()` / `setTheme()` / `setActiveMenu()` 设置状态；不修改外壳源码。

## 输出要求

按输出形态分两种，先判定再执行：

| 输出形态 | 判定 | 头部与左侧菜单处理 |
|---|---|---|
| A. 写入仓库的 Vue SFC | 产物进 `zhugepan` 代码库 | 复用 `HomeView.vue` / `AsideMenu.vue` / `HeaderRightInfo.vue`；页面只写内容区，不重画外壳 |
| B. 独立 HTML 预览页 / 原型 / 演示 | 产物是可直接打开的 `.html` | **整份复用 `assets/zhuge-global-shell.html`**：外壳原封不动，仅按功能调整菜单展示内容并替换 `#app-content`，禁止自行设计 |

- 形态 B 的硬性要求：以 `references/global-shell.md` 为准，外壳 CSS/结构/尺寸/配色/Logo/图标/字体/圆角/滚动条/页签样式全部原封不动；只允许改菜单展示的内容（高亮业务域、展开分组、选中项、页签标题）与内容区 HTML。不得自造菜单、不换配色、不省略外壳、不加重画实现。
- 形态 A 沿用下文所有仓库规则；形态 B 不受仓库组件路径约束，但视觉必须与外壳模板一致。
- 先按 `references/product-ui.md` 选定页面模式，再对照 `assets/screenshots/` 中同类截图与 `references/design-tokens.md` 的度量写代码；禁止用通用后台卡片或营销落地页风格替代产品真实布局。
- 复用 `PageTitle`、`TableSearch`、`Pagination`、`FieldsCustomer`、`MultipleSelect`、`Tag` 等团队组件；新增/重构表格使用 `vxe-grid`，不新建表格封装。
- 使用 `$api`、`$httpGET`、`$httpPOST`、`$handleButton` 和 `callLabel`，不新建重复实现。
- 遵循 `代码规范.md` 与 Prettier：双引号、2 空格、100 列宽、无尾逗号。
- 使用仓库别名：`@`、`@comp`、`@utils`、`@stores`、`@assets`、`@views` 等。
- 不硬编码主题色或新色值；使用 SCSS 变量或 `:root` CSS 变量。
- 不新增依赖，不修改 `node_modules`，不绕过表单校验。
- 新代码避免复制历史 `any`；无法确认的接口或封装标注「待仓库确认」。
- 不从截图反推业务数据、接口、权限码；截图仅作视觉基准。

## 检查清单

- 是否已判定输出形态：仓库 SFC 复用真实组件，还是独立 HTML 整份复用 `assets/zhuge-global-shell.html`？
- 若独立 HTML：全局外壳是否**必须使用该模板且原封不动**（CSS/尺寸/Logo/图标/字体/圆角/滚动条/页签/头部工具栏未改），仅按功能调整菜单展示内容与 `#app-content`？是否遵守 `references/global-shell.md`？
- 若独立 HTML：是否完整展示真实头部（品牌/租户/状态条/工具）与左侧两级菜单，文案配色与截图一致？
- 若仓库 SFC：是否只输出内容区、未重造外壳，文案取自真实组件与 Store？
- 是否读取团队规范、产品界面基准、Design Token、对应截图、override 与场景文件？
- 是否匹配 K1 租户真实外壳、业务域、页面模式和交互习惯？
- 视觉密度、抽屉宽度、控件高度、圆角与颜色语义是否对齐实机截图与 token？
- 侧滑抽屉是否悬浮覆盖在完整列表之上（遮罩 + 绝对定位，不并排分栏、不遮挡全局顶部与左侧菜单）？
- 页面最小宽度是否为 1000px（`min-width: 1000px`），窄视口横向滚动而不压缩表格？
- 是否复用仓库组件、API、权限和 Store？
- 新增/重构表格是否统一使用 `vxe-grid`，且未擅自迁移本次未触及的历史表格？
- 是否处理 loading、空数据、错误提示与分页？分页「共 N 条」总数是否为普通 `<span>`、未用 `<b>`/`<strong>` 或 bold 加粗？
- 深色主题是否按 `references/dark-theme.md`（Ant Design 5 darkAlgorithm）全链路适配（外壳/列表/合计行/分页/抽屉），合计行未沿用浅黄底、链接数字用 `#65a9f3`？
- 深色抽屉内部是否平铺无嵌套（分组标题仅细分割线、无灰底标题条与四周亮边框；卡片无阴影），避免「二层抽屉」观感？竖 Tab 菜单是否与内容区有背景色阶 + 细分割线区分？
- 滚动条是否按真实系统样式生成（浅色 thumb `#e6e8ea` / 深色 `#292929`、hover `#373737`，暗黑声明 `color-scheme: dark`），无浏览器默认浅色滚动条？
- 真实系统暗黑抽屉阴影是否为 `--el-box-shadow-dark` 黑色扩散 + 透明遮罩 + 无左边框（非 `box-shadow: none`、非白色微光）？
- 是否使用团队主题变量与路径别名？
- 是否遵循代码规范且未新增依赖？
