#!/usr/bin/env python3
# ב169 - תכשיטי סיני: דפים מקדימים לגוגל (טיוטות לבדיקה, לא מקושרים, הטופס לא שולח).
# גרסה 2 (ראשי 21.12 09:35, בקשות בן): דף קצר וממיר - מעט מידע, הרבה רצון לפנות.
#  מסך ראשון במובייל בלי גלילה: תמונה (מקום שמור), כותרת, שורה אחת (ההצעה), כפתורים (פרטים / וואטסאפ / חיוג).
#  מתחת להצעה: "כל הפרטים בשיחה קצרה איתנו" + קישור קטן "תנאי ההטבה" (נוסח ממלי - מקום שמור).
#  טופס: שם וטלפון בלבד + הכפתור והשורה מהתדריך. 3 שורות אמון קצרות "לאישור מלי". עד 3 תמונות. פס תחתון קבוע: וואטסאפ + חיוג.
#  מדידה לכל פעולה (track): form_submit, wa_click, call_click - בטיוטה רק dataLayer/console; TRACK_HOOK ריק עד "מאשר".
# ראשי 21.12 09:50: בתחתית כל דף שורה אחת - שם העסק, כתובת (מקום שמור) וקישור למדיניות פרטיות (privacy.html, "לאישור מלי").
# גרסה 3 (21.12 12:30, האסטרטגיה החדשה של בן: גוגל מוביל, מטא לרימרקטינג למבקרי הדפים):
#  - שני דפים נוספים יוצאים מההקפאה: פינוק עצמי לנשים (sinai_selfgift) ומתנה לאישה (sinai_gift) - עם מקומות שמורים
#    למוצרים, מחירים ותמונות אמיתיים ממלי. בלי מוצרים, מחירים, מבצעים או ביקורות מומצאים.
#  - בכל הדפים: מקום לפיקסל של מטא (META_PIXEL_ID) ולתג של גוגל (GOOGLE_TAG_ID). ריקים = לא נטען כלום.
#    כשיוזנו: PageView/page_view בטעינה, Lead/generate_lead בשליחת הטופס, Contact/contact בלחיצה על וואטסאפ או חיוג.
#  - כפתורי וואטסאפ וחיוג בראש כל דף (ובפס התחתון) למלי וליהודה: PHONES. שני מספרים = בחירה קטנה (מלי / יהודה);
#    מספר אחד = ישר אליו; אף מספר (טיוטה) = הודעה "המספר יתווסף".
#  - מדיניות הפרטיות: סעיף רימרקטינג ועוגיות (מטא וגוגל, איך מבטלים).
# הרצה: python3 claude/b169/mk_pages.py  -> כותב את 5 הדפים ואת privacy.html לתיקייה הזו.
import os, html, json

HERE = os.path.dirname(os.path.abspath(__file__))

# מקומות שמורים - המספרים ממלי ויהודה (ספרות בלבד, בינלאומי: 9725XXXXXXX). יהב מעביר אחרי הפגישה.
PHONES = {"mali": "", "yehuda": ""}
NAMES = {"mali": "מלי", "yehuda": "יהודה"}
TRACK_HOOK = ""      # ריק בטיוטה. בגרסה הסופית: הוק Make (התראה למלי וליהודה), רק אחרי "מאשר".
META_PIXEL_ID = ""   # מקום שמור - פיקסל מטא של מלי (רימרקטינג). יגיע אחרי הגישות.
GOOGLE_TAG_ID = ""   # מקום שמור - תג גוגל (G-XXXX או AW-XXXX). יגיע אחרי הגישות.
WA_MSG = "היי, הגעתי מהדף של {what} ואשמח לפרטים"

