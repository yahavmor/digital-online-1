#!/usr/bin/env python3
# ב169 - בניית עותקי התצוגה (ארטיפקטים) מתוך 3 הדפים: בלי doctype/html/head/body (העטיפה נוספת בפרסום),
# עם html{direction:rtl} ועם meta claude:search. שימוש: python3 mk_art.py <תיקיית יעד>
import re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
NAMES = {'sinai_engagement': 'טבעת אירוסין - תכשיטי סיני',
         'sinai_engagement_price': 'אירוסין לפי מחיר - תכשיטי סיני',
         'sinai_wedding': 'טבעות נישואין - תכשיטי סיני',
         'sinai_selfgift': 'תכשיט לעצמך - תכשיטי סיני',
         'sinai_gift': 'מתנה לאישה - תכשיטי סיני'}
THANKS = {'thanks-engagement.html': 'sinai_thanks_engagement.html', 'thanks-wedding.html': 'sinai_thanks_wedding.html',
          'thanks-self-gift.html': 'sinai_thanks_selfgift.html', 'thanks-gift.html': 'sinai_thanks_gift.html'}
SEARCH = ('טיוטת דף נחיתה לגוגל עבור תכשיטי סיני (בורסת היהלומים), גרסה 5: לוגו, תמונה גדולה, משפטי ביטחון וטופס שם וטלפון במסך הראשון, '
          'כפתורים לתיאום שיחת ייעוץ ולקטלוג, הבטחות לאישור מלי, גלריית תמונות, כתובת ושעות בתחתית. שחור, שמנת וזהב, סריף עברי. דף בדיקה בעברית, מימין לשמאל.')
os.makedirs(OUT, exist_ok=True)
for f, t in NAMES.items():
    s = open(os.path.join(HERE, f + '.html'), encoding='utf-8').read()
    head = re.search(r'<head>(.*?)</head>', s, re.S).group(1)
    body = '<div id="top"></div>' + re.search(r'<body[^>]*>(.*?)</body>', s, re.S).group(1)
    head = re.sub(r'<meta[^>]*>\s*', '', head)
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>\n<meta name="claude:search" content="%s">' % (t, SEARCH), head, count=1)
    assert 'html,body{margin:0;' in head
    head = head.replace('html,body{margin:0;', 'html{direction:rtl}html,body{margin:0;')
    for a, b in THANKS.items():  # בארטיפקט דפי התודה מפורסמים כקבצים נלווים בשם המקור
        body = body.replace("THANKS_URL='%s'" % a, "THANKS_URL='%s'" % b)
    open(os.path.join(OUT, f + '.html'), 'w', encoding='utf-8').write(head.strip() + '\n' + body.strip() + '\n')
    print('art', f)
