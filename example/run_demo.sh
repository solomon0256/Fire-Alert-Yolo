#!/usr/bin/env bash
set -euo pipefail

# -----------------------------
# User-configurable variables
# -----------------------------
PYTHON_BIN=${PYTHON_BIN:-python3}
VENV_DIR=${VENV_DIR:-.venv}

# DroidCam host:port MUST match your Python file's constants if you didn't add CLI flags
DROIDCAM_HOST=${DROIDCAM_HOST:-"192.168.1.5:4747"}
FRAME_WIDTH=${FRAME_WIDTH:-1920}
FRAME_HEIGHT=${FRAME_HEIGHT:-1080}

MODEL_PATH=${MODEL_PATH:-"model/firefirefire.pt"}
ALARM_AUDIO=${ALARM_AUDIO:-"resources/dididi.mp3"}

# Requirements file
REQ_FILE=${REQ_FILE:-"requirements.txt"}

# -----------------------------
# Helper
# -----------------------------
function log() { echo -e "[run_demo] $*"; }

# cd to repo root (this script lives in examples/)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
cd "${REPO_ROOT}"

# 1) Ensure docs/outputs exists
mkdir -p docs/outputs

# 2) Create venv if missing
if [[ ! -d "${VENV_DIR}" ]]; then
  log "Creating virtualenv at ${VENV_DIR}"
  "${PYTHON_BIN}" -m venv "${VENV_DIR}"
fi

# 3) Activate venv
# shellcheck disable=SC1090
source "${VENV_DIR}/bin/activate"

# 4) Install requirements
if [[ -f "${REQ_FILE}" ]]; then
  log "Installing requirements from ${REQ_FILE}"
  pip install -q --upgrade pip
  pip install -q -r "${REQ_FILE}"
else
  log "WARN: ${REQ_FILE} not found. Installing minimal packages."
  pip install -q ultralytics opencv-python cvzone pygame
fi

# 5) Sanity checks
if [[ ! -f "${MODEL_PATH}" ]]; then
  log "WARN: Model weights not found at ${MODEL_PATH}. Make sure fire_alert.py can handle this case."
fi

if [[ ! -f "${ALARM_AUDIO}" ]]; then
  log "WARN: Alarm audio not found at ${ALARM_AUDIO}. Alarm sound will be disabled."
fi

# 6) Export envs for logging clarity (optional)
export DROIDCAM_HOST FRAME_WIDTH FRAME_HEIGHT MODEL_PATH ALARM_AUDIO

log "Starting Fire Alert (DroidCam=${DROIDCAM_HOST}, ${FRAME_WIDTH}x${FRAME_HEIGHT})"
python "src/fire_alert.py"
