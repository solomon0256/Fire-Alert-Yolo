from __future__ import annotations

import os
import math
import logging
from typing import Optional

import cv2
import cvzone
from ultralytics import YOLO

# Optional alarm (pygame mixer). If not available, we continue without sound.
try:
    from pygame import mixer  # type: ignore
    PYGAME_AVAILABLE = True
except Exception:  # pragma: no cover
    PYGAME_AVAILABLE = False


# -----------------------------
# Configuration (edit as needed)
# -----------------------------
DROIDCAM_HOST = "192.168.1.5:4747"          # IP:PORT
FRAME_WIDTH = 1920
FRAME_HEIGHT = 1080
VIDEO_URL = f"http://{DROIDCAM_HOST}/video?{FRAME_WIDTH}x{FRAME_HEIGHT}"

MODEL_PATH = "model/fire.pt"
ALARM_AUDIO = "resources/voice.mp3"

CONFIDENCE_THRESHOLD = 20  # percent
BOX_COLOR = (0, 0, 255)    # BGR red
BOX_THICKNESS = 5
LABEL_SCALE = 1.5
LABEL_THICKNESS = 2
WINDOW_NAME = "DroidCam"

LOG_LEVEL = logging.INFO
# -----------------------------


def setup_logging(level: int = LOG_LEVEL) -> None:
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )


def init_video_capture(url: str) -> cv2.VideoCapture:
    cap = cv2.VideoCapture(url)
    if not cap.isOpened():
        logging.error("Failed to open video stream: %s", url)
    else:
        logging.info("Video stream opened: %s", url)
    return cap


def init_model(path: str) -> YOLO:
    if not os.path.exists(path):
        logging.warning("Model file not found at '%s'. Ultralytics will try to resolve it.", path)
    model = YOLO(path)
    logging.info("Model initialized from: %s", path)
    return model


def init_alarm(audio_path: str) -> Optional[str]:
    """Initialize pygame mixer if available and audio file exists. Returns error message or None."""
    if not PYGAME_AVAILABLE:
        logging.warning("pygame.mixer not available. Alarm sound will be disabled.")
        return "pygame_not_available"

    if not os.path.exists(audio_path):
        logging.warning("Alarm audio not found at '%s'. Alarm sound will be disabled.", audio_path)
        return "audio_not_found"

    try:
        mixer.init()
        mixer.music.load(audio_path)
        mixer.music.set_volume(0.9)
        logging.info("Alarm audio initialized: %s", audio_path)
        return None
    except Exception as e:  # pragma: no cover
        logging.warning("Failed to initialize alarm audio (%s). Alarm disabled.", e)
        return "init_failed"


def play_alarm_if_possible(alarm_enabled: bool) -> None:
    if not alarm_enabled or not PYGAME_AVAILABLE:
        return
    if not mixer.music.get_busy():
        mixer.music.play()


def stop_alarm_if_possible(alarm_enabled: bool) -> None:
    if not alarm_enabled or not PYGAME_AVAILABLE:
        return
    if mixer.music.get_busy():
        mixer.music.stop()


def draw_detection(frame, x1, y1, x2, y2, confidence_percent: int) -> None:
    cv2.rectangle(frame, (x1, y1), (x2, y2), BOX_COLOR, BOX_THICKNESS)
    cvzone.putTextRect(
        frame,
        f"Fire {confidence_percent}%",
        [x1 + 8, y1 + 100],
        scale=LABEL_SCALE,
        thickness=LABEL_THICKNESS
    )


def main() -> None:
    setup_logging()

    cap = init_video_capture(VIDEO_URL)
    model = init_model(MODEL_PATH)

    alarm_error = init_alarm(ALARM_AUDIO)
