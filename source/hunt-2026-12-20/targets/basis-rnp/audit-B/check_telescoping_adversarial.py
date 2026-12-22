#!/usr/bin/env python3
"""Lemma 5 (telescoping lemma) of CONSTRUCTOR.md, adversarial check with interlocked norms.

The ambient space is E = U_1+...+U_q+Z with Z = R^{I x q}.  The norm is  ||x|| = max |phi(x)|, phi in a finite list Phi.
Phi is built so that the hypotheses (a), (b), (c) of the lemma hold with constants 2 that are really attained in general,
and so that U and Z are NOT in a direct-sum position (the functionals that norm Z have arbitrary parts on U):

  Phi0 = { (psi_s, s/2) : s in {-1,1}^{I x q} } u { (psi_j, eta_j) : |eta_j| <= 1 },   psi arbitrary;
  Phi  = Phi0 u { (1/2) phi o P_{<=s} o P_U : phi in Phi0, s = 1..q }   (P_U kills Z, P_{<=s} is the partial sum in U).

(b) holds: every phi has |phi(z_i^t)| <= 1, and the sign functionals give ||sum a z|| >= (1/2) sum |a|.
(a), (c) hold: for phi in Phi the functional (1/2) phi o P_{<=s} o P_U is again in Phi, or it is one half of a member of Phi.

The basis constant of (g_i^t) is computed exactly up to rounding: the unit ball of span(g) is a polytope, and the convex function
x -> ||P_m x|| has its maximum at a vertex.  A random hill climbing tries to make the constant large.
The best example is then recomputed in rational arithmetic: hypotheses and quotient ||P_m x|| / ||x||.
Lemma: the constant is <= 22.   One core.
"""
import itertools
import os
import sys
from fractions import Fraction as Fr

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import HalfspaceIntersection


def close_up(Phi0, dims, nz):
    """Phi0: rows on R^{sum dims} x R^{nz}."""
    D = sum(dims)
    rows = [Phi0]
    c = 0
    for d in dims:
        c += d
        R = np.zeros_like(Phi0)
        R[:, :c] = Phi0[:, :c] / 2
        rows.append(R)
    return np.vstack(rows)


def build(par, n, q, dims, signs):
    D = sum(dims)
    nz = n * q
    ns = len(signs)
    psi, extra, u = par
    Phi0 = np.vstack([np.hstack([psi, signs / 2]), extra])
    Phi = close_up(Phi0, dims, nz)
    # vectors u_i^t, scaled to norm 2
    G = np.zeros((nz, D + nz))
    off = np.cumsum([0] + list(dims))
    for t in range(q):
        for i in range(n):
            v = np.zeros(D + nz)
            v[off[t]:off[t + 1]] = u[t][i]
            nv = np.abs(Phi @ v).max()
            if nv > 0:
                v *= 2 / nv
            v[D + t * n + i] += 1
            if t > 0:
                v[D + (t - 1) * n + i] -= 1
            G[t * n + i] = v
    return Phi, G


def basis_constant(Phi, G):
    M = Phi @ G.T                                    # rows: functionals in the coefficients b
    scale = np.abs(M).max(axis=0)
    M1 = M / scale
    H = np.vstack([np.hstack([M1, -np.ones((len(M1), 1))]), np.hstack([-M1, -np.ones((len(M1), 1))])])
    hs = HalfspaceIntersection(H, np.zeros(M1.shape[1]))
    V = hs.intersections
    V = V[np.isfinite(V).all(axis=1)]
    V = V / np.abs(V @ M1.T).max(axis=1, keepdims=True)
    best, arg = 1.0, None
    N = M1.shape[1]
    for m in range(1, N):
        W = V.copy()
        W[:, m:] = 0
        val = np.abs(W @ M1.T).max(axis=1)
        k = int(val.argmax())
        if val[k] > best:
            best, arg = float(val[k]), (m, V[k] / scale)
    return best, arg


