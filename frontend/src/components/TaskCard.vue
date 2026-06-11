<script setup lang="ts">
import { Delete, View } from '@element-plus/icons-vue'
import { assetUrl } from '../api/task'
import type { TaskSummary } from '../types'

defineProps<{
  task: TaskSummary
}>()

defineEmits<{
  view: [id: string]
  remove: [id: string]
}>()
</script>

<template>
  <el-card class="task-card" shadow="never">
    <div class="task-card-body">
      <img v-if="task.thumbnail" class="thumb" :src="assetUrl(task.thumbnail)" :alt="task.productName" />
      <div v-else class="thumb placeholder">未上传</div>
      <div class="task-info">
        <div class="toolbar">
          <el-tag :type="task.status === 'completed' ? 'success' : 'info'" effect="light">
            {{ task.status === 'completed' ? '已生成' : '草稿' }}
          </el-tag>
          <span class="muted">{{ task.createdAt }}</span>
        </div>
        <h3>{{ task.productName }}</h3>
        <div class="toolbar">
          <el-button :icon="View" type="primary" @click="$emit('view', task.id)">查看</el-button>
          <el-button :icon="Delete" @click="$emit('remove', task.id)">删除</el-button>
        </div>
      </div>
    </div>
  </el-card>
</template>

<style scoped>
.task-card-body {
  display: grid;
  grid-template-columns: 96px minmax(0, 1fr);
  gap: 14px;
  align-items: center;
}

.placeholder {
  display: grid;
  place-items: center;
  color: #6b7280;
  font-size: 13px;
}

.task-info h3 {
  margin: 10px 0 16px;
  font-size: 18px;
  letter-spacing: 0;
}
</style>
