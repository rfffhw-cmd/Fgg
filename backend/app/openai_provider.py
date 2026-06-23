from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import httpx

OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_TRANSCRIBE_MODEL = os.getenv("OPENAI_TRANSCRIBE_MODEL", "whisper-1")
OPENAI_TRANSLATE_MODEL = os.getenv("OPENAI_TRANSLATE_MODEL", "gpt-4o-mini")
OPENAI_TTS_MODEL = os.getenv("OPENAI_TTS_MODEL", "tts-1")
OPENAI_TTS_VOICES = [voice.strip() for voice in os.getenv("OPENAI_TTS_VOICES", "alloy,nova,echo,fable,onyx,shimmer").split(",") if voice.strip()]
REQUEST_TIMEOUT = float(os.getenv("OPENAI_REQUEST_TIMEOUT", "300"))


def is_configured() -> bool:
    return bool(OPENAI_API_KEY)


def _headers() -> dict[str, str]:
    return {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
    }


def _extract_json_array(content: str) -> list[str]:
    content = content.strip()
    try:
        parsed = json.loads(content)
        if isinstance(parsed, list):
            return [str(item) for item in parsed]
    except json.JSONDecodeError:
        pass

    start = content.find("[")
    end = content.rfind("]")
    if start != -1 and end != -1 and end > start:
        try:
            parsed = json.loads(content[start : end + 1])
            if isinstance(parsed, list):
                return [str(item) for item in parsed]
        except json.JSONDecodeError:
            return []
    return []


def transcribe_audio(audio_path: Path) -> dict[str, Any]:
    with audio_path.open("rb") as audio_file:
        files = {
            "file": (audio_path.name, audio_file, "audio/wav"),
        }
        data = {
            "model": OPENAI_TRANSCRIBE_MODEL,
            "response_format": "verbose_json",
        }
        response = httpx.post(
            f"{OPENAI_API_BASE}/audio/transcriptions",
            headers=_headers(),
            files=files,
            data=data,
            timeout=REQUEST_TIMEOUT,
        )
    response.raise_for_status()
    payload = response.json()
    return {
        "text": payload.get("text", ""),
        "segments": payload.get("segments", []),
        "language": payload.get("language"),
    }


def translate_texts(texts: list[str], target_language_label: str) -> list[str]:
    if not texts:
        return []

    system_prompt = (
        "You are a professional dubbing translator. Translate each input string into the requested target language. "
        "Keep the same order and return ONLY a valid JSON array of translated strings with the exact same length."
    )
    user_payload = {
        "target_language": target_language_label,
        "texts": texts,
    }

    response = httpx.post(
        f"{OPENAI_API_BASE}/chat/completions",
        headers={**_headers(), "Content-Type": "application/json"},
        json={
            "model": OPENAI_TRANSLATE_MODEL,
            "temperature": 0.2,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(user_payload, ensure_ascii=False)},
            ],
        },
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    content = response.json()["choices"][0]["message"]["content"]
    translated = _extract_json_array(content)
    if len(translated) != len(texts):
        raise ValueError("Translated output length does not match input length")
    return translated


def synthesize_speech(text: str, voice: str, output_path: Path) -> None:
    response = httpx.post(
        f"{OPENAI_API_BASE}/audio/speech",
        headers={**_headers(), "Content-Type": "application/json"},
        json={
            "model": OPENAI_TTS_MODEL,
            "voice": voice,
            "input": text,
        },
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    output_path.write_bytes(response.content)


def pick_voice(speaker_index: int) -> str:
    if not OPENAI_TTS_VOICES:
        return "alloy"
    return OPENAI_TTS_VOICES[speaker_index % len(OPENAI_TTS_VOICES)]
