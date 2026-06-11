<script setup lang="ts">
import AnalysisPanel from '../components/AnalysisPanel.vue'
import { useTaskStore } from '../stores/task'

const store = useTaskStore()
</script>

<template>
  <AnalysisPanel v-if="store.currentTask?.analysis" :analysis="store.currentTask.analysis" />
  <el-empty v-else description="还没有生成产品分析" />
</template>
