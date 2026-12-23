#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""מ87 (23.12, ראשי - מחקר מנגנון מכירות לינואר). ניתוח בלבד, בלי פרטים של לידים (ספירות לפי מכשיר/ביקור).
חלק 1: המשפך באתר לפי מודעה (utm_content, שיוך לפי הכניסה הראשונה של הביקור), מכל התקופה: כניסות (אנשים), ראו טופס, הגיעו לתשלום, רכישה; הוצאה ועלויות.
חלק 2: הדף לפי גרסה (variant): נטישה בפתיחה, זמן, הגעה לכל מקטע (איפה נוטשים), וידאו, לחיצות, טופס → תשלום → רכישה.
חלק 3: ציון משוקלל לכל מודעה על "עצירה, צפייה, לחיצה, תשלום, רכישה" (עם כיווץ לממוצע כשהמדגם קטן), ואיחוד עם מילון המודעות (פורמט, קהל)
        ועם קובצי המרכיבים של העריכה/הממומן אם קיימים: components.tsv (ad, hook, message, format, length, cta, price, proof, video - נבנה מגיליון הפירוק של העריכה, נשמר מחוץ לריפו) ו-meta.tsv (ad, impressions, views3s, thruplay, clicks, spend).
הגדרות: "ראו טופס" = form_open (a5s/a5s2) או checkout_view (דפים עם checkout.html); "הגיעו לתשלום" = form_submit / checkout_pay_redirect / checkout_payment_viewed / checkout_details;
"רכישה" = purchase מאומת (cardcom_webhook / cardcom_page_webhook / manual_bank_transfer), פעם אחת לעסקה, בלי עסקאות בדיקה. "עצירה" = נשאר 10+ שניות פעיל או הגיע למקטע 2.
בלי בדיקות פנימיות (int=1, claude/test/nocache, שמות בדיקה), בלי סריקות Meta, בלי סורק המייל (ב131).
שימוש: python3 m87_research.py <ev.json> <spend.tsv> <ads.tsv> "<עכשיו YYYY-MM-DD HH:MM>" [components.tsv] [meta.tsv]"""
import json, re, sys, os, statistics, urllib.parse as up
from datetime import datetime, timedelta
from collections import defaultdict, Counter
def _noscan(c):
    L=c.split("\n"); H={k:i for i,k in enumerate(L[0].split("\t"))}
    iv,isd,isec,isc=H.get("variant"),H.get("sid"),H.get("sec_on_page"),H.get("max_scroll_pct")
    bad=set()
    for l in L[1:]:
        r=l.split("\t")
        if len(r)<=max(iv,isd) or r[iv]!="undefined" or not r[isd]: continue
        dev=r[17] if len(r)>17 else ""
        def num(i):
            try: return float(r[i] or 0)
            except Exception: return 0.0
        if dev.startswith("m-win") or (num(isec)<=5 and num(isc)<=0): bad.add(r[isd])
    return "\n".join([L[0]]+[l for l in L[1:] if not (len(l.split("\t"))>isd and l.split("\t")[isd] in bad)])
o=json.load(open(sys.argv[1])); t=_noscan(o["content"]).replace("\r","")
SPF,ADF=sys.argv[2],sys.argv[3]; NOW=datetime.strptime(sys.argv[4],"%Y-%m-%d %H:%M")
COMPF=sys.argv[5] if len(sys.argv)>5 and os.path.exists(sys.argv[5]) else None
METAF=sys.argv[6] if len(sys.argv)>6 and os.path.exists(sys.argv[6]) else None
COLS=["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"]
R=[]
for l in t.split("\n")[1:]:
    a=l.split("\t")
    if len(a)<5: continue
    r=dict(zip(COLS,a+[""]*(21-len(a))))
    try: r["t"]=datetime.strptime(r["ts"],"%Y-%m-%d %H:%M:%S")
    except Exception: continue
    R.append(r)
TEST_DEALS=("267429750","270060105","265594626")
def isTest(r):
    q=(r["qs"] or "").lower()
    return bool(re.search("claude|test|nocache",q)) or bool(re.search(r"(^|;)int=1(;|$)",r["x"] or "")) or r["variant"]=="test" or bool(re.search("בדיקה|בדיקת",r["name"] or "")) \
        or any(d in (r["qs"] or "") for d in TEST_DEALS) or bool(re.search(r"(?:^|[?&])utm_campaign=x(?:&|$)",r["qs"] or ""))
TV={r["vid"] for r in R if r["vid"] and isTest(r) and r["ev"]!="purchase"}|{"77438727"}
scan={r["sid"] for r in R if r["ev"].startswith("meta_scan")}
def q(qs,k):
    m=re.search(r"(?:^|[?&])"+k+r"=([^&]*)",qs or ""); return up.unquote_plus(m.group(1)).strip() if m else ""
def num(s):
    try: return float(s or 0)
    except Exception: return 0.0
# רכישות מאומתות
seen=set(); BUY={}
for r in sorted(R,key=lambda r:r["t"]):
    if r["ev"]!="purchase" or r["cta"] not in("cardcom_webhook","cardcom_page_webhook","manual_bank_transfer"): continue
    if re.search(r"(^|;)int=1(;|$)",r["x"] or ""): continue
    if r["cta"]=="manual_bank_transfer":
        m=re.search(r"ref\s+([^\s|]+)",r["qs"]); d="bank_"+m.group(1) if m else r["sid"]
    else:
        m=re.search(r"deal\s+(\S+)",r["qs"]); d=m.group(1) if m else r["sid"]
    if d in seen or d in TEST_DEALS: continue
    seen.add(d); BUY.setdefault(r["sid"],r["t"])
PAY=("form_submit","checkout_pay_redirect","checkout_payment_viewed","checkout_details")
FORM=("form_open","checkout_view")
SALES_V=("a","a1","a2","a3","a4","a5","a5v4","a5v5","a5v6","a5v7","a5s","a5s2","pr","pr2","pr2v4","b","b2","c","c2","x")
# ביקור (sid) -> שיוך + שלבים
S={}
for r in sorted(R,key=lambda r:r["t"]):
    if not r["sid"] or r["sid"] in scan or r["ev"]=="purchase" or r["ev"].startswith("meta_scan"): continue
    if isTest(r) or r["vid"] in TV: S.setdefault(r["sid"],{"test":1}); S[r["sid"]]["test"]=1; continue
    s=S.get(r["sid"])
    if s is None:
        x=dict(kv.split("=",1) for kv in (r["x"] or "").split(";") if "=" in kv)
        aff=re.sub(r"^aff_?(?=[a-z0-9])","",(x.get("aff") or q(r["qs"],"aff")).lower())
        s=S[r["sid"]]={"t":r["t"],"vid":r["vid"] or r["sid"],"var":r["variant"],"camp":(q(r["qs"],"utm_campaign") or "(בלי קמפיין)").replace("|","/"),
            "ad":(q(r["qs"],"utm_content") or "(בלי מודעה)").lower(),"aff":aff,"src":q(r["qs"],"utm_source").lower(),"med":q(r["qs"],"utm_medium").lower(),
            "form":0,"pay":0,"buy":0,"stop":0,"video":0,"cta":0,"sec":0,"maxsec":0,"scroll":0,"dev":r["dev"][:1] or "?","fail":0,"faq":0,"fold":0,"start":0}
    if s.get("test"): continue
    e=r["ev"]
    if e in FORM: s["form"]=1
    if e in ("form_start","checkout_contact_started"): s["start"]=1
    if e in PAY: s["pay"]=1; s["form"]=1
    if e=="video_play": s["video"]=1
    if e=="cta_click": s["cta"]=1
    if e=="faq_open": s["faq"]=1
    if e=="fold_open": s["fold"]=1
    if e=="checkout_failed": s["fail"]=1
    s["sec"]=max(s["sec"],num(r["sec_on_page"])); s["maxsec"]=max(s["maxsec"],num(r["max_section"]),num(r["section"]) if e=="section" else 0); s["scroll"]=max(s["scroll"],num(r["max_scroll_pct"]))
for sid,s in S.items():
    if not s.get("test") and sid in BUY: s["buy"]=1; s["pay"]=1; s["form"]=1
for s in S.values():
    if not s.get("test"): s["stop"]=1 if (s["sec"]>=10 or s["maxsec"]>=2) else 0
SS={k:v for k,v in S.items() if not v.get("test") and v["var"] in SALES_V}
P24T=datetime(2026,11,15); P24L="p24 (בדיקות P24, מ-15.11)"
for v in SS.values():
    if v["ad"]=="p24" and v["t"]>=P24T: v["ad"]=P24L
# מילון המודעות
ADA={}
for l in open(ADF,encoding="utf8").read().replace("\r","").split("\n")[1:]:
    a=l.split("\t")
    if len(a)>4 and a[0].strip(): ADA[a[0].strip().lower()]={"desc":a[1].strip(),"fmt":a[2].strip(),"camp":a[3].strip(),"aud":a[4].strip(),"status":a[5].strip() if len(a)>5 else ""}
# הוצאה
SP=defaultdict(float)
for l in open(SPF,encoding="utf8").read().replace("\r","").split("\n")[1:]:
    a=l.split("\t")
    if len(a)<2 or not a[0].strip(): continue
    try: SP[(a[0].split("|")[0].strip(),(a[0].split("|",1)[1].strip().lower() if "|" in a[0] else ""))]+=float(a[1])
    except Exception: pass
for (d,k) in list(SP):
    if k=="p24" and d>="2026-11-15": SP[(d,P24L)]+=SP.pop((d,k))
OVR={"p25":1780.0,"p24":838.73+27.09,"t9_motivation_b":101.51}  # סכומים כוללים מהתקופה שלפני המאגר (ראשי 15.11)
def ad_spend(ad):
    s=sum(v for (d,k),v in SP.items() if k==ad)
    return s+OVR.get(ad,0.0)
def aff_spend(f): return sum(v for (d,k),v in SP.items() if k and not k.startswith("aff_") and f in k and len(f)>2)+sum(v for (d,k),v in SP.items() if k==("aff_"+f) or k.startswith("aff_"+f+"_"))
BEN_TOTAL=sum(v for (d,k),v in SP.items() if k=="")
def agg(L):
    P=defaultdict(lambda:defaultdict(int)); secs=[]
    for s in L:
        o=P[s["vid"]]
        for k in ("form","pay","buy","stop","video","cta","start","fail","faq","fold"): o[k]|=s[k]
        secs.append(s["sec"])
    n=len(P); out={k:sum(o[k] for o in P.values()) for k in ("form","pay","buy","stop","video","cta","start","fail","faq","fold")}; out["n"]=n
    out["med"]=statistics.median(secs) if secs else 0
    return out
def pct(a,b): return "%.0f%%"%(100.0*a/b) if b else "-"
def per(sp,n): return "-" if not sp else ("אין" if not n else "%.0f"%(sp/n))
def f0(v): return "%.0f"%v
print("# מ87 - מחקר מנגנון מכירות לינואר: נתוני האתר (חלק הבנייה)")
print("נוצר %s (שעון ישראל). נתונים: גיליון האירועים %s עד %s; מאגר ההוצאות; מילון המודעות. ספירה לפי מכשיר (vid), שיוך לפי הכניסה הראשונה של הביקור. בלי בדיקות פנימיות, סריקות Meta וסורק המייל. בלי פרטים של לידים."%(NOW.strftime("%d.%m.%Y %H:%M"),min(r["t"] for r in R).strftime("%d.%m"),max(r["t"] for r in R).strftime("%d.%m")))
T=agg(SS.values())
print("\nסה\"כ בדפי המכירה: אנשים %d, עצרו %s, ראו טופס %d (%s), הגיעו לתשלום %d (%s), רכישות מאומתות %d (%s מהאנשים, %s ממי שהגיע לתשלום). רכישות מאומתות בלי ביקור משויך: %d."%(T["n"],pct(T["stop"],T["n"]),T["form"],pct(T["form"],T["n"]),T["pay"],pct(T["pay"],T["n"]),T["buy"],"%.2f%%"%(100.0*T["buy"]/T["n"]) if T["n"] else "-",pct(T["buy"],T["pay"]),len([b for b in BUY if b not in SS])))
# ---------- חלק 1
print("\n## חלק 1 - המשפך באתר לפי מודעה (כל התקופה)\n")
HEAD="| %s | קהל | פורמט | הוצאה ₪ | אנשים | עצרו | ראו טופס | הגיעו לתשלום | רכישות | ₪ לכניסה | ₪ להגעה לתשלום | ₪ לרכישה |"; SEP="|---|---|---|---|---|---|---|---|---|---|---|---|"
ben=[s for s in SS.values() if not s["aff"]]; affs=[s for s in SS.values() if s["aff"]]
G=defaultdict(list)
for s in ben: G[s["ad"]].append(s)
def aud(ad,camp):
    v=ADA.get(ad,{}).get("aud","")
    if v:
        if "מעבדה" in v: return "קר (מעבדה)"
        if "חם" in v and "קר" not in v: return "חם"
        if "קר" in v: return "קר"
        return v
    c=camp.lower()
    if "warm" in c: return "חם"
    if re.search(r"cold|lab|(^|[/ _])ic([/ _]|$)",c): return "קר"
    return "?"
rows=[]
for ad,L in G.items():
    n=agg(L); sp=ad_spend(ad); cc=Counter(s["camp"] for s in L); a=ADA.get(ad,{})
    rows.append((n["buy"],n["pay"],n["n"],ad,"| %s <small>(%s)</small> | %s | %s | %s | %d | %s | %d | %d | %d | %s | %s | %s |"%(ad,", ".join("%s: %d"%(c,v) for c,v in cc.most_common(2)),aud(ad,cc.most_common(1)[0][0]),a.get("fmt","?"),f0(sp) if sp else "-",n["n"],pct(n["stop"],n["n"]),n["form"],n["pay"],n["buy"],per(sp,n["n"]),per(sp,n["pay"]),per(sp,n["buy"]))))
print("### התנועה של בן - לפי מודעה (utm_content)\n"); print(HEAD%"מודעה (קמפיינים: אנשים)"); print(SEP)
big=[r for r in rows if r[2]>=20 or r[1]>0 or r[0]>0]; small=[r for r in rows if r not in big]
for r in sorted(big,key=lambda x:(-x[0],-x[1],-x[2])): print(r[4])
if small:
    L=[s for r in small for s in G[r[3]]]; n=agg(L); sp=sum(ad_spend(r[3]) for r in small)
    print("| שאר המודעות <small>(%d, כל אחת פחות מ-20 אנשים ובלי תשלום)</small> | | | %s | %d | %s | %d | %d | %d | %s | %s | %s |"%(len(small),f0(sp) if sp else "-",n["n"],pct(n["stop"],n["n"]),n["form"],n["pay"],n["buy"],per(sp,n["n"]),per(sp,n["pay"]),per(sp,n["buy"])))
nb=agg(ben); alloc=sum(ad_spend(r[3]) for r in rows)
print("| **סה\"כ בן** <small>(הוצאה: סה\"כ יומי במאגר %s ₪ + סכומים מלפני המאגר; לפי מודעה מוקצה %s ₪)</small> | | | %s | %d | %s | %d | %d | %d | %s | %s | %s |"%(f0(BEN_TOTAL),f0(alloc),f0(BEN_TOTAL+sum(OVR.values())),nb["n"],pct(nb["stop"],nb["n"]),nb["form"],nb["pay"],nb["buy"],per(BEN_TOTAL+sum(OVR.values()),nb["n"]),per(BEN_TOTAL+sum(OVR.values()),nb["pay"]),per(BEN_TOTAL+sum(OVR.values()),nb["buy"])))
print("\n### לפי קמפיין\n"); print("| קמפיין | אנשים | עצרו | ראו טופס | הגיעו לתשלום | רכישות | המרה לתשלום | המרה לרכישה |"); print("|---|---|---|---|---|---|---|---|")
G2=defaultdict(list)
for s in ben: G2[s["camp"]].append(s)
for c,L in sorted(G2.items(),key=lambda kv:(-agg(kv[1])["buy"],-agg(kv[1])["n"])):
    n=agg(L)
    if n["n"]<10 and not n["pay"]: continue
    print("| %s | %d | %s | %d | %d | %d | %s | %s |"%(c,n["n"],pct(n["stop"],n["n"]),n["form"],n["pay"],n["buy"],pct(n["pay"],n["n"]),"%.2f%%"%(100.0*n["buy"]/n["n"]) if n["n"] else "-"))
print("\n### משווקים (aff)\n"); print("| משווק | הוצאה ₪ | אנשים | עצרו | ראו טופס | הגיעו לתשלום | רכישות | ₪ לכניסה | ₪ לרכישה |"); print("|---|---|---|---|---|---|---|---|---|")
G3=defaultdict(list)
for s in affs: G3[s["aff"]].append(s)
for f,L in sorted(G3.items(),key=lambda kv:(-agg(kv[1])["buy"],-agg(kv[1])["n"])):
    n=agg(L); sp=aff_spend(f)
    print("| %s | %s | %d | %s | %d | %d | %d | %s | %s |"%(f,f0(sp) if sp else "-",n["n"],pct(n["stop"],n["n"]),n["form"],n["pay"],n["buy"],per(sp,n["n"]),per(sp,n["buy"])))
na=agg(affs); print("| **סה\"כ משווקים** | | %d | %s | %d | %d | %d | | |"%(na["n"],pct(na["stop"],na["n"]),na["form"],na["pay"],na["buy"]))
print("\n### לפי קהל ומכשיר\n"); print("| חתך | אנשים | עצרו | ראו טופס | הגיעו לתשלום | רכישות |"); print("|---|---|---|---|---|---|")
for lab,f in (("חם",lambda s:aud(s["ad"],s["camp"])=="חם" and not s["aff"]),("קר",lambda s:aud(s["ad"],s["camp"]).startswith("קר") and not s["aff"]),("משווקים",lambda s:bool(s["aff"])),("אורגני/מייל/אחר (בלי קמפיין ממומן)",lambda s:not s["aff"] and aud(s["ad"],s["camp"])=="?"),("נייד",lambda s:s["dev"]=="m"),("מחשב",lambda s:s["dev"]=="d")):
    n=agg([s for s in SS.values() if f(s)]); print("| %s | %d | %s | %d | %d | %d |"%(lab,n["n"],pct(n["stop"],n["n"]),n["form"],n["pay"],n["buy"]))
# ---------- חלק 2
print("\n## חלק 2 - הדף לפי גרסה: איפה נוטשים\n")
VN={"a":"a - הדף הארוך המקורי","a5":"a5 - גרסה 5 הארוכה","a5v6":"a5v6 - ארוך, גרסה 6","a5v7":"a5v7 - ארוך, גרסה 7","pr2":"pr2 - דף פרימיום/סיפור","a5s":"a5s - הדף הקצר גרסה 1","a5s2":"a5s2 - הדף הקצר גרסה 2 (הנוכחי)"}
print("| גרסה | אנשים | נטשו בפתיחה (לא עברו מקטע 1) | חציון שניות פעילות | הגיעו למקטע 3+ | הפעילו וידאו | לחצו כפתור קנייה | פתחו שאלה/קיפול | ראו טופס | התחילו למלא | הגיעו לתשלום | תשלום נכשל | רכישות | רכישה מהגעה לתשלום |"); print("|"+"---|"*14)
VG=defaultdict(list)
for s in SS.values(): VG[s["var"]].append(s)
for v,L in sorted(VG.items(),key=lambda kv:-len(kv[1])):
    if len(L)<30: continue
    n=agg(L); P={}
    for s in L: P[s["vid"]]=max(P.get(s["vid"],0),s["maxsec"])
    bounce=sum(1 for m in P.values() if m<2); deep=sum(1 for m in P.values() if m>=3)
    print("| %s | %d | %s | %.0f | %s | %s | %s | %s | %s | %s | %s | %d | %d | %s |"%(VN.get(v,v),n["n"],pct(bounce,n["n"]),n["med"],pct(deep,n["n"]),pct(n["video"],n["n"]),pct(n["cta"],n["n"]),pct(n["faq"]+n["fold"],n["n"]),pct(n["form"],n["n"]),pct(n["start"],n["n"]),pct(n["pay"],n["n"]),n["fail"],n["buy"],pct(n["buy"],n["pay"])))
print("\n### הגעה לכל מקטע (אחוז מהאנשים שהגיעו למקטע, לפי אירועי section; שם המקטע מהדף)\n")
for v in ("a5s2","a5s","a5v6","pr2","a"):
    L=VG.get(v,[])
    if len(L)<30: continue
    sids={sid for sid,s in SS.items() if s["var"]==v}; vids={}
    names={}; reach=defaultdict(set)
    for r in R:
        if r["sid"] in sids and r["ev"]=="section":
            k=int(num(r["section"]));
            if k: reach[k].add(SS[r["sid"]]["vid"]); names.setdefault(k,r["name"])
    n=len({s["vid"] for s in L})
    print("**%s** (%d אנשים): "%(VN.get(v,v),n)+" → ".join("%d %s %s"%(k,("(%s)"%names[k]) if names.get(k) else "",pct(len(reach[k]),n)) for k in sorted(reach) if k<=16))
    # הנטישה הגדולה: ירידה בין מקטעים עוקבים
    ks=sorted(k for k in reach if k<=16); drops=[]
    prev=n
    for k in ks:
        cur=len(reach[k]); drops.append((prev-cur,k,names.get(k,""))); prev=cur
    drops.sort(reverse=True)
    print("  הנפילות הגדולות: "+"; ".join("לפני מקטע %d (%s): -%d אנשים"%(k,nm,d) for d,k,nm in drops[:3]))
# ---------- חלק 3
print("\n## חלק 3 - ציון משוקלל לכל מודעה (עצירה, צפייה, לחיצה, תשלום, רכישה)\n")
print("רק מודעות ממומנות של בן (עם הוצאה או במילון המודעות). תנועה אורגנית (קישור בביו, ManyChat, בלי מודעה) מופיעה בחלק 1 בלבד - היא קהל שכבר מכיר, לא מודעה.")
print("השיטה: לכל מודעה עם 20+ אנשים - שיעור עצירה (10+ שניות פעיל או מקטע 2), הפעלת וידאו, לחיצה על כפתור קנייה, הגעה לתשלום ורכישה, כל אחד מכווץ לממוצע הכללי לפי גודל המדגם (k=30 אנשים), ומנורמל לממוצע (1.00 = ממוצע כל המודעות). משקלים: עצירה 15%, צפייה 15%, לחיצה 25%, תשלום 25%, רכישה 20%. כ-10 רכישות בסך הכול - הציון מדבר על מעורבות ולא על מכירה; הרכישה נספרת אבל לא מכריעה.")
W={"stop":.15,"video":.15,"cta":.25,"pay":.25,"buy":.20}; K=30.0
base={k:(T[k]*1.0/T["n"]) for k in W}
COMP={}
if COMPF:
    CH=None
    for l in open(COMPF,encoding="utf8").read().replace("\r","").split("\n"):
        a=l.split("\t")
        if CH is None: CH=[x.strip().lower() for x in a]; continue
        if len(a)>=2 and a[0].strip(): COMP[a[0].strip().lower()]=dict(zip(CH,[x.strip() for x in a]))
COMPKEYS=[("hook","הוק"),("message","מסר"),("length","אורך"),("cta","קריאה לפעולה"),("price","מחיר בסרטון"),("proof","הוכחה בסרטון")]
META={}
if METAF:
    H=None
    for l in open(METAF,encoding="utf8").read().replace("\r","").split("\n"):
        a=l.split("\t")
        if H is None: H=[x.strip().lower() for x in a]; continue
        if len(a)>=2 and a[0].strip(): META[a[0].strip().lower()]=dict(zip(H,[x.strip() for x in a]))
print("\n| מודעה | קהל | פורמט | אנשים | עצירה | צפייה | לחיצה | תשלום | רכישות | ציון | %s%s |"%("הוק / מסר / אורך / קריאה לפעולה / מחיר / הוכחה (עריכה)" if COMP else "מרכיבי העריכה","| Meta: צפיות 3 שנ' / ThruPlay / CTR" if META else ""))
print("|"+"---|"*(11+(1 if META else 0)))
scored=[]
def is_ad(ad): return ad_spend(ad)>0 or (ad in ADA and ADA[ad].get("fmt","") not in ("לא מודעה",)) and ad not in ("(בלי מודעה)","link_in_bio","mc_default","new_follower_v2")
for ad,L in G.items():
    n=agg(L)
    if n["n"]<20 or not is_ad(ad): continue
    sc=0.0; parts={}
    for k,w in W.items():
        rate=(n[k]+K*base[k])/(n["n"]+K); parts[k]=rate/base[k] if base[k] else 0; sc+=w*parts[k]
    scored.append((sc,ad,n,parts))
for sc,ad,n,parts in sorted(scored,reverse=True):
    a=ADA.get(ad,{}); c=COMP.get(ad,{}); m=META.get(ad,{})
    comp=" / ".join(c.get(k,"") or "-" for k,_ in COMPKEYS)+(" (%s)"%c["video"] if c.get("video") else "") if c else "-"
    meta=(" | %s / %s / %s"%(m.get("views3s","-"),m.get("thruplay","-"),m.get("ctr","-"))) if META else ""
    print("| %s | %s | %s | %d | %s (%.2f) | %s (%.2f) | %s (%.2f) | %s (%.2f) | %d (%.2f) | **%.2f** | %s%s |"%(ad,aud(ad,L[0]["camp"]),a.get("fmt","?"),n["n"],pct(n["stop"],n["n"]),parts["stop"],pct(n["video"],n["n"]),parts["video"],pct(n["cta"],n["n"]),parts["cta"],pct(n["pay"],n["n"]),parts["pay"],n["buy"],parts["buy"],sc,comp,meta))
print("\n### לפי מרכיב (ממוצע הציון של המודעות בקבוצה, משוקלל באנשים)\n")
def grp(key,lab):
    Gc=defaultdict(list)
    for sc,ad,n,parts in scored:
        v=key(ad)
        if v: Gc[v].append((sc,n["n"],n["buy"],n["pay"]))
    if not Gc: return
    print("**%s**: "%lab+"; ".join("%s - ציון %.2f (%d מודעות, %d אנשים, %d לתשלום, %d רכישות)"%(v,sum(s*w for s,w,_,_ in L)/sum(w for _,w,_,_ in L),len(L),sum(w for _,w,_,_ in L),sum(p for _,_,_,p in L),sum(b for _,_,b,_ in L)) for v,L in sorted(Gc.items(),key=lambda kv:-sum(s*w for s,w,_,_ in kv[1])/sum(w for _,w,_,_ in kv[1]))))
grp(lambda ad:ADA.get(ad,{}).get("fmt",""),"פורמט (מילון המודעות)")
grp(lambda ad:aud(ad,G[ad][0]["camp"]),"קהל")
if COMP:
    for k,lab in COMPKEYS: grp(lambda ad,k=k:COMP.get(ad,{}).get(k,""),lab+" (פירוק העריכה)")
    miss=[ad for _,ad,_,_ in scored if ad not in COMP]
    if miss: print("\nבלי פירוק (לא סרטון או לא במיפוי): "+", ".join(sorted(miss)))
else:
    print("\nהוק, מסר, אורך וקריאה לפעולה: ממתין לפירוק של העריכה (קובץ components.tsv: ad, hook, message, format, length, cta - שורה לכל utm_content). כשיגיע, הסקריפט מצרף אותו ומחשב ציון לכל ערך.")
if not META: print("נתוני Meta (עצירה בפיד, צפיות 3 שניות, ThruPlay, CTR): ממתין לייצוא של הממומן (קובץ meta.tsv: ad, impressions, views3s, thruplay, clicks, ctr, spend - שורה לכל utm_content). כשיגיע, הסקריפט מצרף אותו לטבלה.")
