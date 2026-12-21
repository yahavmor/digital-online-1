#!/usr/bin/env python3
"""ב170 (21.12, בקשת בן): שורה (יג) לסיכום היומי - השוואת משווקים: רמי (הסט המונפש עם השאלון) מול קרלין ורחל (הסט הקיים).
לכל משווק, אתמול ומצטבר מיום העלייה של רמי (START): הוצאה (מהממומן: עמודת ההוצאה בלשונית LeadFunnel, ואם אין - מפתח <תאריך>|aff_<משווק> במאגר ההוצאות),
מבקרים בדף המקדים (pre_view לפי מכשיר, mk=<משווק> בעמודת x), לידים (LeadFunnel), עלות לליד, פתיחות שאלון ולידים חמים מאוד (לשונית Quiz: פתחו, מילאו את כולו),
הגעות לתשלום (שלחו טופס בדף המכירה / עברו לתשלום, לפי aff=<משווק>) ורכישות (purchase עם aff=<משווק>). ספירות בלבד, בלי פרטים אישיים.
הכרעה אחרי 7 ימים - הסקריפט מדפיס כמה ימים עברו. בלי בדיקות (int=1 / claude / test / nocache) ובלי meta_scan.
שימוש: python3 b170_line.py <lf.json> <quiz.json> <ev.json> "<עכשיו YYYY-MM-DD HH:MM>" [spend.tsv] [START YYYY-MM-DD]"""
import json, sys, re, datetime, collections
MK = ['rami', 'karlen', 'rachel']; HEB = {'rami': 'רמי', 'karlen': 'קרלין', 'rachel': 'רחל'}
NOW = datetime.datetime.strptime(sys.argv[4], '%Y-%m-%d %H:%M'); Y = (NOW - datetime.timedelta(days=1)).date()
START = datetime.date.fromisoformat(sys.argv[6]) if len(sys.argv) > 6 else datetime.date(2026, 12, 21)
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
LF = [r for r in rows(lf_txt, 5) if r[0] >= START]; QZ = [r for r in rows(q_txt, 5) if r[0] >= START]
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
    if r['d'] < START: continue
    r['who'] = r['vid'] or r['sid']; E.append(r)
def mk_of(r):
    m = re.search(r'(^|;)mk=([a-z0-9_-]+)', r['x'] or '')
    if m: return m.group(2)
    m = re.search(r'(?:^|;)aff=(?:aff_?(?=[a-z0-9]))?([a-z0-9_-]+)', r['x'] or '') or re.search(r'[?&](?:aff|marketer|mk)=(?:aff_?(?=[a-z0-9]))?([a-z0-9_-]+)', r['qs'] or '')
    return m.group(1) if m else ''
# שיוך ביקור למשווק: כל אירוע של אותו sid שבו נמצא aff/mk
SID_MK = {}
for r in E:
    m = mk_of(r)
    if m and r['sid']: SID_MK.setdefault(r['sid'], m)
PAY = ('form_submit', 'checkout_pay_redirect', 'checkout_started', 'checkout_details')
def stats(mk, day):
    f = (lambda d: d == day) if day else (lambda d: True)
    lf = [r for r in LF if r[1] == mk and f(r[0])]
    leads = sum(int(num(r[2])) for r in lf); spend = sum(num(r[4]) for r in lf if len(r) > 4)
    if spend == 0 and SP:
        spend = sum(v for k, v in SP.items() if k.endswith('|aff_' + mk) and k[:10] >= START.isoformat() and (not day or k[:10] == day.isoformat()))
    qz = [r for r in QZ if r[1] == mk and f(r[0])]
    qo = sum(int(num(r[2])) for r in qz); qh = sum(int(num(r[3])) for r in qz)
    ev = [r for r in E if f(r['d']) and (mk_of(r) == mk or SID_MK.get(r['sid']) == mk)]
    vis = len({r['who'] for r in ev if r['ev'] == 'pre_view' and r['variant'] == 'pre'})
    pay = len({r['who'] for r in ev if r['ev'] in PAY and r['variant'] in ('a5s', 'a5s2', 'a', 'a5v6', 'a5v7', 'pr2')})
    pur = len({r['who'] for r in ev if r['ev'] == 'purchase'})
    cpl = ('%.0f ₪' % (spend / leads)) if leads and spend else '-'
    return '%s: הוצאה %.0f ₪, מבקרים בדף המקדים %d, לידים %d, עלות לליד %s, פתחו שאלון %d, חמים מאוד %d, הגיעו לתשלום %d, רכישות %d' % (HEB[mk], spend, vis, leads, cpl, qo, qh, pay, pur)
days = (Y - START).days + 1
src = ' מקור: LeadFunnel%s, Quiz%s, גיליון האירועים (לפי מכשיר, בלי בדיקות ובלי meta_scan).' % ((' (עודכן %s)' % lf_upd) if lf_upd else '', (' (עודכן %s)' % q_upd) if q_upd else '')
if days < 1 or not any(r[1] == 'rami' for r in LF) and not any(mk_of(r) == 'rami' for r in E):
    print('(יג) השוואת משווקים (ב170, רמי מול קרלין ורחל, מ-%s): עוד אין נתונים של רמי (הסט המונפש עוד לא עלה או עוד אין כניסות).%s' % (START.strftime('%d.%m'), src)); sys.exit()
print('(יג) השוואת משווקים (ב170, מ-%s, יום %d מתוך 7%s) - אתמול: %s.' % (START.strftime('%d.%m'), days, '; הגיע זמן ההכרעה' if days >= 7 else '', '; '.join(stats(m, Y) for m in MK)))
print('(יג) השוואת משווקים - מצטבר מ-%s: %s.%s' % (START.strftime('%d.%m'), '; '.join(stats(m, None) for m in MK), src))
