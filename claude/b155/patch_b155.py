#!/usr/bin/env python3
"""ב155: טלאי לדף הלידים (landing_option2.html) - זרוע 'warmup' לצד 'video' ו-'funnel6'.
- חלוקה לפי ליד לכל המשווקים: WARMUP_SHARE=0.5 - מחצית הלידים למשפך החימום, מחצית למסלול הנוכחי (שבתוכו video/funnel6 50/50).
- ?lp2v=warmup / video / funnel6 כופה זרוע (בדיקות, הדף המקדים של ב156).
- אחרי הטופס: גרסת warmup שומרת את הפרטים ב-sessionStorage (lp2_lead, כמו video) ומפנה ל-landing_option2_warmup.html
  עם אותם פרמטרים בכתובת (marketer, utm), בלי טלפון ומייל.
שימוש: python3 patch_b155.py <landing_option2.html> [--out <file>]  (ברירת מחדל: כותב על הקובץ).
הגנה: בודק שהקטעים הצפויים קיימים בדיוק פעם אחת, אחרת יוצא בלי לשנות."""
import sys, hashlib, re

def h(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()[:16]

OLD_VAR = """  var lp2Variant = (function(){
    var f = ((new URLSearchParams(location.search).get('lp2v')) || '').toLowerCase();
    if (f === 'video' || f === 'funnel6') return f;
    try { var sv = sessionStorage.getItem('lp2_variant'); if (sv === 'video' || sv === 'funnel6') return sv; } catch(e) {}
    var v = Math.random() < 0.5 ? 'video' : 'funnel6';
    try { sessionStorage.setItem('lp2_variant', v); } catch(e) {}
    return v;
  })();"""
NEW_VAR = """  /* ב155 (13.12): זרוע שלישית 'warmup' (משפך החימום, 4 שלבים), לכל המשווקים, חלוקה לפי ליד:
     WARMUP_SHARE = חלק הלידים שמופנים למשפך החימום; השאר למסלול הנוכחי (video/funnel6 50/50). ?lp2v= כופה זרוע. */
  var WARMUP_SHARE = 0.5;
  var lp2Variant = (function(){
    var f = ((new URLSearchParams(location.search).get('lp2v')) || '').toLowerCase();
    if (f === 'video' || f === 'funnel6' || f === 'warmup') return f;
    try { var sv = sessionStorage.getItem('lp2_variant'); if (sv === 'video' || sv === 'funnel6' || sv === 'warmup') return sv; } catch(e) {}
    var r = Math.random();
    var v = r < WARMUP_SHARE ? 'warmup' : ((r - WARMUP_SHARE) / (1 - WARMUP_SHARE || 1) < 0.5 ? 'video' : 'funnel6');
    try { sessionStorage.setItem('lp2_variant', v); } catch(e) {}
    return v;
  })();"""

OLD_GO = """  if (lp2Variant === 'video') {
    /* ב143: הפרטים לדף הסרטון עוברים ב-sessionStorage בלבד - הכתובת נשארת בלי טלפון ומייל */
    try { sessionStorage.setItem('lp2_lead', JSON.stringify({name: name, phone: phone, email: email, marketer: mkCode, variant: 'video', src: p.src || '', ts: Date.now()})); } catch(e) {}
    window.location.href = 'landing_option2_call.html' + location.search;
    return;
  }"""
NEW_GO = """  if (lp2Variant === 'video' || lp2Variant === 'warmup') {
    /* ב143: הפרטים לדף הסרטון עוברים ב-sessionStorage בלבד - הכתובת נשארת בלי טלפון ומייל. ב155: אותו דבר למשפך החימום. */
    try { sessionStorage.setItem('lp2_lead', JSON.stringify({name: name, phone: phone, email: email, marketer: mkCode, variant: lp2Variant, src: p.src || '', ts: Date.now()})); } catch(e) {}
    window.location.href = (lp2Variant === 'warmup' ? 'landing_option2_warmup.html' : 'landing_option2_call.html') + location.search;
    return;
  }"""

def main():
    args = sys.argv[1:]
    if not args: print(__doc__); sys.exit(2)
    src = args[0]; out = src
    if '--out' in args: out = args[args.index('--out') + 1]
    s = open(src, encoding='utf-8').read()
    print('in :', src, h(s))
    for old, name in ((OLD_VAR, 'variant'), (OLD_GO, 'redirect')):
        n = s.count(old)
        if n != 1:
            print('ABORT: block', name, 'found', n, 'times (expected 1) - page changed, patch not applied'); sys.exit(1)
    s = s.replace(OLD_VAR, NEW_VAR).replace(OLD_GO, NEW_GO)
    open(out, 'w', encoding='utf-8').write(s)
    print('out:', out, h(s))

if __name__ == '__main__': main()
