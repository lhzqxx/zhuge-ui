# vxe-grid 团队规则

## 适用场景

所有新增或重构的表格页面，包括客服、客户、工单、看板、内容中心与简单后台页面。历史实现可参考 `src/views/building-tool/ArticleManagement.vue`，但不得沿用历史表格技术。

## 实现模式

- 使用 `vxe-grid`，列配置通过 `gridOptions.columns` 提供。
- 使用 `v-bind="gridOptions"` 合并配置。
- 自定义列使用具名插槽，例如 `#titleDefault="{ row }"`。
- 远程排序使用 `sort-config.remote` 与 `@sort-change`。
- 拖拽排序使用 `v-sortable-table:tableRef="tableRef"` 指令。
- 分页使用团队 `Pagination`。

## 必须执行

- 表格高度使用 `height="100%"`，由父容器控制。
- 长文本使用 `show-overflow` 与 tooltip。
- 操作列按钮使用 `$handleButton` 控制。
- 请求使用 `$api` 与 `$httpPOST`。

## 禁止

- 新增/重构表格禁止使用 `ag-grid-vue`、`AgGrid` 或 `el-table`；统一使用 `vxe-grid`。
- 不强制迁移本次未触及的历史表格；改动历史表格时必须同步迁移为 `vxe-grid`。
- 禁止脱离现有页面直接复制整套 vxe 配置。
