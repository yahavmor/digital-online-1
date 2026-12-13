#!/usr/bin/env bash
# ב156 - פריסה לאתר (רק אחרי "מאשר ב156" מיהב). מריצים משורש המאגר על main מעודכן.
# מה עולה: landing-pages/landing_option2_pre.html (הבנייה שנבחרה) + landing-pages/img/b156_banner.jpg. שום קובץ חי אחר לא משתנה.
# שימוש: bash claude/b156/deploy_b156.sh regular   (דף מקדים בלבד, אחרי הטופס המסלול הרגיל - ההחלטה של בן 13.12)
#        bash claude/b156/deploy_b156.sh full      (אחרי הטופס משפך החימום - דורש גם פריסת ב155)
set -euo pipefail
MODE="${1:-}"; [ "$MODE" = regular ] || [ "$MODE" = full ] || { echo "שימוש: $0 regular|full"; exit 1; }
SRC="claude/b156/landing_option2_pre.html"; [ "$MODE" = regular ] && SRC="claude/b156/landing_option2_pre_regular.html"
[ -f "$SRC" ] || { echo "חסר $SRC"; exit 1; }
[ -f claude/b156/img/b156_banner.jpg ] || { echo "חסר הבאנר claude/b156/img/b156_banner.jpg - לא פורסים בלי באנר"; exit 1; }
[ "$(git rev-parse --abbrev-ref HEAD)" = main ] || { echo "לא על main"; exit 1; }
grep -q 'var WARMUP_SHARE = 0;' "$SRC" && echo "מצב: רגיל (WARMUP_SHARE=0)" || echo "מצב: מלא (WARMUP_SHARE=1)"
mkdir -p landing-pages/img
cp "$SRC" landing-pages/landing_option2_pre.html
cp claude/b156/img/b156_banner.jpg landing-pages/img/b156_banner.jpg
echo "נפרס:"; sha256sum landing-pages/landing_option2_pre.html landing-pages/img/b156_banner.jpg
echo "שינויים בעץ (אמורים להיות רק 2 הקבצים האלה):"; git status --short -- landing-pages | cat
