#!/usr/bin/env python3
"""Exact checks of the gated colour-history tree of CONSTRUCTOR2.md (Sections 4-5).

Only integers and fractions.Fraction are used. Nothing here is needed for the proofs, which are
complete on paper; the script checks small instances of every lemma and of the main inequality.

Real version, parameters M (colours), h, B (integers):
  V   = words over {0..M-1} of length <= D = M*h      (one unit vector x_w per word)
  V+  = words of length <= D+1                         (states only)
  S(empty) = 0 in Z^M;  open_w = [|S(w)|_2^2 < B^2];  X_w = eps_w * open_w;
  S(wj) = S(w) + X_w e_j.
Complex version: eps_w ranges over the K-th roots of unity, here K = 4 (Gaussian integers).

Checks:
  (L1) |S_i(w)| <= B for all w in V+ and all sign patterns (real); |S_i(w)|^2 < (B+1)^2 (complex).
  (L2) ||x_w||_inf = 1 (some pattern opens the gate at w) when B^2 > M.
  (L3) E|S(w)|^2 = sum over strict prefixes v of P(open_v) <= |w|, and P(open_w) >= 1 - |w|/B^2.
  (L4) colouring lemma, for EVERY colouring: the path w_{t+1} = w_t chi(w_t) depends only on the
       colour sequence c_t = chi(w_t), so it suffices to run over all c in [M]^(D+1).
  (RS) exact value of E_r ||sum_w l_w r_w x_w||_inf for small trees and several integer l, compared
       with the proven lower bound (1 - D/B^2) |l|_1 and with sum_w |l_w| P(open_w).
"""
from fractions import Fraction
from itertools import product
import random


def words(M, maxlen):
    out = [()]
    frontier = [()]
    for _ in range(maxlen):
        frontier = [w + (j,) for w in frontier for j in range(M)]
        out.extend(frontier)
    return out


def path_states(w, signs, M, B):
    """States S(w_0), ..., S(w_d) along the prefixes of w (d = len(w)), gates open_{w_t} for t < d,
    and X_{w_t} for t < d. signs[t] is the sign at the prefix w[:t]."""
    S = [0] * M
    states = [tuple(S)]
    opens = []
    Xs = []
    for t in range(len(w)):
        op = sum(s * s for s in S) < B * B
        X = signs[t] if op else 0
        opens.append(op)
        Xs.append(X)
        S[w[t]] += X
        states.append(tuple(S))
    return states, opens, Xs


def check_real(M, h, B, log):
    D = M * h
    log(f"--- real tree M={M} h={h} B={B} D={D}  (B^2={B*B} vs depth D={D}; RS bound 1-D/B^2 = {Fraction(B*B-D, B*B)})")
    V = words(M, D)
    Vplus = words(M, D + 1)
    log(f"    n = |V| = {len(V)} unit vectors")
    # (L1) pointwise bound at every w in V+, every sign pattern along the path
    worst = 0
    for w in Vplus:
        for signs in product((1, -1), repeat=len(w)):
            states, _, _ = path_states(w, signs, M, B)
            m = max(abs(c) for c in states[-1])
            worst = max(worst, m)
    assert worst <= B
    log(f"    (L1) max over V+ and all patterns of |S_i(w)| = {worst} <= B = {B}: ok")
    # (L2) unit norm
    if B * B > M:
        for w in V:
            found = False
            for signs in product((1, -1), repeat=len(w)):
                S = [0] * M
                for t in range(len(w)):
                    op = sum(s * s for s in S) < B * B
                    S[w[t]] += signs[t] if op else 0
                if sum(s * s for s in S) < B * B:
                    found = True
                    break
            assert found
        log("    (L2) every x_w takes the value 1 somewhere (gate open for some pattern): ok")
    # (L3) energy identity and Markov bound, exactly
    Popen = {}
    ES2 = {}
    for w in Vplus:
        cnt_open = 0
        tot_s2 = 0
        N = 2 ** len(w)
        for signs in product((1, -1), repeat=len(w)):
            S = [0] * M
            for t in range(len(w)):
                op = sum(s * s for s in S) < B * B
                S[w[t]] += signs[t] if op else 0
            s2 = sum(s * s for s in S)
            tot_s2 += s2
            if s2 < B * B:
                cnt_open += 1
        Popen[w] = Fraction(cnt_open, N)
        ES2[w] = Fraction(tot_s2, N)
    minratio = None
    for w in Vplus:
        rhs = sum((Popen[w[:t]] for t in range(len(w))), Fraction(0))
        assert ES2[w] == rhs, (w, ES2[w], rhs)
        assert ES2[w] <= len(w)
        assert Popen[w] >= 1 - Fraction(len(w), B * B)
    minP = min(Popen[w] for w in V)
    log(f"    (L3) E|S(w)|^2 = sum_(v<w) P(open_v) <= |w| and P(open_w) >= 1-|w|/B^2 for all w in V+: ok;"
        f" min_(w in V) P(open_w) = {minP} >= 1-D/B^2 = {1 - Fraction(D, B*B)}")
    # (L4) colouring lemma for all colourings (all colour sequences along the followed path)
    ncol = 0
    for c in product(range(M), repeat=D + 1):
        counts = [0] * M
        T = None
        for t in range(D + 1):
            counts[c[t]] += 1
            if counts[c[t]] == h + 1:
                T = t
                i = c[t]
                break
        assert T is not None
        L = [t for t in range(T + 1) if c[t] == i]
        assert len(L) == h + 1
        w_final = tuple(c[:T + 1])  # the word w_{T+1}
        for signs in product((1, -1), repeat=T + 1):
            states, opens, Xs = path_states(w_final, signs, M, B)
            lhs = states[-1][i]
            assert lhs == sum(Xs[t] for t in L)
            assert abs(lhs) <= B
        ncol += 1
    log(f"    (L4) for all {ncol} colour sequences (hence all colourings of V): a monochromatic L of size h+1={h+1}"
        f" with |sum_L X_w| <= B={B} pointwise: ok; flat ratio B/(h+1) = {Fraction(B, h+1)}")
    return V, Popen


