#!/usr/bin/env python3
"""ב160: דף בדיקה לדף המקדים (עותק לא מקושר של landing_option2_pre.html מ-main) - הטופס שולח לדף הבדיקה של המשפך
(lp2w-test-c5a112.html) במקום למשפך החי. בלי ליד אמיתי ובלי התראות: ההוקים של Make חסומים, בלי GTM ובלי פיקסל,
הזרוע נכפית ל-warmup, noindex וסימון "גרסה לבדיקה". לא משנה את הדף המקדים עצמו.
שימוש: mk_testpre.py <landing_option2_pre.html מ-main> <out.html>"""
import sys, re, hashlib
src, dst = sys.argv[1:3]
STUB = ("<script>/* דף בדיקה: בלי שליחות */window.__TESTPAGE=1;(function(){var f=window.fetch;window.fetch=function(u,o){"
        "if(/make\\.com|facebook|google/.test(String(u)))return Promise.resolve(new Response('{}',{status:200,headers:{'Content-Type':'application/json'}}));"
        "return f.apply(this,arguments);};navigator.sendBeacon=function(){return true;};window.fbq=function(){};window.loadFacebookPixel=function(){};window.dataLayer=window.dataLayer||[];})();</script>\n"
        "<meta name=\"robots\" content=\"noindex,nofollow\"/>\n"
        "<style>.pv-badge{position:fixed;top:0;left:0;z-index:99;background:#f59e0b;color:#000;font:700 11px/1 Heebo,sans-serif;padding:6px 10px;border-radius:0 0 8px 0;}</style>\n")
BADGE = '<div class="pv-badge">גרסה לבדיקה · לא נשלח כלום · לא מקושר</div>\n'
s = open(src, encoding='utf-8').read()
n0 = len(s)
s, k1 = re.subn(r'<script>\s*\(function\(w,d,s,l,i\)\{.*?GTM-WHCW874B\'\);\s*</script>', '', s, flags=re.S)
s, k2 = re.subn(r'<noscript><iframe src="https://www\.googletagmanager\.com[^<]*</iframe></noscript>', '', s)
s, k3 = re.subn(r'<script src="/shared/pixels\.js"></script>', '', s)
assert k1 == 1 and k2 == 1 and k3 == 1, (k1, k2, k3)
s = s.replace('<head>', '<head>\n' + STUB, 1).replace('<body>', '<body>\n' + BADGE, 1)
# הזרוע נכפית ל-warmup (גם אם WARMUP_SHARE ישתנה)
old_f = "var f = ((new URLSearchParams(location.search).get('lp2v')) || '').toLowerCase();"
assert s.count(old_f) == 1
s = s.replace(old_f, "var f = 'warmup'; /* דף בדיקה: תמיד משפך החימום */", 1)
# המעבר - לדף הבדיקה של המשפך
assert s.count("'landing_option2_warmup.html'") == 1
s = s.replace("'landing_option2_warmup.html'", "'lp2w-test-c5a112.html'", 1)
assert 'googletagmanager.com' not in s and 'pixels.js' not in s and '__TESTPAGE' in s and 'noindex' in s
assert "'lp2w-test-c5a112.html'" in s and "var f = 'warmup'" in s
open(dst, 'w', encoding='utf-8').write(s)
print('test pre page ok', dst, hashlib.md5(s.encode()).hexdigest()[:8], n0, '->', len(s))
