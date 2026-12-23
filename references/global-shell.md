# 全局外壳强制约束（诸葛盘 · 全局外壳）

> 适用：任何通过 `zhuge-ui` 生成的界面、独立 HTML 预览页、原型、演示页、报表页。
> 唯一权威来源：`assets/zhuge-global-shell.html`（标题「诸葛盘 · 全局外壳」，v1.1，339 KB，零依赖单文件）。
> 校准依据：代码库 `HomeView.vue` / `AsideMenu.vue` / `HeaderRightInfo.vue` / `variable.scss` / `reset.scss` / `common.scss` / `func.ts`，线上 `index-4fff9a14.css` + `iconfont-313a2875.woff2`（1389 字形），以及 1910×914 K1 实机截图逐像素比对。

## 1. 硬约束（最高优先级）

**生成界面时全局外壳必须使用 `assets/zhuge-global-shell.html` 整体复用，不得重画、仿造、裁剪或另写一份。**

- 只允许根据功能**调整菜单展示的内容**：当前高亮业务域、二级菜单展开/折叠的分组、选中菜单项、页签标题与数量，以及 `#app-content` 内容区 HTML。
- **其它一切保持原封不动**：文件内 CSS、HTML 结构、尺寸、颜色、Logo、图标、字体、圆角、间距、滚动条、阴影、页签样式、头部工具栏、状态条、主题变量、内嵌 base64 资源、`ZhugeShell` API 实现，均不得增删改。
- 外壳与业务内容分离：业务代码只往 `#app-content` 插入 HTML，或调用 `ZhugeShell.setContent()` / `setPage()`；不得在业务代码里写 `<header>`、`.aside-menu`、`@font-face` 或覆盖外壳样式。
- 若输出 Vue SFC（形态 A），外壳由 `HomeView.vue` 原生提供，业务页面只写内容区；本文件约束形态 B（独立 HTML）。两种形态都以「外壳不可变」为前提。

## 2. 唯一允许变更清单

| 可变更项 | 变更方式 | 边界 |
|---|---|---|
| 当前业务域高亮 | `ZhugeShell.setActiveMenu()` / `setPage({rail})` 或 `state.activeRail` | 只能在 `MENU_DATA` / `MENU_BOTTOM` 现有 key 中切换，不新增业务域、不改文案 |
| 二级菜单展开组 | `state` 中分组的 `open` 标记 | 只能使用现有分组与子项，不自造菜单文案 |
| 选中菜单项 | `state.activeMenu` | 现有子项 label |
| 页签 | `state.tabs` / `state.activeTab` / `setPage({title})` | 标题文字随功能变化，样式与几何不变 |
| 内容区 | `#app-content` 内 HTML、`setContent()` / `setPage({content})` | 不覆盖外壳 CSS，不引入全局 `*`/`body`/`html` 选择器 |
| 主题 | `ZhugeShell.setTheme('light'|'dark')` / `setColor()` | 只用内置 API，不改 CSS 变量定义 |

## 3. 禁止清单

- 禁止重画头部、左侧一级图标栏、二级菜单卡、页签栏、刷新按钮、右侧工具栏。
- 禁止修改任何几何值：外框 `border-radius: 6px`、外边距 9/9/10、左白卡 `x=9..288`、`y=52..903`、绿缝 `x=289..298`、内容卡 `x=299..1900`、`y=78..903`、页签白块 `x=299..406`、`y=52..77`、一级项盒 65px、二级菜单行高 40px、footer 分隔线 `y=861`。
- 禁止更换主色 `#4C7943`、选中项底色 `#EDF1EC`、Logo 白色字标（内嵌 PNG，白色 bbox `(53,5)-(224,46)`）、11 个实机一级栏图标、线上 iconfont、以及任何主题色/暗色变量。
- 禁止增删一级栏最底部的收起按钮（系统没有）、禁止改菜单区滚动条（系统无可见滚动条）、禁止给 `header-top` 加下边框（会多一条横线）、禁止加 active 白块下拉箭头。
- 禁止改动 `min-width: 1000px`、暗黑主题适配（`body.dark-filter`）、`--el-box-shadow-dark` 抽屉阴影规范与滚动条规范。
- 禁止把外壳拆成多个文件、抽成组件库、或用 CDN 替换内嵌字体/图片；必须保持单文件零依赖。

## 4. 用法

1. 复制 `assets/zhuge-global-shell.html` 整份为输出文件。
2. 只改 `state` 初值或调用 `ZhugeShell` API 设置菜单/页签/内容：
   ```js
   ZhugeShell.setPage({
     title: '联系人',
     rail: '客户通',
     menu: '联系人',
     content: '<div class="toolbar">...</div>'
   });
   ZhugeShell.setContent(html);
   ZhugeShell.setTheme('light'); // 'dark'
   ```
   可用 API：`setPage` / `setContent` / `setTheme` / `setColor` / `setTitle` / `setActiveMenu` / `getState`。
3. 内容区 `#app-content` 是唯一插入点；业务样式写在内容 HTML 自带 `<style>` 且限定作用域，不覆盖外壳类名。

## 5. 1:1 校准基准（1910×914）

| 项 | 基准值 |
|---|---|
| 主色 | `#4C7943` |
| 外框 | `border-radius: 6px`；padding 上 0 / 左右 9 / 下 10 |
| 顶栏 | `header-top` 52px（无下边框）；`header-bottom` 26px |
| 左白卡 | `x=9..288, y=52..903`，圆角 `0 4px 4px 4px` |
| 绿缝 | `x=289..298` |
| 内容卡 | `x=299..1900, y=78..903`，圆角 `0 4px 4px 4px` |
| 页签白块 | `x=299..406, y=52..77` |
| 一级栏 | 项盒 65px；图标 30px；图标 `y=66..84`、文案 `y=92..102`（active 项） |
| 二级菜单 | 行高 40px、字号 14px；高亮块 `#EDF1EC`；footer 线 `y=861` |
| 字体 | 线上 `iconfont-313a2875.woff2` 内嵌（1389 字形） |

## 6. 校验

`scripts/check_skill.py` 会校验：外壳文件存在与关键结构、内嵌字体/图标、`ZhugeShell` API、`#app-content`、`min-width: 1000px`、无 `header-top` 下边框、无底部收起按钮、菜单滚动条隐藏，以及 `SKILL.md` / 本文件的硬约束文本。修改外壳任何 CSS 后必须重新跑校验并重新与 K1 实机截图逐像素对照。
