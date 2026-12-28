#!/usr/bin/env python3
"""ב182 (28.12): בונה את גרסת הלידים של דף הסרטונים (landing_option2_leads.html) מתוך landing_option2_warmup.html החי.
טיוטה - לא פרוסה. להריץ מחדש אחרי כל שינוי בדף החי: python3 claude/b182/build_leads_page.py
מה שונה: בלי טופס ובלי בקשת שיחה; גרסת הסרטונים v1/v2 אקראית 50/50 (דביקה ב-sessionStorage, ?vver= כופה); אחרי סרטון 4 - השאלון;
בסוף השאלון - הודעת התודה של בן בלבד (בלי קבוצת וואטסאפ, בלי מעבר ל-s172); מפתחות אחסון נפרדים מהדף החי; page=landing_option2_leads."""
import re, sys, os
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = os.path.join(root, 'landing-pages', 'landing_option2_warmup.html')
dst = os.path.join(root, 'landing-pages', 'landing_option2_leads.html')
h = open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global h
    n = h.count(old)
    assert n >= 1, 'anchor not found: ' + old[:80]
    if count == 1: assert n == 1, 'anchor not unique (%d): %s' % (n, old[:80])
    h = h.replace(old, new) if count != 1 else h.replace(old, new, 1)

# מזהים ומפתחות
rep("var PAGE = 'landing_option2_warmup';", "var PAGE = 'landing_option2_leads';   /* ב182: גרסת הלידים (אחרי טופס פייסבוק), בלי טופס ובלי בקשת שיחה */")
rep("var VARIANT = 'warmup';", "var VARIANT = 'leads';")
rep("'lp2_warm'", "'lp2l_warm'", count=0)
rep("'lp2_lead'", "'lp2l_lead'", count=0)
rep('<span class="saved" id="savedNote">✓ הפרטים נשמרו</span>', '<span class="saved" id="savedNote">✓ הפרטים התקבלו</span>')
rep('<title>', '<title>לפני השיחה - ', )
# גרסת הסרטונים: אקראי 50/50, דביק, ?vver= כופה
old_ver = re.search(r"\(function\(\)\{\n  var f = \(qs\.get\('vver'\).*?\n\}\)\(\);", h, re.S)
assert old_ver, 'version block not found'
new_ver = """(function(){   /* ב182: חלוקה אקראית 50/50 בין v1 ל-v2 לכל ליד (דביקה במכשיר), ?vver= כופה לבדיקות */
  var f = (qs.get('vver') || '').toLowerCase();
  if (VIDEO_SETS[f]) VIDEO_VER = f;
  else {
    var sv = ''; try { sv = sessionStorage.getItem('lp2l_vver') || ''; } catch(e) {}
    if (!VIDEO_SETS[sv]) { sv = Math.random() < 0.5 ? 'v1' : 'v2'; try { sessionStorage.setItem('lp2l_vver', sv); } catch(e) {} }
    VIDEO_VER = sv;
  }
  VIDEOS = VIDEO_SETS[VIDEO_VER] || VIDEO_SETS.v1;
})();"""
h = h[:old_ver.start()] + new_ver + h[old_ver.end():]
# שלב 4: הכפתור מוביל לשאלון, בלי בקשת שיחה
rep('<button class="btn-next cta" data-cta="top">אני רוצה לבדוק איך אפשר להתחיל</button>\n    <p class="under">שיחת היכרות ובדיקת התאמה ללא התחייבות.</p>',
    '<button class="btn-next cta" data-cta="top">להמשך: 6 שאלות קצרות לפני השיחה</button>\n    <p class="under">כדקה. עוזר לנו להגיע לשיחה מוכנים.</p>')
rep('<button class="btn-next cta" data-cta="bottom">אני רוצה לבדוק איך אפשר להתחיל</button>', '<button class="btn-next cta" data-cta="bottom">להמשך: 6 שאלות קצרות לפני השיחה</button>')
rep('<div class="call-panel" id="callPanel" aria-live="polite">', '<div class="call-panel" id="callPanel" aria-live="polite" hidden style="display:none!important">')
m = re.search(r"function (\w+)\(\) \{[^\n]*\n  if \(state\.quiz\.done \|\| state\.quiz\.skipped\) showContinue\(\);", h)
assert m, 'quiz intro function not found'
intro_fn = m.group(1)
rep("b.addEventListener('click', function(){ openCall(b.getAttribute('data-cta')); });",
    "b.addEventListener('click', function(){ if (!state.call.clicked) { state.call.clicked = Date.now(); save(); track('quiz_cta', { where: b.getAttribute('data-cta') || '' }); } %s(); });   /* ב182: ישר לשאלון */" % intro_fn)
