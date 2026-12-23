#!/usr/bin/env python3
"""מ86 (23.12): שורה (טו) לסיכום היומי - "הוכחה אפשרית" לספריית ההוכחות החברתיות (בקשת בן).
מדפיס נתון מהאתר רק כשהוא עומד בסף של הספרייה: יום מלא (אתמול, או 7 הימים המלאים האחרונים) ולפחות 10 לידים.
סוגי הוכחה: עלות לליד (LeadFunnel: לידים והוצאה), ליד חם (Quiz: מילאו את כל השאלון מתוך הלידים), הגעה לתשלום ורכישה בדף המכירה
(גיליון האירועים: a5s/a5s2 - שלחו טופס = "ליד" של דף המכירה, רכישות). ספירות ואחוזים בלבד, בלי פרטים אישיים.
שמות משווקים מופיעים כמו בשאר הסיכום (פנימי); שימוש בחוץ רק באישור בן והמשווק (כללי הספרייה).
שימוש: python3 proof_line.py <lf.json> <quiz.json> <ev.json> "<עכשיו YYYY-MM-DD HH:MM>" [spend.tsv]"""
import json, sys, re, datetime
MIN_LEADS = 10
HEB = {'rami': 'רמי', 'karlen': 'קרלין', 'rachel': 'רחל', 'gal': 'גל', 'galba': 'גל', 'amir': 'אמיר', 'yahel': 'יהל', 'ben': 'בן', 'yehudit': 'יהודית', 'shira': 'שירה', 'shahar': 'שחר', 'yosef': 'יוסף'}
NOW = datetime.datetime.strptime(sys.argv[4], '%Y-%m-%d %H:%M'); Y = (NOW - datetime.timedelta(days=1)).date(); W0 = Y - datetime.timedelta(days=6)
def cell(path):
    raw = open(path, encoding='utf-8').read()
    try:
        j = json.loads(raw); d = j['results'][0]['response']['data'] if 'results' in j else j; d = d.get('data', d)
        v = d['values']; return (v[0][1] if len(v[0]) > 1 else ''), (v[1][1] if len(v) > 1 and len(v[1]) > 1 else '')
    except Exception: return '', raw
def rows(txt, n):
    out = []
    for l in txt.replace('\\n', '\n').replace('\\t', '\t').split('\n'):
        a = l.split('\t')
        if len(a) >= n and len(a[0]) == 10 and a[0][4] == '-':
            try: out.append([datetime.date.fromisoformat(a[0]), a[1]] + a[2:])
            except Exception: pass
    return out
def num(s):
    try: return float(s or 0)
    except Exception: return 0.0
lf_upd, lf_txt = cell(sys.argv[1]); q_upd, q_txt = cell(sys.argv[2])
LF = [r for r in rows(lf_txt, 3) if W0 <= r[0] <= Y]; QZ = [r for r in rows(q_txt, 5) if W0 <= r[0] <= Y]
SP = {}
if len(sys.argv) > 5:
    for l in open(sys.argv[5], encoding='utf-8'):
        a = l.rstrip('\n').split('\t')
        if len(a) >= 2: SP[a[0]] = num(a[1])
COLS = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
ej = json.load(open(sys.argv[3], encoding='utf-8')); content = ej['content'] if isinstance(ej, dict) and 'content' in ej else ej
def test(r): return bool(re.search('claude|test|nocache', (r['qs'] or '').lower())) or bool(re.search(r'(^|;)int=1(;|$)', r['x'] or ''))
E = []
for l in str(content).replace('\r', '').split('\n')[1:]:
    a = l.split('\t')
    if len(a) < 5: continue
    r = dict(zip(COLS, a + [''] * (21 - len(a))))
    if r['ev'].startswith('meta_scan') or test(r): continue
    try: r['d'] = datetime.datetime.strptime(r['ts'][:10], '%Y-%m-%d').date()
    except Exception: continue
    if not (W0 <= r['d'] <= Y): continue
    r['who'] = r['vid'] or r['sid']; E.append(r)
