# Audit of P128, Theorem E: test of the main estimate (Section 6) on an explicit non-zero function.
# Half-plane model.  E = symmetric Cantor set in [0,1], eps_j = beta/(j+beta), beta > 1, so P_k ~ k^{-beta}, sum P_k < oo, E is a Beurling-Carleson set.
# F = (G_1(z)/(z+i)^3)^{1+s} outer, |G_1(x)| = (x-a)(b-x)/(b-a) on each gap (a,b), |x(x-1)| outside [0,1].  So F = F' = 0 on E, u = Re F, and
# F' = u_x - i u_y plays the role of -i Phi:  g = Re F' on the gaps, int_gap g = 0, "Re Phi" = -u_y = 0 on E.
# Field of the gaps of generation <= k:  Phi_k(x) = (1/pi) int_{gaps of gen <= k} Re F'(t)/(t-x) dt.   The theorem says: |Phi_k| is exponentially small on E_k
# (up to small gaps near large ones), although each single term is of size 1.  Expected for this F: size 2^{-k(1+s beta)/(beta-1)}.
# Finite stage: gaps of generation <= J exactly, on the arcs of generation J a constant modulus with the right mean value of log|G_1|.
import sys, numpy as np
from scipy.special import spence
beta, s, J, kmax = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
eps = lambda j: beta / (j + beta)
L = [1.0]; arcs = np.array([0.0]); gaps = []                               # left end points
for j in range(1, J + 1):
    Lj = 0.5 * (1 - eps(j)) * L[-1]
    gaps.append((j, arcs + Lj, eps(j) * L[-1])); arcs = np.sort(np.concatenate([arcs, arcs + L[-1] - Lj])); L.append(Lj)
A = np.concatenate([g[1] for g in gaps]); H = np.concatenate([np.full(len(g[1]), g[2]) for g in gaps])
# mean of log|G_1| over an arc of generation J (all later gaps): sum_{m>J} (P_{m-1}-P_m)/P_J (log(length of the gap) - 2)
mean = 0.0; logL = np.log(L[J]); rem = 1.0
for m in range(J + 1, J + 200000):
    e = eps(m); mean += rem * e * (np.log(e) + logL - 2); logL += np.log(0.5 * (1 - e)); rem *= 1 - e
mean += rem * (logL - 2)                                                    # negligible tail
AA = np.concatenate([A, arcs]); HH = np.concatenate([H, np.full(len(arcs), L[J])])
LG = np.concatenate([np.log(H), np.full(len(arcs), mean)]); TY = np.concatenate([np.ones(len(A)), np.zeros(len(arcs))])
def logG(z):                                                                # log G_1 and its derivative at a point z (boundary value from above)
    ze = (z - AA) / HH + 1e-18j; iz = 1 / ze; v = 1 / (1 - ze)
    lg = np.log(-(1 - ze) * iz); lg1 = np.log(1 - iz); lg2 = np.log(1 - v)
    S = np.sum(LG * lg + TY * (spence(1 - iz) - spence(1 - v)))
    D = np.sum((-LG * iz * v + TY * (lg1 * iz + lg2 * v)) / HH)
    z = z + 1e-18j; iz = 1 / z; v = 1 / (1 - z)
    K = spence(1 - iz) - spence(1 - v); Kp = np.log(1 - iz) * iz + np.log(1 - v) * v
    return np.log(z) + np.log(z - 1 + 0j) + (S - K) / (np.pi * 1j), 1 / z + 1 / (z - 1) + (D - Kp) / (np.pi * 1j)
def Fp(x):
    lG, dG = logG(x); f = np.exp((1 + s) * (lG - 3 * np.log(x + 1j)))
    return f, f * (1 + s) * (dG - 3 / (x + 1j))
# tanh-sinh nodes on (0,1), given by the distances to both end points
NQ = int(sys.argv[5]) if len(sys.argv) > 5 else 241; tt = np.linspace(-2.6, 2.6, NQ); dt = tt[1] - tt[0]; q = np.pi / 2 * np.sinh(tt)
n0 = 1 / (1 + np.exp(-2 * q)); w0 = dt * np.pi / 2 * np.cosh(tt) / (2 * np.cosh(q) ** 2)
T, W, GEN = [], [], []
for j, a, h in gaps[:kmax]:
    for a1 in a: T.append(a1 + h * n0); W.append(h * w0); GEN.append(np.full(len(n0), j))
for sg in (-1, 1): tau = sg * n0; T.append(0.5 + 0.5 / tau); W.append(w0 / (2 * tau ** 2)); GEN.append(np.zeros(len(n0)))
T, W, GEN = map(np.concatenate, (T, W, GEN))
g = np.empty(len(T)); mx = 0
for i, t in enumerate(T): fp = Fp(t)[1]; g[i] = fp.real; mx = max(mx, abs(fp))
print('beta=%g s=%g J=%d: sup|F\'| on the nodes = %.3g; |F| on E_J ~ %.1e; largest |int_gap g|/(length sup) = %.1e' % (beta, s, J, mx, np.exp((1 + s) * mean),
      max(abs(np.sum((g * W)[GEN == 0])) / mx, max(abs(np.sum((g * W)[i:i + NQ])) for i in range(0, len(T) - 2 * NQ, NQ)) / mx)))
rel = np.linspace(0.1, 0.9, 17); prev = None
print(' k    max|Phi_k| on E_k   median      largest single term   ratio to k-1   predicted ratio %.3f' % 2 ** (-(1 + s * beta) / (beta - 1)))
st = np.array([0.0]); LL = 1.0
for k in range(1, kmax + 1):
    Lk = L[k]; st = np.sort(np.concatenate([st, st + L[k - 1] - Lk])); m = GEN <= k
    xs = (st[:, None] + Lk * rel[None, :]).ravel(); xs = xs if len(xs) < 1200 else xs[np.random.default_rng(0).choice(len(xs), 1200, replace=False)]
    big = 0; val = []
    for x in xs:
        c = g[m] * W[m] / (T[m] - x) / np.pi / mx; val.append(abs(c.sum())); big = max(big, max(abs(c[GEN[m] == j].sum()) for j in range(0, k + 1)))
    M = max(val); i = int(np.argmax(val)); d = np.abs(xs[i] - T[m]); n = int(np.argmin(d))
    print('%2d    %.3e          %.3e   %.3e             %s   | max at distance %.2f L_k from a gap of generation %d' % (k, M, np.median(val), big, '%.3f' % (M / prev) if prev else '     ', d[n] / Lk, GEN[m][n])); prev = M
