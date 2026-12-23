# Referee's numerical test of Lemma 3 and Lemma 4 (P306) for poles in bad position.
# Not a proof.  V = sum k_j w_j, w_j(x) = unit tangent vector at x towards y_j.
# (a) sigma{|V| <= kappa} by sampling, for kappa = 10^-1, ..., 10^-4; empirical exponent; ratio with the bound
#     |k|^2 delta^-1 kappa^(1/D) of Lemma 3 (constant C_d = 1; the bound is >= 1, i.e. trivial, for all kappa that can be sampled);
# (b) the lower bound R_* used in the proof against the largest sampled value of R = prod_eps |S W_eps|^2;
# (c) the Remez inequality of Lemma 4(b) for P = R: sigma{R <= eta max R} <= 45 c_d eta^(1/(2D)).
import itertools, sys
import numpy as np
from math import pi, log10, asin
rng = np.random.default_rng(3061222)
np.seterr(all='ignore')

def unit(v): v = np.asarray(v, float); return v/np.linalg.norm(v, axis=-1, keepdims=True)
def sep(Y):
    m = 1.0
    for a, b in itertools.combinations(Y, 2):
        t = np.arccos(np.clip(a@b, -1, 1)); m = min(m, t, pi-t)
    return m
def fields(x, Y):
    t = x@Y.T                                                     # n x q
    # sin of the distance from |y - t x| (stable near the poles)
    W = Y[None, :, :]-t[:, :, None]*x[:, None, :]
    s = np.sqrt((W**2).sum(2)); return s, W/s[:, :, None]
def logR(s, w, k):
    q = len(k); S = np.log10(s).sum(1); L = np.zeros(len(s))
    for eps in itertools.product((1, -1), repeat=q):
        v = np.einsum('j,njc->nc', np.array(eps)*k, w)
        L += 2*(S+0.5*np.log10((v**2).sum(1)))
    return L
def rot(d, th, i=0, j=1):
    y = np.zeros(d+1); y[i] = np.cos(th); y[j] = np.sin(th); return y
def configs(d):
    out = []
    e = np.eye(d+1)
    for dl in (0.3, 0.03, 0.003):
        out.append(("nearly equal pair", np.array([e[0], rot(d, dl)])))
        out.append(("nearly antipodal pair", np.array([e[0], -rot(d, dl)])))
        out.append(("three poles, great circle, two close", np.array([e[0], rot(d, dl), rot(d, 1.1)])))
        out.append(("three close poles on a great circle", np.array([e[0], rot(d, dl), rot(d, 2*dl)])))
    out.append(("three poles, great circle, 60 deg", np.array([e[0], rot(d, pi/3), rot(d, 2*pi/3)])))
    out.append(("orthogonal frame e1,e2,e3", e[:3]))
    out.append(("orthogonal pair", e[:2]))
    out.append(("regular tetrahedron, 3 vertices", unit(np.array([[1, 1, 1]+[0]*(d-2), [1, -1, -1]+[0]*(d-2), [-1, 1, -1]+[0]*(d-2)]))))
    if d == 3: out.append(("orthogonal frame e1..e4", e))
    return out
c_d = {2: 0.5, 3: 2/pi}
KAP = (1e-1, 1e-2, 1e-3, 1e-4)
n = 1500000
worst = {}
for d in (2, 3):
    x = unit(rng.normal(size=(n, d+1)))
    print("d = %d, %d sample points" % (d, n))
    for name, Y in configs(d):
        q = len(Y); dl = sep(Y); s, w = fields(x, Y)
        # all k with entries in {+-1,+-2,+-3} (k_1 > 0): keep the one with the largest sublevel set at kappa = 10^-2
        best = None
        for kk in itertools.product((1, 2, 3), *([(-3, -2, -1, 1, 2, 3)]*(q-1))):
            if q == 4 and max(map(abs, kk)) > 1: continue
            a = np.linalg.norm(np.einsum('j,njc->nc', np.array(kk, float), w[:200000]), axis=1)
            m = np.mean(a <= 0.02)
            if best is None or m > best[0]: best = (m, kk)
        k = np.array(best[1], float); K = np.abs(k).sum(); D = (q+1)*2**(q+1)
        a = np.linalg.norm(np.einsum('j,njc->nc', k, w), axis=1)
        meas = [np.mean(a <= kp) for kp in KAP]
        slope = log10(meas[1]/meas[2]) if meas[2] > 2e-5 else float('nan')
        ratio = max(m*dl/(K*K*kp**(1/D)) for m, kp in zip(meas, KAP))
        L = logR(s, w, k); mx = L.max()
        tau = 2.0**(-q)*0.9; rho = tau*dl/(18*K)
        Rst = 2**(q+1)*log10((rho/2)*(dl/3)**(q-1)*tau/2)
        rem = max(np.mean(L <= mx-h)/(45*c_d[d]*10**(-h/(2*D))) for h in (0.5, 1, 2, 4, 8, 12, 16, 24, 32, 48, 64))
        up = np.max(L-(2*np.log10(a)+2*(2**q-1)*log10(K)))          # (2.1): must be <= 0
        print("  %-38s delta=%.3f k=%-14s sigma{|V|<=1e-1..1e-4} = %s  exponent(1e-2..1e-3) %.2f | (measure)/(bound, C=1) max %.1e | log10 max R = %.1f >= log10 R_* = %.1f: %s | Remez ratio %.1e | (2.1) %s"
              % (name, dl, tuple(int(v) for v in k), ' '.join("%.1e" % m for m in meas), slope, ratio, mx, Rst, mx >= Rst, rem, up < 1e-6)); sys.stdout.flush()

print("random search, d = 2, q = 2, 3: largest value of sigma{|V|<=kappa} * delta / kappa, kappa = 0.003 (exponent 1 would need this bounded)")
x = unit(rng.normal(size=(300000, 3))); top = []
for trial in range(400):
    q = rng.integers(2, 4); base = unit(rng.normal(size=3)); Y = [base]
    for _ in range(q-1):
        r = 10**rng.uniform(-1.7, 0.3); v = rng.normal(size=3); v -= (v@base)*base; v = unit(v)
        y = np.cos(r)*base+np.sin(r)*v; Y.append(y*rng.choice([-1, 1]))
    Y = np.array(Y); dl = sep(Y)
    if dl < 0.01: continue
    k = rng.integers(1, 4, size=q)*rng.choice([-1, 1], size=q)
    s, w = fields(x, Y); a = np.linalg.norm(np.einsum('j,njc->nc', k.astype(float), w), axis=1)
    m = np.mean(a <= 0.003); top.append((m*dl/0.003, m, dl, q, tuple(int(v) for v in k)))
top.sort(reverse=True)
for t in top[:5]: print("  %.2f  measure %.4f delta %.3f q=%d k=%s" % t)

print("Lemma 4(a) against the sharp trigonometric Remez bound T_{2D}(1/sin(m/4)) (Tikhonov-Yuditskii, arXiv:1809.09726): max over m, D of sharp/(45/m)^{2D}, in log10")
w = -1e9
for D in (1, 2, 3, 5, 8, 24, 64):
    for m in np.linspace(0.05, 2*pi, 400):
        u = 1/np.sin(m/4); lt = (2*D*np.arccosh(max(u, 1.0))+np.log((1+np.exp(-4*D*np.arccosh(max(u, 1.0))))/2))/np.log(10)
        w = max(w, lt-2*D*log10(45/m))
print("  %.3f  (<= 0 means that Lemma 4(a) is implied by the sharp inequality)" % w)
