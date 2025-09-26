# Fire Alert YOLO — Real-time Fire Detection from DroidCam or Any Camera

**TL;DR**: This project reads a video stream (from DroidCam, USB webcam, network RTSP/HTTP camera, or video file), runs **Ultralytics YOLO** to detect fire in real time, draws bounding boxes, and plays an audio alarm when any detection exceeds a confidence threshold.
**Use cases**: prototyping, demonstration, coursework — **not for safety-critical deployment**.

![teaser](docs/teaser.png)

---

## Features

* 🔥 Real-time fire detection using Ultralytics YOLO (.pt weights)
* 📱 Supports multiple input sources: DroidCam (HTTP), USB webcam, RTSP streams, or video files
* 🔊 Audio alarm via `pygame.mixer` when detection confidence > threshold
* 🖼️ Overlay bounding boxes and confidence labels on frames
* 🧪 Minimal smoke test for reproducibility

---

## Repository Layout

```
src/                # core logic (fire_alert.py)
examples/           # quick start scripts (run_demo.sh)
resources/          # alarm audio and assets
tests/              # minimal smoke tests
model/              # model weights or download script
configs/            # optional: YAML config(s)
docs/               # figures and sample outputs
```

---

## Requirements

* Python 3.9+
* Dependencies listed in `requirements.txt`:

  * ultralytics
  * opencv-python
  * cvzone
  * pygame
  * PyYAML

Install:

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

For GPU acceleration, install PyTorch separately according to your CUDA version.

---

## Quick Start

1. Choose your video source (examples):

   * **USB webcam**: `--source 0`
   * **Video file**: `--source samples/fire_test.mp4`
   * **DroidCam stream**: `--source http://192.168.1.5:4747/video?1920x1080`
   * **RTSP IP camera**: `--source rtsp://192.168.1.50:554/stream`
2. Place YOLO weights at `model/firefirefire.pt`.
3. (Optional) Place alarm audio at `resources/dididi.mp3`.
4. Run the demo script:

```bash
./examples/run_demo.sh
```

This script sets up a virtual environment, installs dependencies, and launches the detector. Press `q` to exit.

---

## Configuration

Parameters can be passed via CLI (if enabled) or environment variables:

| Parameter      | Description                       | Default                   |
| -------------- | --------------------------------- | ------------------------- |
| `--source`     | Video input (index, path, or URL) | `http://192.168.1.5:4747` |
| `--model`      | Path to YOLO weights              | `model/firefirefire.pt`   |
| `--alarm`      | Path to alarm audio (optional)    | `resources/dididi.mp3`    |
| `--conf-thres` | Confidence threshold (percent)    | `20`                      |
| `--log-file`   | Path to write logs                | `docs/outputs/run.log`    |

---

## Output & Logging

* Bounding boxes and `Fire {confidence}%` labels are drawn on frames.
* Alarm audio plays when detection exceeds threshold, stops otherwise.
* Sample frames and logs are stored in `docs/outputs/`.

---

## Testing

Minimal smoke test (no real camera required):

```bash
pytest -q
```

This validates that the script initializes, runs, and exits cleanly.

---

## Limitations & Safety Notice

* ⚠️ **Not a certified fire alarm system**. For demonstration and research only.
* False positives/negatives possible (e.g., reflections, bright light).
* Performance depends on training data, camera quality, and streaming latency.

---

## Roadmap

* [ ] Extend CLI support for all parameters
* [ ] Add option to record annotated video
* [ ] Unit tests with synthetic frames
* [ ] Benchmark FPS and latency
* [ ] Provide Dockerfile for reproducible runtime

---

## Citation

If you use this repository, please cite:

```bibtex
@software{fire_alert_yolo,
  title = {Fire Alert YOLO},
  author = {Your Name},
  year = {2025},
  url = {https://github.com/<you>/fire-alert-yolo}
}
```

## License

MIT (see `LICENSE`).

## Acknowledgments

* Ultralytics YOLO
* DroidCam
* OpenCV, cvzone, pygame
