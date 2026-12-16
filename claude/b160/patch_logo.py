#!/usr/bin/env python3
"""ב160: הלוגו של דיגיטל אונליין (img/logo_digitalonline.png, מהאתר הראשי) בסרגל העליון של דף המשפך landing_option2_warmup.html,
במקום לוגו הטקסט "D DIGITAL ONLINE". הסרגל משותף ל-4 השלבים, לשאלון ולמסך התודה (עמוד אחד). בלי שינוי אחר.
שימוש: patch_logo.py <landing_option2_warmup.html> <out.html>"""
import sys, hashlib
src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()
old_html = '<span class="logo"><i>D</i>DIGITAL ONLINE</span>'
new_html = '<span class="logo"><img class="logo-img" src="img/logo_digitalonline.png" alt="דיגיטל אונליין" width="400" height="252" decoding="async"/></span>'
old_css = '.logo i{width:26px;height:26px;border-radius:7px;background:linear-gradient(135deg,var(--cyan),var(--cyan2));display:inline-flex;align-items:center;justify-content:center;font-style:normal;color:#04131c;font-size:13px;font-weight:900;}'
new_css = old_css + '\n.logo-img{height:56px;width:auto;display:block;}'
assert s.count(old_html) == 1 and s.count(old_css) == 1, (s.count(old_html), s.count(old_css))
s = s.replace(old_html, new_html, 1).replace(old_css, new_css, 1)
assert 'DIGITAL ONLINE</span>' not in s and s.count('logo_digitalonline.png') == 1
open(dst, 'w', encoding='utf-8').write(s)
print('logo patch ok', dst, hashlib.md5(s.encode()).hexdigest()[:8])
