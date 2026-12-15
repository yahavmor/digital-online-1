#!/usr/bin/env python3
"""ב155.2: דף בדיקה לבן בטלפון - עותק של דף המשפך בכתובת שלא מקושרת מאף מקום, עם סימון בדיקה, בלי ניתוב ובלי שליחות:
ההוקים של Make חסומים, בלי GTM ובלי פיקסל. הסרטונים נטענים מאותה תיקייה (landing-pages/w38_*).
שימוש: mk_testpage.py <landing_option2_warmup.html> <out.html>   (העלאה ל-main רק אחרי "מאשר" של יהב)"""
import sys, re, hashlib
src, dst = sys.argv[1:3]
STUB = ("<script>/* דף בדיקה: בלי שליחות */window.__TESTPAGE=1;(function(){var f=window.fetch;window.fetch=function(u,o){"
        "if(/make\\.com|facebook|google/.test(String(u)))return Promise.resolve(new Response('{}',{status:200,headers:{'Content-Type':'application/json'}}));"
        "return f.apply(this,arguments);};navigator.sendBeacon=function(){return true;};window.fbq=function(){};window.loadFacebookPixel=function(){};window.dataLayer=window.dataLayer||[];})();</script>\n"
        "<style>.pv-badge{position:fixed;top:0;left:0;z-index:99;background:#f59e0b;color:#000;font:700 11px/1 Heebo,sans-serif;padding:6px 10px;border-radius:0 0 8px 0;}</style>\n")
BADGE = '<div class="pv-badge">גרסה לבדיקה · לא נשלח כלום · לא מקושר</div>\n'
s = open(src, encoding='utf-8').read()
s = re.sub(r'<script>\s*\(function\(w,d,s,l,i\)\{.*?GTM-WHCW874B\'\);\s*</script>', '', s, flags=re.S)
s = re.sub(r'<noscript><iframe src="https://www\.googletagmanager\.com[^<]*</iframe></noscript>', '', s)
s = s.replace('<script src="/shared/pixels.js"></script>', '')
assert 'noindex' in s
s = s.replace('<head>', '<head>\n' + STUB, 1).replace('<body>', '<body>\n' + BADGE, 1)
s = s.replace("var PAGE = 'landing_option2_warmup';", "var PAGE = 'landing_option2_warmup_test';", 1)
assert 'googletagmanager.com/gtm.js' not in s and 'pixels.js' not in s and '__TESTPAGE' in s and "'landing_option2_warmup_test'" in s
open(dst, 'w', encoding='utf-8').write(s)
print('test page ok', dst, hashlib.md5(s.encode()).hexdigest()[:8])
