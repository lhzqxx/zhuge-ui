# 仓库校准记录

## 校准信息

- 仓库：`http://gitlab.k1.xiquess.com/zhaohainan/zhugepan.git`
- 校准日期：2026-12-02
- 校准提交：`edc695cfce2a3ae77d7deefc0ca115fedcf924db`
- 校准方式：浅克隆只读分析，未修改仓库文件。
- skill 版本：v1.5.13

## 已读取文件

| 类别 | 文件 |
|---|---|
| 项目配置 | `package.json`、`tsconfig.app.json`、`vite.config.ts`、`.eslintrc.cjs`、`.prettierrc.json` |
| 规范文档 | `代码规范.md`、`README.md` |
| 主题样式 | `src/assets/scss/variable.scss`、`src/assets/scss/element.scss` |
| 启动与全局能力 | `src/main.ts`、`src/components/common/index.ts` |
| 公共组件 | `Pagination.vue`、`TableSearch.vue`、`Input.vue`、`MultipleSelect.vue`、`Tag.vue`、`PageTitle.vue`、`FieldsCustomer.vue`、`AgGrid.vue`、`AgGridVue.vue` |
| 请求与权限 | `src/utils/api.ts`、`src/utils/axios.ts`、`src/utils/util.js` |
| 业务页面 | `src/views/building-tool/ArticleManagement.vue`、`src/views/customer/Customer.vue`、`src/views/order/OrderManage.vue`、`src/views/im/Service.vue`、`src/views/dashboard/order.vue` |
| 业务组件 | `AddWorkOrder.vue`、`CustomerForm.vue`、`src/mixins/agGrid.js` |
| 全局外壳（v1.4.0 补读） | `src/views/HomeView.vue`（`.layout.home-layout-container`、`.header-top`、`.header-left`、`.header-status`、`.header-bottom`、`.aside`）、`src/components/layouts/AsideMenu.vue`、`src/components/layouts/HeaderRightInfo.vue` |

## 校准结论

1. 确认 Vue 3 + Element Plus + TypeScript 技术栈。
2. 确认仓库历史表格为 ag-grid、vxe-grid、el-table 共存；自 skill v1.1.0 起，团队规定新增/重构表格统一使用 `vxe-grid`，不强制迁移未触及的历史表格。
3. 确认团队公共组件、请求层、权限与 Store 是强制复用项。
4. 确认主题色 `#0583F8` 与 SCSS 自动注入机制。
5. 确认代码规范与 Prettier 配置。
6. 确认客服、客户、工单页面的真实布局与交互模式。
7. 确认左侧导航 ≈ 290px、顶栏 + 标签栏 ≈ 94px、表格行高 ≈ 40px、控件 ≈ 32px 等实机量级，写入 `design-tokens.md`。
8. 确认抽屉宽度不统一：客户类窄抽屉 ≈ 470px，工单类宽抽屉 ≈ 950px。
9. 确认全局外壳真实链路（v1.4.0）：`HomeView.vue` 组装 `.header-top`（租户名取 `userData.tenantName`、多租户遍历 `company_list`、状态条按 `authIM`/`authCC`/`authOD`）、`.header-bottom`（`pageTabs` + `currentPath`）、`.aside`；`AsideMenu.vue` 的两级菜单数据来自 `BasicStore().menuList`，折叠由 `menuCollapse` 控制，客户/公司文案取 `sysLabel.label_customer_name` / `label_company_name`；`HeaderRightInfo.vue` 提供信号/消息/任务中心/下载中心/帮助中心。头部与左侧菜单原生复用，禁止重造。

## 后续维护

仓库更新后按以下流程增量校准：

