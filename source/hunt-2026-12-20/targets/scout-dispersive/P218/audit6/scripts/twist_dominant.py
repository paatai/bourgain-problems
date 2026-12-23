"""Audit of CONSTRUCTOR6.md, Lemma 3 (twist for p-dominant modes). Independent code.

f_p(X) = sum_{|al|=p+1} binom(p+1,al)^2 X^al = ((p+1)!)^2 [t^{p+1}] prod_n G(X_n t),  G(u) = sum_k u^k/(k!)^2.
Hence, at a sequence I supported on S' (n, m not in S'):
  d_nd_jZ_1(I) = lam/(p+1) sum_x psi_n^2 psi_j^2 ((p+1)!)^2 [t^{p-1}] (G'/G)(X_j t) F(t),   F = prod_{s in S'} G(X_s t).
Checked:
 0. f_p against the direct sum over multi-indices (p = 1,2,3, four variables)
 1. (2.2) for Z_1: the exact minimum of the left side over k (|k_j| = max), n, m, s_1, s_2, divided by
    p|lam| tau_j |k_j| eta_j^{p-1}; the text proves >= 1/2 - 3/32 for the Z_1-part (>= 1/4 with all Z_i)
    (i)  V uniform on [0,1], hopping 0.25, dominant modes found in the sample
    (ii) hopping 1 and 2, planted configurations of Lemma 1 at lacunary places (psi(0)^2 about 0.45 and 0.24)
 2. Gram matrix T_{nj}: how often the sign condition of (2.2) really fails for modes that are not dominant (p = 1).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
from math import factorial
import numpy as np
from scipy.linalg import eigh_tridiagonal

rng = np.random.default_rng(66)
G = lambda K: np.array([1 / factorial(k) ** 2 for k in range(K + 1)])


def multinom(al):
    c = factorial(sum(al))
    for a in al:
        c //= factorial(a)
    return c


def ser_mul(A, B):
    """product of truncated power series, arrays (K+1, nx)"""
    K = A.shape[0] - 1
    C = np.zeros_like(A)
    for i in range(K + 1):
        for j in range(K + 1 - i):
            C[i + j] += A[i] * B[j]
    return C


def ser_inv(A):
    K = A.shape[0] - 1
    B = np.zeros_like(A)
    B[0] = 1 / A[0]
    for n in range(1, K + 1):
        B[n] = -sum(A[i] * B[n - i] for i in range(1, n + 1)) * B[0]
    return B


for p in (1, 2, 3):
    X = rng.random(4)
    direct = sum(multinom(al) ** 2 * np.prod(X ** np.array(al))
                 for al in itertools.product(range(p + 2), repeat=4) if sum(al) == p + 1)
    F = np.zeros((p + 2, 1))
    F[0] = 1
    g = G(p + 1)
    for v in X:
        F = ser_mul(F, (g * v ** np.arange(p + 2))[:, None])
    assert abs(direct - factorial(p + 1) ** 2 * F[p + 1, 0]) < 1e-10 * direct
print("0. generating function agrees with the sum over multi-indices for p = 1, 2, 3")


def hess_col(P2, S1, y, j, p):
    """d_nd_jZ_1(I) (lam = 1) for all n; P2[x,n] = psi_n(x)^2; S1 list of modes in S', y their actions; j in S1"""
    nx, nm = P2.shape
    K = p + 1
    g = G(K)
    dg = np.array([(k + 1) / factorial(k + 1) ** 2 for k in range(K + 1)])
    pw = np.arange(K + 1)[:, None]
    F = np.zeros((K + 1, nx))
    F[0] = 1
    Gs, dGs = {}, {}
    for s, ys in zip(S1, y):
        Xs = ys * P2[:, s]
        Gs[s] = g[:, None] * Xs[None] ** pw
        dGs[s] = dg[:, None] * Xs[None] ** pw
        F = ser_mul(F, Gs[s])
    Rj = ser_mul(dGs[j], ser_inv(Gs[j]))
    base = ser_mul(Rj, F)                                   # multiply by t once per derivative
    c = factorial(p + 1) ** 2 / (p + 1)
    H = c * ((base[p - 1] * P2[:, j])[:, None] * P2).sum(0)  # n not in S'
    for s in S1:
        if s != j:
            Q = ser_mul(ser_mul(dGs[s], ser_inv(Gs[s])), base)
            H[s] = c * (P2[:, s] * P2[:, j] * Q[p - 1]).sum()
    # j = j: second derivative of G(X_j t) in X_j is t^2 G''
    ddg = np.array([(k + 2) * (k + 1) / factorial(k + 2) ** 2 for k in range(K + 1)])
    yj = y[S1.index(j)]
    Xj = yj * P2[:, j]
    Q = ser_mul(ser_mul(ddg[:, None] * Xj[None] ** pw, ser_inv(Gs[j])), F)
    H[j] = c * (P2[:, j] ** 2 * Q[p - 1]).sum()
    return H


