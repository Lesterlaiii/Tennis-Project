log.md

# Project log

## 2026-12-15 -> 20
- Set up conda env (Python 3.11), installed MediaPipe, OpenCV, etc.
- Downloaded pose model, installed ffmpeg via conda (Homebrew doesn't support Intel Macs).
- Filmed first probe: slow-mo 240 fps, about 18 s recorded. File is tagged 30 fps (plays 8x slower to 145s), 544x960.
- Ran spike script: skeleton tracked, but limb overlap and out of frame limbs caused wrist/arm jumps. 
- Learned: fps tag in the file isn't the real capture rate; low resolution hurts tracking.
- Next: refilm with level camera, closer, test 3 angles and 4K 120 fps.
- My swing hypothesis (before data): (what you think differs from a good forehand, and why)