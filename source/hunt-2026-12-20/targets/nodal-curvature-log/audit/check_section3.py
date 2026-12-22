"""Independent checks of Section 3 (functional Q) of CONSTRUCTOR.md.  AI-generated (Grok Build).

(1) Lemma 4, step 1: the two identities in the scale variable, computed exactly from the break points (no quadrature).
(2) Lemma 4, step 2: pointwise bound Q <= 18 sum_j E_j(|z-zeta_j|)/|z-zeta_j|^2 + H.
(3) Lemma 4: int_{D_{3/2}} Q dA by a deterministic polar quadrature on Voronoi cells, against n log(n+4H) and against the
    explicit right side 72 pi n log(n+4H) + (9/4) pi H.
(4) Lemma 5: ADVERSARIAL optimisation (not random sampling) of
      (a) min |W|/A1, min |W|^2/S, min cos(arg Y') under Q < delta S0,
      (b) max |W|^2 |Im Y'| / Q   (claim: <= 101),
    over a_j, h, h' with |h|,|h'| <= H, H >= max(1,n), n <= 5.
(5) (3.4): on G: |W|^2 >= 3/4 S and 1 + Re Y' >= 1/2;  on B: |W|^2 <= 2S, S <= 101 Q.
"""
import numpy as np
from scipy.optimize import minimize, differential_evolution
rng = np.random.default_rng(101)

# ---------------------------------------------------------------- (1)
def step1(zeta, j, H):
    c = zeta[j]; d = np.sort(np.abs(c - zeta)); n = len(d)
    m0 = int(np.sum(d == 0)); dp = d[d > 0]
    br = np.concatenate([[0.0], np.unique(dp[dp < 3.5]), [3.5]])
    I_R = 0.0; I_B = 0.0
    for a, b in zip(br[:-1], br[1:]):
        inn = np.sum(d <= a); out = dp[dp > a]              # inside: |c-zeta_k| <= rho for rho in (a,b)
        # M(rho) = inn + al*rho, al = sum 1/d_out + H ; R(rho) = al*rho ;  B(rho) = beta/rho, beta = sum of inner distances
        al = np.sum(1/out) + H; be = np.sum(dp[dp <= a])
        I_R += np.log((inn + al*b)/(inn + al*a))
        # int B/(M rho) d rho = int beta/(rho^2 (inn+al rho)) d rho, antiderivative by partial fractions
        if be > 0:
            G = lambda r: be*(-1/(inn*r) - al/inn**2*np.log(r/(inn + al*r)))
            I_B += G(b) - G(a)
    M_end = np.sum(np.minimum(1, 3.5/np.maximum(d, 1e-300))) + 3.5*H
    return I_R, np.log(M_end/m0), I_B, np.log(n)

