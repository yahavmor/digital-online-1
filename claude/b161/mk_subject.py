# ב161: כותרת המייל "תשובות לפני השיחה" (תרחיש 6589166, מודול 5) - מי שמילא את כל השאלון (how=done) מקבל כותרת "🔥 ליד חם מאוד - מילא את כל השאלון".
# קוד ל-workbench (Composio, session "five"): קורא את הבלופרינט, מחליף רק את subject של מודול 5, ושולח PATCH. בלי שינוי אחר.
# שימוש: להריץ אחרי "מאשר ב161". DRY=True מדפיס בלי לשלוח.
import json
DRY = False
SID = 6589166
OLD = '📝 תשובות לפני השיחה: {{1.name}} ({{if(1.how = "done"; "הושלם"; "דולג, " + ifempty(1.quiz_pct; "0") + "%")}})'
NEW = '{{if(1.how = "done"; "🔥 ליד חם מאוד - מילא את כל השאלון: " + 1.name; "📝 תשובות לפני השיחה: " + 1.name + " (דולג, " + ifempty(1.quiz_pct; "0") + "%)")}}'
r = proxy_execute(toolkit='make', endpoint='https://eu1.make.com/api/v2/scenarios/%d/blueprint' % SID, method='GET')
if isinstance(r, tuple): r = r[0] or r[1]
bp = r['data']['response']['data'] if 'response' in r.get('data', {}) else r['data']
bp = bp.get('data', bp)
flow = bp['flow']; m5 = [m for m in flow if m['id'] == 5][0]
subj = m5['mapper']['subject']; assert OLD in subj, subj
m5['mapper']['subject'] = subj.replace(OLD, NEW)
open('/mnt/files/d1612/bp_6589166_b161.json', 'w').write(json.dumps(bp, ensure_ascii=False))
body = {'blueprint': json.dumps({'name': bp.get('name'), 'flow': flow, 'metadata': bp.get('metadata', {})}, ensure_ascii=False), 'scheduling': json.dumps(bp.get('scheduling') or {'type': 'indefinitely'})}
res = None if DRY else proxy_execute(toolkit='make', endpoint='https://eu1.make.com/api/v2/scenarios/%d?confirmed=true' % SID, method='PATCH', body=body)
(m5['mapper']['subject'], str(res)[:400])
