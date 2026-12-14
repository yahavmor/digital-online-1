#!/usr/bin/env bash
# ב134: פריסת דף השיעור החינמי. להריץ על main רק אחרי "מאשר ב134" של יהב.
# שימוש: bash claude/b134/deploy_b134.sh [נתיב ל-mp4 של השיעור]
set -e
cd "$(git rev-parse --show-toplevel)"
[ "$(git rev-parse --abbrev-ref HEAD)" = "main" ] || { echo "לא על main"; exit 1; }
git fetch -q origin claude/kind-mayer-iyil3m
git show origin/claude/kind-mayer-iyil3m:claude/b134/lesson.html > nlp/lesson.html
if [ -n "$1" ]; then mkdir -p nlp/assets/lesson && cp "$1" nlp/assets/lesson/lesson_720p.mp4; fi
git add nlp/lesson.html; [ -n "$1" ] && git add nlp/assets/lesson/lesson_720p.mp4
git status --short
echo "מוכן ל-commit + push על main."
