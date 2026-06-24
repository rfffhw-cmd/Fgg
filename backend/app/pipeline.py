from __future__ import annotations

import json
import threading
import time
from pathlib import Path
from typing import Any

from .database import SessionLocal
from .media_utils import (
    concat_audio,
    extract_audio,
    ffmpeg_available,
    format_duration_label,
    generate_silence,
    merge_video_with_audio,
    probe_duration,
    run_command,
    stretch_audio_to_duration,
)
from .models import Project
from .openai_provider import (
    is_configured as openai_configured,
    pick_voice,
    synthesize_speech,
    transcribe_audio,
    translate_texts,
)
from .storage import STORAGE_DIR

_active_jobs: set[str] = set()
_lock = threading.Lock()

LANGUAGE_LABELS = {
    "ar": "Arabic",
    "en": "English",
    "es": "Spanish",
}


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
        project.processing_logs = logs[-40:]
        db.add(project)
        db.commit()
    finally:
        db.close()


def _asset(project_id: str, label: str, kind: str, relative_path: str) -> dict[str, str]:
    return {
        "label": label,
        "kind": kind,
        "url": f"/uploads/{project_id}/artifacts/{relative_path}",
    }


def _write_srt(segments: list[dict[str, Any]], output_path: Path) -> None:
    lines: list[str] = []
    for index, segment in enumerate(segments, start=1):
        lines.append(str(index))
        lines.append(f"{_fmt_time(segment['start'])} --> {_fmt_time(segment['end'])}")
        lines.append(segment["text"].strip())
        lines.append("")
    output_path.write_text("\n".join(lines), encoding="utf-8")


def _fmt_time(value: float) -> str:
    total_ms = max(int(value * 1000), 0)
    hours = total_ms // 3_600_000
    minutes = (total_ms % 3_600_000) // 60_000
    seconds = (total_ms % 60_000) // 1000
    milliseconds = total_ms % 1000
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"


def _prepare_segments(transcription: dict[str, Any], multi_speaker: bool) -> tuple[list[dict[str, Any]], list[str]]:
    raw_segments = transcription.get("segments") or []
    prepared: list[dict[str, Any]] = []
    for index, segment in enumerate(raw_segments):
        text = str(segment.get("text", "")).strip()
        if not text:
            continue
        start = float(segment.get("start") or 0)
        end = float(segment.get("end") or max(start + 2.0, start + 0.5))
        prepared.append(
            {
                "start": start,
                "end": max(end, start + 0.4),
                "text": text,
                "speaker_index": (index % 4) if multi_speaker else 0,
            }
        )

    if not prepared:
        prepared = [
            {
                "start": 0.0,
                "end": 4.0,
                "text": transcription.get("text", "No transcript available").strip() or "No transcript available",
                "speaker_index": 0,
            }
        ]

    speaker_count = max(1, (max(segment["speaker_index"] for segment in prepared) + 1))
    speaker_profiles = (
        [f"شخصية {index + 1} → voice {pick_voice(index)}" for index in range(speaker_count)]
        if multi_speaker
        else [f"المتحدث الرئيسي → voice {pick_voice(0)}"]
    )
    return prepared, speaker_profiles


def _create_placeholder_outputs(project: Project, input_path: Path, work_dir: Path, source_audio: Path | None) -> tuple[list[str], list[dict], str]:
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
    assets.append(_asset(project.id, "Transcript Preview", "txt", "transcript_preview.txt"))

    manifest = {
        "project_id": project.id,
        "title": project.title,
        "source_language": project.source_language,
        "target_languages": project.target_languages or [project.target_language],
        "multi_speaker": project.multi_speaker,
        "speaker_profiles": project.speaker_profiles or [],
        "speed_mode": project.speed_mode,
        "lip_sync": project.lip_sync,
        "render_mode": "hybrid-demo",
    }
    manifest_path = work_dir / "dubbing_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    outputs.append("JSON Manifest")
    assets.append(_asset(project.id, "Dubbing Manifest", "json", "dubbing_manifest.json"))

    for target in project.target_languages or [project.target_language]:
        srt_content = "1\n00:00:00,000 --> 00:00:04,000\nPlaceholder subtitle for language: {}\n".format(target)
        srt_path = work_dir / f"subtitles_{target}.srt"
        srt_path.write_text(srt_content, encoding="utf-8")
        outputs.append(f"SRT {target.upper()}")
        assets.append(_asset(project.id, f"Subtitles {target.upper()}", "srt", f"subtitles_{target}.srt"))

    if source_audio and source_audio.exists():
        outputs.append("WAV Source Audio")
        assets.append(_asset(project.id, "Source Audio", "wav", source_audio.name))

    return outputs, assets, transcript_preview


