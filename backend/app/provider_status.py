from __future__ import annotations

import os

from .openai_provider import is_configured as openai_configured
from .selfhosted_provider import is_available as selfhosted_available, is_enabled as selfhosted_enabled, missing_dependencies as selfhosted_missing_dependencies


def get_provider_status() -> dict:
    return {
        "dubbing_provider": os.getenv("DUBBING_PROVIDER", "auto"),
        "openai_configured": openai_configured(),
        "self_hosted_enabled": selfhosted_enabled(),
        "self_hosted_available": selfhosted_available(),
        "self_hosted_missing_dependencies": selfhosted_missing_dependencies(),
    }