# finite-difference test of hess_col on a small example
nx = 7
Q0, _ = np.linalg.qr(rng.normal(size=(nx, nx)))
P2 = Q0 ** 2
for p in (1, 2, 3):
    def Z1(I):
        F = np.zeros((p + 2, nx)); F[0] = 1
        for n in range(nx):
            F = ser_mul(F, G(p + 1)[:, None] * (I[n] * P2[:, n])[None] ** np.arange(p + 2)[:, None])
        return factorial(p + 1) ** 2 / (p + 1) * F[p + 1].sum()
    I = np.zeros(nx); I[[1, 3, 4]] = (0.7, 1.1, 0.4)
    H = hess_col(P2, [1, 3, 4], [0.7, 1.1, 0.4], 3, p)
    e = 1e-3
    for n in range(nx):
        d = np.zeros(nx); d[n] = e
        f = np.zeros(nx); f[3] = e
        fd = (Z1(I + d + f) - Z1(I + d - f) - Z1(I - d + f) + Z1(I - d - f)) / (4 * e * e)
        assert abs(fd - H[n]) < 1e-4 * abs(H[n]) + 1e-6, (p, n, fd, H[n])
print("   second derivatives agree with finite differences")


def worst(P2, S, xc, p, a, trials):
    """exact minimum over k, n, m, s_1, s_2 of the left side of (2.2) (Z_1 only) / (p tau_j |k_j| eta_j^{p-1})"""
    best, info = 9., None
    for _ in range(trials):
        size = rng.integers(1, len(S) + 1)
        S1 = sorted(rng.choice(len(S), size, replace=False))
        S1 = [S[i] for i in S1]
        eta = np.exp(-4 * a * np.abs(xc[S1]))
        y = eta * (1 + rng.random(size))
        for j in S1:
            H = hess_col(P2, S1, y, j, p)
            i = S1.index(j)
            tau = (P2[:, j] ** (p + 1)).sum()
            sumS = sum(abs(H[s]) for s in S1 if s != j)
            out = np.delete(H, S1)
            # |k_j| = 1 is the worst case for the terms with n, m; n = m allowed
            val = (H[j] - sumS - 2 * out.max()) / (p * tau * eta[i] ** (p - 1))
            if val < best:
                best, info = val, (len(S1), int(xc[j]), round(P2[:, j].max(), 3), round(2 * out.max() / H[j], 3), round(sumS / H[j], 5))
    return best, info


print("1. minimum of the left side of (2.2) for Z_1 / (p|lam| tau_j|k_j|eta_j^{p-1})  [text: >= 1/2-3/32 = 0.406]")
for eps in (0.1, 0.25):
    for p in (1, 2, 3):
        L = 1601
        V = rng.random(L)
        w, U = eigh_tridiagonal(V, np.full(L - 1, eps))
        P2 = U ** 2
        xc = P2.argmax(0) - L // 2
        T = P2.T @ P2 ** p
        tau = np.diag(T).copy()
        np.fill_diagonal(T, 0)
        dom = np.where(4 * (p + 1) * T.max(0) <= tau)[0]
        thp = 1 / (200 * 3 ** p * factorial(p + 1))
        good = (P2[:, dom].max(0) >= 1 - thp).sum()
        S = []
        for n in dom[np.argsort(np.abs(xc[dom]))]:
            if abs(xc[n]) >= (20 if not S else 2 * abs(xc[S[-1]])) and abs(xc[n]) < L // 2 - 20:
                S.append(int(n))
        v, info = worst(P2, S, xc, p, 0.001, 30)
        print("  V uniform, eps=%.2f p=%d: %d dominant (%d good), S at %s, psi_max^2 %s: min = %.3f (|S'|, x_j, psi_j(x_j)^2, share n+m, share S') = %s"
              % (eps, p, len(dom), good, [int(xc[n]) for n in S], [round(float(P2[:, n].max()), 2) for n in S], v, info))
        assert v >= 0.5 - 3 / 32
for eps, N, places in ((1.0, 90, (-100, 300, -900)), (2.0, 200, (210, -650, 1500))):
    for p in (1, 2, 3):
        L = 2 * 1900 + 1
        c = L // 2
        V = rng.random(L)
        for q in places:
            V[c + q - N:c + q + N + 1] = 0
            V[c + q] = 1
        w, U = eigh_tridiagonal(V, np.full(L - 1, eps))
        P2 = U ** 2
        xc = P2.argmax(0) - c
        S = []
        for q in places:
            s = int(P2[c + q].argmax())
            Tn = (P2 * P2[:, [s]] ** p).sum(0)
            tau = Tn[s]
            Tn[s] = 0
            assert 4 * (p + 1) * Tn.max() <= tau
            S.append(s)
        v, info = worst(P2, S, xc, p, 0.0005, 12)
        print("  planted, eps=%.1f p=%d: S at %s, psi_max^2 %s: min = %.3f, %s"
              % (eps, p, [int(xc[n]) for n in S], [round(float(P2[:, n].max()), 3) for n in S], v, info))
        assert v >= 0.5 - 3 / 32

print("2. p = 1: modes that are not dominant (V uniform, box 1601): fraction with T_jj - 2T_nj - 2T_mj < 0 for some n, m (sign lost)")
for eps in (0.1, 0.25, 0.5, 1.0):
    L = 1601
    w, U = eigh_tridiagonal(rng.random(L), np.full(L - 1, eps))
    P2 = U ** 2
    T = P2.T @ P2
    d = np.diag(T).copy()
    np.fill_diagonal(T, 0)
    top = T.max(0)
    dom = 8 * top <= d
    lost = 4 * top > d                    # n = m allowed
    lost2 = 2 * np.sort(T, axis=0)[-2:].sum(0) > d
    print("  eps=%.2f: dominant %.3f, sign kept but not dominant %.3f, sign lost %.3f (with n != m only: %.3f)"
          % (eps, dom.mean(), (~dom & ~lost).mean(), lost.mean(), lost2.mean()))
print("OK")
