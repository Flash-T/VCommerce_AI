<script setup lang="ts">
import { CopyDocument, Download } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import MarkdownIt from 'markdown-it'
import { computed, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { exportTaskMarkdown } from '../api/task'

const route = useRoute()
const markdown = ref('')
const fileUrl = ref('')
const loading = ref(false)
const md = new MarkdownIt({ html: false, breaks: true })
const rendered = computed(() => md.render(markdown.value))

async function loadExport() {
  loading.value = true
  try {
    const result = await exportTaskMarkdown(String(route.params.id))
    markdown.value = result.markdownContent
    fileUrl.value = result.fileUrl
  } finally {
    loading.value = false
  }
}

async function copyMarkdown() {
  await navigator.clipboard.writeText(markdown.value)
  ElMessage.success('Markdown 已复制')
}

function downloadMarkdown() {
  const blob = new Blob([markdown.value], { type: 'text/markdown;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = 'vcommerce-ai-materials.md'
  link.click()
  URL.revokeObjectURL(url)
}

onMounted(loadExport)
</script>

<template>
  <section class="page-header">
    <div>
      <h2>导出结果</h2>
      <p>复制或下载完整 Markdown 素材包，交给运营、设计或剪辑继续使用。</p>
    </div>
    <div class="toolbar">
      <el-button :icon="CopyDocument" :disabled="!markdown" @click="copyMarkdown">复制全部内容</el-button>
      <el-button type="primary" :icon="Download" :disabled="!markdown" @click="downloadMarkdown">
        下载 Markdown
      </el-button>
    </div>
  </section>

  <el-alert v-if="fileUrl" type="success" show-icon :closable="false" title="后端已生成 Markdown 文件" />

  <el-card v-loading="loading" shadow="never">
    <div v-if="markdown" class="markdown-preview" v-html="rendered" />
    <el-empty v-else description="还没有可导出的 Markdown" />
  </el-card>
</template>

<style scoped>
.el-alert {
  margin-bottom: 14px;
}
</style>
