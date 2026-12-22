# Tables 1 and 2 of the paper, recomputed with my own program x5_operator.c (16 values of y per x, first cell discarded, other x, y than the author).
# x must be generic: 1/eps is an integer here, and for x = .2718 all cells of a run with q = 1 have the same phase z_K (first attempt, errors .2).
# usage: y11_tables.py a | b     a: A = 30 (Table 1, Table 2, the numbers in the text), b: A = 70
import sys, subprocess, time
from math import sin, cos, pi, sqrt
t0 = time.time(); part = sys.argv[1]
def grow(q, p, eps, t, A, x, N, seed):
    o = subprocess.run(['../x5_operator', 'grow', str(q), str(p), repr(eps), repr(t / 2), str(A), '0.0', repr(x), str(N), str(seed)], capture_output=True, text=True).stdout.split(); return float(o[3]), float(o[5])
def rd(f):
    r = {}
    for l in open('num_frozen/' + f):
        if l[0].isdigit():
            w = l.replace('(', ' ').replace(')', ' ').split(); p, q = map(int, w[0].split('/')); g = lambda k: float([u for u in w if u.startswith(k + '=')][0].split('=')[1])
            r[(p, q, g('A'), g('eps'), round(g('t'), 3))] = (g('lL'), float(w[w.index([u for u in w if u.startswith('lL=')][0]) + 1]))
    return r
auth = {}
for f in ('a30.out', 'a70.out', 'center.out', 'e8.out'): auth.update(rd(f))
def row(tag, p, q, A, eps, t, N):
    r = [grow(q, p, eps, t, A, x, N, sd) for x, sd in ((.2718281828459045, 21), (.5772156649015329, 22))]; m = .5 * (r[0][0] + r[1][0]); e = .5 * sqrt(r[0][1]**2 + r[1][1]**2); s = A / (2 * sin(pi * t)); a = auth[(p, q, float(A), eps, round(t, 3))]
    z = (m - a[0]) / sqrt(e * e + a[1]**2); Z.append(z)
    print('%-8s %d/%d A=%d eps=%g E=%.4f | s^2/4 %.3f | author %.3f (%.3f) | own %.3f (%.3f) | z = %+.1f | own dev %+.3f, bound (5.3) %.3f, own ratio %.4f   %.0f s' % (tag, p, q, A, eps, 2 * cos(pi * t), s * s / 4, a[0], a[1], m, e, z, m - s * s / 4, 1.5 / sqrt(s), m / (s * s / 4), time.time() - t0)); sys.stdout.flush()
Z = []; T1 = [(0, 1, t) for t in (.15, .25, .35, .42)] + [(1, 2, t) for t in (.17, .30, .41)] + [(1, 3, t) for t in (.21, .27, .38)] + [(2, 5, t) for t in (.22, .34)]
if part == 'a':
    for p, q, t in T1: row('Table 1', p, q, 30, 1e-7, t, 60)
    for p, q, t in ((2, 5, .22), (2, 5, .34)): row('text', p, q, 30, 1e-8, t, 60)
    for p, q, t in ((1, 3, .34), (1, 3, .345)): row('text', p, q, 30, 1e-7, t, 60)
    for p, q, t in ((0, 1, .5), (1, 2, .25), (1, 2, .5), (1, 3, 1 / 6), (1, 3, 1 / 3), (1, 3, .5)): row('Table 2', p, q, 30, 1e-7, t, 100)
else:
    for p, q, t in T1[4:] + T1[:4]: row('Table 1', p, q, 70, 1e-8, t, 32 if q == 1 else 40)
print('%d rows, rms of z %.2f, max |z| %.1f' % (len(Z), sqrt(sum(z * z for z in Z) / len(Z)), max(abs(z) for z in Z))); print('done')
