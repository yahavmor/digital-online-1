#!/usr/bin/env python3
"""ב156.1 (15.12, "מאשר (יהב)" במסר הראשי 15.12 סעיף 5): מדידת מבקרים אמיתיים בדף המקדים של רחל.
מוסיף ל-landing-pages/landing_option2_pre.html:
 1. בלוק מעקב (אחרי מונה f2_entry הקיים): אירוע pre_view לגיליון האירועים (ההוק של דפי NLP, variant=pre),
    עם sid, vid (localStorage nlp_vid, משותף עם דפי NLP), dev, qs, ו-x: int=1 (קישורי test/claude/internal), mk=<משווק>.
    פעם אחת לכל שם אירוע, sendBeacon עם גיבוי fetch - כמו nlp/lesson.html.
 2. אירוע pre_lead בשליחת טופס תקינה (לפני המעבר לדף הבא), x מכיל גם v=<זרוע: funnel6/video/warmup>.
לא נוגע בשום דבר אחר בדף (המונה המצטבר f2_entry, הליד מנג'ר, מסע הליד, הפיקסל וההפניות נשארים).
שימוש: python3 patch_pre_track.py <src landing_option2_pre.html> <dst>
"""
import sys, re
src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()

ENTRY = """try {
  fetch(TRACK_HOOK,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({metric:'entry',panel:PANEL})}).catch(function(){});
} catch(e) {}
"""
assert h.count(ENTRY) == 1, 'entry block not found once'
BLOCK = ENTRY + """/* ב156.1 (15.12, מאשר יהב): מדידת מבקרים אמיתיים בדף המקדים - אירוע pre_view לגיליון האירועים של דפי NLP (variant=pre),
   לפי מבקר (vid ב-localStorage nlp_vid, משותף עם דפי NLP), עם סימון בדיקות (int=1) והמשווק מהקישור (mk=). pre_lead בשליחת הטופס.
   המונה המצטבר f2_entry למעלה נשאר כמו שהוא. בלי פרטים אישיים: רק מזהים אקראיים, מכשיר ומחרוזת הכתובת. */
(function(){
  try {
    var TRK = 'https://hook.eu1.make.com/axjt5wu2oh5vf4zz9uut24s1m79ot6jc';
    var uid = function(){ return (self.crypto && crypto.randomUUID) ? crypto.randomUUID() : (Date.now().toString(36)+Math.random().toString(36).slice(2)); };
    var sid = uid(), t0 = Date.now(), vid = '', INT = false;
    try { var ls = localStorage; vid = ls.getItem('nlp_vid') || ''; if (!vid) { vid = uid(); ls.setItem('nlp_vid', vid); }
          if (/test|claude|internal/i.test(location.search)) ls.setItem('nlp_int', '1'); INT = ls.getItem('nlp_int') === '1'; } catch(e) {}
    var ua = navigator.userAgent || '';
    var os = /iPhone|iPad|iPod/.test(ua) ? 'ios' : /Android/.test(ua) ? 'android' : /Windows/.test(ua) ? 'win' : /Mac OS X/.test(ua) ? 'mac' : 'other';
    var app = /Instagram/.test(ua) ? 'ig' : /FBAN|FBAV|FB_IAB/.test(ua) ? 'fb' : 'web';
    var dev = (/Mobi|Android|iPhone/.test(ua) ? 'm' : 'd') + '-' + os + '-' + app;
    var qq = new URLSearchParams(location.search);
    var mk = (qq.get('marketer') || qq.get('aff') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 24);
    var sent = {};
    window.__preTrack = function(ev, extra){
      try {
        if (sent[ev]) return; sent[ev] = 1;
        var x = []; if (INT) x.push('int=1'); if (mk) x.push('mk=' + mk); if (extra) x.push(extra);
        var f = new URLSearchParams({ ev: ev, variant: 'pre', sid: sid, qs: location.search.slice(1), vid: vid, dev: dev, sec_on_page: String(Math.round((Date.now()-t0)/1000)), x: x.join(';') });
        if (!(navigator.sendBeacon && navigator.sendBeacon(TRK, f))) fetch(TRK, { method: 'POST', body: f, mode: 'no-cors', keepalive: true });
      } catch(e) {}
    };
    window.__preTrack('pre_view');
  } catch(e) {}
})();
"""
h = h.replace(ENTRY, BLOCK)

LEAD_ANCHOR = "  try { await Promise.race([Promise.allSettled([lmReq, ingReq]), new Promise(function(r){ setTimeout(r, 6000); })]); } catch(e) {}\n"
assert h.count(LEAD_ANCHOR) == 1, 'lead anchor not found once'
h = h.replace(LEAD_ANCHOR, "  try { if (window.__preTrack) window.__preTrack('pre_lead', 'v=' + lp2Variant); } catch(e) {} /* ב156.1: ליד מהדף המקדים לגיליון האירועים (בלי פרטים אישיים) */\n" + LEAD_ANCHOR)
open(dst, 'w', encoding='utf-8').write(h)
print('ok', len(h))
