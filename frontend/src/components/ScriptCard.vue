<script setup lang="ts">
import type { VideoScript } from '../types'

defineProps<{
  script: VideoScript
  index: number
}>()
</script>

<template>
  <el-card class="script-card" shadow="never">
    <template #header>
      <div class="toolbar">
        <el-tag type="primary">脚本 {{ index }}</el-tag>
        <strong>{{ script.scriptType }}</strong>
        <span class="muted">{{ script.duration }}</span>
      </div>
    </template>
    <h3>{{ script.scriptTitle }}</h3>
    <el-alert :title="script.hook" type="success" show-icon :closable="false" />

    <table class="scene-table">
      <thead>
        <tr>
          <th>时间</th>
          <th>画面</th>
          <th>口播</th>
          <th>字幕</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="scene in script.sceneList" :key="scene.time">
          <td>{{ scene.time }}</td>
          <td>{{ scene.visual }}</td>
          <td>{{ scene.voiceover }}</td>
          <td>{{ scene.subtitle }}</td>
        </tr>
      </tbody>
    </table>

    <el-divider />
    <p><strong>结尾转化：</strong>{{ script.endingCTA }}</p>
    <p><strong>剪辑建议：</strong>{{ script.editingSuggestion }}</p>
    <p><strong>BGM 建议：</strong>{{ script.bgmSuggestion }}</p>
  </el-card>
</template>

<style scoped>
h3 {
  margin: 0 0 12px;
  letter-spacing: 0;
}

.scene-table {
  margin-top: 16px;
}
</style>
