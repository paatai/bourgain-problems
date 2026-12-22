"""Floating point tests of Lemma 2 (with its decomposition) and of inequality (2) and Theorem A.  One core. Not a proof.

Part 1. Lemma 2 in one variable for beta_N(t) = (t^2 + N^-2)^(-1/2): ||beta||_1 ~ (log N)/pi, ||beta||_{1,inf} -> 1/pi.
   The ratio ||R beta||_p / (||beta||_{1,inf}^theta ||R beta||_q^(1-theta)) has an exact limit for N -> infinity (rescale t = y/N):
   P_+ (1+y^2)^(-1/2) = (1+y^2)^(-1/2) (1/2 + i arcsinh(y)/pi).  If one exponent in Lemma 2 were wrong, the ratio would tend to 0 or infinity.
Part 2. Lemma 2 on T x T with x'-dependent positions, sizes and phases; the identity of step 1 and the constants of steps 2 and 3.
Part 3. inequality (2) for one smoothed atom on T^3 (product structure, large frequencies).
Part 4. inequality (2) and Theorem A for smoothed atomic measures on T^3. For Theorem A the coefficients of alpha on
   Z_+^3 minus Lambda_c are removed, so that K[alpha] has its spectrum in Lambda_c.
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy import fft
from scipy.integrate import quad

rng = np.random.default_rng(11)
PAIRS = [(4 / 3, 2.0), (1.5, 4.0), (2.0, 8.0)]


def theta(p, q):
    return (1 / p - 1 / q) / (1 - 1 / q)


def norm(f, p):
    return float(np.mean(np.abs(f).astype(float) ** p) ** (1 / p))


def weak(f):
    v = np.sort(np.abs(f).ravel())[::-1].astype(float)
    return float((v * np.arange(1, v.size + 1)).max() / v.size)


def riesz(f):
    F = fft.fft(f, axis=-1, workers=1)
    F[..., f.shape[-1] // 2:] = 0
    return fft.ifft(F, axis=-1, workers=1)


def conj_fn(u):
    n = fft.fftfreq(u.shape[-1])
    s = -1j * np.sign(n)
    s[u.shape[-1] // 2] = 0
    return np.real(fft.ifft(fft.fft(u, axis=-1, workers=1) * s, axis=-1, workers=1))


def smoothstep(t):
    t = np.clip(t, 0.0, 1.0)
    f = lambda s: np.where(s > 0, np.exp(-1.0 / np.maximum(s, 1e-300)), 0.0)
    return f(t) / (f(t) + f(1 - t))


def psi(r, c):
    return 1 - smoothstep((np.abs(np.log(r)) - np.log(1 / c)) / np.log(2.0))


# ------------------------------------------------------------------ part 1
def limit(p, q):
    def I(r):
        f = lambda s: (0.25 + (s / np.pi) ** 2) ** (r / 2) * np.cosh(s) ** (1 - r)      # y = sinh s
        return 2 * quad(f, 0, 200, limit=400, points=[1, 5, 20])[0] / (2 * np.pi)         # tail < 1e-20
    th = theta(p, q)
    return I(p) ** (1 / p) * np.pi ** th / I(q) ** ((1 - th) / q)


print("Part 1: Lemma 2 for one kernel; last line = exact limit")
print("       N  ||beta||_1  ||beta||_1,inf ", "  ".join(f"(p,q)=({p:.2f},{q:.0f})" for p, q in PAIRS))
for e in (6, 9, 12, 15, 18):
    N = 2 ** e
    M = 32 * N
    t = 2 * np.pi * (np.arange(M) / M)
    t = np.minimum(t, 2 * np.pi - t)
    beta = 1 / np.sqrt(t ** 2 + 1.0 / N ** 2)
    g = riesz(beta.astype(complex))
    B = weak(beta)
    print(f"{N:8d}  {norm(beta,1):8.3f}  {B:10.4f}      ", "  ".join(f"{norm(g,p)/(B**theta(p,q)*norm(g,q)**(1-theta(p,q))):12.4f}" for p, q in PAIRS), flush=True)
print("   limit                 0.3183      ", "  ".join(f"{limit(p,q):12.4f}" for p, q in PAIRS))


# ------------------------------------------------------------------ part 2
print("Part 2: Lemma 2 on T x T, x'-dependent data: error of the identity of step 1; step 2 / (B Lam^(p-1)) <= p/(p-1); step 3 / (B/Lam); ratio of the lemma")
for N in (64, 512, 4096):
    M, X = 32 * N, 48
    t = 2 * np.pi * np.arange(M) / M
    beta = np.zeros((X, M), dtype=complex)
    for x in range(X):
        for _ in range(3):
            t0, a, k = rng.uniform(0, 2 * np.pi), rng.exponential(), rng.integers(-40, 40)
            d = np.abs((t - t0 + np.pi) % (2 * np.pi) - np.pi)
            beta[x] += a * np.exp(1j * k * t + 1j * rng.uniform(0, 6.28)) / np.sqrt(d ** 2 + 1.0 / N ** 2)
    g = riesz(beta)
    B = weak(beta)
    line = []
    for p, q in PAIRS:
        th, qq, s = theta(p, q), q / (q - 1), 1 / (1 / p - 1 / q)
        G = norm(g, q)
        Lam = (B ** (-1 / q) * G) ** qq
        u = -np.maximum(np.log(np.abs(beta) / Lam), 0)
        tau = np.exp(u + 1j * conj_fn(u))
        r1, r2 = riesz(np.conj(tau) * beta), riesz((1 - np.conj(tau)) * g)
        line.append(f"({p:.2f},{q:.0f}): {norm(g-r1-r2,p)/norm(g,p):.0e}; {norm(np.conj(tau)*beta,p)**p/(B*Lam**(p-1)):.2f} <= {p/(p-1):.2f}; "
                    f"{norm(1-tau,s)**s/(B/Lam):.3f}; {norm(g,p)/(B**th*G**(1-th)):.3f}")
    print(f"N={N:5d} ", "  |  ".join(line), flush=True)


# ------------------------------------------------------------------ part 3
print("Part 3: inequality (2) for alpha = F_H x F_H x F_H (Fejer kernels, norm 1), c = 1/2")
print("     H  ||T_12 alpha||_1  ||T_12 alpha||_1,inf(T^2)", "  ".join(f"(p,q)=({p:.2f},{q:.0f})" for p, q in PAIRS))
for H in (32, 128, 512, 1024):
    M = 4 * H
    n = np.arange(1, H)
    w = 1 - n / H
    A = np.zeros((M, M), dtype=np.complex64)
    A[1:H, 1:H] = np.outer(w, w) * psi(n[:, None] / n[None, :], 0.5)
    F2 = fft.ifft2(A, norm="forward", overwrite_x=True, workers=1)
    a1 = np.zeros(16 * H, dtype=complex)
    a1[:H] = 1 - np.arange(H) / H
    F1 = fft.ifft(a1, norm="forward")
    print(f"{H:6d}  {norm(F2,1):12.3f}  {weak(F2):16.3f}          ", "  ".join(
        f"{norm(F2,p)*norm(F1,p)/(norm(F2,q)*norm(F1,q))**(1-theta(p,q)):12.4f}" for p, q in PAIRS), flush=True)
    del F2


# ------------------------------------------------------------------ part 4
def thmA(H, c, atoms, reps):
    """frequencies |n_i| < H, grid 4H; alpha = sum of atoms, smoothed by a Fejer kernel"""
    M = 4 * H
    n = np.arange(-H + 1, H)
    w = 1 - np.abs(n) / H
    pos = n >= 1
    r = np.ones((n.size, n.size))
    r[np.ix_(pos, pos)] = n[pos][:, None] / n[pos][None, :]
    a2 = np.where(np.outer(pos, pos), psi(r, c), 0.0)
    comp = np.outer(pos, pos) & (r >= c - 1e-12) & (r <= 1 / c + 1e-12)
    inK = (n >= 0)[:, None, None] & (n >= 0)[None, :, None] & (n >= 0)[None, None, :]
    lam = comp[:, :, None] | comp[:, None, :] | comp[None, :, :]
    res = {pq: [0.0, 0.0] for pq in PAIRS}
    idx = np.ix_(n % M, n % M, n % M)

    def synth(A):
        F = np.zeros((M, M, M), dtype=np.complex64)
        F[idx] = A
        return fft.ifftn(F, norm="forward", overwrite_x=True, workers=1)

    for _ in range(reps):
        A = np.zeros((n.size,) * 3, dtype=complex)
        for _ in range(atoms):
            x = rng.uniform(0, 2 * np.pi, 3)
            e = [np.exp(-1j * n * v) for v in x]
            A += rng.normal() * np.exp(1j * rng.uniform(0, 6.28)) * np.einsum("i,j,k->ijk", *e)
        A *= np.einsum("i,j,k->ijk", w, w, w)
        n1 = norm(synth(A), 1)
        g12 = synth(A * inK * a2[:, :, None])
        A2 = np.where(inK & ~lam, 0, A)
        n1b = norm(synth(A2), 1)
        g = synth(A2 * inK)
        for p, q in PAIRS:
            th = theta(p, q)
            res[p, q][0] = max(res[p, q][0], norm(g12, p) / (n1 ** th * norm(g12, q) ** (1 - th)))
            res[p, q][1] = max(res[p, q][1], norm(g, p) / (n1b ** th * norm(g, q) ** (1 - th)))
    return res


print("Part 4: largest ratios of (2) for T_12 K and of Theorem A, c = 1/2, random smoothed atomic measures")
for H, reps in ((8, 12), (16, 8), (32, 4)):
    for atoms in (1, 4, 30):
        res = thmA(H, 0.5, atoms, reps)
        print(f"freq < {H:3d}, atoms {atoms:3d}: ", "  ".join(f"({p:.2f},{q:.0f}): (2) {v[0]:.3f}, A {v[1]:.3f}" for (p, q), v in res.items()), flush=True)
