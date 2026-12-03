# 场景：工单/客户新建与编辑

## 适用请求

- “新建工单抽屉”
- “编辑客户表单”
- “加校验和提交 loading”

## 优先复用

- 工单：`AddWorkOrder` / `AddOrder`。
- 客户：`CustomerForm`。
- 客户动态字段：`FieldsCustomer`。
- 不要为已有业务另造一套表单。

## 团队抽屉模式

产品实际样式以 `references/product-ui.md` 为准：右侧抽屉、标签在字段上方、右上角「提交 / 提交并新增 / 暂存」与关闭；工单表单按两列排布，客户动态字段纵向排列。

```text
el-drawer(:destroy-on-close="true", :with-header="false")
├── .drawer-top：标题、右上角操作组、关闭
└── .drawer-main
    └── el-form(label-position="top")
        ├── 两列基础字段（工单）
        └── 富文本 / 附件 / 动态字段（FieldsCustomer）
```

## 新表单骨架

```vue
<script setup lang="ts">
import { reactive, ref } from "vue";
import { ElMessage, type FormInstance, type FormRules } from "element-plus";
import $api from "@utils/api";
import { $httpPOST } from "@utils/axios";
import { $handleButton } from "@utils/util.js";
import useBasicStore from "@stores/basic";

interface TicketForm {
  title: string;
  customerId: string;
  priority: number;
  description: string;
}

const emit = defineEmits<{ refresh: [] }>();
const basicStore = useBasicStore();
const visible = ref(false);
const submitting = ref(false);
const formRef = ref<FormInstance>();

const form = reactive<TicketForm>({
  title: "",
  customerId: "",
  priority: 2,
  description: ""
});

const rules: FormRules<TicketForm> = {
  title: [{ required: true, message: "请输入工单标题", trigger: "blur" }],
  customerId: [{ required: true, message: `请选择${basicStore.callLabel.label_customer_name}`, trigger: "change" }]
};

function open(data?: Partial<TicketForm>) {
  visible.value = true;
  Object.assign(form, {
    title: data?.title ?? "",
    customerId: data?.customerId ?? "",
    priority: data?.priority ?? 2,
    description: data?.description ?? ""
  });
  formRef.value?.clearValidate();
}

async function submit() {
  if (!formRef.value || submitting.value) return;
  const valid = await formRef.value.validate().catch(() => false);
  if (!valid) return;

  submitting.value = true;
  try {
    // 从 @utils/api 选择已有工单接口。
    // await $httpPOST($api.order.save, { ...form });
    ElMessage.success("保存成功");
    visible.value = false;
    emit("refresh");
  } catch {
    ElMessage.error("保存失败，请稍后重试");
  } finally {
    submitting.value = false;
  }
}

defineExpose({ open });
</script>

<template>
  <el-drawer v-model="visible" :with-header="false" :destroy-on-close="true" size="560px">
    <div class="drawer">
      <div class="drawer-top">
        <span class="drawer-title">工单信息</span>
        <i class="iconfont cursor-pointer" @click="visible = false">&#xe7e6;</i>
        <span v-if="$handleButton('order_add')" class="cursor-pointer" @click="submit">
          {{ submitting ? "保存中..." : "保存" }}
        </span>
      </div>
      <div class="drawer-main">
        <div class="drawer-form">
          <el-form ref="formRef" :model="form" :rules="rules" label-position="top">
            <el-form-item label="标题" prop="title">
              <el-input v-model="form.title" placeholder="请输入工单标题" />
            </el-form-item>
            <el-form-item :label="basicStore.callLabel.label_customer_name" prop="customerId">
              <el-select v-model="form.customerId" placeholder="请选择" filterable />
            </el-form-item>
            <el-form-item label="优先级" prop="priority">
              <el-input-number v-model="form.priority" :min="1" :max="5" />
            </el-form-item>
            <el-form-item label="描述">
              <el-input v-model="form.description" type="textarea" :rows="4" />
            </el-form-item>
          </el-form>
        </div>
      </div>
    </div>
  </el-drawer>
</template>
```

## 检查点

- 是否优先复用 `AddWorkOrder`、`CustomerForm`、`FieldsCustomer`？
- 是否使用团队抽屉结构与 `label-position="top"`？
- 是否通过 `validate()` 后提交并防重复？
- 保存按钮是否使用 `$handleButton`？
- 成功后是否通知列表刷新？
