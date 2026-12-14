#!/usr/bin/env bash
# מ77: פריסת שתי מדיניויות הפרטיות המעודכנות. להריץ על main רק אחרי "מאשר" של יהב.
# שימוש: bash claude/m77/deploy_m77.sh "<תאריך nlp, למשל 15 בדצמבר 2026>" "<תאריך extra, למשל דצמבר 2026>"
set -e
cd "$(git rev-parse --show-toplevel)"
[ "$(git rev-parse --abbrev-ref HEAD)" = "main" ] || { echo "לא על main"; exit 1; }
git fetch -q origin claude/kind-mayer-iyil3m
tmp=$(mktemp -d)
git show origin/claude/kind-mayer-iyil3m:claude/m77/patch_m77.py > "$tmp/patch_m77.py"
python3 "$tmp/patch_m77.py" nlp/privacy.html extra/privacy.html "$tmp/out" "$1" "$2"
cp "$tmp/out/nlp_privacy.html" nlp/privacy.html
cp "$tmp/out/extra_privacy.html" extra/privacy.html
git add nlp/privacy.html extra/privacy.html
git status --short
echo "מוכן ל-commit + push על main (שני קבצים בלבד)."
