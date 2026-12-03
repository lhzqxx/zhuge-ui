# 诸葛营销云前端规范（仓库校准版）

> 校准仓库：`zhugepan`，commit `edc695cfce2a3ae77d7deefc0ca115fedcf924db`，2026-12-02。
> 冲突处理：仓库真实配置 > 本文件 > Element Plus 官方默认。

## 1. 项目事实

| 项 | 仓库值 |
|---|---|
| 项目名 | `baiyan` |
| 包管理 | Yarn workspaces，主项目使用 `yarn.lock` |
| 构建 | Vite 4，开发端口 9000 |
| Vue | `^3.3.4` |
| Element Plus | `^2.11.5`，全量注册，中文语言包 |
| TypeScript | `~5.2.0` |
| 状态管理 | Pinia 2 + `pinia-plugin-persistedstate`，存储到 `sessionStorage` |
| 表格 | 仓库历史存在 ag-grid 31、vxe-table 4.6、Element Plus Table；新增/重构统一使用 `vxe-grid` |
| 样式 | SCSS，Vite 自动注入 `@/assets/scss/variable.scss` |

常用命令：

```bash
yarn dev:vite
yarn type-check
yarn lint
yarn format
yarn test
yarn build
```

## 2. 路径别名

| 别名 | 路径 |
|---|---|
| `@` / `@parent` | `src/` |
| `@views` | `src/views/` |
| `@comp` | `src/components/` |
| `@assets` | `src/assets/` |
| `@stores` | `src/stores/` |
| `@utils` | `src/utils/` |
| `@mixins` | `src/mixins/` |
| `@public` | `public/` |
| `@plugins` | `src/plugins/` |
| `@direc` | `src/directives/` |

## 3. 代码规范

依据仓库根目录 `代码规范.md`：

- 文件夹：全小写，连字符连接。
- Vue 文件：大驼峰；JS/SCSS/HTML：小驼峰。
- 变量、函数：小驼峰；常量：全大写下划线。
- Router `path`：全小写连字符；`name`：大驼峰，通常与文件名一致。
- CSS 类名：全小写连字符，禁止下划线与无意义缩写。
- `v-for` 必须绑定 `:key`；不要在同一元素上同时使用 `v-if` 与 `v-for`。
- 重复两次及以上的代码块抽离为函数或组件。
- Props 有默认值时完整声明 `type` 与 `default`。
- 模板中减少逻辑，优先使用 `computed`。
- 注释尽量说明功能、参数与关键分支；临时逻辑使用 `// TODO`。

Prettier 配置：2 空格、双引号、`printWidth: 100`、无尾逗号、`semi: auto`。

规范与现状差异：规范文档建议避免 `scoped`，但现有公共组件大量使用 `scoped`。新增代码优先遵循规范文档，同时与所在页面保持一致；不要为统一风格批量改写历史组件。

## 4. 主题与样式

- 主主题色：`$primary: #0583F8`；CSS 变量 `--color-primary`；Element Plus 变量 `--el-color-primary`。
- 百雁新主题色：`$baiyan-blue: #3149E5`，不要与主主题色混用。
- 常用变量：`$font-color1`、`$font-color2`、`$color-border`、`$color-bg`、`$color-divider`。
- SCSS 可直接使用 `variable.scss` 中的变量，无需每个文件重复导入。
- 不直接全局修改第三方组件样式；需要覆盖时增加自定义类名。
- 现有页面大量使用 `flex`、`font-color1`、`color-usual-blue`、`w100`、`h100`、`over-hide` 等全局类，优先复用。

## 5. 页面结构模式

> 产品真实外壳、业务域、列表/工单/客服/抽屉/筛选浮层等布局与交互，以 `product-ui.md` 为准；本文件负责代码规范、组件 API、请求、权限与主题变量。`PageTitle` / `TableSearch` 是可复用代码组件，不代表必须采用传统标题条或搜索区外观。

典型列表页：

```text
PageTitle
└── page-main
    ├── TableSearch / table-action
    ├── 表格（新增/重构统一使用 vxe-grid）
    └── Pagination
```

