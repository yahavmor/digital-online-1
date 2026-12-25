import json
SID="19bPH7W1Rh9NSI03JKnhE6r9L0yW5L7-f68uE12f4OXY"
# ---- lookup tab
assets=[("g%d"%i,"קבוצת פייסבוק %d"%i) for i in range(1,22)]+[
 ("ig1","סטורי באינסטגרם"),("ig2","אינסטגרם - מכירות"),("ig3","פוסט באינסטגרם"),
 ("li1","לינקדאין - פוסט"),("li2","לינקדאין - משרה"),
 ("jb1","שירות התעסוקה"),("jb2","אינדיד"),("jb3","אולג'ובס"),("jb4","דרושים IL"),
 ("wa1","וואטסאפ - קבוצות"),("wa2","וואטסאפ - סטטוס"),("fp1","דף הפייסבוק"),("rf1","המלצה של משווק"),
 ("em1","רשימת דיוור"),("tg1","טלגרם"),("cm1","קהילת מכירות"),("ad1","מודעה ממומנת")]
vers=[("a","נוסח בן"),("b","נוסח 2"),("c","נוסח 3"),("d","היזם"),("e","בלי שיחות קרות"),("f","סיפור הצמיחה")]
legacy=[("g1","קבוצת פייסבוק 1 (g1)","נוסח בן (a)"),("g2","קבוצת פייסבוק 2 (g2)","נוסח 2 (b)"),("g3","קבוצת פייסבוק 3 (g3)","נוסח 3 (c)"),
        ("ig","אינסטגרם (ig, קוד ישן)","-"),("ad","מודעה (ad, קוד ישן)","-")]
NA=len(assets)  # 38 -> rows 2..39
rows=[["קוד נכס","נכס","","אות נוסח","נוסח","","קוד ישן","נכס","נוסח","","פורמט: קוד נכס (אותיות ומספר) ואחריו אות נוסח a-f, למשל g9d. קוד שלא בטבלה: נכס \"לא בטבלה\", נוסח \"-\". ראשי 25.12 (לפי הצ'אט האורגני)."]]
for i in range(max(NA,len(vers),len(legacy))):
    r=["",""]
    if i<NA: r=[assets[i][0],assets[i][1]]
    r+=[""]
    r+=[vers[i][0],vers[i][1]] if i<len(vers) else ["",""]
    r+=[""]
    r+=list(legacy[i]) if i<len(legacy) else ["","",""]
    rows.append(r)