# מסך התודה: הנוסח של בן, בלי קבוצת וואטסאפ ובלי מעבר ל-s172
old_done = re.search(r'<div class="q-done" id="quizDone">.*?</div>\n    </div>\n', h, re.S)
assert old_done
new_done = '''<div class="q-done" id="quizDone">   <!-- ב182 (28.12, בן): סוף השאלון - הודעת תודה ממותגת בלבד, בלי עוד שלב -->
        <p class="brand">Digital Online</p>
        <div class="s-icon" id="qdIcon">🙌</div>
        <div class="s-title" id="qdTitle">מעולה! קיבלנו את הפרטים שלך.</div>
        <div class="s-sub" id="qdSub">צוות Digital Online ייצור איתך קשר בהמשך לתיאום שיחת אפיון ובדיקת התאמה.</div>
        <div class="s-title q-wait" id="qdWait">מחכים לדבר איתך!</div>
        <p class="s-note" id="qdNext"></p>
        <div id="waWrap" hidden></div>
      </div>
    </div>
'''
h = h[:old_done.start()] + new_done + h[old_done.end():]
rep("  if (!state.quiz.done) { state.quiz.done = Date.now(); save(); track('quiz_done', { pct: quizPct() }); syncQuiz('done'); }\n  goS172();",
    "  if (!state.quiz.done) { state.quiz.done = Date.now(); save(); track('quiz_done', { pct: quizPct() }); syncQuiz('done'); }\n  quizShow('done'); qEl('qdNext').textContent = ''; leadsDone();   /* ב182: בלי מעבר ל-s172 ובלי קבוצה - רק ההודעה */")
rep("function skipQuiz() {", "function leadsDone() { document.querySelectorAll('.btn-next.cta').forEach(function(b){ b.disabled = true; b.textContent = '✓ תודה, קיבלנו'; }); }   /* ב182: אחרי השאלון (או דילוג) הכפתורים נכבים */\nfunction skipQuiz() {")
rep("  showContinue();\n}", "  showContinue(); leadsDone();\n}")
old_cont = re.search(r"  var w = qEl\('waWrap'\);\n  if \(!w\.firstChild\) \{.*?\n  \}\n\}", h, re.S)
assert old_cont
h = h[:old_cont.start()] + "  /* ב182: בלי קבוצת וואטסאפ */\n}" + h[old_cont.end():]
rep("qEl('qdNext').textContent = 'אפשר לחזור לשאלון בכל רגע מהמכשיר הזה, ההתקדמות נשמרת.'; }",
    "qEl('qdNext').textContent = 'אפשר לחזור לשאלון בכל רגע מהמכשיר הזה, ההתקדמות נשמרת.'; } else { qEl('qdNext').textContent = ''; }")
# (ג) בן 28.12 14:05: מעל הסרטונים, מילה במילה
rep('<div class="video-card">', '<p class="watch-note">חשוב לצפות עד הסוף - הסרטון האחרון מחבר את כל החלקים ומראה איך אפשר להפוך את הידע הזה להזדמנות אמיתית.</p>\n    <div class="video-card">', count=0)
assert h.count('class="watch-note"') == 4
rep('</style>', '.watch-note{margin:0 0 10px;padding:9px 12px;border-radius:10px;background:rgba(34,211,238,.09);border:1px solid rgba(34,211,238,.28);color:#dbeafe;font-size:.95rem;line-height:1.5;text-align:center}   /* ב182 (ג) */\n</style>')
# סוג הטופס (ראשי 14:10, מ97 3ב): ?ft=HV|HI (כוונה גבוהה / נפח) בכתובת מסך הסיום - נרשם בכל אירוע
rep("vver: VIDEO_VER };\n  if (extra) for (var k in extra) b[k] = extra[k];",
    "vver: VIDEO_VER, ft: FORM_TYPE };   /* ב182: ft = סוג הטופס (HV/HI) מכתובת מסך הסיום */\n  if (extra) for (var k in extra) b[k] = extra[k];")
rep("var VARIANT = 'leads';", "var VARIANT = 'leads';\nvar FORM_TYPE = (function(){ try { return (new URLSearchParams(location.search).get('ft') || '').toUpperCase().slice(0, 8); } catch(e) { return ''; } })();   /* ב182: HV = כוונה גבוהה, HI = נפח גבוה */")
# הערת כותרת
rep("/* ב155 (13.12, מפרט בן 15:17 + 5 ההחלטות):", "/* ב182 (28.12): גרסת הלידים - נבנית מהדף החי ב-claude/b182/build_leads_page.py. אחרי טופס לידים בפייסבוק: בלי טופס, סרטונים v1/v2 אקראי, שאלון, הודעת תודה של בן. לא לערוך ידנית.\n   ב155 (13.12, מפרט בן 15:17 + 5 ההחלטות):")
assert 'goS172();' not in h.split('function finishQuiz')[1].split('}')[0]
open(dst, 'w', encoding='utf-8').write(h)
print('built', dst, len(h), 'bytes; intro fn:', intro_fn)
