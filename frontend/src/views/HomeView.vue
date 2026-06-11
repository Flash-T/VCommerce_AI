<script setup lang="ts">
import { Plus, Refresh } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import TaskCard from '../components/TaskCard.vue'
import { deleteTask } from '../api/task'
import { useTaskStore } from '../stores/task'

const router = useRouter()
const store = useTaskStore()

const completedCount = computed(() => store.tasks.filter((task) => task.status === 'completed').length)

onMounted(() => store.loadTasks())

async function removeTask(id: string) {
  await ElMessageBox.confirm('删除后该任务记录不可恢复，确认删除？', '删除任务', {
    type: 'warning',
    confirmButtonText: '删除',
    cancelButtonText: '取消',
  })
  await deleteTask(id)
  ElMessage.success('任务已删除')
  await store.loadTasks()
}
</script>

<template>
  <section class="page-header">
    <div>
      <h2>工作台</h2>
      <p>管理历史产品素材任务，快速查看生成结果并继续导出。</p>
    </div>
    <div class="toolbar">
      <el-button :icon="Refresh" @click="store.loadTasks">刷新</el-button>
      <el-button :icon="Plus" type="primary" @click="router.push('/tasks/new')">创建新任务</el-button>
    </div>
  </section>

  <section class="metric-strip">
    <div class="metric">
      <span>历史任务</span>
      <strong>{{ store.tasks.length }}</strong>
    </div>
    <div class="metric">
      <span>已生成</span>
      <strong>{{ completedCount }}</strong>
    </div>
    <div class="metric">
      <span>固定图片方案</span>
      <strong>1 + 8</strong>
    </div>
    <div class="metric">
      <span>脚本类型</span>
      <strong>3</strong>
    </div>
  </section>

  <el-empty v-if="!store.loading && store.tasks.length === 0" description="还没有素材任务">
    <el-button type="primary" @click="router.push('/tasks/new')">创建第一个任务</el-button>
  </el-empty>

  <div v-else v-loading="store.loading" class="content-grid">
    <TaskCard
      v-for="task in store.tasks"
      :key="task.id"
      :task="task"
      @view="router.push(`/tasks/${$event}/analysis`)"
      @remove="removeTask"
    />
  </div>
</template>