1. 拉取最新提交，记录新的 commit。
2. 检查 `package.json`、主题变量、公共组件 API 是否变化。
3. 抽查新增/重构页面是否统一使用 `vxe-grid`；历史表格仅在不属于本次改动范围时保留。
4. 更新 `team-conventions.md` 与对应 override。
5. 产品改版或新增页面模式时，重新采集对应截图，更新 `assets/screenshots/README.md` 与 `design-tokens.md` 的实机度量。
6. 升级 `SKILL.md` 的 `metadata.version`。
7. 运行 `scripts/check_skill.py`，重新打包并升级交付文件版本号。

## 产品界面校准

- 2026-12-02 在 `manager.zhugepan.com` 的「K1测试租户」登录后实际浏览。
- 已观察：我的站点、客户列表、复杂筛选浮层、新增客户抽屉、我的工单/所有工单、在线客服工作台、新建工单模板卡片、默认模板工单抽屉，以及全部左侧业务域菜单。
- 结论写入 `product-ui.md`：全局外壳、业务域信息架构、标准列表、行内筛选、复杂筛选、工单中心、抽屉表单、客服工作台、状态语义与视觉习惯。
- v1.3.0 追加视觉资产：`assets/screenshots/` 下 8 张实机截图（行内筛选列表、客户列表、复杂筛选、客户抽屉、工单中心、模板卡片、客服工作台、工单抽屉）+ `assets/screenshots/README.md` 索引与使用约束；`references/design-tokens.md` 汇总 SCSS 变量与实机度量。
- v1.5.7 追加深色主题规范：固化 2026-12-21 评审确认的深色令牌，重点修正深色表格底部合计行沿用浅黄底导致看不清的问题；写入 `references/dark-theme.md`。
- v1.5.8 深色配色改为 Ant Design 5 `theme.darkAlgorithm` 官方 Design Token（`colorBgLayout #000000`、`colorBgContainer #141414`、`colorBgElevated #1f1f1f`、`colorBorder #424242`、`colorBorderSecondary #303030`、`colorText rgba(255,255,255,0.85)`、`colorPrimary #1668dc`、强调蓝 `#65a9f3`、`colorBgMask rgba(0,0,0,0.45)`）；深色合计行同步改为 `#1f1f1f` / `rgba(255,255,255,0.85)` / 上边框 `#424242` / 数字 `#65a9f3`。仓库 SCSS 深色变量尚未定义，形态 A 落地标注「待仓库确认」。
- v1.5.14 固化「诸葛盘 · 全局外壳」为唯一强制模板：新增 `assets/zhuge-global-shell.html`（1:1 校准版，内嵌线上真实 `iconfont.woff2` 1389 字形 + 实机抠出的 11 个一级栏图标 + 白色 Logo），删除旧 `assets/zhuge-shell-preview.html`；新增 `references/global-shell.md` 定义硬约束——生成界面必须整份复用此外壳，**只允许按功能调整菜单展示的内容**（高亮业务域、展开分组、选中项、页签标题、`#app-content`），CSS/尺寸/配色/Logo/图标/字体/圆角/滚动条/页签样式/头部工具栏/主题变量/`ZhugeShell` API 一律原封不动。同步更新 `SKILL.md`（description、硬约束章节、意图路由、输出要求、检查清单）、`product-ui.md` §1.3、`el-drawer.md` 与 `check_skill.py` 校验。校准基准：1910×914 逐像素比对（外框 6px 圆角、左白卡 x=9..288 y=52..903、绿缝 289..298、内容卡 x=299..1900 y=78..903、页签白块 x=299..406 y=52..77、一级项盒 65px、图标 y=66..84 / 文案 y=92..102、footer 线 y=861、主色 `#4C7943`）；并修正旧版 logo 未居中、一级栏图标与文案间距/居中、页签上方多余横线、菜单滚动条与一级栏底部多余按钮。
- v1.5.13 按真实系统线上 `index.css` 补齐抽屉阴影规范：`.el-drawer` 沿用 `--el-box-shadow-dark`（`0px 16px 48px 16px #00000014, 0px 12px 32px #0000001f, 0px 8px 16px -8px #00000029`）黑色扩散阴影，无左边框、无白色发光；`.is-drawer.el-overlay` 背景 `rgba(0,0,0,0)` 透明无暗化。修正 v1.5 原型此前 `box-shadow: none` + 白色遮罩的偏差；写入 `design-tokens.md` §1.4、`dark-theme.md` §3.3、`SKILL.md` 检查清单与 `check_skill.py`。
- v1.5.12 按真实系统线上 `index.css` 补齐滚动条规范：全局 `12px`（thumb 实际 8px、圆角 8px、2px 透明边 + `background-clip: content-box`），浅色 thumb `#e6e8ea` / hover `#888`，暗黑 thumb `#292929` / hover `#373737` 并声明 `color-scheme: dark`；输入框内部 6px 细滚动条，ag-grid/vxe 虚拟区隐藏原生滚动条。写入 `design-tokens.md` §1.5 与 `dark-theme.md` §3.2，避免静态原型出现浏览器默认浅色滚动条。整体暗黑配色方案仍为 Ant Design 5 版，真实系统版对照原型见 `deliverables/contact-detail-customer-info-v1.5-system-dark.html`，待确认后再替换。
- v1.5.11 校准暗黑抽屉竖 Tab 菜单与内容区区分：菜单底色 `#141414`（比内容 `#1f1f1f` 沉一档）+ 右侧 `1px solid #303030` 细分割线，激活项背景与内容区同色形成连贯；既避免与内容糊成一片，也不引入亮框/阴影导致的「二层抽屉」观感。更新 `references/dark-theme.md` §3.1 与 `SKILL.md` 检查清单。
- v1.5.10 校准暗黑抽屉内部平铺：去掉分组灰底标题条与四周亮边框、竖 tab 栏右边框与异底色、客户卡片 `#424242` 亮框与阴影；底层内容区边框降为 `#303030`。仅保留 Drawer 自身一层微弱阴影，消除「抽屉里套抽屉」观感；写入 `references/dark-theme.md` §3.1 与 `references/overrides/el-drawer.md`，`check_skill.py` 增校验。
- v1.5.9 按 Ant Design 官方 Drawer 暗色截图校准抽屉阴影：`boxShadowDrawerRight` 的 `0.08/0.12/0.05` 是 `getShadowColor` 系数，须乘 `colorShadow rgba(255,255,255,0.2)`，实际为 `rgba(255,255,255,0.016/0.024/0.010)`；抽屉左侧不加亮色边框。修正深色下「翻白」光晕。
- v1.5.6 追加抽屉呈现校准：核对 `CustomerInfo.vue` / `liaison.vue` 的 `el-drawer` 配置与 `element.scss` 的 `.is-drawer.el-overlay { top: 94px }`，确认侧滑抽屉一律悬浮覆盖完整列表（含遮罩层，不并排分栏、不遮挡全局顶部与左侧菜单），独立 HTML 预览同样遵守；规则写入 `references/overrides/el-drawer.md` 与 `product-ui.md` §3.6。
- 截图仅作视觉基准，含 K1 测试租户示例数据，不得作为真实业务数据引用；2026-12-02 已确认不做打码，按原样随 skill 分发。
- 仅记录界面结构与样式规则，不保存账号、密码、Cookie、Token 或含凭据截图。

## 访问与安全

- Git 凭据由本机 Git Credential Manager 管理，不写入 skill 文件。
- 不在对话或 skill 中保存账号、密码、Token。
- 校准只读取仓库，不提交、不推送、不修改业务代码。
- 产品浏览只做导航与只读交互，不提交表单、不新增/删除业务数据。

## 冲突处理

- 仓库真实配置优先。
- 仓库未规定时，使用 `team-conventions.md`。
- 团队规范未覆盖时，使用 Element Plus 官方默认。
- 无法确认时，输出降级方案并标注「待仓库确认」。
