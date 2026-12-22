# Numerical tests of the quantitative steps of Section 2 and of Lemma 4.1 (independent of the constructor's scripts).
# A. Abstract part of Theorem 2 (Steps 2-4) with random matrices:
#    A1 ||Phi||^2 = || int_0^oo e^{-2 Lam t} e^{itH} F e^{-itH} dt || <= 2 sup_lambda ||F^{1/2}(H - lambda - i Lam)^{-1}F^{1/2}||   (Step 3)
#    A2 ||U_1(t) - U_2(t)|| <= 2 e^{2 Lam T} max_i sup_lambda || |F|^{1/2}(H_i - lambda - i Lam)^{-1}|F|^{1/2} ||, F = V_1 - V_2, 0 <= t <= T   (Step 4)
#    A3 formula G = G0 - G0 v sig (1 + v G0 v sig)^{-1} v G0 and the bound (2.2)                                                       (Step 2)
# B. Inequality (2.1) on T^2 with p_0 = 2 (K_2(2)^4 <= 3): lower bounds for ||(H_0 - z)^{-1}||_{q' -> q} by the nonlinear power method,
#    against the explicit constant C_1 = 2^th (6K^2)^{1-th}/(1 - 2^{-th}).
# C. Lemma 4.1 in the dual form without smoothness: sup{ ||f||_q^2/||f||^2 : f in Ran 1_I(H_0) } / M^{1-theta}, q = 2(d+2)/d, 1-theta = d/(d+2),
#    must grow slower than every power of N. Here d = 2 (q = 4) and d = 3 (q = 10/3).
import math
import numpy as np

rng = np.random.default_rng(5)


def opn(M):
    return np.linalg.norm(M, 2)


def sup_res(H, S, Lam):
    """sup over real lambda of ||S (H - lambda - i Lam)^{-1} S|| on a fine grid (a lower bound for the sup: makes the test harder to pass)"""
    ev, U = np.linalg.eigh(H)
    B = S @ U
    grid = np.concatenate([ev, (ev[1:] + ev[:-1]) / 2, np.linspace(ev[0] - 3, ev[-1] + 3, 120)])
    return max(opn((B / (ev - l - 1j * Lam)) @ B.conj().T) for l in grid)


print("A. random matrices")
worst1 = worst2 = worst3 = 0
for trial in range(60):
    n = int(rng.integers(3, 26))
    H0 = np.diag(np.sort(rng.integers(0, 30, n)).astype(float))
    scale = 10 ** rng.uniform(-2, 1.5)

    def pot():
        # multiplication operators in a random orthonormal "position" basis
        return scale * rng.standard_normal(n) * (rng.random(n) < rng.uniform(0.2, 1))
    Q, _ = np.linalg.qr(rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)))
    d1, d2 = pot(), pot()
    V1, V2 = (Q * d1) @ Q.conj().T, (Q * d2) @ Q.conj().T
    F = d1 - d2
    S = (Q * np.sqrt(abs(F))) @ Q.conj().T
    Fabs = (Q * abs(F)) @ Q.conj().T
    Lam = 10 ** rng.uniform(-1, 1)
    H1, H2 = H0 + V1, H0 + V2
    ev, U = np.linalg.eigh(H1)
    G = (U.conj().T @ Fabs @ U) / (2 * Lam - 1j * (ev[:, None] - ev[None, :]))
    s1, s2 = sup_res(H1, S, Lam), sup_res(H2, S, Lam)
    if s1 > 0:
        worst1 = max(worst1, opn(G) / (2 * s1))
    T = 1 / (2 * Lam)
    ev2, U2 = np.linalg.eigh(H2)
    m = 0
    for t in np.linspace(0, T, 40):
        m = max(m, opn((U * np.exp(-1j * t * ev)) @ U.conj().T - (U2 * np.exp(-1j * t * ev2)) @ U2.conj().T))
    worst2 = max(worst2, m / (2 * math.e * max(s1, s2)))
    # A3
    z = rng.uniform(0, 30) + 1j * Lam
    v, sig = np.sqrt(abs(d1)), np.sign(d1)
    vM, sM = (Q * v) @ Q.conj().T, (Q * sig) @ Q.conj().T
    G0 = np.linalg.inv(H0 - z * np.eye(n))
    GG = np.linalg.inv(H1 - z * np.eye(n))
    K0 = np.eye(n) + vM @ G0 @ vM @ sM
    worst3 = max(worst3, opn(GG - (G0 - G0 @ vM @ sM @ np.linalg.inv(K0) @ vM @ G0)) / opn(GG))
