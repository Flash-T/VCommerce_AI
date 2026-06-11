import { defineStore } from 'pinia'
import { ref } from 'vue'
import { fetchTaskDetail, fetchTasks } from '../api/task'
import type { TaskDetail, TaskSummary } from '../types'

export const useTaskStore = defineStore('task', () => {
  const tasks = ref<TaskSummary[]>([])
  const currentTask = ref<TaskDetail | null>(null)
  const loading = ref(false)

  async function loadTasks() {
    loading.value = true
    try {
      tasks.value = await fetchTasks()
    } finally {
      loading.value = false
    }
  }

  async function loadTask(taskId: string) {
    loading.value = true
    try {
      currentTask.value = await fetchTaskDetail(taskId)
    } finally {
      loading.value = false
    }
  }

  return { tasks, currentTask, loading, loadTasks, loadTask }
})
