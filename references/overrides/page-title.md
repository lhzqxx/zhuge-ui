# PageTitle 团队组件

## API

| 类型 | 名称 | 说明 |
|---|---|---|
| prop | `title` | 标题 |
| prop | `tip` | 标题提示，支持 HTML |
| prop | `showSort` | 是否显示排序 |
| prop | `sortOptions` | 排序选项 |
| prop | `sortValue` | 当前排序值 |
| prop | `showImportExport` | 是否显示导入导出 |
| prop | `showImport` / `showExport` | 单独控制导入、导出 |
| event | `sortChange` | 排序变化 |
| event | `clickExport` | 点击导入导出 |

插槽：`pageTip`、`extra`。

## 规则

- 列表页优先使用 `PageTitle`，不手写重复标题栏。
- 导入导出权限传 `$handleButton("permission_code")`。
- 客户相关标题使用 `callLabel.label_customer_name` 等动态文案。
- 需要额外操作时使用 `#extra` 插槽。
