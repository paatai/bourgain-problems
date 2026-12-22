"""Referee check of Step 1 and of two explicit extensions.

(1) ||diag(rho*f) G|| for many f in A with ||f||_inf <= 1 (sup norm taken on a grid 16 times finer than the degree):
    random polynomials, lacunary ones, products of Blaschke factors, exponentials e^{i t Re-type g}, and a local ascent.
    These are lower bounds for ||u_n^0|_A||; Step 1 claims the upper bound (16.25 L_n)^{1/2}.
(2) The identity E(u_n^0(f))_s = (rho*f)(s), the two bounds of (2.3), and the sampling identity of Step 1.
(3) The two natural extensions: f -> diag(rho*f)G has norm >= kappa ||G|| (take f = z^{-4^j}), and f -> diag(P_+rho*f)G has
    norm >= ||P_+rho||_1 (parts (a),(b) of Step 2). Both must grow if the claim is right.
"""
import sys
import numpy as np

rng = np.random.default_rng(7)


def rho_hat(n, M, base=4):
    kap = n ** -0.25
    x = 2 * np.pi * np.arange(M) / M
    a = np.ones(M)
    b = np.ones(M)
    for j in range(1, n + 1):
        a *= 1 + kap * np.cos(base ** j * x)
        b *= 1 + kap * np.sin(base ** j * x)
    return kap, np.fft.fft(a - 1j * b - (1 - 1j)) / M


def test(n, N):
    D = sum(4 ** j for j in range(1, n + 1))
    m = n * N
    assert m > 2 * D
    kap, c = rho_hat(n, m)
    G = rng.standard_normal((m, N)) + 1j * rng.standard_normal((m, N))
    G /= np.linalg.norm(G, axis=1, keepdims=True)
    K = 16

    def sup(a):                                       # a = coefficients 0..D of an analytic polynomial
        return np.abs(np.fft.ifft(np.concatenate([a, np.zeros(K * D - len(a))])) * K * D).max()

    def y_of(a):
        full = np.zeros(m, dtype=complex)
        full[:D + 1] = a * c[:D + 1]
        return np.fft.ifft(full) * m                  # (rho*f)(s), s in S

    def opnorm(y):
        B = y[:, None] * G
        w, V = np.linalg.eigh(B.conj().T @ B)
        return np.sqrt(w[-1]), V[:, -1]

    def truncate(vals):                               # boundary values on K*D points -> Fejer-type analytic polynomial
        a = np.fft.fft(vals) / len(vals)
        k = np.arange(D + 1)
        return a[:D + 1] * (1 - k / (D + 1))

    x = 2 * np.pi * np.arange(K * D) / (K * D)
    z = np.exp(1j * x)
    best = {}
    cand = []
    for _ in range(25):
        cand.append(("random", rng.standard_normal(D + 1) + 1j * rng.standard_normal(D + 1)))
        a = np.zeros(D + 1, dtype=complex)
        a[[4 ** i + 4 ** j for i in range(1, n + 1) for j in range(1, i)]] = np.exp(2j * np.pi * rng.random(n * (n - 1) // 2))
        cand.append(("second order", a))
        B = np.ones_like(z)
        for _ in range(rng.integers(1, 12)):
            w = np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
            B = B * (z - w) / (1 - np.conj(w) * z)
        cand.append(("Blaschke", truncate(B)))
        g = sum(rng.standard_normal() * z ** (4 ** j) for j in range(1, n + 1))
        cand.append(("exponential", truncate(np.exp(1j * rng.uniform(0.2, 2) * g - np.abs(rng.uniform(0.2, 2) * g).max()))))
    for name, a in cand:
        a = a / sup(a)
        y = y_of(a)
        v, _ = opnorm(y)
        Eb = np.einsum("sa,sa->s", y[:, None] * G, G.conj())
        assert np.allclose(Eb, y)
        assert np.linalg.norm(y) <= np.sqrt(N) * v * (1 + 1e-9) and np.abs(y).max() <= v * (1 + 1e-9)
        assert np.isclose((np.abs(y) ** 2).mean(), (np.abs(a * c[:D + 1]) ** 2).sum())       # sampling at S
        assert (np.abs(y) ** 2).sum() / N <= 0.25 * (1 + 1e-9)
        best[name] = max(best.get(name, 0), v)
    # crude ascent: gradient step on coefficients, renormalise by the sup norm
    a = max(((opnorm(y_of(q / sup(q)))[0], i) for i, (_, q) in enumerate(cand)))[1]
    a = cand[a][1] / sup(cand[a][1])
    val, h = opnorm(y_of(a))
    step = 1.0
    for _ in range(60):
        y = y_of(a)
        wts = np.abs(G.conj() @ h) ** 2
        grad = np.fft.fft(y * wts)[:D + 1] * np.conj(c[:D + 1])
        t = a + step * grad / (np.linalg.norm(grad) + 1e-300) * np.linalg.norm(a)
        t = t / sup(t)
        nv, nh = opnorm(y_of(t))
        if nv > val:
            a, val, h = t, nv, nh
        else:
            step /= 2
    L = 16 * np.log(2 * np.e * n) + 96
    print(f"n={n} N={N} m={m}: lower bounds for ||u_n^0|_A||: " + ", ".join(f"{k} {v:.3f}" for k, v in best.items()) +
          f", ascent {val:.3f}; claimed upper bound {np.sqrt(16.25*L):.1f}; kappa*||G|| = {kap*np.linalg.norm(G,2):.3f}")
    sys.stdout.flush()


for n, N in ((2, 25), (3, 60), (4, 175), (5, 560)):
    test(n, N)
print("extension by the Riesz projection of rho: ||P_+rho||_1 (quadrature), and ||rho||_1")
for n in range(1, 11):
    D = sum(4 ** j for j in range(1, n + 1))
    M = 4 * D
    kap, c = rho_hat(n, M)
    p = c.copy()
    p[D + 1:] = 0
    print(f"  n={n}: ||P_+rho||_1={np.abs(np.fft.ifft(p)*M).mean():.4f}  ||rho||_1={np.abs(np.fft.ifft(c)*M).mean():.4f}  n^(1/4)={n**.25:.4f}")
    sys.stdout.flush()
