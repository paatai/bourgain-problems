"""Toy model for Proposition 25 (b), (e) and the formula for K^(D) with X_D, v02, p = 2.

Variables: one opened mode (theta, y), two old modes q1, q2 (shell modes), two new modes q3, q4.
K_old = Z_4 (function of the actions, size 1) + eta * (random terms of degree 3, 4, 5)
        + degree 6: main terms of (c2), (c3) in v_x, x in B_m, + random terms with theta or |l|=2
K_new = (lam/3) sum_{x in B_{m+1}} |u_x|^6 + g_4-term is not needed (degree 8).
The normal form is made exactly as in the paper: D = 3, ..., 6, Lie series truncated at degree 6
(a bracket with chi_D raises the degree by D-2 >= 1, so the truncation is exact).

Checked: (1) K^fin has no term of degree <= 5 with q3, q4;
         (2) in degree 6 the terms with q3 or q4 are exactly the resonant ones of K_new;
         (3) C_{n n0} = lam (3 - 2 delta) T^(2) + O(eta) for n = y and n = q1..q4, n0 = q1..q4;
         (4) if Z_4 is replaced by a non-resonant term of size 1, then (3) is wrong (so (c1) is needed).
"""
import itertools
import numpy as np
from collections import defaultdict

rng = np.random.default_rng(11)
P = 2
DMAX = 2 * P + 2
lam = 1.0
NQ = 4
OLD = (0, 1)
Om = np.array([0.8312, -0.5177, 1.4142, 0.2718])
om = 0.6180


def deg(m):
    return 2 * m[1] + sum(m[2]) + sum(m[3])


def add(R, m, c):
    if c != 0:
        R[m] += c


def bracket(F, G):
    R = defaultdict(complex)
    for (k1, l1, i1, j1), c1 in F.items():
        for (k2, l2, i2, j2), c2 in G.items():
            if deg((k1, l1, i1, j1)) + deg((k2, l2, i2, j2)) - 2 > DMAX:
                continue
            c = c1 * c2
            i = tuple(a + b for a, b in zip(i1, i2))
            j = tuple(a + b for a, b in zip(j1, j2))
            t = 1j * k1 * l2 - 1j * k2 * l1      # F_theta G_y - F_y G_theta
            if t != 0:
                add(R, (k1 + k2, l1 + l2 - 1, i, j), c * t)
            for a in range(NQ):
                t = i1[a] * j2[a] - j1[a] * i2[a]  # F_z G_zbar - F_zbar G_z
                if t:
                    ii, jj = list(i), list(j)
                    ii[a] -= 1
                    jj[a] -= 1
                    add(R, (k1 + k2, l1 + l2, tuple(ii), tuple(jj)), -1j * c * t)
    return R


def plus(A, B, s=1.0):
    R = defaultdict(complex, A)
    for m, c in B.items():
        R[m] += s * c
    return defaultdict(complex, {m: c for m, c in R.items() if abs(c) > 1e-300})


E = defaultdict(complex)
zero = (0,) * NQ
unit = [tuple(1 if a == b else 0 for b in range(NQ)) for a in range(NQ)]
E[(0, 1, zero, zero)] = om
for a in range(NQ):
    E[(0, 0, unit[a], unit[a])] = Om[a]


def compose(H, chi):
    out = defaultdict(complex, H)
    term = H
    f = 1.0
    for n in range(1, 12):
        term = bracket(term, chi)
        f /= n
        if not term:
            break
        out = plus(out, term, f)
    return out


def power_sum(rows, pw, coeff):
    """coeff * sum_x |sum_n a_n(x) q_n|^(2 pw)"""
    from math import factorial
    R = defaultdict(complex)
    idx = [i for i in itertools.product(range(pw + 1), repeat=NQ) if sum(i) == pw]
    for a in rows:
        mon = {}
        for i in idx:
            m = factorial(pw)
            v = 1.0
            for t, x in zip(i, a):
                m //= factorial(t)
                v *= x ** t
            mon[i] = m * v
        for i, c in mon.items():
            for j, d in mon.items():
                if c * d != 0:
                    R[(0, 0, i, j)] += coeff * c * d
    return R


def shift_y(F):
    return defaultdict(complex, {(k, l + 1, i, j): c for (k, l, i, j), c in F.items()})


# orthogonal-like data: B_m has 2 sites, B_{m+1} has 3 sites
psi = rng.normal(size=(5, NQ))
psi[:2, 2:] = 0.0                      # new modes vanish on B_m
psi /= np.sqrt((psi ** 2).sum(axis=0))
psiold = np.zeros(5)
psiold[:2] = [0.6, 0.55]               # the opened mode on B_m


def Tp(n, n0):
    a = psiold if n == "y" else psi[:, n]
    return float(np.sum(a ** 2 * psi[:, n0] ** (2 * P)))


