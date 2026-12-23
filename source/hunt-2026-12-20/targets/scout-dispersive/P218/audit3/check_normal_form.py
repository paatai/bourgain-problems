# Auditor's own check of Lemma 4, (2.1)-(2.3), Proposition 5 and of the residual in Theorem C (iii). Floating point, one core.
# Method: coefficient tensors (not symbolic polynomials). Finite chain with N sites, hopping 1 (NOT small), V uniform in [-2,2],
# eigenbasis of H, P_{n,m} = lam/(p+1) sum_y prod psi, F_j = i P_j / Omega, Phi = Phi_1 o ... o Phi_J as numerically integrated time-one flows.
# Printed: the exact remainder R(v) = (Phi^*Y)(v) - X_{H_0}(v) - sum X_{Z_j}(v) and the exact residual of U for (NLS) at random times up to 10^6,
# for |v| ~ delta, and the exponents fitted between successive delta. Predicted exponent: 2(J+1)p+1.
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import itertools, math, sys
import numpy as np
from scipy.integrate import solve_ivp


def sym(T, r1, r2):
    out = np.zeros_like(T)
    for s in itertools.permutations(range(r1)):
        for t in itertools.permutations(range(r2)):
            out += np.transpose(T, list(s) + [r1 + i for i in t])
    return out / (math.factorial(r1) * math.factorial(r2))


def deg(F):
    return F.ndim // 2


def contract(F, vecs):
    # contract the leading axes of F with the vectors in vecs, one after the other
    for v in vecs:
        F = np.tensordot(v, F, axes=(0, 0))
    return F


def X(F, q):
    # X_F(q)_k = -i r sum F[n; k, m'] q_n conj(q_m')
    r = deg(F)
    T = np.moveaxis(F, r, -1)
    return -1j * r * contract(T, [q] * r + [np.conj(q)] * (r - 1))


def DX(F, q, w):
    r = deg(F)
    T = np.moveaxis(F, r, -1)
    a = r * contract(T, [w] + [q] * (r - 1) + [np.conj(q)] * (r - 1))
    b = 0
    if r > 1:
        b = (r - 1) * contract(T, [q] * r + [np.conj(w)] + [np.conj(q)] * (r - 2))
    return -1j * r * (a + b)


def bracket(G, F):
    # {G,F} = -i sum_k ( dG/dq_k dF/dqb_k - dG/dqb_k dF/dq_k )
    g, f = deg(G), deg(F)
    A = np.tensordot(G, F, axes=(0, f))          # n'(g-1) m'(g) n''(f) m''(f-1)
    A = np.transpose(A, list(range(0, g - 1)) + list(range(2 * g - 1, 2 * g - 1 + f)) + list(range(g - 1, 2 * g - 1)) + list(range(2 * g - 1 + f, 2 * g + 2 * f - 2)))
    B = np.tensordot(G, F, axes=(g, 0))          # n'(g) m'(g-1) n''(f-1) m''(f)
    B = np.transpose(B, list(range(0, g)) + list(range(2 * g - 1, 2 * g + f - 2)) + list(range(g, 2 * g - 1)) + list(range(2 * g + f - 2, 2 * g + 2 * f - 2)))
    return sym(-1j * g * f * (A - B), g + f - 1, g + f - 1)


def homological(G, E):
    # F, Z with {H_0,F}+G = Z
    r, N = deg(G), len(E)
    F = np.zeros_like(G); Z = np.zeros_like(G); mn = np.inf
    for idx in itertools.product(range(N), repeat=2 * r):
        n, m = idx[:r], idx[r:]
        if sorted(n) == sorted(m):
            Z[idx] = G[idx]
        else:
            om = sum(E[i] for i in n) - sum(E[i] for i in m)
            mn = min(mn, abs(om)); F[idx] = 1j * G[idx] / om
    return F, Z, mn


def flow(F, v, W=None):
    # time-one flow of X_F, and the image of the columns of W under D(flow)
    N = len(v); k = 0 if W is None else W.shape[1]

    def rhs(t, y):
        y = y.reshape(N, 1 + k); d = np.empty_like(y)
        d[:, 0] = X(F, y[:, 0])
        for j in range(k):
            d[:, 1 + j] = DX(F, y[:, 0], y[:, 1 + j])
        return d.ravel()
    y0 = v[:, None] if W is None else np.hstack([v[:, None], W])
    s = solve_ivp(rhs, (0, 1), y0.astype(complex).ravel(), method='DOP853', rtol=1e-13, atol=1e-22)
    y = s.y[:, -1].reshape(N, 1 + k)
    return y[:, 0], y[:, 1:]


