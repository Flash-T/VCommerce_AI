export interface ApiResponse<T> {
  code: number
  message: string
  data: T
}

export interface TaskSummary {
  id: string
  productName: string
  thumbnail: string
  status: 'draft' | 'completed' | 'generating' | 'failed'
  createdAt: string
  updatedAt: string
}

export interface TaskDetail {
  task: TaskSummary & {
    sellingPoints: string
    priceRange: string
    targetAudience: string
    usageScene: string
    style: string
    productImages: string[]
  }
  analysis: ProductAnalysis | null
  imagePlan: ImagePlan | null
  videoScripts: VideoScript[]
  complianceWarnings: ComplianceWarnings | null
  markdownContent: string
}

export interface TaskCreatePayload {
  productName: string
  sellingPoints: string
  priceRange: string
  targetAudience: string
  usageScene: string
  style: string
}

export interface ProductAnalysis {
  positioning: string
  coreSellingPoints: string[]
  targetAudience: string[]
  painPoints: string[]
  contentDirection: string
  recommendedStyle: string
  conversionReasons: string[]
  riskWarnings: string[]
}

export interface ImagePlan {
  taskId: string
  images: ImagePlanItem[]
}

export interface ImagePlanItem {
  imageIndex: number
  imageType: string
  mainTitle: string
  subTitle: string
  visualDescription: string
  sellingPoints: string[]
  layoutSuggestion: string
  copywriting: string
  notes: string
}

export interface VideoScript {
  scriptTitle: string
  scriptType: string
  duration: string
  hook: string
  sceneList: ScriptScene[]
  endingCTA: string
  editingSuggestion: string
  bgmSuggestion: string
}

export interface ScriptScene {
  time: string
  visual: string
  voiceover: string
  subtitle: string
}

export interface ComplianceWarnings {
  riskLevel: '低' | '中' | '高'
  riskWords: string[]
  riskReasons: string[]
  suggestions: string[]
  safeExpression: string
}
