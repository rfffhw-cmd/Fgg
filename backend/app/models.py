from __future__ import annotations

from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import JSON

from .database import Base


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    source_language: Mapped[str] = mapped_column(String(32), default="auto", nullable=False)
    target_language: Mapped[str] = mapped_column(String(10), nullable=False)
    target_languages: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    voice_type: Mapped[str] = mapped_column(String(80), default="natural_female", nullable=False)
    multi_speaker: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    speaker_separation: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    lip_sync: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    speed_mode: Mapped[str] = mapped_column(String(20), default="balanced", nullable=False)
    detected_speakers: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    speaker_profiles: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    processing_logs: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    output_assets: Mapped[list[dict]] = mapped_column(JSON, default=list, nullable=False)
    transcript_preview: Mapped[str | None] = mapped_column(Text, nullable=True)
    render_mode: Mapped[str] = mapped_column(String(32), default="hybrid-demo", nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="queued", nullable=False)
    progress: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    duration_label: Mapped[str] = mapped_column(String(40), default="غير معروف بعد", nullable=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    outputs: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    file_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    stored_path: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
