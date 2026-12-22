# Reads the pairs  Old: "..."  New: "..."  in Sections 8 and 9 of AUDIT-CONSTRUCTOR-2.md.
# Every old text must occur exactly once in the file for which it is meant; every new text must not occur there yet.
# With the argument "apply" the corrected copies are written to /tmp/p047fix (nothing in the repository is changed).
import hashlib, os, re, sys

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REPO = os.path.normpath(os.path.join(BASE, '..', '..', '..', '..'))
read = lambda p: open(p, encoding='utf-8').read()

report = read(os.path.join(BASE, 'AUDIT-CONSTRUCTOR-2.md'))
sec8 = report[report.index('\n## 8. '):report.index('\n## 9. ')]
sec9 = report[report.index('\n## 9. '):report.index('\n## 10. ')]
PAIR = re.compile(r'Old: "(.*?)"\s*New: "(.*?)"(?=\s*(?:\n|$|Do not quote))', re.S)
NAME = re.compile(r'(?m)^(?:(\d+)\. |\* \*\*(D\d)\*\*|  \* \((\w)\) |\* \(Optional, (D7)\.\))')


def pairs(sec):
    out = []
    for m in PAIR.finditer(sec):
        label = [n for n in NAME.finditer(sec[:m.start()])][-1]
        out.append((next(g for g in label.groups() if g), m.group(1), m.group(2)))
    return out


con = pairs(sec8)
dra = [('D6' + n if len(n) == 1 else n, o, w) for n, o, w in pairs(sec9)]

FILES = {
    'constructor': os.path.join(BASE, 'audit/CONSTRUCTOR-2-frozen-1458.md'),
    'draft': os.path.join(BASE, 'draft/p047-v2.tex'),
    'public': os.path.join(REPO, 'papers/p047-cotype-dual-bidisc-algebra.tex'),
    'sheet': os.path.join(REPO, 'problems/p047-cotype-finite-cotype-d2/problem.tex'),
    'status': os.path.join(REPO, 'project_status.yaml'),
    'problems': os.path.join(REPO, 'problems.yaml'),
    'sheet2': os.path.join(BASE, 'SHEET-TEXT-2.md'),
}
TEXT = {}
for k, p in FILES.items():
    TEXT[k] = read(p)
    print(f'{k:12s}{hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]}  {os.path.relpath(p, REPO)}')

bad = 0


def check(name, key, old, new=None, times=1):
    global bad
    c = TEXT[key].count(old)
    n = 0 if new is None else TEXT[key].count(new)
    ok = c == times and n == 0
    bad += not ok
    print(f'{name:5s} in {key:12s}: old text {c} time(s)' + ('' if new is None else f', new text {n} time(s)') + ('' if ok else '   <-- PROBLEM'))


assert len(con) == 8 and len(dra) == 10, (len(con), len(dra))
for n, o, w in con:
    check(n, 'constructor', o, w)
for n, o, w in dra:
    check(n, 'draft', o, w)
for n, o, w in dra:
    if n == 'D3' or n.startswith('D6'):
        check(n, 'public', o, w)
for k in ('sheet', 'status', 'problems'):
    check('D6e', k, 'an inequality of Bourgain (1985)')
check('D6e', 'sheet2', 'an inequality of Bourgain (1985)', times=4)
check('D6e', 'sheet', 'for the twofold Riesz projection and product measures')
print('no problem' if not bad else f'{bad} PROBLEMS')

if sys.argv[1:] == ['apply'] and not bad:
    os.makedirs('/tmp/p047fix', exist_ok=True)
    t = TEXT['draft']
    for n, o, w in dra:
        t = t.replace(o, w)
    open('/tmp/p047fix/v2fixed.tex', 'w', encoding='utf-8').write(t)
    t = TEXT['public']
    for n, o, w in dra:
        if n == 'D3' or n.startswith('D6'):
            t = t.replace(o, w)
    open('/tmp/p047fix/publicfixed.tex', 'w', encoding='utf-8').write(t)
    print('copies written to /tmp/p047fix')
