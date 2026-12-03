# Alpha Channel Stripper

A Python script using **OpenCV** that captures video frames from a webcam or video file and converts 4-channel **BGRA** frames back to 3-channel **BGR** (`cv2.COLOR_BGRA2BGR`) before displaying them.

## Features
- **Alpha Channel Removal:** Converts 4-channel `BGRA` frames to 3-channel `BGR` using `cv2.COLOR_BGRA2BGR` (and normalizes 3-channel `BGR` camera frames to `BGRA` first so the conversion pipeline runs on standard webcams).
- **Configurable Video Source:** Set `VIDEO_SOURCE` to a camera index (`0` by default) or a video file path.
- **Safe Cleanup:** Checks stream readiness and frame reads, and releases the camera and OpenCV windows when pressing `e` or reaching the end of a file.

## Prerequisites
- **Python 3.8+**
- **OpenCV (`opencv-python`)**:
  ```bash
  pip install opencv-python
