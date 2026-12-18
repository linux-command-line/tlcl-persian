#!/usr/bin/env python3
"""بررسی ساختار منبع LaTeX کتاب «خط فرمان لینوکس» (فقط کتابخانهٔ استاندارد پایتون ۳٫۸ به بالا؛ بدون نیاز به TeX).

  python3 tools/check.py            بررسی کامل (خروجی ۱ اگر خطا باشد)
  python3 tools/check.py --quiet    فقط خطاها و خلاصه
  python3 tools/check.py stats      آمار منبع
  python3 tools/check.py outline    ساخت دوبارهٔ docs/outline.md
"""
import sys, os, re, json, glob, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
SRC_DIRS = ('preamble', 'parts', 'frontmatter', 'chapters', 'backmatter')
ALLOWED_UNUSED_IMAGES = {'cover.webp'}          # جلد: برای README و صفحهٔ عنوان
ALLOWED_EMPTY = {'backmatter/index.tex'}        # جای نمایه برای ویراست‌های بعد

def read(rel):
    with open(P(rel), 'rb') as f: raw = f.read()
    return raw, raw.decode('utf-8')

def strip_comments(t):
    return '\n'.join(re.sub(r'(?<!\\)%.*$', '', l) for l in t.split('\n'))

def tex_files():
    out = [f for d in SRC_DIRS for f in sorted(glob.glob(P(d, '*.tex')))] + [P('main.tex')]
    return [os.path.relpath(f, ROOT).replace(os.sep, '/') for f in out]

def run_checks(verbose=True):
    errs, warns, info = [], [], []
    main = strip_comments(read('main.tex')[1])
    inputs = re.findall(r'\\(?:input|include)\{([^}]+)\}', main)
    inc = []
    for i in inputs:
        rel = i if i.endswith('.tex') else i + '.tex'
        if not os.path.isfile(P(rel)): errs.append('در main.tex شامل شده ولی فایل نیست: ' + rel)
        else: inc.append(rel)
    if len(set(inc)) != len(inc): errs.append('یک فایل بیش از یک‌بار در main.tex آمده است')
    for rel in tex_files():
        if rel in ('main.tex',) or rel.startswith('preamble/'): continue
        if rel not in inc and rel not in ALLOWED_EMPTY: warns.append('فایل در main.tex شامل نشده: ' + rel)
    # ساختار بخش‌ها و فصل‌ها
    meta = json.load(open(P('tools', 'chapters.json'), encoding='utf-8'))
    chs = [f for f in inc if f.startswith('chapters/')]
    want = ['chapters/chapter-%02d.tex' % n for n in range(1, len(meta['chapters']) + 1)]
    if chs != want: errs.append('ترتیب یا تعداد فصل‌ها با tools/chapters.json نمی‌خواند (%d فصل، انتظار %d)' % (len(chs), len(want)))
    for p in meta['parts']:
        rel = p['file'] + '.tex'
        if rel in inc and 'chapters/chapter-%02d.tex' % p['first'] in inc:
            if inc.index(rel) > inc.index('chapters/chapter-%02d.tex' % p['first']): errs.append('%s باید پیش از فصل %d بیاید' % (rel, p['first']))
        else: errs.append('بخش %s یا فصل %d در main.tex نیست' % (p['file'], p['first']))
    for rel in chs:
        if len(re.findall(r'\\chapter\{', strip_comments(read(rel)[1]))) != 1: errs.append('هر فایل فصل باید دقیقاً یک \\chapter داشته باشد: ' + rel)
    # تصویرها
    used = set()
    for rel in tex_files():
        t = strip_comments(read(rel)[1])
        for m in re.findall(r'\\bookfigure(?:\[[^\]]*\])?\{([^}]+)\}', t): used.add(m)
        for m in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', t): used.add(os.path.basename(m))
    used = {n for n in used if '#' not in n and '\\' not in n}     # تعریف ماکرو در preamble را نادیده بگیر
    have = {os.path.basename(f) for f in glob.glob(P('images', '*'))}
    def resolve(n): return n if n in have else next((h for h in have if os.path.splitext(h)[0] == n), None)
    for n in sorted(used):
        if not resolve(n): errs.append('تصویر در images/ نیست: ' + n)
    reached = {resolve(n) for n in used}
    for h in sorted(have - reached - ALLOWED_UNUSED_IMAGES): warns.append('تصویر استفاده‌نشده: images/' + h)
    # قلم‌ها
    ft = read('preamble/fonts.tex')[1]
    for n in sorted(set(re.findall(r'(?:Upright|Bold|Italic|BoldItalic)Font\s*=\s*([\w-]+)', ft))):
        if not os.path.isfile(P('fonts', n + '.ttf')): errs.append('قلم در fonts/ نیست: %s.ttf' % n)
    for lic in ('OFL-Vazirmatn.txt', 'LICENSE-Liberation.txt'):
        if not os.path.isfile(P('fonts', lic)): warns.append('مجوز قلم در fonts/ نیست: ' + lic)
    # بهداشت متن
    for rel in tex_files():
        raw, t = None, None
        try: raw, t = read(rel)
        except UnicodeDecodeError: errs.append('UTF-8 معتبر نیست: ' + rel); continue
        if raw.startswith(b'\xef\xbb\xbf'): errs.append('BOM در ' + rel)
        if b'\r' in raw: errs.append('پایان خط CRLF در ' + rel)
        if not raw.strip() and rel not in ALLOWED_EMPTY: warns.append('فایل خالی: ' + rel)
        bad = re.findall('[\u0643\u064A]', t)
        if bad: errs.append('%d نویسهٔ «ك/ي» عربی در %s (باید «ک/ی» فارسی باشد)' % (len(bad), rel))
        bad = re.findall('[\u0660-\u0669]', t)
        if bad: errs.append('%d رقم عربی-هندی (٠-٩) در %s (از ۰-۹ فارسی یا 0-9 استفاده کنید)' % (len(bad), rel))
        c = strip_comments(t)
        b, e = len(re.findall(r'\\begin\{', c)), len(re.findall(r'\\end\{', c))
        if b != e: errs.append('تعداد \\begin (%d) و \\end (%d) در %s برابر نیست' % (b, e, rel))
    # فرادادهٔ PDF
    hr = read('preamble/hyperref.tex')[1]
    for k in ('pdftitle', 'pdfauthor', 'pdfkeywords'):
        if k not in hr: warns.append('فرادادهٔ PDF ناقص است: ' + k)
    info.append('%d فایل TeX، %d فصل، %d بخش، %d تصویر' % (len(tex_files()), len(chs), len(meta['parts']), len(used)))
    return errs, warns, info

