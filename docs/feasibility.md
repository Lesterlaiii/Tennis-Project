
# Feasibility probe 1

## Setup
- Phone: Nubia Z50 (NX711J), slow-mo, 240 fps
- Original clip: ForehandSlow.mp4 (about 18 s recorded, 4350 frames, tagged 30 fps)
- Trimmed clip: test_forehand.mp4 (660 frames, about 2.75 s real time), 544x960
- Camera: side-on, tilted upward, portrait. Distance/height: (fill in)
- Software: MediaPipe Pose Landmarker (heavy), Python 3.11, Intel Mac

## Five questions
1. Real fps: tagged 30, real capture 240 (4350 frames / about 18 s recorded).
2. Jitter/jumps/vanishing:
   - Early swing: dots too high; right wrist snapped to left hand's fingers.
   - Late swing: left-arm dots jumped onto right arm.
   - Missing frames reported by script: 0 (model always outputs a position).
3. Racket arm through fast part of swing: (your answer)
4. Motion blur: (your answer after zooming into a frame near contact)
5. Changes for next time: level camera, player larger in frame, landscape,
   test 3 angles, compare 4K 120 fps vs 240 fps slow-mo.

## Conclusions
- 240 fps capture is real, but resolution in that mode is low.
- Main failure: limb overlap in predictable phases (unit turn, follow-through).
- Suspected (unconfirmed) causes: low resolution, upward tilt, overlap.

## Next session comparison
| Clip | Angle | Mode | Res/fps | Right wrist correct through contact? | Notes |
|---|---|---|---|---|---|