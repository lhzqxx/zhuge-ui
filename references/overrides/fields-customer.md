# FieldsCustomer 客户动态字段

## 用途

统一渲染客户自定义字段，覆盖文本、数字、日期、时间、选择、树与级联场景。客户表单与查询区优先复用。

## API

- prop `value`：字段配置对象，包含 `name`、`fieldType`、`conditions`、`cascadeContent` 等。
- prop `type`：`form` 或 `search`，默认 `form`。
- prop `disabled`、`promissFunType`、`promissIndex`、`treeSelectLimit` 等。
- 事件：`input`、`change`、`onBlur`、`onFocus`、`onUserNameChange`。

## 字段类型

| fieldType | 渲染 |
|---|---|
| 2 / 3 | 单行 / 多行文本 |
| 4 / 5 / 6 | 选择器，搜索模式支持多选 |
| 7 / 8 | 整数 / 两位小数 |
| 9 | 日期，表单为单日期，查询为日期范围 |
| 10 | 时间 |
| 11 | 树选择或级联 |
| 1 | 公司、客户、客服显示名称等特殊选择 |

## 规则

- 参考 `src/views/customer/Customer.vue` 的现有用法。
- 组件直接修改 `value.conditions`，不要假设标准 `v-model` 契约。
- 字段名称使用 `callLabel` 与动态字段配置，不硬编码。
- 不为每种字段类型重写一套输入组件。