def random_terms(D, kmax, eta, lmin=0, lmax=9, only_nonres=False, need_k=False):
    R = defaultdict(complex)
    for l in range(D // 2 + 1):
        if not (lmin <= l <= lmax):
            continue
        for ij in itertools.product(range(D - 2 * l + 1), repeat=4):
            if sum(ij) != D - 2 * l:
                continue
            i = (ij[0], ij[1], 0, 0)
            j = (ij[2], ij[3], 0, 0)
            # gauge invariance: H invariant under theta -> theta + a, z -> e^{-ia} z:  k = |i| - |j|
            k = sum(i) - sum(j)
            if abs(k) > kmax:
                continue
            if only_nonres and k == 0 and i == j:
                continue
            if need_k and k == 0:
                continue
            c = eta * (rng.normal() + 1j * rng.normal())
            R[(k, l, i, j)] += c
            R[(-k, l, j, i)] += np.conj(c)
    return R


def run(eta, nonres4=0.0, seed=5):
    global rng
    rng = np.random.default_rng(seed)
    K = defaultdict(complex)
    # Z_4: function of the actions with |l| <= 1
    for (l, i), c in {(1, (1, 0)): 0.7, (1, (0, 1)): -0.4, (0, (2, 0)): 0.3, (0, (1, 1)): 0.9, (0, (0, 2)): -0.6}.items():
        ii = i + (0, 0)
        K[(0, l, ii, ii)] += c
    for D in (3, 4, 5):
        K = plus(K, random_terms(D, 5, eta))
    K = plus(K, random_terms(4, 5, nonres4, lmax=1, only_nonres=True))
    # |l| >= 2 terms are not small
    K = plus(K, random_terms(4, 5, 1.0, lmin=2))
    K = plus(K, random_terms(5, 5, 1.0, lmin=2))
    # degree 6
    main2 = shift_y(power_sum([psi[x] * psiold[x] ** (1 / P) for x in range(2)], P, lam * (P + 1)))
    K = plus(K, main2)
    K = plus(K, power_sum([psi[x] for x in range(2)], P + 1, lam / (P + 1)))
    K = plus(K, random_terms(6, 5, 1.0, need_k=True))
    K = plus(K, random_terms(6, 5, 1.0, lmin=2))
    Knew = power_sum([psi[x] for x in range(2, 5)], P + 1, lam / (P + 1))
    K = plus(K, Knew)
    H = plus(E, K)
    for D in range(3, DMAX + 1):
        KD = {m: c for m, c in H.items() if deg(m) == D and m[1] <= 1 and not (m[0] == 0 and m[2] == m[3])}
        chi = defaultdict(complex)
        for (k, l, i, j), c in KD.items():
            div = 1j * (-k * om + np.dot(np.array(i) - np.array(j), Om))
            chi[(k, l, i, j)] = -c / div
        res = plus(bracket(E, chi), KD)
        assert max([abs(c) for c in res.values()] + [0]) < 1e-9
        H = compose(H, chi)
    H = {m: c for m, c in H.items() if abs(c) > 1e-11}
    # quadratic part unchanged
    assert all(abs(H.get(m, 0) - E[m]) < 1e-12 for m in E)
    low_new = max([abs(c) for m, c in H.items() if 3 <= deg(m) <= 2 * P + 1 and (m[2][2] + m[2][3] + m[3][2] + m[3][3])] + [0])
    nonres = max([abs(c) for m, c in H.items() if 3 <= deg(m) <= DMAX and m[1] <= 1 and not (m[0] == 0 and m[2] == m[3])] + [0])
    diff = 0
    for m in set(H) | set(Knew):
        if deg(m) == DMAX and (m[2][2] + m[2][3] + m[3][2] + m[3][3]):
            target = Knew.get(m, 0) if m[2] == m[3] else 0
            diff = max(diff, abs(H.get(m, 0) - target))
    err = 0
    for n0 in range(NQ):
        e = tuple(P if a == n0 else 0 for a in range(NQ))
        c = H.get((0, 1, e, e), 0)
        err = max(err, abs(c - lam * (P + 1) * Tp("y", n0)))
        for n in range(NQ):
            e = [P if a == n0 else 0 for a in range(NQ)]
            e[n] += 1
            c = H.get((0, 0, tuple(e), tuple(e)), 0) * e[n]
            err = max(err, abs(c - lam * (P + 1 - (P if n == n0 else 0)) * Tp(n, n0)))
    return low_new, nonres, diff, err


for eta in (1e-3, 1e-4, 1e-5):
    a = run(eta)
    print(f"eta={eta:.0e}: new variables in degree<=5: {a[0]:.1e}; non-resonant rest: {a[1]:.1e}; "
          f"degree 6 with new variables against K_new: {a[2]:.1e}; max |C - formula| = {a[3]:.3e}")
a = run(1e-5, nonres4=1.0)
print("with a non-resonant term of degree 4 of size 1:  max |C - formula| =", round(a[3], 3))
