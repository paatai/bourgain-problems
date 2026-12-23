#!/usr/bin/env python3
"""Test of the STATEMENT of Theorem D, case (I) (not of its proof): direct computation of a quasi-periodic solution with
five sparse modes by harmonic balance, without any KAM step.
Chain of 40 sites, p = 1, lam = 1, hopping 0.03, S = modes with centres 1, 3, 7, 15, 31 (|x_{i+1}| >= 2|x_i|),
amplitudes y_s = c_s delta^2 e^{-4a|x_s|}, c_s in [1,2], a = 0.05 and 0.10.
(A simple fixed point iteration; it converges only if delta is small against the divisors that matter.)
Equation for u(th) = sum_k U_k e^{ik.th}, th' = om:   (H + k.om) U_k + (|u|^2 u)_k = 0,  sum_s k_s = -1 (gauge invariance).
In the basis psi_n: q_n(k) = -N_n(k)/(E_n + k.om), except (n,k) = (s,-e_s), where q is fixed to y_s^{1/2} and om_s is found.
Claims tested, uniformly in s and n:
  (i)   sum over the other harmonics of mode s <= C delta^2 y_s^{1/2};   (ii) |om_s-E_s| <= C delta^2;
  (iii) sum_k |q_n(k)| <= C delta^3 e^{-2a|x_n|} for n not in S.
The solution is then compared with a direct time integration."""
import time
import numpy as np
from scipy.integrate import solve_ivp

t0 = time.time()
NS, hop = 40, 0.03
centres = [1, 3, 7, 15, 31]
b = len(centres)
G = 9                                             # grid points per angle: harmonics -4..4 of 4 free angles


def setup(seed):
    rng = np.random.default_rng(seed)
    V = rng.uniform(-2, 2, NS)
    H = np.diag(V) + hop * (np.eye(NS, k=1) + np.eye(NS, k=-1))
    E, U = np.linalg.eigh(H)
    cen = np.abs(U).argmax(0)
    if sorted(cen) != list(range(NS)):
        return None
    o = np.argsort(cen)
    E, psi = E[o], U[:, o].T
    psi = psi * np.sign(psi[np.arange(NS), np.arange(NS)])[:, None]
    good = (psi[centres, centres] ** 2).min()
    return rng, H, E, psi, good


def solve(E, psi, y, itmax=400):
    """w(phi) with phi_s = th_s - th_b, s < b:  u = e^{-i th_b} w.  k_b = -1 - sum_{s<b} k_s."""
    S = centres
    fr = np.fft.fftfreq(G, 1 / G).round().astype(int)
    K = np.meshgrid(*[fr] * (b - 1), indexing='ij')
    kb = -1 - sum(K)
    A = np.sqrt(y)
    q = np.zeros((G,) * (b - 1) + (NS,))
    pos = []
    for i in range(b):
        ix = [0] * (b - 1)
        if i < b - 1:
            ix[i] = int(np.nonzero(fr == -1)[0][0])
        pos.append(tuple(ix))
        q[pos[i] + (S[i],)] = A[i]
    om = E[S].copy()
    axes = tuple(range(b - 1))
    for it in range(itmax):
        w = np.fft.ifftn(q @ psi, axes=axes) * G ** (b - 1)            # values on the grid (site basis)
        N = (np.fft.fftn(np.abs(w) ** 2 * w, axes=axes) / G ** (b - 1)).real @ psi.T
        om_new = np.array([E[S[i]] + N[pos[i] + (S[i],)] / A[i] for i in range(b)])
        kom = sum(K[i] * om_new[i] for i in range(b - 1)) + kb * om_new[b - 1]
        den = E + kom[..., None]
        for i in range(b):
            den[pos[i] + (S[i],)] = 1.0
        qn = -N / den
        for i in range(b):
            qn[pos[i] + (S[i],)] = A[i]
        d = np.abs(qn - q).max()
        q, om = qn, om_new
        if d < 1e-17 or not np.isfinite(d) or np.abs(q).max() > 1:
            break
    if not np.isfinite(d) or np.abs(q).max() > 1:
        d = np.inf
    return q, om, pos, K, kb, it, d


