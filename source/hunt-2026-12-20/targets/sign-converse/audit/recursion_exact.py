#!/usr/bin/env python3
"""AUDIT (sign-converse, P028).  The unequal-size form of the doubling lemma, checked exhaustively for D = 5, 6, 7.

Lemma.  Let E1 in Z^r and E2 in Z^s be sign-shattered, s <= r.  Then
    F = {(a, a|_s) : a in E1} u {((b,0), -b) : b in E2} u {(e_i, 0) : i <= s}   in Z^{r+s}
is sign-shattered, with |E1| + |E2| + s elements, entries stay in {-1,0,1}.  Hence V(r+s) >= V(r) + V(s) + min(r,s).
Proof.  Let p in R^r, q in R^s have the wanted signs of sin(pi<a,p>), sin(pi<b,q>), moved slightly so that (p_i+q_i)/2 is not
an integer.  Put x' = ((p|_s + q)/2 + v, p|_{>s}), x'' = (p|_s - q)/2 + v with v in {0,1}^s.  Then <(a,a|_s),(x',x'')> =
<a,p> + 2<a|_s,v>, <((b,0),-b),(x',x'')> = <b,q>, and the choice of v_i fixes the sign of sin(pi x'_i).

Here: E for D = 1, 2 by hand, E3 and E4 = the record's certificates; for every one of the 2^|F| sign patterns the witness of
the proof is formed and the |F| signs are recomputed from the definition in 64-bit integers (unit 2^-28).
Usage: python3 recursion_exact.py
"""
import json

import numpy as np

CERT = "/home/ubuntu/work/bourgain72/targets/sidon-signs/code/certificates.json"
ONE = 1 << 28


def load(D):
    c = json.load(open(CERT))[f"D{D}"]
    E = np.array(c["E"], dtype=np.int64)
    n = len(E)
    W = np.array([c["witnesses_u_times_2^19"][str(k)] for k in range(1 << n)], dtype=np.int64)      # units 2^-19
    # re-verify the certificate itself, bit j of the code = 1 <=> sign +
    v = W @ E.T
    assert (v % (1 << 19) != 0).all()
    bits = ((v >> 19) & 1) == 0
    codes = (bits * (1 << np.arange(n))).sum(axis=1)
    assert (codes == np.arange(1 << n)).all()
    return E, W


def combine(E1, E2):
    r, s = E1.shape[1], E2.shape[1]
    assert s <= r
    top = np.hstack([E1, E1[:, :s]])
    mid = np.hstack([E2, np.zeros((len(E2), r - s), dtype=np.int64), -E2])
    bot = np.hstack([np.eye(s, r, dtype=np.int64), np.zeros((s, s), dtype=np.int64)])
    return np.vstack([top, mid, bot])


def check(name, E1, W1, E2, W2):
    r, s = E1.shape[1], E2.shape[1]
    n1, n2 = len(E1), len(E2)
    F = combine(E1, E2)
    n, D = F.shape
    assert set(np.unique(F)) <= {-1, 0, 1} and all(f.any() for f in F)
    keys = {tuple(f) for f in F} | {tuple(-f) for f in F}
    assert len(keys) == 2 * n
    total = 0
    c2 = np.arange(1 << n2)
    for c1 in range(1 << n1):
        # units 2^-28: p = W1 * 2^9 + 2 (tiny shift 2^-27), q = W2 * 2^9;  (p +- q)/2 is then an odd multiple of 2^-28
        p = W1[c1] * (1 << 9) + 2
        q = W2[c2] * (1 << 9)
        half_plus = (p[:s] + q) // 2
        half_minus = (p[:s] - q) // 2
        for d in range(1 << s):
            want_d = np.array([(d >> i) & 1 for i in range(s)])
            plus = ((half_plus >> 28) & 1) == 0
            v = (plus != want_d) * ONE
            X = np.hstack([half_plus + v, np.broadcast_to(p[s:], (len(c2), r - s)), half_minus + v])
            val = X @ F.T
            assert (val % ONE != 0).all()
            bits = ((val >> 28) & 1) == 0
            code = (bits * (1 << np.arange(n))).sum(axis=1)
            want = c1 + (c2 << n1) + (d << (n1 + n2))
            assert (code == want).all()
            total += len(c2)
    assert total == 1 << n
    print(f"{name}: D = {D}, |F| = {n} = {n / D:.3f} D; all 2^{n} = {total} sign patterns realized (exact)", flush=True)
    return F


if __name__ == "__main__":
    E1 = np.array([[1]], dtype=np.int64)
    W1 = np.array([[3 << 18], [1 << 18]], dtype=np.int64)                     # x = 3/2 (sign -), x = 1/2 (sign +)
    E3, W3 = load(3)
    E4, W4 = load(4)
    E2, W2 = load(2)
    print("certificates of the record re-verified: V(2) >= %d, V(3) >= %d, V(4) >= %d" % (len(E2), len(E3), len(E4)))
    check("4 + 1", E4, W4, E1, W1)
    check("3 + 2", E3, W3, E2, W2)
    F6 = check("3 + 3", E3, W3, E3, W3)
    F7 = check("4 + 3", E4, W4, E3, W3)
    print("the 19 vectors for D = 6:", [tuple(int(c) for c in f) for f in F6])
    # lower bounds from the recursion, starting from V(1), ..., V(4) >= 1, 4, 8, 12
    L = {1: 1, 2: 4, 3: 8, 4: 12}
    for D in range(5, 4097):
        L[D] = max(L[D - s] + L[s] + s for s in range(1, D // 2 + 1))
    print("lower bounds for V(D), D = 1..32:", [L[D] for D in range(1, 33)])
    print("first D with the bound > 3D:", min(D for D in L if L[D] > 3 * D), "; > 4(D-1):", min(D for D in L if D > 1 and L[D] > 4 * (D - 1)),
          "; > 4D:", min(D for D in L if L[D] > 4 * D), "; > 5D:", min(D for D in L if L[D] > 5 * D), "; > 6D:", min(D for D in L if L[D] > 6 * D))
    from math import log2
    print("min over 1 <= D <= 4096 of bound/((D/4) log2(4D)) =", round(min(L[D] / (D / 4 * log2(4 * D)) for D in L), 4))
    print("bound/((D/2) log2 D) at D = 64, 256, 1024, 4096:", [round(L[D] / (D / 2 * log2(D)), 4) for D in (64, 256, 1024, 4096)])