PAGES = {
    "sinai_engagement.html": {
        "slug": "engagement",
        "title": "טבעת אירוסין | תכשיטי סיני",
        "kicker": "טבעות אירוסין · בורסת היהלומים",
        "h1": "הטבעת שתלווה את הרגע החשוב בחייכם.",
        "offer": "סקיצה אישית לפני הייצור + ניקוי ושינוי מידה חינם לכל החיים.",
        "has_offer": True,
        "img": "תמונה אמיתית של טבעת אירוסין (ממלי)",
        "what": "טבעות האירוסין",
        "cta": "אני רוצה לקבל את ההטבה ולצפות בטבעות",
        "gallery": ["טבעת 1", "טבעת 2", "טבעת 3"],
    },
    "sinai_engagement_price.html": {
        "slug": "engagement-price",
        "title": "טבעת אירוסין בתקציב שלכם | תכשיטי סיני",
        "kicker": "טבעות אירוסין · בורסת היהלומים",
        "h1": "טבעת אירוסין מרשימה, בתקציב שמתאים לכם.",
        "offer": "התאמה אישית והצעת מחיר: 2-3 כיוונים בתקציב שלכם, לפני שמגיעים.",
        "has_offer": True,
        "img": "תמונה אמיתית של טבעת אירוסין (ממלי)",
        "what": "טבעת אירוסין בתקציב",
        "cta": "אני רוצה לקבל את ההטבה ולצפות בטבעות",
        "gallery": ["טבעת 1", "טבעת 2", "טבעת 3"],
    },
    "sinai_wedding.html": {
        "slug": "wedding",
        "title": "טבעות נישואין | תכשיטי סיני",
        "kicker": "טבעות נישואין · בורסת היהלומים",
        "h1": "שתי טבעות. התחלה אחת.",
        "offer": "הטבה ברכישת זוג טבעות נישואין, לזוגות שמשאירים פרטים בדף.",
        "has_offer": True,
        "img": "תמונה אמיתית של זוג טבעות נישואין (ממלי)",
        "what": "טבעות הנישואין",
        "cta": "אני רוצה לקבל את ההטבה ולצפות בטבעות",
        "gallery": ["טבעת 1", "טבעת 2", "טבעת 3"],
    },
    # גרסה 3 - יצאו מההקפאה. ההצעה, המוצרים, המחירים והתמונות: רק ממלי.
    "sinai_selfgift.html": {
        "slug": "self-gift",
        "title": "תכשיט לעצמך | תכשיטי סיני",
        "kicker": "תכשיטים לנשים · בורסת היהלומים",
        "h1": "התכשיט שאת קונה לעצמך.",
        "offer": "ההצעה לדף הזה (אם תהיה) - נוסח ממלי, מקום שמור.",
        "has_offer": False,
        "img": "תמונה אמיתית של תכשיט מהסדנה (ממלי)",
        "what": "התכשיטים לנשים",
        "cta": "אני רוצה לראות את הדגמים ולקבל פרטים",
        "gallery": ["תכשיט 1", "תכשיט 2", "תכשיט 3"],
        "products": True,
    },
    "sinai_gift.html": {
        "slug": "gift",
        "title": "מתנה לאישה | תכשיטי סיני",
        "kicker": "מתנה לאישה · בורסת היהלומים",
        "h1": "מתנה שהיא תזכור. אנחנו נעזור לבחור.",
        "offer": "ההצעה לדף הזה (אם תהיה) - נוסח ממלי, מקום שמור.",
        "has_offer": False,
        "img": "תמונה אמיתית של תכשיט מתנה (ממלי)",
        "what": "המתנות לאישה",
        "cta": "עזרו לי לבחור מתנה",
        "gallery": ["תכשיט 1", "תכשיט 2", "תכשיט 3"],
        "products": True,
    },
}

NO_COMMIT = "ללא התחייבות לרכישה. נחזור אליכם להתאמה אישית."
APPROVE = "לאישור מלי"
BIZ = "תכשיטי סיני"
ADDRESS = "בורסת היהלומים, רמת גן (כתובת מלאה - לאישור מלי)"
TERMS_PLACEHOLDER = "התנאי העיקרי של ההטבה - נוסח ממלי (מקום שמור). חובה לפי חוק הגנת הצרכן וכללי גוגל."