print(f"  A1 max of LHS/RHS = {worst1:.4f} (<= 1 required);  A2 max of LHS/RHS = {worst2:.4f} (<= 1 required);  A3 max relative error of the resolvent formula = {worst3:.1e}")
assert worst1 <= 1 + 1e-9 and worst2 <= 1 + 1e-9 and worst3 < 1e-7


def lp(u, p):
    return np.mean(np.abs(u) ** p) ** (1 / p)


def power_norm(mult, grid, q, iters, starts):
    """lower bound for ||m(D)||_{L^{q'} -> L^q} on T^d (normalized measure), duality map iteration"""
    d = mult.ndim
    qq = q / (q - 1)
    best = 0
    for g in starts:
        g = g / lp(g, qq)
        old = 0
        for it in range(iters):
            u = np.fft.ifftn(mult * np.fft.fftn(g))
            val = lp(u, q)
            w = np.abs(u) ** (q - 2) * u
            h = np.fft.ifftn(mult.conj() * np.fft.fftn(w))
            g = np.abs(h) ** (q - 2) * h
            g = g / lp(g, qq)
            if it > 5 and abs(val - old) < 1e-7 * val:
                break
            old = val
        best = max(best, val)
    return best


print("B. (2.1) on T^2, p_0 = 2, K^2 = 3^{1/2}")
Gd, B = 100, 38
k = np.fft.fftfreq(Gd, 1.0 / Gd)
k2 = k[:, None] ** 2 + k[None, :] ** 2
mask = (np.abs(k[:, None]) <= B) & (np.abs(k[None, :]) <= B)
xx = 2 * np.pi * np.arange(Gd) / Gd
for p in (2.5, 3.0, 4.0, 8.0):
    th = 1 - 2 / p
    q = 2 * p / (p - 1)
    C1 = 2 ** th * (6 * 3 ** 0.5) ** (1 - th) / (1 - 2 ** (-th))
    res = []
    for x in (0, 25, 65.5, 325, 1105):
        for y in (1, 3, 10, 30, 100):
            mult = np.where(mask, 1 / (k2 - x - 1j * y), 0)
            starts = [np.fft.ifftn(np.where(mask & (np.abs(k2 - x) <= 2 * y), 1.0, 0.0)) * Gd ** 2 + 1e-9]
            starts.append(np.fft.ifftn(mask * (rng.standard_normal((Gd, Gd)) + 1j * rng.standard_normal((Gd, Gd))) * (np.abs(k2 - x) <= 3 * y)) * Gd + 1e-9)
            res.append((power_norm(mult, Gd, q, 60, starts) * y ** th, x, y))
    top = max(res)
    print(f"  p={p}: theta={th:.3f} q={q:.3f}  max over z of ||(H_0-z)^-1||_(q'->q) |Im z|^theta >= {top[0]:.4f} (x={top[1]}, y={top[2]});  C_1 = {C1:.2f};  within bound: {top[0] <= C1}")
    assert top[0] <= C1

print("C. sup ||f||_q^2/||f||_2^2 over Ran 1_I(H_0), I = M consecutive integers, divided by M^{d/(d+2)}")
for d, Gd, x0s in [(2, 128, (0, 25, 325, 725, 1105)), (3, 54, (0, 26, 89, 146, 194))]:
    q = 2 * (d + 2) / d
    k = np.fft.fftfreq(Gd, 1.0 / Gd)
    k2 = sum(np.meshgrid(*([k ** 2] * d), indexing="ij"))
    for M in (1, 4, 16, 64):
        line = []
        for x0 in x0s:
            I = (k2 >= x0) & (k2 < x0 + M)
            if not I.any() or (x0 + M) > (Gd * 0.3) ** 2:
                line.append("   -  ")
                continue
            mult = I.astype(complex)      # projection P = P P^*: ||P||_{q' -> q} = ||P||_{2 -> q}^2
            starts = [np.fft.ifftn(mult) * Gd ** d + 1e-12, np.fft.ifftn(mult * (rng.standard_normal(k2.shape) + 1j * rng.standard_normal(k2.shape))) * Gd ** (d / 2) + 1e-12]
            line.append(f"{power_norm(mult, Gd, q, 40, starts) / M ** (d / (d + 2)):.3f}")
        print(f"  d={d} q={q:.3f} M={M:3d}: windows starting at {x0s}: {line}")
