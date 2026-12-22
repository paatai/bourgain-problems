"""Second audit of P141: does a real resonance contradict Theorem 1(c),(d)?

d = 2, the four modes 1=(0,0), 2=(1,0), 3=(1,1), 4=(0,1) (a resonant rectangle of |n|^2),
H = g |z|^4/2.  With J_i = v_i^2 I_i, I_i = |u_i|^2,
    F = g { (sum J)^2 - (1/2) sum J^2 + 4 sqrt(J1 J2 J3 J4) cos psi },  psi = th1+th3-th2-th4,
mass and momentum give I = I(0) + s (1,-1,1,-1), and the energy gives cos psi as a function of s.
So the range of all I_i(t), t in R, is computed exactly (no time integration).
lambda_n = a_n + xi_n with a_1+a_3 = a_2+a_4, so the detuning D = xi1+xi3-xi2-xi4 has a positive
density at zero: the resonance is really met with probability of order g.

Output: fraction of (xi, data) with |u_n(t)|^2/|u_n(0)|^2 in [1/2,2] (and in [0.9,1.1]) for all n, t;
data from the Gibbs measure (weights exp(-F)).
Also a direct integration for a few points, to test the formula for the range.
"""
import math

import numpy as np

rng = np.random.default_rng(7)
SG = np.array([1.0, -1.0, 1.0, -1.0])


def F0(I, v2, g):
    J = v2 * I
    return g * (J.sum(-1) ** 2 - 0.5 * (J ** 2).sum(-1))


def Fr(I, v2, g):
    J = np.clip(v2 * I, 0, None)
    return g * 4 * np.sqrt(np.prod(J, -1))


def rng_s(I, psi, lam, v2, g, m=20001):
    """allowed range of s: component of {|E - D s - F0(s)| <= Fr(s)} that contains s = 0"""
    D = (lam * SG).sum()
    lo = -min(I[0], I[2])
    hi = min(I[1], I[3])
    # non-uniform grid, finer at zero
    t = np.linspace(-1, 1, m)
    s = np.where(t < 0, -lo * -(np.abs(t) ** 3), hi * np.abs(t) ** 3)
    II = I[None, :] + s[:, None] * SG[None, :]
    E = F0(I, v2, g) + Fr(I, v2, g) * math.cos(psi)
    f = E - D * s - F0(II, v2, g)
    ok = np.abs(f) <= Fr(II, v2, g) * (1 + 1e-12) + 1e-300
    c = m // 2
    ok[c] = True
    a = c
    while a > 0 and ok[a - 1]:
        a -= 1
    b = c
    while b < m - 1 and ok[b + 1]:
        b += 1
    return s[max(a - 1, 0)], s[min(b + 1, m - 1)]


def fraction(g, v2, a, n=4000):
    w = np.empty(n)
    ok2 = np.empty(n)
    ok01 = np.empty(n)
    for i in range(n):
        lam = a + rng.uniform(size=4)
        y = rng.exponential(size=4)
        I = y / lam
        psi = rng.uniform(0, 2 * math.pi)
        w[i] = math.exp(-(F0(I, v2, g) + Fr(I, v2, g) * math.cos(psi)))
        s0, s1 = rng_s(I, psi, lam, v2, g)
        r = np.concatenate([(I + s0 * SG) / I, (I + s1 * SG) / I])
        ok2[i] = (r.max() <= 2) and (r.min() >= 0.5)
        ok01[i] = (r.max() <= 1.1) and (r.min() >= 0.9)
    return (w * ok2).sum() / w.sum(), (w * ok01).sum() / w.sum()


def integrate(I, th, lam, v, g, T, h):
    """modes with the full cubic term restricted to the rectangle, RK4 in the rotating frame"""
    pos = [(0, 0), (1, 0), (1, 1), (0, 1)]
    tr = []
    for a in range(4):
        for b in range(4):
            for c in range(4):
                p = (pos[a][0] + pos[b][0] - pos[c][0], pos[a][1] + pos[b][1] - pos[c][1])
                if p in pos:
                    d = pos.index(p)
                    tr.append((d, a, b, c, g * v[d] * v[a] * v[b] * v[c]))
    d, a, b, c, co = map(np.array, zip(*tr))
    u = np.sqrt(I) * np.exp(1j * th)

    def f(t, w):
        x = w * np.exp(1j * lam * t)
        N = np.zeros(4, complex)
        np.add.at(N, d, co * x[a] * x[b] * np.conj(x[c]))
        return 1j * N * np.exp(-1j * lam * t)

    mn = I.copy()
    mx = I.copy()
    t = 0.0
    for _ in range(int(T / h)):
        k1 = f(t, u)
        k2 = f(t + h / 2, u + h / 2 * k1)
        k3 = f(t + h / 2, u + h / 2 * k2)
        k4 = f(t + h, u + h * k3)
        u = u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        A = np.abs(u) ** 2
        mn = np.minimum(mn, A)
        mx = np.maximum(mx, A)
    return mn, mx


if __name__ == "__main__":
    a = np.array([1.0, 2.0, 3.0, 2.0])
    v = np.array([1.0, 0.7, 0.5, 0.7])
    v2 = v ** 2
    print("test of the range formula against integration (g = 1):")
    for q in range(4):
        lam = a + rng.uniform(size=4)
        if q >= 2:  # force a small detuning
            lam[2] = lam[1] + lam[3] - lam[0] + 0.01
        I = rng.exponential(size=4) / lam + 0.05
        th = rng.uniform(0, 2 * math.pi, size=4)
        psi = th[0] + th[2] - th[1] - th[3]
        s0, s1 = rng_s(I, psi, lam, v2, 1.0)
        mn, mx = integrate(I, th, lam, v, 1.0, 600.0, 0.02)
        print("   D=%8.4f  s-range exact [%.5f, %.5f]   integrated [%.5f, %.5f]"
              % ((lam * SG).sum(), s0, s1, mn[0] - I[0], mx[0] - I[0]))
    print("fraction of (xi, Gibbs data) for which all |u_n(t)|^2 stay within the factor, all t in R:")
    print("      g      factor 2     factor 1.1")
    for g in (10.0, 1.0, 0.1, 0.01, 0.001, 0.0001):
        f2, f1 = fraction(g, v2, a)
        print("   %7.4f   %.4f       %.4f" % (g, f2, f1))
