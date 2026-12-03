# 选择器团队覆盖规则

## 选型

| 需求 | 优先组件 |
|---|---|
| 普通单选/多选 | `el-select` |
| 复选下拉、全选 | `MultipleSelect` |
| 客户动态字段 | `FieldsCustomer` |
| 树形/级联 | `TreeSelectCustom` 或 `el-cascader` |
| 带新增的选择器 | `SelectorWidthAdd` |

## 必须执行

- 明确 `v-model` 值类型与选项字段。
- 按需设置 `clearable`、`filterable`、`collapse-tags`、`placeholder`。
- 异步选项处理 loading 与空数据。
- 选项优先来自 `$api` 或仓库字典，不硬编码业务枚举。
- 客户字段名称与选项使用 `callLabel` 和动态字段配置。

## 禁止

- 禁止在多个页面复制同一份字典映射。
- 禁止忽略空值、禁用状态与权限。
- 禁止用 `any` 描述选项列表。
