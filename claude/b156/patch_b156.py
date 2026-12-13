#!/usr/bin/env python3
"""ב156: יוצר את הדף המקדים landing_option2_pre.html מתוך landing_option2.html (אחרי פאטץ' ב155).
גרסה 13.12 ערב (בן סגר): הבאנר "הכנסה מהבית זה אפשרי!" בראש הדף (img/b156_banner.jpg), כותרת ומשנה מהבאנר, "קבלו מדריך חינם" (המדריך = הסרטון), הכאב מהקופי כמשפט משני. בלי סכומים.
עד שהבאנר בתיקייה: מקום שמור מסומן בראש הדף (#heroPh) במקום התמונה.
הטופס, ההוקים, ליד מנג'ר והפיקסל נשארים זהים. משתנים רק: טקסטים של ההירו והפופאפ,
הכותרת, והזרוע אחרי הטופס נכפית ל-warmup (WARMUP_SHARE=1).
שימוש: patch_b156.py <in landing_option2.html> <out landing_option2_pre.html> [--regular]
--regular: אחרי הטופס המסלול הרגיל (כמו הדף הקיים) במקום משפך החימום - לבדיקה על רחל עם הבאנר והדף המקדים בלבד.
13.12 (יהב): הטיימר של דקה הוסר מהדף המקדים.
13.12 ערב (בן): גרסה 2 - באנר, כותרת, שורה אחת וכפתור. בלי הכאב, בלי אייקונים, בלי "+7,000", בלי שורות נוספות. הגישור מדריך = סרטון עבר לכותרת הפופאפ.
כל בלוק ישן חייב להופיע בדיוק פעם אחת, אחרת הסקריפט נעצר."""
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
REGULAR = '--regular' in sys.argv[3:]   # בדיקה על רחל עם הבאנר והדף המקדים בלבד: אחרי הטופס המסלול הרגיל (סרטון/משפך 6), בלי משפך החימום
s = open(src, encoding='utf-8').read()
print('in ', hashlib.sha256(s.encode()).hexdigest()[:16])
REPL = [
 ('<title>דיגיטל אונליין | משהו קורה עכשיו</title>',
  '<title>דיגיטל אונליין | הכנסה מהבית זה אפשרי</title>'),
 ("var WARMUP_SHARE = 0.5;",
  "var WARMUP_SHARE = 0; /* ב156 (מצב רגיל): דף מקדים בלבד - אחרי הטופס המסלול הרגיל כמו בדף הקיים (?lp2v= עדיין כופה לבדיקות) */" if REGULAR else
  "var WARMUP_SHARE = 1; /* ב156: דף מקדים - אחרי הטופס תמיד משפך החימום (?lp2v= עדיין כופה לבדיקות) */"),
 # 13.12 (יהב): בלי טיימר של דקה בדף המקדים - אין מאחוריו מועד אמיתי
 ('<script src="/shared/countdown.js"></script>\n', ''),
 ('''    <div class="countdown-clock">
      <div class="cc-digits">
        <div class="cc-box"><span class="cc-num cd-secs">00</span><span class="cc-unit">שניות</span></div>
        <div class="cc-sep">:</div>
        <div class="cc-box"><span class="cc-num cd-mins">01</span><span class="cc-unit">דקות</span></div>
      </div>
    </div>
''', ''),
 ('</style>\n<script>\n  var TRACK_HOOK =',
  '.hero-banner{display:block;width:100%;height:auto;border-radius:12px;margin:0 auto 16px;box-shadow:0 10px 30px rgba(0,0,0,.45);}\n.hero-ph{display:none;flex-direction:column;align-items:center;justify-content:center;gap:6px;width:100%;aspect-ratio:1/1;max-height:300px;margin:0 auto 16px;border:2px dashed rgba(34,211,238,.7);border-radius:12px;background:rgba(34,211,238,.06);color:#9be9f5;font-size:14px;line-height:1.5;text-align:center;padding:16px;}\n.hero-ph b{font-size:16px;color:#fff;}\n</style>\n<script>\n  var TRACK_HOOK ='),
 ('<h1 class="card-headline">משהו קורה עכשיו —<br>ואנשים כבר מייצרים תוצאות.</h1>',
  '<img class="hero-banner" id="heroBanner" src="img/b156_banner.jpg" alt="הכנסה מהבית זה אפשרי!" onerror="this.style.display=\'none\';document.getElementById(\'heroPh\').style.display=\'flex\'"/>\n    <div class="hero-ph" id="heroPh"><b>מקום שמור לבאנר</b>"הכנסה מהבית זה אפשרי!"<br><small>הבאנר ייכנס כאן מתיקיית "הוכחות למשפך החימום"</small></div>\n    <h1 class="card-headline">הכנסה מהבית<br>זה אפשרי!</h1>'),
 ('<div class="card-sub">זה לא כישרון<br>זה לא מזל<br>זה פשוט להבין איך זה עובד</div>',
  '<div class="card-sub">לומדים, עובדים ויוצרים לעצמכם<br>עתיד כלכלי חדש</div>'),
 # 13.12 ערב (בן): "באנר וקופי שעובדים, בלי הרבה מידע" - בלי הכאב, בלי אייקונים, בלי "+7,000", בלי שורות נוספות
 ('<p class="tension-line">ורוב האנשים… עדיין לא ראו את זה</p>\n', ''),
 ('''    <div class="proof-strip">
      <span class="proof-avatars"><span>ר</span><span>מ</span><span>א</span></span>
      <span>הצטרפו כבר <strong style="color:#f0c040">7,000+</strong> אנשים</span>
    </div>
''', ''),
 ('''    <div class="icon-row">
      <div class="icon-item"><span class="ico">⏱</span>5 דקות</div>
      <div class="icon-item"><span class="ico">▶️</span>הסבר ברור</div>
      <div class="icon-item"><span class="ico">🔒</span>גישה מאובטחת</div>
    </div>
''', ''),
 ('    <p class="tension-line" style="margin-bottom:14px;">מה שאתה עומד לראות בנוי כמו פאזל. כל סרטון מוסיף חלק נוסף, בסוף הכול מתחבר ויפול לך אסימון ענק</p>\n', ''),
 ('<button class="btn-main" onclick="openPopup()">תן לי גישה עכשיו</button>\n    <p class="micro-copy">🔒 סרטונים קצרים, פרקטיים וללא התחייבות. מומלץ לראות עד הסוף.</p>',
  '<button class="btn-main" onclick="openPopup()">קבלו מדריך חינם</button>'),
 ('<button class="btn-main" onclick="openPopup()">תן לי גישה עכשיו</button>\n  <div class="sticky-sub">🔒 סרטונים קצרים, פרקטיים וללא התחייבות. מומלץ לראות עד הסוף.</div>',
  '<button class="btn-main" onclick="openPopup()">קבלו מדריך חינם</button>'),
 ('<p class="popup-title">לאן לשלוח לך את זה?</p>',
  '<p class="popup-title">לאן לשלוח לך את המדריך (סרטון קצר)?</p>'),
]
for old, new in REPL:
    n = s.count(old)
    if n != 1:
        sys.exit('STOP: block found %d times: %r' % (n, old[:60]))
    s = s.replace(old, new)
open(dst, 'w', encoding='utf-8').write(s)
print('out', hashlib.sha256(s.encode()).hexdigest()[:16], len(s))
