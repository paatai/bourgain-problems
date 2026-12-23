"""Referee's adversarial search against Corollary 1.1 (elementary tensors). Not used in any proof.

Quantity minimised:   R = E || sum eps_j a_j (x) b_j ||  /  ( sum ||a_j||^2 ||b_j||^2 )^{1/2}
with a_j, b_j polynomials of degree < D in e^{-ix}, e^{-iy}.  Corollary 1.1 says R >= 1/C, C absolute.
Trivial facts: R >= n^{-1/2};  scalars give R = 1/sqrt 2 = 0.7071 (Szarek).

Norms: ||f||_* = min { mean |F| : F^(-m,-n) = f^(-m,-n) for 0 <= m,n < N/2 } on an N x N grid
(functional on the polynomials of degree < N/2, sup norm over the grid).  The minimum is computed by
iteratively reweighted least squares; the dual polynomial g gives a certified lower bound
Re <f,g>/max|g|, the function F a certified upper bound.  For the gradient the dual g is used.
"""
import sys, time
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)


class Norm:
    def __init__(self, D, N, dim):
        self.H, self.N, self.dim, self.D = N // 2, N, dim, D
        k = np.arange(self.H)
        d = (k[None, :] - k[:, None]) % N            # m' - m
        if dim == 1:
            self.idx = d
        else:
            H = self.H
            dm = np.broadcast_to(d[:, None, :, None], (H, H, H, H)).reshape(H * H, H * H)
            dn = np.broadcast_to(d[None, :, None, :], (H, H, H, H)).reshape(H * H, H * H)
            self.idx = dm * N + dn
        self.size = self.H**dim

    def __call__(self, b, iters=60, tol=1e-3):
        """b: (batch, H) or (batch, H, H) coefficients f^(-m[, -n]). Returns upper, lower, g."""
        B = b.shape[0]
        N, H, dim = self.N, self.H, self.dim
        axes = tuple(range(1, dim + 1))
        rhs = b.reshape(B, self.size)
        w = np.ones((B,) + (N,) * dim)
        for it in range(iters):
            wh = np.fft.fftn(w, axes=axes) / N**dim          # w^(k) = mean w e^{-ikx}
            T = wh.reshape(B, -1)[:, self.idx]
            T = T + 1e-13 * np.einsum("bii->b", T).real[:, None, None] / self.size * np.eye(self.size)
            gc = np.linalg.solve(T, rhs[..., None])[..., 0]  # conj(g) coefficients
            pad = np.zeros((B,) + (N,) * dim, complex)
            pad[(slice(None),) + (slice(0, H),) * dim] = np.conj(gc).reshape((B,) + (H,) * dim)
            g = np.fft.ifftn(pad, axes=axes) * N**dim        # g(x) = sum g_m e^{imx}
            ag = np.abs(g)
            up = np.mean(w * ag, axis=axes)
            mx = ag.max(axis=axes)
            pair = np.sum(rhs * np.conj(gc), axis=1).real    # Re sum f^ g^
            lo = pair / mx
            if np.all(up - lo <= tol * up):
                break
            w = w * ag
            w = np.maximum(w, 1e-9 * w.max(axis=axes, keepdims=True))
        gcoef = np.conj(gc) / mx[:, None]
        return up, lo, gcoef.reshape((B,) + (H,) * dim)


def signs(n):
    m = 2 ** (n - 1)
    s = np.ones((m, n))
    for j in range(1, n):
        s[:, j] = 1 - 2 * ((np.arange(m) >> (j - 1)) & 1)
    return s


