#!/usr/bin/env python3
"""ב155.1 (15.12, בקשת בן דרך הראשי): ניתוב לפי משווק בדף המקדים (landing_option2_pre.html).
אחרי גרסה 1 של ע38 ואישור בן: לידים מהדף המקדים עם התג של קרלין (marketer=karlen, גם הכינוי karlin) עוברים
למשפך 4 הסרטונים (landing_option2_warmup.html, ב155); כל שאר המשווקים (רחל וכו') ממשיכים במסלול הרגיל
(סרטון/משפך 6 חצי-חצי, כמו היום). ?lp2v= עדיין כופה זרוע (בדיקות).
משנה שורה אחת בלבד בדף החי: WARMUP_SHARE = 0 -> 1 לקרלין, 0 לכולם. שום דבר אחר לא זז
(הטופס, ההוקים, מדידת ב156.1, הפיקסל, הליד מנג'ר).
שימוש: python3 patch_route.py <src landing_option2_pre.html (החי)> <dst>
הגנה: הקטע הישן חייב להופיע בדיוק פעם אחת, אחרת יוצא בלי לכתוב."""
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
OLD = "  var WARMUP_SHARE = 0; /* ב156 (מצב רגיל): דף מקדים בלבד - אחרי הטופס המסלול הרגיל כמו בדף הקיים (?lp2v= עדיין כופה לבדיקות) */\n"
NEW = """  /* ב155.1 (15.12): ניתוב לפי משווק - הלידים של קרלין (marketer=karlen, גם הכינוי karlin דרך AFFMAP) למשפך 4 הסרטונים (ב155),
     כל שאר המשווקים (רחל וכו') במסלול הרגיל כמו בדף הקיים (סרטון/משפך 6 חצי-חצי). ?lp2v= עדיין כופה זרוע (בדיקות). */
  var WARMUP_MARKETERS = ['karlen'];
  var WARMUP_SHARE = WARMUP_MARKETERS.indexOf(mkCode) >= 0 ? 1 : 0;
"""
n = s.count(OLD)
if n != 1:
    print('ABORT: old block found', n, 'times (expected 1) - page changed, patch not applied'); sys.exit(1)
if 'var mkCode = (p.marketer' not in s or s.index('var mkCode = (p.marketer') > s.index(OLD):
    print('ABORT: mkCode is not defined before the routing block'); sys.exit(1)
out = s.replace(OLD, NEW)
open(dst, 'w', encoding='utf-8').write(out)
h = lambda t: hashlib.md5(t.encode('utf-8')).hexdigest()[:8]
print('in :', src, h(s)); print('out:', dst, h(out))
