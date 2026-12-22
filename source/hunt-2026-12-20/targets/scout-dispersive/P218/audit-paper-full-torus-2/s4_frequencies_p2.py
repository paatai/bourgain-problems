"""Numerical test of the twist formula (10.9)/(10.4) of v02 for p = 1, 2, 3 on a small chain.

i u_t = H u + lam |u|^(2p) u on 4 sites, H = eps*Delta + V.  Start on
u(0) = sum_n sqrt(rho_n) exp(-i th_n) phi_n, rho_n = r_n*tau_n, with two sizes of actions
(modes 0,1: r = r1;  modes 2,3: r = r2 << r1).  The frequency of <phi_n, u(t)> is
measured from the time series (Hann window of high order, maximum of the windowed Fourier
integral).  Then the p-th divided difference of omega_n in tau_{n0} is compared with
lam * r_{n0}^p * (p+1 - p*delta_{n n0}) * T^(p)_{n n0}.
No normal form is used, so the test is independent of the proof.
"""
import numpy as np
from itertools import product

rng = np.random.default_rng(5)
N = 4
eps = 0.35
V = np.array([0.9, -0.7, 0.35, -0.15]) + 0.1 * rng.random(N)
H = np.diag(V) + eps * (np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1))
E, Phi = np.linalg.eigh(H)     # columns
order = [0, 3, 1, 2]
E, Phi = E[order], Phi[:, order]
lam = 1.0


def series(p, rho, th, dt, n):
    """4th order commutator free splitting (Yoshida 6th order) in the basis of H; returns c_n(t)."""
    # Yoshida 6th-order composition of the Strang splitting; both parts are solved exactly
    w = [0.784513610477560, 0.235573213359357, -1.17767998417887]
    w0 = 1 - 2 * sum(w)
    ws = w + [w0] + w[::-1]
    U = [Phi @ np.diag(np.exp(-1j * E * dt * a / 2)) @ Phi.T for a in ws]
    u = Phi @ (np.sqrt(rho) * np.exp(-1j * th))
    out = np.empty((n, N), complex)
    for k in range(n):
        out[k] = Phi.T @ u
        for a, Ua in zip(ws, U):
            u = Ua @ u
            u = u * np.exp(-1j * lam * np.abs(u) ** (2 * p) * dt * a)
            u = Ua @ u
    return out


def freq(z, dt, guess):
    """maximise |int z(t) exp(i w t) window dt| near the guess"""
    n = len(z)
    t = (np.arange(n) - (n - 1) / 2) * dt
    s = np.arange(n) / (n - 1)
    win = np.sin(np.pi * s) ** 8
    f = z * win

    def A(w):
        return np.sum(f * np.exp(1j * w * t))
    w = guess
    # Newton for d/dw |A|^2 = 0
    for _ in range(30):
        e = f * np.exp(1j * w * t)
        a0, a1, a2 = np.sum(e), np.sum(1j * t * e), np.sum(-t * t * e)
        g = 2 * (np.conj(a0) * a1).real
        h = 2 * (np.abs(a1) ** 2 + (np.conj(a0) * a2).real)
        step = -g / h
        w += step
        if abs(step) < 1e-15:
            break
    return w


def omegas(p, rho, th, dt=0.1, n=60000):
    c = series(p, rho, th, dt, n)
    # first guess E_n + first order shift
    return np.array([freq(c[:, k], dt, E[k] + shift1(p, rho)[k]) for k in range(N)])


def shift1(p, rho):
    from math import factorial
    out = np.zeros(N)
    for i in product(range(p + 2), repeat=N):
        if sum(i) != p + 1:
            continue
        m = factorial(p + 1)
        for a in i:
            m //= factorial(a)
        for x in range(N):
            c = lam / (p + 1) * m * m * np.prod([Phi[x, k] ** (2 * i[k]) for k in range(N)])
            for k in range(N):
                if i[k]:
                    j = list(i)
                    j[k] -= 1
                    out[k] += c * i[k] * np.prod([rho[l] ** j[l] for l in range(N)])
    return out


def T(p, n, n0):
    return np.sum(Phi[:, n] ** 2 * Phi[:, n0] ** (2 * p))


th = np.array([0.3, 1.1, 2.0, 4.0])
sizes = {1: (4e-4, 1e-4), 2: (1.2e-2, 4e-3), 3: (4e-2, 1.6e-2)}
for p in (1, 2, 3):
    r1, r2 = sizes[p]
    r = np.array([r1, r1, r2, r2])
    tau = np.array([1.3, 1.8, 1.2, 1.7])
    for n0 in (0, 2):
        pts = np.linspace(1, 2, p + 1)
        vals = []
        for t0 in pts:
            tt = tau.copy()
            tt[n0] = t0
            vals.append(omegas(p, r * tt, th))
        vals = np.array(vals)
        # divided difference of order p
        D = vals.copy()
        for k in range(1, p + 1):
            D = (D[1:] - D[:-1]) / (pts[k:] - pts[:-k])[:, None]
        D = D[0]
        pred = np.array([lam * r[n0] ** p * (p + 1 - (p if n == n0 else 0)) * T(p, n, n0) for n in range(N)])
        print(f"p={p} n0={n0} r={r[n0]:.1e}  measured/predicted:", np.round(D / pred, 4), " pred:", pred)