def value(A, Bm, n1, n2, grad=False, iters=200, tol=2e-3):
    """A, Bm: (n, D) complex."""
    n, D = A.shape
    H1, H2 = n1.H, n2.H
    S = signs(n)
    Ap = np.zeros((n, H1), complex); Ap[:, :D] = A
    Bp = np.zeros((n, H1), complex); Bp[:, :D] = Bm
    f = np.einsum("sj,jm,jk->smk", S, Ap, Bp)
    up, lo, g = n2(f, iters=iters, tol=tol)
    ua, la, ga = n1(Ap, iters=600, tol=1e-5)
    ub, lb, gb = n1(Bp, iters=600, tol=1e-5)
    num = up.mean()          # certified upper bound for the numerator, lower bounds la, lb for the denominator
    den2 = np.sum(la**2 * lb**2)
    R = num / np.sqrt(den2)
    if not grad:
        return lo.mean() / np.sqrt(np.sum(ua**2 * ub**2)), R      # certified interval for R on this grid
    # d num: Re sum dA[j,m] * mean_s S[s,j] sum_k g[s,m,k] Bp[j,k]
    GA = np.einsum("sj,smk,jk->jm", S, g, Bp) / S.shape[0]
    GB = np.einsum("sj,smk,jm->jk", S, g, Ap) / S.shape[0]
    dA = GA / num - (la * lb**2)[:, None] * ga / den2
    dB = GB / num - (lb * la**2)[:, None] * gb / den2
    return R, dA[:, :D], dB[:, :D]


def optimise(A, Bm, n1, n2, maxiter, tmax):
    n, D = A.shape
    t0 = time.time()

    def unpack(v):
        v = v.reshape(4, n, D)
        return v[0] + 1j * v[1], v[2] + 1j * v[3]

    def fun(v):
        a, b = unpack(v)
        R, dA, dB = value(a, b, n1, n2, grad=True)
        # d log R = Re sum dA * GA  =>  gradient in (re, im) = (Re GA, -Im GA)
        gr = np.stack([dA.real, -dA.imag, dB.real, -dB.imag]).ravel()
        return np.log(R), gr

    class Stop(Exception):
        pass

    best = [np.inf, None]

    def fun2(v):
        val, gr = fun(v)
        if val < best[0]:
            best[0], best[1] = val, v.copy()
        if time.time() - t0 > tmax:
            raise Stop
        return val, gr

    v0 = np.stack([A.real, A.imag, Bm.real, Bm.imag]).ravel()
    try:
        minimize(fun2, v0, jac=True, method="L-BFGS-B", options={"maxiter": maxiter, "maxcor": 20})
    except Stop:
        pass
    a, b = unpack(best[1])
    return np.exp(best[0]), a, b


def start(kind, n, D):
    if kind == "random":
        A = rng.normal(size=(n, D)) + 1j * rng.normal(size=(n, D))
        B = rng.normal(size=(n, D)) + 1j * rng.normal(size=(n, D))
    elif kind == "characters":
        A = 0.05 * (rng.normal(size=(n, D)) + 1j * rng.normal(size=(n, D)))
        B = 0.05 * (rng.normal(size=(n, D)) + 1j * rng.normal(size=(n, D)))
        A[np.arange(n), rng.permutation(max(n, D))[:n] % D] += 1
        B[np.arange(n), rng.permutation(max(n, D))[:n] % D] += 1
    elif kind == "packets":            # localised in x and y, random carrier and width
        def pk():
            c, L, t = rng.integers(0, D), rng.uniform(0.5, D), rng.uniform(0, 2 * np.pi)
            m = np.arange(D)
            return np.exp(-((m - c) / L) ** 2 + 1j * m * t)
        A = np.array([pk() for _ in range(n)])
        t = rng.uniform(0, 2 * np.pi)
        B = np.array([pk() for _ in range(n)])
    elif kind == "diagonal":           # same points in x and y, frequencies reversed
        m = np.arange(D)
        th = 2 * np.pi * np.arange(n) / n
        A = np.exp(1j * th[:, None] * m[None, :])
        B = np.exp(-1j * th[:, None] * m[None, :])
        A = A + 0.05 * rng.normal(size=A.shape)
        B = B + 0.05 * rng.normal(size=B.shape)
    return A, B


