"""Referee's own test of Lemma 3 (analytic cut-offs). Not used in any proof.

A. (2.2), (2.3): the pointwise inequalities as functions of z, Re z > 0.
B. (2.4) in the form  int |G_f|^{7/4}|G|^{1/4} <= C int f^{7/4}|G|^{1/4}  for f, g_0 >= 0:
   f and g_0 are positive combinations of Poisson kernels, so G_f and G are known in closed form
   (no FFT, no conjugate function computed numerically). Random search, then Nelder-Mead.
C. Whole lemma on rough random data (FFT conjugate function), including heavy-tailed X and weights.
"""
import sys, time
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261222)
C24 = (1 + 1 / np.sin(np.pi / 8)) * (1 / np.cos(3 * np.pi / 7)) ** 1.75
print("constant given by the proof of (2.4):", round(C24, 2))

# ---------- A
z = np.exp(rng.uniform(-14, 14, 4_000_000)) * np.exp(1j * rng.uniform(-np.pi / 2, np.pi / 2, 4_000_000))
th = 1 / (1 + z)
ze = z / (1 + z)
one_minus_rho = ze**4 * (4 - 6 * ze**4 + 4 * ze**8 - ze**12)
rho = ((1 + ze + ze**2 + ze**3) * th) ** 4
a = np.abs(z)
print("A. max |rho|/min(1,|z|^-4)      =", np.max(np.abs(rho) / np.minimum(1, a**-4.0)), "(claimed <= 256)")
print("   max |1-rho|/min(1,|z|^4)     =", np.max(np.abs(one_minus_rho) / np.minimum(1, a**4.0)), "(claimed <= 15)")
print("   max |theta|/min(1,|z|^-1)    =", np.max(np.abs(th) / np.minimum(1, 1 / a)), "(claimed <= 1)")
print("   min Re theta*(1+|z|)^2       =", np.min(th.real * (1 + a) ** 2), "(claimed >= 1)")
print("   identity rho+(1-rho)=1, err  =", np.max(np.abs(rho + one_minus_rho - 1)))

# ---------- B
# grid refined near the centres: use a nonuniform grid built from tan-substitution around each centre
def grid(centres, eps):
    pts = [np.linspace(-np.pi, np.pi, 4001)]
    for c, e in zip(centres, eps):
        u = np.linspace(-1, 1, 3001)
        t = np.sinh(u * np.arcsinh(np.pi / e)) * e
        pts.append((c + t + np.pi) % (2 * np.pi) - np.pi)
    p = np.unique(np.concatenate(pts))
    return p


def Pk(theta, c, e):
    r = 1 - e
    w = r * np.exp(1j * (theta - c))
    return (1 + w) / (1 - w)


def ratio(par, nf, ng):
    par = np.asarray(par)
    cf, lef, laf = par[:nf], par[nf:2 * nf], par[2 * nf:3 * nf]
    rest = par[3 * nf:]
    cg, leg, lag = rest[:ng], rest[ng:2 * ng], rest[2 * ng:3 * ng]
    ef, eg = np.exp(np.clip(lef, -13, -0.02)), np.exp(np.clip(leg, -13, -0.02))
    th = grid(np.concatenate([cf, cg]), np.concatenate([ef, eg]))
    Gf = sum(np.exp(np.clip(l, -30, 30)) * Pk(th, c, e) for c, e, l in zip(cf, ef, laf))
    G = sum(np.exp(np.clip(l, -30, 30)) * Pk(th, c, e) for c, e, l in zip(cg, eg, lag))
    num = np.trapezoid(np.abs(Gf) ** 1.75 * np.abs(G) ** 0.25, th)
    den = np.trapezoid(np.maximum(Gf.real, 0) ** 1.75 * np.abs(G) ** 0.25, th)
    return num / den


