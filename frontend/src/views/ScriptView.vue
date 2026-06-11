<script setup lang="ts">
import ScriptCard from '../components/ScriptCard.vue'
import { useTaskStore } from '../stores/task'

const store = useTaskStore()
</script>

<template>
  <div v-if="store.currentTask?.videoScripts.length" class="content-grid">
    <ScriptCard
      v-for="(script, index) in store.currentTask.videoScripts"
      :key="script.scriptType"
      :script="script"
      :index="index + 1"
    />
  </div>
  <el-empty v-else description="还没有生成视频脚本" />
</template>
