#!/usr/bin/env python3
"""ב155 (15.12): החלפת 4 מקומות הסרטונים השמורים במשפך (landing_option2_warmup.html) בסרטוני ע38 כשיגיעו.
שימוש:
  python3 set_videos.py <warmup.html> <out.html> --v1 <src> --v2 <src> --v3 <src> --v4 <src> [--p1..p4 poster] [--vtt1..vtt4 כתוביות] [--d1..d4 שניות] [--vert1..vert4 1 לסרטון אנכי 9:16]
  src: קובץ mp4 (נתיב יחסי לדף, למשל w38_1_v1_720p.mp4 בתיקיית landing-pages, כמו e32_full_v1_web_720p.mp4) או youtube:<id> / vimeo:<id>.
  אפשר להחליף חלק מהסרטונים; מה שלא ניתן נשאר מקום שמור. --check <dir> מוודא שקובצי mp4/poster/vtt קיימים בתיקייה.
משנה רק את בלוק VIDEOS (מוגן: חייב להופיע פעם אחת בדיוק). שום דבר אחר בדף לא זז; הנגן, הניקוד והאירועים כבר יודעים לעבוד עם mp4/youtube/vimeo."""
import sys, re, os, json
def main(argv):
    if len(argv) < 2: print(__doc__); return 2
    src, dst = argv[0], argv[1]; opts = {}
    it = iter(argv[2:])
    for a in it:
        if not a.startswith('--'): print('bad arg', a); return 2
        opts[a[2:]] = next(it, '')
    s = open(src, encoding='utf-8').read()
    m = re.search(r"var VIDEOS = \{\n(?:  \d: \{[^\n]*\},?\n){4}\};\n", s)
    if not m or s.count('var VIDEOS = {') != 1: print('ABORT: VIDEOS block not found exactly once'); return 1
    cur = {}
    for n in '1234':
        mm = re.search(r"  %s: \{type:'([^']*)', src:'([^']*)', poster:'([^']*)', vtt:'([^']*)', dur:(\d+)(?:, vert:(\d))?\}" % n, m.group(0))
        if not mm: print('ABORT: entry', n, 'has unexpected shape'); return 1
        cur[n] = dict(type=mm.group(1), src=mm.group(2), poster=mm.group(3), vtt=mm.group(4), dur=int(mm.group(5)), vert=int(mm.group(6) or 0))
    chk = opts.get('check'); missing = []
    for n in '1234':
        v = opts.get('v' + n)
        if v:
            if v.startswith('youtube:'): cur[n].update(type='youtube', src=v[8:])
            elif v.startswith('vimeo:'): cur[n].update(type='vimeo', src=v[6:])
            else: cur[n].update(type='mp4', src=v)
        for k, key in (('p', 'poster'), ('vtt', 'vtt')):
            if opts.get(k + n) is not None and (k + n) in opts: cur[n][key] = opts[k + n]
        if opts.get('d' + n): cur[n]['dur'] = int(opts['d' + n])
        if opts.get('vert' + n) is not None and ('vert' + n) in opts: cur[n]['vert'] = int(opts['vert' + n] or 0)
        if chk:
            for key in ('src', 'poster', 'vtt'):
                val = cur[n][key]
                if val and (key != 'src' or cur[n]['type'] == 'mp4') and not os.path.exists(os.path.join(chk, val)): missing.append(f'{key}{n}={val}')
    if missing: print('ABORT: files missing in', chk, ':', ', '.join(missing)); return 1
    esc = lambda v: str(v).replace("\\", "\\\\").replace("'", "\\'")
    block = 'var VIDEOS = {\n' + ',\n'.join("  %s: {type:'%s', src:'%s', poster:'%s', vtt:'%s', dur:%d%s}" % (n, esc(c['type']), esc(c['src']), esc(c['poster']), esc(c['vtt']), c['dur'], ', vert:1' if c.get('vert') else '') for n, c in cur.items()) + '\n};\n'
    out = s[:m.start()] + block + s[m.end():]
    # שורת השלב ("... | 75 שניות") מתעדכנת למשך האמיתי של הסרטון
    for n, c in cur.items():
        if c['src']:
            out, k = re.subn(r'(<p class="kicker">שלב %s מתוך 4 \| [^|<]+\| )\d+ שניות</p>' % n, lambda mm: '%s%d שניות</p>' % (mm.group(1), c['dur']), out)
            if k != 1: print('ABORT: kicker of stage', n, 'found', k, 'times'); return 1
    open(dst, 'w', encoding='utf-8').write(out)
    print(json.dumps({n: {k: v for k, v in c.items() if v} for n, c in cur.items()}, ensure_ascii=False))
    print('placeholders left:', [n for n, c in cur.items() if not c['src']])
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
