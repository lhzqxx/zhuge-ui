# 诸葛盘 Design Token 与布局度量

> 来源 A：`src/assets/scss/variable.scss`、`src/assets/scss/element.scss`（仓库校准，提交 `edc695cfce2a3ae77d7deefc0ca115fedcf924db`）。
> 来源 B：2026-12-02 在 `manager.zhugepan.com`「K1测试租户」实机截图（`assets/screenshots/`），视口 1699×854。
> 优先级：**颜色与控件变量以仓库 SCSS 为准；布局尺寸与视觉密度以实机截图为准**。两者冲突时按各自层级生效，不互相覆盖。
> 约束：所有数值用于「生成页面时对齐现有产品」，不是新建设计系统。禁止把本文件的值硬编码进代码，必须引用已有 SCSS / CSS 变量。
> 深色主题：本文件主表为浅色基准；深色令牌与合计行、抽屉适配见 `references/dark-theme.md`。

## 1. 颜色

### 1.1 主题与品牌

| 语义 | 变量 | 值 | 用途 |
|---|---|---|---|
| 主色 | `$primary` / `$blue` / `--color-primary` / `--el-color-primary` | `#0583F8` | 主按钮、链接、激活态、焦点 |
| 主色浅 | `$blue1` | `#4998FA` | 悬停/浅色变体 |
| 主色中 | `$blue2` | `#3D86E1` | 次级蓝 |
| 主色深 | `$blue3` | `#1845CC` | 深蓝按钮/品牌文字（实机主按钮偏深蓝，见待确认项） |
| 百雁蓝 | `$baiyan-blue` | `#3149E5` | 另一套主题蓝，谨慎混用 |
| 主色 20% 底 | `$active-bg` / `--color-primary-bg-menu-active` | `rgba(5,131,248,0.2)` | 激活菜单浅蓝底 |
| 主色 5% 底 | `--color-primary-bg-tab-active` | `rgba(5,131,248,0.05)` | 当前页签底 |
| 整体浅蓝底 | `--color-primary-bg-all` | `#F1F7FE` | 内容区极浅蓝背景 |

### 1.2 语义色

| 语义 | 变量 | 值 | 实机对应 |
|---|---|---|---|
| 成功/已解决 | `$green` | `#26BA09` | 绿色圆点 + 绿字 |
| 警告 | `$yellow` | `#F19204` | 提示/警告图标 |
| 危险/紧急/必填 | `$red` | `#F60E0E` | 红色描边胶囊、红色文字链接、必填星号 |
| 表单错误边框 | `$color-border-input-error` | `#EB2B2B` | 校验失败 |
| 未受理/禁用 | `$color-disabled` | `#CCC` | 灰点、灰字、禁用态 |
| 待处理/处理中 | 主色 | `#0583F8` | 蓝色圆点 + 蓝字 |

### 1.3 文字与中性色

| 变量 | 值 | 用途 |
|---|---|---|
| `$font-color1` / `--color-text-333` | `#333` | 主文字、表格正文 |
| `$font-color2` / `$grey` | `#666` | 次级文字 |
| `$font-color3` | `#888` | 辅助文字 |
| `$font-color4` | `#999` | 占位符/描述 |
| `$font-color59` | `#595959` | 中等强调 |
| `$font-des` / `$baiyan-gray` | `#949BA7` | 描述文字 |
| `$baiyan-black` | `#303241` | 深色标题 |
| `$font-color1c` | `#1C1C1C` | 深黑文字 |
| `$font-color4E` | `#4E6EF2` | 链接蓝（另一套） |
| `$color-border` / `--color-border` / `--el-border-color` | `#EBEBEB` | 边框、分隔线 |
| `$color-bg` | `#EFF1F5` | 页面/内容底色 |
| `$color-divider` | `#E5E5E5` | 分隔栏 |
| `$color-toast` | `#D0D0D0` | 提示语、搜索框 |
| `--color-table-header-bg` | `rgba(250,250,250,1)` | 表格表头浅灰 |
| `$tipBlack` | `rgb(65,70,76)` | Tooltip 背景 |

### 1.4 阴影

