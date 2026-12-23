"""Numerical sanity check (NOT part of any proof) of the Levi-form estimates used in CONSTRUCTOR.md.

For z in C^n, z_j = r_j e^{i th_j}:
    m = sum |z_j|^2,  A = sum (|z_j|^2 - |z_j| Re z_j),  S = sum z_j^2,  B = 8 A^2/m,
    Q = sqrt(A),      G = Re sqrt(S + B).
We compute the exact Levi matrices (complex Hessians d^2/dz_j dzbar_k) of Q and of G from the closed formulas,
validate the formulas against finite differences, and look for
    kappa_Q = min over (z, unit v) of  L_Q(v) * m / sqrt(A)         (claimed >= 3/112)
    ratio   = max over (z)  of  lambda_max(L_Q^{-1/2} L_G L_Q^{-1/2})   (must be bounded: that constant is C_0)
Random configurations with many structures, dimension up to 60.
"""
import numpy as np

rng = np.random.default_rng(1)


def parts(z):
    r = np.abs(z)
    m = np.sum(r ** 2)
    A = np.sum(2 * r ** 2 * np.sin(np.angle(z) / 2) ** 2)   # = sum(r^2 - r Re z), stable form
    S = np.sum(z ** 2)
    return m, A, S


def levi(z):
    """Levi matrices M with L(v) = conj(v)^T M v  (v column), for Q and G, from the closed formulas."""
    n = len(z)
    r = np.abs(z)
    th = np.angle(z)
    c = np.cos(th)
    s = np.sin(th)
    m, A, S = parts(z)
    B = 8 * A ** 2 / m
    alpha = r * np.exp(-1j * th) * (2 * np.sin(th / 2) ** 2 - 0.5j * s)   # dA/dz_j
    beta = np.conj(z)                                   # dm/dz_j
    gamma = 2 * z                                       # dS/dz_j
    DA = np.diag((4 - 3 * c) / 4).astype(complex)
    I = np.eye(n)

    def outer(p, q):  # sum p_j v_j conj(q_k v_k) = v^* (conj(q) p^T) v
        return np.outer(np.conj(q), p)

    LQ = DA / (2 * np.sqrt(A)) - outer(alpha, alpha) / (4 * A ** 1.5)
    dB = 16 * (A / m) * alpha - 8 * (A / m) ** 2 * beta
    LB = 8 * ((2 / m) * outer(alpha, alpha) + (2 * A / m) * DA
              - (2 * A / m ** 2) * (outer(alpha, beta) + outer(beta, alpha))
              - (A / m) ** 2 * I + (2 * A ** 2 / m ** 3) * outer(beta, beta))
    St = S + B
    X = 0.5 * St ** (-0.5) * LB - 0.25 * St ** (-1.5) * outer(gamma + dB, dB)
    LG = 0.5 * (X + X.conj().T)
    return LQ, LG


def funcs(z):
    m, A, S = parts(z)
    return np.sqrt(A), np.real(np.sqrt(S + 8 * A ** 2 / m))


def fd_levi(z, v, h=1e-3):
    k = 16
    acc = np.zeros(2)
    for t in range(k):
        acc += np.array(funcs(z + h * np.exp(2j * np.pi * t / k) * v))
    return (acc / k - np.array(funcs(z))) / h ** 2   # = L(v) + O(h^2)


# 1. validate formulas
err = 0
for _ in range(300):
    n = rng.integers(1, 7)
    z = rng.normal(size=n) + 1j * rng.normal(size=n)
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    v /= np.linalg.norm(v)
    LQ, LG = levi(z)
    a = np.array([np.real(np.conj(v) @ LQ @ v), np.real(np.conj(v) @ LG @ v)])
    b = fd_levi(z, v, h=1e-3 * np.min(np.abs(z)))
    err = max(err, np.max(np.abs(a - b) / (1 + np.abs(a))))
print("max relative deviation closed formula vs finite differences:", err)


def sample():
    n = int(rng.choice([1, 2, 3, 5, 10, 20, 60]))
    mode = rng.integers(0, 6)
    r = np.abs(rng.normal(size=n)) ** rng.choice([0.2, 1, 3]) + 1e-9
    if mode == 0:
        th = rng.uniform(-np.pi, np.pi, size=n)
    elif mode == 1:
        th = 10.0 ** rng.uniform(-4, 0) * rng.normal(size=n)
    elif mode == 2:
        th = 10.0 ** rng.uniform(-4, 0) * rng.choice([-1, 1], size=n)
    elif mode == 3:   # mostly positive real, few arbitrary
        th = np.zeros(n) + 1e-7
        k = rng.integers(1, n + 1)
        th[:k] = rng.uniform(-np.pi, np.pi, size=k)
        r[:k] *= 10.0 ** rng.uniform(-3, 1)
    elif mode == 4:
        th = np.full(n, rng.uniform(-np.pi, np.pi))
    else:
        th = 10.0 ** rng.uniform(-3, 0, size=n) * rng.choice([-1, 1], size=n)
    return r * np.exp(1j * th)


kq = np.inf
ratio = 0
minReSt = np.inf
for it in range(40000):
    z = sample()
    m, A, S = parts(z)
    if A <= 1e-7 * m:      # below this the smallest eigenvalue is not resolved in double precision
        continue
    minReSt = min(minReSt, np.real(S + 8 * A ** 2 / m) / m)
    LQ, LG = levi(z)
    ev = np.linalg.eigvalsh(LQ)
    kq = min(kq, ev[0] * m / np.sqrt(A))
    L = np.linalg.cholesky(LQ + 0 * np.eye(len(z)))
    Li = np.linalg.inv(L)
    e2 = np.linalg.eigvalsh(Li @ LG @ Li.conj().T)
    ratio = max(ratio, e2[-1])
print("min Re(S+B)/m  (claimed >= 1/2):", minReSt)
print("min eigenvalue of Levi(Q) * m / sqrt(A)  (claimed >= 3/112 = %.5f):" % (3 / 112), kq)
print("max generalized eigenvalue of Levi(G) relative to Levi(Q) (any C_0 above this works numerically):", ratio)