print("(1) step 1 identities")
wR = 0; wB = -9; w = -9
for rep in range(3000):
    n = int(rng.integers(1, 40)); kind = rep % 4
    if kind == 0: z = 2*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    if kind == 1: z = 2*10**(-9*rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    if kind == 2: p = 2*np.sqrt(rng.random(max(1, n//4)))*np.exp(2j*np.pi*rng.random(max(1, n//4))); z = p[rng.integers(0, len(p), n)]
    if kind == 3: z = 1.9*(0.5**np.arange(n))*np.exp(2j*np.pi*rng.random(n))
    H = max(1.0, n*10**(1.5*rng.random())); j = int(rng.integers(0, n))
    IR, LR, IB, LB = step1(z, j, H)
    wR = max(wR, abs(IR - LR)); wB = max(wB, IB - LB); w = max(w, IR + IB - 2*np.log(n + 4*H))
print("   max |int R/M - log M(7/2)/M(0+)| = %.2e;  max (int B/M - log n) = %.3e (<=0);  max (int E - 2 log(n+4H)) = %.3e (<=0)" % (wR, wB, w))

# ---------------------------------------------------------------- Q
def Qfun(z, zeta, H):
    z = np.atleast_1d(z); a = 1/(z[:, None] - zeta[None, :]); m = np.abs(a)
    A1 = m.sum(1) + H; S0 = (m**2).sum(1); T = np.zeros(len(z)); D = np.abs(zeta[:, None] - zeta[None, :])
    m2 = m**2; T = np.einsum('ij,jk,ik->i', m2, D, m2)
    return (T + H*S0)/A1 + H, S0, A1, T

def EE(zeta, j, rho, H):
    d = np.abs(zeta[j] - zeta)[None, :]; rho = rho[:, None]
    M = np.minimum(1, rho/np.maximum(d, 1e-300)).sum(1) + H*rho[:, 0]
    R = np.where(d > rho, rho/np.maximum(d, 1e-300), 0).sum(1) + H*rho[:, 0]
    B = np.where(d <= rho, d/rho, 0).sum(1)
    return (B + R)/M

print("(2) pointwise bound of step 2")
worst = 0
for rep in range(800):
    n = int(rng.integers(1, 30)); kind = rep % 4
    if kind == 0: zeta = 2*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    if kind == 1: zeta = 1.4*10**(-6*rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    if kind == 2: zeta = 0.3 + 10**(-7*rng.random())*(rng.normal(size=n) + 1j*rng.normal(size=n))
    if kind == 3: p = 1.5*np.sqrt(rng.random(3))*np.exp(2j*np.pi*rng.random(3)); zeta = p[rng.integers(0, 3, n)]
    H = max(1.0, n*10**(1.5*rng.random()))
    j = rng.integers(0, n, 500); z = zeta[j] + 3.4*10**(-9*rng.random(500))*np.exp(2j*np.pi*rng.random(500)); z = z[np.abs(z) < 1.5]
    z = z[np.abs(z[:, None] - zeta[None, :]).min(1) > 1e-13]
    if len(z) == 0: continue
    Q = Qfun(z, zeta, H)[0]; rhs = np.full(len(z), H)
    for i in range(n):
        rho = np.abs(z - zeta[i]); rhs = rhs + 18*EE(zeta, i, rho, H)/rho**2
    worst = max(worst, (Q/rhs).max())
print("   max Q / (18 sum E_j/|z-zeta_j|^2 + H) = %.4f (<= 1)" % worst)

# ---------------------------------------------------------------- (3) deterministic integral
gx, gw = np.polynomial.legendre.leggauss(12)
def intQ(zeta, H, nth=48):
    """Integral over D_{3/2}: sum over distinct centres c of the integral over the Voronoi cell of c (polar coordinates, log radial grid)."""
    c, inv = np.unique(np.round(zeta, 15), return_inverse=True); tot = 0.0
    th = 2*np.pi*(np.arange(nth) + .5)/nth; e = np.exp(1j*th)
    for i, ci in enumerate(c):
        oth = np.delete(c, i); dmin = np.abs(oth - ci).min() if len(oth) else 1.0
        # break points in log rho: all distances to other centres
        lo = np.log(min(dmin, 1.0)*1e-7); br = [lo]
        ds = np.unique(np.abs(oth - ci)); br += list(np.log(ds[(ds > 0) & (ds < 3.5)]/2)) + list(np.log(ds[(ds > 0) & (ds < 3.5)])) + [np.log(3.5)]
        br = np.unique(np.array(br)); br = br[br >= lo]
        fine = [br[0]]
        for b in br[1:]:
            k = max(1, int(np.ceil((b - fine[-1])/1.2))); fine += list(np.linspace(fine[-1], b, k + 1)[1:])
        fine = np.array(fine)
        for a, b in zip(fine[:-1], fine[1:]):
            lr = (a + b)/2 + (b - a)/2*gx; r = np.exp(lr); w = gw*(b - a)/2*r**2*2*np.pi/nth
            z = (ci + r[:, None]*e[None, :]).ravel(); ww = np.repeat(w, nth)
            keep = np.abs(z) < 1.5
            if len(oth): keep &= np.abs(z[:, None] - oth[None, :]).min(1) > np.repeat(r, nth)
            if keep.any(): tot += np.sum(Qfun(z[keep], zeta, H)[0]*ww[keep])
    return tot

print("(3) int_{D_{3/2}} Q / (n log(n+4H) + H)   and   / explicit bound 72 pi n log(n+4H) + 9/4 pi H")
def show(name, zeta, H):
    n = len(zeta); I = intQ(zeta, H); a = n*np.log(n + 4*H) + H; b = 72*np.pi*n*np.log(n + 4*H) + 2.25*np.pi*H
    print("   %-34s n=%4d H=%7.0f  int Q=%10.1f   %.3f   %.4f" % (name, n, H, I, I/a, I/b)); return I/a
mx = 0
for n in (1, 4, 16, 64):
    mx = max(mx, show("single point, multiplicity n", np.zeros(n, complex), float(n)))
for n in (1, 4, 16): mx = max(mx, show("simple points on a line", np.linspace(-1, 1, n) + 0j, float(n)))
for g in (3, 5, 8, 12):
    s = 2.0/g; k = (np.arange(g) - (g - 1)/2)*s; z = (k[:, None] + 1j*k[None, :]).ravel()
    mx = max(mx, show("square grid", z, float(len(z))))
for L in (2, 4, 6, 7):
    z = np.array([0j])
    for l in range(L): z = np.concatenate([z/12 - 1, z/12 + 1])
    mx = max(mx, show("nested clusters, ratio 1/12", z, float(len(z))))
for L in (3, 5, 7):
    z = np.array([0j])
    for l in range(L): z = np.concatenate([z*1e-3 - 1, z*1e-3 + 1])
    mx = max(mx, show("nested clusters, ratio 1/1000", z, float(len(z))))
for n in (10, 30): mx = max(mx, show("moduli 2^-j", 1.4*0.5**np.arange(n)*np.exp(2.399963j*np.arange(n)), float(n)))
print("   max ratio %.3f" % mx)

# ---------------------------------------------------------------- (4) adversarial optimisation
delta = 0.01
def unpack(x, n):
    lr = np.clip(x[:n], -20, 18); ph = x[n:2*n]; a = np.exp(lr)*np.exp(1j*ph)      # clipped: |a_j| <= e^18, no overflow
    H = max(1.0, n)*np.exp(min(abs(x[2*n]), 12)); h = H*np.tanh(x[2*n+1])*np.exp(1j*x[2*n+2]); hp = H*np.tanh(x[2*n+3])*np.exp(1j*x[2*n+4])
    return a, H, h, hp
def quant(a, H, h, hp):
    m = np.abs(a); A1 = m.sum() + H; S0 = (m**2).sum(); S = S0 + H
    T = (np.abs(a[:, None] - a[None, :])*m[:, None]*m[None, :]).sum(); Q = (T + H*S0)/A1 + H
    W = a.sum() + h; W1 = -(a**2).sum() + hp
    return W, W1, A1, S0, S, T, Q
print("(4) Lemma 5, adversarial optimisation")
best_b = 0; minW = 9; minW2 = 9; mincos = 9; badG = 9
for n in (1, 2, 3, 4, 5):
    fb = fa1 = fa2 = fa3 = None
    def obj_b(x):
        a, H, h, hp = unpack(x, n); W, W1, A1, S0, S, T, Q = quant(a, H, h, hp)
        if abs(W) < 1e-9*A1: return 0.0                                              # rounding: W = 0 is excluded in Lemma 5(b)
        return -abs((W1*np.conj(W)**2).imag)/abs(W)**2/Q
    def pen(Q, S0): return 1e3*max(0, Q/(delta*S0) - 1)
    def obj_a1(x):
        a, H, h, hp = unpack(x, n); W, W1, A1, S0, S, T, Q = quant(a, H, h, hp); return abs(W)/A1 + pen(Q, S0)
    def obj_a2(x):
        a, H, h, hp = unpack(x, n); W, W1, A1, S0, S, T, Q = quant(a, H, h, hp); return abs(W)**2/S + pen(Q, S0)
    def obj_a3(x):
        a, H, h, hp = unpack(x, n); W, W1, A1, S0, S, T, Q = quant(a, H, h, hp); Y1 = -W1/W**2 if W != 0 else -1
        return (Y1.real/abs(Y1) if Y1 != 0 else 0) + pen(Q, S0)
    for rep in range(30):
        for which, f in (("b", obj_b), ("a1", obj_a1), ("a2", obj_a2), ("a3", obj_a3)):
            base = rng.uniform(1, 14); x0 = np.concatenate([base + (rng.normal(size=n)*(.02 if which != "b" else 1.0)), rng.uniform(0, 6.28)+rng.normal(size=n)*(.01 if which != "b" else 1.5), [rng.normal(), rng.normal(), rng.uniform(0, 6.3), rng.normal(), rng.uniform(0, 6.3)]])
            r = minimize(f, x0, method="Nelder-Mead", options=dict(maxiter=6000, maxfev=6000, xatol=1e-7, fatol=1e-10, adaptive=True))
            r = minimize(f, r.x, method="Nelder-Mead", options=dict(maxiter=6000, maxfev=6000, xatol=1e-7, fatol=1e-10, adaptive=True))
            if which == "b": best_b = max(best_b, -r.fun)
            if which == "a1": minW = min(minW, r.fun)
            if which == "a2": minW2 = min(minW2, r.fun)
            if which == "a3": mincos = min(mincos, r.fun)
    print("   n=%d: so far max |W|^2|Im Y'|/Q = %.4f (claim <=101);  under Q<S0/100: min |W|/A1 = %.4f (>=.5), min |W|^2/S = %.4f (>=.75), min cos arg Y' = %.4f (>0)" % (n, best_b, minW, minW2, mincos), flush=True)

# ---------------------------------------------------------------- (5)
print("(5) dichotomy (3.4) on random and near-degenerate data")
viol = 0; tot = 0; mg = 9; mr = 9; mS = 0
for rep in range(200000):
    n = int(rng.integers(1, 7)); base = rng.uniform(-1, 12); sp = 10**rng.uniform(-4, .5)
    a = np.exp(base + sp*rng.normal(size=n))*np.exp(1j*(rng.uniform(0, 6.28) + sp*rng.normal(size=n)))
    H = max(1.0, n)*np.exp(3*rng.random()); h = -a.sum() if rng.random() < .2 else H*rng.random()*np.exp(6.283j*rng.random())
    if abs(h) > H: h = h/abs(h)*H
    hp = H*rng.random()*np.exp(6.283j*rng.random()); W, W1, A1, S0, S, T, Q = quant(a, H, h, hp); tot += 1
    bad = (Q >= delta*S0) and (abs(W)**2 <= 2*S)
    if bad: mS = max(mS, S/Q)
    else:
        mg = min(mg, abs(W)**2/S); mr = min(mr, 1 + (-W1/W**2).real)
print("   good set: min |W|^2/S = %.4f (>= .75), min 1+Re Y' = %.4f (>= .5);  bad set: max S/Q = %.3f (<= 101);  %d points" % (mg, mr, mS, tot))
