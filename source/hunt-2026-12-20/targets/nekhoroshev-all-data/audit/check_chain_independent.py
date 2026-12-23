#!/usr/bin/env python3
"""Independent check of the resonance lemmas behind "Theorem 4" of NOTE.md
(paper, Section 8: Lemmas on chains).  Shares no code with scripts/check_chain.py.

Part 1.  Identities.  For J = 1..4 and all choices of labels and signs the functions F of the
         proof are evaluated at random points modulo the prime 2^31-1 (4 points).  A function that
         vanishes at all of them is treated as identically zero, and the conclusion of the lemma
         is tested.  (A non-zero F is missed with probability about 1e-35 per choice.)
Part 2.  Honest rational points close to the ones used in the proof (xi_j = 1 + r M_{j-1},
         r slightly larger than 2^{1/s}, s = 1 and s = 1/2), exact integers, brute force over all 5-tuples.
"""
import itertools, random, sys
from fractions import Fraction as Fr
from math import lcm
import numpy as np

P = 2**31 - 1
random.seed(20261222)

def chain(xis):
    """alpha, beta, M of the paper, for Fractions"""
    M = [Fr(1)]; al = []; be = []
    for x in xis:
        al.append(M[-1] / (x - 1)); be.append(-M[-1] / x); M.append(M[-1] + al[-1] + be[-1])
    return al, be, M

def chain_mod(xis):
    inv = lambda a: pow(a % P, P - 2, P)
    M = [1]; al = []; be = []
    for x in xis:
        al.append(M[-1] * inv(x - 1) % P); be.append(-M[-1] * inv(x) % P)
        M.append((M[-1] + al[-1] + be[-1]) % P)
    return al, be, M

def part1(J, signs):
    L = 2 * J + 1                                  # label 0; (j,1) -> 2j-1 ; (j,2) -> 2j
    pts = []
    for _ in range(4):
        xi = [random.randrange(2, P) for _ in range(J)]
        al, be, M = chain_mod(xi)
        f = [0] + [v for j in range(J) for v in (al[j], be[j])]
        z = random.randrange(1, P) if signs else 0
        pts.append((np.array(f, dtype=np.int64), M, z))
    sg = [1, -1] if signs else [1]
    sym = [(l, s) for l in range(L) for s in sg]
    S = len(sym)
    lab = np.array([a for a, _ in sym], dtype=np.int64); sgn = np.array([b for _, b in sym], dtype=np.int64)

    # (K1): n1..n5 in X, n = n1-n2+n3-n4+n5, F = n^2 - (n1^2-n2^2+n3^2-n4^2+n5^2)
    idx = np.indices((S,) * 5).reshape(5, -1)
    pi = np.array([1, -1, 1, -1, 1])
    zero = np.ones(idx.shape[1], dtype=bool)
    for f, M, z in pts:
        x = (f[lab] + z) % P
        n = np.zeros(idx.shape[1], dtype=np.int64); q = n.copy()
        for i in range(5):
            xi_ = x[idx[i]]
            n = (n + pi[i] * sgn[idx[i]] * xi_) % P
            q = (q + pi[i] * (xi_ * xi_ % P)) % P
        zero &= ((n * n - q) % P == 0)
    good = 0; bad = 0
    for col in np.nonzero(zero)[0]:
        t = idx[:, col]; c = [0] * L; e = [0] * L
        for i in range(5):
            c[lab[t[i]]] += int(pi[i]); e[lab[t[i]]] += int(pi[i] * sgn[t[i]])
        nz = [l for l in range(L) if c[l]]
        ok = len(nz) == 1 and c[nz[0]] == 1 and all(e[l] in (0,) if l != nz[0] else abs(e[l]) == 1 for l in range(L))
        good += ok; bad += (not ok)
    print(f"  J={J} signs={int(signs)}  (K1): {idx.shape[1]} choices, {good+bad} identities, conclusion fails for {bad}")

    # (K2): n' = m_j + (even entries) - (odd entries), two of each
    idx = np.indices((S,) * 4).reshape(4, -1)       # positions: even, even, odd, odd
    pi = np.array([1, 1, -1, -1])
    tot = {0: 0, '+': 0, '-': 0, 'other': 0}
    for j in range(J + 1):
        zero = np.ones(idx.shape[1], dtype=bool)
        for f, M, z in pts:
            x = (f[lab] + z) % P; m = (M[j] + z) % P
            n = np.full(idx.shape[1], m, dtype=np.int64); q = np.full(idx.shape[1], m * m % P, dtype=np.int64)
            for i in range(4):
                xi_ = x[idx[i]]
                n = (n + pi[i] * sgn[idx[i]] * xi_) % P
                q = (q + pi[i] * (xi_ * xi_ % P)) % P
            zero &= ((n * n - q) % P == 0)
        for col in np.nonzero(zero)[0]:
            t = idx[:, col]; ev = sorted(int(lab[a]) for a in t[:2]); od = sorted(int(lab[a]) for a in t[2:])
            e = [0] * L
            for i in range(4): e[lab[t[i]]] += int(pi[i] * sgn[t[i]])
            allplus = all(sgn[a] == 1 for a in t)
            if ev == od and not any(e): tot[0] += 1
            elif j < J and ev == [2 * j + 1, 2 * j + 2] and od == [0, 0] and allplus: tot['+'] += 1
            elif j >= 1 and od == [2 * j - 1, 2 * j] and ev == [0, 0] and allplus: tot['-'] += 1
            else: tot['other'] += 1
    print(f"  J={J} signs={int(signs)}  (K2): {idx.shape[1]*(J+1)} choices, identities: case (0) {tot[0]}, case (+) {tot['+']} "
          f"(expected {2*J}), case (-) {tot['-']} (expected {2*J}), others {tot['other']}")

