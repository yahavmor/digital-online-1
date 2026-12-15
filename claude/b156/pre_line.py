#!/usr/bin/env python3
"""ב156 (15.12): שורה לסיכום היומי - הדף המקדים של רחל (landing_option2_pre.html, באוויר מ-14.12 08:20).
לידים: לשונית LeadFunnel בגיליון 1BH9ek3TUQYyeTqPfxuW6Sio1dkt-Jari688owyiSRtM, תא B2 (שורות: תאריך, משווק, לידים, חמים, הוצאה, מכירות).
הלידים של רחל מ-14.12 מגיעים דרך הדף המקדים (הקישור של הקמפיין שלה הוחלף ב-ב156); קרלין נשארה על הדף הרגיל.
מבקרים (ב156.1, מ-15.12, "מאשר (יהב)"): הדף שולח pre_view ו-pre_lead לגיליון האירועים (variant=pre, x: int=1 לבדיקות, mk=<משווק>).
ספירה לפי מבקר (vid), בלי בדיקות (qs claude/test/nocache או int=1) ובלי meta_scan. לפני הפריסה של ב156.1 אין שורות - השורה אומרת את זה.
שימוש: python3 pre_line.py <lf.json: GET LeadFunnel!A1:Z6 מה-proxy, או טקסט של תא B2> "<עכשיו YYYY-MM-DD HH:MM>" [ev.json: גיליון האירועים כ-JSON עם content TSV, 21 עמודות]"""
import json, sys, datetime, re
START = datetime.date(2026, 12, 14)
TRACK_FROM = datetime.datetime(2026, 12, 15, 9, 25)  # שעת הפריסה של ב156.1 ל-main (15.12 09:22 push, באוויר עד 09:25 שעון ישראל)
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
line = '(ט) דף מקדים (ב156, רחל, מ-14.12): לידים אתמול %d (חמים: ביקשו שיחה %d), מצטבר %d (חמים %d). מקור: LeadFunnel%s.' % (ly, hy, lt, ht, (' (עודכן %s)' % upd) if upd else '')

COLS = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
def test(r): return bool(re.search('claude|test|nocache', (r['qs'] or '').lower())) or bool(re.search(r'(^|;)int=1(;|$)', r['x'] or ''))
if len(sys.argv) > 3:
    ej = json.load(open(sys.argv[3], encoding='utf-8'))
    content = ej['content'] if isinstance(ej, dict) and 'content' in ej else ej
    P = []
    for l in str(content).replace('\r', '').split('\n')[1:]:
        a = l.split('\t')
        if len(a) < 21: a += [''] * (21 - len(a))
        r = dict(zip(COLS, a))
        if r['variant'] != 'pre' or r['ev'].startswith('meta_scan') or test(r): continue
        try: t = datetime.datetime.strptime(r['ts'][:16], '%Y-%m-%d %H:%M')
        except Exception: continue
        r['t'] = t; r['who'] = r['vid'] or r['sid']; P.append(r)
    def cnt(ev, day=None):
        return len({r['who'] for r in P if r['ev'] == ev and (day is None or r['t'].date() == day)})
    def mk(r): m = re.search(r'(^|;)mk=([a-z0-9_-]+)', r['x'] or ''); return m.group(2) if m else '-'
    if not P:
        line += ' מבקרים (ב156.1, מ-%s): עוד אין שורות pre_view בגיליון (לפני הפריסה, או עוד לא נכנס אף אחד).' % TRACK_FROM.strftime('%d.%m %H:%M')
    else:
        bymk = {}
        for r in P:
            if r['ev'] == 'pre_view': bymk.setdefault(mk(r), set()).add(r['who'])
        line += ' מבקרים אמיתיים (ב156.1, לפי מכשיר, מ-%s): אתמול %d, השאירו פרטים %d; מצטבר %d, השאירו פרטים %d; לפי משווק: %s.' % (
            TRACK_FROM.strftime('%d.%m %H:%M'), cnt('pre_view', y), cnt('pre_lead', y), cnt('pre_view'), cnt('pre_lead'),
            ', '.join('%s %d' % (k, len(v)) for k, v in sorted(bymk.items(), key=lambda kv: -len(kv[1]))))
else:
    line += ' מבקרים: לא נבדק (הסקריפט רץ בלי קובץ האירועים).'
print(line)