PAY = ('form_submit', 'checkout_pay_redirect', 'checkout_started', 'checkout_details'); SALES = ('a5s', 'a5s2')
def pct(a, b): return '%.0f%%' % (100.0 * a / b) if b else '-'
def period(d0, d1): return ('%s' % d0.strftime('%d.%m')) if d0 == d1 else '%s-%s' % (d0.strftime('%d.%m'), d1.strftime('%d.%m'))
def spend_of(mk, d0, d1):
    s = sum(num(r[4]) for r in LF if r[1] == mk and d0 <= r[0] <= d1 and len(r) > 4)
    if s == 0 and SP: s = sum(v for k, v in SP.items() if k.endswith('|aff_' + mk) and d0.isoformat() <= k[:10] <= d1.isoformat())
    return s
out = []
for d0, d1 in ((Y, Y), (W0, Y)):
    per = period(d0, d1); lab = 'אתמול' if d0 == d1 else '7 ימים'
    lf = [r for r in LF if d0 <= r[0] <= d1]; qz = [r for r in QZ if d0 <= r[0] <= d1]
    leads_all = sum(int(num(r[2])) for r in lf)
    if leads_all >= MIN_LEADS:
        hot = sum(int(num(r[3])) for r in qz); opened = sum(int(num(r[2])) for r in qz)
        if hot: out.append('ליד חם (%s, %s): %d מתוך %d לידים מילאו את כל השאלון לפני השיחה (%s), פתחו %d. מקור: LeadFunnel + Quiz' % (lab, per, hot, leads_all, pct(hot, leads_all), opened))
        for mk in sorted({r[1] for r in lf}):
            leads = sum(int(num(r[2])) for r in lf if r[1] == mk)
            if leads < MIN_LEADS: continue
            sp = spend_of(mk, d0, d1)
            if sp: out.append('עלות לליד (%s, %s, %s): %d לידים ב-%.0f ₪ = %.1f ₪ לליד. מקור: LeadFunnel/מאגר ההוצאות (הוצאה מהממומן)' % (lab, per, HEB.get(mk, mk), leads, sp, sp / leads))
            mh = sum(int(num(r[3])) for r in qz if r[1] == mk)
            if mh and mh * 1.0 / leads >= 0.2: out.append('ליד חם לפי משווק (%s, %s, %s): %d מתוך %d לידים חמים מאוד (%s). מקור: LeadFunnel + Quiz' % (lab, per, HEB.get(mk, mk), mh, leads, pct(mh, leads)))
    ev = [r for r in E if d0 <= r['d'] <= d1 and r['variant'] in SALES]
    vis = len({r['who'] for r in ev if r['ev'] in ('page_view', 'view', 'pageview', 'lp_view', 'entry')} or {r['who'] for r in ev})
    pay = len({r['who'] for r in ev if r['ev'] in PAY}); pur = len({r['who'] for r in E if d0 <= r['d'] <= d1 and r['ev'] == 'purchase'})
    if pay >= MIN_LEADS:
        out.append('דף המכירה (%s, %s): %d מבקרים, %d השאירו פרטים ועברו לתשלום (%s), %d רכישות. מקור: גיליון האירועים (לפי מכשיר, בלי בדיקות ובלי meta_scan)' % (lab, per, vis, pay, pct(pay, vis), pur))
src = ' סף הספרייה: יום מלא ולפחות 10 לידים. שימוש בחוץ רק באישור בן (ושל המשווק כשמופיע שמו).'
if not out: print('(טו) הוכחה אפשרית (מ86): אין נתון מהאתר שעומד בסף אתמול או ב-7 הימים האחרונים (פחות מ-10 לידים, או בלי נתון מתאים).' + src)
else:
    print('(טו) הוכחה אפשרית (מ86) - לאינדקס הספרייה אחרי אישור בן:'); [print('   - ' + o) for o in out]; print('  ' + src.strip())
