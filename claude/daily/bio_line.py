# ב196 (31.12, ראשי 13:00): שורה (יז) לסיכום היומי - קישור הביו החדש של אינסטגרם (א59).
# סופר שורות של הדף המקדים (variant=pre) שהגיעו מהקישור לפי utm בלבד: qs מכיל utm_source=ig וגם utm_medium=bio (בלי תנאי על קוד המשווק).
# כניסות = pre_view, לידים = pre_lead; אנשים = מכשירים (vid) ייחודיים. בלי בדיקות (אותם כללים כמו ben_line.py). מתחיל מ-31.12 (היום שהקישור עלה).
# שימוש: python3 bio_line.py <json של הגיליון> "<עכשיו YYYY-MM-DD HH:MM>"
import json, base64, re, sys, urllib.parse as up
from datetime import datetime, timedelta
o = json.load(open(sys.argv[1])); c = o["content"]
try: t = base64.b64decode(c).decode()
except Exception: t = c
t = t.replace("\r", "")
NOW = datetime.strptime(sys.argv[2], "%Y-%m-%d %H:%M")
COLS = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
START = datetime(2026, 12, 31)
def isTest(r):
    q = (r["qs"] or "").lower()
    return bool(re.search("claude|test|nocache", q)) or bool(re.search(r"(^|;)int=1(;|$)", r["x"] or "")) or r["variant"] == "test" or bool(re.search("בדיקה|בדיקת", r["name"] or ""))
R = []
for l in t.split("\n")[1:]:
    a = l.split("\t")
    if len(a) < 5: continue
    r = dict(zip(COLS, a + [""] * (21 - len(a))))
    try: r["t"] = datetime.strptime(r["ts"], "%Y-%m-%d %H:%M:%S")
    except Exception: continue
    if r["variant"] != "pre" or not r["vid"] or r["t"] < START or isTest(r): continue
    p = up.parse_qs(r["qs"] or "")
    if (p.get("utm_source") or [""])[0].lower() != "ig" or (p.get("utm_medium") or [""])[0].lower() != "bio": continue
    R.append(r)
y0 = (NOW - timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0); y1 = y0 + timedelta(days=1)
# השבוע = מיום ראשון (שעון ישראל, כמו הגיליון)
w0 = (NOW - timedelta(days=(NOW.weekday() + 1) % 7)).replace(hour=0, minute=0, second=0, microsecond=0)
def cnt(ev, a=None, b=None):
    return len({r["vid"] for r in R if r["ev"] == ev and (a is None or r["t"] >= a) and (b is None or r["t"] < b)})
print("(יז) קישור הביו (א59, לפי utm): כניסות אתמול %d, לידים %d; השבוע %d/%d; מצטבר מ-31.12 %d/%d" % (
    cnt("pre_view", y0, y1), cnt("pre_lead", y0, y1), cnt("pre_view", w0), cnt("pre_lead", w0), cnt("pre_view"), cnt("pre_lead")))
