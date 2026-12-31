#!/usr/bin/env python3
"""בונה את תוכן הריפו sinai-pages (go.sinai-jewelry.com) מתוך הדפים שנוצרו כאן.
שימוש: python3 mk_repo.py [תיקיית יעד]   (ברירת מחדל: ./sinai-pages)
אחרי שהריפו קיים ב-GitHub: להעתיק את תוכן התיקייה לשורש הריפו, ענף main, ולדחוף."""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "sinai-pages")
DOMAIN = "go.sinai-jewelry.com"
FILES = {
    "sinai_engagement.html": "engagement.html",
    "sinai_engagement_price.html": "engagement-price.html",
    "sinai_wedding.html": "wedding.html",
    "sinai_selfgift.html": "self-gift.html",
    "sinai_gift.html": "gift.html",
    "sinai_israeli.html": "israeli.html",   # גרסה 14: לא מקושר, הקישור נשלח למלי
    "sinai_thanks_engagement.html": "thanks-engagement.html",
    "sinai_thanks_wedding.html": "thanks-wedding.html",
    "sinai_thanks_selfgift.html": "thanks-self-gift.html",
    "sinai_thanks_gift.html": "thanks-gift.html",
    "sinai_thanks_israeli.html": "thanks-israeli.html",
    "privacy.html": "privacy.html",
    "accessibility.html": "accessibility.html",
}
os.makedirs(OUT, exist_ok=True)
for src, dst in FILES.items():
    shutil.copyfile(os.path.join(HERE, src), os.path.join(OUT, dst))
# התמונות (גרסה 5): זמנית מהאתר שלה, עד שמלי שולחת מקור
img_out = os.path.join(OUT, "img"); os.makedirs(img_out, exist_ok=True)
for f in os.listdir(os.path.join(HERE, "img")):
    shutil.copyfile(os.path.join(HERE, "img", f), os.path.join(img_out, f))
open(os.path.join(OUT, "CNAME"), "w").write(DOMAIN + "\n")
open(os.path.join(OUT, ".nojekyll"), "w").write("")
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(
    '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8">'
    '<meta name="robots" content="noindex, nofollow">'
    # ב169 31.12: המעבר שומר את פרמטרי הכתובת (gclid, utm) - מטא-רענון היה מוחק אותם והכניסה נרשמה כ"ישיר"
    '<script>location.replace("engagement.html"+location.search+location.hash)</script>'
    '<noscript><meta http-equiv="refresh" content="0; url=engagement.html"></noscript>'
    '<title>תכשיטי סיני</title></head><body></body></html>\n')
open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write(
    "# sinai-pages\n\nדפי נחיתה של תכשיטי סיני, מוגשים ב-GitHub Pages בכתובת https://" + DOMAIN + "/\n\n"
    "- engagement.html - טבעת אירוסין\n- engagement-price.html - טבעת אירוסין בתקציב\n- wedding.html - טבעות נישואין (לא מקושר מ-25.12, מלי לא מוכרת כרגע; חסום לגוגל)\n"
    "- self-gift.html - תכשיט לעצמך\n- gift.html - מתנה לאישה\n- israeli.html - המקבץ הישראלי (לא מקושר מדפי הפרסום ולא בגוגל; הקישור נשלח למלי)\n- thanks-*.html - דפי תודה לפי קהל\n"
    "- privacy.html - מדיניות פרטיות (טיוטה)\n- accessibility.html - הצהרת נגישות (טיוטה, פרטי רכז ממלי)\n- img/ - לוגו ותמונות (זמנית מהאתר של תכשיטי סיני)\n- CNAME - תת-הדומיין (לא למחוק)\n\n"
    "המקור והבנייה: digital-online-1/claude/b169 (mk_pages.py, mk_repo.py). לא לערוך כאן ידנית.\n")
print("OK ->", OUT, sorted(os.listdir(OUT)))
