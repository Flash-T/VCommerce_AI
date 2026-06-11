from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


def new_id(prefix: str) -> str:
    return f"{prefix}_{uuid4().hex[:12]}"


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=lambda: new_id("task"))
    product_name: Mapped[str] = mapped_column(String(255), nullable=False)
    selling_points: Mapped[str] = mapped_column(Text, nullable=False)
    price_range: Mapped[str] = mapped_column(String(120), default="")
    target_audience: Mapped[str] = mapped_column(Text, default="")
    usage_scene: Mapped[str] = mapped_column(Text, default="")
    style: Mapped[str] = mapped_column(String(120), default="视频号爆款风")
    status: Mapped[str] = mapped_column(String(32), default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    images: Mapped[list["TaskImage"]] = relationship(
        back_populates="task", cascade="all, delete-orphan", order_by="TaskImage.sort_order"
    )
    result: Mapped["AIResult | None"] = relationship(
        back_populates="task", cascade="all, delete-orphan", uselist=False
    )


class TaskImage(Base):
    __tablename__ = "task_images"

    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=lambda: new_id("image"))
    task_id: Mapped[str] = mapped_column(ForeignKey("tasks.id"), nullable=False)
    image_url: Mapped[str] = mapped_column(String(500), nullable=False)
    sort_order: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    task: Mapped[Task] = relationship(back_populates="images")


class AIResult(Base):
    __tablename__ = "ai_results"

    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=lambda: new_id("result"))
    task_id: Mapped[str] = mapped_column(ForeignKey("tasks.id"), nullable=False, unique=True)
    analysis_json: Mapped[str] = mapped_column(Text, nullable=False)
    image_plan_json: Mapped[str] = mapped_column(Text, nullable=False)
    video_scripts_json: Mapped[str] = mapped_column(Text, nullable=False)
    compliance_json: Mapped[str] = mapped_column(Text, nullable=False)
    markdown_content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    task: Mapped[Task] = relationship(back_populates="result")
