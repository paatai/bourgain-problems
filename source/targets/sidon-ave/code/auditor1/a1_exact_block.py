#!/usr/bin/env python3
"""
AUDITOR1, check A1 (written independently of code/constructor and code/killer).

Object: CONSTRUCTOR.md Sec. 2 (frozen-walk block, Lemmas A1-A5, Theorem A).

EXACT parts (Python integers / fractions.Fraction only, no floating point):
  (1) certified floor(theta*sqrt(L)), theta^2 = 4 ln 2, from a rational enclosure of ln 2
      (series ln 2 = sum_{k>=1} 1/(k 2^k) with explicit tail bound);
  (2) one block, full enumeration of {-1,1}^L (L <= 16):
        - A1(a): v_k = 1  <=>  max_{j<k} |S_j| <= T  <=>  max_{j<k} |W_j| <= T  (W = unstopped walk),
        - A1(c): max_k |S_k| <= floor(T)+1 on every path,
        - Gram matrix of f_k exactly diag(p_k^2), p_k^2 >= 1/2,
        - martingale-difference property E[f_k | omega_1..omega_{k-1}] = 0 atom by atom;
  (3) exact integer DP: min_k p_k^2 >= 1/2 for every L <= LMAX_DP (the proof covers all L; this is a sanity check);
  (4) brute force over the FULL product space {-1,1}^{mL} (and over all test sign vectors) for tiny (L,T,m):
      checks orthonormality of the m-block system and the iid-maximum formulas used below;
  (5) Theorem A ratio for m = 2^L, L in LIST_RATIO:
        phi side   = E max_R |S^R_L|                        exact rational,
        Rad side  >= E max_R |sum_k p'_k r_{R,k}|            exact rational, p'_k = floor(2^B p_k)/2^B <= p_k
                                                             (contraction principle: p'_k/p_k in [0,1]),
      giving an exact rational lower bound for the ratio; compared with c_A sqrt(L) (c_A = 0.167714).
"""
from fractions import Fraction as Fr
from math import isqrt
import itertools
import sys
import time


# ---------------------------------------------------------------- (1) certified ln 2 and floor(T)
def ln2_enclosure(N=200):
    s = Fr(0)
    for k in range(1, N + 1):
        s += Fr(1, k * 2 ** k)
    tail = Fr(1, (N + 1) * 2 ** N)  # sum_{k>N} 1/(k 2^k) <= 1/((N+1) 2^N)
    return s, s + tail


LN2_LO, LN2_HI = ln2_enclosure()


def floor_T(L):
    """floor(sqrt(4 L ln 2)) certified: k^2 <= 4L ln2_lo and 4L ln2_hi < (k+1)^2."""
    lo, hi = 4 * L * LN2_LO, 4 * L * LN2_HI
    k = isqrt(int(lo))
    while (k + 1) ** 2 <= lo:
        k += 1
    if not (k * k <= lo and hi < (k + 1) ** 2):
        raise AssertionError("floor(T) not certified for L=%d" % L)
    return k


# ---------------------------------------------------------------- (2) one block, full enumeration
def block_paths(L, Tint):
    """All 2^L paths; returns list of (omega, v, f, S, W) as tuples of ints."""
    out = []
    for om in itertools.product((-1, 1), repeat=L):
        S = 0
        W = 0
        v, f, Ss, Ws = [], [], [], []
        for k in range(L):
            vk = 1 if abs(S) <= Tint else 0
            fk = om[k] * vk
            v.append(vk)
            f.append(fk)
            S += fk
            W += om[k]
            Ss.append(S)
            Ws.append(W)
        out.append((om, v, f, Ss, Ws))
    return out


