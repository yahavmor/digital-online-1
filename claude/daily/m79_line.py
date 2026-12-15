# מ79 (15.12): שורה לסיכום היומי - קמפיין המכירות של בן על הרילס (utm_campaign=m79_sales_lab, דרך go.html לדף הקצר a5s2).
# פיצול לפי שם המודעה (utm_content) ובסה"כ: אתמול ומצטבר מיום העלייה. הוצאה מטופס ההוצאה, מפתח <תאריך>|<utm_content>.
# אנשים (מכשירים), הגיעו לסליקה (שלחו טופס), רכישות מאומתות, עלות להגעה לסליקה ועלות למכירה מול היעד של בן (450 ₪).
# אותם כללים כמו w40_line.py: בלי בדיקות פנימיות, בלי סריקות של Meta, בלי סורק המייל, עסקה אחת פעם אחת.
# שימוש: python3 m79_line.py <json של הגיליון> <spend.tsv> "<עכשיו YYYY-MM-DD HH:MM>"
# הוצאה לפי מודעה: טופס ההוצאה בדשבורד (קריאייטיב = שם המודעה m79_old1-3 / m79_01-12, מופיעים בטופס מ-15.12), מפתח <תאריך>|<שם>. "הגיעו לסליקה" = שלחו טופס = התחלת תשלום.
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
    out=[L[0]]
    for l in L[1:]:
        r=l.split("\t")
        if len(r)>isd and r[isd] in bad: continue
        out.append(l)
    return "\n".join(out)

import json, base64, re, sys, urllib.parse as up
from datetime import datetime, timedelta
from collections import defaultdict
CAMP, START, TARGET = "m79_sales_lab", datetime(2026, 12, 15), 450
o = json.load(open(sys.argv[1])); c=_noscan(o["content"])
try: t = base64.b64decode(c).decode()
except Exception: t = c
t = t.replace("\r", "")
NOW = datetime.strptime(sys.argv[3], "%Y-%m-%d %H:%M"); Y = (NOW - timedelta(days=1)).date()
COLS = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
R = []
for l in t.split("\n")[1:]:
    a = l.split("\t")
    if len(a) < 5: continue
    r = dict(zip(COLS, a + [""] * (21 - len(a))))
    try: r["t"] = datetime.strptime(r["ts"], "%Y-%m-%d %H:%M:%S")
    except Exception: continue
    R.append(r)
TEST_DEALS = ("267429750", "270060105", "265594626")
def isTest(r):
    q = (r["qs"] or "").lower()
    return bool(re.search("claude|test|nocache", q)) or bool(re.search(r"(^|;)int=1(;|$)", r["x"] or "")) or r["variant"] == "test" \
        or bool(re.search("בדיקה|בדיקת", r["name"] or "")) or any(d in (r["qs"] or "") for d in TEST_DEALS)
TV = {r["vid"] for r in R if r["vid"] and isTest(r)} | {"77438727"}
# ביקורים: כל sid שהאירוע הראשון שלו (לא סריקה) הוא view של הקמפיין, בלי aff
S = {}
for r in R:
    if r["t"] < START or not r["sid"] or r["ev"].startswith("meta_scan") or isTest(r) or r["vid"] in TV: continue
    s = S.get(r["sid"])
    if s is None:
        if r["ev"] != "view": continue
        p = up.parse_qs(r["qs"]); camp = (p.get("utm_campaign") or [""])[0]
        aff = (p.get("aff") or [""])[0] or ("aff=" in (r["x"] or "")) or (p.get("utm_medium") or [""])[0].lower() == "affiliate"
        if camp != CAMP or aff: S[r["sid"]] = False; continue
        s = S[r["sid"]] = {"t": r["t"], "vid": r["vid"], "uc": (p.get("utm_content") or ["-"])[0] or "-", "v": r["variant"], "chk": 0, "co": "", "buy": 0}
    if s is False: continue
    if r["ev"].startswith("checkout_"):
        s["chk"] = 1; x = dict(kv.split("=", 1) for kv in (r["x"] or "").split(";") if "=" in kv); s["co"] = s["co"] or x.get("co", "")
