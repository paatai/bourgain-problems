"""Do the test functions of Theorem 5 (paper, Section 7) also have no frequencies ABOVE the window?
phi_N(theta) = exp(i N exp(tan theta)) a0(tan theta), support |tan theta| < 1/2, pi-periodic; rho_g phi_N for g near +-R_{j pi/2}.
The local frequency is N Phi'(tau) tau', with 0.60 N < N Phi' < 2.07 N.  We print the L2 norm of the parts below N/2 and above 3N.
One core, a few seconds."""
import numpy as np

M = 2 ** 17
th = np.arange(M) * 2 * np.pi / M

def a0(t):
    r = np.zeros_like(t); ok = np.abs(t) < 0.5
    r[ok] = np.exp(-1.0 / (1 - 4 * t[ok] ** 2)); return r

def phi(theta, N):
    c, s = np.cos(theta), np.sin(theta)
    ok = np.abs(s) < 0.5 * np.abs(c)
    t = np.zeros_like(theta); t[ok] = s[ok] / c[ok]
    out = np.zeros(theta.shape, complex); out[ok] = np.exp(1j * N * np.exp(t[ok])) * a0(t[ok]); return out

def rho(g, N):
    h = np.linalg.inv(g)
    x = h[0, 0] * np.cos(th) + h[0, 1] * np.sin(th); y = h[1, 0] * np.cos(th) + h[1, 1] * np.sin(th)
    return (x * x + y * y) ** -0.5 * phi(np.arctan2(y, x), N)

n = np.fft.fftfreq(M, 1.0 / M)
print("min/max of Phi' on the support:", round(float(np.exp(-0.5) * 1.25), 3), "(at t=-1/2),",
      round(float(min(np.exp(t) * (1 + t * t) for t in np.linspace(-.5, .5, 2001))), 3), "(min),",
      round(float(max(np.exp(t) * (1 + t * t) for t in np.linspace(-.5, .5, 2001))), 3), "(max)")
rng = np.random.default_rng(5)
for N in (100, 400, 1600, 6400):
    worst = [0.0, 0.0]
    for _ in range(12):
        A = rng.normal(size=(2, 2)); A[1, 1] = -A[0, 0]; A *= 0.03 / np.linalg.norm(A)
        g = np.eye(2) + A; g /= np.sqrt(np.linalg.det(g))
        if rng.random() < .5: g = g @ np.array([[0., -1.], [1., 0.]])
        F = np.abs(np.fft.fft(rho(g, N))) ** 2; tot = F.sum()
        worst[0] = max(worst[0], np.sqrt(F[np.abs(n) <= N / 2].sum() / tot)); worst[1] = max(worst[1], np.sqrt(F[np.abs(n) >= 3 * N].sum() / tot))
    print(f"N={N:5d}: relative L2 norm of the part |n|<=N/2: {worst[0]:.2e},  of the part |n|>=3N: {worst[1]:.2e}")
