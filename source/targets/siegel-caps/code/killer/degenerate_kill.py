#!/usr/bin/env python3
"""KILLER item (d): degenerate cases and the m = n+2 extension.

(d1) 2D core lemma (used for triples, Step F1, and for the short n=4 proof, Sec. 7):
     M2 = [[lam,-a],[-a,2a]], u = (-b,c), 0<=b<R2/2, |c|<R2;  g(u) = gcd(det M2, adj(M2)u);
     off-line: (adj(M2)u)_1 = a(c-2b) != 0.  Claim: sum_off g <= C rho^4 gcd(lam,a) d(det M2).
(d2) m = n+2 local bound (Step F1): for 3x3 T,
     nu_p(I_5,T) <~ sum_l p^{beta_2+beta_3 - (l_1+l_2+l_3)}  (claimed extension of BD Prop 4.2),
     hence <~ p^{o_p(g^(12))}.  Siegel, m=5,n=3 (eps=1):
     A(I_5,T) = (8 pi^5/3) det(T)^{1/2} prod_p alpha_p,  alpha_p = (1-p^-2)(1-p^-4)/(1-chi(p)/p) for odd p not | det,
     chi(p) = (-det T / p).  For det T = 2^k: prod_{p odd} = 0.798843 * L(1,chi_{-4}) (k even) or L(1,chi_{-8}) (k odd).
     So alpha_2(T) = A / ((8pi^5/3) 2^{k/2} 0.798843 L).  Compare with the extended Prop sum S_2^ext(T).
"""
import itertools, math, sys, random, time
import numpy as np
from sympy import factorint
from reps import count_reps, prop42_sum, det_int, vp

def ndiv(n):
    d = 1
    for e in factorint(abs(n)).values():
        d *= e + 1
    return d

def core2d(R2, trials=300, seed=3):
    rng = random.Random(seed)
    bs = np.array([b for b in range(R2) if 2*b < R2], dtype=np.int64)
    cs = np.array([c for c in range(-R2, R2 + 1) if abs(c) < R2], dtype=np.int64)
    B, Cc = np.meshgrid(bs, cs, indexing='ij'); B = B.ravel(); Cc = Cc.ravel()
    u1 = -B; u2 = Cc
    worst = (0, None)
    for t in range(trials):
        a = rng.randrange(1, (R2 + 1) // 2) if R2 > 2 else 1
        if 2*a >= R2: a = max(1, (R2 - 1) // 2)
        mode = t % 4
        if mode == 0: lam = rng.randrange(10**6, 10**15)
        elif mode == 1: lam = a * rng.randrange(10**4, 10**12)          # gcd(lam,a) = a
        elif mode == 2:                                                 # det = a(2lam-a) highly divisible
            N = rng.choice([2**40, 3**25, math.factorial(15), 2**16 * 3**8 * 5**5])
            # 2lam - a = 0 mod N -> lam = (a + kN)/2
            k = rng.randrange(1, 30)
            if (a + k * N) % 2: k += 1
            if (a + k * N) % 2: continue
            lam = (a + k * N) // 2
        if lam * a * 4 >= 2**62 or lam * R2 * 4 >= 2**62: continue
        else: lam = rng.randrange(1, 300)
        det = 2*lam*a - a*a
        if det == 0: continue
        # adj(M2) = [[2a, a],[a, lam]]
        v1 = 2*a*u1 + a*u2
        v2 = a*u1 + lam*u2
        g = np.gcd(np.gcd(v1, v2), np.int64(abs(det)))
        off = v1 != 0
        S = int(g[off].sum())
        bound = len(B) * math.gcd(lam, a) * ndiv(abs(det))
        r = S / bound
        if r > worst[0]:
            worst = (r, (lam, a, det, S, len(B)))
    return worst

def fam3(emax, maxnorm):
    E3 = [[2, 1], [1, 2]]
    for es in itertools.combinations_with_replacement(range(emax + 1), 3):
        T = [[0]*3 for _ in range(3)]
        for i in range(3): T[i][i] = 2 ** es[i]
        if max(T[i][i] for i in range(3)) <= maxnorm:
            yield T, f"diag{tuple(2**e for e in es)}"
    for e in range(emax + 1):
        for f in range(emax + 1):
            if 2 ** (e + 1) > maxnorm or 2 ** f > maxnorm: continue
            T = [[2 ** (e + 1), 2 ** e, 0], [2 ** e, 2 ** (e + 1), 0], [0, 0, 2 ** f]]
            yield T, f"2^{e}E3+2^{f}"

def L1(chi_mod):
    return {4: math.pi / 4, 8: math.pi / (2 * math.sqrt(2))}[chi_mod]

def mn2_test(emax=7, maxnorm=256):
    rows = []
    c = (8 * math.pi ** 5 / 3) * 0.798843
    for T, lab in fam3(emax, maxnorm):
        A = count_reps(T)
        if A == 0: continue
        D = det_int(T)
        f = factorint(D)
        k = f.get(2, 0)
        odd = {p: e for p, e in f.items() if p != 2}
        S2, _ = prop42_sum(T, 2, extra=1)
        if odd:
            # ratio vs full bad-prime product (odd primes: use extended sum too; chi-factor omitted -> rough)
            Sodd = 1.0
            for p in odd: Sodd *= prop42_sum(T, p, extra=1)[0]
            rows.append((lab, A, D, None, S2, A / (c * math.sqrt(D) * S2 * Sodd)))
            continue
        alpha2 = A / (c * 2 ** (k / 2) * L1(4 if k % 2 == 0 else 8))
        rows.append((lab, A, D, alpha2, S2, alpha2 / S2))
    return rows

if __name__ == '__main__':
    print("(d1) 2D core lemma: worst sum_off g / (#box * gcd(lam,a) * d(det))")
    for R2 in [16, 36, 64, 100, 196, 400]:
        w = core2d(R2)
        print(f"   R2={R2}: worst ratio {w[0]:.4f}  at (lam,a,det,S,#box)={w[1]}")
    print("(d2) m=n+2 (m=5,n=3) local bound at p=2: alpha_2(T) vs extended Prop-4.2 sum S_2^ext")
    t0 = time.time()
    rows = mn2_test(int(sys.argv[1]) if len(sys.argv) > 1 else 7, int(sys.argv[2]) if len(sys.argv) > 2 else 256)
    byk = {}
    for r in rows:
        k = vp(r[2], 2)
        byk.setdefault(k, []).append(r)
    for k in sorted(byk):
        w = max(byk[k], key=lambda r: r[5])
        a2 = [r[3] for r in byk[k] if r[3] is not None]
        print(f"   o_2(det)={k:2d}  #T={len(byk[k]):3d}  max ratio={w[5]:.4f} ({w[0]})  max alpha_2={max(a2) if a2 else float('nan'):.4g}")
    print(f"   time {time.time()-t0:.0f}s")
