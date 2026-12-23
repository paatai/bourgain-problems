"""Compare a new version of the paper with the audited one (paper-frozen.tex).
Usage: python3 check_new_version.py NEW.tex
1. every accepted fix of fixes.json: is the new wording there once, is the old wording gone?
2. word diff between (audited version + all fixes) and the new version: what is left was not proposed in AUDIT-SECOND.md."""
import json, re, sys, difflib, hashlib, os
here = os.path.dirname(os.path.abspath(__file__))
old = open(os.path.join(here, 'paper-frozen.tex'), encoding='utf-8').read()
new = open(sys.argv[1], encoding='utf-8').read()
print('sha256 new:', hashlib.sha256(new.encode()).hexdigest())
fx = json.load(open(os.path.join(here, 'fixes.json'), encoding='utf-8'))
items = fx.items() if isinstance(fx, dict) else [(str(i), x) for i, x in enumerate(fx)]
squeeze = lambda s: re.sub(r'\s+', ' ', s).strip()
sold, snew = squeeze(old), squeeze(new)
applied = old
for name, pair in items:
    a, b = pair[0], pair[1]
    na, nb = snew.count(squeeze(a)), snew.count(squeeze(b))
    print(f'{name:5s} old wording in new version: {na}   new wording: {nb}')
    if applied.count(a) == 1:
        applied = applied.replace(a, b)
    else:
        print('      (old wording not unique in the audited version:', applied.count(a), ')')
A, B = squeeze(applied).split(' '), snew.split(' ')
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
k = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    k += 1
    print(f'--- difference {k} ({tag})')
    print('    context:', ' '.join(A[max(0, i1 - 12):i1]))
    print('    audited+fixes:', ' '.join(A[i1:i2]))
    print('    new version  :', ' '.join(B[j1:j2]))
print('differences that are not among the proposed fixes:', k)
