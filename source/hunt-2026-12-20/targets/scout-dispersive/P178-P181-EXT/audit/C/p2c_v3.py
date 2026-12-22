#!/usr/bin/env python3
"""Checks for the changes from version 2 to version 3 of paper 2 (auditor C, 22 December 2026).

(1) l. 786: plane waves with M^2=k=log(1/eps). Left and right side of (7.6), exact, with C*E in place of 1.
(2) l. 975-979: (9.3) and the bounds for v(eps), radial degree-one minimizers in the unit disc.
(3) l. 981: (9.1), (9.2) and concavity alone do not give convergence: an oscillating example.
(4) l. 984: (8.3) for solutions with |u|=1 on the boundary that are not minimizers.
(5) l. 128: the weight in [BOS05, Corollary 1.4] as printed against the weight in the paper.
"""
import numpy as np
from math import pi, log, exp
from scipy.integrate import solve_bvp
from scipy.special import gammaln

trap = np.trapezoid if hasattr(np, "trapezoid") else np.trapz

# ---------------------------------------------------------------- (1)
print("(1) u=(1-eps^2 M^2)^(1/2) e^{iMx_1}, M^2=k=log(1/eps); L=int_{B_3/4}|grad u|^p,")
print("    R=eps^(2-p) int_{B_4/5} V + E(u;B_1); L/R must grow like k^(p/2-1)")


def sides(N, p, k):
    """log of the terms is used, because eps=exp(-k) may underflow"""
    vol = lambda R: exp(N / 2 * log(pi) - gammaln(N / 2 + 1) + N * log(R))
    e2k = exp(-2 * k) * k                                   # eps^2 M^2
    L = vol(0.75) * (1 - e2k) ** (p / 2) * k ** (p / 2)
    pot = vol(0.8) * 0.25 * k * k * exp(-(4 - p) * k)       # eps^(2-p) * eps^2 M^4/4 * |B_4/5|
    E = vol(1.0) * (0.5 * k * (1 - e2k) + 0.25 * exp(-2 * k) * k * k)
    return L, pot, E


for N in (2, 3, 4):
    for p in (2.2, 3.0, 3.8):
        row = []
        for k in (1e2, 1e3, 1e4, 1e5):
            L, pot, E = sides(N, p, k)
            row.append(L / (pot + E))
        slope = np.diff(np.log(row)) / log(10)
        print(f"   N={N} p={p}: L/R = " + " ".join(f"{r:.3e}" for r in row)
              + f"   exponent {slope[-1]:.4f} (p/2-1={p/2-1:.4f})")
        assert abs(slope[-1] - (p / 2 - 1)) < 1e-6
for p in (4.0, 5.0):                                       # for p>=4 the inequality with C*E is true
    q = [sides(3, p, k) for k in np.linspace(1, 60, 400)]
    print(f"   p={p}: sup over k in [1,60] of L/(pot+E) = {max(L/(a+E) for L, a, E in q):.3f} (bounded)")


# ---------------------------------------------------------------- (2)
def radial(eps, n=1):
    """solution f(r)e^{in theta} in the unit disc, f(1)=1 (for n=1 the minimizer in this class)"""
    r0 = 1e-3 * eps
    x = np.unique(np.concatenate([np.geomspace(r0, 1, 2500), np.linspace(r0, 1, 2500)]))
    rhs = lambda r, y: np.vstack([y[1], -y[1] / r + n * n * y[0] / r**2 - y[0] * (1 - y[0] ** 2) / eps**2])
    bc = lambda a, b: np.array([a[0] - r0 * a[1] / n, b[0] - 1])
    f0 = np.tanh(0.6 * x / eps / n) ** n / np.tanh(0.6 / eps / n) ** n
    s = solve_bvp(rhs, bc, x, np.vstack([f0, np.gradient(f0, x)]), tol=1e-7, max_nodes=300000)
    assert s.status == 0, s.message
    r = np.geomspace(r0, 1, 60001)
    f, p = s.sol(r)
    assert f.min() > -1e-9 and f.max() < 1 + 1e-9
    g2 = p**2 + n * n * f**2 / r**2
    z = 1 - f**2
    V = 2 * pi * trap(z**2 / (4 * eps**2) * r, r)
    return dict(E=pi * trap(g2 * r, r) + V, V=V, M=2 * pi * trap(p**2 * r, r), J=2 * pi * n * trap(np.abs(f * p), r),
                W1=2 * pi * trap(z * g2 * r, r), Wh=2 * pi * trap(np.sqrt(np.clip(z, 0, None)) * g2 * r, r))


