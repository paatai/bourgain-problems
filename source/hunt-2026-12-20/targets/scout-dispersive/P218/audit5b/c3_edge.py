"""Audit 5C, test c3: worst case for Lemmas 10-12: S = {0,1} (neighbours) and V_1-V_0 = delta at the EDGE of (9.1).

(9.1) with x = y = 1, j = 0 allows |G(1,1;E)| = 1/|V_1-E| up to |eps|^{-1/4} 3^(4d+4), i.e. delta down to |eps|^{1/4}/3^8 (d = 1).
 (1) constants of Lemma 10, 11(a), 12 at the edge for eps = 1e-10 .. 1e-22: they must stay bounded (the powers of eps are right);
 (2) Lemma 11(a),(c): Jacobian d xi/d V_S at the edge, |det - 1| / |eps|^{3/2};
 (3) Lemma 11(c) is false without goodness: at delta = 0 the Jacobian is singular.
"""
import random

import mpmath as mp

from c1_lemma12 import ball, dist, eigen_data, lemma12

mp.mp.dps = 120
f = lambda t: mp.nstr(t, 3)


def setup(eps, delta, seed=1, N=14):
    random.seed(seed)
    big = ball(1, N)
    V = {p: mp.mpf(random.uniform(-1, 1)) for p in big}
    V[(0,)] = mp.mpf("0.1")
    V[(1,)] = V[(0,)] + delta
    for p in big:
        if p not in ((0,), (1,)):
            while abs(V[p] - V[(0,)]) < 0.1:
                V[p] = mp.mpf(random.uniform(-1, 1))
    return big, V


for e10 in (10, 14, 18, 22):
    eps = mp.mpf(10) ** (-e10)
    delta = eps ** 0.25 / 3 ** 8 * mp.mpf("1.01")
    big, V = setup(eps, delta)
    S = [(0,), (1,)]
    R = lemma12(V, eps, big, S, 6)
    psi0 = eigen_data(V, eps, big, S[0])[1]
    n = len(R["Bp"])
    dS = [min(dist(p, j) for j in S) for p in R["Bp"]]
    c_f = max(abs(psi0[p]) * mp.e ** (7 * dist(p, S[0])) for p in big if p != S[0]) / eps ** 0.75
    c_M = max(abs(R["M"][x, y]) * mp.e ** (3 * dS[x] + 3 * dS[y]) for x in range(n) for y in range(n)) / eps
    # Jacobian by exact formula d xi_i / d V_l = phi_i(j_l)^2
    J = mp.matrix(2, 2)
    for i, j in enumerate(S):
        psi = eigen_data(V, eps, big, j)[1]
        nn = sum(v ** 2 for v in psi.values())
        for l, q in enumerate(S):
            J[i, l] = psi[q] ** 2 / nn
    det = J[0, 0] * J[1, 1] - J[0, 1] * J[1, 0]
    xi = R["xi"]
    c_v = max(abs(xi[i] - V[S[i]]) for i in range(2)) / eps ** 1.5
    print(f"eps=1e-{e10}: delta={f(delta)}  |f_j| const {f(c_f)}  |v_j(E)-E|/eps^1.5 = {f(c_v)}  M/eps const {f(c_M)}  formula for M {f(R['Mdiff'])}  "
          f"|det J - 1|/eps^1.5 = {f(abs(det - 1) / eps ** 1.5)}  U_S/eps^.5 = {f(max(abs(t) for t in R['U_S']) / eps ** 0.5)}", flush=True)
print("bound for the constants from the text: |f_j|: 3^8 e^7 =", f(3 ** 8 * mp.e ** 7), "; |det J-1|: about 3 * 3^16 =", f(3 * mp.mpf(3) ** 16))

eps = mp.mpf("1e-6")
for delta in ("1e-1", "1e-4", "1e-6", "1e-8", "0"):
    d = mp.mpf(delta)
    # two-site block: phi = (cos a, sin a), tan 2a = 2 eps/delta
    a = mp.atan2(2 * eps, d) / 2
    print(f"two resonant sites, eps = 1e-6, delta = {delta}: det d xi/d V = {f(mp.cos(a) ** 4 - mp.sin(a) ** 4)}")
