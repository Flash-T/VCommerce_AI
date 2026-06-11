import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import CreateTaskView from '../views/CreateTaskView.vue'
import TaskDetailView from '../views/TaskDetailView.vue'
import AnalysisView from '../views/AnalysisView.vue'
import ImagePlanView from '../views/ImagePlanView.vue'
import ScriptView from '../views/ScriptView.vue'
import ExportView from '../views/ExportView.vue'

export const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: HomeView },
    { path: '/tasks/new', component: CreateTaskView },
    {
      path: '/tasks/:id',
      component: TaskDetailView,
      children: [
        { path: '', redirect: { name: 'task-analysis' } },
        { path: 'analysis', name: 'task-analysis', component: AnalysisView },
        { path: 'images', name: 'task-images', component: ImagePlanView },
        { path: 'scripts', name: 'task-scripts', component: ScriptView },
        { path: 'export', name: 'task-export', component: ExportView },
      ],
    },
  ],
})
