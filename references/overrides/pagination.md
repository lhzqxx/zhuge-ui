# Pagination 团队组件

## API

| 类型 | 名称 | 说明 |
|---|---|---|
| prop | `current` | 当前页，Number 或 String |
| prop | `size` | 每页条数，默认 20 |
| prop | `total` | 总条数 |
| prop | `layout` | 默认 `total, sizes, prev, pager, next` |
| event | `update:current` | 当前页更新 |
| event | `update:size` | 每页条数更新 |
| event | `current-change` | 当前页变化 |
| event | `size-change` | 每页条数变化 |
| event | `handleChange` | 分页变化后触发请求 |

默认每页条数：`[10, 20, 50, 100]`。

## 用法

```vue
<Pagination
  :current="current"
  :size="size"
  :total="total"
  @current-change="handleCurrentChange"
  @size-change="handleSizeChange"
/>
```

## 规则

- 优先使用全局 `Pagination` 或从 `@comp/common/Pagination.vue` 导入。
- 不直接复制 `el-pagination` 配置。
- 改变每页条数时回到第一页。
- 请求期间保留当前页与总数，避免分页跳动。
- 分页总数「共 N 条」使用普通 `<span>` 展示，数字不加粗；禁止用 `<b>` / `<strong>` 或用 CSS `font-weight: bold` 加粗总数数字。
- 独立 HTML 预览页同样遵循：底部分页写为 `<span>共 N 条</span>`，不写成 `<b>共 N 条</b>`。