def all_points_table(M, h, B, V):
    """X_w(omega) for every omega in {+-1}^V (only for small n)."""
    idx = {w: k for k, w in enumerate(V)}
    n = len(V)
    table = []
    for omega in product((1, -1), repeat=n):
        S = {(): (0,) * M}
        row = [0] * n
        for w in V:  # V is listed by increasing length, so parents come first
            s = S[w]
            op = sum(a * a for a in s) < B * B
            X = omega[idx[w]] if op else 0
            row[idx[w]] = X
            for j in range(M):
                t = list(s)
                t[j] += X
                S[w + (j,)] = tuple(t)
        table.append(row)
    return table


def exact_RS(M, h, B, V, Popen, lambdas, log):
    D = M * h
    table = all_points_table(M, h, B, V)
    n = len(V)
    for lam in lambdas:
        tot = 0
        for r in product((1, -1), repeat=n):
            c = [lam[k] * r[k] for k in range(n)]
            best = max(abs(sum(c[k] * row[k] for k in range(n))) for row in table)
            tot += best
        val = Fraction(tot, 2 ** n)
        l1 = sum(abs(a) for a in lam)
        bound = (1 - Fraction(D, B * B)) * l1
        mid = sum((abs(lam[k]) * Popen[V[k]] for k in range(n)), Fraction(0))
        assert val >= mid >= bound
        log(f"    (RS) l={lam} (|l|_1 = {l1}): E_r||sum l_w r_w x_w||_inf = {val}"
            f" >= sum|l_w|P(open_w) = {mid} >= (1-D/B^2)|l|_1 = {bound}: ok")


