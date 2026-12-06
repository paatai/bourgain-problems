#!/usr/bin/env python3
"""KILLER test of the siegel-caps core lemma (STATUS.md Sec. 6 Step C).

Core lemma (as stated): M = [[lam,-a2,-a3],[-a2,2a2,G],[-a3,G,2a3]] nonsingular,
0 <= a2,a3 < R2/2, |G| < R2 (R2 = rho^2).  Box B = {u=(-a4,G24,G34): 0<=a4<R2/2, |G24|,|G34|<R2}.
g(u) = gcd(det M, adj(M) u) = [Z^3 : M Z^3 + Z u].   Off-plane: (adj(M) u)_1 != 0.
Claim: S_off := sum_{u in B off-plane} g(u) <= C rho^6 g_2(M) d(det M).

We report, for each M:
  R1 = S_off / (#B * g_2 * d(s_3))          (lemma normalisation, #B ~ 2 rho^6)
  R2 = S_off / (#B * sum_xi 1/ord(xi))       (sharp form coming out of the proof)
  on = mean of g over the special plane (should be huge; shows exclusion needed)
All arithmetic exact (int64 with explicit overflow guard; python ints for scalars).
"""
import math, random, sys, time
import numpy as np
from sympy import factorint, divisors

def box(R2):
    a4 = [a for a in range(0, R2) if 2 * a < R2]
    gg = [g for g in range(-R2, R2 + 1) if abs(g) < R2]
    U1, U2, U3 = np.meshgrid(-np.array(a4, dtype=np.int64), np.array(gg, dtype=np.int64),
                             np.array(gg, dtype=np.int64), indexing='ij')
    return U1.ravel(), U2.ravel(), U3.ravel()

def adj3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return [[e*i - f*h, -(b*i - c*h), b*f - c*e],
            [-(d*i - f*g), a*i - c*g, -(a*f - c*d)],
            [d*h - e*g, -(a*h - b*g), a*e - b*d]]

def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)

def smith3(M, det):
    g1 = 0
    for r in M:
        for x in r:
            g1 = math.gcd(g1, x)
    A = adj3(M)
    g2 = 0
    for r in A:
        for x in r:
            g2 = math.gcd(g2, x)
    s1 = g1; s2 = g2 // g1; s3 = abs(det) // g2
    return s1, s2, s3, g2

def sum_inv_ord(s1, s2, s3):
    """exact sum over xi in Z/s1+Z/s2+Z/s3 of 1/ord(xi) (as float), s1|s2|s3."""
    f = factorint(s3)
    # multiplicative over primes: group = prod_p (Z/p^a1 + Z/p^a2 + Z/p^a3)
    tot = 1.0
    for p, e3 in f.items():
        e1 = 0; t = s1
        while t % p == 0: t //= p; e1 += 1
        e2 = 0; t = s2
        while t % p == 0: t //= p; e2 += 1
        # number of elements killed by p^j: p^{min(j,e1)+min(j,e2)+min(j,e3)}
        killed = [p ** (min(j, e1) + min(j, e2) + min(j, e3)) for j in range(e3 + 1)]
        s = 1.0  # order 1
        for j in range(1, e3 + 1):
            s += (killed[j] - killed[j - 1]) / p ** j
        tot *= s
    return tot

def ndiv(n):
    d = 1
    for p, e in factorint(n).items():
        d *= e + 1
    return d

