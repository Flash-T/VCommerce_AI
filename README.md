# VCommerce AI

VCommerce AI 是一款面向微信视频号带货运营的 AI 素材生产工具。当前版本是本地可运行 MVP，AI 生成部分使用 mock 数据，重点跑通创建任务、上传产品图、生成结果展示和 Markdown 导出。

## 功能

- 创建产品素材任务
- 上传 1-5 张产品图片
- 生成产品分析
- 生成 1 张主图 + 8 张副图方案
- 生成 3 条视频号带货脚本
- 基础合规检查
- 历史任务保存和再次查看
- Markdown 复制与下载

## 技术栈

前端：Vue 3 + Vite + Element Plus + Pinia + Vue Router + Axios  
后端：FastAPI + SQLite + SQLAlchemy

## 启动方式

### 后端

```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

后端默认运行在 `http://127.0.0.1:8000`。

### 前端

```bash
cd frontend
npm install
npm run dev
```

前端默认运行在 `http://127.0.0.1:5173`，默认请求 `http://127.0.0.1:8000` 的后端接口。

如需修改后端地址，可在 `frontend/.env.local` 中设置：

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

## 验证

### 后端测试

```bash
cd backend
python -m pytest tests -q
```

### 前端构建

```bash
cd frontend
npm run build
```

## MVP 流程

1. 进入工作台，点击创建新任务。
2. 填写产品名称、产品卖点、价格区间、目标人群、使用场景和素材风格。
3. 上传 1-5 张产品图。
4. 点击开始生成，系统调用 mock AI 生成完整素材方案。
5. 在结果页查看产品分析、主副图方案、视频脚本。
6. 进入导出结果页，复制或下载 Markdown 素材包。
