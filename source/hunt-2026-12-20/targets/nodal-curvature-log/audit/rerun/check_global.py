"""Sanity checks for the global part (sections 6, 7) with exact solutions of Delta u + k^2 u = 0 (flat metric, V = k^2, k = 0.05).
u = Re sum c_m J~_m,   J~_m(z) = m! (2/k)^m J_m(k|z|) e^{i m theta} = z^m 0F1(;m+1;-k^2|z|^2/4),
d J~_m = m J~_{m-1},   dbar J~_m = -(k^2/4)/(m+1) J~_{m+1}.   Coefficients c_m: Taylor coefficients of a holomorphic f with
prescribed critical points, so u is close to Re f.   Dong's function v = log(|grad u|^2 + (k^2/2) u^2), |grad v| = 2|dG||G|/Lambda, G = 2 du.

 L7: Delta v >= -k^2 (finite differences)
 L8: n <= C(1+nu),        n = zeros of g = 2 d(u/p) in |z|<2 (winding number), nu = flux of grad v through |z|=5 plus 25 pi k^2
 L9: int_{|z|<1} |grad v| <= C(1+N)
 L12: N <= C(1+|Z cap D_11|), |Z| estimated from below by sign changes on circles (coarea)
"""
import numpy as np
rng = np.random.default_rng(5)
k = 0.05

def basis(z, M):                     # J~_m(z), m = 0..M+2
    x = -(k*np.abs(z))**2/4; out = []
    for m in range(M+3):
        t = np.ones_like(x); s = t.copy()
        for j in range(1, 14):
            t = t*x/(j*(m+j)); s = s+t
        out.append(s*z**m)
    return out

def fields(z, c):
    M = len(c)-1; J = basis(z, M); u = np.zeros(z.shape); G = np.zeros(z.shape, complex); D = np.zeros(z.shape, complex)
    q = k*k/4
    for m in range(M+1):
        u = u+np.real(c[m]*J[m])
        G = G+(m*c[m]*J[m-1] if m > 0 else 0)+np.conj(-c[m]*q/(m+1)*J[m+1])
        D = D+(m*(m-1)*c[m]*J[m-2] if m > 1 else 0)+np.conj(c[m]*q*q/((m+1)*(m+2))*J[m+2])
    p = J[0].real; dp = -(k*k/2)*np.conj(J[1])          # 2 d p
    g = G/p-u*dp/p**2
    Lam = np.abs(G)**2+k*k/2*u*u
    return u, G, D, g, Lam

def poly(zeta, phase):               # f with f' = e^{i phase} prod (z - zeta_j), normalised so that f(zb) is imaginary
    c = np.poly(zeta)[::-1]*np.exp(1j*phase); d = np.concatenate([[0], c/np.arange(1, len(c)+1)])
    return d

def circle(R, K): return R*np.exp(2j*np.pi*np.arange(K)/K)

def config(kind, n):
    r = rng.random
    if kind == "uniform": return 1.9*np.sqrt(r(n))*np.exp(2j*np.pi*r(n))
    if kind == "cluster": return 10**(-3*r())*np.sqrt(r(n))*np.exp(2j*np.pi*r(n))
    if kind == "geom": return 1.5*10**(-2.*r(n))*np.exp(2j*np.pi*r(n))
    if kind == "power": return np.full(n, 0j)
    if kind == "outer": return (1.5+3*r(n))*np.exp(2j*np.pi*r(n))

