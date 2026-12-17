# ב163: בונה את הבלופרינטים של שני תרחישי ה-Make (כפי שנוצרו 17.12: 9246884 ו-9246885) - בלי מפתח.
# python3 claude/b163/mk_bp.py  →  bp_A.json, bp_B.json ליד הסקריפט
import json, os
HID, DSID = 4313698, 301177           # הוק "ב163 - שיעור DM: אירועים מהדף", מאגר "NLP - ב163 תגית רכש"
SHEET = '1F66pK4B7LGgTddZC8LmWiTSp15ALOq_6Q6yCxt1w7UM'
def http(i, name, key_ref, sub, tag, flt):
    return {'id': i, 'module': 'http:ActionSendData', 'version': 3, 'parameters': {'handleErrors': True, 'useNewZLibDeCompress': True}, 'filter': flt,
            'mapper': {'ca': '', 'qs': [], 'url': 'https://api.manychat.com/fb/subscriber/addTagByName', 'data': '{"subscriber_id": ' + sub + ', "tag_name": "' + tag + '"}', 'gzip': True, 'method': 'post',
                       'headers': [{'name': 'Authorization', 'value': 'Bearer {{trim(' + key_ref + ')}}'}, {'name': 'Content-Type', 'value': 'application/json'}], 'timeout': '20', 'useMtls': False, 'authPass': '', 'authUser': '', 'bodyType': 'raw', 'contentType': 'application/json',
                       'serializeUrl': False, 'shareCookies': False, 'parseResponse': True, 'followRedirect': True, 'useQuerystring': False, 'followAllRedirects': False, 'rejectUnauthorized': True},
            'metadata': {'designer': {'x': 300 * i, 'y': 0, 'name': name}}}
