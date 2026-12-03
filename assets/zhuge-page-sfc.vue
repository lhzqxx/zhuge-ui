<!--
  内容区模板。头部、左侧菜单、页面标签由 HomeView.vue / AsideMenu.vue /
  HeaderRightInfo.vue 原生提供，禁止在本文件或任何业务页面重画、仿造外壳。
-->
<script setup lang="ts">
import { reactive, ref } from "vue";
import { ElMessage } from "element-plus";
import $api from "@utils/api";
import { $httpPOST } from "@utils/axios";
import { $handleButton } from "@utils/util.js";
import useBasicStore from "@stores/basic";

interface ListRow {
  id: string;
  name: string;
  status: "open" | "closed";
  updatedAt: string;
}

const basicStore = useBasicStore();
const activeTab = ref("all");
const loading = ref(false);
const filterVisible = ref(false);
const tableData = ref<ListRow[]>([]);
const query = reactive({
  keyword: "",
  status: ""
});
const current = ref(1);
const size = ref(20);
const total = ref(0);

const gridOptions = reactive({
  columns: [
    { type: "checkbox", width: 50, fixed: "left" },
    {
      field: "name",
      title: basicStore.callLabel.label_customer_name,
      minWidth: 180,
      showOverflow: true
    },
    { field: "status", title: "状态", width: 120, slots: { default: "statusDefault" } },
    { field: "updatedAt", title: "更新时间", minWidth: 180, showOverflow: true },
    { title: "操作", width: 180, fixed: "right", slots: { default: "actionDefault" } }
  ]
});

async function fetchList() {
  loading.value = true;
  try {
    // 从 @utils/api 选择已有接口，不在组件内写死地址。
    // const res = await $httpPOST($api.example.page, { ...query, current: current.value, size: size.value });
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
  void fetchList();
}

function reset() {
  query.keyword = "";
  query.status = "";
  search();
}

function canHandle(permission: string) {
  return $handleButton(permission);
}

function viewRow(_row: ListRow) {
  ElMessage.info("查看");
}

function recycleRow(_row: ListRow) {
  ElMessage.info("回收");
}

function handleCurrentChange(val: number) {
  current.value = val;
  void fetchList();
}

function handleSizeChange(val: number) {
  size.value = val;
  search();
}

void fetchList();
</script>

<template>
  <div class="zhuge-page page flex flex-column">
    <div class="page-tabs">
      <span :class="{ active: activeTab === 'all' }" @click="activeTab = 'all'">全部</span>
      <span :class="{ active: activeTab === 'mine' }" @click="activeTab = 'mine'">我的</span>
    </div>

    <div class="page-toolbar">
      <el-button type="primary" @click="ElMessage.info('新增')">+ 新增</el-button>
      <div class="toolbar-right">
        <el-input v-model="query.keyword" placeholder="请输入名称" clearable style="width: 220px" />
        <el-button @click="filterVisible = !filterVisible">筛选</el-button>
        <el-button @click="ElMessage.info('导出')">导出</el-button>
        <el-button @click="ElMessage.info('设置')">设置</el-button>
      </div>
    </div>

    <div v-if="filterVisible" class="filter-panel">
      <el-select v-model="query.status" placeholder="请选择状态" clearable style="width: 180px">
        <el-option label="进行中" value="open" />
        <el-option label="已关闭" value="closed" />
      </el-select>
      <el-button type="primary" @click="search">查询</el-button>
      <el-button @click="reset">重置</el-button>
    </div>

    <vxe-grid
      v-loading="loading"
      height="100%"
      border="inner"
      :data="tableData"
      v-bind="gridOptions"
    >
      <template #statusDefault="{ row }">
        <el-tag :type="row.status === 'open' ? 'success' : 'info'">
          {{ row.status === 'open' ? '进行中' : '已关闭' }}
        </el-tag>
      </template>
      <template #actionDefault="{ row }">
        <el-button link type="primary" @click="viewRow(row)">编辑</el-button>
        <el-button v-if="canHandle('example_recycle')" link type="danger" @click="recycleRow(row)">
          回收
        </el-button>
        <el-dropdown>
          <span class="more-action">更多</span>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item>详情</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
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
</template>

<style lang="scss">
.zhuge-page {
  .page-tabs {
    display: flex;
    gap: 24px;
    padding: 0 16px;
  }

  .page-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 16px;
  }

  .toolbar-right {
    display: flex;
    gap: 8px;
  }

  .filter-panel {
    display: flex;
    gap: 8px;
    padding: 0 16px 16px;
  }

  .more-action {
    cursor: pointer;
  }
}
</style>
