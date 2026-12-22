# AI-generated. Test of Remark 16 of papers/p069-iterated-projection-bodies.tex (final version, sha256 b35e27dc...).
# K = cylinder {|y|<=1, |z|<=b} with a cone of height p on each flat face, in R^n, m = n-1.
# Only the surface area measure of K and h_{Pi K}(u) = (1/2) int |<u,nu>| dS_K are used; formula (rhoL), the measure mu
# and the position of the minimum are NOT used. Everything is divided by kappa_m.
#   S_K: lateral part, area 2 b m, normals (theta,0);  two cones, area sqrt(1+p^2) each, normals (p theta, +-1)/sqrt(1+p^2).
#   h(eta) := h_{Pi K}(eta e, 1) = m b eta E|U| + E|p eta U + 1|,  U = <theta,e>, theta uniform on S^{m-1}.
#   The point of L = Pi K with outer normal (s e, 1) has the radius rho(s) = h'(s); S_L: |nu_n| dS = d(rho^m) (each side), |nu'| = s |nu_n|.
import numpy as np
from math import lgamma, sqrt, pi, exp

xg, wg = np.polynomial.legendre.leggauss(400)

def quad(f, a, b):
    return 0.5 * (b - a) * np.sum(wg * f(0.5 * (b - a) * xg + 0.5 * (b + a)))

def setup(m):
    # U = sin(phi), density of phi proportional to cos(phi)^(m-2) on (-pi/2, pi/2)
    c = exp(lgamma(m / 2) - lgamma((m - 1) / 2)) / sqrt(pi)
    return lambda phi: c * np.cos(phi) ** (m - 2)

def h(m, b, p, eta):
    # E|p eta U + 1| with the kink of the integrand as a break point
    d = setup(m)
    EU = 2 * quad(lambda t: np.sin(t) * d(t), 0, pi / 2)
    g = lambda t: np.abs(p * eta * np.sin(t) + 1) * d(t)
    if p * eta > 1:
        t0 = -np.arcsin(1 / (p * eta))
        e = quad(g, -pi / 2, t0) + quad(g, t0, pi / 2)
    else:
        e = quad(g, -pi / 2, pi / 2)
    return m * b * eta * EU + e, EU

def test(n, frac):
    m = n - 1
    EU = h(m, 1, 1, 0.5)[1]
    delta = sqrt(EU / m)
    x = frac * delta
    p = 1.0
    b = p * (1 - x) / (m * x)
    # q(K) from its definition
    alphaK, betaK = 2 * b * m + 2 * p, 2.0
    qK = 2 * min(p / alphaK, delta / betaK)
    # radius of L at the normals (s,1): central differences of h
    def rho(s):
        e = 1e-5 * s
        return (h(m, b, p, s + e)[0] - h(m, b, p, s - e)[0]) / (2 * e)
    # grid in s: s = 1/(p sin(w)) for s > 1/p, plus points below 1/p
    w = np.linspace(pi / 2, 1e-4, 1500)
    s = np.concatenate([np.linspace(0.05, 0.999, 60) / p, 1 / (p * np.sin(w))])
    r = np.array([rho(t) for t in s])
    a = h(m, b, p, 1e7)[0] / 1e7                       # radius of L (limit of h(eta)/eta)
    flat = r[0]                                       # radius of the face of L with normal (0,1)
    drm = np.diff(np.concatenate([r, [a]]) ** m)
    smid = np.concatenate([0.5 * (s[1:] + s[:-1]), [s[-1]]])
    # alpha_L = int |nu'| dS_L = 2 int s d(rho^m), computed from the volume identity-free sum; tail s -> infinity by its limit
    alphaL = 2 * np.sum(smid * drm)
    betaL = 2 * a ** m
    qL = 2 * np.sum(np.minimum(smid / alphaL, delta / betaL) * drm)
    psi = delta * (1 - (1 - x) ** m)
    below = np.max(np.abs(r[:60] - flat)) / a         # rho constant for s <= 1/p ?
    return x, qK, qL, psi, flat / a, 1 - x, below, np.min(smid[60:] / alphaL) / (delta / betaL)

print("n    x/delta   x         q(K)-x     q(Pi K)    psi(x)     ratio-1    face/a-(1-x)  rho const?  min s/alpha : delta/beta")
for n in (3, 4, 5, 8, 20, 60):
    for frac in (0.05, 0.4, 0.8, 1.0):
        x, qK, qL, psi, fa, om, below, mn = test(n, frac)
        print(f"{n:<4d} {frac:<8.2f} {x:.6f}  {qK-x:+.1e}  {qL:.7f}  {psi:.7f}  {qL/psi-1:+.1e}   {fa-om:+.1e}      {below:.0e}     {mn:.3f}")
