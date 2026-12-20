# ב167: מוסיף לדף משפך החימום (landing_option2_warmup.html) מדידה לכל סרטון: 3 / 10 / 30 שניות (vt_N), תיוג גרסת סרטונים (vver),
# וסנכרון למאגר 148094 גם בסוף סרטון. שימוש: python3 patch_warm.py <מקור> <פלט>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:70], s.count(old))
    s = s.replace(old, new)
rep("var SCORE = { lead: 10, v1: 25, v2: 45, v3: 65, v4: 85, call: 100 };",
    "var SCORE = { lead: 10, v1: 25, v2: 45, v3: 65, v4: 85, call: 100 };\n"
    "/* ב167: מדידה לכל סרטון - שניות צפייה (3/10/30) ותיוג גרסת הסרטונים. כשיעלו הגרסאות החדשות: VIDEO_VER לפי החלוקה (חצי-חצי), וה-src ב-VIDEOS לפי הגרסה. */\n"
    "var VIDEO_VER = 'v1';             /* גרסת הסרטונים שמוצגת (v1 = הסרטונים הנוכחיים). נשלח בכל אירוע ובכל רשומה במאגר */\n"
    "var SEC_MARKS = [3, 10, 30];      /* שניות צפייה שנמדדות לכל סרטון, בנוסף ל-25/50/75/100 אחוז */")
rep("var state = { stage: 0, reached: {}, pct: {1:0,2:0,3:0,4:0}, started: {}, ms: {1:{},2:{},3:{},4:{}}, sig: {},",
    "var state = { stage: 0, reached: {}, pct: {1:0,2:0,3:0,4:0}, started: {}, ms: {1:{},2:{},3:{},4:{}}, sec: {1:{},2:{},3:{},4:{}}, sig: {},")
rep("  if (!state.quiz) state.quiz = { a: {}, i: 0, opened: 0, started: 0, done: 0, skipped: 0, skip_q: 0, wa: 0 };\n})();",
    "  if (!state.quiz) state.quiz = { a: {}, i: 0, opened: 0, started: 0, done: 0, skipped: 0, skip_q: 0, wa: 0 };\n"
    "  if (!state.sec) state.sec = {1:{},2:{},3:{},4:{}};   /* ב167: מצב שנשמר לפני המדידה בשניות */\n})();")
rep("  var b = { metric: 'warm_event', ev: ev, panel: 'w' + (state.stage || 1), stage: state.stage || 1, page: PAGE, marketer: mkCode, variant: VARIANT, score: state.score, lid: lead.lid };",
    "  var b = { metric: 'warm_event', ev: ev, panel: 'w' + (state.stage || 1), stage: state.stage || 1, page: PAGE, marketer: mkCode, variant: VARIANT, score: state.score, lid: lead.lid, vver: VIDEO_VER };")
rep("    quiz_pct: quizPct(), quiz_last_q: quizAnswered(), quiz_done: state.quiz.done ? 'yes' : 'no', quiz_skipped: state.quiz.skipped ? 'yes' : 'no' };\n  if (extra) for (var k in extra) b[k] = extra[k];\n  return b;\n}",
    "    quiz_pct: quizPct(), quiz_last_q: quizAnswered(), quiz_done: state.quiz.done ? 'yes' : 'no', quiz_skipped: state.quiz.skipped ? 'yes' : 'no',\n"
    "    vver: VIDEO_VER, vt_1: vt(1), vt_2: vt(2), vt_3: vt(3), vt_4: vt(4) };   /* ב167: גרסת הסרטונים + סימני הצפייה לכל סרטון (\"3,10,30,end\") */\n"
    "  if (extra) for (var k in extra) b[k] = extra[k];\n  return b;\n}\n"
    "function vt(n) { var a = []; SEC_MARKS.forEach(function(s){ if (state.sec[n] && state.sec[n][s]) a.push(String(s)); }); if (state.ms[n] && state.ms[n][100]) a.push('end'); return a.join(','); }")
rep("  crossed.forEach(function(d){ track('video_' + d, { video: n, pct: d }); });\n  if (becameSig || scoreChanged) syncLead('video_' + n + '_' + p);\n}",
    "  crossed.forEach(function(d){ track('video_' + d, { video: n, pct: d }); });\n"
    "  if (becameSig || scoreChanged || crossed.indexOf(100) >= 0) syncLead('video_' + n + '_' + p);   /* ב167: גם סוף הסרטון נשמר במאגר */\n}\n"
    "/* ב167: שניות צפייה - 3 / 10 / 30. כל סף נרשם פעם אחת לסרטון (גם אחרי רענון), כאירוע לגיליון וברשומת המאגר */\n"
    "function noteSec(n, sec) {\n"
    "  if (!state.sec[n]) state.sec[n] = {};\n"
    "  var crossed = SEC_MARKS.filter(function(s){ return !state.sec[n][s] && sec >= s; });\n"
    "  if (!crossed.length) return;\n"
    "  crossed.forEach(function(s){ state.sec[n][s] = 1; }); save();\n"
    "  crossed.forEach(function(s){ track('video_s' + s, { video: n, sec: s }); });\n"
    "  syncLead('video_' + n + '_s' + crossed[crossed.length - 1]);\n"
    "}")
rep("    v.addEventListener('timeupdate', function(){ if (v.duration) { notePct(n, v.currentTime / v.duration * 100); try { localStorage.setItem(posKey(n), String(Math.floor(v.currentTime))); } catch(e) {} } });",
    "    v.addEventListener('timeupdate', function(){ if (v.duration) { notePct(n, v.currentTime / v.duration * 100); noteSec(n, v.currentTime); try { localStorage.setItem(posKey(n), String(Math.floor(v.currentTime))); } catch(e) {} } });")
rep("pl.on('timeupdate', function(d){ notePct(n, d.percent * 100); });",
    "pl.on('timeupdate', function(d){ notePct(n, d.percent * 100); noteSec(n, d.seconds || 0); });")
rep("      setInterval(function(){ try { var du = pl.getDuration(); if (du) notePct(n, pl.getCurrentTime() / du * 100); } catch(e) {} }, 2000); };",
    "      setInterval(function(){ try { var du = pl.getDuration(); if (du) { notePct(n, pl.getCurrentTime() / du * 100); noteSec(n, pl.getCurrentTime()); } } catch(e) {} }, 2000); };")
rep("   מעבר בין שלבים לא נרשם כליד חדש (המפתח במאגר הוא טלפון+שלב). */",
    "   מעבר בין שלבים לא נרשם כליד חדש (המפתח במאגר הוא טלפון+שלב).\n"
    "   ב167 (20.12): מדידה לכל סרטון - 3/10/30 שניות (video_s3/s10/s30 לגיליון, vt_N ברשומת המאגר) + תיוג גרסת סרטונים (vver) בכל אירוע ורשומה. */")
open(dst, 'w', encoding='utf-8').write(s)
print("ok", len(s))
