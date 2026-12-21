#!/usr/bin/env bash
# Merged from owner zip 2026-12-21 (python->python3 fix; last-sample clamped to duration-0.05s so the final frame is not silently missing). Companion to extract_last_2s.sh.
# Extract a contact sheet of frames from the final N seconds for continuity review.
# Usage: ./scripts/extract_tail_frames.sh input.mp4 [tail_seconds=2] [samples=4]
set -euo pipefail
INPUT="${1:?input video required}"
TAIL="${2:-2}"
SAMPLES="${3:-4}"
DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$INPUT")
python3 - "$DURATION" "$TAIL" "$SAMPLES" "$INPUT" <<'PY'
import sys, subprocess, os
duration, tail, samples, src = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
start=max(0.0, duration-tail)
os.makedirs("continuity_frames", exist_ok=True)
for i in range(samples):
    t=min(start+(duration-start)*(i/(max(1,samples-1))), max(0.0, duration-0.05))
    out=f"continuity_frames/tail_{i+1:02d}_{t:.2f}s.png"
    subprocess.run(["ffmpeg","-y","-ss",str(t),"-i",src,"-frames:v","1","-q:v","2",out],check=True)
    print(out)
PY
