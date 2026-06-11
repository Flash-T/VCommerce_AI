<script setup lang="ts">
import type { FormInstance, UploadUserFile } from 'element-plus'
import { ElMessage } from 'element-plus'
import { UploadFilled } from '@element-plus/icons-vue'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { createTask, generateTask, uploadTaskImages } from '../api/task'
import type { TaskCreatePayload } from '../types'

const router = useRouter()
const formRef = ref<FormInstance>()
const submitting = ref(false)
const fileList = ref<UploadUserFile[]>([])
const form = ref<TaskCreatePayload>({
  productName: '',
  sellingPoints: '',
  priceRange: '',
  targetAudience: '',
  usageScene: '',
  style: '视频号爆款风',
})

const rules = {
  productName: [{ required: true, message: '请输入产品名称', trigger: 'blur' }],
  sellingPoints: [{ required: true, message: '请输入产品卖点', trigger: 'blur' }],
}

const styles = ['视频号爆款风', '极简电商风', '家居生活风', '测评种草风']

async function submit() {
  await formRef.value?.validate()
  const rawFiles = fileList.value.map((file) => file.raw).filter(Boolean) as File[]
  if (rawFiles.length === 0) {
    ElMessage.warning('请至少上传 1 张产品图片')
    return
  }
  submitting.value = true
  try {
    const taskId = await createTask(form.value)
    await uploadTaskImages(taskId, rawFiles)
    await generateTask(taskId)
    ElMessage.success('素材方案已生成')
    await router.push(`/tasks/${taskId}/analysis`)
  } finally {
    submitting.value = false
  }
}
</script>

<template>
  <section class="page-header">
    <div>
      <h2>创建素材任务</h2>
      <p>上传 1-5 张产品图，填写基础信息后生成完整素材方案。</p>
    </div>
  </section>

  <div class="form-layout">
    <el-card shadow="never">
      <el-form ref="formRef" :model="form" :rules="rules" label-position="top">
        <el-form-item label="产品名称" prop="productName">
          <el-input v-model="form.productName" placeholder="例如：挂式厨房垃圾桶" />
        </el-form-item>
        <el-form-item label="产品卖点" prop="sellingPoints">
          <el-input
            v-model="form.sellingPoints"
            type="textarea"
            :rows="4"
            placeholder="例如：免打孔、大容量、可折叠"
          />
        </el-form-item>
        <el-row :gutter="14">
          <el-col :span="12">
            <el-form-item label="价格区间">
              <el-input v-model="form.priceRange" placeholder="例如：19.9-29.9" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="素材风格">
              <el-select v-model="form.style" class="full-width">
                <el-option v-for="style in styles" :key="style" :label="style" :value="style" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="目标人群">
          <el-input v-model="form.targetAudience" placeholder="例如：家庭主妇、租房人群、小户型家庭" />
        </el-form-item>
        <el-form-item label="使用场景">
          <el-input v-model="form.usageScene" placeholder="例如：厨房、卫生间、办公室" />
        </el-form-item>
        <div class="toolbar">
          <el-button @click="router.push('/')">取消</el-button>
          <el-button type="primary" :loading="submitting" @click="submit">开始生成</el-button>
        </div>
      </el-form>
    </el-card>

    <el-card shadow="never">
      <template #header>产品图片</template>
      <el-upload
        v-model:file-list="fileList"
        drag
        multiple
        :limit="5"
        accept=".jpg,.jpeg,.png,.webp"
        :auto-upload="false"
      >
        <el-icon class="el-icon--upload"><UploadFilled /></el-icon>
        <div class="el-upload__text">拖拽图片到这里，或点击选择</div>
        <template #tip>
          <div class="el-upload__tip">支持 jpg、jpeg、png、webp，最多 5 张。</div>
        </template>
      </el-upload>
    </el-card>
  </div>
</template>

<style scoped>
.full-width {
  width: 100%;
}
</style>