# 3 שורות אמון קצרות. בלי ותק, תעודות או ביקורות עד שהם מאומתים.
TRUST = [
    "זוג צורפים שמעצב ומייצר בעצמו",
    "ניקוי ושינוי מידה חינם, לכל החיים",
    "מחיר יצרן, פגישה פרטית בבורסה",
]

# מקומות שמורים לדגמים (דפי פינוק עצמי ומתנה). שם, מחיר ותמונה - רק ממלי. לא ממציאים.
PRODUCT_SLOTS = 3

TEMPLATE = """<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700&family=Heebo:wght@400;500;700&display=swap">
<!-- ב169 גרסה 3: מקום לתגי המדידה. המזהים ב-mk_pages.py (META_PIXEL_ID, GOOGLE_TAG_ID); ריקים = לא נטען כלום. -->
<script>
window.SINAI_TAGS={{meta:'{meta_id}', google:'{google_id}'}};
window.dataLayer=window.dataLayer||[];
(function(T){{
  if(T.google){{ /* תג גוגל (Google Ads / GA4) */
    var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id='+T.google; document.head.appendChild(s);
    window.gtag=function(){{window.dataLayer.push(arguments);}}; gtag('js',new Date()); gtag('config',T.google);
  }}
  if(T.meta){{ /* פיקסל מטא - רימרקטינג למבקרי הדף */
    !function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init',T.meta); fbq('track','PageView');
  }}
}})(window.SINAI_TAGS);
</script>
<style>
/* ב169 גרסה 3 - תבנית אחת לכל הדפים. מובייל קודם, מסך ראשון בלי גלילה, פס תחתון קבוע. */
:root{{
  --bg:#f7f3ee; --paper:#fffdfa; --ink:#1f1b17; --muted:#6b625a; --line:#e3d9cd;
  --gold:#9c7a3c; --gold-deep:#7d5f2a; --accent-bg:#f1e7d6; --ok:#2f6b46; --wa:#25855a;
  --display:"Frank Ruhl Libre", "David Libre", Georgia, serif;
  --body:"Heebo", "Assistant", system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);font-size:17px;line-height:1.45}}
body{{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-bottom:calc(76px + env(safe-area-inset-bottom,0px))}}
.wrap{{max-width:560px;margin:0 auto;padding-block:0 24px}}
.draft{{position:sticky;top:0;z-index:5;margin:0 -16px 8px;background:#2b2520;color:#f3e9d8;font-size:12px;text-align:center;padding:5px 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.top{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 8px}}
.kicker{{font-size:12px;letter-spacing:.04em;color:var(--gold-deep);margin:4px 0 6px}}
.img{{aspect-ratio:16/10;max-width:100%;border-radius:14px;background:linear-gradient(145deg,#efe6d8,#e3d6c2);border:1px dashed #cbb58e;display:grid;place-items:center;color:#8a6f3f;font-size:13px;text-align:center;padding:8px;margin:0 0 10px}}
h1{{font-family:var(--display);font-weight:700;font-size:clamp(25px,6.6vw,32px);line-height:1.18;margin:0 0 8px;text-wrap:balance}}
.offer{{margin:0;font-size:17px;font-weight:500}}
.badge{{display:inline-block;vertical-align:middle;font-size:11px;background:#fff;border:1px solid #d9b96f;color:#7d5f2a;border-radius:999px;padding:1px 8px;margin-inline-start:6px}}
.under{{font-size:13px;color:var(--muted);margin:6px 0 12px}}
.under a{{color:var(--gold-deep)}}
.btn{{display:block;width:100%;border:0;border-radius:12px;background:var(--gold);color:#fff;font:700 17px/1.2 var(--body);padding:14px 16px;text-align:center;text-decoration:none;cursor:pointer}}
.btn:active{{background:var(--gold-deep)}}
.btn:focus-visible,input:focus-visible,a:focus-visible,button:focus-visible{{outline:3px solid #c9a86a;outline-offset:2px}}
.ghost{{display:flex;align-items:center;justify-content:center;gap:6px;border:1px solid var(--line);border-radius:12px;padding:11px 8px;background:#fff;color:var(--ink);text-decoration:none;font-weight:500;font-size:15px;min-width:0;cursor:pointer;font-family:var(--body)}}
.ghost.wa{{border-color:#bfe0cf;color:var(--wa)}}
.nocommit{{font-size:13px;color:var(--muted);text-align:center;margin:8px 0 0}}
.card{{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:16px;margin-top:18px}}
.card h2{{font-family:var(--display);font-size:21px;margin:0 0 10px}}
.trust{{list-style:none;margin:0;padding:0;display:grid;gap:8px}}
.trust li{{display:flex;gap:10px;align-items:center;font-size:16px}}
.trust .ic{{flex:0 0 24px;width:24px;height:24px;border-radius:50%;background:var(--accent-bg);color:var(--gold-deep);display:grid;place-items:center;font-weight:700;font-size:13px}}
label{{display:block;font-size:14px;font-weight:500;margin:10px 0 5px}}
input{{width:100%;border:1px solid var(--line);border-radius:12px;background:#fff;font:400 17px var(--body);padding:12px 14px;color:var(--ink)}}
.thanks{{display:none}} .thanks.on{{display:block}} .thanks .ok{{color:var(--ok);font-weight:700;margin:0 0 6px}}
.gallery{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.ph{{aspect-ratio:1/1;max-width:100%;border-radius:12px;background:linear-gradient(145deg,#efe6d8,#e3d6c2);border:1px dashed #cbb58e;display:grid;place-items:center;color:#8a6f3f;font-size:12px;text-align:center;padding:6px}}
.products{{display:grid;gap:10px}}
.prod{{display:grid;grid-template-columns:88px 1fr;gap:12px;align-items:center;border:1px dashed var(--line);border-radius:12px;padding:8px;background:#fff}}
.prod .ph{{aspect-ratio:1/1;border-radius:10px}}
.prod b{{display:block;font-size:16px}} .prod span{{display:block;font-size:14px;color:var(--muted)}}
.prod .price{{color:var(--gold-deep);font-weight:700;margin-top:2px}}
.terms{{display:none;margin-top:8px;font-size:13px;color:var(--muted);background:#fff;border:1px dashed var(--line);border-radius:10px;padding:10px}}
.terms.on{{display:block}}
.toast{{position:fixed;left:50%;bottom:calc(84px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);background:#2b2520;color:#f3e9d8;font-size:13px;padding:8px 14px;border-radius:999px;opacity:0;pointer-events:none;transition:opacity .2s;max-width:90vw;text-align:center;z-index:9}}
.toast.on{{opacity:1}}
.bar{{position:fixed;left:0;right:0;bottom:0;z-index:6;display:grid;grid-template-columns:1fr 1fr;gap:8px;background:rgba(255,253,250,.96);border-top:1px solid var(--line);padding:8px max(16px,env(safe-area-inset-right,0px)) calc(8px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));backdrop-filter:blur(6px)}}
.bar a{{display:flex;align-items:center;justify-content:center;gap:6px;border-radius:12px;padding:12px 8px;text-decoration:none;font-weight:700;font-size:16px}}
.bar .w{{background:var(--wa);color:#fff}} .bar .c{{background:var(--ink);color:#fff}}
/* בחירה: מלי / יהודה */
.sheet{{position:fixed;inset:0;z-index:8;display:none;background:rgba(31,27,23,.45);align-items:flex-end;justify-content:center}}
.sheet.on{{display:flex}}
.sheet .box{{width:100%;max-width:560px;background:var(--paper);border-radius:16px 16px 0 0;padding:14px 16px calc(14px + env(safe-area-inset-bottom,0px))}}
.sheet h3{{margin:0 0 10px;font-size:16px;font-weight:700}}
.sheet .opt{{display:flex;align-items:center;justify-content:space-between;width:100%;border:1px solid var(--line);border-radius:12px;background:#fff;padding:12px 14px;margin-top:8px;font:500 16px var(--body);color:var(--ink);text-decoration:none;cursor:pointer}}
.sheet .x{{display:block;width:100%;border:0;background:none;color:var(--muted);font:400 14px var(--body);padding:10px;margin-top:4px;cursor:pointer}}
footer{{margin-top:20px;font-size:12px;color:var(--muted);text-align:center}}
footer a{{color:var(--muted)}}
@media (min-width:600px){{ .draft{{margin:0 0 8px;border-radius:0 0 10px 10px}} .bar{{display:none}} body{{padding-bottom:24px}} .sheet{{align-items:center}} .sheet .box{{border-radius:16px}} }}
@media (prefers-reduced-motion:reduce){{ .toast,.btn{{transition:none}} }}
</style>
</head>
<body>
<div class="wrap">
  <div class="draft">טיוטה לבדיקה (ב169) · לא מקושרת · הטופס לא שולח · תמונות, מספרים ותנאים: מקום שמור</div>

  <!-- 0. ראש הדף: וואטסאפ וחיוג למלי וליהודה (גרסה 3) -->
  <div class="top">
    <button class="ghost wa" type="button" id="waTop" data-act="wa_click">💬 וואטסאפ</button>
    <button class="ghost" type="button" id="callTop" data-act="call_click">📞 חיוג</button>
  </div>

  <!-- 1. מסך ראשון: תמונה, כותרת, שורה אחת, כפתור פרטים -->
  <section class="hero">
    <p class="kicker">{kicker}</p>
    <div class="img" role="img" aria-label="מקום שמור לתמונה">{img}</div>
    <h1>{h1}</h1>
    <p class="offer">{offer} <span class="badge">⏳ {approve}</span></p>
    <p class="under">כל הפרטים בשיחה קצרה איתנו{terms_link}</p>
    {terms_box}
    <a class="btn" href="#form" id="ctaTop" data-act="cta_top">השארת פרטים</a>
  </section>
{products_html}
  <!-- 2. טופס: שם וטלפון בלבד -->
  <section class="card" id="form" aria-labelledby="formH">
    <h2 id="formH">השאירו פרטים ונחזור אליכם</h2>
    <form id="leadForm" novalidate>
      <label for="name">שם</label>
      <input id="name" name="name" type="text" autocomplete="name" placeholder="איך קוראים לכם?" required>
      <label for="phone">טלפון</label>
      <input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="05X-XXXXXXX" required>
      <div style="margin-top:12px"><button class="btn" type="submit" id="ctaForm">{cta}</button></div>
      <p class="nocommit">{nocommit}</p>
    </form>
    <div class="thanks" id="thanks">
      <p class="ok">תודה! קיבלנו את הפרטים.</p>
      <p style="margin:0">נחזור אליכם בהקדם להתאמה אישית.</p>
    </div>
  </section>

  <!-- 3. אמון: 3 שורות קצרות -->
  <section class="card" aria-labelledby="trustH">
    <h2 id="trustH">למה אצלנו <span class="badge">⏳ {approve}</span></h2>
    <ul class="trust">
{trust_html}
    </ul>
  </section>

  <!-- 4. תמונות: עד 3 -->
  <section class="card" aria-labelledby="galH">
    <h2 id="galH">מהסדנה</h2>
    <div class="gallery">
{gallery_html}
    </div>
  </section>

  <footer>{biz} · {address} · <a href="privacy.html" id="privacyLink">מדיניות פרטיות</a></footer>
</div>

<!-- פס תחתון קבוע במובייל -->
<nav class="bar" aria-label="יצירת קשר מהירה">
  <a href="#" class="w" id="waBar" data-act="wa_click">💬 וואטסאפ</a>
  <a href="#" class="c" id="callBar" data-act="call_click">📞 חיוג</a>
</nav>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="sheetH"><div class="box"><h3 id="sheetH">למי לפנות?</h3><div id="sheetOpts"></div><button class="x" type="button" id="sheetX">ביטול</button></div></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
(function(){{
  var PHONES={phones_json}, NAMES={names_json}, HOOK='{hook}', PAGE='{slug}';
  var WA_MSG='{wa_msg}';
  var T=window.SINAI_TAGS||{{}};
  function track(act, extra){{
    var d={{event:'sinai_'+act, page:PAGE, ts:new Date().toISOString()}};
    if(extra) for(var k in extra) d[k]=extra[k];
    window.dataLayer.push(d);
    /* תגי המדידה (רק כשהמזהים מוזנים): Lead/generate_lead לטופס, Contact/contact לוואטסאפ וחיוג */
    try{{
      if(act==='form_submit'){{ if(T.meta&&window.fbq) fbq('track','Lead'); if(T.google&&window.gtag) gtag('event','generate_lead',{{page:PAGE}}); }}
      if(act==='wa_click'||act==='call_click'){{ if(T.meta&&window.fbq) fbq('track','Contact',{{content_name:act}}); if(T.google&&window.gtag) gtag('event','contact',{{method:act,page:PAGE}}); }}
    }}catch(e){{}}
    if(HOOK){{ try{{ navigator.sendBeacon(HOOK, JSON.stringify(d)); }}catch(e){{}} }}
    else if(window.console) console.log('track', d);  /* טיוטה: אין שליחה */
  }}
  var toast=document.getElementById('toast'), tt;
  function say(m){{ toast.textContent=m; toast.classList.add('on'); clearTimeout(tt); tt=setTimeout(function(){{toast.classList.remove('on');}},2200); }}
  function href(act, who){{ var n=PHONES[who]; return act==='wa_click' ? 'https://wa.me/'+n+'?text='+encodeURIComponent(WA_MSG) : 'tel:+'+n; }}
  var sheet=document.getElementById('sheet'), opts=document.getElementById('sheetOpts');
  function openSheet(act){{
    opts.innerHTML='';
    Object.keys(PHONES).forEach(function(who){{
      if(!PHONES[who]) return;
      var a=document.createElement('a'); a.className='opt'; a.href=href(act,who);
      if(act==='wa_click'){{ a.target='_blank'; a.rel='noopener'; }}
      a.innerHTML='<span>'+(act==='wa_click'?'💬 וואטסאפ ל':'📞 חיוג ל')+NAMES[who]+'</span><span>›</span>';
      a.addEventListener('click', function(){{ track(act,{{who:who}}); sheet.classList.remove('on'); }});
      opts.appendChild(a);
    }});
    sheet.classList.add('on');
  }}
  document.getElementById('sheetX').addEventListener('click', function(){{ sheet.classList.remove('on'); }});
  sheet.addEventListener('click', function(e){{ if(e.target===sheet) sheet.classList.remove('on'); }});
  var have=Object.keys(PHONES).filter(function(k){{return PHONES[k];}});
  document.querySelectorAll('[data-act]').forEach(function(a){{
    var act=a.getAttribute('data-act');
    a.addEventListener('click', function(e){{
      if(act==='cta_top'){{ track(act); return; }}
      e.preventDefault();
      if(have.length===0){{ track(act,{{who:'none'}}); say('המספר יתווסף כשמלי ויהודה יעבירו אותו'); return; }}
      if(have.length===1){{ track(act,{{who:have[0]}}); var h=href(act,have[0]); if(act==='wa_click') window.open(h,'_blank','noopener'); else location.href=h; return; }}
      openSheet(act);
    }});
  }});
  var tl=document.getElementById('termsLink');
  if(tl) tl.addEventListener('click', function(e){{
    e.preventDefault(); var t=document.getElementById('terms'); t.classList.toggle('on'); track('terms_open');
  }});
  var f=document.getElementById('leadForm'), th=document.getElementById('thanks');
  f.addEventListener('submit', function(e){{
    e.preventDefault();
    var n=f.name.value.trim(), p=f.phone.value.replace(/\\D/g,'');
    if(!n){{ f.name.focus(); say('איך קוראים לכם?'); return; }}
    if(p.length<9||p.length>10){{ f.phone.focus(); say('בדקו את מספר הטלפון'); return; }}
    track('form_submit', {{plen:p.length}});  /* בלי השם והטלפון עצמם */
    /* טיוטה: אין שליחה. בגרסה הסופית: fetch להוק (רק אחרי "מאשר"). */
    f.style.display='none'; th.classList.add('on'); th.scrollIntoView({{behavior:'smooth',block:'center'}});
  }});
  track('view');
}})();
</script>
</body>
</html>
"""

