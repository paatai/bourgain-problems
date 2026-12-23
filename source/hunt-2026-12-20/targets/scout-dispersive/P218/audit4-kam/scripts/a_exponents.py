#!/usr/bin/env python3
"""Exact check (rational arithmetic) of every inequality between powers of eps_nu in
CONSTRUCTOR4-frozen-1350.md, Sections 3-6, with iota = 1/1000.  Written independently of the author's
code/check4_exponents.py (not read before this script was finished).

Convention: a claim "K * eps^a <= eps^b" with K a slow factor or a constant needs a > b (STRICT).
A claim without any constant needs a >= b (WEAK).  eps = eps_nu unless stated.
We do not use the rounded values (3.1) of the text but check them first with the true exponents.
"""
from fractions import Fraction as F
import sys

iota = F(1, 1000)
bad = []
rows = []


def strict(name, a, b, note=""):
    ok = a > b
    rows.append((name, a - b, ok, "strict", note))
    if not ok:
        bad.append(name)


def weak(name, a, b, note=""):
    ok = a >= b
    rows.append((name, a - b, ok, "weak", note))
    if not ok:
        bad.append(name)


def run(p):
    J = 999
    M = (J + 1) * p + 1
    assert M - 1 == p / iota
    kap_over_4a = F(M - 1)                      # kappa = 4a(M-1)
    # e^{-kappa L} = eps^{12/5}  =>  e^{-4aL} = eps^{(12/5)/(M-1)}
    L_exp = F(12, 5)
    assert L_exp == 2 * F(6, 5)                 # e^{-kappa L_nu} = eps_{nu+1}^2
    W = L_exp / kap_over_4a                     # w_n^2 >= eps^W, n in A'_nu
    d2 = F(2, 2 * M - 1)                        # delta^2 = eps_0^{d2} >= eps_nu^{d2}
    E = 2 * W + d2                              # eta_s >= eps^E,  |x_s| <= 2L
    EF = d2                                     # case (F)
    weak("(3.1) w_n^2 >= eps^{3 iota}", 3 * iota, W)
    weak("(3.1) delta^2 >= eps_0^{iota/p}", iota / p, d2)
    weak("(3.1) eta_s >= eps^{6 iota/p}", 6 * iota / p, E)
    weak("(3.1) case F: eta_s >= eps^{6 iota/p}", 6 * iota / p, EF)
    weak("(3.1) rho*eta_s >= eps^{15 iota}", 15 * iota, 9 * iota + 6 * iota / p)
    # from now on the rounded exponents of the text
    w2, eta, reta = 3 * iota, 6 * iota / p, 15 * iota
    r, al, rho = F(3, 8), 8 * iota, 9 * iota
    nxt = F(6, 5)
    # Start
    strict("Start: C r_0^4 <= eps_0/2", 4 * r, 1)
    strict("Start: C delta^{2M} <= eps_0/2 (in powers of delta)", F(2 * M), F(2 * M - 1))
    # Step 1
    weak("St1: |dg/dy| <= 2 eps^{1-15i}", 1 - reta, 1 - 15 * iota)
    weak("St1: |Qh_nm| <= eps^{1/4-3i}", 1 - 2 * r - w2, F(1, 4) - 3 * iota)
    strict("St1: ||Qh||_HS <= eps^{1/4-4i}", F(1, 4) - 3 * iota, F(1, 4) - 4 * iota)
    strict("St1: ||dQh/dy|| <= eps^{1/4-19i}", F(1, 4) - 3 * iota - reta, F(1, 4) - 19 * iota)
    strict("(4.2) dg", 1 - 15 * iota - rho, 1 - 25 * iota)
    strict("(4.2) Qh", F(1, 4) - 4 * iota - rho, F(1, 4) - 14 * iota)
    strict("St1: rho_nu <= rho_{nu'}/8", rho * nxt, rho)
    strict("(4.3) sums converge", F(1, 4) - 19 * iota, 0)
    # Step 2
    strict("St2: (K+2)C_1 rho <= al/2", rho, al)
    # Step 3
    strict("St3: |F0| <= eps^{1-9i}", 1 - al, 1 - 9 * iota)
    strict("St3: l2 norm of p_k", 1 - w2 / 2 - r, 1 - 2 * iota - r)
    strict("St3: |F1| <= c eps^{1-10i}", 1 - al - w2 / 2, 1 - 10 * iota)
    strict("St3: added term in P'", 2 * r - al, 0)
    weak("St3: |F2| <= c' eps^{1-11i}", 1 - w2 - 2 * r - al + 2 * r, 1 - 11 * iota)
    strict("(4.8)", 1 - 11 * iota, 1 - 12 * iota)
    # Step 4
    strict("St4: dF/dth <= eps^{1-13i}", 1 - 12 * iota, 1 - 13 * iota)
    weak("St4: dF/dy <= 8 eps^{1-27i}", 1 - 12 * iota - reta, 1 - 27 * iota)
    strict("St4: y stays in D3", 1 - 13 * iota, 15 * iota)
    strict("St4: th stays in D3", 1 - 27 * iota, 0)
    strict("St4: z stays in D3", 1 - 12 * iota, 2 * r + w2)
    strict("(4.9) I_n, n normal", 1 - 12 * iota, 1 - 14 * iota)
    strict("(4.9) I_s = y_s", 1 - 13 * iota, 1 - 14 * iota)
    star = min(1 - 13 * iota - 6 * iota, 1 - 27 * iota, 1 - 12 * iota - r - w2)
    weak("St4: * norm exponent 5/8-15i", star, F(5, 8) - 15 * iota)
    strict("St4: 8 eps^{5/8-15i} <= eps^{3/5}", F(5, 8) - 15 * iota, F(3, 5))
    strict("St4: rho_nu >= r_nu", r, rho)
    strict("(4.10)", F(3, 5) - r, F(1, 5))
    strict("St4: rho_{nu+1} <= rho_nu/4", rho * nxt, rho)
    strict("St4: r_{nu+1} <= r_nu/4", r * nxt, r)
    # Step 5
    weak("St5: P^{>=3} exponent 1+9/40", 3 * (r * nxt - r) + 1, 1 + F(9, 40))
    strict("St5: P^{>=3} <= eps_{nu+1}/16", 1 + F(9, 40), nxt)
    strict("St5: Fourier tail", F(2), nxt)
    strict("St5: Er <= eps^{3/2}", 2 * r + 1 - 13 * iota, F(3, 2))
    strict("St5: Er <= eps_{nu+1}/16", F(3, 2), nxt)
    strict("St5: G_t <= eps^{1-i}", F(1), 1 - iota)
    br1 = -15 * iota + 1 - iota + 1 - 12 * iota
    br2 = -2 * r - 3 * iota + 1 - iota + 1 - 12 * iota
    strict("St5: {G,F}, y-th part", br1, F(5, 4) - 17 * iota)
    strict("St5: {G,F}, z part", br2, F(5, 4) - 17 * iota)
    strict("St5: {G,F} <= eps_{nu+1}/16", F(5, 4) - 17 * iota, nxt)
    # Step 6
    strict("St6(a), exponent of eps_{nu+1}", F(2), 1)
    weak("St6(b): first factor", F(12, 5) * F(5, 24) * (1 - 14 * iota), nxt * F(5, 12) * (1 - 14 * iota))
    strict("St6(b): normal new modes, power of eps_{nu+1}", F(5, 12) * (1 - 14 * iota) + 2 * r, F(11, 10))
    strict("St6(b): >1", F(11, 10), 1)
    strict("St6(b): new modes of S", F(2), 1)
    strict("St6(c): C r^4 <= eps_{nu+1}/8", 4 * r, 1)
    # Lemma 8
    strict("L8: old g, Qh parts", F(1, 4) - 14 * iota, F(1, 4) - 15 * iota)
    strict("L8: against the twist eta^p", F(1, 4) - 15 * iota, 6 * iota)
    strict("L8: Prob(Zone) <= eps^i", al - 6 * iota, iota)
    weak("L8: eps_0^iota <= delta^{2p}", F(2 * M - 1) * iota, F(2 * p))
    # Section 6
    strict("S6: segment in D_nu (rho)", F(3, 5), rho)
    strict("S6: segment in D_nu (r)", F(3, 5), r)
    strict("S6: frequencies, g part", 1 - 15 * iota, 1 - 16 * iota)
    strict("S6: frequencies, new modes (mu/4 >= 2kap)", 2 * F(12, 5), 1 - 16 * iota)
    strict("S6: |k.om| > 0", 1 - 16 * iota, al)
    strict("S6: X_P, th", 1 - 15 * iota, F(3, 5))
    strict("S6: X_P, y", 1 - 6 * iota, F(3, 5))
    strict("S6: X_P, z", 1 - r - 3 * iota, F(3, 5))
    weak("S6: eps_0^{3/5} <= delta^{2p+1}", F(2 * M - 1) * F(3, 5), F(2 * p + 1))
    # Section 2 constants
    r_plus = (J + 1) ** 2 * p + 1
    a = F(1, 32 * r_plus)                       # in units of mu
    kap = 4 * a * (M - 1)
    weak("S2: kap <= mu/8", F(1, 8), kap)
    weak("S2: kap <= 4 a r_+", 4 * a * r_plus, kap)
    weak("S2: 2a <= mu/(16 r_+)", F(1, 16 * r_plus), 2 * a)
    strict("S2: (2.1) decay left", F(1, 4 * r_plus), 2 * a)
    strict("S2: (2.2) decay left", F(1, 8 * r_plus), 2 * a)
    strict("L5: decay left", F(1, 4 * r_plus), 4 * a)
    weak("S2: indices <= (J+1)^2", F((J + 1) ** 2), F(J + (J + 1) * J))
    strict("L6: 4a < mu/16", F(1, 16), 4 * a)
    strict("L6: 4a(p-1) < mu/16", F(1, 16), 4 * a * (p - 1))
    weak("St6(b): mu/4 >= kap", F(1, 4), kap)
    weak("S6: mu/4 >= 2 kap", F(1, 4), 2 * kap)
    # twist constants
    fact = 1
    for q in range(2, p + 2):
        fact *= q
    th = F(1, 200 * 3 ** p * fact)
    weak("L6: (1-th)^{p+1} >= 0.99", (1 - th) ** (p + 1), F(99, 100))
    weak("L6: 2*3^{p-1}+1 <= 3^p", F(3 ** p), F(2 * 3 ** (p - 1) + 1))
    weak("L6: sum of mixed derivatives 1/200+1/100 <= 1/32", F(1, 32), F(1, 200) + F(1, 100))
    weak("L6: diagonal 0.99-0.01 >= 1/2", F(99, 100) - F(1, 100), F(1, 2))
    weak("(2.9): 1/2-1/32-2/32 >= 1/4", F(1, 2) - F(3, 32), F(1, 4))


