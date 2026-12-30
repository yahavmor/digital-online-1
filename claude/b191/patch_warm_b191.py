#!/usr/bin/env python3
"""ב191 / מע55 (30.12): מעבר אוטומטי לסרטון הבא בדף ההדרכה (landing_option2_warmup.html).
הסיבה (ראשי 10:06): 26% מגיעים לסרטון 2 ולא לוחצים נגן. בסוף סרטון 1-3 הדף עובר לבד לשלב הבא ומנסה לנגן את הסרטון הבא;
אם הדפדפן חוסם ניגון אוטומטי נשאר הנגן הרגיל עם כפתור הניגון (ונרשם אירוע auto_play_blocked). שלב 4 לא משתנה (שם הכפתור הוא בקשת שיחה).
הרצה: python3 claude/b191/patch_warm_b191.py   (על landing-pages/landing_option2_warmup.html בענף; אחר כך python3 claude/b182/build_leads_page.py)
פריסה ל-main רק אחרי 'מאשר' של יהב."""
import os, sys
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(root, 'landing-pages', 'landing_option2_warmup.html')
h = open(p, encoding='utf-8').read()
if 'var AUTO_NEXT' in h:
    print('already patched'); sys.exit(0)
def rep(old, new):
    global h
    assert h.count(old) == 1, 'anchor not found or not unique: ' + old[:90]
    h = h.replace(old, new, 1)

rep("var PLACEHOLDER_COUNTS = true;",
    "var AUTO_NEXT = true;             /* מע55 (30.12): בסוף סרטון 1-3 עוברים אוטומטית לשלב הבא ומנסים לנגן את הסרטון הבא (26% הגיעו לסרטון 2 ולא לחצו נגן) */\nvar PLACEHOLDER_COUNTS = true;")
# mp4
rep("v.addEventListener('ended', function(){ notePct(n, 100); try { localStorage.removeItem(posKey(n)); } catch(e) {} });",
    "v.addEventListener('ended', function(){ notePct(n, 100); try { localStorage.removeItem(posKey(n)); } catch(e) {} autoNext(n); });")
# vimeo
rep("pl.on('ended', function(){ notePct(n, 100); });", "pl.on('ended', function(){ notePct(n, 100); autoNext(n); });")
# youtube
rep("if (e.data === 0) notePct(n, 100); }", "if (e.data === 0) { notePct(n, 100); autoNext(n); } }")
# הפונקציה
rep("var preloaded = {};\nfunction preloadNext(n) {",
    """/* מע55 (30.12): מעבר אוטומטי לסרטון הבא. בסוף סרטון 1-3: יציאה ממסך מלא, מעבר לשלב הבא (how=auto, נרשם כ-stage_N כרגיל + אירוע auto_next)
   וניסיון ניגון של הסרטון הבא. אם הדפדפן חוסם (אין מחווה) - נשאר הנגן עם כפתור הניגון ונרשם auto_play_blocked. לא קופצים אם הצופה כבר עבר שלב בעצמו או אם הדף ברקע. */
function autoNext(n) {
  if (!AUTO_NEXT || n >= 4 || state.stage !== n) return;
  if (document.visibilityState === 'hidden') return;
  var cur = document.querySelector('.video-box[data-video="' + n + '"] video');
  try { if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen(); else if (cur && cur.webkitDisplayingFullscreen && cur.webkitExitFullscreen) cur.webkitExitFullscreen(); } catch(e) {}
  track('auto_next', { video: n });
  showStage(n + 1, 'auto');
  var box = document.querySelector('.video-box[data-video="' + (n + 1) + '"]'), v = box && box.querySelector('video');
  if (!v) return;
  try { var pr = v.play(); if (pr && pr.catch) pr.catch(function(){ track('auto_play_blocked', { video: n + 1 }); }); } catch(e) {}
}
var preloaded = {};
function preloadNext(n) {""")
open(p, 'w', encoding='utf-8').write(h)
print('patched', p, len(h), 'bytes')
