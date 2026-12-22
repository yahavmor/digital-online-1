/**
 * ב169 - קליטת לידים של תכשיטי סיני בגיליון גוגל (Apps Script, חינם, בלי שירות בתשלום).
 * התקנה (בחשבון הגוגל של מלי, או של יהב זמנית):
 *  1. גיליון חדש "לידים - תכשיטי סיני". לשונית ראשונה: "לידים".
 *  2. תוספים > Apps Script, להדביק את הקוד הזה, למלא ALERT_TO.
 *  3. פריסה > פריסה חדשה > אפליקציית אינטרנט: הפעלה "כמוני", גישה "כל אחד". להעתיק את כתובת ה-/exec.
 *  4. לשים את הכתובת ב-FORM_HOOK ב-mk_pages.py, להריץ, לדחוף (רק אחרי "מאשר").
 * הדף שולח JSON אחד לכל טופס: lid, ts, audience, page, name, phone, utm_source, utm_medium, utm_campaign,
 * utm_content, utm_term, gclid, fbclid, ref, ua. נשמר כשורה; מייל התראה למלי וליהודה (MailApp, עד 100 ביום בחשבון רגיל).
 * הדשבורד של מלי: לשונית נוספת בגיליון עם COUNTIFS לפי יום/קהל/דף/מודעה - בלי שירות נוסף.
 */
var SHEET = 'לידים';
var ALERT_TO = '';   // מייל(ים) להתראה, מופרדים בפסיק. ריק = בלי מייל.
var COLS = ['ts', 'lid', 'audience', 'page', 'name', 'phone', 'utm_source', 'utm_medium', 'utm_campaign',
            'utm_content', 'utm_term', 'gclid', 'fbclid', 'ref', 'ua', 'status'];

function doPost(e) {
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var d = JSON.parse(e.postData.contents || '{}');
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sh = ss.getSheetByName(SHEET) || ss.insertSheet(SHEET);
    if (sh.getLastRow() === 0) sh.appendRow(COLS);
    // כפילות: אותו lid פעמיים (רענון/שליחה חוזרת) - לא נשמר שוב
    var lids = sh.getLastRow() > 1 ? sh.getRange(2, 2, sh.getLastRow() - 1, 1).getValues().map(function (r) { return r[0]; }) : [];
    if (d.lid && lids.indexOf(d.lid) >= 0) return out({ ok: true, dup: true });
    var row = COLS.map(function (k) { return k === 'ts' ? new Date() : k === 'status' ? 'חדש' : String(d[k] || '').slice(0, 300); });
    sh.appendRow(row);
    if (ALERT_TO) {
      var src = [d.utm_source, d.utm_campaign, d.utm_content].filter(String).join(' / ') || 'ישיר';
      MailApp.sendEmail(ALERT_TO, 'ליד חדש - ' + (d.audience || '') + ' (' + (d.page || '') + ')',
        'שם: ' + d.name + '\nטלפון: ' + d.phone + '\nדף: ' + d.page + '\nקהל: ' + d.audience + '\nמקור: ' + src + '\n\nהגיליון: ' + ss.getUrl());
    }
    return out({ ok: true });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  } finally { lock.releaseLock(); }
}

function doGet() { return out({ ok: true, ping: true }); }

function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
