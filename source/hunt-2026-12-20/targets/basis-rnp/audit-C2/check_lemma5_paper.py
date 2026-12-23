#!/usr/bin/env python3
"""Lemma 5 (telescoping lemma) of the paper (paper-frozen-1246.tex), adversarial check with interlocked norms.  Bound: 14.

Same program as check_lemma9_adversarial.py; only the size of the vectors h_i^t (1 = eta instead of 3 eta) and the bound differ.
Notation: D_t = U_t, J = I, N = q.

Ambient space E = D_1+...+D_N+Z, Z = R^{J x N}, eta = 1 (scaling).  ||x|| = max |phi(x)|, phi in a finite list Phi:

  Phi0 = { (psi_s, s/2) : s in {-1,1}^{J x N} } u { (psi_k, chi_k) : |chi_k| <= 1 },   psi arbitrary,
  Phi  = Phi0 u { (1/2) phi o P_{<=s} o P_D : phi in Phi0, s = 1..N }.

Then U_1,...,U_q,Z is 2-monotone, (2.5) holds, and D and Z are not in a direct-sum position with small constants (psi is arbitrary).
g_j^t = v_j^t + zeta_j^t - zeta_j^{t-1}, where v_j^t is an arbitrary vector of D_t with norm <= 1 (vectors may coincide or vanish).
The basis constant is computed from the vertices of the unit ball of span(g).  Random hill climbing makes it large.
The best example of each run is recomputed in rational arithmetic, hypotheses included.   One core.
"""
import itertools
import os
import sys
from fractions import Fraction as Fr

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import HalfspaceIntersection

BOUND = 14
SIZE = 1


def close_up(Phi0, dims):
    rows, c = [Phi0], 0
    for d in dims:
        c += d
        R = np.zeros_like(Phi0)
        R[:, :c] = Phi0[:, :c] / 2
        rows.append(R)
    return np.vstack(rows)


def build(par, J, N, dims, signs, mode):
    D, nz = sum(dims), J * N
    psi, extra, u = par
    Phi = close_up(np.vstack([np.hstack([psi, signs / 2]), extra]), dims)
    G = np.zeros((nz, D + nz))
    off = np.cumsum([0] + list(dims))
    for t in range(N):
        for j in range(J):
            src = 0 if (mode == "coincide" and j == 1) else j
            v = np.zeros(D + nz)
            if not (mode == "zeros" and (j + t) % 3 == 2):
                v[off[t]:off[t + 1]] = u[t][src]
                nv = np.abs(Phi @ v).max()
                if nv > 0:
                    v *= SIZE / nv
            v[D + t * J + j] += 1
            if t:
                v[D + (t - 1) * J + j] -= 1
            G[t * J + j] = v
    return Phi, G


def basis_constant(Phi, G):
    M = Phi @ G.T
    scale = np.abs(M).max(axis=0)
    M1 = M / scale
    one = np.ones((len(M1), 1))
    V = HalfspaceIntersection(np.vstack([np.hstack([M1, -one]), np.hstack([-M1, -one])]), np.zeros(M1.shape[1])).intersections
    V = V[np.isfinite(V).all(axis=1)]
    V = V / np.abs(V @ M1.T).max(axis=1, keepdims=True)
    best, arg = 1.0, (0, V[0] / scale)
    for m in range(1, M1.shape[1]):
        W = V.copy()
        W[:, m:] = 0
        val = np.abs(W @ M1.T).max(axis=1)
        k = int(val.argmax())
        if val[k] > best:
            best, arg = float(val[k]), (m, V[k] / scale)
    return best, arg


def exact_check(par, J, N, dims, signs, mode, arg):
    den = 1000
    rat = lambda a: Fr(int(round(a * den)), den)
    psi, extra, u = par
    D, nz = sum(dims), J * N
    rows = [[rat(x) for x in psi[k]] + [Fr(int(s), 2) for s in signs[k]] for k in range(len(signs))]
    rows += [[rat(x) for x in r] for r in extra]
    off = np.cumsum([0] + list(dims))
    full = list(rows)
    for t in range(1, N + 1):
        full += [[(x / 2 if k < off[t] else Fr(0)) for k, x in enumerate(r)] for r in rows]
    have = {tuple(r) for r in full}
    for r in full:                                             # (a), (b)
        for t in range(1, N + 1):
            f = tuple((x / 2 if k < off[t] else Fr(0)) for k, x in enumerate(r))
            assert f in have or tuple(2 * x for x in f) in have
    assert all(abs(x) <= 1 for r in full for x in r[D:])       # (c), upper estimate
    want = {tuple(Fr(int(x), 2) for x in s) for s in signs}    # (c), lower estimate
    assert want <= {tuple(r[D:]) for r in full}
    norm = lambda v: max(abs(sum(a * b for a, b in zip(r, v))) for r in full)
    g = []
    for t in range(N):
        for j in range(J):
            src = 0 if (mode == "coincide" and j == 1) else j
            v = [Fr(0)] * (D + nz)
            if not (mode == "zeros" and (j + t) % 3 == 2):
                for k in range(dims[t]):
                    v[off[t] + k] = rat(u[t][src][k])
                nv = norm(v)
                if nv:
                    v = [SIZE * x / nv for x in v]
            assert norm(v) <= SIZE
            v[D + t * J + j] += 1
            if t:
                v[D + (t - 1) * J + j] -= 1
            g.append(v)
    m, b = arg
    b = b / np.abs(b).max()
    b = [Fr(int(round(x * 10 ** 6)), 10 ** 6) for x in b]
    x = [sum(b[k] * g[k][c] for k in range(nz)) for c in range(D + nz)]
    y = [sum(b[k] * g[k][c] for k in range(m)) for c in range(D + nz)]
    return norm(y) / norm(x)