| 变量 | 值 | 用途 |
|---|---|---|
| `$shadow-common` | `0 0 6px 1px #BBB` | 默认阴影 |
| `$shadow-wrap` | `0 0 6px 2px #CCC` | 内容区外框 |
| `$shadow-multiple` | `0 3px 4px 0 #BBBBBB` | 批量操作浮层 |
| `$shadow-company` | `0 0 10px 1px $blue` | 选择租户 |
| `$shadow-login` | `0 0 18px 8px #1C47BB` | 登录框（仅登录页） |
| `--el-box-shadow-dark` | `0px 16px 48px 16px #00000014, 0px 12px 32px #0000001f, 0px 8px 16px -8px #00000029` | 真实系统 `.el-drawer` 默认阴影（黑色扩散，无左边框、无白色发光） |

真实系统抽屉遮罩 `.is-drawer.el-overlay` 为 `rgba(0,0,0,0)`（透明，仅拦截点击、不使背景变暗）。

### 1.5 滚动条（真实系统线上 `index.css` 原值）

独立 HTML 预览与真实系统必须一致，禁止使用浏览器默认浅色滚动条：

```css
::-webkit-scrollbar { width: 12px; }
::-webkit-scrollbar:horizontal { height: 12px; }
::-webkit-scrollbar-corner { background: transparent; }
::-webkit-scrollbar-thumb {
  background: #e6e8ea;
  border-radius: 8px;
  border: 2px solid transparent;
  background-clip: content-box;
}
::-webkit-scrollbar-thumb:hover { background: #888; }
```

输入框内部细滚动条：`width: 6px`，thumb 用 `var(--el-text-color-disabled)`、`border-radius: 5px`，track 用 `var(--el-fill-color-blank)`。
ag-grid 视口与 vxe 虚拟滚动区隐藏原生滚动条（`scrollbar-width: none`）。

## 2. 布局尺寸（实机 1699×854 视口）

- 独立 HTML 预览页与产品页面：`body` **最小宽度 1000px**（`min-width: 1000px`），窄视口由外层横向滚动承载，不压缩表格与工具栏。

| 区域 | 实测值 | 依据 |
|---|---|---|
| 顶栏 + 页面标签栏合计 | ≈ 94px | 与 `element.scss` 的 `.is-drawer.el-overlay { top: 94px }` 一致；外壳由 `HomeView.vue` 提供，不重造 |
| 左侧一级图标导航 | ≈ 55px 宽 | 截图 x=0–55 |
| 左侧二级文字菜单 | ≈ 235px 宽 | 截图 x=55–290 |
| 左侧导航合计 | ≈ 290px | 与 `element.scss` 弹窗 `left: 290px` 一致 |
| 折叠后左侧导航 | ≈ 100px | `.menu-collapse` 下弹窗 `left: 100px` |
| 内容区左右留白 | ≈ 16–20px | 页面外框浅青色边线内侧 |
| 页面标签栏单行 | ≈ 40–47px | 顶部第二行 |
| 列表页工具栏 | ≈ 60px 高 | 含 `+ 新增`、搜索、筛选、导出、设置 |
| 表格行高 | ≈ 40px | 客户列表连续行间距 |
| 表格表头 | ≈ 40px 高，浅灰底 | `--color-table-header-bg` |
| 底部分页栏 | ≈ 48px 高 | 「共 N 条 / 20条/页 / 页码」；总数为普通 span 不加粗（禁止 b/strong） |
| 页面外框 | ≈ 4px 极浅青色光晕 | 全局外壳，所有页面可见 |
| 客户表单抽屉 | ≈ 470px 宽（右侧约 28% 视口） | `03-customer-drawer.png` |
| 联系人/客户详情抽屉 | ≈ 920px 宽，悬浮覆盖列表，遮罩起于 `top: 94px` | `CustomerInfo.vue` / `liaison.vue` `size="920"`、`element.scss` |
| 工单表单抽屉 | ≈ 950px 宽（右侧约 56% 视口） | `07-ticket-drawer.png` |
| 复杂筛选浮层 | ≈ 690×210px，锚定右上筛选按钮 | `02-advanced-filter.png` |
| 模板卡片 | ≈ 275×100px，白底、浅灰蓝内容底 | `05-ticket-template.png` |

> 抽屉宽度**不统一**：客户类窄抽屉、工单类宽抽屉。生成前先看同模块截图。

## 3. 控件尺寸与形状

