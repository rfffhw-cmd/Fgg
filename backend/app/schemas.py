from typing import Literal

from pydantic import BaseModel, Field

LanguageCode = str
SupportedTargetLanguage = Literal["ar", "en", "es"]
ProjectStatus = Literal["queued", "processing", "review", "completed"]
StepStatus = Literal["pending", "processing", "done"]
SpeedMode = Literal["fast", "balanced", "studio"]


class ProjectCreate(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    source_language: LanguageCode = Field(default="auto", min_length=2, max_length=32)
    target_language: SupportedTargetLanguage = "ar"
    target_languages: list[SupportedTargetLanguage] = Field(default_factory=lambda: ["ar", "en", "es"])
    voice_type: str = Field(default="natural_female", min_length=2, max_length=80)
    multi_speaker: bool = True
    speaker_separation: bool = True
    lip_sync: bool = True
    speed_mode: SpeedMode = "balanced"
    notes: str | None = Field(default=None, max_length=2000)


class ProjectSummary(BaseModel):
    id: str
    title: str
    source_language: LanguageCode
    target_language: SupportedTargetLanguage
    target_languages: list[SupportedTargetLanguage] = Field(default_factory=list)
    voice_type: str
    multi_speaker: bool
    lip_sync: bool
    speed_mode: SpeedMode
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
    speaker_separation: bool = False
    detected_speakers: int = 0
    speaker_profiles: list[str] = Field(default_factory=list)
    processing_logs: list[str] = Field(default_factory=list)
    output_assets: list[dict] = Field(default_factory=list)
    transcript_preview: str | None = None
    render_mode: str = "hybrid-demo"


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
