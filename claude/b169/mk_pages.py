#!/usr/bin/env python3
# ב169 - תכשיטי סיני: 3 דפים מקדימים לגוגל (טיוטות לבדיקה, לא מקושרים, הטופס לא שולח).
# המבנה לפי האפיון של בן (21.12): 4 אזורים - מסך ראשון, ביטחון, טופס, המחשה.
# הרצה: python3 claude/b169/mk_pages.py  -> כותב את שלושת הקבצים לתיקייה הזו.
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))

PAGES = {
    "sinai_engagement.html": {
        "slug": "engagement",
        "title": "טבעת אירוסין | תכשיטי סיני",
        "kicker": "טבעות אירוסין · בורסת היהלומים, רמת גן",
        "h1": "טבעת אירוסין שמעוצבת איתכם, אצל זוג צורפים בבורסת היהלומים",
        "h1_note": "כותרת לדוגמה - הכותרת הסופית מהאפיון של בן",
        "sub": "לא צריך להבין ביהלומים. צריך לדעת מה היא אוהבת - את השאר נעשה יחד, במחיר יצרן.",
        "offer_label": "ההטבה לזוגות שמגיעים דרך הדף",
        "offer": "טקסט לדוגמה: סקיצה אישית לפני הייצור + ניקוי ושינוי מידה חינם לכל החיים.",
        "offer_status": "ממתין לאישור מלי",
        "form_title": "לאן לשלוח לכם את ההטבה?",
    },
    "sinai_engagement_price.html": {
        "slug": "engagement-price",
        "title": "טבעת אירוסין בתקציב שלכם | תכשיטי סיני",
        "kicker": "טבעות אירוסין · בורסת היהלומים, רמת גן",
        "h1": "טבעת אירוסין מרשימה, בתקציב שמתאים לכם.",
        "h1_note": "",
        "sub": "ספרו לנו על התקציב ועל מה שהיא אוהבת - נחזור אליכם עם כיוונים והצעת מחיר, בלי התחייבות.",
        "offer_label": "מה מקבלים דרך הדף",
        "offer": "התאמה אישית והצעת מחיר: 2-3 כיוונים לטבעת בתקציב שלכם, עם טווח מחיר ברור לפני שמגיעים.",
        "offer_status": "ממתין לאישור מלי",
        "form_title": "לאן לשלוח לכם את הצעת המחיר?",
    },
    "sinai_wedding.html": {
        "slug": "wedding",
        "title": "טבעות נישואין | תכשיטי סיני",
        "kicker": "טבעות נישואין · בורסת היהלומים, רמת גן",
        "h1": "שתי טבעות. התחלה אחת.",
        "h1_note": "",
        "sub": "זוג טבעות נישואין שמעוצב איתכם, אצל זוג צורפים שעושים את זה יחד - במחיר יצרן.",
        "offer_label": "ההטבה לזוגות שמגיעים דרך הדף",
        "offer": "טקסט לדוגמה: הטבה ברכישת זוג טבעות נישואין, לזוגות שמשאירים פרטים בדף.",
        "offer_status": "ממתין לאישור מלי",
        "form_title": "לאן לשלוח לכם את ההטבה?",
    },
}

CTA = "אני רוצה לקבל את ההטבה ולצפות בטבעות"
NO_COMMIT = "ללא התחייבות לרכישה. נחזור אליכם להתאמה אישית."

# שורות הביטחון: בלי ותק, תעודות וביקורות עד שהם מאומתים (ראשי 21.12 08:53)
TRUST = [
    ("זוג שמעצב איתכם", "מלי ויהודה מעצבים ומייצרים בעצמם, ומלווים את הטבעת גם אחרי החתונה."),
    ("ניקוי ושינוי מידה חינם, לכל החיים", "לא יודעים מידה? לא נורא. מתאימים אצלנו, ומנקים כל פעם שתרצו."),
    ("מחיר יצרן, פגישה פרטית", "בלי הוצאות של חנות בקניון. פגישה שקטה בבורסה, בתיאום מראש - אנחנו מסדרים כניסה וחניה."),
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
/* ב169 - תבנית אחת לשלושת הדפים. מובייל קודם, בלי תפריט ובלי קישורים החוצה. */
:root{{
  --bg:#f7f3ee; --paper:#fffdfa; --ink:#1f1b17; --muted:#6b625a; --line:#e3d9cd;
  --gold:#9c7a3c; --gold-deep:#7d5f2a; --accent-bg:#f1e7d6; --ok:#2f6b46;
  --display:"Frank Ruhl Libre", "David Libre", Georgia, serif;
  --body:"Heebo", "Assistant", system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);font-size:17px;line-height:1.55}}
