<script setup lang="ts">
import ImagePlanCard from '../components/ImagePlanCard.vue'
import { useTaskStore } from '../stores/task'

const store = useTaskStore()
</script>

<template>
  <div v-if="store.currentTask?.imagePlan" class="content-grid">
    <ImagePlanCard
      v-for="item in store.currentTask.imagePlan.images"
      :key="item.imageIndex"
      :item="item"
    />
  </div>
  <el-empty v-else description="还没有生成主副图方案" />
</template>