def check_block(L, Tint):
    P = block_paths(L, Tint)
    N = len(P)
    # A1(a)
    for om, v, f, Ss, Ws in P:
        for k in range(L):
            prevS = [0] + Ss[:k]
            prevW = [0] + Ws[:k]
            a = (max(abs(x) for x in prevS) <= Tint)
            b = (max(abs(x) for x in prevW) <= Tint)
            assert v[k] == (1 if a else 0) == (1 if b else 0), "A1(a) fails"
    # A1(c)
    cap = max(max(abs(x) for x in Ss) for _, _, _, Ss, _ in P)
    assert cap <= Tint + 1, "A1(c) fails"
    # Gram exactly
    G = [[sum(p[2][i] * p[2][j] for p in P) for j in range(L)] for i in range(L)]
    off = max(abs(G[i][j]) for i in range(L) for j in range(L) if i != j) if L > 1 else 0
    p2 = [Fr(G[k][k], N) for k in range(L)]
    assert off == 0, "Gram off-diagonal nonzero"
    assert min(p2) >= Fr(1, 2), "p_k^2 < 1/2"
    # MDS: for each k and each prefix, sum over completions of f_k is 0
    for k in range(L):
        acc = {}
        for om, v, f, _, _ in P:
            key = om[:k]
            acc[key] = acc.get(key, 0) + f[k]
        assert all(val == 0 for val in acc.values()), "MDS fails"
    # law of |S_L|
    law = {}
    for _, _, _, Ss, _ in P:
        a = abs(Ss[-1])
        law[a] = law.get(a, 0) + 1
    return p2, cap, law


# ---------------------------------------------------------------- (3) exact DP for p_k^2
def dp_p2(L, Tint):
    """Exact counts (denominator 2^k at step k) of the stopped walk; returns p_k^2 as Fractions."""
    off = Tint + 1
    cnt = [0] * (2 * Tint + 3)
    cnt[off] = 1
    p2 = []
    for k in range(L):
        den = 2 ** k
        act = sum(cnt[i] for i in range(len(cnt)) if abs(i - off) <= Tint)
        p2.append(Fr(act, den))
        new = [0] * len(cnt)
        for i, c in enumerate(cnt):
            if c == 0:
                continue
            if abs(i - off) <= Tint:
                new[i - 1] += c
                new[i + 1] += c
            else:
                new[i] += 2 * c
        cnt = new
    lawS = {}
    den = 2 ** L
    for i, c in enumerate(cnt):
        if c:
            a = abs(i - off)
            lawS[a] = lawS.get(a, Fr(0)) + Fr(c, den)
    return p2, lawS


# ---------------------------------------------------------------- iid maxima (exact)
def emax_iid(law, m):
    """law: dict value(>=0, Fraction or int) -> probability (Fraction). Returns E max of m iid copies."""
    vals = sorted(law)
    tot = Fr(0)
    Gprev_m = Fr(0)
    G = Fr(0)
    for y in vals:
        G += law[y]
        Gm = G ** m
        tot += Fr(y) * (Gm - Gprev_m)
        Gprev_m = Gm
    return tot


