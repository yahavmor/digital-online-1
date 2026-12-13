#!/usr/bin/env python3
"""ב156: יוצר את הדף המקדים landing_option2_pre.html מתוך landing_option2.html (אחרי פאטץ' ב155).
הטופס, ההוקים, ליד מנג'ר והפיקסל נשארים זהים. משתנים רק: טקסטים של ההירו והפופאפ,
הכותרת, והזרוע אחרי הטופס נכפית ל-warmup (WARMUP_SHARE=1).
שימוש: patch_b156.py <in landing_option2.html> <out landing_option2_pre.html>
כל בלוק ישן חייב להופיע בדיוק פעם אחת, אחרת הסקריפט נעצר."""
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
print('in ', hashlib.sha256(s.encode()).hexdigest()[:16])
REPL = [
 ('<title>דיגיטל אונליין | משהו קורה עכשיו</title>',
  '<title>דיגיטל אונליין | סרטון חינם</title>'),
 ("var WARMUP_SHARE = 0.5;",
  "var WARMUP_SHARE = 1; /* ב156: דף מקדים - אחרי הטופס תמיד משפך החימום (?lp2v= עדיין כופה לבדיקות) */"),
 ('<h1 class="card-headline">משהו קורה עכשיו —<br>ואנשים כבר מייצרים תוצאות.</h1>',
  '<h1 class="card-headline">נמאס לכם לחשב<br>כל הוצאה?</h1>'),
 ('<div class="card-sub">זה לא כישרון<br>זה לא מזל<br>זה פשוט להבין איך זה עובד</div>',
  '<div class="card-sub">השאירו פרטים וקבלו סרטון חינם<br>שמסביר איך מתחילים לבנות מקור הכנסה נוסף<br>עם ליווי אישי וצמוד לאורך כל הדרך</div>'),
 ('<p class="tension-line">ורוב האנשים… עדיין לא ראו את זה</p>',
  '<p class="tension-line">אפשר לעבוד שעתיים ביום דרך הדיגיטל, ולומדים תוך כדי</p>'),
 ('<div class="icon-item"><span class="ico">⏱</span>5 דקות</div>',
  '<div class="icon-item"><span class="ico">⏱</span>סרטון קצר</div>'),
 ('<p class="tension-line" style="margin-bottom:14px;">מה שאתה עומד לראות בנוי כמו פאזל. כל סרטון מוסיף חלק נוסף, בסוף הכול מתחבר ויפול לך אסימון ענק</p>',
  '<p class="tension-line" style="margin-bottom:14px;">אתם לא חייבים להישאר במקום. לפעמים החלטה אחת קטנה היא הצעד הראשון בדרך חדשה</p>'),
 ('<button class="btn-main" onclick="openPopup()">תן לי גישה עכשיו</button>\n    <p class="micro-copy">🔒 סרטונים קצרים, פרקטיים וללא התחייבות. מומלץ לראות עד הסוף.</p>',
  '<button class="btn-main" onclick="openPopup()">שלחו לי את הסרטון</button>\n    <p class="micro-copy">🔒 סרטון קצר, פרקטי וללא התחייבות. מומלץ לראות עד הסוף.</p>'),
 ('<button class="btn-main" onclick="openPopup()">תן לי גישה עכשיו</button>\n  <div class="sticky-sub">🔒 סרטונים קצרים, פרקטיים וללא התחייבות. מומלץ לראות עד הסוף.</div>',
  '<button class="btn-main" onclick="openPopup()">שלחו לי את הסרטון</button>\n  <div class="sticky-sub">🔒 סרטון קצר, פרקטי וללא התחייבות. מומלץ לראות עד הסוף.</div>'),
 ('<p class="popup-title">לאן לשלוח לך את זה?</p>',
  '<p class="popup-title">לאן לשלוח לך את הסרטון?</p>'),
]
for old, new in REPL:
    n = s.count(old)
    if n != 1:
        sys.exit('STOP: block found %d times: %r' % (n, old[:60]))
    s = s.replace(old, new)
open(dst, 'w', encoding='utf-8').write(s)
print('out', hashlib.sha256(s.encode()).hexdigest()[:16], len(s))