lookup_rows=rows
# ---- candidate columns W/X (bounded arrayformula; no spill below the last data row so Make's append stays right)
N='MAX(IFERROR(FILTER(ROW(A:A),A:A<>""),1))'
V='LOWER(TRIM(V2:INDEX(V:V,%s)))'%N
A_RNG='קודים!$A$2:$B$%d'%(NA+1); L_RNG='קודים!$G$2:$I$%d'%(len(legacy)+1); D_RNG='קודים!$D$2:$E$%d'%(len(vers)+1)
RX='"^[a-z]+[0-9]+[a-f]$"'
base='REGEXREPLACE(%s,"[a-f]$","")'%V
asset_expr='IF(%s="","בלי קוד",IFERROR(VLOOKUP(%s,%s,2,FALSE),IF(REGEXMATCH(%s,%s),IFERROR(VLOOKUP(%s,%s,2,FALSE)&" ("&%s&")","לא בטבלה"),"לא בטבלה")))'%(V,V,L_RNG,V,RX,base,A_RNG,base)
ver_expr='IF(%s="","-",IFERROR(VLOOKUP(%s,%s,3,FALSE),IF(REGEXMATCH(%s,%s)*ISNUMBER(MATCH(%s,%s,0)),IFERROR(VLOOKUP(RIGHT(%s,1),%s,2,FALSE)&" ("&RIGHT(%s,1)&")","-"),"-")))'%(V,V,L_RNG,V,RX,base,'קודים!$A$2:$A$%d'%(NA+1),V,D_RNG,V)
W1='=IF(%s<2,"נכס",{"נכס";ARRAYFORMULA(%s)})'%(N,asset_expr)
X1='=IF(%s<2,"נוסח",{"נוסח";ARRAYFORMULA(%s)})'%(N,ver_expr)
# ---- summary tab
M='מועמדים!'
helper_tpl=('=IFERROR(SORTN(FILTER({'
 'ARRAYFORMULA(IFERROR(DATE(VALUE(REGEXEXTRACT(%sA2:A,"^\\d{1,2}\\.\\d{1,2}\\.(\\d{4})")),VALUE(REGEXEXTRACT(%sA2:A,"^\\d{1,2}\\.(\\d{1,2})\\.")),VALUE(REGEXEXTRACT(%sA2:A,"^(\\d{1,2})\\."))),0)),'
 'ARRAYFORMULA(IF(REGEXREPLACE(TO_TEXT(%sC2:C),"\\D","")<>"",REGEXREPLACE(TO_TEXT(%sC2:C),"\\D",""),IF(%sS2:S<>"",TO_TEXT(%sS2:S),"r"&ROW(%sA2:A)))),'
 'ARRAYFORMULA(IFERROR(VALUE(%sM2:M),0)),%sU2:U,%sW2:W,%sX2:X},%sA2:A<>"",%sT2:T<>"בדיקה"),9^9,2,2,TRUE),"")')
helper=helper_tpl%tuple([M]*helper_tpl.count('%s'))
D7='">="&(TODAY()-6)'
def section(first,last,col):  # col = $X (asset) or $Y (version); rows first..last
    rg='A%d:A%d'%(first,last); B='B%d:B%d'%(first,last); D='D%d:D%d'%(first,last); F='F%d:F%d'%(first,last); H='H%d:H%d'%(first,last)
    c=lambda extra='': 'COUNTIFS(%s$2:%s,%s%s)'%(col,col,rg,extra)
    s=lambda extra='': 'SUMIFS($V$2:$V,%s$2:%s,%s%s)'%(col,col,rg,extra)
    w=lambda val: 'COUNTIFS(%s$2:%s,%s,$W$2:$W,"%s")'%(col,col,rg,val)
    return [ '=ARRAYFORMULA(%s)'%c(',$T$2:$T,'+D7),
      '=ARRAYFORMULA(IF(%s=0,"-",ROUND(%s/%s,1)))'%(B,s(',$T$2:$T,'+D7),B),
      '=ARRAYFORMULA(%s)'%c(',$T$2:$T,'+D7+',$V$2:$V,">=9"'),
      '=ARRAYFORMULA(IF(%s=0,"-",%s/%s))'%(B,D,B),
      '=ARRAYFORMULA(%s)'%c(),
      '=ARRAYFORMULA(IF(%s=0,"-",ROUND(%s/%s,1)))'%(F,s(),F),
      '=ARRAYFORMULA(%s)'%c(',$V$2:$V,">=9"'),
      '=ARRAYFORMULA(IF(%s=0,"-",%s/%s))'%(F,H,F),
      '=ARRAYFORMULA(%s+%s+%s)'%(w("שיחה התקיימה - מתאים"),w("לא מתאים"),w("התקבל")),
      '=ARRAYFORMULA(%s)'%w("שיחה התקיימה - מתאים"), '=ARRAYFORMULA(%s)'%w("לא מתאים"), '=ARRAYFORMULA(%s)'%w("התקבל"), '=ARRAYFORMULA(%s)'%w("לא ענה")]
def total(first,last):
    S=lambda L:'=SUM(%s%d:%s%d)'%(L,first,L,last)
    return ['סה"כ',S('B'),'=IF(B{t}=0,"-",ROUND(SUMIFS($V$2:$V,$T$2:$T,{d})/B{t},1))',S('D'),'=IF(B{t}=0,"-",D{t}/B{t})',S('F'),'=IF(F{t}=0,"-",ROUND(SUM($V$2:$V)/F{t},1))',S('H'),'=IF(F{t}=0,"-",H{t}/F{t})',S('J'),S('K'),S('L'),S('M'),S('N')]