| 项 | 值 | 依据 |
|---|---|---|
| 菜单项高 | 46px | `--el-menu-item-height` / `--el-menu-sub-item-height` |
| 菜单分组标题 | 高 46px、行高 32px、字号 16px、字重 500 | `element.scss` |
| 弹窗内菜单项 | 高 32px、圆角 2px | `.el-popper .el-menu-item` |
| Select 宽度 | 200px | `--el-select-width` |
| 下拉/级联最大高 | 214px | `.el-select-dropdown__wrap` / `.el-cascader-menu__wrap` |
| 确认弹窗头部 | 54px 高，背景 `#F2F4F5` | `.message-box-confirm` |
| 确认弹窗内容 | 最小 128px，左右 34px | 同上 |
| 确认弹窗按钮区 | 56px 高，按钮间距 12px | 同上 |
| 按钮/输入框 | ≈ 32px 高 | 实机工具栏与表单 |
| 圆角 | 2–4px，偏直角 | `el-menu-item` 2px；实机按钮/卡片小圆角 |
| 描边 | 1px `#EBEBEB` | 边框统一 |
| 字体 | `-apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Helvetica Neue", Helvetica, Arial, sans-serif` | `$font` |
| 正文字号 | ≈ 14px（表格/表单） | 实机密度；标题 16px |

## 4. 视觉密度规则

- 高密度：表格行 40px、字段纵向紧凑排列、留白克制。
- 不使用大圆角卡片、渐变玻璃态、霓虹/发光效果、营销落地页大标题。
- 内容区以白色为主；表头浅灰；激活菜单浅蓝底 + 蓝字。
- 行操作用蓝色文字链接（编辑/传播），危险操作用红色（回收），低频操作收「更多」。
- 状态用圆点 + 文字或彩色胶囊，不自定义复杂徽标。
- 主操作固定在左，搜索/筛选/导出/设置固定在右。

## 5. 截图对照表

| 文件 | 看什么 |
|---|---|
| `assets/screenshots/00-inline-filter-list.png` | 行内筛选列表、开关状态列、文字链接操作列、分页 |
| `assets/screenshots/01-customer-list.png` | **全局外壳基准图**（头部 + 左侧菜单 + 页面标签，仅用于确认一致性，不用于重写）；页签、左右分置工具栏、固定操作列、表格密度 |
| `assets/screenshots/02-advanced-filter.png` | 复杂筛选浮层结构与锚定位置 |
| `assets/screenshots/03-customer-drawer.png` | 窄抽屉、标签在字段上方、动态字段类型 |
| `assets/screenshots/04-ticket-center.png` | 分类树 + 条件区 + 状态页签 + 空状态插画 |
| `assets/screenshots/05-ticket-template.png` | 模板卡片网格、居中搜索 |
| `assets/screenshots/06-service-workbench.png` | 工作台三栏骨架、会话面板页签、无会话状态 |
| `assets/screenshots/07-ticket-drawer.png` | 宽抽屉、两列表单、富文本工具栏、右上提交/暂存 |

索引与使用约束见 `assets/screenshots/README.md`。

## 6. 使用规则

1. 颜色一律引用 `variable.scss` / `:root` CSS 变量 / Element Plus 变量，不写死新色值。
2. 布局尺寸按上表量级还原，用 Flex/Grid 与百分比，不逐像素硬编码。
3. 组件尺寸优先复用 Element Plus 默认 + 仓库 `element.scss` 覆盖，不另起一套。
4. 生成前先读 `product-ui.md` 定页面模式，再读本文件对齐视觉密度。
5. 上表标注「实测 / 约 / ≈」的值为参考量级，不是精确规范。

## 7. 待确认项

- 实机顶部「查询」类主按钮呈深蓝，与 `$blue3 #1845CC` / `$baiyan-blue #3149E5` 接近；仓库未明确该按钮使用哪个变量。**标注「待仓库确认」，不要自行指定新色值。**
- 顶栏浅蓝渐变的具体色标未提取到，当前只用「很浅的蓝色渐变」描述。
- 页面外框浅青色光晕的具体色值未在 SCSS 中找到，按视觉描述还原即可。
- 抽屉宽度差异（客户 470px / 工单 950px）为实机测量，仓库侧未定位到统一配置；按模块分别还原。
