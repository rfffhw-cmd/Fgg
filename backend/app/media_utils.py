from __future__ import annotations

import math
import shutil
import subprocess
from pathlib import Path


def ffmpeg_available() -> bool:
    return shutil.which("ffmpeg") is not None and shutil.which("ffprobe") is not None


def run_command(command: list[str]) -> tuple[bool, str]:
    try:
        completed = subprocess.run(command, capture_output=True, text=True, check=True)
        return True, completed.stdout.strip() or completed.stderr.strip()
    except subprocess.CalledProcessError as error:
        return False, error.stderr.strip() or error.stdout.strip() or str(error)


def probe_duration(path: Path) -> float | None:
    if not ffmpeg_available() or not path.exists():
        return None

    ok, output = run_command([
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(path),
    ])
    if not ok or not output:
        return None

    try:
        return float(output)
    except ValueError:
        return None


def format_duration_label(total_seconds: float | None) -> str:
    if total_seconds is None:
        return "قيد التحليل"
    total = int(total_seconds)
    hours = total // 3600
    minutes = (total % 3600) // 60
    seconds = total % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def extract_audio(input_path: Path, output_path: Path) -> bool:
    ok, _ = run_command([
        "ffmpeg",
        "-y",
        "-i",
        str(input_path),
        "-vn",
        "-ac",
        "1",
        "-ar",
        "16000",
        str(output_path),
    ])
    return ok and output_path.exists()


def build_atempo_filter(speed_factor: float) -> str:
    speed_factor = max(0.5, min(speed_factor, 100.0))
    filters: list[str] = []
    remaining = speed_factor
    while remaining > 2.0:
        filters.append("atempo=2.0")
        remaining /= 2.0
    while remaining < 0.5:
        filters.append("atempo=0.5")
        remaining /= 0.5
    filters.append(f"atempo={remaining:.5f}")
    return ",".join(filters)


def stretch_audio_to_duration(input_path: Path, target_seconds: float, output_path: Path) -> bool:
    current_duration = probe_duration(input_path)
    if current_duration is None or current_duration <= 0 or target_seconds <= 0:
        return False
    speed_factor = current_duration / target_seconds
    filter_chain = build_atempo_filter(speed_factor)
    ok, _ = run_command([
        "ffmpeg",
        "-y",
        "-i",
        str(input_path),
        "-filter:a",
        filter_chain,
        str(output_path),
    ])
    return ok and output_path.exists()


def generate_silence(duration_seconds: float, output_path: Path) -> bool:
    duration_seconds = max(duration_seconds, 0.01)
    ok, _ = run_command([
        "ffmpeg",
        "-y",
        "-f",
        "lavfi",
        "-i",
        "anullsrc=r=24000:cl=mono",
        "-t",
        f"{duration_seconds:.3f}",
        str(output_path),
    ])
    return ok and output_path.exists()


def concat_audio(parts: list[Path], output_path: Path) -> bool:
    list_file = output_path.with_suffix(".txt")
    list_file.write_text("\n".join([f"file '{part.as_posix()}'" for part in parts]), encoding="utf-8")
    ok, _ = run_command([
        "ffmpeg",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        str(list_file),
        "-c",
        "copy",
        str(output_path),
    ])
    return ok and output_path.exists()


def merge_video_with_audio(video_path: Path, audio_path: Path, output_path: Path) -> bool:
    ok, _ = run_command([
        "ffmpeg",
        "-y",
        "-i",
        str(video_path),
        "-i",
        str(audio_path),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "copy",
        "-shortest",
        str(output_path),
    ])
    return ok and output_path.exists()
