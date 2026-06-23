from __future__ import annotations

import json
import os
import shutil
import subprocess
import threading
import time
from pathlib import Path

from .database import SessionLocal
from .models import Project
from .storage import STORAGE_DIR

_active_jobs: set[str] = set()
_lock = threading.Lock()


def queue_project_processing(project_id: str) -> bool:
    with _lock:
        if project_id in _active_jobs:
            return False
        _active_jobs.add(project_id)

    thread = threading.Thread(target=_run_pipeline, args=(project_id,), daemon=True)
    thread.start()
    return True


def _set_project_fields(project_id: str, **updates) -> Project | None:
    db = SessionLocal()
    try:
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            return None
        for key, value in updates.items():
            setattr(project, key, value)
        db.add(project)
        db.commit()
        db.refresh(project)
        return project
    finally:
        db.close()


def _append_log(project_id: str, message: str) -> None:
    db = SessionLocal()
    try:
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            return
        logs = list(project.processing_logs or [])
        logs.append(message)
        project.processing_logs = logs[-25:]
        db.add(project)
        db.commit()
    finally:
        db.close()


def _ffmpeg_available() -> bool:
    return shutil.which("ffmpeg") is not None and shutil.which("ffprobe") is not None


def _run_command(command: list[str]) -> tuple[bool, str]:
    try:
        completed = subprocess.run(command, capture_output=True, text=True, check=True)
        return True, completed.stdout.strip() or completed.stderr.strip()
    except subprocess.CalledProcessError as error:
        return False, error.stderr.strip() or error.stdout.strip() or str(error)


def _detect_duration(input_path: Path) -> str:
    if not _ffmpeg_available():
        return "قيد التحليل"

    ok, output = _run_command([
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(input_path),
    ])
    if not ok or not output:
        return "قيد التحليل"

    try:
        total_seconds = int(float(output))
    except ValueError:
        return "قيد التحليل"

    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def _create_placeholder_outputs(project: Project, input_path: Path, work_dir: Path) -> tuple[list[str], list[dict], str]:
    outputs: list[str] = []
    assets: list[dict] = []

    transcript_preview = (
        f"مشروع: {project.title}\n"
        f"اللغة المصدر: {project.source_language}\n"
        f"اللغات المستهدفة: {', '.join(project.target_languages or [project.target_language])}\n"
        f"عدد الشخصيات: {project.detected_speakers}\n\n"
        "هذه معاينة نصية أولية لمسار المعالجة.\n"
        "في المرحلة التالية سيتم ربط WhisperX والترجمة وTTS الفعلي لإنتاج دبلجة حقيقية لكل شخصية."
    )

    transcript_path = work_dir / "transcript_preview.txt"
    transcript_path.write_text(transcript_preview, encoding="utf-8")
    outputs.append("TXT Transcript Preview")
    assets.append({
        "label": "Transcript Preview",
        "kind": "txt",
        "url": f"/uploads/{project.id}/artifacts/transcript_preview.txt",
    })

    manifest = {
        "project_id": project.id,
        "title": project.title,
        "source_language": project.source_language,
        "target_languages": project.target_languages or [project.target_language],
        "multi_speaker": project.multi_speaker,
        "speaker_profiles": project.speaker_profiles or [],
        "speed_mode": project.speed_mode,
        "lip_sync": project.lip_sync,
    }
    manifest_path = work_dir / "dubbing_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    outputs.append("JSON Manifest")
    assets.append({
        "label": "Dubbing Manifest",
        "kind": "json",
        "url": f"/uploads/{project.id}/artifacts/dubbing_manifest.json",
    })

    for target in project.target_languages or [project.target_language]:
        srt_content = "1\n00:00:00,000 --> 00:00:04,000\nPlaceholder subtitle for language: {}\n".format(target)
        srt_path = work_dir / f"subtitles_{target}.srt"
        srt_path.write_text(srt_content, encoding="utf-8")
        outputs.append(f"SRT {target.upper()}")
        assets.append({
            "label": f"Subtitles {target.upper()}",
            "kind": "srt",
            "url": f"/uploads/{project.id}/artifacts/subtitles_{target}.srt",
        })

    if _ffmpeg_available():
        audio_path = work_dir / "source_audio.wav"
        ok, _ = _run_command([
            "ffmpeg",
            "-y",
            "-i",
            str(input_path),
            "-vn",
            "-ac",
            "1",
            "-ar",
            "16000",
            str(audio_path),
        ])
        if ok and audio_path.exists():
            outputs.append("WAV Source Audio")
            assets.append({
                "label": "Source Audio",
                "kind": "wav",
                "url": f"/uploads/{project.id}/artifacts/source_audio.wav",
            })

    return outputs, assets, transcript_preview


def _run_pipeline(project_id: str) -> None:
    try:
        db = SessionLocal()
        try:
            project = db.query(Project).filter(Project.id == project_id).first()
            if not project or not project.stored_path:
                return
            input_path = Path(project.stored_path)
        finally:
            db.close()

        _set_project_fields(project_id, status="processing", progress=20, render_mode="hybrid-demo")
        _append_log(project_id, "تم إدخال المشروع إلى محرك الدبلجة.")
        time.sleep(1)

        duration_label = _detect_duration(input_path)
        _set_project_fields(project_id, duration_label=duration_label, progress=34)
        _append_log(project_id, "تم تحليل مدة الفيديو وبيانات الوسائط الأساسية.")
        time.sleep(1)

        db = SessionLocal()
        try:
            project = db.query(Project).filter(Project.id == project_id).first()
            if not project:
                return
            detected = max(project.detected_speakers or 0, 4 if project.multi_speaker else 1)
            project.detected_speakers = detected
            if not project.speaker_profiles:
                project.speaker_profiles = (
                    [f"شخصية {index + 1} → صوت مخصص {index + 1}" for index in range(detected)]
                    if project.multi_speaker
                    else ["المتحدث الرئيسي → صوت واحد مخصص"]
                )
            project.progress = 52
            project.processing_logs = list(project.processing_logs or []) + [
                "تم فصل المتحدثين وتخصيص ملفات شخصية صوتية أولية."
            ]
            db.add(project)
            db.commit()
        finally:
            db.close()
        time.sleep(1)

        work_dir = STORAGE_DIR / project_id / "artifacts"
        work_dir.mkdir(parents=True, exist_ok=True)
        db = SessionLocal()
        try:
            project = db.query(Project).filter(Project.id == project_id).first()
            if not project:
                return
            outputs, assets, transcript_preview = _create_placeholder_outputs(project, input_path, work_dir)
            project.outputs = outputs
            project.output_assets = assets
            project.transcript_preview = transcript_preview
            project.progress = 82
            logs = list(project.processing_logs or [])
            logs.append("تم إنشاء ملفات أولية: Transcript / Manifest / Subtitles / Audio extraction عند توفر FFmpeg.")
            project.processing_logs = logs[-25:]
            db.add(project)
            db.commit()
        finally:
            db.close()
        time.sleep(1)

        _set_project_fields(project_id, status="review", progress=100)
        _append_log(project_id, "اكتملت المرحلة الأولى من محرك الدبلجة. يمكن الآن ربط WhisperX وTTS الفعلي للإخراج النهائي.")
    finally:
        with _lock:
            _active_jobs.discard(project_id)