def exact_check(par, n, q, dims, signs, arg):
    """Recompute everything in rational arithmetic with rounded data."""
    den = 1000
    rat = lambda a: Fr(int(round(a * den)), den)
    psi, extra, u = par
    D, nz = sum(dims), n * q
    rows = [[rat(x) for x in psi[j]] + [Fr(int(s), 2) for s in signs[j]] for j in range(len(signs))]
    rows += [[rat(x) for x in r] for r in extra]
    assert all(abs(x) <= 1 for r in rows for x in r[D:])
    off = np.cumsum([0] + list(dims))
    full = list(rows)
    for t in range(1, q + 1):
        full += [[(x / 2 if j < off[t] else Fr(0)) for j, x in enumerate(r)] for r in rows]
    # hypotheses (a), (c): (1/2) phi P_{<=s} P_U is a member of the list or one half of a member
    have = {tuple(r) for r in full}
    for r in full:
        for t in range(1, q + 1):
            f = tuple((x / 2 if j < off[t] else Fr(0)) for j, x in enumerate(r))
            assert f in have or tuple(2 * x for x in f) in have
    # hypothesis (b)
    assert all(abs(x) <= 1 for r in full for x in r[D:])
    assert all(any(all(r[D + j] == Fr(int(s[j]), 2) for j in range(nz)) for r in full) for s in signs)
    norm = lambda v: max(abs(sum(a * b for a, b in zip(r, v))) for r in full)
    g = []
    for t in range(q):
        for i in range(n):
            v = [Fr(0)] * (D + nz)
            for k in range(dims[t]):
                v[off[t] + k] = rat(u[t][i][k])
            nv = norm(v)
            if nv:
                v = [2 * x / nv for x in v]
            assert norm(v) <= 2
            v[D + t * n + i] += 1
            if t:
                v[D + (t - 1) * n + i] -= 1
            g.append(v)
    m, b = arg
    b = b / np.abs(b).max()
    b = [Fr(int(round(x * 10 ** 6)), 10 ** 6) for x in b]
    x = [sum(b[j] * g[j][c] for j in range(nz)) for c in range(D + nz)]
    y = [sum(b[j] * g[j][c] for j in range(m)) for c in range(D + nz)]
    return norm(y) / norm(x)


def climb(n, q, dims, nextra, starts, steps, rng):
    nz = n * q
    signs = np.array([(1,) + s for s in itertools.product((1, -1), repeat=nz - 1)], float)
    D = sum(dims)

    def rnd():
        sc = 10 ** rng.uniform(-1, 1)
        psi = rng.uniform(-1, 1, (len(signs), D)) * sc
        ex = np.hstack([rng.uniform(-1, 1, (nextra, D)) * sc, rng.uniform(-1, 1, (nextra, nz))])
        return psi, ex, [rng.uniform(-1, 1, (n, d)) for d in dims]

    top, topdata = 0, None
    for _ in range(starts):
        par = rnd()
        try:
            val, arg = basis_constant(*build(par, n, q, dims, signs))
        except Exception:
            continue
        size = 0.5
        fail = 0
        for _ in range(steps):
            psi, ex, u = par
            mask = rng.random() < 0.5
            f = lambda a: a + size * rng.normal(size=a.shape) * (rng.random(a.shape) < (0.15 if mask else 1.0)) * (1e-9 + np.abs(a).max())
            ex2 = f(ex)
            ex2[:, D:] = np.clip(ex2[:, D:], -1, 1)
            new = (f(psi), ex2, [f(a) for a in u])
            try:
                v2, a2 = basis_constant(*build(new, n, q, dims, signs))
            except Exception:
                continue
            if v2 > val and v2 < 1e6:
                par, val, arg, fail = new, v2, a2, 0
            else:
                fail += 1
                if fail > 40:
                    size, fail = max(size * 0.6, 1e-3), 0
        if val > top:
            top, topdata = val, (par, arg)
    par, arg = topdata
    ex = exact_check(par, n, q, dims, signs, arg)
    print(f"|I|={n} q={q} dim U_t={dims} extra functionals={nextra}: largest constant found {top:.4f};"
          f" exact quotient for the rounded example {float(ex):.4f}", flush=True)
    assert top <= 22 and ex <= 22
    return top


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    k = 1 if quick else 4
    best = 0
    for (n, q, dims, nx, st, sp) in [(1, 2, (1, 1), 2, 6, 400), (1, 3, (1, 1, 1), 2, 6, 400), (2, 1, (2,), 3, 6, 400), (2, 2, (1, 1), 3, 5, 500),
                                     (2, 2, (2, 2), 3, 5, 500), (3, 1, (2,), 3, 4, 400), (1, 4, (1, 1, 1, 1), 3, 4, 400), (3, 2, (2, 2), 3, 1, 150), (2, 3, (1, 1, 1), 3, 1, 150)]:
        best = max(best, climb(n, q, dims, nx, st * k, sp * k, rng) if n * q < 6 else climb(n, q, dims, nx, st, sp, rng))
    print(f"largest value over all runs: {best:.4f} (bound of the lemma: 22)")