hdr=["","7 ימים: מועמדים","7 ימים: ניקוד ממוצע (מתוך 13)","7 ימים: 9 ומעלה","7 ימים: אחוז 9+","מצטבר: מועמדים","מצטבר: ניקוד ממוצע (מתוך 13)","מצטבר: 9 ומעלה","מצטבר: אחוז 9+","שיחות: הגיעו לשיחה","שיחה - מתאים","לא מתאים","התקבל","לא ענה"]
vf,vl=5,11; af,al=16,16+NA+4-1; mh=al+4; mf=mh+1; ml=mf+NA+4-1
sm=[]
sm.append(["סיכום לפי נוסח ולפי נכס (ב174). בלי רשומות בדיקה, בלי כפילויות לפי טלפון (נספרת הרשומה הראשונה לכל טלפון). 7 ימים = היום ו-6 הימים שלפניו. ניקוד מתוך 13, 9 ומעלה = מתאים. השיחות לפי עמודה \"תוצאת שיחה\" בלשונית המועמדים.",
           '="עודכן: "&TEXT(NOW(),"dd.mm.yyyy hh:mm")'])
sm.append([])
sm.append(["לפי נוסח"]); h=list(hdr); h[0]="נוסח"; sm.append(h)
r=['=ARRAYFORMULA(קודים!E2:E%d&" ("&קודים!D2:D%d&")")'%(len(vers)+1,len(vers)+1)]+section(vf,vl,'$Y'); sm.append(r)
for i in range(len(vers)-1): sm.append([])
sm.append(["-"])
t=total(vf,vl); sm.append([x.format(t=vl+1,d=D7) if isinstance(x,str) else x for x in t])
sm.append([])
sm.append(["לפי נכס"]); h=list(hdr); h[0]="נכס"; sm.append(h)
r=['=ARRAYFORMULA(קודים!B2:B%d&" ("&קודים!A2:A%d&")")'%(NA+1,NA+1)]+section(af,al,'$X'); sm.append(r)
for i in range(NA-1): sm.append([])
for lab in ["אינסטגרם (ig, קוד ישן)","מודעה (ad, קוד ישן)","לא בטבלה","בלי קוד"]: sm.append([lab])
t=total(af,al); sm.append([x.format(t=al+1,d=D7) if isinstance(x,str) else x for x in t])
sm.append([])
sm.append(["מועמדים לפי נכס ונוסח (מצטבר)"])
sm.append(["נכס",'=TRANSPOSE(A%d:A%d)'%(vf,vl)])
r=['=A%d:A%d'%(af,al)]+['=ARRAYFORMULA(COUNTIFS($X$2:$X,$A%d:$A%d,$Y$2:$Y,%s$%d))'%(mf,ml,L,mh) for L in "BCDEFGH"]; sm.append(r)
print('len',len(sm),'mf',mf); assert len(sm)==mf
helper_hdr=["עזר (לא לערוך): תאריך","מפתח טלפון","ניקוד","תוצאת שיחה","נכס","נוסח"]
body={"valueInputOption":"USER_ENTERED","data":[
 {"range":"קודים!A1","values":lookup_rows},
 {"range":"מועמדים!W1:X1","values":[[W1,X1]]},
 {"range":"סיכום לפי נוסח!A1","values":sm},
 {"range":"סיכום לפי נוסח!T1","values":[helper_hdr,[helper]]},
]}
json.dump(body,open("values.json","w"),ensure_ascii=False)
print(len(json.dumps(body,ensure_ascii=False)), "rows:",vf,vl,af,al,mh,mf,ml)
print(W1[:300]); print(helper[:200])
