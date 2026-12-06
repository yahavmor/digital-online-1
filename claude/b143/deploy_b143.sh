#!/usr/bin/env bash
# ב143 - פריסה ל-main (אחרי "מאשר ב143" של יהב, 06.12 14:30). שימוש: bash deploy_b143.sh <main_worktree>
# תנאי: קובצי הסרטון (ע32) כבר ב-main תחת landing-pages/ (הפוסטר הועלה על ידי הראשי 15:09; הסרטון מועבר דרך ענף זמני).
set -euo pipefail
W="$1"; H="$(cd "$(dirname "$0")" && pwd)"
git -C "$W" fetch -q origin main && git -C "$W" checkout -q main && git -C "$W" reset -q --hard origin/main
for f in e32_full_v1_web_720p.mp4 e32_full_v1_poster.jpg; do
  [ -s "$W/landing-pages/$f" ] || { echo "STOP: $W/landing-pages/$f חסר - להוסיף קודם ל-main"; exit 2; }
done
[ "$(md5sum "$W/landing-pages/e32_full_v1_web_720p.mp4" | cut -c1-32)" = "df5b1f85ee9d235c9b9ba290fb169e71" ] || { echo "STOP: md5 של הסרטון לא תואם"; exit 2; }
cp "$H/landing_option2_call.html" "$W/landing-pages/landing_option2_call.html"
python3 "$H/patch_b143.py" "$W/landing-pages/landing_option2.html"
D="$(mktemp -d)"; cp "$W/landing-pages/landing_option2.html" "$W/landing-pages/landing_option2_call.html" "$W/shared/pixels.js" "$W/shared/params.js" "$W/marketers/marketers.json" "$D/"
node "$H/t_b143.js" "$D" | tee "$H/t_b143.deploy.out" | tail -1 | grep -q "TOTAL 26/26" || { echo "STOP: הבדיקה נכשלה - לא דוחפים"; git -C "$W" checkout -q -- .; exit 3; }
rm -rf "$D"
sha256sum "$W/landing-pages/landing_option2.html" "$W/landing-pages/landing_option2_call.html" | cut -c1-16,66- 
git -C "$W" add landing-pages/landing_option2.html landing-pages/landing_option2_call.html
git -C "$W" -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "ב143: דף סרטון + בקשת שיחה אחרי טופס דף הלידים, ניסוי 50/50 מול פאנל 6 (אושר 06.12)"
git -C "$W" push -q origin main && echo "pushed main $(git -C "$W" rev-parse --short HEAD)"
