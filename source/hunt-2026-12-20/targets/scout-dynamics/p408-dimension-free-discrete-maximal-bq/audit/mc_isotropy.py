"""Auditor's sanity check (floating point, Monte Carlo; NOT part of any proof): sign of
D(tau) = E phi^2 - E|x|^2 = d(d-1) E x_1 x_2 on K_tau = conv(G_0 u U_tau) at tau = 0, 1/2, 1, by hit-and-run.

G_0 = conv U_{s=1..r} +- t_s^{-1} Delta_s (Theorem B, isotropic version; r = 1 gives the l^1 ball = Theorem A with r = 0),
eps = 1/2, U_tau = (1+tau)/2 * U_minus + (1-tau)[-eps/2,eps/2]*1, U_minus = eps[-1,1]^d cap 1^perp.
The dimensions are far below 2049, so the inequalities of Section 4 do not apply; only the picture is tested.
Usage: python3 mc_isotropy.py d r steps seed
"""
import sys
import time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog

d, r, steps, seed = (int(a) for a in sys.argv[1:5])
rng = np.random.default_rng(seed)
eps = 0.5
t = [1 + (s - 1) / r for s in range(1, r + 1)]


def build(tau):
    # variables: S (chord parameter), p_s (d), lam_s for s=1..r and both signs, w (d), c, theta
    blocks = []
    nv = 1 + 2 * r * (d + 1) + d + 2
    iw = 1 + 2 * r * (d + 1)
    ic, ith = iw + d, iw + d + 1
    rows, cols, vals, beq = [], [], [], []
    # x + S v = sum p - sum q + w + c 1      (row i): sum p - sum q + w_i + c - S v_i = x_i
    for i in range(d):
        for h in range(2 * r):
            rows.append(i); cols.append(1 + h * (d + 1) + i); vals.append(1.0 if h < r else -1.0)
        rows.append(i); cols.append(iw + i); vals.append(1.0)
        rows.append(i); cols.append(ic); vals.append(1.0)
    m = d
    for h in range(2 * r):
        s = h % r + 1
        for i in range(d):
            rows.append(m); cols.append(1 + h * (d + 1) + i); vals.append(1.0)
        rows.append(m); cols.append(1 + h * (d + 1) + d); vals.append(-s / t[s - 1])
        m += 1
    for i in range(d):
        rows.append(m); cols.append(iw + i); vals.append(1.0)
    m += 1
    Aeq = sp.csr_matrix((vals, (rows, cols)), shape=(m, nv)).tolil()
    ur, uc, uv, b = [], [], [], []
    k = 0
    for h in range(2 * r):
        s = h % r + 1
        for i in range(d):
            ur += [k, k]; uc += [1 + h * (d + 1) + i, 1 + h * (d + 1) + d]; uv += [1.0, -1 / t[s - 1]]; k += 1
    for i in range(d):
        for sg in (1.0, -1.0):
            ur += [k, k]; uc += [iw + i, ith]; uv += [sg, -eps * (1 + tau) / 2]; k += 1
    for sg in (1.0, -1.0):
        ur += [k, k]; uc += [ic, ith]; uv += [sg, -(1 - tau) * eps / 2]; k += 1
    for h in range(2 * r):
        ur.append(k); uc.append(1 + h * (d + 1) + d); uv.append(1.0)
    ur.append(k); uc.append(ith); uv.append(1.0)
    k += 1
    Aub = sp.csr_matrix((uv, (ur, uc)), shape=(k, nv))
    bub = np.zeros(k); bub[-1] = 1.0
    lb = np.zeros(nv); ub = np.full(nv, np.inf)
    lb[0] = -np.inf
    lb[iw:iw + d + 1] = -np.inf
    return Aeq, Aub, bub, np.column_stack([lb, ub]), m, nv


def chord(P, x, v):
    Aeq, Aub, bub, bnd, m, nv = P
    A = Aeq.copy()
    A[:d, 0] = -v.reshape(-1, 1)
    A = A.tocsr()
    beq = np.zeros(m); beq[:d] = x
    out = []
    for sg in (-1.0, 1.0):
        c = np.zeros(nv); c[0] = -sg
        res = linprog(c, A_ub=Aub, b_ub=bub, A_eq=A, b_eq=beq, bounds=bnd, method="highs")
        assert res.status == 0, res.message
        out.append(res.x[0])
    return out


for tau in (0.0, 0.5, 1.0):
    P = build(tau)
    x = np.zeros(d)
    t0 = time.time()
    a = []
    for k in range(steps):
        v = rng.normal(size=d)
        if k % 2:                       # mix in the direction 1, along which phi varies
            v = v * 0.2 + rng.normal() * np.ones(d)
        v /= np.linalg.norm(v)
        lo, hi = chord(P, x, v)
        x = x + rng.uniform(lo, hi) * v
        if k > steps // 10:
            a.append((x.sum() ** 2, x @ x))
    a = np.array(a)
    D = a[:, 0] - a[:, 1]
    bm = D[: len(D) // 20 * 20].reshape(20, -1).mean(1)
    print(f"d={d} r={r} eps=1/2 tau={tau}: E phi^2={a[:,0].mean():.3f}  E|x|^2={a[:,1].mean():.3f}  D={D.mean():.3f} +- {bm.std(ddof=1)/20**0.5:.3f}"
          f"   [{steps} steps, {time.time()-t0:.0f}s]", flush=True)
