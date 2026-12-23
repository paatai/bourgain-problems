"""T4. Theorem 1(i) looked at from outside: cyclic groups Z_p, p prime. There the only cosets are points and Z_p, so for A with
min(|A|, p-|A|) = s at least s cosets are needed (s+1 with the complement). Theorem 1(i) says: if A and its complement are k-connected
and the eps-approximate norm is <= M, then s <= l(k, M, eps), for ALL p. So the smallest approximate norm among such sets with
given s must grow with s, uniformly in p.  All sets up to x -> ax+b and complements, k = 3, 4; norm by linear programming
(|z| is replaced by the max of Re(z w) over 32 directions w; the true value is larger by a factor <= 1/cos(pi/32) = 1.005).
Also printed: the smallest value WITHOUT the condition of connectedness (it stays bounded: Riesz products).
"""
import itertools, math, sys, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

T0 = time.time()
def lp(A, p, eps, dirs=32):
    # variables: u = g(x), x in Z_p (real), s_1..s_h ; minimise |g^(0)| + 2 sum |g^(t)|
    h = (p - 1) // 2
    rows = []; rhs = []
    n = p + h + 1
    for sg in (1, -1):
        r = np.zeros(n); r[:p] = sg / p; r[p] = -1; rows.append(r)
    for t in range(1, h + 1):
        for d in range(dirs):
            a = 2 * math.pi * d / dirs
            r = np.zeros(n); r[:p] = np.cos(2 * math.pi * t * np.arange(p) / p + a) / p; r[p + t] = -1; rows.append(r)
    c = np.zeros(n); c[p] = 1; c[p + 1:] = 2
    b = [((1 - eps) if A >> x & 1 else -eps, (1 + eps) if A >> x & 1 else eps) for x in range(p)] + [(0, None)] * (h + 1)
    res = linprog(c, A_ub=np.array(rows), b_ub=np.zeros(len(rows)), bounds=b, method='highs')
    assert res.status == 0
    return res.fun

def connected(D, p, k, etas):
    el = [x for x in range(p) if D >> x & 1]
    if len(el) < k: return True
    a0 = el[0]
    for xs in itertools.combinations(el, k):
        for e in etas:
            if D >> (sum(a * b for a, b in zip(e, xs)) % p) & 1: break
        else: return False
    return True

def orbits(p):
    full = (1 << p) - 1; seen = bytearray(1 << p)
    for A in range(1 << p):
        if seen[A]: continue
        el = [x for x in range(p) if A >> x & 1]
        for a in range(1, p):
            B = 0
            for x in el: B |= 1 << (a * x % p)
            for _ in range(p):
                seen[B] = 1; seen[full ^ B] = 1
                B = ((B << 1) | (B >> (p - 1))) & full
        yield A

for p in (7, 11, 13, 17, 19):
    for eps in (0.25, 0.4):
        best = {}; cnt = {}
        if eps == 0.25: orbs = list(orbits(p)); con = {}
        for A in orbs:
            s = min(bin(A).count('1'), p - bin(A).count('1'))
            comp = ((1 << p) - 1) ^ A
            for k in (3, 4):
                if (A, k) not in con:
                    etas = [e for e in itertools.product((-1, 0, 1), repeat=k) if sum(e) == 1 and sum(map(abs, e)) >= 3]
                    etas.sort(key=lambda e: sum(map(abs, e)))
                    con[A, k] = (con.get((A, 3), False)) or (connected(A, p, k, etas) and connected(comp, p, k, etas))
            v = lp(A, p, eps)
            for key in ([3] if con[A, 3] else []) + ([4] if con[A, 4] else []) + ['all']:
                cnt[key, s] = cnt.get((key, s), 0) + 1
                if v < best.get((key, s), (9e9,))[0]: best[key, s] = (v, [x for x in range(p) if A >> x & 1])
        for key in (3, 4, 'all'):
            print('p', p, 'eps', eps, 'k', key, ' s: min norm (number of orbits) ', '  '.join('%d: %.3f (%d)' % (s, best[key, s][0], cnt[key, s]) for s in range(0, p // 2 + 1) if (key, s) in best), flush=True)
        if p >= 17:
            for key in (3, 'all'):
                print('    extremal sets', key, {s: best[key, s][1] for s in range(4, p // 2 + 1) if (key, s) in best})
    print('time %.0f s' % (time.time() - T0), flush=True)