典型编辑抽屉：

```text
el-drawer(:destroy-on-close="true", :with-header="false")
└── .drawer
    ├── .drawer-top（标题、关闭、保存）
    └── .drawer-main
        └── el-form(label-position="top")
```

## 6. 团队组件

全局注册入口：`src/components/common/index.ts`。常用组件：

| 组件 | 用途 | 关键 API |
|---|---|---|
| `PageTitle` | 页面标题、排序、导入导出 | `title`、`showSort`、`sortOptions`、`sortValue`、`showImportExport`；事件 `sortChange`、`clickExport` |
| `TableSearch` | 查询区展开/收起 | 插槽 `input`、`button` |
| `Pagination` / `CommonPagination` | 分页 | props `current`、`size`、`total`、`layout`；事件 `update:current`、`update:size`、`current-change`、`size-change`、`handleChange` |
| `MultipleSelect` | 复选下拉 | props `list`、`modelValue`、`labelKey`、`valueKey`、`allCheckedLabel`；事件 `update:modelValue` |
| `FieldsCustomer` | 客户动态字段 | props `value`、`type`（`form` / `search`）；事件 `update:value` |
| `Tag` | 可关闭标签 | props `name`、`width`、`maxWidth`、`closeable`、`param`；事件 `close` |
| `AgGrid` / `AgGridVueComp` | 历史 ag-grid 封装，仅维护旧页面 | 新增/重构表格不得使用 |
| `TreeSelectCustom` | 树选择 | 复用于客户字段与级联场景 |
| `SelectorWidthAdd` | 带新增的选择器 | 复用于字典与类型配置 |
| `AddOrder` / `AddWorkOrder` | 工单表单 | 优先复用，不另造工单表单 |
| `CustomerForm` | 客户表单 | 优先复用，不另造客户表单 |

组件可直接使用全局注册名；新页面也可从 `@comp/common/xxx.vue` 显式导入，遵循所在页面风格。历史 ag-grid 封装不属于新表格推荐方案。

## 7. 表格选型

- 新增或重构表格统一使用 `vxe-grid`，适用于客户、工单、看板、内容中心及简单后台页面。
- 历史 `ag-grid-vue` / `AgGrid` / `el-table` 允许保留，但本次未触及时不强制迁移。
- 改动历史表格时，必须同步迁移为 `vxe-grid`，不得在旧表格上继续叠加功能。
- 参考 `src/views/building-tool/ArticleManagement.vue` 的 `vxe-grid` 模式，并读取 `overrides/vxe-grid.md`。
- 分页优先使用团队 `Pagination`，不要直接复制 `el-pagination` 配置。

## 8. 请求与接口

- 接口地址集中在 `src/utils/api.ts`，通过 `$api` 访问。
- 请求方法集中在 `src/utils/axios.ts`：`$httpGET`、`$httpPOST`、`$httpDownload` 等。
- 请求拦截器统一携带 Token、租户、版本、客户端标识；不要在业务组件重复拼接请求头。
- 401 由拦截器统一处理；业务组件聚焦 loading、空数据与错误提示。
- 禁止在组件内写死接口地址或新建 Axios 实例。

## 9. 权限与业务文案

- 按钮权限：`import { $handleButton } from "@utils/util.js"`，使用 `$handleButton("permission_code")`。
- 租户权限：`handleButtonTenant`；菜单权限：`handleMenu`。
- 客户相关名称与文案：从 `useBasicStore().callLabel` 读取，例如 `label_customer_name`、`label_company_name`。
- 不硬编码“客户”“公司”等可配置业务文案。

## 10. 已知注意点

- 历史代码存在 `any`、`console.log`、混合引号等现象；不要复制到新代码。
- 客服主页面 `src/views/im/Service.vue` 体积很大，修改前先定位具体区块，避免整文件重写。
- 公共组件可能是 Options API；新页面可使用 `<script setup lang="ts">`，但调用方式必须匹配组件实际 API。
