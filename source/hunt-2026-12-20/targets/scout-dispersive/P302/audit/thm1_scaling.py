# Theorem 1, Steps 2 and 3, on T^2 with p = 1 (independent of the constructor's code/checks.py, which uses T^1).
# W = product of two Fejer kernels (W >= 0, int W dmu = 1, so ||W||_1 = 1), E a sum of two squares,
# a = ||P_E W P_E||, h = top eigenvector, c = 2 pi/(a T), L_m = m^2 (H_0 - E) + c W.
# Part A: exact diagonalisation of L_m in a truncated Fourier space; ||exp(-i(T/2)L_m)h - h|| against 2 and the
#         distance to exp(-i(T/2)ca)h against the bound (c/m^2)||W||_inf (2 + 2ct||W||_inf) of the Claim.
# Part B: the same in the ORIGINAL variables, V(x) = cW(mx) on T^2 with a bounded background V_0, by Strang splitting
#         with FFTs: no use of the intertwining relation or of L_m.
import numpy as np

rng = np.random.default_rng(1)


def fejer_hat(k, K):
    k = np.abs(k)
    return np.where(k <= K, 1 - k / (K + 1.0), 0.0)


def setup(E, K):
    r = int(np.sqrt(E)) + 1
    pts = np.array([(a, b) for a in range(-r, r + 1) for b in range(-r, r + 1) if a * a + b * b == E])
    D = pts[:, None, :] - pts[None, :, :]
    G = fejer_hat(D[..., 0], K) * fejer_hat(D[..., 1], K)
    w, U = np.linalg.eigh(G)
    return pts, w[-1], U[:, -1], (K + 1.0) ** 2  # sup W = (K+1)^2


print("Part A: truncated Fourier space |k|_inf <= B, exact diagonalisation")
for E, K, B in [(25, 6, 13), (65, 5, 16)]:
    pts, a, hc, Winf = setup(E, K)
    n = 2 * B + 1
    idx = lambda k: (k[..., 0] + B) * n + (k[..., 1] + B)
    ks = np.array([(i, j) for i in range(-B, B + 1) for j in range(-B, B + 1)])
    D = ks[:, None, :] - ks[None, :, :]
    W = fejer_hat(D[..., 0], K) * fejer_hat(D[..., 1], K)
    h = np.zeros(n * n)
    h[idx(pts)] = hc
    T = 0.1
    c = 2 * np.pi / (a * T)
    t = T / 2
    print(f"E={E} multiplicity={len(pts)} a={a:.4f} ||W||_inf={Winf:.0f} T={T} c=||V||_1={c:.3f} dim={n*n}")
    for m in [1, 2, 4, 8, 16, 32, 64, 128]:
        L = np.diag(m * m * ((ks ** 2).sum(1) - E).astype(float)) + c * W
        ev, U = np.linalg.eigh(L)
        v = U @ (np.exp(-1j * t * ev) * (U.T @ h))
        jump = np.linalg.norm(v - h)
        err = np.linalg.norm(v - np.exp(-1j * t * c * a) * h)
        bound = c / m ** 2 * Winf * (2 + 2 * c * t * Winf)
        print(f"  m={m:4d}  ||(U_V-U_0)Sh||={jump:.6f}   averaging error={err:.3e}  bound={bound:.3e}  m^2*err={err*m*m:.3f}  ok={err <= bound + 1e-9}")

print("Part B: original variables, V_0 + cW(m x), Strang splitting, grid N x N")


def evolve(u, V, k2, t, steps):
    dt = t / steps
    ph = np.exp(-1j * dt * k2)
    half = np.exp(-0.5j * dt * V)
    for _ in range(steps):
        u = half * u
        u = np.fft.ifft2(ph * np.fft.fft2(u))
        u = half * u
    return u


E, K = 25, 4
pts, a, hc, Winf = setup(E, K)
for m, N, steps in [(2, 96, 4000), (4, 144, 8000), (8, 256, 16000)]:
    x = 2 * np.pi * np.arange(N) / N
    X, Y = np.meshgrid(x, x, indexing="ij")
    f1 = lambda z: 1 + 2 * sum((1 - j / (K + 1.0)) * np.cos(j * z) for j in range(1, K + 1))
    T = 0.05
    c = 2 * np.pi / (a * T)
    V = c * f1(m * X) * f1(m * Y)
    V0 = 1.5 * np.sign(np.sin(X + 0.3)) + np.cos(2 * X - Y)   # bounded, discontinuous background, sup norm 2.5
    Sh = sum(hc[i] * np.exp(1j * m * (pts[i, 0] * X + pts[i, 1] * Y)) for i in range(len(pts)))
    q = np.fft.fftfreq(N, 1.0 / N)
    k2 = q[:, None] ** 2 + q[None, :] ** 2
    t = T / 2
    nrm = lambda u: np.sqrt(np.mean(np.abs(u) ** 2))
    out = []
    for bg in (0 * V0, V0):
        d1 = evolve(Sh.astype(complex), bg + V, k2, t, steps) - evolve(Sh.astype(complex), bg, k2, t, steps)
        d2 = evolve(Sh.astype(complex), bg + V, k2, t, steps // 2) - evolve(Sh.astype(complex), bg, k2, t, steps // 2)
        out.append((nrm(d1), nrm(d1 - d2)))
    print(f"  m={m} N={N} c={c:.2f} mean V={V.mean():.3f} (=c)  V_0=0: {out[0][0]:.5f} (step-halving change {out[0][1]:.1e})"
          f"   V_0 bounded: {out[1][0]:.5f} (change {out[1][1]:.1e});  2 t||V_0|| = {2*t*2.5:.3f}")