def test_M(lam, a2, a3, G, U, R2):
    U1, U2, U3 = U
    M = [[lam, -a2, -a3], [-a2, 2*a2, G], [-a3, G, 2*a3]]
    det = det3(M)
    if det == 0:
        return None
    A = adj3(M)
    bound = max(abs(x) for r in A for x in r) * 3 * R2
    assert bound < 2**62 and abs(det) < 2**62, "overflow risk"
    v1 = A[0][0]*U1 + A[0][1]*U2 + A[0][2]*U3
    v2 = A[1][0]*U1 + A[1][1]*U2 + A[1][2]*U3
    v3 = A[2][0]*U1 + A[2][1]*U2 + A[2][2]*U3
    g = np.gcd(np.gcd(np.gcd(v1, v2), v3), np.int64(abs(det)))
    off = v1 != 0
    S_off = int(g[off].sum()); n_on = int((~off).sum())
    S_on = int(g[~off].sum())
    s1, s2, s3, g2 = smith3(M, det)
    sio = sum_inv_ord(s1, s2, s3)
    nB = len(U1)
    R1 = S_off / (nB * g2 * ndiv(s3))
    R2r = S_off / (nB * sio)
    return dict(lam=lam, a2=a2, a3=a3, G=G, det=det, s=(s1, s2, s3), g2=g2, R1=R1, R2=R2r,
                S_off=S_off, mean_off=S_off / max(1, nB - n_on), mean_on=S_on / max(1, n_on),
                n_on=n_on, nB=nB, sio=sio)