PRODUCTS_SECTION = """
  <!-- 1ב. הדגמים: מקומות שמורים - שם, מחיר ותמונה רק ממלי (גרסה 3) -->
  <section class="card" aria-labelledby="prodH">
    <h2 id="prodH">הדגמים <span class="badge">⏳ {approve}: מוצרים, מחירים ותמונות אמיתיים</span></h2>
    <div class="products">
{items}
    </div>
    <p class="nocommit" style="margin-top:10px">המחירים והדגמים יוצגו כפי שמלי תעביר. אין כאן מבצע או הנחה עד שמלי מאשרת.</p>
  </section>
"""
PRODUCT_ITEM = """      <div class="prod"><div class="ph">תמונה {n}<br>(ממלי)</div><div><b>שם הדגם {n} - ממלי</b><span>תיאור קצר - ממלי</span><span class="price">מחיר - ממלי</span></div></div>"""


def build(name, p):
    trust_html = "\n".join('      <li><span class="ic">✓</span><span>%s</span></li>' % html.escape(t) for t in TRUST)
    gallery_html = "\n".join('      <div class="ph">%s</div>' % html.escape(g) for g in p["gallery"])
    if p.get("has_offer"):
        terms_link = ' · <a href="#terms" id="termsLink">תנאי ההטבה</a>'
        terms_box = '<div class="terms" id="terms"><b>תנאי ההטבה:</b> %s</div>' % html.escape(TERMS_PLACEHOLDER)
    else:
        terms_link, terms_box = "", ""
    products_html = ""
    if p.get("products"):
        items = "\n".join(PRODUCT_ITEM.format(n=i + 1) for i in range(PRODUCT_SLOTS))
        products_html = PRODUCTS_SECTION.format(approve=html.escape(APPROVE), items=items)
    out = TEMPLATE.format(
        title=html.escape(p["title"]), kicker=html.escape(p["kicker"]), h1=html.escape(p["h1"]),
        offer=html.escape(p["offer"]), img=html.escape(p["img"]), approve=html.escape(APPROVE),
        terms_link=terms_link, terms_box=terms_box, products_html=products_html,
        cta=html.escape(p["cta"]), nocommit=html.escape(NO_COMMIT),
        trust_html=trust_html, gallery_html=gallery_html, biz=html.escape(BIZ), address=html.escape(ADDRESS),
        phones_json=json.dumps(PHONES), names_json=json.dumps(NAMES, ensure_ascii=False),
        hook=TRACK_HOOK, slug=p["slug"], meta_id=META_PIXEL_ID, google_id=GOOGLE_TAG_ID,
        wa_msg=WA_MSG.format(what=p["what"]).replace("'", "\\'"),
    )
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote", name, len(out), "bytes")


