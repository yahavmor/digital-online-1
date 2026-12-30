# ע55 (30.12, 'מאשר' יהב): החלפת סרטוני החימום 2-4 בסט v2 לגרסאות עם פתיחה שעונה על הסרטון הקודם
# (סרטון 2 גרסה 5, סרטונים 3 ו-4 גרסה 4). הקבצים: w38_2_v5_720p.mp4, w38_3_v4_720p.mp4, w38_4_v4_720p.mp4 (+ פוסטרים),
# קודדו מהקבצים של העריכה (1080x1920) לאותו פרופיל של הסט הקיים (406x720, h264 high, aac 96k). הסט v1 (ע38) לא השתנה.
import os, re, sys
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(root, 'landing-pages', 'landing_option2_warmup.html')
h = open(p, encoding='utf-8').read()
def rep(old, new):
    global h
    assert h.count(old) == 1, ('not unique/missing', old[:80])
    h = h.replace(old, new)
rep("  v2: {   /* הסט החדש לפי ההנחיות של בן (ע48, 20.12; סרטון 2 = גרסה 4) - כרגע רק ללידים של רמי */",
    "  v2: {   /* הסט החדש לפי ההנחיות של בן (ע48, 20.12); ע55 (30.12, מאשר יהב): סרטונים 2-4 עם פתיחה שעונה על הסרטון הקודם - סרטון 2 גרסה 5, סרטונים 3-4 גרסה 4 */")
rep("    2: {type:'mp4', src:'w38_2_v2_720p.mp4', poster:'w38_2_v2_poster.jpg', vtt:'', dur:90, vert:1},",
    "    2: {type:'mp4', src:'w38_2_v5_720p.mp4', poster:'w38_2_v5_poster.jpg', vtt:'', dur:86, vert:1},")
rep("    3: {type:'mp4', src:'w38_3_v2_720p.mp4', poster:'w38_3_v2_poster.jpg', vtt:'', dur:67, vert:1},",
    "    3: {type:'mp4', src:'w38_3_v4_720p.mp4', poster:'w38_3_v4_poster.jpg', vtt:'', dur:67, vert:1},")
rep("    4: {type:'mp4', src:'w38_4_v2_720p.mp4', poster:'w38_4_v2_poster.jpg', vtt:'', dur:74, vert:1}",
    "    4: {type:'mp4', src:'w38_4_v4_720p.mp4', poster:'w38_4_v4_poster.jpg', vtt:'', dur:74, vert:1}")
open(p, 'w', encoding='utf-8').write(h)
print('patched', p)