META = {'version': 1, 'scenario': {'roundtrips': 1, 'maxErrors': 3, 'autoCommit': True, 'autoCommitTriggerLast': True, 'sequential': False, 'slots': None, 'confidential': False, 'dataloss': False, 'dlq': False, 'freshVariables': False}, 'designer': {'orphans': []}}
tagmap = '{{switch(1.ev; "ldm_view"; "b163_enter"; "ldm_play"; "b163_play"; "ldm_50"; "b163_50"; "ldm_90"; "b163_90"; "ldm_offer"; "b163_offer_click"; "")}}'
A = {'name': "ב163 - שיעור DM: אירוע מהדף → תגית במניצ'אט (טיוטה, לא פעיל)", 'flow': [
    {'id': 1, 'module': 'gateway:CustomWebHook', 'version': 1, 'parameters': {'hook': HID, 'maxResults': 1}, 'mapper': {}, 'metadata': {'designer': {'x': 0, 'y': 0, 'name': 'lesson_dm: ev, mc, sid, vid, int, page'}}},
    {'id': 2, 'module': 'util:SetVariables', 'version': 1, 'parameters': {}, 'mapper': {'scope': 'roundtrip', 'variables': [{'name': 'mc_key', 'value': ''}, {'name': 'tag', 'value': tagmap}]}, 'metadata': {'designer': {'x': 300, 'y': 0, 'name': "מפתח API של מניצ'אט - להדביק ב-mc_key (לא במסמכים). שמות התגיות לפי האירוע"}}},
    http(3, "הוספת תגית למנוי (addTagByName)", '2.mc_key', '{{1.mc}}', '{{2.tag}}', {'name': 'יש מזהה מנוי, תגית ומפתח', 'conditions': [[{'a': '{{1.mc}}', 'b': '', 'o': 'text:notequal'}, {'a': '{{2.tag}}', 'b': '', 'o': 'text:notequal'}, {'a': '{{2.mc_key}}', 'b': '', 'o': 'text:notequal'}]]})
], 'metadata': dict(META, instant=True)}
B = {'name': "ב163 - רכישה → תגית b163_buyer במניצ'אט (טיוטה, לא פעיל)", 'flow': [
    {'id': 1, 'module': 'google-sheets:filterRowsAdvanced', 'version': 2, 'parameters': {'__IMTCONN__': 8946556}, 'mapper': {'tq': "select A, D, I where B = 'purchase' order by A desc limit 60", 'limit': 60, 'select': 'map', 'sheetId': 'Events', 'spreadsheetId': SHEET}, 'metadata': {'designer': {'x': 0, 'y': 0, 'name': 'שורות הרכישה האחרונות בגיליון האירועים (זמן, sid, תיאור)'}}},
    {'id': 2, 'module': 'datastore:ExistRecord', 'version': 1, 'parameters': {'datastore': DSID}, 'mapper': {'key': '{{1.`1`}}'}, 'filter': {'name': 'יש sid', 'conditions': [[{'a': '{{length(1.`1`)}}', 'b': '19', 'o': 'number:greater'}]]}, 'metadata': {'designer': {'x': 300, 'y': 0, 'name': 'כבר תויג? (מאגר ב163)'}}},
    {'id': 3, 'module': 'google-sheets:filterRowsAdvanced', 'version': 2, 'parameters': {'__IMTCONN__': 8946556}, 'mapper': {'tq': "select I where D = '{{1.`1`}}' and I contains 'mc=' limit 1", 'limit': 1, 'select': 'map', 'sheetId': 'Events', 'spreadsheetId': SHEET}, 'filter': {'name': 'עוד לא תויג', 'conditions': [[{'a': '{{if(2.exists; 1; 0)}}', 'b': '0', 'o': 'number:equal'}]]}, 'metadata': {'designer': {'x': 600, 'y': 0, 'name': 'ביקור עם אותו sid שה-qs שלו מכיל mc='}}},
    {'id': 4, 'module': 'util:SetVariable2', 'version': 1, 'parameters': {}, 'mapper': {'name': 'mc', 'scope': 'roundtrip', 'value': '{{get(split(get(split(3.`0`; "mc="); 2); "&"); 1)}}'}, 'metadata': {'designer': {'x': 900, 'y': 0, 'name': 'מזהה המנוי מתוך qs'}}},
    {'id': 5, 'module': 'util:SetVariable2', 'version': 1, 'parameters': {}, 'mapper': {'name': 'mc_key', 'scope': 'roundtrip', 'value': ''}, 'metadata': {'designer': {'x': 1200, 'y': 0, 'name': "מפתח API של מניצ'אט - להדביק כאן (לא במסמכים)"}}},
    http(6, "תגית b163_buyer (רכש) למנוי", '5.mc_key', '{{4.mc}}', 'b163_buyer', {'name': 'יש מזהה מנוי ומפתח', 'conditions': [[{'a': '{{4.mc}}', 'b': '', 'o': 'text:notequal'}, {'a': '{{5.mc_key}}', 'b': '', 'o': 'text:notequal'}]]}),
    {'id': 7, 'module': 'datastore:AddRecord', 'version': 1, 'parameters': {'datastore': DSID}, 'mapper': {'key': '{{1.`1`}}', 'data': {'at': '{{now}}', 'sid': '{{1.`1`}}', 'mc': '{{4.mc}}', 'deal': '{{1.`2`}}'}, 'overwrite': False}, 'filter': {'name': 'התגית נוספה (200)', 'conditions': [[{'a': '{{6.statusCode}}', 'b': '200', 'o': 'number:equal'}]]}, 'metadata': {'designer': {'x': 2100, 'y': 0, 'name': 'רישום: sid תויג'}}}
], 'metadata': dict(META, instant=False)}
d = os.path.dirname(os.path.abspath(__file__))
for k, bp in (('A', A), ('B', B)):
    open(os.path.join(d, 'bp_%s.json' % k), 'w', encoding='utf-8').write(json.dumps(bp, ensure_ascii=False, indent=1))
print('ok')
