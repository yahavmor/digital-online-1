#!/usr/bin/env bash
# ב134: פריסת דף השיעור החינמי. להריץ על main רק אחרי אישור בן ו"מאשר ב134" של יהב.
# שימוש: bash claude/b134/deploy_b134.sh
set -e
cd "$(git rev-parse --show-toplevel)"
[ "$(git rev-parse --abbrev-ref HEAD)" = "main" ] || { echo "לא על main"; exit 1; }
git fetch -q origin claude/kind-mayer-iyil3m
git show origin/claude/kind-mayer-iyil3m:claude/b134/lesson.html > nlp/lesson.html
mkdir -p nlp/assets/lesson
git show origin/claude/kind-mayer-iyil3m:claude/b134/assets/lesson/lesson_720p.mp4 > nlp/assets/lesson/lesson_720p.mp4 || { echo "אין סרטון מכווץ בענף (claude/b134/assets/lesson/lesson_720p.mp4)"; exit 1; }
[ "$(stat -c %s nlp/assets/lesson/lesson_720p.mp4)" -gt 1000000 ] || { echo "הסרטון קטן מדי"; exit 1; }
git add nlp/lesson.html nlp/assets/lesson/lesson_720p.mp4
git status --short
echo "מוכן ל-commit + push על main (הדף + הסרטון). לפני כן: EMAIL_LINK בדף לפי מצב המייל הראשון ברצף, והשורה על 15 שנה לפי אישור בן."