for p in list(range(1, 41)) + [100, 1000]:
    n0 = len(bad)
    rows.clear()
    run(p)
    if p in (1, 2, 3):
        print(f"--- p = {p}: {len(rows)} inequalities; margin (left exponent minus right exponent)")
        for name, m, ok, kind, note in rows:
            print(f"  {'OK ' if ok else 'BAD'} {kind:6s} {float(m):+.6f}  {name}")
    if len(bad) > n0:
        print("p =", p, "FAILED:", bad[n0:])
print("p tested: 1..40, 100, 1000;  failures:", bad)

# loss of domain, in units of (rho_nu, sig_nu, r_nu)
D = [(F(8 - j, 8), F(j), F(8 - j, 8)) for j in range(5)]
print("D^(j) =", [(str(x), str(y), str(z)) for x, y, z in D])
assert all(D[j][0] - D[j + 1][0] == F(1, 8) for j in range(4))
# D' : rho_{nu+1} <= rho/4, vs-5sig, r_{nu+1} <= r/4; ball of radius min(rho/4, sig, r/4) must be in D^(4)
assert F(1, 4) + F(1, 4) <= D[4][0] and F(5) - 1 >= D[4][1] and F(1, 4) + F(1, 4) <= D[4][2]
# (4.2): start in rho/8, disc of radius < 3rho/8, inside U(O; rho/2); Schwarz only for m < rho/4 < 3 rho/8
assert F(1, 8) + F(3, 8) <= F(1, 2) and F(1, 4) < F(3, 8)
# constant in Schwarz: 2/(3/8) <= 8
assert 2 / F(3, 8) <= 8
# vs_nu > 1/2: sum 5 sig = (1/4) zeta(2)
import math
print("sum of 5 sig_nu =", 0.25 * math.pi ** 2 / 6, "(must be < 1/2)")
sys.exit(1 if bad else 0)
