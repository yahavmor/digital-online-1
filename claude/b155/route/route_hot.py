#!/usr/bin/env python3
"""ב155.1 - אחוז לידים חמים לכל מסלול (קריאה בלבד). רץ רק ב-workbench (המאגרים מכילים פרטים אישיים);
הפלט: ספירות ואחוזים בלבד, בלי שמות/טלפונים/מיילים.
קלט: רשומות 148094 (LeadJourneyStage) ו-153039 (AICallOutcome) כפי שחוזרות מ-GET data-stores/{id}/data (רשימת {key,data}).
מסלול = variant ברשומת שלב 1 (warmup = משפך 4 הסרטונים; video = דף הסרטון + בקשת שיחה; funnel6 = משפך 6).
ליד = טלפון עם רשומת שלב 1 מאז התאריך. חם = אותו טלפון עם שלב 8 (בקשת שיחה, 148094) או callback_requested ב-153039 (מאז התאריך);
'פרטים' = שלב 6 (השאיר פרטים להדרכה המלאה, ב150). אחוז = חמים / לידים.
שימוש: route_hot(recs148094, recs153039, since='2026-12-15', marketers=None) -> (שורות, טקסט)."""
from collections import defaultdict

def route_hot(a, b, since, marketers=None):
    leads = {}                      # phone -> (marketer, route, first_seen)
    hot, det = set(), set()
    for r in a:
        d = r.get('data', r); st = str(d.get('stage', '')); ph = str(d.get('phone', '')).strip()
        ts = str(d.get('first_seen') or d.get('updated_at') or '')
        if not ph: continue
        if st == '1' and ts >= since:
            mk = (d.get('marketer') or '').lower() or '-'; v = (d.get('variant') or '').lower() or '-'
            if ph not in leads or ts < leads[ph][2]: leads[ph] = (mk, v, ts)
        if st == '8' and str(d.get('updated_at') or '') >= since: hot.add(ph)
        if st == '6' and str(d.get('updated_at') or '') >= since: det.add(ph)
    for r in b:
        d = r.get('data', r)
        if d.get('outcome') == 'callback_requested' and str(d.get('updated_at') or '') >= since: hot.add(str(d.get('phone', '')).strip())
    agg = defaultdict(lambda: [0, 0, 0])
    for ph, (mk, v, _) in leads.items():
        if marketers and mk not in marketers: continue
        for key in ((mk, v), ('הכול', v)):
            agg[key][0] += 1; agg[key][1] += ph in hot; agg[key][2] += ph in det
    NAMES = {'warmup': 'משפך 4 הסרטונים', 'video': 'סרטון + בקשת שיחה', 'funnel6': 'משפך 6', '-': 'לא ידוע'}
    rows = sorted(agg.items(), key=lambda x: (x[0][0] != 'הכול', x[0]))
    lines = []
    for (mk, v), (n, h, dd) in rows:
        pct = lambda k: f'{100*k/n:.0f}%' if n else '-'
        lines.append(f'{mk} | {NAMES.get(v, v)}: {n} לידים, {h} חמים (בקשת שיחה) = {pct(h)}, {dd} השאירו פרטים = {pct(dd)}')
    return rows, '\n'.join(lines) if lines else f'אין לידים מאז {since}'

def before_after(a, b, deploy, since_before, marketers=None):
    """אחוז חמים מהדף המקדים לפני ואחרי העלייה של משפך הסרטונים (בן 15.12).
    לפני = לידים מ-since_before עד deploy במסלול הרגיל (video/funnel6) של משווקי הדף המקדים; אחרי = לידים מ-deploy במסלול warmup.
    הגבלה: במאגר הדף המקדים והדף הישן מדווחים אותו page, לכן 'לפני' כולל גם לידים מהדף הישן של אותם משווקים (רחל - הישן כבוי מ-15.12 12:00;
    קרלין - הישן עדיין רץ). אחרי העלייה ההבחנה מלאה: warmup = רק הדף המקדים."""
    rows_b, _ = route_hot(a, b, since_before, marketers)
    rows_a, _ = route_hot(a, b, deploy, marketers)
    def tot(rows, routes, until=None):
        n = h = d = 0
        for (mk, v), (nn, hh, dd) in rows:
            if mk == 'הכול' and v in routes: n += nn; h += hh; d += dd
        return n, h, d
    # 'לפני' = מ-since_before, פחות מה שאחרי deploy באותם מסלולים
    nb, hb, db = tot(rows_b, ('video', 'funnel6')); na2, ha2, da2 = tot(rows_a, ('video', 'funnel6'))
    nb, hb, db = nb - na2, hb - ha2, db - da2
    na, ha, da = tot(rows_a, ('warmup',))
    pct = lambda k, n: f'{100*k/n:.0f}%' if n else '-'
    return (f'לפני (מסלול רגיל, {since_before} עד {deploy}): {nb} לידים, {hb} חמים = {pct(hb, nb)}, {db} השאירו פרטים = {pct(db, nb)}\n'
            f'אחרי (משפך 4 הסרטונים, מ-{deploy}): {na} לידים, {ha} חמים = {pct(ha, na)}, {da} השאירו פרטים = {pct(da, na)}')

if __name__ == '__main__':
    import json, sys
    a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2])); since = sys.argv[3] if len(sys.argv) > 3 else '2026-12-15'
    print(route_hot(a, b, since)[1])