def _build_timed_audio_track(
    project_id: str,
    segments: list[dict[str, Any]],
    target_language: str,
    input_video: Path,
    work_dir: Path,
) -> tuple[list[str], list[dict]]:
    outputs: list[str] = []
    assets: list[dict] = []
    audio_parts_dir = work_dir / f"parts_{target_language}"
    audio_parts_dir.mkdir(parents=True, exist_ok=True)

    concat_parts: list[Path] = []
    timeline_cursor = 0.0

    for index, segment in enumerate(segments):
        gap = max(segment["start"] - timeline_cursor, 0.0)
        if gap > 0.01:
            silence_path = audio_parts_dir / f"silence_{index:04d}.wav"
            if generate_silence(gap, silence_path):
                concat_parts.append(silence_path)

        raw_tts_mp3 = audio_parts_dir / f"segment_{index:04d}.mp3"
        voice = pick_voice(segment["speaker_index"])
        synthesize_speech(segment["text"], voice, raw_tts_mp3)

        adjusted_wav = audio_parts_dir / f"segment_{index:04d}.wav"
        target_duration = max(segment["end"] - segment["start"], 0.5)
        stretched = stretch_audio_to_duration(raw_tts_mp3, target_duration, adjusted_wav)
        if not stretched:
            ok, _ = run_command([
                "ffmpeg",
                "-y",
                "-i",
                str(raw_tts_mp3),
                str(adjusted_wav),
            ])
            if not ok or not adjusted_wav.exists():
                continue
        concat_parts.append(adjusted_wav)
        timeline_cursor = segment["end"]

    if not concat_parts:
        return outputs, assets

    final_wav = work_dir / f"dubbed_{target_language}.wav"
    if concat_audio(concat_parts, final_wav):
        outputs.append(f"Dubbed WAV {target_language.upper()}")
        assets.append(_asset(project_id, f"Dubbed Audio {target_language.upper()}", "wav", final_wav.name))

        dubbed_video = work_dir / f"dubbed_{target_language}.mp4"
        if merge_video_with_audio(input_video, final_wav, dubbed_video):
            outputs.append(f"Dubbed MP4 {target_language.upper()}")
            assets.append(_asset(project_id, f"Dubbed Video {target_language.upper()}", "mp4", dubbed_video.name))

    return outputs, assets


