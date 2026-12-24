#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""מ87 גרסה 2 (24.12, ראשי): איחוד הייצוא של הממומן לפי מודעה (חשבון בן, 20.10-23.12) עם הפירוק של העריכה (47 סרטונים)
ועם הרכישות המאומתות באתר (גיליון האירועים, לפי utm_content). קריאה בלבד. ספירות בלבד, בלי פרטים של לידים.
שימוש: python3 m87_v2.py <ev.json> <meta_daily.tsv> <components.tsv> "<עכשיו DD.MM.YYYY HH:MM>" > report.md
meta_daily.tsv = הלשונית "לפי מודעה ויום" של הייצוא; components.tsv = הלשונית "פירוק" של העריכה.
המיפוי שם מודעה ב-Meta -> קוד מודעה (utm_content) וסרטון (V) נעשה ידנית כאן (MAP), לפי השמות, לפי המילון ולפי תאריכי התנועה באתר."""
import json, re, sys
from datetime import datetime, timedelta
from collections import defaultdict
EVF, METAF, COMPF, NOW = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]

# ---------- מיפוי: שם המודעה ב-Meta -> (קודי utm_content, סרטון בפירוק, קטגוריה, הערה)
# קטגוריה: video = סרטון בפירוק; carousel/banner = לא סרטון; reel = רילס מקודם (בפירוק); other = לא המשפך / לא בפירוק; unknown = לא ברור איזה סרטון
LAB = {  # "שם - A/B" במעבדה 05-08.11 -> קוד, סרטון
    "מדבר ככה לאויב": ("t6_innervoice", "V20"), "3 דברים שמשנים": ("t13_three", "V27"), "מה מאות אנשים הבינו": ("w2_hundreds", "V33"),
    "המוטיבציה נגמרת": ("t9_motivation", "V23"), "עוד ספר עוד קורס": ("t7_book", "V21"), "זוכר רק את הכישלונות": ("t16_painmemory", "V30"),
    "מנסה לשנות מבחוץ": ("t12_outside", "V26"), "מאות פעמים ביום": ("t11_patterns", "V25"), "מאות אנשים לא משקרים": ("t3_proof", "V17"),
    "לא חושב בהיגיון": ("t17_notlogic", "V31"), "נשאר על הגדר": ("t1_decisions", "V15"), "מאות פידבקים": ("w1_trust", "V32"),
    "האוטומט השקט": ("t14_timethief", "V28"), "מעריכים רק אחרי": ("t15_aftergone", "V29"), "כל יום אותו דבר": ("t8_time", "V22"),
    "המלכודת שמשאירה אותך": ("t5_trap", "V19"), "מתפתח או צובר ידע": ("t10_illusion", "V24"), "מי מחליט בשבילך": ("t2_whodecides", "V16"),
    "הידע לא מקדם": ("t4_knowledge", "V18"), "מה אתה אומר לעצמך": ("v0211_belief", "V14"),
}
NOTVID = {"עדיין תקוע": "ban1_stuck", "מתחילים לתרגל": "car2_proof", "להאמין שהשתנית": "car1_trap", "עסוק בלחיות": "ban2_busy"}
MAP = {
    "למה המוח מחפש  חסרונות מקור + קופי מקור": (["p25"], "V01", "video", "הפיילוט (lenatzeach_cold), 20.10-25.11; באתר p25 בדיוק באותם תאריכים"),
    "P24v2  | Cold": (["p24"], "V03", "video", "הפיילוט 20.10-04.11; הקוד p24 משותף עם 'ידע לא משנה (P24)' ועם 'P24v2 | Cold | test' - פוצל לפי תאריכים"),
    "ידע לא משנה (P24)": (["p24"], "V03", "video", "08-10.11, אותו קוד p24 - פוצל לפי תאריכים"),
    "P24v2 | Cold | test": (["p24"], "V03", "video", "קמפיין הבדיקות 15-19.11, אותו קוד p24 - פוצל לפי תאריכים"),
    "P28 | Cold": (["p28"], "V05?", "unknown", "בפירוק יש P28 (V05) ו-P28b (V06) - לא ברור מהשם איזה קובץ רץ"),
    "W31A5": (["w31a5"], "-", "unknown", "W31A5 לא בפירוק (יש W31A2/3/4 = V10-V12)"),
    "סרטון  מקור קופי מקור": (["w31a4"], "V12?", "unknown", "לפי התאריכים (21.10-05.11) זה הקוד w31a4 של הקמפיין החם; השם 'סרטון מקור' לא אומר איזה קובץ - לאמת"),
    "למה המוח מחפש רק חסרונות סרטון שינויים + קופי מקור": (["cold2_chg_orig"], "V02", "video", "לפי השם: P25 + גרסת השינויים (V02), קר, 25.10-02.11"),
    "למה המוח מחפש רק חסרונות סרטון שינויים קופי כאב": (["cold3_chg_pain"], "V02", "video", "לפי השם V02, קר; הקוד cold3_chg_pain לא במילון אבל יש לו תנועה באתר 25-28.10"),
    "למה המוח מחפש רק חסרונות סרטון שינויים קופי עונג": (["cold4_chg_pleas"], "V02", "video", "לפי השם V02, קר; הקוד cold4_chg_pleas לא במילון, תנועה באתר 25-26.10"),
    "סרטון שינויים קופי מקור": (["warm2_chg_orig"], "V13?", "video", "חם 26.10-02.11; בלי 'למה המוח' בשם - כנראה גרסת השינויים של W31A (V13). לאמת"),
    "סרטון שינויים קופי כאב": (["warm3_chg_pain"], "V13?", "video", "חם 26.10-02.11; כנראה V13. לאמת"),
    "סרטון שינויים קופי עונג": (["warm4_chg_pleas"], "V13?", "video", "חם 26.10-02.11; כנראה V13. לאמת"),
    "באנר | קופי ממחר": (["cold_banner"], "-", "banner", "באנר, לא סרטון"),
    "סרטון בדיקה | קופי אמונה": (["cold_belief"], "V14", "video", ""),
    "23:40. אתה במיטה, גולל בטלפון (CAR_03)": (["car3_tomorrow_a"], "-", "carousel", "קרוסלה"),
    "3 הרגלים (CAR_05)": (["car5_3habits_a"], "-", "carousel", "קרוסלה"),
    "שמרת את הפוסטים (CAR_04)": (["car4_warm_a"], "-", "carousel", "קרוסלה חמה, 09.11-08.12"),
    "המוח מחפש חסרונות - c2 (P25)": (["p25_brain_c2"], "V01", "video", "קמפיין IC 10.11 של בן; הקוד p25_brain_c2 משותף עם משווקים - נספרו רק ביקורים מקמפיין בלי aff"),
    "המוח מחפש חסרונות - מקור (P25)": (["p25"], "V01", "video", "קמפיין IC 10.11 (utm_campaign של IC), אותו קוד p25 - פוצל לפי שם הקמפיין באתר"),
    "P25 - המוח מחפש חסרונות | מעורבות": ([], "V01", "video", "קמפיין מעורבות, בלי קישור (קליק אחד) - אין קוד"),
    "w1_ben": (["w1_ben"], "V01", "video", ""), "w2_ben": (["w2_ben"], "V01", "video", ""),
    "one_v1_long": (["one_v1"], "-", "unknown", "סדרת one_* (30.11-02.12, lenatzeach_w40) לא בפירוק ולא במילון"),
    "one_v2_short": (["one_v2"], "-", "unknown", "כנ\"ל"), "one_v3_banner": (["one_v3"], "-", "banner", "באנר (לפי השם), לא בפירוק"),
    "one_v4_endcard": (["one_v4"], "-", "unknown", "כנ\"ל"), "one_v5_w2_3x99": (["one_v5"], "-", "unknown", "כנ\"ל"),
    "demo_video_a": ([], "-", "other", "לא המשפך של בן (קמפיין הלידים של יהב בחשבון של בן)"),
    "demo_video_b": ([], "-", "other", "כנ\"ל"), "image_alert": ([], "-", "other", "כנ\"ל, באנר"),
    "marketers_v1": ([], "-", "other", "גיוס משווקים, לא המשפך"),
    "lab1_ben_energy": ([], "-", "unknown", "lab1-4 (09-16.12): בלי קליקים על קישור, לא במילון ולא בפירוק"),
    "lab2_auto_decisions": ([], "-", "unknown", "כנ\"ל"), "lab3_anchors": ([], "-", "unknown", "כנ\"ל"), "lab4_child_forget": ([], "-", "unknown", "כנ\"ל"),
    "m79_old1": (["m79_old1"], "V37-39?", "reel", "רילס ישן של מ79 - איזה מהשלושה (V37/V38/V39) לא ידוע"),
    "m79_old2": (["m79_old2"], "V37-39?", "reel", "כנ\"ל"), "m79_old3": (["m79_old3"], "V37-39?", "reel", "כנ\"ל"),
    "m79_07": (["m79_07"], "V40", "reel", "ע41-07 לפי המספר"), "m79_08": (["m79_08"], "V41", "reel", "ע41-08 לפי המספר"),
    "m79_01": (["m79_01"], "V42", "reel", "ע41-01 לפי המספר"), "m79_02": (["m79_02"], "V43", "reel", "ע41-02 לפי המספר"),
    "m80_v1": ([], "V45", "reel", "משפך הודעות, בלי קישור"), "m80_v2": ([], "V46", "reel", "כנ\"ל"), "m80_v3": ([], "V47", "reel", "כנ\"ל"),
    "new_banner": ([], "-", "other", "קמפיין לידים (lp2pre), לא המשפך"),
    "Instagram Post": ([], "-", "other", "פוסט מקודם, לא בפירוק"),
    "story_2212_part1_profile": ([], "-", "other", "סטורי מקודם, לא בפירוק"), "story_2012_part1": ([], "-", "other", "סטורי מקודם, לא בפירוק"),
}
def lookup(name):
    n = name.strip()
    if n in MAP: return MAP[n]
    if n.startswith("פוסט ב-Instagram"): return ([], "-", "other", "פוסט מקודם, לא בפירוק")
    m = re.match(r"^(.*?)\s+-\s+([ABC])$", n)
    if m:
        base, v = m.group(1).strip(), m.group(2).lower()
        if base in LAB:
            code, vid = LAB[base]
            if base == "האוטומט השקט" and v == "c":
                return (["t14_timethief_b"], vid, "video", "'- C' (09-10.11) - אין קוד _c באתר; הקוד t14_timethief_b משותף עם B (סכום B+C ב-Meta 404 צפיות דף ≈ 419 אנשים באתר)")
            return ([code + "_" + v], vid, "video", "A ו-B: אותו סרטון, קופי שונה")
        if base in NOTVID: return ([NOTVID[base] + "_" + v], "-", "carousel" if NOTVID[base].startswith("car") else "banner", "לא סרטון")
    return None

# ---------- Meta: לפי מודעה ויום
META = defaultdict(lambda: defaultdict(float)); DAYS = defaultdict(set)
L = open(METAF, encoding="utf8").read().replace("\r", "").split("\n"); H = L[0].split("\t")
def col(r, name):
    try: return float(r[H.index(name)] or 0)
    except Exception: return 0.0
for l in L[1:]:
    r = l.split("\t")
    if len(r) < 5 or not r[1].strip(): continue
    n = r[1].strip(); DAYS[n].add(r[0])
    for k, c in (("spend", "הסכום ששולם (ILS)"), ("imp", "חשיפות"), ("reach", "תפוצה"), ("v3", "הפעלות של הסרטון במשך 3 שניות"), ("thru", "הפעלות ThruPlay של 15 שניות"),
                 ("v95", "הפעלות של 95% מהסרטון"), ("clicks", "קליקים על קישור"), ("lpv", "צפיות בדף נחיתה"), ("ic", "מעברים לתשלום"), ("pur", "רכישות")):
        META[n][k] += col(r, c)
for n in META: META[n]["from"] = min(DAYS[n]); META[n]["to"] = max(DAYS[n])

# ---------- האתר: ביקורים לפי קוד, רכישות מאומתות (כמו m87_research.py)
o = json.load(open(EVF)); t = o["content"].replace("\r", "")
COLS = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
R = []
for l in t.split("\n")[1:]:
    a = l.split("\t")
    if len(a) < 5: continue
    r = dict(zip(COLS, a + [""] * (21 - len(a))))
    try: r["t"] = datetime.strptime(r["ts"], "%Y-%m-%d %H:%M:%S")
    except Exception: continue
    R.append(r)
import urllib.parse as up
def q(qs, k):
    m = re.search(r"(?:^|[?&])" + k + r"=([^&]*)", qs or ""); return up.unquote_plus(m.group(1)).strip() if m else ""
TEST_DEALS = ("267429750", "270060105", "265594626")
def isTest(r):
    qs = (r["qs"] or "").lower()
    return bool(re.search("claude|test|nocache", qs)) or bool(re.search(r"(^|;)int=1(;|$)", r["x"] or "")) or r["variant"] == "test" or bool(re.search("בדיקה|בדיקת", r["name"] or "")) \
        or any(d in (r["qs"] or "") for d in TEST_DEALS) or bool(re.search(r"(?:^|[?&])utm_campaign=x(?:&|$)", r["qs"] or ""))
TV = {r["vid"] for r in R if r["vid"] and isTest(r) and r["ev"] != "purchase"} | {"77438727"}
scan = {r["sid"] for r in R if r["ev"].startswith("meta_scan")}
seen = set(); BUY = {}
for r in sorted(R, key=lambda r: r["t"]):
    if r["ev"] != "purchase" or r["cta"] not in ("cardcom_webhook", "cardcom_page_webhook", "manual_bank_transfer"): continue
    if re.search(r"(^|;)int=1(;|$)", r["x"] or ""): continue
    if r["cta"] == "manual_bank_transfer":
        m = re.search(r"ref\s+([^\s|]+)", r["qs"]); d = "bank_" + m.group(1) if m else r["sid"]
    else:
        m = re.search(r"deal\s+(\S+)", r["qs"]); d = m.group(1) if m else r["sid"]
    if d in seen or d in TEST_DEALS: continue
    seen.add(d); BUY.setdefault(r["sid"], r["t"])
PAY = ("form_submit", "checkout_pay_redirect", "checkout_payment_viewed", "checkout_details"); FORM = ("form_open", "checkout_view")
S = {}
for r in sorted(R, key=lambda r: r["t"]):
    if not r["sid"] or r["sid"] in scan or r["ev"] == "purchase" or r["ev"].startswith("meta_scan"): continue
    if isTest(r) or r["vid"] in TV: S.setdefault(r["sid"], {"test": 1}); S[r["sid"]]["test"] = 1; continue
    s = S.get(r["sid"])
    if s is None:
        s = S[r["sid"]] = {"t": r["t"], "vid": r["vid"] or r["sid"], "camp": q(r["qs"], "utm_campaign").lower(), "ad": q(r["qs"], "utm_content").lower(), "form": 0, "pay": 0, "buy": 0}
    if s.get("test"): continue
    if r["ev"] in FORM: s["form"] = 1
    if r["ev"] in PAY: s["pay"] = 1; s["form"] = 1
for sid, s in S.items():
    if not s.get("test") and sid in BUY: s["buy"] = 1; s["pay"] = 1; s["form"] = 1
V = [s for s in S.values() if not s.get("test")]
def site(codes, d0, d1, campf=None, excl_aff=True):
    """אנשים (מכשירים), ראו טופס, הגיעו לתשלום, רכישות - ביקורים שהכניסה הראשונה שלהם בקוד, בחלון [d0, d1+7 ימים], בקמפיין של בן (בלי aff)"""
    a, b = datetime.strptime(d0, "%Y-%m-%d"), datetime.strptime(d1, "%Y-%m-%d") + timedelta(days=8)
    P = defaultdict(lambda: defaultdict(int)); n_buy_dates = []
    for s in V:
        if s["ad"] not in codes or not (a <= s["t"] < b): continue
        if excl_aff and "aff" in s["camp"]: continue
        if campf and not campf(s["camp"]): continue
        o = P[s["vid"]]
        for k in ("form", "pay", "buy"): o[k] |= s[k]
        if s["buy"]: n_buy_dates.append(s["t"].strftime("%d.%m"))
    return {"n": len(P), "form": sum(o["form"] for o in P.values()), "pay": sum(o["pay"] for o in P.values()), "buy": sum(o["buy"] for o in P.values()), "buy_dates": sorted(set(n_buy_dates))}
IC = lambda c: "ic" in c
PILOT = lambda c: "ic" not in c
SPECIAL = {"המוח מחפש חסרונות - מקור (P25)": IC, "למה המוח מחפש  חסרונות מקור + קופי מקור": PILOT}

# ---------- הפירוק
COMP = {}
CL = open(COMPF, encoding="utf8").read().replace("\r", "").split("\n"); CH = CL[0].split("\t")
for l in CL[1:]:
    a = l.split("\t")
    if len(a) > 2 and a[0].startswith("V"): COMP[a[0]] = dict(zip(CH, a))

# ---------- טבלאות
def f0(v): return "%.0f" % v
def pct(a, b): return "%.0f%%" % (100.0 * a / b) if b else "-"
rows = []; unmapped = []
for n, m in sorted(META.items(), key=lambda x: -x[1]["spend"]):
    mp = lookup(n)
    if mp is None: unmapped.append(n); mp = ([], "-", "unknown", "אין מיפוי")
    codes, vid, cat, note = mp
    st = site(codes, m["from"], m["to"], SPECIAL.get(n)) if codes else None
    rows.append((n, m, codes, vid, cat, note, st))
print("# מ87 גרסה 2 - הממומן (Meta לפי מודעה) מול העריכה (פירוק) מול האתר (רכישות מאומתות)")
print("נוצר %s (שעון ישראל). קריאה בלבד, בלי שינוי בקמפיינים. מקורות: ייצוא הממומן (חשבון בן, 20.10-23.12, %d מודעות, %s ₪), פירוק העריכה (%d סרטונים), גיליון האירועים (עד %s)." % (NOW, len(META), f0(sum(m["spend"] for m in META.values())), len(COMP), max(r["t"] for r in R).strftime("%d.%m %H:%M")))
print("שיטה: לכל מודעה ב-Meta - קוד utm_content לפי השם, המילון ותאריכי התנועה באתר; באתר נספרים ביקורים שהכניסה הראשונה שלהם בקוד הזה, בחלון של תאריכי המודעה + 7 ימים (חלון הייחוס של Meta), בקמפיינים של בן בלבד (בלי aff). 'רכישות מאומתות' = purchase מ-cardcom/העברה בנקאית, פעם אחת לעסקה, בלי בדיקות. 'מעברים לתשלום' ו'רכישות' של Meta = הפיקסל.")
tot_site = site(set(s["ad"] for s in V), "2026-10-20", "2026-12-23")
print("\nסה\"כ באתר בתקופה (כל הקודים, בלי aff): אנשים %d, ראו טופס %d, הגיעו לתשלום %d, רכישות מאומתות %d. סה\"כ Meta: מעברים לתשלום %s, רכישות %s." % (tot_site["n"], tot_site["form"], tot_site["pay"], tot_site["buy"], f0(sum(m["ic"] for m in META.values())), f0(sum(m["pur"] for m in META.values()))))

# ---- 2. לפי סרטון
print("\n## 1. לכל סרטון: Meta מול האתר\n")
print("| סרטון | מודעות ב-Meta (קודים) | הוצאה ₪ | חשיפות | צפיות 3ש | ThruPlay | 95% | קליקים | צפיות דף (Meta) | אנשים (אתר) | לתשלום Meta | לתשלום אתר | רכישות Meta | רכישות אתר | פער |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
byv = defaultdict(list)
for row in rows:
    if row[4] in ("video", "reel", "unknown") and row[3] != "-": byv[row[3]].append(row)
def vsort(k): return (0 if re.match(r"^V\d+$", k) else 1, k)
GAPS = []
for vid in sorted(byv, key=vsort):
    rs = byv[vid]; m = defaultdict(float); st = defaultdict(int); names = []
    for n, mm, codes, _, cat, note, s in rs:
        for k in ("spend", "imp", "v3", "thru", "v95", "clicks", "lpv", "ic", "pur"): m[k] += mm[k]
        if s:
            for k in ("n", "form", "pay", "buy"): st[k] += s[k]
        names.append("%s (%s)" % (n, ", ".join(codes) if codes else "בלי קוד"))
    title = COMP.get(vid.rstrip("?"), {}).get("שם הסרטון", "") if vid.rstrip("?") in COMP else ""
    gap = ""
    if m["pur"] != st["buy"]: gap = "רכישות: Meta %s / אתר %d" % (f0(m["pur"]), st["buy"])
    if m["ic"] != st["pay"]: gap += ("; " if gap else "") + "לתשלום: Meta %s / אתר %d" % (f0(m["ic"]), st["pay"])
    if gap: GAPS.append((vid, title, gap))
    print("| %s %s | %s | %s | %s | %s | %s | %s | %s | %s | %d | %s | %d | %s | %d | %s |" % (vid, title[:40], "; ".join(names), f0(m["spend"]), f0(m["imp"]), f0(m["v3"]), f0(m["thru"]), f0(m["v95"]), f0(m["clicks"]), f0(m["lpv"]), st["n"], f0(m["ic"]), st["pay"], f0(m["pur"]), st["buy"], gap or "תואם"))

# ---- 3. לפי מודעה (כל 101)
print("\n## 2. כל המודעות (לפי הוצאה)\n")
print("| מודעה ב-Meta | תאריכים | קוד באתר | סרטון | הוצאה ₪ | חשיפות | 3ש | ThruPlay | קליקים | צפיות דף | אנשים אתר | ראו טופס | לתשלום Meta / אתר | רכישות Meta / אתר | הערה |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, m, codes, vid, cat, note, s in rows:
    flag = ""
    if s and (m["pur"] != s["buy"] or m["ic"] != s["pay"]): flag = " **פער**"
    print("| %s | %s-%s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s / %s | %s / %s | %s%s |" % (n, m["from"][5:], m["to"][5:], ", ".join(codes) or "-", vid, f0(m["spend"]), f0(m["imp"]), f0(m["v3"]), f0(m["thru"]), f0(m["clicks"]), f0(m["lpv"]),
          s["n"] if s else "-", s["form"] if s else "-", f0(m["ic"]), s["pay"] if s else "-", f0(m["pur"]), (("%d" % s["buy"]) + (" (" + ", ".join(s["buy_dates"]) + ")" if s["buy_dates"] else "")) if s else "-", note, flag))

# ---- 4. פערים
print("\n## 3. פערים בין Meta לאתר (רכישות / מעברים לתשלום)\n")
for n, m, codes, vid, cat, note, s in rows:
    if not s: continue
    if m["pur"] != s["buy"] or m["ic"] != s["pay"]:
        print("- **%s** (%s, %s-%s): Meta רכישות %s, מעברים לתשלום %s; אתר רכישות מאומתות %d%s, הגיעו לתשלום %d, ראו טופס %d, אנשים %d." % (n, ", ".join(codes), m["from"][5:], m["to"][5:], f0(m["pur"]), f0(m["ic"]), s["buy"], (" (" + ", ".join(s["buy_dates"]) + ")") if s["buy_dates"] else "", s["pay"], s["form"], s["n"]))
# רכישות באתר בלי מודעה מתאימה / מחוץ לחלון
print("\nרכישות מאומתות באתר שלא שויכו לאף מודעה של בן ב-Meta (לפי קוד הכניסה): ")
allcodes = set(c for row in rows for c in row[2])
other = defaultdict(int); other_dates = defaultdict(list)
for s in V:
    if s["buy"] and (s["ad"] not in allcodes or "aff" in s["camp"]):
        k = (s["ad"] or "(בלי קוד)") + (" [משווק]" if "aff" in s["camp"] else ""); other[k] += 1; other_dates[k].append(s["t"].strftime("%d.%m"))
for k, v in sorted(other.items(), key=lambda x: -x[1]): print("- %s: %d (%s)" % (k, v, ", ".join(sorted(set(other_dates[k])))))
nb = len([b for b in BUY if b not in S or S[b].get("test")]); print("- רכישות מאומתות בלי ביקור משויך בכלל (sid לא נמצא): %d" % nb)

# ---- 5. לא מתאימות לסרטון לפי השם - לעריכה
print("\n## 4. לרשימה של העריכה - מודעות שלא מתאימות לסרטון לפי השם\n")
print("| מודעה ב-Meta | תאריכים | הוצאה ₪ | קוד באתר | מה חסר |")
print("|---|---|---|---|---|")
for n, m, codes, vid, cat, note, s in rows:
    if cat in ("unknown", "other") or "?" in vid:
        print("| %s | %s-%s | %s | %s | %s |" % (n, m["from"][5:], m["to"][5:], f0(m["spend"]), ", ".join(codes) or "-", ("[%s] " % cat) + note))
if unmapped: print("\nבלי מיפוי בכלל: " + "; ".join(unmapped))
print("\nסרטונים בפירוק שלא רצו כמודעה בחשבון של בן בתקופה: " + ", ".join(v for v in sorted(COMP, key=vsort) if not any(v == row[3].rstrip("?") or (row[3].startswith("V37-39") and v in ("V37", "V38", "V39")) for row in rows)))
