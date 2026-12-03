# 场景：客服/客户/工单列表

## 适用请求

- “做一个客服会话列表”
- “加筛选、分页和状态标签”
- “仿照客户列表做一个工单列表”

## 强制规则

- 页面布局、工具栏、筛选浮层、操作列与分页外观以 `references/product-ui.md` 为准；本文件主要约束表格实现与数据流。
- 新增或重构表格统一使用 `vxe-grid`。
- 不因所在历史模块使用 `ag-grid-vue` / `AgGrid` / `el-table` 而沿用旧方案。
- 只修改非表格逻辑时，不强制迁移本次未触及的历史表格。
- 参考 `src/views/building-tool/ArticleManagement.vue` 的表格模式，并读取 `overrides/vxe-grid.md`。

## 团队页面骨架

```vue
<script setup lang="ts">
import { reactive, ref } from "vue";
import { ElMessage } from "element-plus";
import $api from "@utils/api";
import { $httpPOST } from "@utils/axios";
import { $handleButton } from "@utils/util.js";
import useBasicStore from "@stores/basic";

interface SessionRow {
  id: string;
  customerName: string;
  channel: string;
  status: "open" | "closed";
  updatedAt: string;
}

const basicStore = useBasicStore();
const loading = ref(false);
const tableData = ref<SessionRow[]>([]);
const query = reactive({
  keyword: "",
  channel: "",
  status: ""
});
const current = ref(1);
const size = ref(20);
const total = ref(0);

const gridOptions = reactive({
  columns: [
    { type: "checkbox", width: 50 },
    { field: "customerName", title: basicStore.callLabel.label_customer_name, minWidth: 160 },
    { field: "channel", title: "渠道", minWidth: 120 },
    { field: "status", title: "状态", minWidth: 100, slots: { default: "statusDefault" } },
    { field: "updatedAt", title: "更新时间", minWidth: 180 },
    { title: "操作", width: 120, fixed: "right", slots: { default: "actionDefault" } }
  ]
});

async function loadData() {
  loading.value = true;
  try {
    // 从 @utils/api 选择已有接口，不在组件内写死地址。
    // const res = await $httpPOST($api.session.page, {
    //   ...query,
    //   current: current.value,
    //   size: size.value
    // });
    // tableData.value = res.list || [];
    // total.value = res.total || 0;
  } catch {
    ElMessage.error("列表加载失败");
  } finally {
    loading.value = false;
  }
}

function search() {
  current.value = 1;
  void loadData();
}

function reset() {
  query.keyword = "";
  query.channel = "";
  query.status = "";
  search();
}

function handleCurrentChange(val: number) {
  current.value = val;
  void loadData();
}

function handleSizeChange(val: number) {
  size.value = val;
  search();
}

function canHandle(permission: string) {
  return $handleButton(permission);
}

function viewRow(_row: SessionRow) {
  ElMessage.info("查看");
}

void loadData();
</script>

<template>
  <div class="session-list page flex flex-column">
    <PageTitle :title="`${basicStore.callLabel.label_customer_name}会话`" />
    <div class="page-main flex-auto over-hide flex flex-column">
      <TableSearch>
        <template #input>
          <el-input v-model="query.keyword" placeholder="请输入关键词" clearable />
          <el-select v-model="query.status" placeholder="请选择状态" clearable>
            <el-option label="进行中" value="open" />
            <el-option label="已关闭" value="closed" />
          </el-select>
        </template>
        <template #button>
          <el-button type="primary" class="button-60" @click="search">查询</el-button>
          <el-button class="button-60" @click="reset">重置</el-button>
        </template>
      </TableSearch>

      <vxe-grid
        v-loading="loading"
        height="100%"
        border="inner"
        :data="tableData"
        v-bind="gridOptions"
      >
        <template #statusDefault="{ row }">
          <el-tag :type="row.status === "open" ? "success" : "info"">
            {{ row.status === "open" ? "进行中" : "已关闭" }}
          </el-tag>
        </template>
        <template #actionDefault="{ row }">
          <el-button v-if="canHandle("session_view")" link type="primary" @click="viewRow(row)">
            查看
          </el-button>
        </template>
      </vxe-grid>

      <Pagination
        :current="current"
        :size="size"
        :total="total"
        @current-change="handleCurrentChange"
        @size-change="handleSizeChange"
      />
    </div>
  </div>
</template>
```

## 检查点

- 新增/重构表格是否统一使用 `vxe-grid`？
- 是否复用 `PageTitle`、`TableSearch`、`Pagination`？
- 是否使用 `$api`、`$httpPOST`、`$handleButton` 与 `callLabel`？
- 查询、重置、分页是否联动？
- loading、空数据与错误提示是否处理？
