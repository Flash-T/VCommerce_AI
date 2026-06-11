<script setup lang="ts">
import { Download, Picture, Refresh, TrendCharts, VideoCamera } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { generateTask, assetUrl } from '../api/task'
import { useTaskStore } from '../stores/task'

const route = useRoute()
const router = useRouter()
const store = useTaskStore()
const taskId = computed(() => String(route.params.id))
const task = computed(() => store.currentTask?.task)

async function load() {
  await store.loadTask(taskId.value)
}

async function regenerate() {
  await generateTask(taskId.value)
  await load()
  ElMessage.success('已重新生成 mock 素材方案')
}

onMounted(load)
watch(taskId, load)
</script>

<template>
  <div v-loading="store.loading">
    <section v-if="task" class="page-header">
      <div>
        <h2>{{ task.productName }}</h2>
        <p>{{ task.sellingPoints }}</p>
      </div>
      <div class="toolbar">
        <el-button :icon="Refresh" @click="regenerate">重新生成</el-button>
        <el-button type="primary" :icon="Download" @click="router.push(`/tasks/${taskId}/export`)">
          导出 Markdown
        </el-button>
      </div>
    </section>

    <el-card v-if="task" class="detail-tabs" shadow="never">
      <div class="toolbar">
        <img
          v-for="image in task.productImages"
          :key="image"
          :src="assetUrl(image)"
          class="uploaded-image"
          :alt="task.productName"
        />
      </div>
      <el-divider />
      <el-tabs :model-value="route.name as string" @tab-change="(name: string | number) => router.push({ name: String(name) })">
        <el-tab-pane name="task-analysis">
          <template #label>
            <el-icon><TrendCharts /></el-icon>
            产品分析
          </template>
        </el-tab-pane>
        <el-tab-pane name="task-images">
          <template #label>
            <el-icon><Picture /></el-icon>
            主副图方案
          </template>
        </el-tab-pane>
        <el-tab-pane name="task-scripts">
          <template #label>
            <el-icon><VideoCamera /></el-icon>
            视频脚本
          </template>
        </el-tab-pane>
        <el-tab-pane name="task-export">
          <template #label>
            <el-icon><Download /></el-icon>
            导出结果
          </template>
        </el-tab-pane>
      </el-tabs>
    </el-card>

    <router-view />
  </div>
</template>

<style scoped>
.uploaded-image {
  width: 72px;
  height: 72px;
}
</style>
