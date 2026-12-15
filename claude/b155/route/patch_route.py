#!/usr/bin/env python3
"""ב155.1 (15.12, בן 12:21 דרך הראשי): אחרי הדף המקדים (landing_option2_pre.html) כל הלידים עוברים למשפך 4 הסרטונים
(landing_option2_warmup.html, ב155) - קרלין, רחל וגם לידי הסמס עם התג של יהב. (הגרסה הקודמת מהבוקר, קרלין בלבד, בוטלה לפי בן.)
?lp2v=video / funnel6 עדיין כופה את המסלול הרגיל (בדיקות). הדף הישן landing_option2.html לא משתנה.
משנה שורה אחת בלבד בדף החי: WARMUP_SHARE = 0 -> 1. שום דבר אחר לא זז
(הטופס, ההוקים, מדידת ב156.1, הפיקסל, הליד מנג'ר).
שימוש: python3 patch_route.py <src landing_option2_pre.html (החי)> <dst>
הגנה: הקטע הישן חייב להופיע בדיוק פעם אחת, אחרת יוצא בלי לכתוב."""
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
OLD = "  var WARMUP_SHARE = 0; /* ב156 (מצב רגיל): דף מקדים בלבד - אחרי הטופס המסלול הרגיל כמו בדף הקיים (?lp2v= עדיין כופה לבדיקות) */\n"
NEW = """  /* ב155.1 (15.12, בן 12:21): אחרי הדף המקדים כל הלידים - קרלין, רחל וגם לידי הסמס (yahav) - עוברים למשפך 4 הסרטונים (ב155).
     ?lp2v=video / funnel6 עדיין כופה את המסלול הרגיל (בדיקות). הדף הישן landing_option2.html לא משתנה. */
  var WARMUP_SHARE = 1;
"""
n = s.count(OLD)
if n != 1:
    print('ABORT: old block found', n, 'times (expected 1) - page changed, patch not applied'); sys.exit(1)
out = s.replace(OLD, NEW)
open(dst, 'w', encoding='utf-8').write(out)
h = lambda t: hashlib.md5(t.encode('utf-8')).hexdigest()[:8]
print('in :', src, h(s)); print('out:', dst, h(out))
