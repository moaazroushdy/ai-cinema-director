#!/usr/bin/env python3
"""Export the last 2s of a clip: a reference clip, 6 frames, and the last frame. Needs ffmpeg."""
import subprocess, sys, pathlib

def run(*a):
    return subprocess.run(a, check=True, capture_output=True, text=True).stdout

if len(sys.argv) < 3:
    sys.exit("usage: tail_frames.py clip.mp4 out_dir [seconds<=3]")
src, out = sys.argv[1], pathlib.Path(sys.argv[2])
sec = min(float(sys.argv[3]) if len(sys.argv) > 3 else 2.0, 3.0)
out.mkdir(parents=True, exist_ok=True)
dur = float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src))
start = str(max(dur - sec, 0))
run("ffmpeg", "-y", "-ss", start, "-i", src, "-c:v", "libx264", "-crf", "16", "-c:a", "aac", str(out / "tail.mp4"))
run("ffmpeg", "-y", "-i", str(out / "tail.mp4"), "-vf", f"fps={6/sec}", "-frames:v", "6", str(out / "frame_%02d.png"))
run("ffmpeg", "-y", "-sseof", "-0.5", "-i", src, "-update", "1", str(out / "last_frame.png"))
print("saved to", out)
