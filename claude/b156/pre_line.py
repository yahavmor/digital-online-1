#!/usr/bin/env python3
"""ב156 (15.12): שורה לסיכום היומי - הדף המקדים של רחל (landing_option2_pre.html, באוויר מ-14.12 08:20).
מקור: לשונית LeadFunnel בגיליון 1BH9ek3TUQYyeTqPfxuW6Sio1dkt-Jari688owyiSRtM, תא B2 (שורות: תאריך, משווק, לידים, חמים, הוצאה, מכירות).
הלידים של רחל מ-14.12 מגיעים דרך הדף המקדים (הקישור של הקמפיין שלה הוחלף ב-ב156); קרלין נשארה על הדף הרגיל.
מבקרים בדף המקדים: אין מדידה לפי דף - הדף שולח רק מונה מצטבר (f2_entry בלשונית Dashboard) שמשותף ל-landing_option2 הרגיל, בלי תאריך ובלי סינון בדיקות.
שימוש: python3 pre_line.py <json של GET LeadFunnel!A1:Z6 מה-proxy, או קובץ טקסט של תא B2> "<עכשיו YYYY-MM-DD HH:MM>" """
import json, sys, datetime
START = datetime.date(2026, 12, 14)
raw = open(sys.argv[1], encoding='utf-8').read()
try:
    j = json.loads(raw)
    d = j['results'][0]['response']['data'] if 'results' in j else j
    d = d.get('data', d)
    vals = d['values']; upd = vals[0][1] if len(vals[0]) > 1 else ''; txt = vals[1][1]
except Exception:
    upd, txt = '', raw
now = sys.argv[2][:10]; y = (datetime.date.fromisoformat(now) - datetime.timedelta(days=1))
rows = []
for l in txt.split('\n'):
    a = l.split('\t')
    if len(a) >= 3 and len(a[0]) == 10 and a[0][4] == '-':
        try: rows.append((datetime.date.fromisoformat(a[0]), a[1], int(a[2] or 0), int(a[3] or 0) if len(a) > 3 else 0))
        except Exception: pass
R = [r for r in rows if r[1] == 'rachel' and r[0] >= START]
ly = sum(r[2] for r in R if r[0] == y); hy = sum(r[3] for r in R if r[0] == y)
lt = sum(r[2] for r in R); ht = sum(r[3] for r in R)
print('(ט) דף מקדים (ב156, רחל, מ-14.12): לידים אתמול %d (חמים: ביקשו שיחה %d), מצטבר %d (חמים %d). מקור: LeadFunnel%s. מבקרים בדף: אין מדידה לפי דף (מונה מצטבר משותף עם landing_option2, בלי תאריך) - לספירת מבקרים אמיתיים צריך שינוי קטן בדף החי, מחכה ל"מאשר".' % (ly, hy, lt, ht, (' (עודכן %s)' % upd) if upd else ''))
