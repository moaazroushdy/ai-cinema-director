#!/usr/bin/env bash
# Usage: ./extract_last_2s.sh input_clip.mp4 output_dir
set -e

INPUT="$1"
OUTDIR="${2:-./bridge_assets}"
mkdir -p "$OUTDIR"

DURATION=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$INPUT")
START_2S=$(awk -v d="$DURATION" 'BEGIN { val = d - 2.0; if (val < 0) val = 0; printf "%.3f", val }')

echo "Clip duration: ${DURATION}s | Extracting last 2 seconds starting at ${START_2S}s..."

# 1. استخراج فيديو آخر ثانيتين لاستخدامه كـ Motion Reference (Seedance 2.5 / Wan VACE)
ffmpeg -y -ss "$START_2S" -i "$INPUT" -c:v libx264 -crf 16 -preset fast "$OUTDIR/last_2s_motion.mp4"

# 2. استخراج 4 فريمات موزعة على آخر ثانيتين لتحليل متجه الحركة والكاميرا
for offset in 2.0 1.3 0.6 0.05; do
  TS=$(awk -v d="$DURATION" -v o="$offset" 'BEGIN { val = d - o; if (val < 0) val = 0; printf "%.3f", val }')
  TAG=$(echo "$offset" | tr '.' '_')
  ffmpeg -y -ss "$TS" -i "$INPUT" -frames:v 1 -q:v 2 "$OUTDIR/frame_minus_${TAG}s.png"
done

# 3. قص أول 3 فريمات التداخل من أي كليب تالٍ (Frame 3 Rule) عند التجميع:
# ffmpeg -y -i next_clip.mp4 -vf "select='gte(n\,3)',setpts=PTS-STARTPTS" -c:a copy next_clip_clean.mp4

echo "Done! Saved bridge frames & last_2s_motion.mp4 in $OUTDIR"
