#!/usr/bin/env python3
"""מ80 (21.12): שורה (יד) לסיכום היומי - קמפיין השיעור של בן באינסטגרם (3 קבוצות מודעות, תגובה → ManyChat → nlp/lesson_dm.html).
לכל קבוצה (utm_content בעמודת qs של lesson_dm; בלי utm_content = "בלי שם") ובסה"כ, אתמול ומצטבר מיום העלייה (START): הוצאה (מאגר ההוצאות, מפתח <תאריך>|<שם הקבוצה>,
ואם אין - מפתחות שמכילים m80), כניסות לשיעור (ldm_view לפי מכשיר) ולחיצות על "לפרטים ורכישה" (ldm_offer). בלי בדיקות (int=1 / claude / test / nocache) ובלי meta_scan.
כל עוד אין כניסות אמיתיות - שורה אחת "עוד אין כניסות".
שימוש: python3 m80_line.py <ev.json> <spend.tsv> "<עכשיו YYYY-MM-DD HH:MM>" [START YYYY-MM-DD]"""
import json, sys, re, datetime, collections, urllib.parse as up
NOW = datetime.datetime.strptime(sys.argv[3], '%Y-%m-%d %H:%M'); Y = (NOW - datetime.timedelta(days=1)).date()
START = datetime.date.fromisoformat(sys.argv[4]) if len(sys.argv) > 4 else datetime.date(2026, 12, 21)
COLS = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
ej = json.load(open(sys.argv[1], encoding='utf-8')); content = ej['content'] if isinstance(ej, dict) and 'content' in ej else ej
def test(r): return bool(re.search('claude|test|nocache', (r['qs'] or '').lower())) or bool(re.search(r'(^|;)int=1(;|$)', r['x'] or ''))
SP = {}
for l in open(sys.argv[2], encoding='utf-8'):
    a = l.rstrip('\n').split('\t')
    if len(a) >= 2:
        try: SP[a[0]] = float(a[1] or 0)
        except Exception: pass
E = []
for l in str(content).replace('\r', '').split('\n')[1:]:
    a = l.split('\t')
    if len(a) < 5: continue
    r = dict(zip(COLS, a + [''] * (21 - len(a))))
    if r['variant'] != 'lesson_dm' or r['ev'].startswith('meta_scan') or test(r): continue
    try: r['d'] = datetime.datetime.strptime(r['ts'][:10], '%Y-%m-%d').date()
    except Exception: continue
    if r['d'] < START: continue
    q = up.parse_qs((r['qs'] or '').lstrip('?')); r['grp'] = (q.get('utm_content') or ['בלי שם'])[0][:30]
    r['who'] = r['vid'] or r['sid']; E.append(r)
if not E:
    print('(יד) קמפיין השיעור של בן באינסטגרם (מ80, מ-%s): עוד אין כניסות לשיעור מהמודעות.' % START.strftime('%d.%m')); sys.exit()
def spend(grp, day):
    s = 0.0
    for k, v in SP.items():
        if '|' not in k or k[:10] < START.isoformat() or (day and k[:10] != day.isoformat()): continue
        name = k.split('|', 1)[1]
        if (grp and name == grp) or (grp is None and (name in GR or 'm80' in name.lower())): s += v
    return s
GR = sorted({r['grp'] for r in E})
def line(day):
    f = (lambda r: r['d'] == day) if day else (lambda r: True)
    parts = []
    for g in GR + [None]:
        ev = [r for r in E if f(r) and (g is None or r['grp'] == g)]
        v = len({r['who'] for r in ev if r['ev'] == 'ldm_view'}); c = len({r['who'] for r in ev if r['ev'] == 'ldm_offer'})
        parts.append('%s: הוצאה %.0f ₪, כניסות %d, לחצו "לפרטים ורכישה" %d' % ('סה"כ' if g is None else g, spend(g, day), v, c))
    return '; '.join(parts)
print('(יד) קמפיין השיעור של בן באינסטגרם (מ80, מ-%s), אתמול: %s.' % (START.strftime('%d.%m'), line(Y)))
print('(יד) מ80, מצטבר: %s. ספירה לפי מכשיר, בלי בדיקות ובלי meta_scan; "הוצאה" מהמפתחות <תאריך>|<utm_content> במאגר ההוצאות (0 עד שהשמות מוזנים).' % line(None))
