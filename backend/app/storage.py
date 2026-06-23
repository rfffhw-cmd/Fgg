from __future__ import annotations

import os
import re
from pathlib import Path

from fastapi import UploadFile

STORAGE_DIR = Path(os.getenv("STORAGE_DIR", "./uploads"))
ALLOWED_EXTENSIONS = {".mp4", ".mov", ".mkv", ".avi", ".webm"}


def ensure_storage_dir() -> None:
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)


def sanitize_filename(filename: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", filename).strip("-")
    return cleaned or "video-upload.bin"


async def save_upload_file(project_id: str, file: UploadFile) -> tuple[str, str]:
    ensure_storage_dir()
    original_name = file.filename or "upload.bin"
    safe_name = sanitize_filename(original_name)
    suffix = Path(safe_name).suffix.lower()

    if suffix and suffix not in ALLOWED_EXTENSIONS:
        allowed = ", ".join(sorted(ALLOWED_EXTENSIONS))
        raise ValueError(f"Unsupported file type. Allowed: {allowed}")

    project_dir = STORAGE_DIR / project_id
    project_dir.mkdir(parents=True, exist_ok=True)
    destination = project_dir / safe_name

    with destination.open("wb") as output:
        while True:
            chunk = await file.read(1024 * 1024)
            if not chunk:
                break
            output.write(chunk)

    await file.close()
    return safe_name, str(destination.resolve())
