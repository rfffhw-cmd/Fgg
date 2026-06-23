from typing import Literal

from pydantic import BaseModel, Field

LanguageCode = Literal["auto", "ar", "en", "es"]
ProjectStatus = Literal["queued", "processing", "review", "completed"]
StepStatus = Literal["pending", "processing", "done"]


class ProjectCreate(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    source_language: LanguageCode = "auto"
    target_language: Literal["ar", "en", "es"]
    voice_type: str = Field(default="natural_female", min_length=2, max_length=80)
    notes: str | None = Field(default=None, max_length=2000)


class ProjectSummary(BaseModel):
    id: str
    title: str
    source_language: LanguageCode
    target_language: Literal["ar", "en", "es"]
    voice_type: str
    status: ProjectStatus
    progress: int
    duration_label: str
    created_at: str


class ProcessingStep(BaseModel):
    key: str
    label: str
    status: StepStatus
    description: str


class ProjectDetail(ProjectSummary):
    notes: str | None = None
    outputs: list[str] = Field(default_factory=list)
    steps: list[ProcessingStep] = Field(default_factory=list)
    file_name: str | None = None
    file_url: str | None = None


class ProjectUploadResponse(BaseModel):
    project_id: str
    file_name: str
    file_url: str | None = None
    message: str


class AdminMetrics(BaseModel):
    total_users: int
    active_projects: int
    completed_this_month: int
    gpu_usage_percent: int
