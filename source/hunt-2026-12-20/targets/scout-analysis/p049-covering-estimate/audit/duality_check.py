"""P049 audit: direct test of Lemma 2 (dual form of the weak type inequality) on small families.

For a finite family F put  T f = sup_{beta in F} chi_beta * int f g_beta.  Its weak type (1,1) constant is
      K* = max over subfamilies P of  m(union P) * lambda(P),   lambda(P) = max_{f >= 0, int f <= 1} min_{beta in P} int f g_beta
(all 2^N - 1 subfamilies are enumerated, lambda(P) is a linear program).  Lemma 1 says K* <= e^3 W.  The proof of Lemma 2 uses only K*,
and gives: for all V, E_beta there is theta in [0,1]^F with sum theta m(E) >= m(V)/2 and sum theta m(E) g <= 2 K*.
So the LP value K_LP must satisfy K_LP <= 2 K*.  Checked for squares in the plane (exact areas) and for abstract systems, with
V = union F and also with random parts V of the union, and several orders of disjointification.
"""
import itertools

import numpy as np
from scipy.optimize import linprog


def lam(g):
    """g: (|P|, atoms).  max_f min_beta <f, g_beta> over probability vectors f"""
    p, a = g.shape
    A = np.hstack([-g, np.ones((p, 1))])
    r = linprog(np.r_[np.zeros(a), -1.0], A_ub=A, b_ub=np.zeros(p), A_eq=np.r_[np.ones(a), 0.0][None, :], b_eq=[1.0],
                bounds=[(0, None)] * a + [(None, None)], method="highs")
    assert r.status == 0
    return -r.fun


def klp(mE, g):
    N, a = g.shape
    A = np.vstack([np.hstack([(g * mE[:, None]).T, -np.ones((a, 1))]), np.r_[-mE / mE.sum(), 0.0][None, :]])
    r = linprog(np.r_[np.zeros(N), 1.0], A_ub=A, b_ub=np.r_[np.zeros(a), -0.5], bounds=[(0, 1)] * N + [(0, None)], method="highs")
    assert r.status == 0
    return r.fun


def test(mu, inb, g, rng):
    """mu: cell measures; inb: (N, cells) membership in beta; g: (N, atoms) values of g_beta"""
    N = len(inb)
    g = np.unique(g.T, axis=0).T
    Ks = 0.0
    for k in range(1, N + 1):
        for P in itertools.combinations(range(N), k):
            Ks = max(Ks, mu[inb[list(P)].any(0)].sum() * lam(g[list(P)]))
    best = 0.0
    for t in range(12):
        V = inb.any(0) & ((rng.random(len(mu)) < [1.0, 0.7, 0.4, 0.15][t % 4]))
        if mu[V].sum() == 0:
            continue
        mE = np.zeros(N)
        rest = V.copy()
        for i in rng.permutation(N):
            mE[i] = mu[inb[i] & rest].sum()
            rest &= ~inb[i]
        assert not rest.any()
        K = klp(mE, g)
        best = max(best, K)
        assert K <= 2 * Ks * (1 + 1e-7), "LEMMA 2 VIOLATED"
    return Ks, best


def squares(N, rng, mode):
    """n = 2, balls = squares with integer data; beta** * etc. as in the claim: g_beta = chi_{beta***}/m(beta*)"""
    n = 2
    r = {"equal": np.full(N, 4), "mixed": rng.integers(2, 12, N), "bands": 2 ** rng.integers(1, 7, N)}[mode]
    spread = {"equal": 14, "mixed": 20, "bands": 90}[mode]
    c = rng.integers(0, spread, (N, 2))

    def cells(fac):
        e = [np.unique(np.concatenate([c[:, d] - fac * r, c[:, d] + fac * r])) for d in range(2)]
        ins = [((c[:, d] - fac * r)[:, None] <= e[d][None, :-1]) & (e[d][None, 1:] <= (c[:, d] + fac * r)[:, None]) for d in range(2)]
        m = np.outer(np.diff(e[0]), np.diff(e[1])).ravel().astype(float)
        return m, (ins[0][:, :, None] & ins[1][:, None, :]).reshape(N, -1)

    mu, inb = cells(1)
    keep = inb.any(0)
    _, G = cells(n + 2)
    G = G[:, G.any(0)]
    return mu[keep], inb[:, keep], G / ((2 * n * r) ** 2)[:, None]


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    worst = 0
    print("family                      runs   max K_LP/(2K*)   range of K*")
    for name, gen in (
        ("squares, equal radii", lambda: squares(7, rng, "equal")),
        ("squares, one band", lambda: squares(7, rng, "mixed")),
        ("squares, many bands", lambda: squares(7, rng, "bands")),
        ("abstract, sparse", lambda: (rng.integers(1, 9, 24).astype(float), rng.random((7, 24)) < 0.25, (rng.random((7, 14)) < 0.3) * rng.random((7, 1)))),
        ("abstract, dense", lambda: (rng.integers(1, 9, 24).astype(float), rng.random((7, 24)) < 0.1, (rng.random((7, 14)) < 0.6) * rng.random((7, 1)))),
        ("disjoint sets + hub", lambda: (np.ones(8), np.eye(8, dtype=bool), np.c_[np.r_[np.ones(4), np.zeros(4)], np.eye(8)] * 0.25)),
        ("disjoint sets, one point", lambda: (np.ones(8), np.eye(8, dtype=bool), np.ones((8, 1)))),
    ):
        q, ks = 0.0, []
        runs = 2 if name.startswith("disjoint") else 10
        for _ in range(runs):
            mu, inb, g = gen()
            ok = inb.any(1) & (g > 0).any(1)
            if ok.sum() < 2:
                continue
            a, b = test(mu, inb[ok], g[ok], rng)
            ks.append(a)
            q = max(q, b / (2 * a))
        worst = max(worst, q)
        print(f"{name:26s} {len(ks):4d}   {q:10.4f}       {min(ks):.4f} .. {max(ks):.4f}", flush=True)
    print("largest K_LP/(2 K*) =", round(worst, 4), "(Lemma 2: <= 1)")
    print("ALL ASSERTIONS PASSED")