ok = True
for a in (0.05, 0.10):
    print(f"=== a = {a}: e^(-2a|x_s|) = " + " ".join(f"{np.exp(-2*a*c):.1e}" for c in centres))
    used = 0
    for seed in range(1, 200):
        s = setup(seed)
        if s is None:
            continue
        rng, H, E, psi, good = s
        if good < 1 - 1 / 100:                    # weaker than theta_1 = 1/1200, but clearly localized
            continue
        used += 1
        c = rng.uniform(1, 2, b)
        print(f"seed {seed}: min psi_s(x_s)^2 = {good:.5f}")
        rows = []
        for delta in (0.04, 0.02, 0.01, 0.005):
            y = c * delta ** 2 * np.exp(-4 * a * np.array(centres))
            q, om, pos, K, kb, it, d = solve(E, psi, y)
            if d > 1e-14:
                print(f"   delta = {delta}: the simple iteration does not converge (a small divisor); no statement")
                continue
            other = np.array([np.abs(q[..., centres[i]]).sum() - np.sqrt(y[i]) for i in range(b)]) / np.sqrt(y)
            nn = [n for n in range(NS) if n not in centres]
            tail = np.abs(q[..., nn]).sum(axis=tuple(range(b - 1))) * np.exp(2 * a * np.array(nn)) / delta ** 3
            rows.append((delta, other / delta ** 2, (om - E[centres]) / delta ** 2, tail, it, d))
            print(f"   delta = {delta:5.3f}: (i)/delta^2 per s: " + " ".join(f"{v:.1e}" for v in other / delta ** 2) +
                  " | (ii)/delta^2: " + " ".join(f"{v:.2e}" for v in (om - E[centres]) / delta ** 2) +
                  f" | (iii) sup over n, n<20: {tail[:16].max():.1e}, n>=20: {tail[16:].max():.1e} | {it} iterations")
        if not rows:
            continue
        # direct integration for the largest delta for which the iteration converged
        dl = rows[0][0]
        y = c * dl ** 2 * np.exp(-4 * a * np.array(centres))
        q, om, pos, K, kb, it, d = solve(E, psi, y)
        th = rng.uniform(0, 2 * np.pi, b)

        def U(t):
            f = th + t * om
            ph = np.exp(1j * (sum(K[i] * f[i] for i in range(b - 1)) + kb * f[b - 1]))
            return (ph[..., None] * q).sum(axis=tuple(range(b - 1))) @ psi

        def rhs(t, v):
            u = v[:NS] + 1j * v[NS:]
            du = -1j * (H @ u + np.abs(u) ** 2 * u)
            return np.concatenate([du.real, du.imag])
        T = 200.0
        u0 = U(0.0)
        r = solve_ivp(rhs, (0, T), np.concatenate([u0.real, u0.imag]), rtol=1e-12, atol=1e-16, method='DOP853')
        uT = r.y[:NS, -1] + 1j * r.y[NS:, -1]
        far = np.abs(psi @ (U(T) - uT))[31]
        err = np.abs(U(T) - uT).max()
        print(f"   direct integration to t = {T:.0f}, delta = {dl}: max difference {err:.1e}; in the far mode (centre 31): {far:.1e}, its amplitude {np.sqrt(y[-1]):.1e}")
        ok = ok and err < 1e-8 and far < 1e-5 * np.sqrt(y[-1])
        # uniformity: the quotients must not grow when delta decreases (factor 1.5 allowed)
        for j_ in (1, 2, 3):
            m_ = [np.abs(r_[j_]).max() for r_ in rows]
            ok = ok and len(m_) >= 2 and m_[-1] < 1.5 * m_[0] + 1e-9
        if used == 3:
            break
print("time %.0f s" % (time.time() - t0))
print("ALL OK" if ok else "CHECK")
