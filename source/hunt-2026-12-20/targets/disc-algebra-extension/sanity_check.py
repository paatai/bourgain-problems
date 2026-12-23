"""Numerical sanity check of the objects in Section 2 of CONSTRUCTOR.md.

Nothing here is used in the proof. It checks
 (1) the Fourier coefficients and the L^1 norm of rho (Lemma B),
 (2) the boundedness of ||diag(x) G||^2 / (max|x_s|^2 + sum|x_s|^2/N) for Gaussian G, by a local search for the worst x (Lemma A),
 (3) ||u_n^0(f)|| for f in A versus ||U_0(F)|| for the obvious extension U_0(f) = diag(rho*f) G and the test function F of Step 2 (c),
 (4) the identity E(u_n^0(f))_s = (rho*f)(s) and the two bounds for E.
"""
import numpy as np

rng = np.random.default_rng(1)


def kernel(n, M):
    x = 2 * np.pi * np.arange(M) / M
    kappa = n ** (-0.25)
    g1 = np.ones(M)
    g2 = np.ones(M)
    F = np.ones(M, dtype=complex)
    for j in range(1, n + 1):
        g1 *= 1 + kappa * np.cos(4 ** j * x)
        g2 *= 1 + kappa * np.sin(4 ** j * x)
        F *= 1 + 1j / np.sqrt(n) * np.cos(4 ** j * x)
    rho = g1 - 1j * g2 - (1 - 1j)
    return kappa, rho, F


def coeffs(f):
    return np.fft.fft(f) / len(f)


def check_kernel(n):
    D = sum(4 ** j for j in range(1, n + 1))
    M = 4 * D + 1
    kappa, rho, F = kernel(n, M)
    c = coeffs(rho)
    pos = np.array([4 ** j for j in range(1, n + 1)])
    print(f"n={n}: ||rho||_1={np.mean(np.abs(rho)):.3f} (<=4), max|rhohat(4^j)|={np.max(np.abs(c[pos])):.1e} (0), "
          f"max|rhohat(-4^j)-kappa|={np.max(np.abs(c[-pos] - kappa)):.1e} (0), "
          f"max_(k>=0)|rhohat|={np.max(np.abs(c[:D + 1])):.4f} (<= kappa^2/2 = {kappa ** 2 / 2:.4f}), "
          f"||F||_inf={np.max(np.abs(F)):.3f} (<= {np.exp(0.5):.3f}), "
          f"max|Fhat(-4^j)-i/(2sqrt n)|={np.max(np.abs(coeffs(F)[-pos] - 0.5j / np.sqrt(n))):.1e}")


def gaussian_rows(n, N):
    G = rng.standard_normal((n * N, N)) + 1j * rng.standard_normal((n * N, N))
    return G / np.linalg.norm(G, axis=1, keepdims=True)


def worst_ratio(G, k, tries=6, iters=60):
    """local maximisation of ||G_F||^2 over |F| = k (alternate top singular vector / best k rows)"""
    m, N = G.shape
    best = 0.0
    for _ in range(tries):
        h = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        val = 0.0
        for _ in range(iters):
            F = np.argsort(-np.abs(G @ h) ** 2)[:k]
            _, s, vh = np.linalg.svd(G[F], full_matrices=False)
            h = vh[0].conj()
            if s[0] ** 2 <= val * (1 + 1e-9):
                break
            val = s[0] ** 2
        best = max(best, val)
    return best


def check_matrix(n, N):
    G = gaussian_rows(n, N)
    out = []
    for k in sorted({1, 2, N // 8, N // 4, N // 2, N, 2 * N, 4 * N, n * N // 2, n * N}):
        if 1 <= k <= n * N:
            out.append((k, round(worst_ratio(G, k) / (1 + k / N), 2)))
    print(f"n={n}, N={N}: ||G_F||^2/(1+|F|/N), local search over |F|=k: {out};  L_n = {16 * np.log(2 * np.e * n) + 96:.0f}")


def check_operator(n, N):
    D = sum(4 ** j for j in range(1, n + 1))
    m = n * N
    assert m > 2 * D
    kappa, rho, F = kernel(n, m)
    c = coeffs(rho)
    G = gaussian_rows(n, N)

    def conv(f):
        return np.fft.ifft(np.fft.fft(f) * c)

    worst = 0.0
    x = 2 * np.pi * np.arange(m) / m
    for trial in range(8):
        # analytic polynomials of degree <= D with sup norm about 1: random ones and Blaschke-type/exponential ones
        a = np.zeros(m, dtype=complex)
        if trial < 3:
            a[: D + 1] = rng.standard_normal(D + 1) + 1j * rng.standard_normal(D + 1)
        elif trial < 6:
            a[[4 ** j for j in range(1, n + 1)]] = np.exp(2j * np.pi * rng.random(n))
        else:
            freq = [sum(e) for e in zip(*[[0] * 1])]
            a[[4 ** i + 4 ** j for i in range(1, n + 1) for j in range(1, i)]] = 1.0
        f = np.fft.ifft(a) * m
        f /= np.max(np.abs(f))
        y = conv(f)
        b = y[:, None] * G
        worst = max(worst, np.linalg.norm(b, 2))
        Eb = np.einsum("sa,sa->s", b, G.conj())
        assert np.allclose(Eb, y)
        assert np.linalg.norm(Eb) <= np.sqrt(N) * np.linalg.norm(b, 2) * (1 + 1e-9)
    yF = conv(F) / np.max(np.abs(F))
    print(f"n={n}, N={N}, m={m}: max ||u(f)|| over a few f in A, ||f||<=1: {worst:.3f};  "
          f"obvious extension at F/||F||: {np.linalg.norm(yF[:, None] * G, 2):.3f}")


if __name__ == "__main__":
    for n in (2, 3, 4, 6, 8):
        check_kernel(n)
    for n, N in ((4, 60), (16, 60), (64, 40)):
        check_matrix(n, N)
    check_operator(3, 60)
    check_operator(4, 180)
