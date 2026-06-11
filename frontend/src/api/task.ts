import axios from 'axios'
import type { ApiResponse, TaskCreatePayload, TaskDetail, TaskSummary } from '../types'

export const apiBaseURL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'

const client = axios.create({
  baseURL: apiBaseURL,
  timeout: 20000,
})

export async function fetchTasks() {
  const { data } = await client.get<ApiResponse<TaskSummary[]>>('/api/tasks')
  return data.data
}

export async function createTask(payload: TaskCreatePayload) {
  const { data } = await client.post<ApiResponse<{ taskId: string }>>('/api/tasks', payload)
  return data.data.taskId
}

export async function uploadTaskImages(taskId: string, files: File[]) {
  const form = new FormData()
  files.forEach((file) => form.append('files', file))
  const { data } = await client.post<ApiResponse<{ imageUrls: string[] }>>(
    `/api/tasks/${taskId}/images`,
    form,
  )
  return data.data.imageUrls
}

export async function generateTask(taskId: string) {
  const { data } = await client.post<ApiResponse<{ taskId: string; status: string }>>(
    `/api/tasks/${taskId}/generate`,
  )
  return data.data
}

export async function fetchTaskDetail(taskId: string) {
  const { data } = await client.get<ApiResponse<TaskDetail>>(`/api/tasks/${taskId}`)
  return data.data
}

export async function deleteTask(taskId: string) {
  const { data } = await client.delete<ApiResponse<{ taskId: string }>>(`/api/tasks/${taskId}`)
  return data.data
}

export async function exportTaskMarkdown(taskId: string) {
  const { data } = await client.get<
    ApiResponse<{ fileUrl: string; filePath: string; markdownContent: string }>
  >(`/api/tasks/${taskId}/export/markdown`)
  return data.data
}

export function assetUrl(path: string) {
  if (!path) return ''
  if (path.startsWith('http')) return path
  return `${apiBaseURL}${path}`
}
