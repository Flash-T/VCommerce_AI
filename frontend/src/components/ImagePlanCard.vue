<script setup lang="ts">
import type { ImagePlanItem } from '../types'

defineProps<{
  item: ImagePlanItem
}>()
</script>

<template>
  <el-card class="image-plan-card" shadow="never">
    <template #header>
      <div class="toolbar">
        <el-tag effect="dark">{{ item.imageIndex }}</el-tag>
        <strong>{{ item.imageType }}</strong>
      </div>
    </template>
    <h3>{{ item.mainTitle }}</h3>
    <p class="muted">{{ item.subTitle }}</p>
    <el-divider />
    <p><strong>画面描述：</strong>{{ item.visualDescription }}</p>
    <p><strong>排版建议：</strong>{{ item.layoutSuggestion }}</p>
    <p><strong>图片文案：</strong>{{ item.copywriting }}</p>
    <div class="toolbar">
      <el-tag v-for="point in item.sellingPoints" :key="point" type="success" effect="light">
        {{ point }}
      </el-tag>
    </div>
    <el-alert :title="item.notes" type="info" show-icon :closable="false" />
  </el-card>
</template>

<style scoped>
h3 {
  margin: 0 0 6px;
  font-size: 18px;
  letter-spacing: 0;
}

p {
  line-height: 1.65;
}

.el-alert {
  margin-top: 14px;
}
</style>
