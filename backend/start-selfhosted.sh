#!/usr/bin/env bash
set -euo pipefail

export DUBBING_PROVIDER=${DUBBING_PROVIDER:-self_hosted}
export SELF_HOSTED_ENABLED=${SELF_HOSTED_ENABLED:-true}
export SELF_HOSTED_DEVICE=${SELF_HOSTED_DEVICE:-cuda}
export SELF_HOSTED_MODELS_DIR=${SELF_HOSTED_MODELS_DIR:-/app/models}

python3 -m uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
