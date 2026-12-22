# Better values for Table 1 and Table 2: two more values of x (16 equidistant values of y each), combined with the two values of x of y11_tables.py.
# Prints the rows in LaTeX.   usage: y15_table_values.py run70 | run30 | tex
import sys, subprocess, time
from math import sin, cos, pi, sqrt
t0 = time.time(); XS = ((.41421356237309515, 23), (.7320508075688772, 24))
def grow(q, p, eps, t, A, x, N, seed):
    o = subprocess.run(['../x5_operator', 'grow', str(q), str(p), repr(eps), repr(t / 2), str(A), '0.0', repr(x), str(N), str(seed)], capture_output=True, text=True).stdout.split(); return float(o[3]), float(o[5])
T1 = [(0, 1, t) for t in (.15, .25, .35, .42)] + [(1, 2, t) for t in (.17, .30, .41)] + [(1, 3, t) for t in (.21, .27, .38)] + [(2, 5, t) for t in (.22, .34)]
C = [(0, 1, .5), (1, 2, .25), (1, 2, .5), (1, 3, 1 / 6), (1, 3, 1 / 3), (1, 3, .5)]
def run(A, eps, rows, cells):
    for p, q, t in rows:
        r = [grow(q, p, eps, t, A, x, cells(q), sd) for x, sd in XS]
        print('%d %d %d %g %.10f | %.4f %.4f | %.4f %.4f   %.0f s' % (p, q, A, eps, t, r[0][0], r[0][1], r[1][0], r[1][1], time.time() - t0)); sys.stdout.flush()
    print('done')
if sys.argv[1] == 'run70': run(70, 1e-8, T1, lambda q: 32 if q == 1 else 40)
elif sys.argv[1] == 'run30': run(30, 1e-7, T1, lambda q: 60); run(30, 1e-7, C, lambda q: 100)
else:
    old = {}; new = {}
    for f in ('y11_tables_a.txt', 'y11_tables_b.txt'):
        for l in open(f):
            if l.startswith('Table'):
                w = l.split(); p, q = map(int, w[2].split('/')); o = l.split('| own ')[1].split(' |')[0].replace('(', '').replace(')', '').split(); old[(p, q, int(w[3][2:]), w[5][2:])] = (float(o[0]), float(o[1]))
    for f in ('y15_run30.txt', 'y15_run70.txt'):
        for l in open(f):
            if '|' in l:
                a, b, c = l.split('|'); p, q, A, eps, t = a.split(); b = [float(v) for v in b.split()]; c = [float(v) for v in c.split()[:2]]; new[(int(p), int(q), int(A), '%.4f' % (2 * cos(pi * float(t))))] = (.5 * (b[0] + c[0]), .5 * sqrt(b[1]**2 + c[1]**2))
    zs = []
    def val(p, q, A, t):
        k = (p, q, A, '%.4f' % abs(2 * cos(pi * t))); (a, ea), (b, eb) = old[k], new[k]; zs.append((a - b) / sqrt(ea**2 + eb**2)); return .5 * (a + b), .5 * sqrt(ea**2 + eb**2)
    out3, out4 = [], []
    for p, q, t in T1:
        cells = ['$%d/%d$ & %.3f' % (p, q, 2 * cos(pi * t))]
        for A in (30, 70):
            s = A / (2 * sin(pi * t)); m, e = val(p, q, A, t); cells.append('%.2f & %.2f (%.2f) & %.4f' % (s * s / 4, m, e, m / (s * s / 4))); d = m - s * s / 4
            if abs(d) > 1.5 / sqrt(s): out3.append((p, q, '%.3f' % (2 * cos(pi * t)), A, round(d, 3), round(e, 3), round(1.5 / sqrt(s), 3)))
            if abs(m / (s * s / 4) - 1) > 34 * A**-2.5: out4.append((p, q, '%.3f' % (2 * cos(pi * t)), A, round(m / (s * s / 4) - 1, 5), round(34 * A**-2.5, 5)))
        print(' & '.join(cells) + r' \\')
    print('outside of (5.3):', out3); print('outside of 34 A^(-5/2):', out4)
    for p, q, t in C:
        s = 30 / (2 * sin(pi * t)); m, e = val(p, q, 30, t); print('$%d/%d$ & E=%.4f & %.2f & %.2f (%.2f) & %.2f' % (p, q, 2 * cos(pi * t), s * s / 4, m, e, m / (s * s / 4)) + r' \\')
    print('old against new values: rms z %.2f, max %.1f' % (sqrt(sum(z * z for z in zs) / len(zs)), max(abs(z) for z in zs)))