def titles():
    meta = json.load(open(P('tools', 'chapters.json'), encoding='utf-8')); out = []
    part_titles = {}
    for p in meta['parts']:
        m = re.search(r'\\part\{([^}]*)\}', read(p['file'] + '.tex')[1]); part_titles[p['first']] = m.group(1).strip() if m else ''
    for i, en in enumerate(meta['chapters'], 1):
        rel = 'chapters/chapter-%02d.tex' % i
        m = re.search(r'\\chapter\{([^}]*)\}', read(rel)[1]); out.append((i, rel, (m.group(1) if m else '').strip(), en, part_titles.get(i)))
    return meta, out

def cmd_stats():
    words = lst = notes = warn = tabs = figs = 0
    for f in glob.glob(P('chapters', '*.tex')):
        t = strip_comments(read(os.path.relpath(f, ROOT))[1]); words += len(re.findall(r'\S+', t))
        lst += t.count('\\begin{lstlisting}'); notes += t.count('\\begin{note}'); warn += t.count('\\begin{warning}')
        tabs += len(re.findall(r'\\begin\{(?:tabularx|tabular|longtable)\}', t)); figs += len(re.findall(r'\\bookfigure', t))
    meta, ch = titles()
    print('فصل‌ها: %d | بخش‌ها: %d | واژه (تقریبی، شامل فرمان‌های TeX): %d | لیست کد: %d | یادآوری (note): %d | هشدار (warning): %d | جدول: %d | شکل: %d' % (len(ch), len(meta['parts']), words, lst, notes, warn, tabs, figs))
    return 0

def cmd_outline():
    meta, ch = titles(); L = ['# فهرست فصل‌ها', '', 'این فهرست از `chapters/*.tex` و `tools/chapters.json` ساخته می‌شود (`make outline`). عنوان‌های انگلیسی نام فصل‌ها در کتاب اصلی‌اند.', '']
    cur = None
    for i, rel, fa, en, part in ch:
        if part:
            L += ['', '## ' + part, '', '| فصل | عنوان | عنوان اصلی | منبع |', '|---:|---|---|---|']
        L.append('| %d | %s | %s | [%s](../%s) |' % (i, fa, en, os.path.basename(rel), rel))
    L += ['', '[بازگشت به صفحهٔ اصلی](../README.md)', '']
    os.makedirs(P('docs'), exist_ok=True); open(P('docs', 'outline.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
    print('docs/outline.md: %d فصل' % len(ch)); return 0

def main(a):
    if a and a[0] in ('-h', '--help'): print(__doc__); return 0
    if a and a[0] == 'stats': return cmd_stats()
    if a and a[0] == 'outline': return cmd_outline()
    quiet = '--quiet' in a
    errs, warns, info = run_checks()
    for i in info:
        if not quiet: print('·', i)
    if not quiet:
        for w_ in warns: print('!', w_)
    for e in errs: print('✘', e)
    print('check: %s | خطا: %d | هشدار: %d' % ('ناموفق' if errs else 'سالم', len(errs), len(warns)))
    return 1 if errs else 0

if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
