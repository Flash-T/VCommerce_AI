import json
import shutil
from functools import partial
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from .database import build_session_factory, get_session
from .models import AIResult, Task, TaskImage
from .schemas import TaskCreate
from .services.ai_service import MockAIClient
from .services.export_service import build_markdown

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def create_app(
    database_url: str = "sqlite:///./vcommerce.db",
    uploads_dir: str | Path = "uploads",
    exports_dir: str | Path = "exports",
) -> FastAPI:
    upload_path = Path(uploads_dir)
    export_path = Path(exports_dir)
    upload_path.mkdir(parents=True, exist_ok=True)
    export_path.mkdir(parents=True, exist_ok=True)

    session_factory = build_session_factory(database_url)
    session_dependency = partial(get_session, session_factory)
    ai_client = MockAIClient()

    app = FastAPI(title="VCommerce AI", version="0.1.0")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.mount("/uploads", StaticFiles(directory=upload_path), name="uploads")
    app.mount("/exports", StaticFiles(directory=export_path), name="exports")

    def db_session() -> Session:
        yield from session_dependency()

    DbSession = Annotated[Session, Depends(db_session)]

    @app.get("/api/health")
    def health() -> dict:
        return {"code": 200, "message": "ok", "data": {"status": "healthy"}}

    @app.post("/api/tasks")
    def create_task(payload: TaskCreate, session: DbSession) -> dict:
        task = Task(
            product_name=payload.product_name,
            selling_points=payload.selling_points,
            price_range=payload.price_range,
            target_audience=payload.target_audience,
            usage_scene=payload.usage_scene,
            style=payload.style,
        )
        session.add(task)
        session.commit()
        session.refresh(task)
        return {"code": 200, "message": "success", "data": {"taskId": task.id}}

    @app.get("/api/tasks")
    def list_tasks(session: DbSession) -> dict:
        tasks = session.query(Task).order_by(Task.created_at.desc()).all()
        return {"code": 200, "message": "success", "data": [serialize_task_summary(task) for task in tasks]}

    @app.post("/api/tasks/{task_id}/images")
    def upload_images(task_id: str, session: DbSession, files: list[UploadFile] = File(...)) -> dict:
        task = get_task_or_404(session, task_id)
        if len(task.images) + len(files) > 5:
            raise HTTPException(status_code=400, detail="最多上传 5 张图片")

        task_dir = upload_path / task.id
        task_dir.mkdir(parents=True, exist_ok=True)
        image_urls = []
        start_order = len(task.images) + 1
        for offset, file in enumerate(files):
            suffix = Path(file.filename or "").suffix.lower()
            if suffix not in ALLOWED_EXTENSIONS:
                raise HTTPException(status_code=400, detail="图片格式仅支持 jpg、jpeg、png、webp")
            file_path = task_dir / f"image_{start_order + offset}{suffix}"
            with file_path.open("wb") as output:
                shutil.copyfileobj(file.file, output)
            image_url = f"/uploads/{task.id}/{file_path.name}"
            session.add(TaskImage(task_id=task.id, image_url=image_url, sort_order=start_order + offset))
            image_urls.append(image_url)
        task.status = "draft"
        session.commit()
        return {"code": 200, "message": "upload success", "data": {"imageUrls": image_urls}}

    @app.post("/api/tasks/{task_id}/generate")
    def generate(task_id: str, session: DbSession) -> dict:
        task = get_task_or_404(session, task_id)
        if not task.images:
            raise HTTPException(status_code=400, detail="请至少上传 1 张产品图片")
        analysis = ai_client.generate_product_analysis(task)
        image_plan = ai_client.generate_image_plan(task, analysis)
        scripts = ai_client.generate_video_scripts(task, analysis)
        compliance = ai_client.check_compliance(json.dumps([analysis, image_plan, scripts], ensure_ascii=False))
        markdown = build_markdown(task, analysis, image_plan, scripts, compliance)

        if task.result:
            result = task.result
            result.analysis_json = json.dumps(analysis, ensure_ascii=False)
            result.image_plan_json = json.dumps(image_plan, ensure_ascii=False)
            result.video_scripts_json = json.dumps(scripts, ensure_ascii=False)
            result.compliance_json = json.dumps(compliance, ensure_ascii=False)
            result.markdown_content = markdown
        else:
            session.add(
                AIResult(
                    task_id=task.id,
                    analysis_json=json.dumps(analysis, ensure_ascii=False),
                    image_plan_json=json.dumps(image_plan, ensure_ascii=False),
                    video_scripts_json=json.dumps(scripts, ensure_ascii=False),
                    compliance_json=json.dumps(compliance, ensure_ascii=False),
                    markdown_content=markdown,
                )
            )
        task.status = "completed"
        session.commit()
        return {"code": 200, "message": "generate success", "data": {"taskId": task.id, "status": task.status}}

    @app.get("/api/tasks/{task_id}")
    def get_task_detail(task_id: str, session: DbSession) -> dict:
        task = get_task_or_404(session, task_id)
        return {"code": 200, "message": "success", "data": serialize_task_detail(task)}

    @app.delete("/api/tasks/{task_id}")
    def delete_task(task_id: str, session: DbSession) -> dict:
        task = get_task_or_404(session, task_id)
        session.delete(task)
        session.commit()
        return {"code": 200, "message": "deleted", "data": {"taskId": task_id}}

    @app.get("/api/tasks/{task_id}/export/markdown")
    def export_markdown(task_id: str, session: DbSession) -> dict:
        task = get_task_or_404(session, task_id)
        if not task.result:
            raise HTTPException(status_code=400, detail="请先生成素材方案")
        file_path = export_path / f"{task.id}.md"
        file_path.write_text(task.result.markdown_content, encoding="utf-8")
        return {
            "code": 200,
            "message": "success",
            "data": {
                "fileUrl": f"/exports/{file_path.name}",
                "filePath": str(file_path),
                "markdownContent": task.result.markdown_content,
            },
        }

    return app


def get_task_or_404(session: Session, task_id: str) -> Task:
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    return task


def serialize_task_summary(task: Task) -> dict:
    return {
        "id": task.id,
        "productName": task.product_name,
        "thumbnail": task.images[0].image_url if task.images else "",
        "status": task.status,
        "createdAt": task.created_at.isoformat(sep=" ", timespec="seconds"),
        "updatedAt": task.updated_at.isoformat(sep=" ", timespec="seconds"),
    }


def serialize_task_detail(task: Task) -> dict:
    result = task.result
    return {
        "task": {
            **serialize_task_summary(task),
            "sellingPoints": task.selling_points,
            "priceRange": task.price_range,
            "targetAudience": task.target_audience,
            "usageScene": task.usage_scene,
            "style": task.style,
            "productImages": [image.image_url for image in task.images],
        },
        "analysis": json.loads(result.analysis_json) if result else None,
        "imagePlan": json.loads(result.image_plan_json) if result else None,
        "videoScripts": json.loads(result.video_scripts_json) if result else [],
        "complianceWarnings": json.loads(result.compliance_json) if result else None,
        "markdownContent": result.markdown_content if result else "",
    }


app = create_app()