worst8, worst9, worst12, worst7, err7, big7 = {}, {}, {}, 1e9, [], 0
for rep in range(400):
    kind = ["uniform", "cluster", "geom", "power", "outer"][rep % 5]; n0 = int(rng.integers(1, 22))
    zeta = config(kind, n0); c = poly(zeta, 2*np.pi*rng.random())
    zb = np.array([.95*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())])
    c[0] = 0; c[0] = -fields(zb, c)[0][0]/basis(zb, 0)[0].real[0]       # u(zb) = 0, so Z meets D_1
    big = max(abs(c)); c = c/big
    th = 4096
    u8 = np.abs(fields(circle(8, th), c)[0]).max(); u1 = np.abs(fields(circle(1, th), c)[0]).max(); N = np.log(u8/u1)
    g = fields(circle(2, 1 << 15), c)[3]; n = int(round(np.sum(np.angle(np.roll(g, -1)/g))/(2*np.pi)))
    K = 1 << 14; z5 = circle(5, K); _, G, D, _, L = fields(z5, c); nu = np.sum(np.real(2*D*np.conj(G)/L*z5/5))*2*np.pi*5/K+25*np.pi*k*k
    # area integral of |grad v| over D_1: random points (3e4), density adapted to the critical points
    m = 30000; j = rng.integers(0, n0+1, m); cen = np.concatenate([zeta, [0]])[j]; rad = 7*10**(-7*rng.random(m)); z = cen+rad*np.exp(2j*np.pi*rng.random(m))
    allc = np.concatenate([zeta, [0]]); dens = np.mean(1/(2*np.pi*np.log(10**7)*np.abs(z[:, None]-allc[None, :])**2), 1); ok = np.abs(z) < 1
    _, G, D, _, L = fields(z[ok], c); I9 = np.sum(2*np.abs(D)*np.abs(G)/L/dens[ok])/m
    # sign changes on circles R in (0,11): coarea lower bound of |Z cap D_11|
    Zl = 0
    for R in np.arange(.25, 11, .5):
        s = np.sign(fields(circle(R, 2048), c)[0]); Zl += .5*np.sum(s != np.roll(s, 1))
    # L7: the exact formula Delta v = 2k^2|dG|^2 u^2/Lambda^2 - k^2|G|^2/Lambda (>= -k^2) against finite differences,
    # step h = d/100, d = distance to the nearest critical point; the error is measured in units of n/d^2
    z = 3*np.sqrt(rng.random(300))*np.exp(2j*np.pi*rng.random(300)); d = np.minimum(1, np.abs(z[:, None]-allc[None, :]).min(1)); h = d/100
    cond = np.polyval(np.abs(c)[::-1], np.abs(z))/np.abs(z)/np.sqrt(fields(z, c)[4]); z, d, h = (t[cond < 1e4] for t in (z, d, h))
    if len(z) == 0: z, d, h = np.array([2.9+0j]), np.array([1.]), np.array([.01])
    u, G, D, _, L = fields(z, c); ex = 2*k*k*np.abs(D)**2*u**2/L**2-k*k*np.abs(G)**2/L
    f = lambda zz: np.log(fields(zz, c)[4])
    lap = (16*(f(z+h)+f(z-h)+f(z+1j*h)+f(z-1j*h))-(f(z+2*h)+f(z-2*h)+f(z+2j*h)+f(z-2j*h))-60*f(z))/(12*h**2)
    worst7 = min(worst7, ex.min()); err7.extend(np.abs(lap-ex)*d**2/(n0+1)); big7 = max(big7, ex.max())
    for w, x in ((worst8, n/(1+nu)), (worst9, I9/(1+N)), (worst12, N/(1+Zl))): w[kind] = max(w.get(kind, 0), x)
print("L7  min of the exact formula for Delta v: %.5g (bound -k^2 = %.5g); max %.3g; |finite difference - formula| d^2/(n+1): median %.1e, 99%% quantile %.1e, max %.1e (%d points)" % (worst7, -k*k, big7, np.median(err7), np.quantile(err7, .99), max(err7), len(err7)))
for name, w in (("L8  max n/(1+nu)            ", worst8), ("L9  max int|grad v|/(1+N)   ", worst9), ("L12 max N/(1+|Z cap D_11|)  ", worst12)):
    print(name, {a: round(float(b), 4) for a, b in w.items()})
