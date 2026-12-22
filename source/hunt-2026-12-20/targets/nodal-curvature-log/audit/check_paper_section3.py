"""Own check of Lemmas 9 and 10 of the paper (papers/p257-total-curvature-nodal-lines-linear-bound.tex, Section 3; Lemmas 4 and 5 of CONSTRUCTOR.md).
AI-generated (Grok Build).  A = sum|a_j| + H, S = sum|a_j|^2 + H, Q = (T + H S)/A + H, lam(x) = x or 2 - 1/x, L_j(t) = sum_k lam(t/d_k) + H t.
1. pointwise bound (3.6): Q <= 32 sum_j L_j'(t_j)/(t_j L_j(t_j)) + 2H;  2. int_0^{7/2} L'/L <= log(n+2H);
3. Lemma 10(a): Q < S/100 implies |W| >= .93 A, |W|^2 >= .75 S, Re Y' > 0;  4. Lemma 10(b): |W|^2 |Im Y'| <= 100 Q."""
import numpy as np
rng = np.random.default_rng(20261222)
def conf(kind, n):
    if kind == 0: z = 2*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    elif kind == 1: z = np.repeat(rng.normal(size=2) @ np.array([.5, .5j]), n) + 10.0**(-rng.uniform(0, 6, n))*np.exp(2j*np.pi*rng.random(n))*.5
    elif kind == 2: z = np.repeat(rng.random(max(1, n//3))*np.exp(2j*np.pi*rng.random(max(1, n//3))), 4)[:n]; z = np.concatenate([z, np.zeros(n - len(z))])
    else:
        q = 10.0**-rng.uniform(.5, 3); z = np.array([0j])
        while len(z) < n: z = np.concatenate([z*q - .5, z*q + .5])
        z = z[:n]
    return np.where(np.abs(z) > 2, 2*z/np.maximum(np.abs(z), 1e-300), z)
def lam(x): return np.where(x <= 1, x, 2 - 1/np.maximum(x, 1e-300))
r1 = r4 = r2 = 0.0; m5 = [9e9]*3; cnt = small = 0
for rep in range(6000):
    n = int(rng.integers(1, 41)); z = conf(rep % 4, n); H = max(1.0, n)*10.0**rng.uniform(0, 1.5) if rep % 3 else float(max(1, n)); d = np.abs(z[:, None] - z[None, :])
    j = rng.integers(n); p = z[j] + 10.0**rng.uniform(-7, .5, 40)*np.exp(2j*np.pi*rng.random(40)); p = p[np.abs(p) < 1.5]
    c = H*rng.random()*np.exp(2j*np.pi*rng.random(2))*np.array([.45, .3])          # h = c0 + c1 z, |h| + |h'| <= .45 H + 1.5*.3 H + .3 H is checked below
    if abs(c[0]) + 2.5*abs(c[1]) > H: c *= H/(abs(c[0]) + 2.5*abs(c[1]))
    for x in p:
        t = np.abs(x - z)
        if t.min() < 1e-12: continue
        a = 1/(x - z); A = np.abs(a).sum() + H; S = (np.abs(a)**2).sum() + H; T = (d*np.outer(np.abs(a)**2, np.abs(a)**2)).sum(); Q = (T + H*S)/A + H
        with np.errstate(divide="ignore", invalid="ignore"):
            X = np.where(d > 0, t[:, None]/d, np.inf); L = np.where(np.isinf(X), 2, lam(np.where(np.isinf(X), 2, X))).sum(1) + H*t; tL = np.where(np.isinf(X), 0, np.minimum(X, 1/X)).sum(1) + H*t
        r1 = max(r1, Q/(32*(tL/L/t**2).sum() + 2*H)); W = a.sum() + c[0] + c[1]*x; dW = -(a**2).sum() + c[1]; cnt += 1
        if W != 0:
            Yp = -dW/W**2; r4 = max(r4, abs(W)**2*abs(Yp.imag)/Q)
            if Q < S/100: small += 1; m5 = [min(m5[0], abs(W)/A), min(m5[1], abs(W)**2/S), min(m5[2], Yp.real)]
    if rep % 20 == 0:
        x = np.geomspace(1e-9, 3.5, 60001); dk = d[j]; L = sum(np.where(dk_ == 0, 2.0, lam(x/dk_) if dk_ > 0 else 2.0) for dk_ in dk) + H*x
        tL = sum((np.minimum(x/dk_, dk_/x) if dk_ > 0 else 0*x) for dk_ in dk) + H*x; y = np.log(x); f = tL/L; I = ((f[1:] + f[:-1])/2*np.diff(y)).sum(); r2 = max(r2, I/np.log(n + 2*H) if n + 2*H > 1 else 0)
print("points", cnt, " 1. max Q/bound = %.4f   2. max int L'/L / log(n+2H) = %.4f (300 configurations)" % (r1, r2))
print("3. Q < S/100 at", small, "points: min |W|/A = %.4f, min |W|^2/S = %.4f, min Re Y' = %.4f   4. max |W|^2 |Im Y'|/Q = %.4f" % (*m5, r4))