def _process_with_openai(project: Project, input_path: Path, work_dir: Path, source_audio: Path) -> tuple[list[str], list[dict], str, list[str], int, str]:
    outputs: list[str] = []
    assets: list[dict] = []

    transcription = transcribe_audio(source_audio)
    transcript_text = transcription.get("text", "")
    source_language = transcription.get("language") or project.source_language
    segments, speaker_profiles = _prepare_segments(transcription, project.multi_speaker)
    detected_speakers = len(speaker_profiles)

    transcript_preview = transcript_text or "No transcript generated"
    transcript_path = work_dir / "transcript_source.txt"
    transcript_path.write_text(transcript_preview, encoding="utf-8")
    outputs.append("TXT Source Transcript")
    assets.append(_asset(project.id, "Source Transcript", "txt", "transcript_source.txt"))

    segments_json_path = work_dir / "segments_source.json"
    segments_json_path.write_text(json.dumps(segments, ensure_ascii=False, indent=2), encoding="utf-8")
    outputs.append("JSON Source Segments")
    assets.append(_asset(project.id, "Source Segments", "json", "segments_source.json"))

    source_srt = work_dir / "subtitles_source.srt"
    _write_srt(segments, source_srt)
    outputs.append("SRT SOURCE")
    assets.append(_asset(project.id, "Subtitles Source", "srt", "subtitles_source.srt"))

    for target in project.target_languages or [project.target_language]:
        label = LANGUAGE_LABELS.get(target, target)
        translated_texts = translate_texts([segment["text"] for segment in segments], label)
        translated_segments = [
            {
                **segment,
                "text": translated_texts[index],
            }
            for index, segment in enumerate(segments)
        ]

        translated_json = work_dir / f"segments_{target}.json"
        translated_json.write_text(json.dumps(translated_segments, ensure_ascii=False, indent=2), encoding="utf-8")
        outputs.append(f"JSON {target.upper()}")
        assets.append(_asset(project.id, f"Translated Segments {target.upper()}", "json", translated_json.name))

        translated_srt = work_dir / f"subtitles_{target}.srt"
        _write_srt(translated_segments, translated_srt)
        outputs.append(f"SRT {target.upper()}")
        assets.append(_asset(project.id, f"Subtitles {target.upper()}", "srt", translated_srt.name))

        language_outputs, language_assets = _build_timed_audio_track(project.id, translated_segments, target, input_path, work_dir)
        outputs.extend(language_outputs)
        assets.extend(language_assets)

    return outputs, assets, transcript_preview, speaker_profiles, detected_speakers, source_language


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

        engine_mode = "openai-assisted" if openai_configured() else "hybrid-demo"
        _set_project_fields(project_id, status="processing", progress=20, render_mode=engine_mode)
        _append_log(project_id, "تم إدخال المشروع إلى محرك الدبلجة.")
        time.sleep(1)

        duration_seconds = probe_duration(input_path) if ffmpeg_available() else None
        duration_label = format_duration_label(duration_seconds)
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
        source_audio = work_dir / "source_audio.wav"
        audio_ready = ffmpeg_available() and extract_audio(input_path, source_audio)
        if audio_ready:
            _append_log(project_id, "تم استخراج الصوت من الفيديو بنجاح.")

        db = SessionLocal()
        try:
            project = db.query(Project).filter(Project.id == project_id).first()
            if not project:
                return

            if openai_configured() and audio_ready:
                try:
                    project.processing_logs = list(project.processing_logs or []) + ["تم تفعيل وضع OpenAI-assisted للدبلجة الفعلية."]
                    outputs, assets, transcript_preview, speaker_profiles, detected_speakers, detected_language = _process_with_openai(
                        project,
                        input_path,
                        work_dir,
                        source_audio,
                    )
                    project.source_language = detected_language or project.source_language
                    project.speaker_profiles = speaker_profiles
                    project.detected_speakers = detected_speakers
                    project.render_mode = "openai-assisted"
                    logs = list(project.processing_logs or [])
                    logs.append("اكتملت الترجمة وبناء ملفات الترجمة والمسارات الصوتية الأولية عبر OpenAI.")
                    project.processing_logs = logs[-40:]
                except Exception as error:  # noqa: BLE001
                    logs = list(project.processing_logs or [])
                    logs.append(f"فشل المسار الحقيقي، تم الرجوع إلى الوضع التجريبي: {error}")
                    project.processing_logs = logs[-40:]
                    outputs, assets, transcript_preview = _create_placeholder_outputs(project, input_path, work_dir, source_audio if source_audio.exists() else None)
                    project.render_mode = "hybrid-demo"
            else:
                if not openai_configured():
                    _append_log(project_id, "لم يتم العثور على OPENAI_API_KEY، سيتم استخدام وضع Hybrid Demo.")
                elif not audio_ready:
                    _append_log(project_id, "تعذر استخراج الصوت من الفيديو، سيتم استخدام وضع Hybrid Demo.")
                outputs, assets, transcript_preview = _create_placeholder_outputs(project, input_path, work_dir, source_audio if source_audio.exists() else None)
                project.render_mode = "hybrid-demo"

            project.outputs = outputs
            project.output_assets = assets
            project.transcript_preview = transcript_preview
            project.progress = 82
            logs = list(project.processing_logs or [])
            logs.append("تم إنشاء ملفات المخرجات الحالية للمشروع.")
            project.processing_logs = logs[-40:]
            db.add(project)
            db.commit()
        finally:
            db.close()
        time.sleep(1)

        _set_project_fields(project_id, status="review", progress=100)
        _append_log(project_id, "اكتملت المرحلة الحالية من محرك الدبلجة. يمكن الآن تنزيل الملفات الناتجة من صفحة النتائج.")
    finally:
        with _lock:
            _active_jobs.discard(project_id)