def cap_params(R2, rng):
    while True:
        a2 = rng.randrange(1, (R2 + 1) // 2 + 1)
        a3 = rng.randrange(1, (R2 + 1) // 2 + 1)
        if 2*a2 >= R2 or 2*a3 >= R2: continue
        G = rng.randrange(-R2 + 1, R2)
        if 4*a2*a3 - G*G <= 0: continue   # need Gram(y2,y3) pos. def. (nonsingular block)
        return a2, a3, G

def lam_for_divisibility(a2, a3, G, N, lo, rng):
    """lam with det M = lam*D2 - 2 a2 a3 (a2+a3-G) == 0 mod N (if solvable), lam >= lo."""
    D2 = 4*a2*a3 - G*G
    E = 2*a2*a3*(a2 + a3 - G)
    g = math.gcd(D2, N)
    if E % g: return None
    N1 = N // g
    lam0 = (E // g) * pow(D2 // g, -1, N1) % N1 if N1 > 1 else 0
    k = (lo - lam0) // N1 + 1 + rng.randrange(0, 50)
    return lam0 + k * N1

def run(R2, seed=1, nrand=300, verbose=False):
    rng = random.Random(seed)
    U = box(R2)
    results = []
    def rec(tag, r):
        if r is None: return
        r['tag'] = tag
        results.append(r)
    # F1 random lam, random cap params
    for _ in range(nrand):
        a2, a3, G = cap_params(R2, rng)
        lam = rng.randrange(10**6, 10**12)
        rec('F1-rand', test_M(lam, a2, a3, G, U, R2))
    # F2 det divisible by large smooth N
    smooth = [2**30, 3**19, 2**10 * 3**6 * 5**4 * 7**3, math.factorial(16), 30030 * 30030,
              2**20 * 3**10, 6**16, 2**40, 5**17, 510510 * 4096]
    for N in smooth:
        for _ in range(nrand // 10):
            a2, a3, G = cap_params(R2, rng)
            lam = lam_for_divisibility(a2, a3, G, N, 10**6, rng)
            if lam is None or lam > 10**14: continue
            rec('F2-smoothdet', test_M(lam, a2, a3, G, U, R2))
    # F3 scaled: M = t M0
    for t in [2, 3, 4, 5, 6, 8, 12]:
        for _ in range(nrand // 10):
            a2, a3, G = cap_params(R2 // t, rng) if R2 // t >= 3 else (1, 1, 0)
            lam0 = rng.randrange(10**5, 10**10)
            rec('F3-scaled', test_M(t*lam0, t*a2, t*a3, t*G, U, R2))
    # F4 maximal rows (dual vectors near threshold)
    for _ in range(nrand // 3):
        a2 = (R2 - 1) // 2; a3 = (R2 - 1) // 2 - rng.randrange(0, 2)
        G = rng.choice([-1, 1]) * (R2 - 1 - rng.randrange(0, 3))
        if 4*a2*a3 - G*G <= 0: continue
        lam = rng.randrange(10**6, 10**12)
        rec('F4-maxrows', test_M(lam, a2, a3, G, U, R2))
    # F5 tiny rows
    for (a2, a3, G) in [(1, 1, 0), (1, 1, 1), (1, 1, -1), (1, 2, 0), (2, 2, 1), (1, 3, 1), (2, 3, 2)]:
        for _ in range(nrand // 30):
            lam = rng.randrange(10**3, 10**12)
            rec('F5-tinyrows', test_M(lam, a2, a3, G, U, R2))
            for N in [2**30, 3**18, math.factorial(15)]:
                lam = lam_for_divisibility(a2, a3, G, N, 10**3, rng)
                if lam is not None and lam < 10**14:
                    rec('F5-tiny+smooth', test_M(lam, a2, a3, G, U, R2))
    # F6 small lam (lemma claims no lam dependence)
    for _ in range(nrand // 3):
        a2, a3, G = cap_params(R2, rng)
        lam = rng.randrange(-50, 200)
        rec('F6-smalllam', test_M(lam, a2, a3, G, U, R2))
    return results

def hill_climb(R2, seed=7, iters=400):
    rng = random.Random(seed)
    U = box(R2)
    best = None
    a2, a3, G = cap_params(R2, rng)
    lam = rng.randrange(10**6, 10**12)
    cur = test_M(lam, a2, a3, G, U, R2)
    for it in range(iters):
        b2, b3, H, l = a2, a3, G, lam
        mv = rng.randrange(5)
        if mv == 0: b2 = min(max(1, a2 + rng.choice([-1, 1])), (R2 - 1) // 2)
        elif mv == 1: b3 = min(max(1, a3 + rng.choice([-1, 1])), (R2 - 1) // 2)
        elif mv == 2: H = min(max(-R2 + 1, G + rng.choice([-1, 1])), R2 - 1)
        elif mv == 3: l = lam + rng.randrange(-1000, 1000)
        else:
            N = rng.choice([2**36, 3**22, math.factorial(17), 2**12 * 3**8 * 5**5 * 7**4])
            l2 = lam_for_divisibility(b2, b3, H, N, 10**6, rng)
            if l2 is not None and l2 < 10**14: l = l2
        if 4*b2*b3 - H*H <= 0: continue
        r = test_M(l, b2, b3, H, U, R2)
        if r is None: continue
        if cur is None or r['R2'] >= cur['R2'] or rng.random() < 0.05:
            a2, a3, G, lam, cur = b2, b3, H, l, r
            if best is None or r['R2'] > best['R2']:
                best = r
    return best

if __name__ == '__main__':
    R2list = [int(x) for x in sys.argv[1:]] or [16, 36]
    for R2 in R2list:
        t0 = time.time()
        res = run(R2, seed=R2, nrand=200)
        hc = [hill_climb(R2, seed=s, iters=250) for s in range(4)]
        res += [dict(h, tag='HC') for h in hc if h]
        print(f"=== R2 = rho^2 = {R2}, |B| = {res[0]['nB']}, #M tested = {len(res)}, time {time.time()-t0:.1f}s")
        tags = sorted(set(r['tag'] for r in res))
        for tg in tags:
            rr = [r for r in res if r['tag'] == tg]
            w1 = max(rr, key=lambda r: r['R1']); w2 = max(rr, key=lambda r: r['R2'])
            mo = min(r['mean_on'] / max(1e-9, r['mean_off']) for r in rr if r['n_on'] > 0) if any(r['n_on'] for r in rr) else float('nan')
            print(f"  {tg:16s} n={len(rr):4d} maxR1={w1['R1']:.3f} (lam={w1['lam']},a2={w1['a2']},a3={w1['a3']},G={w1['G']},s={w1['s']})"
                  f"  maxR2={w2['R2']:.3f} (s={w2['s']})  min(mean_on/mean_off)={mo:.3g}")
        sys.stdout.flush()
