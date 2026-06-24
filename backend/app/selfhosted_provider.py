from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Any

SELF_HOSTED_DEVICE = os.getenv("SELF_HOSTED_DEVICE", "cpu")
SELF_HOSTED_WHISPER_MODEL = os.getenv("SELF_HOSTED_WHISPER_MODEL", "large-v3")
SELF_HOSTED_TRANSLATION_MODEL = os.getenv("SELF_HOSTED_TRANSLATION_MODEL", "facebook/nllb-200-distilled-600M")
SELF_HOSTED_TTS_MODEL = os.getenv("SELF_HOSTED_TTS_MODEL", "tts_models/multilingual/multi-dataset/xtts_v2")
SELF_HOSTED_MODELS_DIR = os.getenv("SELF_HOSTED_MODELS_DIR", "./models")
SELF_HOSTED_ENABLED = os.getenv("SELF_HOSTED_ENABLED", "false").lower() in {"1", "true", "yes", "on"}
SELF_HOSTED_TTS_VOICES = [voice.strip() for voice in os.getenv("SELF_HOSTED_TTS_VOICES", "speaker_1,speaker_2,speaker_3,speaker_4").split(",") if voice.strip()]

TARGET_LANGUAGE_CODES = {
    "ar": "arb_Arab",
    "en": "eng_Latn",
    "es": "spa_Latn",
}

SOURCE_LANGUAGE_CODES = {
    "ar": "arb_Arab",
    "en": "eng_Latn",
    "es": "spa_Latn",
    "fr": "fra_Latn",
    "de": "deu_Latn",
    "it": "ita_Latn",
    "pt": "por_Latn",
    "ru": "rus_Cyrl",
    "tr": "tur_Latn",
    "ja": "jpn_Jpan",
    "ko": "kor_Hang",
    "zh": "zho_Hans",
    "hi": "hin_Deva",
}


@lru_cache(maxsize=1)
def _whisper_cls():
    from faster_whisper import WhisperModel

    return WhisperModel


@lru_cache(maxsize=1)
def _translation_components():
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(SELF_HOSTED_TRANSLATION_MODEL, cache_dir=SELF_HOSTED_MODELS_DIR)
    model = AutoModelForSeq2SeqLM.from_pretrained(SELF_HOSTED_TRANSLATION_MODEL, cache_dir=SELF_HOSTED_MODELS_DIR)
    return tokenizer, model


@lru_cache(maxsize=1)
def _tts_engine():
    from TTS.api import TTS

    return TTS(model_name=SELF_HOSTED_TTS_MODEL, progress_bar=False, gpu=SELF_HOSTED_DEVICE.startswith("cuda"))


def is_enabled() -> bool:
    return SELF_HOSTED_ENABLED


def missing_dependencies() -> list[str]:
    missing: list[str] = []
    try:
        import faster_whisper  # noqa: F401
    except Exception:
        missing.append("faster-whisper")

    try:
        import transformers  # noqa: F401
        import sentencepiece  # noqa: F401
    except Exception:
        missing.append("transformers/sentencepiece")

    try:
        import TTS  # noqa: F401
    except Exception:
        missing.append("coqui-TTS")

    return missing


def is_available() -> bool:
    return is_enabled() and not missing_dependencies()


def transcribe_audio(audio_path: Path) -> dict[str, Any]:
    WhisperModel = _whisper_cls()
    model = WhisperModel(SELF_HOSTED_WHISPER_MODEL, device=SELF_HOSTED_DEVICE, compute_type="int8")
    segments, info = model.transcribe(str(audio_path), beam_size=5, vad_filter=True)

    normalized_segments: list[dict[str, Any]] = []
    full_text_parts: list[str] = []
    for segment in segments:
        text = segment.text.strip()
        if not text:
            continue
        normalized_segments.append(
            {
                "start": float(segment.start),
                "end": float(segment.end),
                "text": text,
            }
        )
        full_text_parts.append(text)

    return {
        "text": " ".join(full_text_parts).strip(),
        "segments": normalized_segments,
        "language": getattr(info, "language", None),
    }


def translate_texts(texts: list[str], target_language: str, source_language: str | None = None) -> list[str]:
    if not texts:
        return []

    tokenizer, model = _translation_components()
    source_code = SOURCE_LANGUAGE_CODES.get((source_language or "en").split("-")[0], "eng_Latn")
    target_code = TARGET_LANGUAGE_CODES.get(target_language, "eng_Latn")

    tokenizer.src_lang = source_code
    outputs: list[str] = []
    for text in texts:
        encoded = tokenizer(text, return_tensors="pt")
        generated_tokens = model.generate(
            **encoded,
            forced_bos_token_id=tokenizer.convert_tokens_to_ids(target_code),
            max_new_tokens=512,
        )
        decoded = tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)
        outputs.append(decoded[0].strip() if decoded else text)
    return outputs


def synthesize_speech(text: str, voice: str, output_path: Path, speaker_wav: str | None = None, language: str = "en") -> None:
    tts = _tts_engine()
    kwargs: dict[str, Any] = {
        "text": text,
        "file_path": str(output_path),
    }
    if speaker_wav:
        kwargs["speaker_wav"] = speaker_wav
    if hasattr(tts, "tts_to_file"):
        try:
            tts.tts_to_file(language=language, **kwargs)
            return
        except TypeError:
            pass
        try:
            tts.tts_to_file(speaker=voice, language=language, **kwargs)
            return
        except TypeError:
            pass
        tts.tts_to_file(**kwargs)
        return
    raise RuntimeError("Self-hosted TTS engine is not available")


def pick_voice(speaker_index: int) -> str:
    if not SELF_HOSTED_TTS_VOICES:
        return f"speaker_{speaker_index + 1}"
    return SELF_HOSTED_TTS_VOICES[speaker_index % len(SELF_HOSTED_TTS_VOICES)]
