"""Search for (anti)unitary symmetries of U = S C that fix the origin site, and test whether they force
a degenerate eigenvalue of every Hermitian operator commuting with them (in particular R).

Candidate symmetries (all fix V_0 and map S to S up to a diagonal):
  W = Q G_theta  or  W = Q G_theta K,
  Q = D_phi Pi_g  (Pi_g: permutation of coin directions induced by a lattice point-group element g),
  G_theta = multiplication by e^{i theta.x} (identity on V_0), K = complex conjugation in the |x,j> basis.
Condition:  Q D_theta C Q^{-1} = lambda C          (unitary)
            Q D_theta conj(C) Q^{-1} = lambda C    (antiunitary)
with D_theta = diag(e^{i theta.v_j}), |lambda| = 1.  Then W U W^{-1} = lambda U, hence
W a_n W^{-1} = lambda^n a_n and  Q R Q^{-1} = R  (resp.  Q conj(R) Q^{-1} = R).
"""
import itertools
import numpy as np
from scipy.optimize import least_squares


def point_group_perms(V):
    """permutations pi of coin directions with v_{pi(j)} = g v_j for an integer matrix g (lattice automorphism)."""
    d = V.shape[0]
    perms = []
    for p in itertools.permutations(range(d)):
        p = np.array(p)
        # solve g V^T = V[p]^T  (least squares), accept if exact and integer
        g, *_ = np.linalg.lstsq(V.astype(float), V[p].astype(float), rcond=None)
        g = g.T
        if np.allclose(V @ g.T, V[p]) and np.allclose(g, np.round(g)) and abs(abs(np.linalg.det(g)) - 1) < 1e-9:
            perms.append(p)
    return perms


def _residual(x, eqs, d, V):
    phi = x[:d]
    th = x[d:d + 2]
    al = x[d + 2]
    tau = V @ th
    res = []
    for (pj, pk, j, rhs) in eqs:
        z = phi[pj] - phi[pk] + tau[j] - al - rhs
        res += [np.cos(z) - 1.0, np.sin(z)]
    return np.array(res)


def solve_phases(C, V, p, anti, tol=1e-9, starts=60, rng=None):
    """return list of solutions (phi, theta, alpha) for permutation p, or [] if none."""
    rng = np.random.default_rng(0) if rng is None else rng
    d = C.shape[0]
    Cc = C.conj() if anti else C
    eqs = []
    for j in range(d):
        for k in range(d):
            a, b = Cc[j, k], C[p[j], p[k]]
            if abs(abs(a) - abs(b)) > 1e-9:
                return []
            if abs(a) > 1e-12:
                eqs.append((p[j], p[k], j, np.angle(b) - np.angle(a)))
    sols = []
    for _ in range(starts):
        x0 = rng.uniform(-np.pi, np.pi, d + 3)
        r = least_squares(_residual, x0, args=(eqs, d, V), xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.max(np.abs(r.fun)) < tol:
            sols.append(r.x)
    return sols


def build_Q(x, p, d):
    phi = x[:d]
    Q = np.zeros((d, d), dtype=complex)
    for j in range(d):
        Q[p[j], j] = np.exp(1j * phi[p[j]])
    return Q


def verify(C, V, x, p, anti):
    d = C.shape[0]
    Q = build_Q(x, p, d)
    Dt = np.diag(np.exp(1j * (V @ x[d:d + 2])))
    X = Dt @ (C.conj() if anti else C)
    lam = np.exp(1j * x[d + 2])
    return np.abs(Q @ X @ np.linalg.inv(Q) - lam * C).max()


def find_symmetries(C, V, starts=60):
    d = C.shape[0]
    out = []
    for p in point_group_perms(V):
        for anti in (False, True):
            sols = solve_phases(C, V, p, anti, starts=starts)
            for x in sols:
                err = verify(C, V, x, p, anti)
                if err < 1e-8:
                    out.append((build_Q(x, p, d), anti, p.copy(), x.copy()))
    return out


def commutant_hermitian(syms, d):
    """basis of the real vector space of Hermitian R with Q R Q^-1 = R (unitary) / Q conj(R) Q^-1 = R (anti)."""
    # parametrize Hermitian R by d^2 real numbers
    basis = []
    for i in range(d):
        E = np.zeros((d, d), dtype=complex); E[i, i] = 1; basis.append(E)
    for i in range(d):
        for j in range(i + 1, d):
            E = np.zeros((d, d), dtype=complex); E[i, j] = E[j, i] = 1; basis.append(E)
            E = np.zeros((d, d), dtype=complex); E[i, j] = 1j; E[j, i] = -1j; basis.append(E)
    rows = []
    for Q, anti, _, _ in syms:
        Qi = np.linalg.inv(Q)
        cols = []
        for E in basis:
            T = Q @ (E.conj() if anti else E) @ Qi - E
            cols.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
        rows.append(np.array(cols).T)
    if not rows:
        return basis
    A = np.vstack(rows)
    u, s, vt = np.linalg.svd(A)
    null = vt[np.sum(s > 1e-9):]
    return [sum(c * E for c, E in zip(v, basis)) for v in null]


def forced_multiplicities(syms, d, trials=5, rng=None):
    rng = np.random.default_rng(1) if rng is None else rng
    B = commutant_hermitian(syms, d)
    res = []
    for _ in range(trials):
        R = sum(rng.standard_normal() * E for E in B)
        w = np.sort(np.linalg.eigvalsh(R))
        # cluster eigenvalues
        mult = []
        cnt = 1
        for i in range(1, d):
            if abs(w[i] - w[i - 1]) < 1e-8:
                cnt += 1
            else:
                mult.append(cnt); cnt = 1
        mult.append(cnt)
        res.append(tuple(sorted(mult, reverse=True)))
    return len(B), res
