#!/usr/bin/env python3
"""ב155/ב156: בונה תצוגה מקדימה לבן מתוך הדפים בענף. שום דבר לא נשלח: ההוקים של Make חסומים, בלי GTM, בלי פיקסל, בלי ליד מנג'ר.
שימוש: mk_preview.py <landing_option2_pre.html> <landing_option2_warmup.html> <params.js> <outdir>"""
import sys, os, re
pre, warm, params, out = sys.argv[1:5]
os.makedirs(os.path.join(out, 'shared'), exist_ok=True); os.makedirs(os.path.join(out, 'marketers'), exist_ok=True)
STUB = ("<script>/* תצוגה מקדימה: בלי שליחות */window.__PREVIEW=1;(function(){var f=window.fetch;window.fetch=function(u,o){"
        "if(/make\\.com|facebook|google/.test(String(u)))return Promise.resolve(new Response('{}',{status:200,headers:{'Content-Type':'application/json'}}));"
        "return f.apply(this,arguments);};navigator.sendBeacon=function(){return true;};window.fbq=function(){};window.loadFacebookPixel=function(){};window.dataLayer=window.dataLayer||[];})();</script>\n"
        "<style>.pv-badge{position:fixed;top:0;left:0;z-index:99;background:#f59e0b;color:#000;font:700 11px/1 Heebo,sans-serif;padding:6px 10px;border-radius:0 0 8px 0;}</style>\n")
BADGE = '<div class="pv-badge">תצוגה מקדימה · לא נשלח כלום</div>\n'
def conv(src, dst):
    s = open(src, encoding='utf-8').read()
    s = re.sub(r'<script>\s*\(function\(w,d,s,l,i\)\{.*?GTM-WHCW874B\'\);\s*</script>', '', s, flags=re.S)         # GTM
    s = re.sub(r'<noscript><iframe src="https://www\.googletagmanager\.com[^<]*</iframe></noscript>', '', s)
    s = s.replace('<script src="/shared/params.js"></script>', '<script src="shared/params.js"></script>')
    s = s.replace('<script src="/shared/pixels.js"></script>', '').replace('<script src="/shared/countdown.js"></script>', '')
    s = s.replace("'/marketers/marketers.json'", "'marketers/marketers.json'").replace('"/marketers/marketers.json"', '"marketers/marketers.json"')
    s = s.replace('<meta name="robots" content="noindex"/>', '', 1)
    s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex"/>\n' + STUB, 1)
    s = s.replace('<body>', '<body>\n' + BADGE, 1)
    assert 'googletagmanager.com/gtm.js' not in s and '/shared/' not in s
    open(dst, 'w', encoding='utf-8').write(s)
conv(pre, os.path.join(out, 'pre.html'))
conv(warm, os.path.join(out, 'landing_option2_warmup.html'))
open(os.path.join(out, 'shared', 'params.js'), 'w', encoding='utf-8').write(open(params, encoding='utf-8').read())
open(os.path.join(out, 'marketers', 'marketers.json'), 'w').write('{}')
print('preview ok')