def climb(J, N, dims, nextra, starts, steps, mode, rng):
    nz, D = J * N, sum(dims)
    signs = np.array([(1,) + s for s in itertools.product((1, -1), repeat=nz - 1)], float)

    def rnd():
        sc = 10 ** rng.uniform(-1, 1)
        ex = np.hstack([rng.uniform(-1, 1, (nextra, D)) * sc, rng.uniform(-1, 1, (nextra, nz))])
        return rng.uniform(-1, 1, (len(signs), D)) * sc, ex, [rng.uniform(-1, 1, (J, d)) for d in dims]

    top, topdata = 0, None
    for _ in range(starts):
        par = rnd()
        try:
            val, arg = basis_constant(*build(par, J, N, dims, signs, mode))
        except Exception:
            continue
        size, fail = 0.5, 0
        for _ in range(steps):
            psi, ex, u = par
            mask = rng.random() < 0.5
            f = lambda a: a + size * rng.normal(size=a.shape) * (rng.random(a.shape) < (0.15 if mask else 1.0)) * (1e-9 + np.abs(a).max())
            ex2 = f(ex)
            ex2[:, D:] = np.clip(ex2[:, D:], -1, 1)
            new = (f(psi), ex2, [f(a) for a in u])
            try:
                v2, a2 = basis_constant(*build(new, J, N, dims, signs, mode))
            except Exception:
                continue
            if val < v2 < 1e6:
                par, val, arg, fail = new, v2, a2, 0
            else:
                fail += 1
                if fail > 40:
                    size, fail = max(size * 0.6, 1e-3), 0
        if val > top:
            top, topdata = val, (par, arg)
    par, arg = topdata
    ex = exact_check(par, J, N, dims, signs, mode, arg)
    print(f"{mode:8s} |J|={J} N={N} dim D_t={dims}: largest constant found {top:.4f}; exact quotient for the rounded example {float(ex):.4f}", flush=True)
    assert top <= BOUND and ex <= BOUND
    return top


if __name__ == "__main__":
    rng = np.random.default_rng(1246)
    k = 1 if "quick" in sys.argv else 3
    best = 0
    runs = [(1, 2, (1, 1), 2, 6, 400, "general"), (1, 3, (1, 1, 1), 2, 6, 400, "general"), (2, 1, (2,), 3, 6, 400, "general"),
            (2, 2, (1, 1), 3, 5, 500, "general"), (2, 2, (2, 2), 3, 5, 500, "general"), (3, 1, (2,), 3, 4, 400, "general"),
            (1, 4, (1, 1, 1, 1), 3, 4, 400, "general"), (2, 2, (2, 2), 3, 3, 400, "coincide"), (3, 1, (2,), 3, 3, 400, "coincide"),
            (2, 2, (2, 2), 3, 3, 400, "zeros"), (1, 4, (1, 1, 1, 1), 3, 3, 400, "zeros")]
    for (J, N, dims, nx, st, sp, mode) in runs:
        best = max(best, climb(J, N, dims, nx, st * k, sp * k, mode, rng))
    for (J, N, dims, nx, st, sp, mode) in [(3, 2, (2, 2), 3, 1, 150, "general"), (2, 3, (1, 1, 1), 3, 1, 150, "general"), (2, 3, (2, 1, 2), 3, 1, 120, "coincide")]:
        best = max(best, climb(J, N, dims, nx, st, sp, mode, rng))
    if "long" in sys.argv:
        for (J, N, dims, nx, st, sp, mode) in [(3, 2, (1, 1), 3, 4, 1500, "general"), (2, 3, (1, 1, 1), 3, 4, 1500, "general"),
                                               (3, 2, (2, 2), 3, 3, 1500, "general"), (2, 3, (2, 1, 2), 3, 2, 1500, "general")]:
            best = max(best, climb(J, N, dims, nx, st, sp, mode, rng))
    print(f"largest value over all runs: {best:.4f} (bound of the lemma: {BOUND})")
