# TableSearch 团队组件

## API

- 默认插槽：查询条件，组件内也支持 `#input`。
- `#button`：查询、重置等按钮。
- 自动根据宽度显示“展开/收起”。

## 用法

```vue
<TableSearch>
  <template #input>
    <el-input v-model="query.keyword" placeholder="请输入关键词" />
    <el-select v-model="query.status" placeholder="请选择状态" clearable />
  </template>
  <template #button>
    <el-button type="primary" class="button-60" @click="search">查询</el-button>
    <el-button class="button-60" @click="reset">重置</el-button>
  </template>
</TableSearch>
```

## 规则

- 查询条件直接作为子元素或放入 `#input`，不要额外包裹复杂布局。
- 日期范围使用 `value-format="YYYY-MM-DD HH:mm:ss"`，与仓库接口一致。
- 查询按钮使用 `.button-60`，保持 60px 宽度。
- 重置时恢复第一页并重新请求。
