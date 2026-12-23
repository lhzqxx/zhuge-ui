# el-drawer 侧滑抽屉呈现规范

> 适用：客户/联系人/工单详情抽屉、新增/编辑表单抽屉等所有从列表右侧滑出的详情或表单面板。
> 判定：只要交互语义是「点列表某一行/按钮后从右侧滑出详情或表单，关闭后回到原列表」，就属于抽屉，**不是分栏布局**。
> 基准：仓库 `components/customer/CustomerInfo.vue`、`components/common/liaison.vue`、`components/common/AddWorkOrder.vue`、`components/common/CustomerForm.vue`；样式 `src/assets/scss/element.scss`。

## 1. 核心规则：悬浮覆盖，禁止并排

抽屉必须**悬浮覆盖在完整列表之上**，列表保持 100% 宽度铺满内容区（工具栏、表格、分页完整可见于抽屉下方），不得缩窄成左侧分栏。

| 项 | 正确 | 错误 |
|---|---|---|
| 列表 | 100% 宽度铺满内容区 | 被压成左侧 250px 窄栏 |
| 抽屉定位 | `position: absolute; top:0; right:0; bottom:0; z-index:11` | flex 子项、与列表并排 |
| 遮罩 | `.drawer-mask` 覆盖列表层 `z-index:10` | 无遮罩、无层级感 |
| 全局外壳 | 顶部品牌/状态条 + 页签栏 + 左侧菜单始终可见且不被遮挡 | 遮罩盖住顶部茶色/全局导航 |
| 关闭行为 | 收起抽屉，露出完整原列表，不丢失查询条件 | 切换为分栏视图 |

**层级基准（对应 `element.scss`）**：`.is-drawer.el-overlay { top: 94px; height: calc(100% - 94px); background: rgba(0,0,0,0) }`。抽屉覆盖从页面标签栏下方开始，不遮挡全局顶部 94px；遮罩仅覆盖内容区，浅灰半透明 + 抽屉左侧阴影形成层级。

## 2. 仓库 Vue SFC 写法（形态 A）

- 直接使用 Element Plus `el-drawer`，不手写 `div` 模拟抽屉：
  - `direction="rtl"`（默认右侧滑出）
  - `modal-class="drawer-container"`（与 `CustomerInfo.vue` / `liaison.vue` 一致）
  - `:with-header="false"`（详情类抽屉自绘头部；表单类按同模块写法）
  - `size`：按模块取真实值，不统一写死 —— 联系人/客户详情 `size="920"`，客户表单约 `470px`，工单表单约 `950px`，详见 `design-tokens.md`
- 抽屉内只写内容区；列表与分页保持原组件结构，不因抽屉打开而改布局。
- 深色主题覆盖 `--el-drawer-bg-color` 等 Element Plus 变量，不新建平行 `div` 体系。

## 3. 独立 HTML 预览 / 原型写法（形态 B）

- 外壳仍整份复用 `assets/zhuge-global-shell.html`（原封不动，只调整菜单展示内容）；抽屉作为**内容区内的绝对定位浮层**，不嵌在 flex 行内。
- 固定结构顺序：完整列表容器 → `.drawer-mask`（`position:absolute; inset:0; z-index:10`）→ `.detail-panel`（`position:absolute; top:0; right:0; bottom:0; z-index:11; width:920px; max-width:calc(100% - 60px)`）。
- 内容区容器设 `position: relative`，保证抽屉与遮罩相对内容区定位而非整个视口。
- 抽屉左侧仅一层边界：浅色 `1px solid var(--border)` + 向左投影；深色 `border-left: transparent` + `boxShadowDrawerRight`（见 `references/dark-theme.md` §1），不硬编码新色值。
- 抽屉内部内容平铺，禁止再套带底色标题栏、外框与阴影的分组卡片（避免「二层抽屉」观感）；深色写法见 `references/dark-theme.md` §3.1。
- 必须保留「点击 × 收起抽屉露出完整列表」的交互，便于核对悬浮层级。
- 抽屉内详情规范沿用 `product-ui.md` §3.5：操作用文本链接（删除红色）、状态标签紧跟标题、图片显示缩略图并绑定预览工具。

## 4. 边界区分

- **在线客服工作台**（`product-ui.md` §9）是常驻两栏/三栏工作台，不是抽屉，允许并排。
- **复杂筛选浮层**（`product-ui.md` §5）锚定右上筛选按钮、不覆盖整列表，与右侧抽屉不同。
- 除上述明确模式外，凡「详情/表单从右侧滑出」一律按本文件悬浮覆盖呈现。

## 5. 生成约束

- 禁止把详情抽屉与列表并排分栏。
- 禁止缩窄列表来给抽屉腾位置。
- 禁止遮罩覆盖全局顶部栏或左侧菜单。
- 禁止用普通 `div` 模拟替代仓库中的 `el-drawer`（形态 A）。
- 禁止遗漏关闭还原列表的交互（形态 B）。
- 禁止在抽屉内叠加嵌套外框、灰底标题条或内部阴影，形成「二层抽屉」观感。