def check_complex(M, h, B, log):
    """K = 4: eps in {1, i, -1, -i}, stored as Gaussian integers (a, b)."""
    D = M * h
    units = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    log(f"--- complex tree (K=4) M={M} h={h} B={B} D={D}")
    Vplus = words(M, D + 1)
    worst = 0
    for w in Vplus:
        for signs in product(range(4), repeat=len(w)):
            S = [(0, 0)] * M
            for t in range(len(w)):
                op = sum(a * a + b * b for (a, b) in S) < B * B
                if op:
                    u = units[signs[t]]
                    a, b = S[w[t]]
                    S[w[t]] = (a + u[0], b + u[1])
            m = max(a * a + b * b for (a, b) in S)
            worst = max(worst, m)
    assert worst < (B + 1) ** 2
    log(f"    (L1c) max |S_i(w)|^2 over V+ and all patterns = {worst} < (B+1)^2 = {(B+1)**2}: ok")
    # energy identity under the uniform law on mu_4 (mean zero factors)
    for w in Vplus:
        N = 4 ** len(w)
        tot = 0
        popen_prefix = [0] * (len(w) + 1)
        for signs in product(range(4), repeat=len(w)):
            S = [(0, 0)] * M
            for t in range(len(w)):
                op = sum(a * a + b * b for (a, b) in S) < B * B
                if op:
                    popen_prefix[t] += 1
                    u = units[signs[t]]
                    a, b = S[w[t]]
                    S[w[t]] = (a + u[0], b + u[1])
            tot += sum(a * a + b * b for (a, b) in S)
        assert Fraction(tot, N) == sum((Fraction(popen_prefix[t], N) for t in range(len(w))), Fraction(0))
        assert Fraction(tot, N) <= len(w)
    log("    (L3c) E|S(w)|^2 = sum_(v<w) P(open_v) <= |w| under the uniform law on mu_4: ok")
    # colouring lemma
    ncol = 0
    for c in product(range(M), repeat=D + 1):
        counts = [0] * M
        for t in range(D + 1):
            counts[c[t]] += 1
            if counts[c[t]] == h + 1:
                T, i = t, c[t]
                break
        L = [t for t in range(T + 1) if c[t] == i]
        for signs in product(range(4), repeat=T + 1):
            S = [(0, 0)] * M
            sumL = (0, 0)
            for t in range(T + 1):
                op = sum(a * a + b * b for (a, b) in S) < B * B
                X = units[signs[t]] if op else (0, 0)
                if t in L:
                    sumL = (sumL[0] + X[0], sumL[1] + X[1])
                a, b = S[c[t]]
                S[c[t]] = (a + X[0], b + X[1])
            assert S[i] == sumL
            assert sumL[0] ** 2 + sumL[1] ** 2 < (B + 1) ** 2
        ncol += 1
    log(f"    (L4c) all {ncol} colour sequences: monochromatic L of size h+1 with |sum_L X_w| < B+1: ok")


def parameters(gamma, M, beta, log):
    """The explicit choice of Section 5 (real case): s = ceil(1/(1-gamma)), h >= max(2, 4sM/beta^2, 2/beta),
    B = ceil(sqrt(sMh)). Checks B^2 >= sMh, B^2 > M and B < beta(h+1) exactly."""
    gamma = Fraction(gamma)
    beta = Fraction(beta)
    s = int(-((-1 / (1 - gamma)) // 1))  # ceil(1/(1-gamma))
    hmin = max(Fraction(2), 4 * s * M / beta ** 2, 2 / beta)
    h = int(-((-hmin) // 1))  # ceil(hmin)
    B = 1
    while B * B < s * M * h:
        B += 1
    assert B * B >= s * M * h and B * B > M and B < beta * (h + 1)
    assert 1 - Fraction(M * h, B * B) >= gamma
    D = M * h
    nbits = D + 1  # n = (M^(D+1)-1)/(M-1) for M >= 2, = D+1 for M = 1
    log(f"    gamma={gamma}, M={M}, beta={beta}: s={s}, h={h}, B={B}, depth D={D};"
        f" RS constant >= 1-D/B^2 = {1 - Fraction(D, B*B)} >= gamma; bad flat sum B={B} < beta(h+1) = {beta*(h+1)};"
        f" number of vectors n = sum_(d<=D) M^d (= {M}^{D+1}-1 over {M-1} when M>=2)")


def main():
    lines = []

    def log(s):
        print(s)
        lines.append(s)

    log("verify_tree.py: exact checks for CONSTRUCTOR2.md (integers and fractions only)")
    # small real instances
    V, Popen = check_real(2, 1, 2, log)
    exact_RS(2, 1, 2, V, Popen, [[1] * 7, [3, -1, 2, 0, -5, 1, 1], [1, 2, 3, 4, 5, 6, 7], [0, 0, 0, 1, -1, 1, -1]], log)
    V, Popen = check_real(1, 6, 3, log)
    random.seed(1)
    lams = [[1] * 7] + [[random.randint(-4, 4) for _ in range(7)] for _ in range(3)]
    exact_RS(1, 6, 3, V, Popen, lams, log)
    check_real(2, 2, 3, log)
    check_real(3, 2, 3, log)
    check_real(2, 3, 3, log)
    check_complex(2, 1, 2, log)
    check_complex(2, 2, 3, log)
    log("--- explicit parameters (real case, Section 5)")
    for (g, M, b) in [("1/2", 2, "1/4"), ("9/10", 2, "1/2"), ("99/100", 5, "1/10")]:
        parameters(g, M, b, log)
    log("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
