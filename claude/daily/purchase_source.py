# ב180 (א), ראשי 28.12 09:02: מאיפה הגיעה כל רכישה - בלי לפתוח את 7827404.
# שימוש: python3 purchase_source.py <json מגיליון האירועים> ["<מ- YYYY-MM-DD HH:MM>"]
#   בלי תאריך - כל הרכישות (ריצה אחורה). עם תאריך - רק רכישות מאז (לסיכום היומי).
# הכללים:
#   רכישה מאומתת כמו ב-whatsells.py: purchase מ-cardcom_webhook / cardcom_page_webhook / manual_bank_transfer,
#   פעם אחת לעסקה, בלי int=1 ובלי עסקאות הבדיקה.
#   השיוך: האירוע הראשון (שאינו purchase ואינו meta_scan) באותו sid; אם אין - האירוע הראשון באותו מכשיר (vid);
#   אם אין - "ישיר / לא ידוע". בלי פרטים אישיים ובלי מספרי עסקה.
import json,base64,re,sys,urllib.parse as up
from collections import Counter
TEST_DEALS=("267429750","270060105")
COLS=["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
o=json.load(open(sys.argv[1])); c=o["content"]
try: t=base64.b64decode(c).decode()
except Exception: t=c
SINCE=sys.argv[2] if len(sys.argv)>2 else ""
R=[]
for l in t.replace("\r","").split("\n")[1:]:
    a=l.split("\t")
    if len(a)<4 or not a[0]: continue
    a+=[""]*(len(COLS)-len(a)); R.append(dict(zip(COLS,a)))
R.sort(key=lambda r:r["ts"])
def q(qs,k):
    m=re.search(r"(?:^|[?&])"+k+r"=([^&]*)",qs or ""); return up.unquote_plus(m.group(1)).strip() if m else ""
def aff_of(r):
    m=re.search(r"(?:^|;)aff=(?:aff_?(?=[a-z0-9]))?([a-z0-9_-]+)",r["x"] or "") or re.search(r"(?:^|[?&])aff=(?:aff_?(?=[a-z0-9]))?([a-z0-9_-]+)",r["qs"] or "")
    v=m.group(1) if m else ""
    return "" if v in("","t","1","0") else v
# רכישות מאומתות
seen=set(); BUY=[]
for r in R:
    if r["ev"]!="purchase" or r["cta"] not in("cardcom_webhook","cardcom_page_webhook","manual_bank_transfer"): continue
    if re.search(r"(^|;)int=1(;|$)",r["x"] or ""): continue
    if r["cta"]=="manual_bank_transfer":
        m=re.search(r"ref\s+([^\s|]+)",r["qs"]); d="bank_"+m.group(1) if m else r["sid"]
    else:
        m=re.search(r"deal\s+(\S+)",r["qs"]); d=m.group(1) if m else r["sid"]
    if d in seen or d in TEST_DEALS: continue
    seen.add(d)
    if r["ts"]>=SINCE: BUY.append(r)
# כניסה ראשונה לפי sid ולפי מכשיר
FS={}; FV={}
for r in R:
    if r["ev"]=="purchase" or r["ev"].startswith("meta_scan") or r["variant"]=="undefined": continue
    if r["sid"] and r["sid"] not in FS: FS[r["sid"]]=r
    if r["vid"] and r["vid"] not in FV: FV[r["vid"]]=r
def channel(f,buy):
    qs=f["qs"]; src=q(qs,"utm_source").lower(); med=q(qs,"utm_medium").lower(); camp=q(qs,"utm_campaign"); cont=q(qs,"utm_content"); route=q(qs,"route")
    aff=aff_of(f) or aff_of(buy)
    if aff or med=="affiliate": ch="משווק "+(aff or "?")
    elif route=="ig_org" or (src in("instagram","ig") and med in("bio","dm")): ch="אינסטגרם אורגני ("+(med or "?")+("/"+camp if camp else "")+")"
    elif med=="paid" or (src in("facebook","fb","ig","instagram") and camp): ch="ממומן בן"
    elif med in("email","mail") or src in("ravmesser","rm","mail","email"): ch="מייל"
    elif med in("sms","whatsapp","wa"): ch="מסרון/וואטסאפ"
    elif not qs or (not src and not camp): ch="ישיר (בלי פרמטרים)"
    else: ch="אחר: "+src+"/"+med
    return ch,aff,camp,cont,route
rows=[]; CH=Counter(); TESTS=0
for b in BUY:
    f=FS.get(b["sid"]); how="sid"
    if not f and b["vid"] and b["vid"] in FV and FV[b["vid"]]["ts"]<=b["ts"]: f=FV[b["vid"]]; how="מכשיר"
    if f and (re.search("claude|test|nocache",(f["qs"] or "").lower()) or f["variant"]=="test"): TESTS+=1; continue  # הכניסה הייתה בדיקה (כמו is_test ב-sales7d)
    if f:
        ch,aff,camp,cont,route=channel(f,b)
        rows.append((b["ts"][:10],b["variant"] or "?",ch,camp or "-",cont or "-",route or "-",how,f["variant"] or "?",f["ts"][:16]))
    else:
        ch="ישיר / לא ידוע"; rows.append((b["ts"][:10],b["variant"] or "?",ch,"-","-","-","אין כניסה","-","-"))
    CH[ch.split(" (")[0]]+=1
print("purchase_source: %d רכישות מאומתות%s%s"%(len(rows)," מ-"+SINCE if SINCE else " (הכול)",(" (ועוד %d שהכניסה שלהן הייתה בדיקה - לא נספרות)"%TESTS) if TESTS else ""))
print("תאריך\tדף הרכישה\tערוץ\tקמפיין\tתוכן\tנתיב\tשויך לפי\tדף הכניסה\tכניסה ראשונה")
for r in rows: print("\t".join(r))
print("לפי ערוץ: "+", ".join("%s %d"%(k,v) for k,v in CH.most_common()))
