# ב161: כותרת המייל "תשובות לפני השיחה" (תרחיש 6589166, מודול 5) - מי שמילא את כל השאלון (how=done) מקבל כותרת "🔥 ליד חם מאוד - מילא את כל השאלון".
# קוד ל-workbench (Composio, session "five"): קורא את הבלופרינט, מחליף רק את subject של מודול 5, ושולח PATCH. בלי שינוי אחר.
# שימוש: להריץ אחרי "מאשר ב161". DRY=True מדפיס בלי לשלוח. הורץ 16.12 12:15 (lastEdit 2026-12-16T10:15:33Z), אומת ב-GET.
import json
DRY = False
SID = 6589166
OLD = '📝 תשובות לפני השיחה: {{1.name}} ({{if(1.how = "done"; "הושלם"; "דולג, " + ifempty(1.quiz_pct; "0") + "%")}})'
NEW = '{{if(1.how = "done"; "🔥 ליד חם מאוד - מילא את כל השאלון: " + 1.name; "📝 תשובות לפני השיחה: " + 1.name + " (דולג, " + ifempty(1.quiz_pct; "0") + "%)")}}'
def bld_px(**kw):
    x = proxy_execute(**kw)
    if isinstance(x, tuple):
        if x[1] and not x[0]: raise RuntimeError(str(x[1])[:300])
        x = x[0]
    return x.get('response', x) if isinstance(x, dict) else x
bp = bld_px(toolkit='make', endpoint='https://eu1.make.com/api/v2/scenarios/%d/blueprint' % SID, method='GET')['blueprint']
bp = json.loads(json.dumps(bp, ensure_ascii=False))  # ה-SmartDict של ה-workbench מחזיר עותק בכל קריאה - שינוי ישיר לא נשמר
flow = bp['flow']; m5 = [m for m in flow if m['id'] == 5][0]
subj = m5['mapper']['subject']; assert OLD in subj, subj
m5['mapper']['subject'] = subj.replace(OLD, NEW)
open('/mnt/files/d1612/bp_6589166_b161.json', 'w').write(json.dumps(bp, ensure_ascii=False))
body = {'blueprint': json.dumps({'name': bp.get('name'), 'flow': flow, 'metadata': bp.get('metadata', {})}, ensure_ascii=False)}  # בלי scheduling (webhook: 'immediately' נדחה ב-PATCH)
res = None if DRY else bld_px(toolkit='make', endpoint='https://eu1.make.com/api/v2/scenarios/%d?confirmed=true' % SID, method='PATCH', body=body)
(m5['mapper']['subject'], str(res)[:400])
