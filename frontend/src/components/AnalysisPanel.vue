<script setup lang="ts">
import type { ProductAnalysis } from '../types'

defineProps<{
  analysis: ProductAnalysis
}>()
</script>

<template>
  <div class="content-grid">
    <el-card class="panel-card" shadow="never">
      <template #header>产品定位</template>
      <p>{{ analysis.positioning }}</p>
    </el-card>

    <el-card class="panel-card" shadow="never">
      <template #header>核心卖点</template>
      <ol class="list-block">
        <li v-for="item in analysis.coreSellingPoints" :key="item">{{ item }}</li>
      </ol>
    </el-card>

    <el-card class="panel-card" shadow="never">
      <template #header>目标人群</template>
      <ul class="list-block">
        <li v-for="item in analysis.targetAudience" :key="item">{{ item }}</li>
      </ul>
    </el-card>

    <el-card class="panel-card" shadow="never">
      <template #header>用户痛点</template>
      <ul class="list-block">
        <li v-for="item in analysis.painPoints" :key="item">{{ item }}</li>
      </ul>
    </el-card>

    <el-card class="panel-card" shadow="never">
      <template #header>内容方向</template>
      <p>{{ analysis.contentDirection }}</p>
      <el-divider />
      <p class="muted">推荐风格：{{ analysis.recommendedStyle }}</p>
    </el-card>

    <el-card class="panel-card" shadow="never">
      <template #header>转化理由与风险提醒</template>
      <ul class="list-block">
        <li v-for="item in analysis.conversionReasons" :key="item">{{ item }}</li>
      </ul>
      <el-alert
        v-for="item in analysis.riskWarnings"
        :key="item"
        :title="item"
        type="warning"
        show-icon
        :closable="false"
      />
    </el-card>
  </div>
</template>

<style scoped>
.el-alert + .el-alert {
  margin-top: 8px;
}
</style>