def part2(xis, zeta, name):
    """brute force at a rational point; every 5-tuple, all positions of the entry outside X"""
    J = len(xis); al, be, M = chain(xis)
    f = [Fr(0)] + [v for j in range(J) for v in (al[j], be[j])]
    D = 1
    for v in f + M + [zeta]: D = lcm(D, v.denominator)
    x = [int((v + zeta) * D) for v in f]; m = [int((v + zeta) * D) for v in M]
    X = [(v, l) for l, v in enumerate(x)] + ([(-v, l) for l, v in enumerate(x)] if zeta else [])
    vals = [v for v, _ in X]
    if len(set(vals)) != len(vals): print("  coincidence in X", name); return
    region = 0 <= zeta < Fr(1, 10) and all(z > 1 for z in xis) and all(a < Fr(1, 2) for a in al)
    # (K1)
    tri = {}
    for a in itertools.combinations_with_replacement(range(len(X)), 3):
        key = (sum(X[i][0] for i in a), sum(X[i][0] ** 2 for i in a)); tri.setdefault(key, []).append(a)
    badK1 = 0; cnt = 0
    for a in itertools.combinations_with_replacement(range(len(X)), 3):
        s = sum(X[i][0] for i in a); q = sum(X[i][0] ** 2 for i in a)
        for b in itertools.combinations_with_replacement(range(len(X)), 2):
            n = s - sum(X[i][0] for i in b)
            if n * n == q - sum(X[i][0] ** 2 for i in b):
                cnt += 1
                L1 = sorted(X[i][1] for i in a)
                hit = [l for v, l in X if v == n]
                if not hit or sorted([X[i][1] for i in b] + hit) != L1: badK1 += 1
    # (K2): m_j = sum(odd) - sum(even); one entry n' outside X, in an odd or in an even position
    up = dn = same = bad = 0
    Xs = set(vals)
    for j in range(J + 1):
        for ev in itertools.product(range(len(X)), repeat=2):
            for od in itertools.product(range(len(X)), repeat=2):
                n = m[j] + X[ev[0]][0] + X[ev[1]][0] - X[od[0]][0] - X[od[1]][0]
                if n in Xs: continue
                if n * n != m[j] ** 2 + X[ev[0]][0] ** 2 + X[ev[1]][0] ** 2 - X[od[0]][0] ** 2 - X[od[1]][0] ** 2: continue
                e = sorted(X[i][0] for i in ev); o = sorted(X[i][0] for i in od)
                le = sorted(X[i][1] for i in ev); lo = sorted(X[i][1] for i in od)
                if n == m[j] and le == lo: same += 1
                elif j < J and n == m[j + 1] and o == [x[0], x[0]] and e == sorted((x[2*j+1], x[2*j+2])): up += 1
                elif j >= 1 and n == m[j - 1] and e == [x[0], x[0]] and o == sorted((x[2*j-1], x[2*j])): dn += 1
                else: bad += 1
        # n' in an even position: n' = sum of three odd - other even - m_j
        for od in itertools.combinations_with_replacement(range(len(X)), 3):
            for ev in range(len(X)):
                n = sum(X[i][0] for i in od) - X[ev][0] - m[j]
                if n in Xs: continue
                if n * n == sum(X[i][0] ** 2 for i in od) - X[ev][0] ** 2 - m[j] ** 2: bad += 1
    # the factor 3 counts the positions of n' among n1, n3, n5
    print(f"  {name}: region ok {region}, common denominator {D}, |X|={len(X)}, M_J={float(M[-1]):.4f}; "
          f"(K1) solutions {cnt}, bad {badK1}; (K2) up {3*up} down {3*dn} (expected {6*J} each), other bad {bad}")

if __name__ == "__main__":
    print("Part 1: identities")
    for J in (1, 2, 3, 4):
        part1(J, False)
        if J <= 3: part1(J, True)
    print("Part 2: rational points near xi_j = 1 + r M_{j-1}")
    def point(r, J, jit):
        """rational xi_j near 1 + r M_{j-1}, small denominators, slightly moved"""
        M = Fr(1); out = []
        for j in range(J):
            x = (1 + Fr(r) * M + Fr(jit[j])).limit_denominator(60)
            out.append(x); M = M + M / (x * (x - 1))
        return out
    for r, s in ((Fr(21, 10), 1), (Fr(41, 10), Fr(1, 2))):
        for J in (1, 2, 3, 4):
            jit = [Fr(random.randrange(1, 40), 1000) for _ in range(J)]
            part2(point(r, J, jit), Fr(0), f"periodic, s={s}, J={J}")
        for J in (1, 2, 3):
            jit = [Fr(random.randrange(1, 40), 1000) for _ in range(J)]
            part2(point(r, J, jit), Fr(1, random.choice([13, 17, 19, 23, 29, 31])), f"odd/even, s={s}, J={J}")
    print("  the constructor's simulated chain:")
    part2([Fr(3), Fr(4)], Fr(0), "periodic, xi=(3,4)")
    print("done")
