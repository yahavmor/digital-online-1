#!/usr/bin/env python3
"""ב134: שורה לסיכום היומי - דף השיעור החינמי (variant=lesson). ספירה לפי מבקר (vid), בלי בדיקות ובלי meta_scan.
שימוש: python3 lesson_line.py <events.json> "<עכשיו YYYY-MM-DD HH:MM>" """
import json,re,sys,collections
COLS=["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
t=json.load(open(sys.argv[1]))['content']; now=sys.argv[2]; day=now[:10]
import datetime; yday=(datetime.date.fromisoformat(day)-datetime.timedelta(days=1)).isoformat()
R=[dict(zip(COLS,a+['']*(21-len(a)))) for a in (l.split('\t') for l in t.split('\n')[1:]) if len(a)>=5]
def test(r): return bool(re.search('claude|test|nocache',(r['qs'] or '').lower())) or bool(re.search(r'(^|;)int=1(;|$)',r['x'] or ''))
def agg(rows):
    P=collections.defaultdict(set)
    for r in rows:
        v=r['vid'] or r['sid']
        for k in ('lesson_view','lesson_lead','lesson_play','lesson_50','lesson_done'):
            if r['ev']==k: P[k].add(v)
    return [len(P[k]) for k in ('lesson_view','lesson_lead','lesson_play','lesson_50','lesson_done')]
L=[r for r in R if r['variant']=='lesson' and not r['ev'].startswith('meta_scan') and not test(r)]
if not L: print('(ח) שיעור חינם (ב134): עוד אין כניסות'); sys.exit()
def src(r):
    q=r['qs'] or ''; m=re.search(r'utm_source=([^&]*)',q); return (m.group(1) if m else 'direct')[:20]
y=[r for r in L if r['ts'].startswith(yday)]
print('(ח) שיעור חינם (ב134), אתמול: מבקרים %d, נרשמו %d, הפעילו %d, חצי %d, סיימו %d' % tuple(agg(y)))
print('(ח) שיעור חינם, מצטבר: מבקרים %d, נרשמו %d, הפעילו %d, חצי %d, סיימו %d' % tuple(agg(L)))
S=collections.defaultdict(list)
for r in L: S[src(r)].append(r)
M=[r for r in L if re.search(r'(^|;)watch=1(;|$)',r['x'] or '')]
if M: print('(ח) מהמייל (watch=1), מצטבר: פתחו %d, הפעילו %d, חצי %d, סיימו %d' % (agg(M)[0],agg(M)[2],agg(M)[3],agg(M)[4]))
print('(ח) לפי מקור (מצטבר): '+'; '.join('%s %d/%d' % (k,agg(v)[0],agg(v)[1]) for k,v in sorted(S.items(),key=lambda kv:-len(kv[1]))))
