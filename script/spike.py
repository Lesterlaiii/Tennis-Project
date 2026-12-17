import sys, os
import cv2, numpy as np
import matplotlib.pyplot as plt
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

# ---- settings you can change -------------------------------------------
VIDEO = sys.argv[1]                       # path to the clip
TRUE_FPS = float(sys.argv[2]) if len(sys.argv) > 2 else None   # real capture fps, e.g. 240
MAX_FRAMES = int(sys.argv[3]) if len(sys.argv) > 3 else 600    # safety limit
MODEL = "models/pose_landmarker_heavy.task"
OUT = "data/processed/test_overlay.mp4"
PLOT = "data/processed/test_wrist.png"
# -------------------------------------------------------------------------

CONN = [(11,12),(11,13),(13,15),(12,14),(14,16),(11,23),(12,24),(23,24),
        (23,25),(25,27),(24,26),(26,28)]

os.makedirs("data/processed", exist_ok=True)
cap = cv2.VideoCapture(VIDEO)
file_fps = cap.get(cv2.CAP_PROP_FPS)
fps = TRUE_FPS or file_fps
w, h = int(cap.get(3)), int(cap.get(4))
n_total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print(f"file fps={file_fps}, using fps={fps}, frames={n_total}, size={w}x{h}")
print(f"processing at most {MAX_FRAMES} frames")

writer = cv2.VideoWriter(OUT, cv2.VideoWriter_fourcc(*"mp4v"), 30, (w, h))
opts = vision.PoseLandmarkerOptions(
    base_options=mp_python.BaseOptions(model_asset_path=MODEL),
    running_mode=vision.RunningMode.VIDEO, num_poses=1)

wrist_x, wrist_y, i = [], [], 0
with vision.PoseLandmarker.create_from_options(opts) as lm:
    while i < MAX_FRAMES:
        ok, bgr = cap.read()
        if not ok:
            break
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        res = lm.detect_for_video(img, int(i * 1000 / fps))
        if res.pose_landmarks:
            pts = [(p.x * w, p.y * h) for p in res.pose_landmarks[0]]
            for a, b in CONN:
                cv2.line(bgr, tuple(map(int, pts[a])), tuple(map(int, pts[b])), (0,255,0), 2)
            for x, y in pts[11:29]:
                cv2.circle(bgr, (int(x), int(y)), 4, (0,0,255), -1)
            wrist_x.append(pts[16][0]); wrist_y.append(pts[16][1])   # right wrist
        else:
            wrist_x.append(np.nan); wrist_y.append(np.nan)
        writer.write(bgr)
        i += 1
        if i % 50 == 0:
            print("frame", i)
cap.release(); writer.release()

missing = int(np.isnan(wrist_x).sum())
print(f"done: {i} frames, wrist missing in {missing} frames")

t = np.arange(len(wrist_x)) / fps
plt.plot(t, wrist_x, label="wrist x (px)")
plt.plot(t, wrist_y, label="wrist y (px)")
plt.xlabel("time (s)"); plt.legend()
plt.savefig(PLOT, dpi=150)
print("saved", OUT, "and", PLOT)
plt.show()