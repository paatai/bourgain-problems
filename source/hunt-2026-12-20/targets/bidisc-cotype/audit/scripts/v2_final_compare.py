# Comparison of p047-v2-final.tex (frozen copy in audit/final-1750/) with the version that was compared before (audit/draft-1615/p047-v2.tex).
# 1. D1-D7 (Section 9 of the frozen report) and E1, E2, E3, E5 (CHANGES-V2-FINAL.md) are applied to the old version, word for word.
#    The result must agree with the final version outside Section 7.5.
# 2. All places with "1985" in the final version.
# 3. Z1-Z8, W1, W2 of SHEET-TEXT-2.md are applied to scratch copies of the installed files (written to /tmp/p047sheet).
#    W2 is used with abs(x-y), abs(F_j), because scripts/render_readme.py replaces every "|" by "/".
#    The entry P047 of scripts/target_pages.py gets the same text as problems.yaml. "already entered" is reported after the installation.
# Nothing in the repository is changed.
import difflib, hashlib, os, re

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REPO = os.path.normpath(os.path.join(BASE, '..', '..', '..', '..'))
read = lambda p: open(p, encoding='utf-8').read()
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
bad = 0


def report(ok, text):
    global bad
    bad += not ok
    print(('ok       ' if ok else 'PROBLEM  ') + text)


OLD = os.path.join(BASE, 'audit/draft-1615/p047-v2.tex')
NEW = os.path.join(BASE, 'audit/final-1750/p047-v2-final.tex')
CH = os.path.join(BASE, 'audit/final-1750/CHANGES-V2-FINAL.md')
SH = os.path.join(BASE, 'audit/final-1750/SHEET-TEXT-2.md')
for p in (OLD, NEW, NEW[:-3] + 'pdf', CH, SH):
    print(sha(p)[:16], os.path.relpath(p, BASE))
old, new = read(OLD), read(NEW)

# --- D1-D7
rep = read(os.path.join(BASE, 'audit/AUDIT-CONSTRUCTOR-2-frozen-1640.md'))
sec9 = rep[rep.index('\n## 9. '):rep.index('\n## 10. ')]
PAIR = re.compile(r'Old: "(.*?)"\s*New: "(.*?)"(?=\s*(?:\n|$))', re.S)
NAME = re.compile(r'(?m)^(?:\* \*\*(D\d)\*\*|  \* \((\w)\) |\* \(Optional, (D7)\.\))')
t = old
names = []
for m in PAIR.finditer(sec9):
    g = [n for n in NAME.finditer(sec9[:m.start()])][-1].groups()
    name = next(x for x in g if x)
    name = 'D6' + name if len(name) == 1 else name
    names.append(name)
    o, w = m.group(1), m.group(2)
    report(t.count(o) == 1 and new.count(w) == 1 and new.count(o) == 0, f'{name}: old text once in the old version, new text once in the final version, old text gone')
    t = t.replace(o, w)
print('         entered:', ' '.join(names))

# --- E1, E2, E3, E5
ch = read(CH)
for e in ('E1', 'E2', 'E3', 'E5'):
    part = ch[ch.index(f'### {e}.'):]
    o, w = re.findall(r'```latex\n(.*?)\n```', part, re.S)[:2]
    report(t.count(o) == 1 and new.count(w) == 1 and new.count(o) == 0, f'{e}: the same')
    t = t.replace(o, w)

# --- the rest
A, B = r'\subsection{The loss is real for the method of', r'\section{Where the method stops}'
cut = lambda s: (s[:s.index(A)], s[s.index(A):s.index(B)], s[s.index(B):])
o3, n3 = cut(t), cut(new)
report(o3[0] == n3[0], 'text before Section 7.5 is identical')
report(o3[2] == n3[2], 'text after Section 7.5 is identical')
for i in (0, 2):
    for d in difflib.unified_diff(o3[i].splitlines(), n3[i].splitlines(), lineterm='', n=0):
        print('   ', d[:300])
print(f'         Section 7.5: {len(o3[1].splitlines())} lines before, {len(n3[1].splitlines())} lines now')

# --- 1985
print('\nplaces with 1985 in the final version:')
for m in re.finditer(r'1985|Bo85', new):
    ln = new.count('\n', 0, m.start()) + 1
    print(f'  line {ln:5d}: ...{new[max(0, m.start() - 90):m.end() + 40]!r}')

# --- sheet
print('\nsheet texts')
FILES = {'Z': os.path.join(REPO, 'problems/p047-cotype-finite-cotype-d2/problem.tex'),
         'W1': os.path.join(REPO, 'project_status.yaml'), 'W2': os.path.join(REPO, 'problems.yaml'),
         'TP': os.path.join(REPO, 'scripts/target_pages.py')}


def enter(name, k, o, w):
    if T[k].count(o) == 0 and T[k].count(w) == 1:
        return report(True, f'{name}: already entered in {os.path.basename(FILES[k])}')
    report(T[k].count(o) == 1 and T[k].count(w) == 0, f'{name}: old text once in {os.path.basename(FILES[k])}, new text not there yet')
    T[k] = T[k].replace(o, w)


T = {k: read(p) for k, p in FILES.items()}
s = read(SH)
heads = list(re.finditer(r'(?m)^## ([ZW]\d)\b', s))
for i, h in enumerate(heads):
    part = s[h.start():heads[i + 1].start() if i + 1 < len(heads) else len(s)]
    o, w = re.findall(r'```(?:latex|yaml)\n(.*?)\n```', part, re.S)
    k = 'Z' if h.group(1)[0] == 'Z' else h.group(1)
    if k == 'W2':
        w = w.replace('|x-y|', 'abs(x-y)').replace('|F_j|', 'abs(F_j)')
        tail = ' '.join(w.rstrip("'").split())
    enter(h.group(1), k, o, w)
O = 'and for the tensors e^{-imx}⊗b_m (Bourgain, 1984 and 1985)",'
enter('target_pages', 'TP', O, O[:-2] + '. With an additional factor C_κ n^κ ' + tail + '",')
os.makedirs('/tmp/p047sheet', exist_ok=True)
for k, p in FILES.items():
    open(os.path.join('/tmp/p047sheet', os.path.basename(p)), 'w', encoding='utf-8').write(T[k])
    for m in re.finditer(r'inequality\s+of\s+Bourgain\s+\((\d+)\)', T[k]):
        print(f'         {os.path.basename(p)}: "{re.sub(chr(10) + " *", " ", m.group(0))}"')
        bad += m.group(1) != '1984'
try:
    import yaml
    yaml.safe_load(T['W1'])
    y = yaml.safe_load(T['W2'])
    print('         both YAML files parse')
    prog = {q['id']: q for q in (y if isinstance(y, list) else y['problems'])}['P047']['our_progress']
    line = next(z for z in T['TP'].split('\n') if z.startswith('    "P047": '))
    report(' '.join(line[len('    "P047": "'):-2].split()) == ' '.join(prog.split()), 'P047 in target_pages.py and in problems.yaml: the same text')
except ImportError:
    print('         (no yaml module)')
print('\nno problem' if not bad else f'\n{bad} PROBLEMS')
