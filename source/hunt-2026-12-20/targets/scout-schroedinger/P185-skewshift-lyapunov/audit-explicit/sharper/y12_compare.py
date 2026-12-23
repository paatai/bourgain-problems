# Comparison of the complete paper with the audited files part3/4/5 (text comparison only). usage: y12_compare.py paper.tex [older_paper.tex]
import sys, difflib, hashlib, re
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
def lines(p): return [l.rstrip() for l in open(p, encoding='utf8') if l.strip()]
paper = lines(sys.argv[1]); print('paper', sys.argv[1], H(sys.argv[1]), len(paper), 'non-empty lines')
def show(a, b, ta, tb):
    n = 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal': continue
        n += 1; print('  -- change %d' % n)
        A, B = ' '.join(a[i1:i2]), ' '.join(b[j1:j2]); wa, wb = re.findall(r'\S+', A), re.findall(r'\S+', B)
        for t, k1, k2, l1, l2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
            if t != 'equal': print('     %s: {%s}   ->   %s: {%s}' % (ta, ' '.join(wa[k1:k2]), tb, ' '.join(wb[l1:l2])))
    print('  %d changed places' % n)
if len(sys.argv) == 2:
    for part, first in (('3', None), ('4', None), ('5', None)):
        a = lines('../part%s_frozen.tex' % part); best = None
        # the part of the paper that corresponds to this file: from its first to its last line that also occurs in the paper
        idx = [paper.index(l) for l in a if l in paper and len(l) > 60]; i0, i1 = min(idx), max(idx)
        while i0 > 0 and paper[i0 - 1] in a: i0 -= 1
        while i1 + 1 < len(paper) and paper[i1 + 1] in a: i1 += 1
        print('part%s.tex' % part, H('../part%s_frozen.tex' % part), len(a), 'lines; lines in the paper:', i1 - i0 + 1); show(a, paper[i0:i1 + 1], 'audited', 'paper')
    B = 'build_frozen_2006/'; cat = []
    for f in ('part0', 'part1', 'part2', 'part3_build', 'part4_build', 'part5_build', 'part6', 'part7', 'part8', 'part9_template', 'prov', 'bib'): cat += lines(B + f + '.tex')
    print('all build parts of 20:06, one after the other:', len(cat), 'lines'); show(cat, paper, 'build', 'paper')
    print('old constants in the paper:')
    for k, l in enumerate(open(sys.argv[1], encoding='utf8'), 1):
        for w in (r'\b70\b', r'4900', r'\b63\b', r'0\.98'):
            for m in re.finditer(w, l): print('  line %d: ...%s...' % (k, l[max(0, m.start() - 50):m.end() + 40].strip()))
    print('uses of eq:sumphase:', [k for k, l in enumerate(open(sys.argv[1], encoding='utf8'), 1) if 'eq:sumphase' in l])
    print("lines with chi':", [k for k, l in enumerate(open(sys.argv[1], encoding='utf8'), 1) if "\\chi'" in l])
else:
    old = lines(sys.argv[2]); print('older', sys.argv[2], H(sys.argv[2]), len(old)); show(old, paper, 'old', 'new')
