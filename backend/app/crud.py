from __future__ import annotations

from uuid import uuid4

from sqlalchemy.orm import Session

from .models import Project
from .schemas import ProjectCreate


SEED_PROJECTS = [
    {
        "id": "proj_demo_001",
        "title": "Epic Movie Trailer",
        "source_language": "auto",
        "target_language": "ar",
        "target_languages": ["ar", "en", "es"],
        "voice_type": "cinematic_multi_cast",
        "multi_speaker": True,
        "speaker_separation": True,
        "lip_sync": True,
        "speed_mode": "balanced",
        "detected_speakers": 4,
        "speaker_profiles": [
            "الشخصية 1 → صوت عربي رجالي عميق",
            "الشخصية 2 → صوت عربي نسائي درامي",
            "الشخصية 3 → صوت إنجليزي شبابي",
            "الشخصية 4 → صوت إسباني قوي",
        ],
        "status": "processing",
        "progress": 72,
        "duration_label": "01:48:39",
        "notes": "اكتشاف تلقائي للغة المصدر مع فصل المتحدثين ومزامنة كل شخصية بصوت مستقل وإخراج سريع.",
        "outputs": ["MP4 لكل لغة", "SRT متعدد اللغات", "TXT النص الكامل"],
        "processing_logs": [
            "تم رفع الفيديو بنجاح.",
            "تم تحليل لغة المصدر تلقائيًا.",
            "تم فصل 4 شخصيات وإسناد أصوات أولية لها.",
        ],
        "output_assets": [],
        "transcript_preview": "معاينة نصية أولية لمشروع Epic Movie Trailer.",
        "render_mode": "hybrid-demo",
        "file_name": "epic-movie-trailer.mp4",
        "stored_path": None,
    },
    {
        "id": "proj_demo_002",
        "title": "Corporate Training Global",
        "source_language": "ar",
        "target_language": "en",
        "target_languages": ["en", "es"],
        "voice_type": "natural_male",
        "multi_speaker": False,
        "speaker_separation": False,
        "lip_sync": False,
        "speed_mode": "fast",
        "detected_speakers": 1,
        "speaker_profiles": ["المتحدث الرئيسي → صوت إنجليزي تدريبي واضح"],
        "status": "review",
        "progress": 93,
        "duration_label": "02:14:11",
        "notes": "نسخة تدريبية سريعة بإخراج إنجليزي وإسباني بدون مزامنة شفاه كاملة.",
        "outputs": ["MP4 لكل لغة", "SRT", "MP3"],
        "processing_logs": [
            "تم تحليل الملف.",
            "تم التأكد من وجود متحدث واحد.",
            "تم إنشاء ملفات نصية وصوتية أولية.",
        ],
        "output_assets": [],
        "transcript_preview": "معاينة نصية أولية لمشروع Corporate Training Global.",
        "render_mode": "hybrid-demo",
        "file_name": "corporate-training.mov",
        "stored_path": None,
    },
    {
        "id": "proj_demo_003",
        "title": "Product Demo LATAM",
        "source_language": "es",
        "target_language": "en",
        "target_languages": ["en", "ar"],
        "voice_type": "marketing_voice",
        "multi_speaker": True,
        "speaker_separation": True,
        "lip_sync": True,
        "speed_mode": "studio",
        "detected_speakers": 2,
        "speaker_profiles": [
            "المقدمة → صوت إنجليزي تسويقي",
            "الضيف → صوت عربي احترافي",
        ],
        "status": "completed",
        "progress": 100,
        "duration_label": "00:37:45",
        "notes": "نسخة موجهة لسوقين مختلفين مع الحفاظ على اختلاف الأصوات بين الشخصيات.",
        "outputs": ["MP4 لكل لغة", "SRT", "TXT", "MP3"],
        "processing_logs": [
            "تمت جميع مراحل التحليل النصي.",
            "تمت الترجمة وإنشاء المسارات الصوتية.",
            "تم تجهيز ملفات الإخراج النهائية.",
        ],
        "output_assets": [],
        "transcript_preview": "معاينة نصية أولية لمشروع Product Demo LATAM.",
        "render_mode": "hybrid-demo",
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
            "description": "حفظ الفيديو في التخزين وفحص الصيغة والحجم وتحضير المقاطع.",
        },
        {
            "key": "diarization",
            "label": "اكتشاف اللغة وفصل المتحدثين",
            "description": "تحديد لغة المصدر تلقائيًا وفصل كل شخصية مع التوقيت الخاص بها.",
        },
        {
            "key": "translation",
            "label": "الترجمة وتخصيص الأصوات",
            "description": "ترجمة الحوار إلى العربية والإنجليزية والإسبانية ثم إسناد صوت مختلف لكل شخصية.",
        },
        {
            "key": "render",
            "label": "مزامنة الشفاه والإخراج السريع",
            "description": "مزامنة الصوت مع كل شخصية وتجهيز ملفات MP4 النهائية بأسرع وضع ممكن.",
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
        "target_languages": project.target_languages or [project.target_language],
        "voice_type": project.voice_type,
        "multi_speaker": project.multi_speaker,
        "lip_sync": project.lip_sync,
        "speed_mode": project.speed_mode,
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
        "speaker_separation": project.speaker_separation,
        "detected_speakers": project.detected_speakers,
        "speaker_profiles": project.speaker_profiles or [],
        "processing_logs": project.processing_logs or [],
        "output_assets": project.output_assets or [],
        "transcript_preview": project.transcript_preview,
        "render_mode": project.render_mode,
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
    target_languages = payload.target_languages or [payload.target_language]
    project = Project(
        id=f"proj_{uuid4().hex[:10]}",
        title=payload.title,
        source_language=payload.source_language,
        target_language=payload.target_language,
        target_languages=target_languages,
        voice_type=payload.voice_type,
        multi_speaker=payload.multi_speaker,
        speaker_separation=payload.speaker_separation,
        lip_sync=payload.lip_sync,
        speed_mode=payload.speed_mode,
        detected_speakers=0,
        speaker_profiles=[],
        status="queued",
        progress=5,
        duration_label="قيد التحليل الذكي",
        notes=payload.notes,
        outputs=["MP4 لكل لغة", "SRT متعدد اللغات", "TXT النص الكامل"],
        processing_logs=["تم إنشاء المشروع. بانتظار رفع الملف وبدء المحرك."],
        output_assets=[],
        transcript_preview=None,
        render_mode="hybrid-demo",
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
        project.detected_speakers = 4 if project.multi_speaker else 1
        project.speaker_profiles = (
            [
                "شخصية 1 → صوت مخصص 1",
                "شخصية 2 → صوت مخصص 2",
                "شخصية 3 → صوت مخصص 3",
                "شخصية 4 → صوت مخصص 4",
            ]
            if project.multi_speaker
            else ["المتحدث الرئيسي → صوت واحد مخصص"]
        )
        project.processing_logs = list(project.processing_logs or []) + [
            "تم رفع الملف وربطه بالمشروع.",
            "تم إرسال المشروع إلى محرك الدبلجة.",
        ]
        if project.duration_label == "قيد التحليل الذكي":
            project.duration_label = "قيد تحليل اللغة والمتحدثين"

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