if __name__ == "__main__":
    # self-test of the norms: characters have norm 1; point masses (all coefficients 1) have norm 1 on the grid
    n1, n2 = Norm(6, 12, 1), Norm(6, 12, 2)
    e = np.zeros((2, 6), complex); e[0, 3] = 1; e[1, :] = 1
    print("self-test 1D norms (expected 1, 1):", [np.round(v, 5) for v in n1(e, 400, 1e-7)[:2]])
    f = np.einsum("m,k->mk", e[1], e[0])[None]
    print("self-test 2D norm of delta(x) e^{-3iy} (expected 1):", [np.round(v, 5) for v in n2(f, 400, 1e-6)[:2]])
    # gradient test
    A, B = start("random", 3, 6)
    R, dA, dB = value(A, B, n1, n2, True, iters=3000, tol=1e-6)
    E = rng.normal(size=A.shape) + 1j * rng.normal(size=A.shape)
    h = 1e-2
    Rp = value(A + h * E, B, n1, n2, iters=3000, tol=1e-6)[1]; Rm = value(A - h * E, B, n1, n2, iters=3000, tol=1e-6)[1]
    print("gradient test:", (np.log(Rp) - np.log(Rm)) / (2 * h), "vs", np.sum(E * dA).real, flush=True)

    total = float(sys.argv[1]) if len(sys.argv) > 1 else 900
    results = {}
    D, N = 4, 16                       # degree < 4, test functions with frequencies 0..7, 16-point grids
    n1, n2 = Norm(D, N, 1), Norm(D, N, 2)
    kinds = ["random", "characters", "packets", "diagonal"]
    plan = [2, 3, 4, 5, 6]

    def baseline(A, tmax):
        """one-variable problem: min E||sum eps_j a_j||_E / (sum ||a_j||^2)^{1/2} (cotype 2 of E itself)"""
        n = A.shape[0]; S = signs(n)
        t1 = time.time(); best = [np.inf]
        def fun(v):
            a = (v[:n * D] + 1j * v[n * D:]).reshape(n, D)
            Ap = np.zeros((n, N // 2), complex); Ap[:, :D] = a
            up, lo, g = n1(S @ Ap, iters=400, tol=1e-4)
            ua, la, ga = n1(Ap, iters=600, tol=1e-5)
            num, den2 = up.mean(), np.sum(la**2)
            G = (S.T @ g / S.shape[0] / num - la[:, None] * ga / den2)[:, :D]
            val = np.log(num / np.sqrt(den2)); best[0] = min(best[0], val)
            if time.time() - t1 > tmax: raise StopIteration
            return val, np.concatenate([G.real.ravel(), -G.imag.ravel()])
        try:
            minimize(fun, np.concatenate([A.real.ravel(), A.imag.ravel()]), jac=True, method="L-BFGS-B", options={"maxiter": 200})
        except StopIteration:
            pass
        return np.exp(best[0])

    base = {}
    for n in plan:
        for rep in range(3):
            A, _ = start(kinds[rep % 3], n, D)
            base[n] = min(base.get(n, 9), baseline(A, 6))
        print(f"baseline (one variable, cotype 2 of E): n={n}: smallest ratio found {base[n]:.4f}", flush=True)

    i = 0
    t0 = time.time()
    while time.time() - t0 < total:
        n = plan[i % len(plan)]
        kind = kinds[(i // len(plan)) % len(kinds)]
        i += 1
        A, B = start(kind, n, D)
        R0 = value(A, B, n1, n2)[1]
        R, a, b = optimise(A, B, n1, n2, 200, 50)
        if n not in results or R < results[n][0]:
            results[n] = (R, a, b, kind)
        print(f"n={n} start={kind:10s} R: {R0:.4f} -> {R:.4f}   best for this n: {results[n][0]:.4f}"
              f"   (trivial lower bound {n**-0.5:.4f})", flush=True)
    print("\nBest families, certified interval for R on the same grid and (n <= 5) on a finer one:")
    for n in sorted(results):
        R, a, b, kind = results[n]
        out = []
        for NN in (16, 24):
            if NN == 24 and n > 5:
                continue
            m1, m2 = Norm(D, NN, 1), Norm(D, NN, 2)
            lo, up = value(a, b, m1, m2, iters=600, tol=1e-3)
            out.append(f"N={NN}: {lo:.4f} <= R <= {up:.4f}")
        print(f"n={n} ({kind}):", ";  ".join(out), flush=True)
    print("time", round(time.time() - t0), "s")
