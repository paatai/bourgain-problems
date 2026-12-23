# Final version of the paper: all changed places, section by section, against (a) version 2 and (b) version 2 with all fixes that the coordinator accepted
# (list of the other reader without R7, my text for line 806, F9; file made by y20_combined.py).  Text comparison only.
# usage: y21_final.py FINAL.tex VERSION2.tex EXPECTED.tex
import sys, re, difflib, hashlib
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def load(p):
    out, sec, sub = [], 'title', ''
    for n, l in enumerate(open(p, encoding='utf8').read().split('\n'), 1):
        m = re.match(r'\\(section|subsection)(\*?)\{', l)
        if l.startswith(r'\begin{abstract}'): sec, sub = 'abstract', ''
        elif l.startswith(r'\end{abstract}'): sec, sub = 'after abstract', ''
        elif l.startswith(r'\begin{thebibliography}'): sec, sub = 'bibliography', ''
        elif m and m.group(1) == 'section': sec, sub = re.search(r'\\label\{(.*?)\}', l).group(1) if 'label' in l else l[:40], ''
        elif m: sub = re.search(r'\\label\{(.*?)\}', l).group(1) if 'label' in l else l[:40]
        if l.strip(): out.append((n, (sec + ' / ' + sub) if sub else sec, l.rstrip()))
    return out
def show(a, b, ta, tb):
    n, count = 0, {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [x[2] for x in a], [x[2] for x in b], autojunk=False).get_opcodes():
        if tag == 'equal': continue
        n += 1; sec = b[min(j1, len(b) - 1)][1]; count[sec] = count.get(sec, 0) + 1
        la = '%d-%d' % (a[i1][0], a[i2 - 1][0]) if i2 > i1 else '-'; lb = '%d-%d' % (b[j1][0], b[j2 - 1][0]) if j2 > j1 else '-'
        print('\n-- place %d, section %s; lines %s of %s, %s of %s' % (n, sec, la, ta, lb, tb))
        wa, wb = ' '.join(x[2] for x in a[i1:i2]).split(), ' '.join(x[2] for x in b[j1:j2]).split()
        for t, k1, k2, l1, l2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
            if t == 'equal': continue
            print('   context: ...%s' % ' '.join(wb[max(0, l1 - 8):l1])); print('     %s: {%s}' % (ta, ' '.join(wa[k1:k2]))); print('     %s: {%s}' % (tb, ' '.join(wb[l1:l2])))
    print('\n%d changed places; by section: %s' % (n, count)); return n
if __name__ == '__main__':
    f, v2, ex = map(load, sys.argv[1:4])
    for name, p in zip(('final', 'version 2', 'expected'), sys.argv[1:4]): print('%-10s %s %s' % (name, H(p), p))
    print('\n================ (a) final version against version 2'); show(v2, f, 'v2', 'final')
    print('\n================ (b) final version against version 2 with all accepted fixes'); show(ex, f, 'expected', 'final')
    print('\n================ (c) sections without any change against version 2')
    secs = []; [secs.append(x[1]) for x in f if x[1] not in secs]
    print(', '.join(s for s in secs if [x[2] for x in f if x[1] == s] == [x[2] for x in v2 if x[1] == s]))
