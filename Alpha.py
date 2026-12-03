from typing import Union
import cv2


def ensure_bgra(frame):
    """Ensure a frame has 4 channels (BGRA) so alpha removal can be demonstrated on any source."""
    if frame.ndim == 2:
        return cv2.cvtColor(frame, cv2.COLOR_GRAY2BGRA)
    if frame.shape[2] == 3:
        return cv2.cvtColor(frame, cv2.COLOR_BGR2BGRA)
    if frame.shape[2] == 4:
        return frame
    raise ValueError(f"Unsupported frame channel count: {frame.shape[2]}")


def run_alpha_channel_stripper(
    video_source: Union[int, str] = 0,
    window_name: str = "Frame (Alpha Removed - BGR)",
) -> None:
    """Capture video from a webcam or file, strip the alpha channel to BGR, and display it."""
    cap = cv2.VideoCapture(video_source)

    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open video source '{video_source}'. "
            "Set 'VIDEO_SOURCE' to a valid webcam index (e.g., 0, 1) or video file path (e.g., 'your_video.mp4')."
        )

    print(f"Streaming from '{video_source}' with alpha channel removed (BGR). Press 'e' in the window to quit.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                print("End of stream or unable to read frame. Exiting.")
                break

            bgra_frame = ensure_bgra(frame)
            bgr_frame = cv2.cvtColor(bgra_frame, cv2.COLOR_BGRA2BGR)
            cv2.imshow(window_name, bgr_frame)

            if (cv2.waitKey(1) & 0xFF) == ord("e"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    # Replace 0 with another camera index (e.g., 1) or a video file path (e.g., "your_video.mp4").
    VIDEO_SOURCE = 0
    run_alpha_channel_stripper(video_source=VIDEO_SOURCE, window_name="Frame (Alpha Removed - BGR)")
