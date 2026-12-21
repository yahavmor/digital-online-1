#!/usr/bin/env python3
# ב169 - תכשיטי סיני: 3 דפים מקדימים לגוגל (טיוטות לבדיקה, לא מקושרים, הטופס לא שולח).
# גרסה 2 (ראשי 21.12 09:35, בקשות בן): דף קצר וממיר - מעט מידע, הרבה רצון לפנות.
#  מסך ראשון במובייל בלי גלילה: תמונת טבעת (מקום שמור), כותרת, שורה אחת (ההצעה), 3 כפתורים (פרטים / וואטסאפ / חיוג).
#  מתחת להצעה: "כל הפרטים בשיחה קצרה איתנו" + קישור קטן "תנאי ההטבה" (נוסח ממלי - מקום שמור).
#  טופס: שם וטלפון בלבד + הכפתור והשורה מהתדריך. 3 שורות אמון קצרות "לאישור מלי". עד 3 תמונות. פס תחתון קבוע: וואטסאפ + חיוג.
#  מדידה לכל פעולה (track): form_submit, wa_click, call_click - בטיוטה רק dataLayer/console; TRACK_HOOK ריק עד "מאשר".
#  המספר לוואטסאפ ולחיוג: PHONE ריק = מקום שמור (הכפתורים מודיעים "המספר יתווסף").
# הכותרות לפי הראשי 21.12 09:20 (התדריך עצמו בפרויקט של הראשי, לא בגיט).
# ראשי 21.12 09:50: בתחתית כל דף שורה אחת - שם העסק, כתובת (מקום שמור עד שמלי מאשרת) וקישור למדיניות פרטיות (privacy.html - טיוטה שלנו, "לאישור מלי").
# הרצה: python3 claude/b169/mk_pages.py  -> כותב את שלושת הדפים ואת privacy.html לתיקייה הזו.
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))

PHONE = ""        # מקום שמור - המספר ממלי (ספרות בלבד, למשל 9725XXXXXXX)
TRACK_HOOK = ""   # ריק בטיוטה. בגרסה הסופית: הוק Make, רק אחרי "מאשר".
WA_MSG = "היי, הגעתי מהדף של {what} ואשמח לפרטים על ההטבה"

PAGES = {
    "sinai_engagement.html": {
        "slug": "engagement",
        "title": "טבעת אירוסין | תכשיטי סיני",
        "kicker": "טבעות אירוסין · בורסת היהלומים",
        "h1": "הטבעת שתלווה את הרגע החשוב בחייכם.",
        "offer": "סקיצה אישית לפני הייצור + ניקוי ושינוי מידה חינם לכל החיים.",
        "img": "תמונה אמיתית של טבעת אירוסין (ממלי)",
        "what": "טבעות האירוסין",
    },
    "sinai_engagement_price.html": {
        "slug": "engagement-price",
        "title": "טבעת אירוסין בתקציב שלכם | תכשיטי סיני",
        "kicker": "טבעות אירוסין · בורסת היהלומים",
        "h1": "טבעת אירוסין מרשימה, בתקציב שמתאים לכם.",
        "offer": "התאמה אישית והצעת מחיר: 2-3 כיוונים בתקציב שלכם, לפני שמגיעים.",
        "img": "תמונה אמיתית של טבעת אירוסין (ממלי)",
        "what": "טבעת אירוסין בתקציב",
    },
    "sinai_wedding.html": {
        "slug": "wedding",
        "title": "טבעות נישואין | תכשיטי סיני",
        "kicker": "טבעות נישואין · בורסת היהלומים",
        "h1": "שתי טבעות. התחלה אחת.",
        "offer": "הטבה ברכישת זוג טבעות נישואין, לזוגות שמשאירים פרטים בדף.",
        "img": "תמונה אמיתית של זוג טבעות נישואין (ממלי)",
        "what": "טבעות הנישואין",
    },
}

