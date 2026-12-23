"""Audit (AI-generated): spot checks for BLIND.md.
1. Lemma 0 (ii): sup over the pole a of  int_{-T}^{T} g(t,a) dt / (T g(0,a))  and of the same quotient for the Poisson kernel (T = 1, disc D_2).
2. Lemma 1: sum c_k^2 x^(2k) <= 1 + log 1/(1-x), c_k = 4^(-k) binom(2k,k)  (left side = (2/pi) K(x), complete elliptic integral).
3. Nested clusters: total curvature of {Re(e^{i beta} P) = 0} in |z| < 1/2 by following the curves (ODE for the level line arg P = const), mean over beta,
   against the coarea mean of nested_clusters.py.
"""
import numpy as np
from scipy import integrate, special, optimize


def green_quot(a):
    g = lambda t: np.log(abs(4 - np.conj(a) * t) / (2 * abs(t - a)))
    pts = [a.real] if abs(a.real) < 1 else None
    v, _ = integrate.quad(g, -1, 1, points=pts, limit=400)
    return v / np.log(2 / abs(a))


best = max((green_quot(r * np.exp(1j * t)), r, t) for r in np.linspace(0.02, 1.999, 150) for t in np.linspace(0, np.pi / 2, 31))
print("1. Green function: sup of the quotient = %.3f at |a| = %.3f, arg = %.2f   (allowed: 14; BLIND.md: 2.99)" % best)
pois = max(integrate.quad(lambda t: (4 - t * t) / abs(2 * np.exp(1j * p) - t) ** 2, -1, 1)[0] for p in np.linspace(0, np.pi / 2, 91))
print("   Poisson kernel: sup of the quotient = %.4f, exact -2 + 4 log 3 = %.4f   (allowed: 6; BLIND.md: 2.39)" % (pois, 4 * np.log(3) - 2))
x = 1 - np.geomspace(1e-12, 1, 4000)
print("2. max of (2/pi)K(x) - 1 - log 1/(1-x) on [0,1): %.3e (must be <= 0)" % np.max(2 / np.pi * special.ellipk(x * x) - 1 - np.log(1 / (1 - x))))

# exact constants of BLIND.md
print("   2(1+log(11/4)) = %.4f < 14 log(4/3) = %.4f ;  0.36/0.91 = %.4f < 1/2 ;  2(2+2 log 2)... half bidisc: %.4f <= 3.4" % (2 * (1 + np.log(11 / 4)), 14 * np.log(4 / 3), 0.36 / 0.91, 2 + 2 * np.log(2)))


def clusters(k, delta):
    b = np.array([0j])
    for _ in range(k):
        b = np.concatenate([delta * b - 1, delta * b + 1])
    return b


def turning(b, beta, R=16.0):
    """{Re(e^{i beta} P) = 0} = union of level lines of arg P.  Start at the 2n points on |z| = R with arg(e^{i beta}P) = pi/2 mod pi and follow
    dz/dtau = -conj(L)/|L| * step inwards (|P| decreases) to a zero of P (radially adaptive step); the curves that do not come from |z| = R do not exist, because log|P| has no local minimum
    except the zeros and each line has |P| -> infinity at one end.  Returns the sum of the turning of the tangent."""
    n = len(b); th = np.linspace(0, 2 * np.pi, 400 * n + 1); z = R * np.exp(1j * th)
    ph = np.unwrap(sum(np.angle(z - x) for x in b)) + beta - np.pi / 2
    lo = np.ceil(ph[0] / np.pi - 1e-12); hi = np.ceil(ph[-1] / np.pi - 1e-12); start = np.interp(np.arange(lo, hi) * np.pi, ph, th)
    tot = 0.0
    for t0 in start:
        z = R * np.exp(1j * t0); target = None; prev = None; turn = 0.0
        for _ in range(200000):
            d = z - b; i = np.argmin(np.abs(d)); m = abs(d[i]); L = (1 / d).sum(); u = -np.conj(L) / abs(L)
            if prev is not None:
                turn += abs(np.angle(u / prev))
            prev = u
            others = np.min(np.abs(np.delete(d, i))) if n > 1 else 1e9
            if m < 1e-4 * others:
                break
            Lp = -(1 / d ** 2).sum(); h = min(0.02 * m, 0.02 * abs(L) / abs(Lp))
            k1 = u; z2 = z + 0.5 * h * k1; L2 = (1 / (z2 - b)).sum(); z = z + h * (-np.conj(L2) / abs(L2))
        tot += turn
    return tot


if __name__ == "__main__":
    delta = 1 / 12
    ref = {1: 3.14, 2: 11.04, 3: 31.61}
    for k in (1, 2, 3):
        b = clusters(k, delta); bet = (np.arange(6) + 0.37) * np.pi / 6
        v = [turning(b, be) for be in bet]
        print(f"3. nested clusters n={2**k}: following the curves, 6 values of beta: " + " ".join(f"{x:.2f}" for x in v) + f"   mean {np.mean(v):.2f}   coarea mean {ref[k]}", flush=True)