PRIVACY = """<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>מדיניות פרטיות | {biz}</title>
<style>
body{{margin:0;background:#f7f3ee;color:#1f1b17;font-family:"Heebo","Assistant",system-ui,-apple-system,"Segoe UI",Arial,sans-serif;font-size:16px;line-height:1.6;padding:16px}}
main{{max-width:560px;margin:0 auto}} h1{{font-size:24px;margin:8px 0 4px}} h2{{font-size:17px;margin:18px 0 4px}} p{{margin:6px 0}} ul{{margin:6px 0;padding-inline-start:20px}}
.badge{{display:inline-block;font-size:12px;background:#fff;border:1px solid #d9b96f;color:#7d5f2a;border-radius:999px;padding:2px 10px;margin-bottom:10px}}
a{{color:#7d5f2a}}
</style>
</head>
<body><main>
<span class="badge">⏳ טיוטה - לאישור מלי</span>
<h1>מדיניות פרטיות</h1>
<p>{biz}, {address}.</p>
<h2>אילו פרטים נאספים</h2>
<p>בדפי הנחיתה שלנו נאספים רק הפרטים שאתם מוסרים בטופס: שם ומספר טלפון. בנוסף נשמרים נתוני שימוש כלליים בדף (כניסות ולחיצות), בלי זיהוי אישי, לצורך מדידת הפרסום.</p>
<h2>למה משתמשים בהם</h2>
<p>כדי לחזור אליכם בטלפון או בוואטסאפ, להתאים לכם תכשיט ולהעביר את ההטבה שביקשתם. הפרטים לא נמכרים ולא מועברים לגורם אחר, למעט ספקי שירות שמפעילים עבורנו את הטופס, את ההתראות ואת המדידה, ורק לצורך הזה.</p>
<h2>כמה זמן נשמרים</h2>
<p>כל עוד אנחנו בקשר איתכם, או עד שתבקשו למחוק אותם.</p>
<h2>הזכויות שלכם</h2>
<p>אפשר לבקש בכל עת לעיין בפרטים שנשמרו עליכם, לתקן אותם או למחוק אותם, ולבקש שלא נחזור אליכם - בפנייה אלינו בוואטסאפ או בטלפון (המספרים בראש הדף), או במייל (כתובת - לאישור מלי).</p>
<h2>עוגיות, מדידה ופרסום מותאם (רימרקטינג)</h2>
<p>הדפים משתמשים בקבצי עוגיות ובכלי מדידה של גוגל (Google Ads / Google Analytics) ושל מטא (פיקסל של פייסבוק ואינסטגרם). הכלים האלה אוספים נתוני גלישה כלליים - אילו דפים נצפו, מאיזה מכשיר ודפדפן, ואילו פעולות נעשו (למשל שליחת טופס או לחיצה על כפתור), בלי השם והטלפון שמסרתם בטופס.</p>
<p>המידע משמש אותנו לשני דברים: למדוד איזו פרסומת הביאה אתכם לדף, ולהציג למי שביקר בדפים שלנו פרסומות שלנו בגוגל, בפייסבוק ובאינסטגרם (פרסום מותאם, "רימרקטינג"). גוגל ומטא עשויות לשייך את נתוני הגלישה לחשבון שלכם אצלן, לפי המדיניות שלהן.</p>
<p>איך מבטלים:</p>
<ul>
<li>חסימת עוגיות או מחיקתן בהגדרות הדפדפן, או גלישה במצב פרטי.</li>
<li>פרסום מותאם של גוגל: <a href="https://adssettings.google.com" rel="noopener" target="_blank">adssettings.google.com</a>.</li>
<li>פרסום מותאם של מטא: הגדרות המודעות בחשבון הפייסבוק או האינסטגרם שלכם.</li>
<li>כלי כללי לביטול פרסום מותאם: <a href="https://www.youronlinechoices.com" rel="noopener" target="_blank">youronlinechoices.com</a>.</li>
</ul>
<p>ביטול הפרסום המותאם לא פוגע בשימוש בדפים.</p>
<p style="margin-top:18px;font-size:13px;color:#6b625a">עודכן: דצמבר 2026 · <a href="javascript:history.back()">חזרה לדף</a></p>
</main></body>
</html>
"""


def build_privacy():
    out = PRIVACY.format(biz=html.escape(BIZ), address=html.escape(ADDRESS))
    with open(os.path.join(HERE, "privacy.html"), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote privacy.html", len(out), "bytes")


if __name__ == "__main__":
    for n, p in PAGES.items():
        build(n, p)
    build_privacy()
