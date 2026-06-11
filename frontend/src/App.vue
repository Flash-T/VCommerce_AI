<script setup lang="ts">
import {
  Collection,
  Document,
  EditPen,
  Files,
  Grid,
  Picture,
  VideoCamera,
} from '@element-plus/icons-vue'
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const activeMenu = computed(() => route.path)

const goHome = () => router.push('/')
</script>

<template>
  <el-container class="app-shell">
    <el-aside width="248px" class="sidebar">
      <button class="brand" type="button" @click="goHome">
        <span class="brand-mark">V</span>
        <span>
          <strong>VCommerce AI</strong>
          <small>视频号带货素材助手</small>
        </span>
      </button>

      <el-menu :default-active="activeMenu" router class="side-menu">
        <el-menu-item index="/">
          <el-icon><Grid /></el-icon>
          <span>工作台</span>
        </el-menu-item>
        <el-menu-item index="/tasks/new">
          <el-icon><EditPen /></el-icon>
          <span>创建任务</span>
        </el-menu-item>
      </el-menu>

      <div class="sidebar-note">
        <el-icon><Collection /></el-icon>
        <span>本地 MVP 使用 mock AI 生成，适合先验证完整闭环。</span>
      </div>
    </el-aside>

    <el-container>
      <el-header class="topbar">
        <div>
          <p class="topbar-label">MVP 工作流</p>
          <h1>产品输入 → AI mock 生成 → 结果展示 → Markdown 导出</h1>
        </div>
        <div class="topbar-steps">
          <el-icon><Picture /></el-icon>
          <el-icon><Document /></el-icon>
          <el-icon><VideoCamera /></el-icon>
          <el-icon><Files /></el-icon>
        </div>
      </el-header>

      <el-main class="page-frame">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>
