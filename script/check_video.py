import sys
import cv2

path = sys.argv[1]
cap = cv2.VideoCapture(path)
if not cap.isOpened():
    raise SystemExit(f"Cannot open {path}")
fps = cap.get(cv2.CAP_PROP_FPS)
n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print("fps:", fps)
print("frames:", n)
print("size:", int(cap.get(3)), "x", int(cap.get(4)))
print("duration in file (s):", round(n / fps, 2))
cap.release()