S = {k: v for k, v in S.items() if v}
seen = set()
for r in R:
    if r["ev"] == "purchase" and r["cta"] in ("cardcom_webhook", "cardcom_page_webhook", "manual_bank_transfer") and r["t"] >= START and r["sid"] in S:
        if re.search(r"(^|;)int=1(;|$)", r["x"] or ""): continue
        m = re.search(r"deal\s+(\S+)", r["qs"]); d = m.group(1) if m else r["sid"]
        if d in seen or d in TEST_DEALS: continue
        seen.add(d); S[r["sid"]]["buy"] = 1; S[r["sid"]]["buyday"] = r["t"].date()
# הוצאה מטופס ההוצאה: <תאריך>|<utm_content>
SP = defaultdict(float)
for l in open(sys.argv[2], encoding="utf-8").read().split("\n")[1:]:
    a = l.split("\t")
    if len(a) < 2 or "|" not in a[0]: continue
    d, k = a[0].split("|", 1)
    try: dd = datetime.strptime(d, "%Y-%m-%d").date(); amt = float(a[1])
    except Exception: continue
    if dd >= START.date(): SP[(dd, k)] += amt
# מודעה שיש לה הוצאה במאגר (m79_*) אבל עוד אין לה כניסות מופיעה גם היא (ראשי 15.12: עלות לכל רילס)
ads = sorted({s["uc"] for s in S.values()} | {k for (_, k) in SP if re.match(r"m79_", k)})
def agg(uc, only_y):
    ss = [s for s in S.values() if (uc is None or s["uc"] == uc) and (not only_y or s["t"].date() == Y)]
    ppl = len({s["vid"] or s["t"].isoformat() for s in ss}); chk = len({s["vid"] or s["t"].isoformat() for s in ss if s["chk"]})
    buys = sum(1 for s in S.values() if s["buy"] and (uc is None or s["uc"] == uc) and (not only_y or s.get("buyday") == Y))
    sp = sum(v for (d, k), v in SP.items() if (k == uc if uc else k in ads) and (not only_y or d == Y))
    has_sp = any((k == uc if uc else k in ads) and (not only_y or d == Y) for (d, k) in SP)
    return ppl, chk, buys, (sp if has_sp else None)
f = lambda v: "%.0f ₪" % v
def line(lab, a):
    ppl, chk, buys, sp = a
    cpc = (f(sp / chk) if chk else "אין הגעות") if sp is not None else "-"
    cps = (f(sp / buys) + (" (עד היעד)" if sp / buys <= TARGET else " (מעל היעד)") if buys else ("אין מכירה" + (", הוצאה עד עכשיו %s מתוך %d" % (f(sp), TARGET) if sp else ""))) if sp is not None else "-"
    return "%s: הוצאה %s, אנשים %d, הגיעו לסליקה %d, רכישות %d, עלות להגעה לסליקה %s, עלות למכירה %s" % (lab, f(sp) if sp is not None else "אין במאגר", ppl, chk, buys, cpc, cps)
print("m79 m79_sales_lab (Ben reels -> go.html -> a5s2), by device; target: sale up to %d ILS" % TARGET)
if not S and not any(k in ads for (_, k) in SP):
    print("עוד אין כניסות מהקמפיין m79_sales_lab.")
for uc in ads:
    print(line(uc + " אתמול (%s)" % Y.strftime("%d.%m"), agg(uc, True)))
    print(line(uc + " מצטבר מ-%s" % START.strftime("%d.%m"), agg(uc, False)))
if ads:
    print(line("סה\"כ אתמול", agg(None, True))); print(line("סה\"כ מצטבר מ-%s" % START.strftime("%d.%m"), agg(None, False)))
co = defaultdict(int)
for s in S.values():
    if s["chk"]: co[s["co"] or "?"] += 1
if co: print("checkout version (expected b2):", dict(co))
