"""Linear programs for the quasi-Cohen constant (hostile audit of P010, item E).

qc(A) = min{ ||mu||_1 : mu^ >= 1 on A, mu^ = 0 off A } for a subset A of a finite dual group.
A subset Lambda of a discrete group is quasi-Cohen iff sup_F qc(Lambda & F) < infinity over the finite subgroups F
that exhaust it (restriction to F is convolution with a Haar measure; the converse is weak* compactness).

* exact_simplex : two-phase simplex over the rationals (Bland's rule), so the value is exact.
* exact_qc      : exact value of min ||m||_1 s.t. rows[k].m >= 1 (k in ge), rows[k].m = 0 (k in eq).
* float_qc      : same with HiGHS.
* certified_lower_qc : takes the floating dual solution, rounds it to rationals and rescales it exactly, so the
  returned lower bound is a theorem about the LP, whatever the floating solver did.
"""
from fractions import Fraction as Fr

import numpy as np
from scipy.optimize import linprog


def exact_simplex(c, A, b):
    """min c.x, A x = b, x >= 0, all entries Fraction. Returns (value, x) or (None, None) if infeasible."""
    m, n = len(A), len(c)
    T = []
    for i in range(m):
        row = [Fr(v) for v in A[i]] + [Fr(0)] * m + [Fr(b[i])]
        if row[-1] < 0:
            row = [-v for v in row]
        row[n + i] = Fr(1)
        T.append(row)
    basis = [n + i for i in range(m)]

    def run(cost, allowed):
        # reduced costs
        z = [Fr(v) for v in cost] + [Fr(0)]
        for i, bi in enumerate(basis):
            if z[bi] != 0:
                f = z[bi]
                z = [zv - f * tv for zv, tv in zip(z, T[i])]
        while True:
            e = next((j for j in range(allowed) if z[j] < 0), None)
            if e is None:
                return -z[-1]
            best, r = None, None
            for i in range(len(T)):
                if T[i][e] > 0:
                    q = T[i][-1] / T[i][e]
                    if best is None or q < best or (q == best and basis[i] < basis[r]):
                        best, r = q, i
            assert r is not None, "unbounded"
            p = T[r][e]
            T[r] = [v / p for v in T[r]]
            for i in range(len(T)):
                if i != r and T[i][e] != 0:
                    f = T[i][e]
                    T[i] = [v - f * w for v, w in zip(T[i], T[r])]
            f = z[e]
            z = [v - f * w for v, w in zip(z, T[r])]
            basis[r] = e

    val = run([Fr(0)] * n + [Fr(1)] * m, n + m)
    if val != 0:
        return None, None
    # drive artificials out
    for i in range(len(T) - 1, -1, -1):
        if basis[i] >= n:
            e = next((j for j in range(n) if T[i][j] != 0), None)
            if e is None:
                del T[i]
                del basis[i]
                continue
            p = T[i][e]
            T[i] = [v / p for v in T[i]]
            for k in range(len(T)):
                if k != i and T[k][e] != 0:
                    f = T[k][e]
                    T[k] = [v - f * w for v, w in zip(T[k], T[i])]
            basis[i] = e
    val = run([Fr(v) for v in c] + [Fr(0)] * m, n)
    x = [Fr(0)] * n
    for i, bi in enumerate(basis):
        x[bi] = T[i][-1]
    return val, x


def exact_qc(rows, ge, eq):
    """rows: dict k -> list of Fractions (length J). Variables m = u - v; slack for the >= rows."""
    ks = list(ge) + list(eq)
    J = len(rows[ks[0]])
    A, b = [], []
    for idx, k in enumerate(ks):
        slack = [Fr(0)] * len(ge)
        if idx < len(ge):
            slack[idx] = Fr(-1)
        A.append([Fr(v) for v in rows[k]] + [-Fr(v) for v in rows[k]] + slack)
        b.append(Fr(1) if idx < len(ge) else Fr(0))
    c = [Fr(1)] * (2 * J) + [Fr(0)] * len(ge)
    val, x = exact_simplex(c, A, b)
    if val is None:
        return None, None
    m = [x[j] - x[J + j] for j in range(J)]
    # independent exact verification of primal feasibility
    for k in ge:
        assert sum(r * v for r, v in zip(rows[k], m)) >= 1
    for k in eq:
        assert sum(r * v for r, v in zip(rows[k], m)) == 0
    assert sum(abs(v) for v in m) == val
    return val, m


def float_qc(rows, ge, eq, want_dual=False):
    J = len(rows[(list(ge) + list(eq))[0]])
    R = lambda ks: np.array([[float(v) for v in rows[k]] for k in ks]) if ks else np.zeros((0, J))
    G, E = R(list(ge)), R(list(eq))
    res = linprog(np.ones(2 * J), A_ub=np.hstack([-G, G]) if len(ge) else None,
                  b_ub=-np.ones(len(ge)) if len(ge) else None,
                  A_eq=np.hstack([E, -E]) if len(eq) else None, b_eq=np.zeros(len(eq)) if len(eq) else None,
                  bounds=(0, None), method="highs")
    if res.status != 0:
        return (None, None) if want_dual else None
    if want_dual:
        y = {}
        if len(ge):
            for k, v in zip(ge, res.ineqlin.marginals):
                y[k] = -v
        if len(eq):
            for k, v in zip(eq, res.eqlin.marginals):
                y[k] = v
        return res.fun, y
    return res.fun


def certified_lower_qc(rows, ge, eq, denom=10 ** 12):
    """Exact lower bound: for any y with y_k >= 0 (k in ge), sum_{ge} y_k / max_j |sum_k y_k rows[k][j]| <= qc."""
    val, y = float_qc(rows, ge, eq, want_dual=True)
    if val is None:
        return None, None
    yr = {k: Fr(round(v * denom), denom) for k, v in y.items()}
    for k in ge:
        if yr[k] < 0:
            yr[k] = Fr(0)
    J = len(rows[(list(ge) + list(eq))[0]])
    sup = max(abs(sum(yr[k] * rows[k][j] for k in yr if yr[k] != 0)) for j in range(J))
    num = sum(yr[k] for k in ge)
    return (num / sup if sup > 0 else Fr(0)), val