def run(N, p, J, lam, seed, deltas, out):
    rng = np.random.default_rng(seed)
    V = rng.uniform(-2, 2, N)
    H = np.diag(V) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
    E, U = np.linalg.eigh(H)
    r = p + 1
    T = U.copy()                                   # sites x modes
    letters = 'abcdefgh'[:2 * r]
    P = np.einsum(','.join('y' + c for c in letters) + '->' + letters, *([U] * (2 * r)), optimize=True) * lam / (p + 1) + 0j
    ident = np.zeros((N, N), complex); np.fill_diagonal(ident, E)   # H_0 as a tensor with r = 1
    # direct test of Lemma 1: X_{H_0}+X_P against the equation in site variables
    q = rng.normal(size=N) + 1j * rng.normal(size=N); u = U @ q
    direct = U.T @ (-1j * (H @ u + lam * np.abs(u) ** (2 * p) * u))
    e1 = np.max(np.abs(X(ident, q) + X(P, q) - direct))
    # normal form: index i part of the vector field, i = 1..J, exactly as in Proposition 5
    parts = {1: P}; Zs = []; Fs = []; mins = []
    for j in range(1, J + 1):
        F, Z, mn = homological(parts.get(j), E)
        chk = np.max(np.abs(bracket(ident, F) + parts[j] - Z)); mins.append(mn)
        herm = np.max(np.abs(np.conj(np.transpose(F, list(range(deg(F), 2 * deg(F))) + list(range(deg(F))))) - F))
        new = {}

        def add(i, K):
            if i <= J:
                new[i] = new.get(i, 0) + K
        K = Z - parts[j]; i = j; fac = 1.0
        while i + j <= J:                           # (1/k!) ad^k H_0, k >= 2
            fac += 1; K = bracket(K, F) / fac; i += j; add(i, K)
        for g, G in [(a + 1, z) for a, z in enumerate(Zs)] + [(a, x) for a, x in parts.items() if a >= j]:
            if g > j:
                add(g, G)
            K = G; i = g; fac = 0.0
            while i + j <= J:
                fac += 1; K = bracket(K, F) / fac; i += j; add(i, K)
        Zs.append(Z); Fs.append(F); parts = new
        out('   step %d: |{H_0,F}+P-Z| = %.1e, reality of F: %.1e, smallest divisor %.4f' % (j, chk, herm, mn))
    out('   Lemma 1 against the equation in site variables: %.1e' % e1)

    def Y(q):
        return X(ident, q) + X(P, q)

    def Phi(v, W=None):
        for F in reversed(Fs):                      # Phi = Phi_1 o ... o Phi_J
            v, W = flow(F, v, W)
        return v, W

    def YJ0(v):
        return X(ident, v) + sum(X(Z, v) for Z in Zs)
    base = rng.normal(size=N) + 1j * rng.normal(size=N); base /= np.sum(np.abs(base))
    basis = np.hstack([np.eye(N), 1j * np.eye(N)]).astype(complex)
    prev = None
    for de in deltas:
        v = de * base
        ph, W = Phi(v, basis)
        A = np.vstack([W.real, W.imag]); b = Y(ph)
        s = np.linalg.solve(A, np.concatenate([b.real, b.imag])); pull = s[:N] + 1j * s[N:]
        R = np.sum(np.abs(pull - YJ0(v)))
        # frequencies at |v|^2 and the residual at random times
        om = (1j * YJ0(v) / v)
        im = np.max(np.abs(om.imag)); om = om.real
        res = 0
        for t in rng.uniform(0, 1e6, 6):
            Vt = v * np.exp(-1j * om * t)
            Q, dQ = Phi(Vt, (-1j * om * Vt)[:, None])
            res = max(res, np.sum(np.abs(dQ[:, 0] - Y(Q))))
        line = '   delta %.4f  |R(v)| = %.3e  sup_t residual of U = %.3e  Im Om = %.0e' % (de, R, res, im)
        if prev:
            line += '   exponents %.2f %.2f' % (math.log(prev[1] / R) / math.log(prev[0] / de), math.log(prev[2] / res) / math.log(prev[0] / de))
        out(line); prev = (de, R, res)


def main():
    def out(s):
        print(s); sys.stdout.flush()
    for (N, p, J, lam, seed, deltas) in [
        (6, 1, 1, 1.0, 11, [0.4, 0.2, 0.1, 0.05, 0.025]),
        (6, 1, 1, -1.0, 12, [0.4, 0.2, 0.1, 0.05, 0.025]),
        (6, 1, 2, 1.0, 11, [0.4, 0.2, 0.1, 0.05]),
        (6, 1, 2, -1.0, 12, [0.4, 0.2, 0.1, 0.05]),
        (4, 1, 3, 1.0, 13, [0.4, 0.2, 0.1]),
        (4, 2, 1, 1.0, 13, [0.8, 0.4, 0.2]),
    ]:
        out('N = %d, p = %d, J = %d, lam = %+.0f, seed %d: predicted exponent 2(J+1)p+1 = %d' % (N, p, J, lam, seed, 2 * (J + 1) * p + 1))
        run(N, p, J, lam, seed, deltas, out)


main()
