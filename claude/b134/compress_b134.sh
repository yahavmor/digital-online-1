#!/usr/bin/env bash
# ב134: כיווץ הסרטון ל-720p לפני הקומיט. שימוש: bash claude/b134/compress_b134.sh <קובץ מקור> [יעד]
# ברירת מחדל ליעד: claude/b134/assets/lesson/lesson_720p.mp4 (בענף). בפריסה deploy_b134.sh מעתיק ל-nlp/assets/lesson/.
set -e
src="$1"; dst="${2:-$(git rev-parse --show-toplevel)/claude/b134/assets/lesson/lesson_720p.mp4}"
[ -f "$src" ] || { echo "אין קובץ מקור"; exit 1; }
mkdir -p "$(dirname "$dst")"
ffmpeg -y -loglevel error -i "$src" -vf "scale=-2:'min(720,ih)'" -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 96k -ac 2 "$dst"
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of compact "$dst"; ls -la "$dst"
