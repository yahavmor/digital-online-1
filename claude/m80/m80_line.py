#!/usr/bin/env python3
"""מ80 (21.12; עדכון ראשי 09:50): שורה (יד) לסיכום היומי - קמפיין השיעור של בן באינסטגרם.
3 קבוצות מודעות (סרטונים קיימים כפוסטים), זרימה אחת לכל הפוסטים: תגובה → ManyChat → nlp/lesson_dm.html.
בשורה: הוצאה לכל אחת מ-3 הקבוצות (מאגר ההוצאות, מפתח <תאריך>|<שם הקבוצה>; השמות ב-GROUPS, ועד שהם ידועים - כל מפתח שמכיל m80),
ומהשיעור - כניסות (ldm_view) ולחיצות על ההצעה "לפרטים ורכישה" (ldm_offer) לכל הקמפיין יחד (variant=lesson_dm, לפי מכשיר).
בלי בדיקות (int=1 / claude / test / nocache) ובלי meta_scan. את המנצח בוחרים לפי עלות לתגובה במנהל המודעות - לא כאן.
כל עוד אין כניסות אמיתיות וגם אין הוצאה - שורה אחת "עוד אין כניסות".
שימוש: python3 m80_line.py <ev.json> <spend.tsv> "<עכשיו YYYY-MM-DD HH:MM>" [START YYYY-MM-DD]"""
import json, sys, re, datetime
GROUPS = []  # שמות הקבוצות כפי שמוזנים בטופס ההוצאות, למשל ["m80_galim", "m80_hatzdakot", "m80_3"]; ריק = כל מפתח שמכיל m80
NOW = datetime.datetime.strptime(sys.argv[3], '%Y-%m-%d %H:%M'); Y = (NOW - datetime.timedelta(days=1)).date()
START = datetime.date.fromisoformat(sys.argv[4]) if len(sys.argv) > 4 else datetime.date(2026, 12, 21)
COLS = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
ej = json.load(open(sys.argv[1], encoding='utf-8')); content = ej['content'] if isinstance(ej, dict) and 'content' in ej else ej
def test(r): return bool(re.search('claude|test|nocache', (r['qs'] or '').lower())) or bool(re.search(r'(^|;)int=1(;|$)', r['x'] or ''))
SP = {}
for l in open(sys.argv[2], encoding='utf-8'):
    a = l.rstrip('\n').split('\t')
    if len(a) >= 2 and '|' in a[0]:
        try: SP[a[0]] = float(a[1] or 0)
        except Exception: pass
def is_m80(name): return (name in GROUPS) if GROUPS else ('m80' in name.lower())
def spend(day):
    out = {}
    for k, v in SP.items():
        d, name = k.split('|', 1)
        if d < START.isoformat() or (day and d != day.isoformat()) or not is_m80(name): continue
        out[name] = out.get(name, 0.0) + v
    return out
E = []
for l in str(content).replace('\r', '').split('\n')[1:]:
    a = l.split('\t')
    if len(a) < 5: continue
    r = dict(zip(COLS, a + [''] * (21 - len(a))))
    if r['variant'] != 'lesson_dm' or r['ev'].startswith('meta_scan') or test(r): continue
    try: r['d'] = datetime.datetime.strptime(r['ts'][:10], '%Y-%m-%d').date()
    except Exception: continue
    if r['d'] < START: continue
    r['who'] = r['vid'] or r['sid']; E.append(r)
if not E and not spend(None):
    print('(יד) קמפיין השיעור של בן באינסטגרם (מ80, מ-%s): עוד אין כניסות לשיעור מהמודעות ואין הוצאה במאגר.' % START.strftime('%d.%m')); sys.exit()
def part(day):
    sp = spend(day); tot = sum(sp.values())
    sp_txt = ('הוצאה לפי קבוצה: ' + ', '.join('%s %.0f ₪' % (k, v) for k, v in sorted(sp.items())) + ' (סה"כ %.0f ₪)' % tot) if sp else 'הוצאה: אין עדיין במאגר (שמות הקבוצות בטופס ההוצאות)'
    ev = [r for r in E if day is None or r['d'] == day]
    v = len({r['who'] for r in ev if r['ev'] == 'ldm_view'}); c = len({r['who'] for r in ev if r['ev'] == 'ldm_offer'})
    return '%s; מהשיעור (כל הקמפיין): כניסות %d, לחצו על ההצעה %d' % (sp_txt, v, c)
print('(יד) קמפיין השיעור של בן באינסטגרם (מ80, מ-%s), אתמול: %s.' % (START.strftime('%d.%m'), part(Y)))
print('(יד) מ80, מצטבר: %s. ספירה לפי מכשיר, בלי בדיקות ובלי meta_scan; המנצח לפי עלות לתגובה במנהל המודעות.' % part(None))