print("(2) e(lam*eps)-e(eps) against pi*log(1/lam), and the bounds for v(eps); Lambda=pi, pi/2=%.6f" % (pi / 2))
for eps in (0.1, 0.02, 0.005):
    b = radial(eps)
    for lam in (0.5, 0.8, 0.95, 1.05, 1.25, 2.0):
        c = radial(lam * eps)
        d, q = c["E"] - b["E"], lam**-2 - 1
        assert d <= q * b["V"] + 1e-6
        bound = d / q
        lim = pi * log(1 / lam) / q
        assert (bound <= b["V"] + 1e-5) if lam < 1 else (bound >= b["V"] - 1e-5)
        if lam in (0.5, 0.95, 1.05, 2.0):
            print(f"   eps={eps:5.3f} lam={lam:4.2f}: diff={d:9.6f}  pi*log(1/lam)={pi*log(1/lam):9.6f}  "
                  f"{'lower' if lam < 1 else 'upper'} bound {bound:.5f} -> {lim:.5f}   v={b['V']:.5f}")

# ---------------------------------------------------------------- (3)
print("(3) v(sigma)=1/2+sin(sigma)/4, sigma=log(tau)=2log(1/eps): e(tau)=int v dsigma is increasing and concave in tau,")
s = np.linspace(0, 400, 400001)
v = 0.5 + np.sin(s) / 4
dv = np.cos(s) / 4
assert (dv - v).max() < 0 and v.min() > 0                  # concavity in tau  <=>  v'(sigma) <= v
print(f"    max(v'-v)={(dv-v).max():.4f}<0, mean of v over (0,400)={trap(v, s)/400:.4f}, but v oscillates between "
      f"{v.min():.2f} and {v.max():.2f}: the question for N>=3 is not decided by (9.1), (9.2) and concavity")

# ---------------------------------------------------------------- (4)
print("(4) (8.3) for solutions with |u|=1 on the boundary that are not minimizers")
for n in (2, 3):
    for eps in (0.1, 0.03):
        b = radial(eps, n)
        print(f"   f(r)e^({n}i theta), eps={eps}: int|grad|u||^2={b['M']:.4f} <= {1.5*b['W1']:.4f};  int|Ju|={b['J']:.4f} <= {b['Wh']:.4f}")
        assert b["M"] <= 1.5 * b["W1"] and b["J"] <= b["Wh"]


def layer(eps, R=2.0):
    """real solution f(r) in the annulus 1<r<R of the plane, f(1)=-1, f(R)=1 (one interface)"""
    x = np.linspace(1, R, 4000)
    rhs = lambda r, y: np.vstack([y[1], -y[1] / r - y[0] * (1 - y[0] ** 2) / eps**2])
    bc = lambda a, b: np.array([a[0] + 1, b[0] - 1])
    best = None
    for m in (1.2, 1.4, 1.5, 1.6, 1.8, 1.95):
        f0 = np.tanh((x - m) / (2**0.5 * eps))
        s = solve_bvp(rhs, bc, x, np.vstack([f0, np.gradient(f0, x)]), tol=1e-7, max_nodes=200000)
        if s.status == 0:
            r = np.linspace(1, R, 200001)
            f, p = s.sol(r)
            if np.abs(f).max() < 1 + 1e-7:
                best = (2 * pi * trap(p**2 * r, r), 2 * pi * trap(1.5 * (1 - f**2) * p**2 * r, r))
                break
    return best


for eps in (0.3, 0.1):
    a = layer(eps)
    print(f"   real solution in an annulus, -1 inside, +1 outside, eps={eps}: ", a)
    if a:
        assert a[0] <= a[1]

# ---------------------------------------------------------------- (5)
d = np.geomspace(1e-12, 10, 100001)
print("(5) |1+log d|^{-1} >= (1+|log d|)^{-1} for all d:", bool((np.abs(1 + np.log(d)) <= 1 + np.abs(np.log(d)) + 1e-12).all()))
print("all assertions passed")