def sqrt_floor_dyadic(q, B):
    """largest k/2^B with (k/2^B)^2 <= q, for a Fraction q >= 0."""
    k = isqrt((q.numerator * 4 ** B) // q.denominator)
    return Fr(k, 2 ** B)


def rad_law(pk):
    law = {}
    L = len(pk)
    for s in itertools.product((-1, 1), repeat=L):
        y = abs(sum(si * p for si, p in zip(s, pk)))
        law[y] = law.get(y, Fr(0)) + Fr(1, 2 ** L)
    return law


# ---------------------------------------------------------------- (4) brute force on the full product space
def brute_force(L, Tint, m):
    blocks = block_paths(L, Tint)
    p2 = [Fr(sum(b[2][k] ** 2 for b in blocks), len(blocks)) for k in range(L)]
    # orthonormality of the (unnormalized) m-block system f_{R,k}: Gram = diag(p_k^2) on the product space
    n = m * L
    Gram = [[0] * n for _ in range(n)]
    SLmax_sum = 0
    for combo in itertools.product(range(len(blocks)), repeat=m):
        fvec = []
        for R in range(m):
            fvec.extend(blocks[combo[R]][2])
        for i in range(n):
            if fvec[i]:
                for j in range(n):
                    Gram[i][j] += fvec[i] * fvec[j]
        SLmax_sum += max(abs(blocks[combo[R]][3][-1]) for R in range(m))
    Ntot = len(blocks) ** m
    ok_gram = all((Gram[i][j] == 0) if i != j else (Fr(Gram[i][i], Ntot) == p2[i % L]) for i in range(n) for j in range(n))
    phi_brute = Fr(SLmax_sum, Ntot)
    lawS = {}
    for b in blocks:
        a = abs(b[3][-1])
        lawS[a] = lawS.get(a, Fr(0)) + Fr(1, len(blocks))
    phi_formula = emax_iid(lawS, m)
    # Rademacher side with dyadic p'_k (exact): brute force over all n test signs
    pk = [sqrt_floor_dyadic(q, 20) for q in p2]
    tot = Fr(0)
    for eps in itertools.product((-1, 1), repeat=n):
        tot += max(abs(sum(eps[R * L + k] * pk[k] for k in range(L))) for R in range(m))
    rad_brute = tot / 2 ** n
    rad_formula = emax_iid(rad_law(pk), m)
    return ok_gram, phi_brute == phi_formula, rad_brute == rad_formula, phi_brute, rad_brute


def main():
    t0 = time.time()
    print("ln 2 enclosure width: %.3e" % float(LN2_HI - LN2_LO))
    print()
    print("(2) one block, full enumeration (exact)")
    for L in [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]:
        Tint = floor_T(L)
        p2, cap, law = check_block(L, Tint)
        p2dp, lawdp = dp_p2(L, Tint)
        lawdp_int = {a: q for a, q in lawdp.items()}
        assert p2dp == p2 and all(Fr(law[a], 2 ** L) == lawdp_int[a] for a in law), "DP != enumeration"
        print("  L=%2d floor(T)=%d  cap max|S_k|=%d (<= floor(T)+1)  min p_k^2=%s  A1(a),A1(c),Gram,MDS: OK" % (
            L, Tint, cap, min(p2)))
    print()
    print("(3) exact DP, min_k p_k^2 >= 1/2 for all L <= LMAX_DP")
    LMAX_DP = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    worst = (Fr(2), None)
    for L in range(1, LMAX_DP + 1):
        Tint = floor_T(L)
        p2, _ = dp_p2(L, Tint)
        mp = min(p2)
        if mp < worst[0]:
            worst = (mp, L)
        assert mp >= Fr(1, 2)
    print("  all L in [1,%d]: min_k p_k^2 >= 1/2.  Smallest min_k p_k^2 = %.6f at L=%d" % (
        LMAX_DP, float(worst[0]), worst[1]))
    print()
    print("(4) brute force on the full product space (toy thresholds T and the real one)")
    for (L, Tint, m) in [(3, 1, 2), (4, 1, 2), (4, 2, 2), (5, 1, 2), (3, 1, 3), (4, 1, 3), (6, floor_T(6), 2), (5, 2, 3)]:
        ok_gram, ok_phi, ok_rad, phib, radb = brute_force(L, Tint, m)
        print("  (L,T,m)=(%d,%d,%d): Gram=diag(p^2) exact: %s; E max|S_L| formula exact: %s; Rad-side formula exact: %s;"
              " ratio(dyadic p') = %.6f" % (L, Tint, m, ok_gram, ok_phi, ok_rad, float(radb / phib)))
        assert ok_gram and ok_phi and ok_rad
    print()
    print("(5) Theorem A ratio, m = 2^L, x_{R,k} = p_k e_R in l_inf^m (exact rational lower bound, B = 40 bits)")
    print("   L  floor(T)  m        phi side E max|S_L| (exact)   Rad side >= (exact)   ratio >=     ratio/sqrtL   c_A*sqrtL   Lemma A5 bound")
    from math import sqrt, exp
    cA = (1 - exp(-1)) / (sqrt(2) * (sqrt(4 * 0.6931471805599453) + 1))
    for L in [4, 6, 8, 10, 12]:
        Tint = floor_T(L)
        p2, lawS = dp_p2(L, Tint)
        m = 2 ** L
        phi = emax_iid(lawS, m)
        pk = [sqrt_floor_dyadic(q, 40) for q in p2]
        rad = emax_iid(rad_law(pk), m)
        ratio = rad / phi
        a5 = (1 - (1 - Fr(1, 2 ** L)) ** m) * sum(pk)
        assert rad >= a5
        assert phi <= Tint + 1
        print("  %2d   %2d    %6d     %.10f            %.10f       %.6f     %.4f       %.4f      %.4f" % (
            L, Tint, m, float(phi), float(rad), float(ratio), float(ratio) / sqrt(L), cA * sqrt(L), float(a5)))
        assert float(ratio) >= cA * sqrt(L)
    print()
    print("elapsed %.1f s" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