body{{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:560px;margin:0 auto;padding-block:12px 48px}}
.draft{{position:sticky;top:0;z-index:5;margin:0 -16px 12px;background:#2b2520;color:#f3e9d8;font-size:13px;text-align:center;padding:7px 12px}}
.kicker{{font-size:13px;letter-spacing:.04em;color:var(--gold-deep);text-transform:none;margin:14px 0 6px}}
h1{{font-family:var(--display);font-weight:700;font-size:clamp(28px,7.5vw,36px);line-height:1.2;margin:0 0 10px;text-wrap:balance}}
.note{{display:inline-block;font-size:12px;color:var(--muted);border:1px dashed var(--line);border-radius:6px;padding:2px 8px;margin:0 0 10px}}
.sub{{font-size:18px;color:var(--muted);margin:0 0 18px}}
.btn{{display:block;width:100%;border:0;border-radius:12px;background:var(--gold);color:#fff;font:700 18px/1.2 var(--body);padding:16px 18px;text-align:center;text-decoration:none;cursor:pointer}}
.btn:active{{background:var(--gold-deep)}}
.btn:focus-visible,input:focus-visible{{outline:3px solid #c9a86a;outline-offset:2px}}
.nocommit{{font-size:14px;color:var(--muted);text-align:center;margin:10px 0 0}}
.card{{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:18px;margin-top:22px}}
.card h2{{font-family:var(--display);font-size:22px;margin:0 0 12px}}
.offer{{background:var(--accent-bg);border:1px solid #e0cfae;border-radius:14px;padding:16px 18px;margin-top:22px}}
.offer .lbl{{font-size:13px;color:var(--gold-deep);margin:0 0 6px}}
.offer p{{margin:0;font-size:18px;font-weight:500}}
.status{{display:inline-block;margin-top:10px;font-size:12px;background:#fff;border:1px solid #d9b96f;color:#7d5f2a;border-radius:999px;padding:3px 10px}}
.trust{{list-style:none;margin:0;padding:0;display:grid;gap:14px}}
.trust li{{display:grid;grid-template-columns:28px 1fr;gap:12px;align-items:start}}
.trust .ic{{width:28px;height:28px;border-radius:50%;background:var(--accent-bg);color:var(--gold-deep);display:grid;place-items:center;font-weight:700}}
.trust b{{display:block;font-size:17px}}
.trust span{{color:var(--muted);font-size:15px}}
label{{display:block;font-size:15px;font-weight:500;margin:12px 0 6px}}
input{{width:100%;border:1px solid var(--line);border-radius:12px;background:#fff;font:400 17px var(--body);padding:13px 14px;color:var(--ink)}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}}
.ghost{{display:flex;align-items:center;justify-content:center;gap:8px;border:1px solid var(--line);border-radius:12px;padding:12px;background:#fff;color:var(--ink);text-decoration:none;font-weight:500;font-size:15px}}
.ghost small{{color:var(--muted);font-weight:400}}
.fine{{font-size:12px;color:var(--muted);margin:12px 0 0}}
.thanks{{display:none}}
.thanks.on{{display:block}}
.thanks .ok{{color:var(--ok);font-weight:700}}
.gallery{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}}
.ph{{aspect-ratio:1/1;max-width:100%;border-radius:12px;background:linear-gradient(145deg,#efe6d8,#e3d6c2);border:1px dashed #cbb58e;display:grid;place-items:center;color:#8a6f3f;font-size:12px;text-align:center;padding:6px}}
.ph.wide{{grid-column:1/-1;aspect-ratio:16/9}}
footer{{margin-top:28px;font-size:12px;color:var(--muted);text-align:center}}
@media (min-width:600px){{ body{{font-size:18px}} .draft{{margin:0 0 12px;border-radius:0 0 10px 10px}} }}
@media (prefers-reduced-motion:no-preference){{ .btn{{transition:background .15s}} }}
</style>
</head>
<body>
<div class="wrap">
  <div class="draft">טיוטה לבדיקה (ב169) · לא מקושרת · הטופס לא שולח · הצעה ותמונות: מקום שמור</div>

  <!-- 1. מסך ראשון -->
  <section class="hero">
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    {h1_note_html}
    <p class="sub">{sub}</p>
    <a class="btn" href="#form" id="ctaTop">{cta}</a>
    <p class="nocommit">{nocommit}</p>
    <div class="offer">
      <p class="lbl">{offer_label}</p>
      <p>{offer}</p>
      <span class="status">⏳ {offer_status}</span>
    </div>
  </section>

  <!-- 2. ביטחון -->
  <section class="card" aria-labelledby="trustH">
    <h2 id="trustH">למה אצלנו</h2>
    <ul class="trust">
{trust_html}
    </ul>
  </section>

  <!-- 3. טופס -->
  <section class="card" id="form" aria-labelledby="formH">
    <h2 id="formH">{form_title}</h2>
    <form id="leadForm" novalidate>
      <label for="name">שם</label>
      <input id="name" name="name" type="text" autocomplete="name" placeholder="איך קוראים לכם?" required>
      <label for="phone">טלפון</label>
      <input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="05X-XXXXXXX" required>
      <div style="margin-top:14px"><button class="btn" type="submit" id="ctaForm">{cta}</button></div>
      <p class="nocommit">{nocommit}</p>
      <div class="row">
        <a class="ghost" href="#form" id="callBtn" aria-disabled="true">📞 חיוג <small>(מספר יוגדר)</small></a>
        <a class="ghost" href="#form" id="waBtn" aria-disabled="true">💬 וואטסאפ <small>(יוגדר)</small></a>
      </div>
      <p class="fine">בשליחת הטופס אתם מאשרים שניצור איתכם קשר בטלפון או בוואטסאפ. הפרטים לא מועברים לאף גורם אחר. (נוסח לדוגמה)</p>
    </form>
    <div class="thanks" id="thanks">
      <p class="ok">תודה! קיבלנו את הפרטים.</p>
      <p>נחזור אליכם בהקדם להתאמה אישית. בינתיים אפשר להציץ באתר של תכשיטי סיני (קישור יתווסף בגרסה הסופית).</p>
      <p class="fine">טיוטה: הטופס לא נשלח לשום מקום. בגרסה הסופית - שמירה בטבלה, התראה מיידית למלי והודעת וואטסאפ אוטומטית.</p>
    </div>
  </section>

  <!-- 4. המחשה -->
  <section class="card" aria-labelledby="galH">
    <h2 id="galH">קצת ממה שיצא מהסדנה</h2>
    <div class="gallery">
      <div class="ph wide">מקום שמור לתמונה ראשית<br>(מלי ויהודה בסדנה / טבעת על יד)</div>
      <div class="ph">טבעת 1</div>
      <div class="ph">טבעת 2</div>
      <div class="ph">טבעת 3</div>
    </div>
    <p class="fine">התמונות ייבחרו עם מלי. בלי ותק, תעודות וביקורות עד שהם מאומתים.</p>
  </section>

  <footer>תכשיטי סיני · בורסת היהלומים, רמת גן · פגישות בתיאום מראש בלבד</footer>
</div>
<script>
(function(){{
  var f=document.getElementById('leadForm'), t=document.getElementById('thanks');
  f.addEventListener('submit',function(e){{
    e.preventDefault();
    var n=f.name.value.trim(), p=f.phone.value.replace(/\\D/g,'');
    if(!n){{ f.name.focus(); return; }}
    if(p.length<9||p.length>10){{ f.phone.focus(); return; }}
    /* טיוטה: אין שליחה. בגרסה הסופית: fetch להוק (ב169, אחרי מאשר). */
    f.style.display='none'; t.classList.add('on'); t.scrollIntoView({{behavior:'smooth',block:'start'}});
  }});
  ['callBtn','waBtn'].forEach(function(id){{ document.getElementById(id).addEventListener('click',function(e){{ e.preventDefault(); }}); }});
}})();
</script>
</body>
</html>
"""


def build(name, p):
    trust_html = "\n".join(
        '      <li><span class="ic">✓</span><div><b>%s</b><span>%s</span></div></li>' % (html.escape(a), html.escape(b))
        for a, b in TRUST
    )
    h1_note_html = ('<span class="note">%s</span>' % html.escape(p["h1_note"])) if p["h1_note"] else ""
    out = TEMPLATE.format(
        title=html.escape(p["title"]), kicker=html.escape(p["kicker"]), h1=html.escape(p["h1"]),
        h1_note_html=h1_note_html, sub=html.escape(p["sub"]), cta=html.escape(CTA), nocommit=html.escape(NO_COMMIT),
        offer_label=html.escape(p["offer_label"]), offer=html.escape(p["offer"]), offer_status=html.escape(p["offer_status"]),
        form_title=html.escape(p["form_title"]), trust_html=trust_html,
    )
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote", name, len(out), "bytes")


if __name__ == "__main__":
    for n, p in PAGES.items():
        build(n, p)
