#!/usr/bin/env python3
"""ב161 (16.12): שורה (יא) לסיכום היומי - השאלון לפני השיחה (ב155.2), ומי שמילא את כולו = ליד חם מאוד.
מקור: לשונית Quiz בגיליון 1BH9ek3TUQYyeTqPfxuW6Sio1dkt-Jari688owyiSRtM, A1:B2 (B1 = זמן עדכון, B2 = "#q1\nquiz_rows\t<n>\n<תאריך>\t<משווק>\t<פתחו>\t<סיימו>\t<דילגו>\t...").
ספירות בלבד (אין שמות ואין טלפונים בלשונית). "סיימו" = ענו על כל 6 השאלות = ליד חם מאוד.
שימוש: python3 quiz_line.py <quiz.json: התשובה של GET values/Quiz!A1:B2, או הטקסט של B2> "<עכשיו YYYY-MM-DD HH:MM>" """
import json, sys, datetime
START = datetime.date(2026, 12, 15)
raw = open(sys.argv[1], encoding='utf-8').read()
try:
    j = json.loads(raw)
    d = j['results'][0]['response']['data'] if 'results' in j else j
    d = d.get('data', d)
    vals = d['values']; upd = vals[0][1] if len(vals[0]) > 1 else ''; txt = vals[1][1] if len(vals) > 1 and len(vals[1]) > 1 else ''
except Exception:
    upd, txt = '', raw
txt = txt.replace('\\n', '\n').replace('\\t', '\t')
now = sys.argv[2][:10]; y = datetime.date.fromisoformat(now) - datetime.timedelta(days=1)
rows = []
for l in txt.split('\n'):
    a = l.split('\t')
    if len(a) >= 5 and len(a[0]) == 10 and a[0][4] == '-':
        try: rows.append((datetime.date.fromisoformat(a[0]), a[1], int(a[2] or 0), int(a[3] or 0), int(a[4] or 0)))
        except Exception: pass
R = [r for r in rows if r[0] >= START]
def agg(rs): return (sum(r[2] for r in rs), sum(r[3] for r in rs), sum(r[4] for r in rs))
sy, dy, ky = agg([r for r in R if r[0] == y]); st, dt, kt = agg(R)
src = ' מקור: לשונית Quiz%s.' % ((' (עודכן %s)' % upd) if upd else '')
if not R:
    print('(יא) שאלון לפני השיחה (ב155.2/ב161, מ-15.12): עוד אין תשובות בלשונית Quiz.' + src); sys.exit()
bymk = {}
for r in R: bymk[r[1]] = bymk[r[1]] + r[3] if r[1] in bymk else r[3]
mk = ', '.join('%s %d' % (k, v) for k, v in sorted(bymk.items(), key=lambda kv: -kv[1]) if v)
print('(יא) שאלון לפני השיחה (ב155.2/ב161, מ-15.12): אתמול פתחו %d, מילאו את כל השאלון (ליד חם מאוד 🔥) %d, דילגו %d; מצטבר פתחו %d, ליד חם מאוד %d, דילגו %d%s.%s'
      % (sy, dy, ky, st, dt, kt, (' (ליד חם מאוד לפי משווק: %s)' % mk) if mk else '', src))