best, bestpar = 0, None
t0 = time.time()
trials = 0
while time.time() - t0 < 240:
    nf, ng = rng.integers(1, 5), rng.integers(1, 5)
    par = np.concatenate([
        rng.uniform(-1, 1, nf) * 10 ** rng.uniform(-4, 0.4), rng.uniform(-12, -0.1, nf), rng.normal(0, 4, nf),
        rng.uniform(-1, 1, ng) * 10 ** rng.uniform(-4, 0.4), rng.uniform(-12, -0.1, ng), rng.normal(0, 4, ng)])
    v = ratio(par, nf, ng)
    trials += 1
    if v > 0.8 * best:
        r = minimize(lambda p: -ratio(p, nf, ng), par, method="Nelder-Mead",
                     options={"maxiter": 250, "xatol": 1e-3, "fatol": 1e-4})
        v = -r.fun
        if v > best:
            best, bestpar = v, (nf, ng, r.x)
            print(f"   B. trial {trials}: ratio {best:.4f} (nf={nf}, ng={ng})", flush=True)
print("B. largest ratio found in (2.4):", round(best, 3), "after", trials, "random starts; proof gives", round(C24, 1))

# ---------- C
def analytic(g):
    n = len(g)
    c = np.fft.fft(g) / n
    c[1:n // 2] *= 2
    c[n // 2] = c[n // 2]
    c[n // 2 + 1:] = 0
    return np.fft.ifft(c) * n


n = 2**15
worst = np.zeros(5)
for trial in range(400):
    kind = trial % 4
    if kind == 0:
        v = np.exp(rng.normal(0, rng.uniform(0.2, 4), n))
    elif kind == 1:
        v = np.abs(rng.standard_cauchy(n)) ** rng.uniform(0.3, 1.8)
    elif kind == 2:
        v = np.full(n, 1e-6)
        for _ in range(rng.integers(1, 30)):
            i, l = rng.integers(0, n), 2 ** rng.integers(0, 12)
            v[(np.arange(l) + i) % n] += np.exp(rng.normal(0, 4))
    else:
        v = np.exp(np.cumsum(rng.normal(0, 0.05, n)))
    g0 = np.sqrt(v)
    G = analytic(g0)
    w = np.abs(G) ** 2
    if trial % 3 == 0:
        X = np.abs(rng.standard_cauchy(n)) ** rng.uniform(0.3, 1.5)
    elif trial % 3 == 1:
        X = np.zeros(n)
        for _ in range(rng.integers(1, 20)):
            i, l = rng.integers(0, n), 2 ** rng.integers(0, 11)
            X[(np.arange(l) + i) % n] += np.exp(rng.normal(2, 3))
    else:
        X = v[::-1] / w
    T = np.exp(rng.uniform(-2, 4))
    big = X > T
    if not big.any():
        continue
    f = np.where(big, np.abs(G) * np.sqrt(X / T), 0.0)
    Gf = analytic(f)
    z = np.sqrt(Gf / G)
    Z = np.abs(Gf) / np.abs(G)
    th = 1 / (1 + z)
    ze = 1 - th
    rho = (1 - ze**4) ** 4
    with np.errstate(divide="ignore", over="ignore"):
        TX = np.where(X > 0, T / np.maximum(X, 1e-300), np.inf)
    worst[0] = max(worst[0], np.max(np.abs(rho) / np.minimum(1, TX)))
    worst[1] = max(worst[1], np.max(np.abs(1 - rho) / np.maximum(np.minimum(1, Z**2), 1e-12)))
    worst[2] = max(worst[2], np.max(np.abs(th) / np.minimum(1, TX**0.25)))
    worst[3] = max(worst[3], np.max((1 + np.sqrt(Z)) ** -2.0 / th.real))
    worst[4] = max(worst[4], np.sum(Z**1.75 * w) / np.sum(np.where(big, (X / T) ** 0.875, 0) * w))
print("C. FFT test, 400 rough data sets, n = 2^15 (discretisation errors possible):")
print("   |rho|/min(1,T/X)        max", worst[0], "(claimed <= 256)")
print("   |1-rho|/min(1,Z^2)      max", worst[1], "(claimed <= 15, floor 1e-12)")
print("   |theta|/min(1,(T/X)^1/4) max", worst[2], "(claimed <= 1)")
print("   (1+Z^1/2)^-2/Re theta   max", worst[3], "(claimed <= 1)")
print("   ratio in (2.4)          max", worst[4], "(proof:", round(C24, 1), ")")
