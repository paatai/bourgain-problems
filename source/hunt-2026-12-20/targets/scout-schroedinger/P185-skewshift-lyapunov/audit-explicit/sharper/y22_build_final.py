# Final version: own compilation, comparison with the delivered PDF, label numbers against version 2, citations, Table 1/2 against version 2, and "f has no real zeros".
# usage: y22_build_final.py FINAL_FOLDER VERSION2_FOLDER
import sys, os, re, subprocess, hashlib, shutil, difflib
import numpy as np
N = 'p185-lyapunov-exponent-skew-shift-bulk'; F, V = sys.argv[1:3]
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def build(src, d):
    os.makedirs(d, exist_ok=True); shutil.copy(src, d + '/p.tex')
    for _ in range(3): r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'p.tex'], cwd=d, capture_output=True, text=True)
    log = open(d + '/p.log', errors='replace').read()
    print(d, 'exit', r.returncode, '| pages', re.findall(r'\((\d+) pages', log)[-1], '| errors', len(re.findall(r'^!', log, re.M)), '| undefined', len(re.findall(r'undefined', log)),
          '| multiply defined', len(re.findall(r'multiply', log)), '| overfull', re.findall(r'Overfull \\[hv]box \(([\d.]+)pt', log))
    return dict(re.findall(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}', open(d + '/p.aux').read()))
print('final tex', H('%s/%s.tex' % (F, N))); print('final pdf', H('%s/%s.pdf' % (F, N)))
a = build('%s/%s.tex' % (F, N), '/tmp/rot/bfinal'); b = build('%s/%s.tex' % (V, N), '/tmp/rot/bv2')
print('labels: final %d, version 2 %d; different numbers: %s; new or missing: %s' % (len(a), len(b), [(k, b[k], a[k]) for k in a if k in b and a[k] != b[k]], sorted(set(a) ^ set(b))))
txt = lambda p: subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout.split('\n')
d = [l for l in difflib.unified_diff(txt('%s/%s.pdf' % (F, N)), txt('/tmp/rot/bfinal/p.pdf'), lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---')]
print('text of the delivered PDF against my own build: %d different lines' % len(d)); print('\n'.join(d[:20]))
t = open('%s/%s.tex' % (F, N), encoding='utf8').read(); u = open('%s/%s.tex' % (V, N), encoding='utf8').read()
cites = set(k.strip() for m in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', t) for k in m.split(',')); items = re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]*)\}', t)
print('cited but no item:', sorted(cites - set(items)), '| item not cited:', sorted(set(items) - cites), '| double items:', sorted(k for k in set(items) if items.count(k) > 1))
rows = lambda s: re.findall(r'^.*&.*\\\\.*$', s, re.M); ra, rb = rows(t), rows(u); print('table rows: final %d, version 2 %d; changed: %s' % (len(ra), len(rb), [(x, y) for x, y in zip(rb, ra) if x != y]))
for w in ('mean', 'cell', 'height', 'proof', 'cor', 'prep'):
    g = lambda s: re.search(r'\\section\{[^\n]*\\label\{sec:%s\}(.*?)(?=\n\\section)' % w, s, re.S).group(0)
    print('section sec:%-7s identical with version 2: %s (%d characters)' % (w, g(t) == g(u), len(g(t))))
# f(z) = exp(i zeta) + kappa_1 exp(2iz) exp(-i zeta), zeta = s' cos(z + phi_0), |kappa_1| = exp(-iota) = 1 - 1/|a|^2, |a|^2 = exp(s^2/4)
print('minimum of |f| on the real line, and the bound 1 - exp(-iota) = |a|^(-2):')
for s in (2., 3., 4., 5.):
    i0 = -np.log1p(-np.exp(-s * s / 4)); G = np.linspace(0, 2 * np.pi, 2000001); z = s * np.cos(G + .3); f = np.exp(1j * z) + np.exp(-i0) * np.exp(1j * .7) * np.exp(2j * G - 1j * z)
    print('   s = %g: min |f| = %.6e, bound %.6e' % (s, abs(f).min(), np.exp(-s * s / 4)))
print('34*70^(-5/2) = %.5f, 34*30^(-5/2) = %.5f; quotients outside for A = 70:' % (34 * 70 ** -2.5, 34 * 30 ** -2.5), end=' ')
o70, n70 = [], 0
for r in ra:
    c = [x.strip() for x in r.replace('\\\\', '').split('&')]
    if len(c) == 8 and c[0][:3] in ('$0/', '$1/', '$2/'):
        s2, L = float(c[5]), float(c[6].split()[0]); s = 2 * s2 ** .5; n70 += abs(L - s2) > 1.5 / s ** .5
        if abs(L / s2 - 1) > 34 * 70 ** -2.5: o70.append(c[7])
print(o70, '; deviations larger than 3/(2 sqrt s): %d' % n70)
