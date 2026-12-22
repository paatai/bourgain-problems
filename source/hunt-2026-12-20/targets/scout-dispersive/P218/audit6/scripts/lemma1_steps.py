"""Audit of CONSTRUCTOR6.md, Lemma 1 (d = 1, every eps != 0). Independent of the author's script.

(A) Step 1: phi is normalized, eigenvalue E_* = v_0 + 2 eps cosh chi, no other eigenvalue (big box).
(B) Step 4: the identity (1.3) (1 - c_N m_+) psi(N) = a_N psi(0) and sum_{x>N} psi^2 = M_+ psi(N)^2 for the
    eigenfunction psi_s of random samples; the bounds 0 < a_N <= r^N/(2(1-r)), 0 < c_N <= r/(2(1-r)).
(C) Step 5: the fraction |B|/|J| of bad energies, by Monte Carlo, for growing N.
(D) Steps 6, 7: how often the bound state is split by a resonance with the outside:
    P( max_n psi_n(0)^2 < 0.9 t | A_{N,eta} ) for growing N, and an explicit split example.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

rng = np.random.default_rng(618)
v0, v1 = 0.0, 1.0
h = v1 - v0


def consts(eps):
    chi = np.arcsinh(h / (2 * eps))
    t = np.tanh(chi)
    Es = v0 + 2 * eps * np.cosh(chi)
    rho = 0.45 * (Es - v0 - 2 * eps)          # < (E_* - v_0 - 2 eps)/2
    return chi, t, Es, rho


print("(A)")
for eps in (0.5, 1.0, 2.0, 5.0):
    chi, t, Es, rho = consts(eps)
    L = 4001
    V = np.full(L, v0)
    V[L // 2] = v1
    w = eigh_tridiagonal(V, np.full(L - 1, eps), eigvals_only=True)
    w2, U = eigh_tridiagonal(V, np.full(L - 1, eps), select='i', select_range=(L - 1, L - 1))
    x = np.arange(L) - L // 2
    phi = np.sqrt(t) * np.exp(-chi * np.abs(x))
    u = U[:, 0] * np.sign(U[L // 2, 0])
    print("  eps=%.1f chi=%.4f t=%.4f E_*=%.6f top eigenvalue %.6f, next %.6f (<= %.1f), |psi-phi|=%.1e, |phi|^2-1=%.1e"
          % (eps, chi, t, Es, w[-1], w[-2], v0 + 2 * eps, np.linalg.norm(u - phi), (phi ** 2).sum() - 1))
    assert abs(w[-1] - Es) < 1e-8 and w[-2] < v0 + 2 * eps and np.linalg.norm(u - phi) < 1e-6


def half_line(E, W, eps):
    """decaying solution on {N, N+1, ...}: W[0] = V_{N+1}, W[1] = V_{N+2}, ...; returns m = u(N+1)/u(N), M.
    backward recursion of the ratios q(x) = u(x+1)/u(x): u(x-1)/u(x) = (E - V_x)/eps - q(x)"""
    E = np.atleast_1d(E)
    q = np.zeros_like(E)
    M = np.zeros_like(E)
    for v in W[::-1]:
        inv = (E - v) / eps - q               # u(x-1)/u(x)
        q = 1 / inv                           # u(x)/u(x-1)
        M = q ** 2 * (1 + M)                  # sum_{y >= x} u(y)^2 / u(x-1)^2
    return q, M


def inside(E, Vin, eps):
    """a_N = eps K_E(N,1), c_N = eps K_E(N,N) for the block with potentials V_1..V_N"""
    E = np.atleast_1d(E)
    # continued fraction: c_k = eps K^{(k)}(k,k), K^{(k)} for {1..k}; a_k = c_k * a_{k-1}
    c = np.zeros_like(E)
    a = np.ones_like(E)
    for v in Vin:
        c = eps / (E - v - eps * c)
        a = a * c
    return a, c


print("(B)")
for eps, N, eta in ((0.5, 12, 0.01), (1.0, 16, 0.01), (2.0, 30, 0.005)):
    chi, t, Es, rho = consts(eps)
    r = 2 * eps / (Es - rho - v0 - eta)
    worst = 0.0
    worst2 = 0.0
    for _ in range(40):
        out = 1500
        L = 2 * N + 1 + 2 * out
        c0 = L // 2
        V = rng.random(L)
        V[c0 - N:c0 + N + 1] = v0 + eta * rng.uniform(-1, 1, 2 * N + 1)
        V[c0] = v1 + eta * rng.uniform(-1, 1)
        w, U = eigh_tridiagonal(V, np.full(L - 1, eps), select='v', select_range=(Es - rho, Es + rho))
        s = np.argmax(U[c0] ** 2)
        psi, E = U[:, s], w[s]
        m, M = half_line(E, V[c0 + N + 1:], eps)
        a, c = inside(E, V[c0 + 1:c0 + N + 1], eps)
        assert 0 < a[0] <= r ** N / (2 * (1 - r)) and 0 < c[0] <= r / (2 * (1 - r))
        lhs = (1 - c[0] * m[0]) * psi[c0 + N]
        worst = max(worst, abs(lhs - a[0] * psi[c0]) / (abs(a[0] * psi[c0]) + 1e-14))
        tail = (psi[c0 + N + 1:] ** 2).sum()
        worst2 = max(worst2, abs(tail - M[0] * psi[c0 + N] ** 2) / tail)
    print("  eps=%.1f N=%d: (1.3) relative error %.1e, tail identity %.1e (40 samples)" % (eps, N, worst, worst2))
    assert worst < 1e-6 and worst2 < 1e-5

print("(C) mean fraction of bad energies on the right side (300 half-lines, 400 energies in J)")
for eps, eta in ((0.5, 0.01), (1.0, 0.005)):
    chi, t, Es, rho = consts(eps)
    r = 2 * eps / (Es - rho - v0 - eta)
    E = np.linspace(Es - rho, Es + rho, 400)
    res = []
    for N in (20, 40, 80, 160, 320, 640, 1280):
        bad = 0.0
        split = 0.0
        for _ in range(300):
            m, M = half_line(E, rng.random(1200), eps)
            a, c = inside(E, v0 + eta * rng.uniform(-1, 1, min(N, 400)), eps)
            b1 = np.abs(1 - c * m) < r ** (N / 4)
            b2 = M > r ** (-N / 4)
            bad += (b1 | b2).mean() / 300
        res.append((N, round(r ** (N / 4), 5), round(bad, 4)))
    print("  eps=%.1f r=%.4f: (N, r^{N/4}, fraction)" % (eps, r), res)
    assert res[-1][2] < 0.02 and res[-1][2] < res[0][2]

print("(D) P( max_n psi_n(0)^2 < 0.9 t | A_{N,eta} ), 400 samples")
for eps, eta in ((0.5, 0.005), (1.0, 0.002)):
    chi, t, Es, rho = consts(eps)
    out = []
    for N in (2, 4, 8, 16, 32):
        cnt = 0
        for _ in range(400):
            Lout = 300
            L = 2 * N + 1 + 2 * Lout
            c0 = L // 2
            V = rng.random(L)
            V[c0 - N:c0 + N + 1] = v0 + eta * rng.uniform(-1, 1, 2 * N + 1)
            V[c0] = v1
            w, U = eigh_tridiagonal(V, np.full(L - 1, eps), select='v', select_range=(Es - 0.6 * h, Es + 0.6 * h))
            cnt += (U[c0] ** 2).max() < 0.9 * t
        out.append((N, cnt / 400))
    print("  eps=%.1f:" % eps, out)

# explicit split: tune V_{N+1} such that a state outside is resonant with phi
eps, N = 0.5, 12
chi, t, Es, rho = consts(eps)
Lout = 60
L = 2 * N + 1 + 2 * Lout
c0 = L // 2
V = np.full(L, v0)
V[c0] = v1
V[c0 + N + 1:] = 0.0
pos = c0 + 2 * N + 2


def gap(v):
    Vv = V.copy()
    Vv[pos] = v
    w = eigh_tridiagonal(Vv, np.full(L - 1, eps), eigvals_only=True)
    return w[-1] - w[-2]


from scipy.optimize import minimize_scalar
o = minimize_scalar(gap, bounds=(0.9, 1.0 + 1e-9), method='bounded', options={'xatol': 1e-14})
Vv = V.copy()
Vv[pos] = v1                                    # exact mirror image: symmetric double well
w, U = eigh_tridiagonal(Vv, np.full(L - 1, eps))
P = U ** 2
s = np.argmax(P[c0])
T = (P[:, [s]] * P).sum(0)
o = np.argsort(T)[::-1]
print("  split example (second well at distance %d): psi_s(0)^2 = %.4f = t/2 = %.4f, T_ns/T_ss = %.4f -> not dominant"
      % (pos - c0, P[c0, s], t / 2, T[o[1]] / T[o[0]] if o[0] == s else T[o[0]] / T[s]))
print("OK")
