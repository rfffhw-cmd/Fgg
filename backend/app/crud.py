from __future__ import annotations

from uuid import uuid4

from sqlalchemy.orm import Session

from .models import Project
from .schemas import ProjectCreate


SEED_PROJECTS = [
    {
        "id": "proj_demo_001",
        "title": "Marketing Campaign Video",
        "source_language": "en",
        "target_language": "ar",
        "voice_type": "natural_female",
        "status": "processing",
        "progress": 72,
        "duration_label": "01:48:39",
        "notes": "احتفظ بالموسيقى الخلفية واجعل النبرة إعلانية وواضحة.",
        "outputs": ["mp4", "srt", "txt"],
        "file_name": "marketing-campaign.mp4",
        "stored_path": None,
    },
    {
        "id": "proj_demo_002",
        "title": "Corporate Training",
        "source_language": "ar",
        "target_language": "en",
        "voice_type": "natural_male",
        "status": "review",
        "progress": 93,
        "duration_label": "02:14:11",
        "notes": "التركيز على الوضوح التعليمي وتقليل السرعة قليلًا.",
        "outputs": ["mp4", "srt", "txt", "mp3"],
        "file_name": "corporate-training.mov",
        "stored_path": None,
    },
    {
        "id": "proj_demo_003",
        "title": "Product Demo LATAM",
        "source_language": "es",
        "target_language": "en",
        "voice_type": "marketing_voice",
        "status": "completed",
        "progress": 100,
        "duration_label": "00:37:45",
        "notes": "نسخة موجهة للسوق الأمريكي.",
        "outputs": ["mp4", "srt", "txt", "mp3"],
        "file_name": "latam-product-demo.mkv",
        "stored_path": None,
    },
]


def ensure_seed_data(db: Session) -> None:
    existing = db.query(Project).count()
    if existing > 0:
        return

    for item in SEED_PROJECTS:
        db.add(Project(**item))
    db.commit()


def _build_steps(progress: int, status: str) -> list[dict]:
    steps = [
        {
            "key": "upload",
            "label": "رفع الملف والتحقق",
            "description": "حفظ الفيديو في التخزين وفحص الصيغة والحجم.",
        },
        {
            "key": "transcription",
            "label": "استخراج النص والتوقيت",
            "description": "تحويل الكلام إلى نص مع كشف اللغة والمتحدثين.",
        },
        {
            "key": "translation",
            "label": "الترجمة وتوليد الأصوات",
            "description": "ترجمة النص للغة الهدف ثم إنشاء المقاطع الصوتية.",
        },
        {
            "key": "render",
            "label": "الدمج والإخراج النهائي",
            "description": "دمج الصوت الجديد مع الفيديو وتوليد ملفات التصدير.",
        },
    ]

    if status == "queued":
        states = ["processing", "pending", "pending", "pending"]
    elif progress < 25:
        states = ["processing", "pending", "pending", "pending"]
    elif progress < 55:
        states = ["done", "processing", "pending", "pending"]
    elif progress < 90:
        states = ["done", "done", "processing", "pending"]
    elif progress < 100:
        states = ["done", "done", "done", "processing"]
    else:
        states = ["done", "done", "done", "done"]

    return [{**step, "status": states[index]} for index, step in enumerate(steps)]


def to_summary(project: Project) -> dict:
    created_at = project.created_at.isoformat().replace("+00:00", "Z") if project.created_at else ""
    return {
        "id": project.id,
        "title": project.title,
        "source_language": project.source_language,
        "target_language": project.target_language,
        "voice_type": project.voice_type,
        "status": project.status,
        "progress": project.progress,
        "duration_label": project.duration_label,
        "created_at": created_at,
    }


def to_detail(project: Project) -> dict:
    summary = to_summary(project)
    file_url = f"/uploads/{project.id}/{project.file_name}" if project.file_name else None
    return {
        **summary,
        "notes": project.notes,
        "outputs": project.outputs or [],
        "steps": _build_steps(project.progress, project.status),
        "file_name": project.file_name,
        "file_url": file_url,
    }


def list_projects(db: Session) -> list[dict]:
    projects = db.query(Project).order_by(Project.created_at.desc()).all()
    return [to_summary(project) for project in projects]


def get_project(db: Session, project_id: str) -> dict | None:
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        return None
    return to_detail(project)


def create_project(db: Session, payload: ProjectCreate) -> dict:
    project = Project(
        id=f"proj_{uuid4().hex[:10]}",
        title=payload.title,
        source_language=payload.source_language,
        target_language=payload.target_language,
        voice_type=payload.voice_type,
        status="queued",
        progress=5,
        duration_label="غير معروف بعد",
        notes=payload.notes,
        outputs=["mp4", "srt", "txt"],
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return to_summary(project)


def attach_file(db: Session, project_id: str, file_name: str, stored_path: str) -> dict | None:
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        return None

    project.file_name = file_name
    project.stored_path = stored_path
    if project.status == "queued":
        project.status = "processing"
        project.progress = 18
        if project.duration_label == "غير معروف بعد":
            project.duration_label = "قيد التحليل"

    db.add(project)
    db.commit()
    db.refresh(project)
    return to_detail(project)


def get_admin_metrics(db: Session) -> dict:
    projects = db.query(Project).all()
    active_projects = sum(1 for project in projects if project.status in {"queued", "processing", "review"})
    completed = sum(1 for project in projects if project.status == "completed")
    return {
        "total_users": 1284,
        "active_projects": active_projects,
        "completed_this_month": completed,
        "gpu_usage_percent": 78,
    }
