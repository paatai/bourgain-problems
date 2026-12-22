"""Lemma 10 (a): Poincare's formula with the base point y, exact symbolic check in dimension 2, 3, 4;
and the kernel bound for the mean over y in B_2 (Monte Carlo, dimension 2, 3, 4)."""
import sympy as sp, numpy as np, random
random.seed(1); np.random.seed(1)
t = sp.symbols('t')
def rand_poly(xs, deg):
    p = 0
    for _ in range(5):
        m = random.randint(-3, 3)
        for _ in range(random.randint(0, deg)):
            m *= random.choice(xs)
        p += m
    return sp.expand(p)
for N in (2, 3, 4):
    xs = sp.symbols('x1:%d' % (N+1)); ys = sp.symbols('y1:%d' % (N+1))
    j = [rand_poly(xs, 3) for _ in range(N)]
    sub = {xs[k]: ys[k] + t*(xs[k]-ys[k]) for k in range(N)}
    at = lambda f: sp.expand(f.subs(sub, simultaneous=True)) if hasattr(f, 'subs') else f
    phi = sp.integrate(sp.expand(sum(at(j[k])*(xs[k]-ys[k]) for k in range(N))), (t, 0, 1))
    good = True
    for k in range(N):
        om = [sp.diff(j[l], xs[k]) - sp.diff(j[k], xs[l]) for l in range(N)]
        b = -sp.integrate(sp.expand(t*sum(at(om[l])*(xs[l]-ys[l]) for l in range(N))), (t, 0, 1))
        good &= sp.expand(sp.diff(phi, xs[k]) - (j[k] - b)) == 0
    print("N =", N, " d_k phi_y = j_k - (b_y)_k exactly:", good)
# kernel: K(x,z) = mean over y in B_2 of the measure t|x-y| dt transported to z = (1-t)y + t x
# claim |b(x)| <= C int |om(z)| |x-z|^{1-N} dz with C = 4^N/(N |B_2|). Test: om = indicator of a small ball at z0
from math import gamma, pi
def ball(n, N):
    g = np.random.normal(size=(n, N)); g /= np.linalg.norm(g, axis=1)[:, None]
    return 2*g*np.random.random(n)[:, None]**(1/N)
for N in (2, 3, 4):
    volB2 = pi**(N/2)/gamma(N/2+1)*2**N; C = 4**N/(N*volB2); worst = 0
    for trial in range(40):
        x = ball(1, N)[0]; z0 = ball(1, N)[0]; rad = 0.15
        n = 400000; y = ball(n, N); tt = np.random.random(n)
        z = (1-tt)[:, None]*y + tt[:, None]*x
        hit = (np.linalg.norm(z-z0, axis=1) < rad) & (np.linalg.norm(z, axis=1) < 2)
        lhs = np.mean(hit*tt*np.linalg.norm(x-y, axis=1))
        zz = ball(n, N); h2 = np.linalg.norm(zz-z0, axis=1) < rad
        rhs = C*volB2*np.mean(h2*np.linalg.norm(x-zz, axis=1)**(1.0-N))
        worst = max(worst, lhs/rhs)
    print(f"N = {N}: max of (mean over y of |b_y|)/(C int |om||x-z|^(1-N)) over 40 random (x,z0): {worst:.3f} (must be <= 1)")
