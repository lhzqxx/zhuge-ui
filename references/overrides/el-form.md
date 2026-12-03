# el-form 团队覆盖规则

## 优先级

仓库已有表单封装（`AddWorkOrder`、`CustomerForm`、`FieldsCustomer`）> 本文件 > Element Plus 官方建议。

## 页面模式

- 编辑表单优先使用 `el-drawer`，设置 `:destroy-on-close="true"`、`:with-header="false"`。
- 抽屉头部使用 `.drawer-top`，正文使用 `.drawer-main` 与 `.drawer-form`。
- `el-form` 使用 `label-position="top"`，标签宽度参考同模块页面。
- 客户动态字段使用 `FieldsCustomer`，不要为每种字段类型重写表单。

## 必须执行

- 为必填项配置 `rules`，提交前调用 `validate()`。
- 提交期间锁定按钮，防止重复提交。
- 成功后关闭抽屉并通知列表刷新。
- 失败时保留用户输入并展示错误。
- 新增、保存等按钮使用 `$handleButton` 控制。
- 日期、数字、选择器使用与后端一致的数据类型与 `value-format`。

## 禁止

- 禁止绕过 `validate()` 直接提交。
- 禁止在提交失败时静默吞掉错误。
- 禁止重复实现仓库已有的工单或客户表单。
