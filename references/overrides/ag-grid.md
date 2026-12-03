# ag-grid 历史页面规则

## 适用范围

仅用于理解和维护仓库中已有的 `ag-grid-vue` / `AgGrid` 页面，不适用于新增或重构表格。

## 强制规则

- 新增或重构表格统一使用 `vxe-grid`，读取 `vxe-grid.md`。
- 只修改查询、权限、文案等非表格逻辑时，可保留历史表格，不强制迁移。
- 改动历史表格结构、列配置、交互或数据逻辑时，必须同步迁移为 `vxe-grid`。
- 不得在历史 ag-grid 表格上继续叠加新功能。

## 历史 AgGrid 封装 API

仅供阅读旧代码使用：

| 类型 | 名称 | 说明 |
|---|---|---|
| prop | `columnDefs` | 列配置 |
| prop | `rowData` | 行数据 |
| prop | `table_height` / `table_width` | 表格尺寸 |
| prop | `showCursor` | 是否显示手型 |
| prop | `sortField` / `sortType` | 排序字段与方向 |
| prop | `animateRows` / `rowDragManaged` | 行动画与拖拽 |
| prop | `agTypeTable` | 多表格场景标识 |
| event | `rowClick` | 行点击 |
| event | `onSortChanged` | 排序变化 |

## 禁止

- 禁止新增 `ag-grid-vue` 或 `AgGrid` 表格。
- 禁止以“保持同模块一致”为由在新增/重构表格中使用 ag-grid。
