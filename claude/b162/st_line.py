# ב162 (16.12): שורה לסיכום היומי - ניסוי הסוף בסטורי (א43). מדבקות הקישור בסטורי מובילות ל-go.html עם utm_campaign=story
# ו-utm_content=st_dXX + סיומת a או b (st_d01a / st_d01b). go.html שומר את כל ה-UTM בכתובת של a5s2, ולכן הסיומת נקלטת בעמודת qs של האירועים.
# הפלט: לכל גרסה (a / b, וגם "בלי סיומת" = קישורים ישנים st_dXX) אתמול ומצטבר מ-15.12: ביקורים (מכשירים), לידים (שלחו טופס), רכישות.
# רכישה משויכת לפי sid של כניסת סטורי (ב-purchase ה-qs הוא של קארדקום). בלי בדיקות, בלי meta_scan, בלי סורק המייל (ב131). בלי פרטים אישיים.
# שימוש: python3 st_line.py <ev.json> "<עכשיו YYYY-MM-DD HH:MM>"
import json, re, sys, collections
from datetime import datetime, timedelta
from urllib.parse import parse_qs
def _noscan(c):
    L=c.split("\n"); H={k:i for i,k in enumerate(L[0].split("\t"))}
    iv,isd,isec,isc=H.get("variant"),H.get("sid"),H.get("sec_on_page"),H.get("max_scroll_pct")
    if iv is None or isd is None: return c
    bad=set()
    for l in L[1:]:
        r=l.split("\t")
        if len(r)<=max(iv,isd) or r[iv]!="undefined" or not r[isd]: continue
        dev=r[17] if len(r)>17 else ""
        def num(i):
            try: return float(r[i] or 0)
            except Exception: return 0.0
        if dev.startswith("m-win") or (num(isec)<=5 and num(isc)<=0): bad.add(r[isd])
    if not bad: return c
    return "\n".join([L[0]]+[l for l in L[1:] if not (len(l.split("\t"))>isd and l.split("\t")[isd] in bad)])
T = _noscan(json.load(open(sys.argv[1], encoding="utf8"))["content"]).split("\n")
NOW = datetime.strptime(sys.argv[2], "%Y-%m-%d %H:%M"); Y = (NOW - timedelta(days=1)).date()
START = datetime(2026, 12, 15, 0, 0)
H = T[0].split("\t"); ix = {h: i for i, h in enumerate(H)}
def g(r, k):
    i = ix.get(k); return r[i] if i is not None and len(r) > i else ""
TEST_DEALS = ("267429750", "270060105", "265594626")
def is_test(r):
    q = g(r, "qs").lower(); x = g(r, "x") or ""
    return bool(re.search(r"claude|test|nocache", q)) or bool(re.search(r"(^|;)int=1(;|$)", x)) or "בדיקה" in (g(r, "name") or "") or any(d in q for d in TEST_DEALS)
rows = []
for line in T[1:]:
    if not line: continue
    r = line.split("\t")
    try: t = datetime.strptime(g(r, "ts")[:19], "%Y-%m-%d %H:%M:%S")
    except ValueError: continue
    if t < START or g(r, "ev").startswith("meta_scan") or is_test(r): continue
    rows.append((t, r))
def st(r):
    """מחזיר (מחסנית, גרסה) לכניסת סטורי, אחרת None"""
    q = parse_qs(g(r, "qs")); c = (q.get("utm_content") or [""])[0].lower().strip()
    m = re.match(r"^(st_d\d{2})([ab])?$", c)
    if not m: return None
    return m.group(1), (m.group(2) or "-")
S = [(t, r, st(r)) for t, r in rows if st(r)]
PUR = ("cardcom_webhook", "cardcom_page_webhook", "manual_bank_transfer")
LEAD = ("form_submit", "checkout_details")
sid_ver = {}
for t, r, (d, v) in S:
    if g(r, "sid") and g(r, "sid") not in sid_ver: sid_ver[g(r, "sid")] = (d, v)
buys = [(t, r) for t, r in rows if g(r, "ev") == "purchase" and g(r, "cta") in PUR and g(r, "sid") in sid_ver]
seen_deal = set(); buys2 = []
for t, r in buys:
    deal = (parse_qs(g(r, "qs")).get("deal") or [g(r, "sid")])[0]
    if deal in seen_deal: continue
    seen_deal.add(deal); buys2.append((t, r))
def who(r): return g(r, "vid") or g(r, "sid")
def count(ver, only_y=False):
    vis = {who(r) for t, r, (d, v) in S if v == ver and g(r, "ev") == "view" and (not only_y or t.date() == Y)}
    leads = {who(r) for t, r, (d, v) in S if v == ver and g(r, "ev") in LEAD and (not only_y or t.date() == Y)}
    b = [1 for t, r in buys2 if sid_ver[g(r, "sid")][1] == ver and (not only_y or t.date() == Y)]
    return len(vis), len(leads), len(b)
NAME = {"a": "גרסה a", "b": "גרסה b", "-": "בלי סיומת (קישור ישן)"}
if not S:
    print("(יב) ניסוי הסוף בסטורי (ב162, st_dXXa/b, מ-15.12): עוד אין כניסות מהמדבקות (לא a, לא b ולא st_dXX בלי סיומת). לפי מכשיר, בלי בדיקות.")
else:
    vers = [v for v in ("a", "b", "-") if any(x[2][1] == v for x in S)]
    parts = []
    for v in vers:
        vy, ly, by = count(v, True); vt, lt, bt = count(v)
        parts.append("%s: אתמול ביקורים %d, לידים %d, רכישות %d; מצטבר ביקורים %d, לידים %d, רכישות %d" % (NAME[v], vy, ly, by, vt, lt, bt))
    days = collections.Counter(d for t, r, (d, v) in S if g(r, "ev") == "view")
    print("(יב) ניסוי הסוף בסטורי (ב162, st_dXXa/b, מ-15.12, לפי מכשיר): " + " | ".join(parts) + ". מחסניות עם כניסות: " + ", ".join("%s %d" % kv for kv in sorted(days.items())) + ". לידים = שלחו טופס ב-a5s2; רכישות לפי sid של כניסת הסטורי. בלי בדיקות.")