CTA = "אני רוצה לקבל את ההטבה ולצפות בטבעות"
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

TEMPLATE = """<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700&family=Heebo:wght@400;500;700&display=swap">
<style>
/* ב169 גרסה 2 - תבנית אחת לשלושת הדפים. מובייל קודם, מסך ראשון בלי גלילה, פס תחתון קבוע. */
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
.row{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}}
.ghost{{display:flex;align-items:center;justify-content:center;gap:6px;border:1px solid var(--line);border-radius:12px;padding:11px 8px;background:#fff;color:var(--ink);text-decoration:none;font-weight:500;font-size:15px;min-width:0}}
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
.terms{{display:none;margin-top:8px;font-size:13px;color:var(--muted);background:#fff;border:1px dashed var(--line);border-radius:10px;padding:10px}}
.terms.on{{display:block}}
.toast{{position:fixed;left:50%;bottom:calc(84px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);background:#2b2520;color:#f3e9d8;font-size:13px;padding:8px 14px;border-radius:999px;opacity:0;pointer-events:none;transition:opacity .2s;max-width:90vw;text-align:center}}
.toast.on{{opacity:1}}
.bar{{position:fixed;left:0;right:0;bottom:0;z-index:6;display:grid;grid-template-columns:1fr 1fr;gap:8px;background:rgba(255,253,250,.96);border-top:1px solid var(--line);padding:8px max(16px,env(safe-area-inset-right,0px)) calc(8px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));backdrop-filter:blur(6px)}}
.bar a{{display:flex;align-items:center;justify-content:center;gap:6px;border-radius:12px;padding:12px 8px;text-decoration:none;font-weight:700;font-size:16px}}
.bar .w{{background:var(--wa);color:#fff}} .bar .c{{background:var(--ink);color:#fff}}
footer{{margin-top:20px;font-size:12px;color:var(--muted);text-align:center}}
footer a{{color:var(--muted)}}
@media (min-width:600px){{ .draft{{margin:0 0 8px;border-radius:0 0 10px 10px}} .bar{{display:none}} body{{padding-bottom:24px}} }}
@media (prefers-reduced-motion:reduce){{ .toast,.btn{{transition:none}} }}
</style>
</head>
<body>
<div class="wrap">
  <div class="draft">טיוטה לבדיקה (ב169) · לא מקושרת · הטופס לא שולח · תמונות, מספר ותנאים: מקום שמור</div>

  <!-- 1. מסך ראשון: תמונה, כותרת, שורה אחת, 3 כפתורים -->
  <section class="hero">
    <p class="kicker">{kicker}</p>
    <div class="img" role="img" aria-label="מקום שמור לתמונה">{img}</div>
    <h1>{h1}</h1>
    <p class="offer">{offer} <span class="badge">⏳ {approve}</span></p>
    <p class="under">כל הפרטים בשיחה קצרה איתנו · <a href="#terms" id="termsLink">תנאי ההטבה</a></p>
    <div class="terms" id="terms"><b>תנאי ההטבה:</b> {terms}</div>
    <a class="btn" href="#form" id="ctaTop" data-act="cta_top">השארת פרטים</a>
    <div class="row">
      <a class="ghost wa" href="#" id="waTop" data-act="wa_click">💬 וואטסאפ</a>
      <a class="ghost" href="#" id="callTop" data-act="call_click">📞 חיוג</a>
    </div>
  </section>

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
      <div class="ph">טבעת 1</div>
      <div class="ph">טבעת 2</div>
      <div class="ph">טבעת 3</div>
    </div>
  </section>

  <footer>{biz} · {address} · <a href="privacy.html" id="privacyLink">מדיניות פרטיות</a></footer>
</div>

<!-- פס תחתון קבוע במובייל -->
<nav class="bar" aria-label="יצירת קשר מהירה">
  <a href="#" class="w" id="waBar" data-act="wa_click">💬 וואטסאפ</a>
  <a href="#" class="c" id="callBar" data-act="call_click">📞 חיוג</a>
</nav>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
(function(){{
  var PHONE='{phone}', HOOK='{hook}', PAGE='{slug}';
  var WA_MSG='{wa_msg}';
  window.dataLayer=window.dataLayer||[];
  function track(act, extra){{
    var d={{event:'sinai_'+act, page:PAGE, ts:new Date().toISOString()}};
    if(extra) for(var k in extra) d[k]=extra[k];
    window.dataLayer.push(d);
    if(HOOK){{ try{{ navigator.sendBeacon(HOOK, JSON.stringify(d)); }}catch(e){{}} }}
    else if(window.console) console.log('track', d);  /* טיוטה: אין שליחה */
  }}
  var toast=document.getElementById('toast'), tt;
  function say(m){{ toast.textContent=m; toast.classList.add('on'); clearTimeout(tt); tt=setTimeout(function(){{toast.classList.remove('on');}},2200); }}
  var waHref = PHONE ? 'https://wa.me/'+PHONE+'?text='+encodeURIComponent(WA_MSG) : '';
  var telHref = PHONE ? 'tel:+'+PHONE : '';
  document.querySelectorAll('[data-act]').forEach(function(a){{
    var act=a.getAttribute('data-act');
    if(act==='wa_click' && waHref){{ a.href=waHref; a.target='_blank'; a.rel='noopener'; }}
    if(act==='call_click' && telHref){{ a.href=telHref; }}
    a.addEventListener('click', function(e){{
      if(act==='cta_top'){{ track(act); return; }}
      track(act);
      if(!PHONE){{ e.preventDefault(); say('המספר יתווסף כשמלי תעביר אותו'); }}
    }});
  }});
  document.getElementById('termsLink').addEventListener('click', function(e){{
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


def build(name, p):
    trust_html = "\n".join('      <li><span class="ic">✓</span><span>%s</span></li>' % html.escape(t) for t in TRUST)
    out = TEMPLATE.format(
        title=html.escape(p["title"]), kicker=html.escape(p["kicker"]), h1=html.escape(p["h1"]),
        offer=html.escape(p["offer"]), img=html.escape(p["img"]), approve=html.escape(APPROVE),
        terms=html.escape(TERMS_PLACEHOLDER), cta=html.escape(CTA), nocommit=html.escape(NO_COMMIT),
        trust_html=trust_html, biz=html.escape(BIZ), address=html.escape(ADDRESS), phone=PHONE, hook=TRACK_HOOK, slug=p["slug"],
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
main{{max-width:560px;margin:0 auto}} h1{{font-size:24px;margin:8px 0 4px}} h2{{font-size:17px;margin:18px 0 4px}} p{{margin:6px 0}}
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
<p>כדי לחזור אליכם בטלפון או בוואטסאפ, להתאים לכם טבעת ולהעביר את ההטבה שביקשתם. הפרטים לא נמכרים ולא מועברים לגורם אחר, למעט ספקי שירות שמפעילים עבורנו את הטופס ואת המדידה (למשל Google), ורק לצורך הזה.</p>
<h2>כמה זמן נשמרים</h2>
<p>כל עוד אנחנו בקשר איתכם, או עד שתבקשו למחוק אותם.</p>
<h2>הזכויות שלכם</h2>
<p>אפשר לבקש בכל עת לעיין בפרטים שנשמרו עליכם, לתקן אותם או למחוק אותם, ולבקש שלא נחזור אליכם - בפנייה אלינו בוואטסאפ או בטלפון (המספר יופיע בדף), או במייל (כתובת - לאישור מלי).</p>
<h2>קבצי עוגיות ומדידה</h2>
<p>הדף משתמש בכלי מדידה של גוגל לצורך מדידת הפרסום. אפשר לחסום עוגיות בהגדרות הדפדפן.</p>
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
