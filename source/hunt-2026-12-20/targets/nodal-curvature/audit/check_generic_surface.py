"""Audit (AI-generated): K_phi for ALL eigenfunctions with 1 <= E <= Emax on one real-analytic torus of non-constant curvature,
g = rho (dx^2 + dy^2) on R^2/(2 pi Z)^2, rho = 1 + 0.35 cos x + 0.25 sin(x + 2 y) + 0.2 cos(3 y - x).  No symmetry, simple spectrum.
-Delta_0 phi = E rho phi is solved in a Fourier basis |p|,|q| <= B; K_phi = int |k_0 - d_nu sigma| ds, sigma = (1/2) log rho (formula (20)).
Also: length of the nodal set, and the Gauss-Bonnet test int_{closed smooth nodal lines} for the sign of (20) is replaced by the control 'wrong sign'.
Evidence only.
"""
import sys, time
import numpy as np
from scipy.linalg import eigh

B = 20; Emax = float(sys.argv[1]) if len(sys.argv) > 1 else 120.0
P = 2 * B + 1; idx = np.arange(-B, B + 1)
terms = {(1, 0): 0.175, (-1, 0): 0.175, (1, 2): -0.125j, (-1, -2): 0.125j, (-1, 3): 0.1, (1, -3): 0.1, (0, 0): 1.0}


def rho(x, y):
    r = sum(c * np.exp(1j * (p * x + q * y)) for (p, q), c in terms.items()).real
    rx = sum(1j * p * c * np.exp(1j * (p * x + q * y)) for (p, q), c in terms.items()).real
    ry = sum(1j * q * c * np.exp(1j * (p * x + q * y)) for (p, q), c in terms.items()).real
    return r, rx, ry


t0 = time.time()
n = P * P
R = np.zeros((n, n), complex)
pp, qq = np.meshgrid(idx, idx, indexing='ij'); pp = pp.ravel(); qq = qq.ravel()
for (a, b), c in terms.items():
    i, j = np.nonzero((np.abs(pp + a) <= B) & (np.abs(qq + b) <= B))[0], None
    tgt = (pp[i] + a + B) * P + (qq[i] + b + B)
    R[tgt, i] += c
# whiten with the (diagonal + 1) form: solve R v = mu (D + R) v, mu = 1/(E + 1)
D = np.diag((pp ** 2 + qq ** 2).astype(float))
mu, V = eigh(R, D + R, subset_by_value=[1 / (Emax + 1), np.inf])
E = 1 / mu - 1; order = np.argsort(E); E = E[order]; V = V[:, order]
print(f"{len(E)} eigenvalues up to {Emax} (time {time.time()-t0:.0f} s), first: {np.round(E[:8], 4)}; Weyl count {Emax*4*np.pi**2/(4*np.pi):.0f}", flush=True)

M = 1100; h = 2 * np.pi / M; g = (np.arange(M) + 0.5) * h
EX = np.exp(1j * np.outer(g, idx))


def curvature(c):
    """c[p,q] Fourier coefficients of a real function"""
    F = (EX @ c @ EX.T).real                       # F[ix, iy]
    K = Kw = L = 0.0
    for ax in (0, 1):
        G = np.concatenate([F, F[:1]], 0) if ax == 0 else np.concatenate([F, F[:, :1]], 1).T
        cc = c if ax == 0 else c.T                  # first index = running variable u, second = fixed variable w
        I, J = np.nonzero(G[:-1] * G[1:] < 0)       # u between g[I], g[I]+h ; w = g[J]
        u = g[I] + h * G[I, J] / (G[I, J] - G[I + 1, J]); lo = g[I]
        A0 = cc @ EX.T; A1 = cc @ (1j * idx[:, None] * EX.T); A2 = cc @ (-(idx[:, None] ** 2) * EX.T)     # (P, M)
        for it in range(4):
            e = np.exp(1j * np.outer(idx, u)); a0 = A0[:, J]
            f = (a0 * e).sum(0).real; fu = (1j * idx[:, None] * a0 * e).sum(0).real
            if it < 3:
                u = np.clip(u - f / np.where(fu == 0, 1e-300, fu), lo, lo + h)
        a1 = A1[:, J]; a2 = A2[:, J]
        fw = (a1 * e).sum(0).real; fuu = (-(idx[:, None] ** 2) * a0 * e).sum(0).real; fuw = (1j * idx[:, None] * a1 * e).sum(0).real; fww = (a2 * e).sum(0).real
        gn = np.hypot(fu, fw); w = g[J]
        k0 = -(fuu * fw ** 2 - 2 * fuw * fu * fw + fww * fu ** 2) / gn ** 3
        r, rx, ry = rho(u, w) if ax == 0 else rho(w, u)
        ru, rw = (rx, ry) if ax == 0 else (ry, rx)
        ds = 0.5 * (ru * fu + rw * fw) / (r * gn)
        wt = h * np.abs(fu) / gn
        K += (np.abs(k0 - ds) * wt).sum(); Kw += (np.abs(k0 + ds) * wt).sum(); L += (np.sqrt(r) * wt).sum()
    return K, Kw, L


res = []
for i in range(len(E)):
    if E[i] < 1:
        continue
    c = V[:, i].reshape(P, P); cr = c[::-1, ::-1].conj()
    k = np.argmax(np.abs(c)); ph = c.ravel()[k] / cr.ravel()[k]; c = c / np.sqrt(ph)          # make it real
    c = 0.5 * (c + c[::-1, ::-1].conj())
    if np.abs(c).max() < 1e-3 * np.abs(V[:, i]).max():
        c = 1j * V[:, i].reshape(P, P) / np.sqrt(ph); c = 0.5 * (c + c[::-1, ::-1].conj())
    K, Kw, L = curvature(c); res.append((E[i], K, Kw, L))
res = np.array(res)
print("   E range        number   mean K/E   max K/E   max K/E^{3/2}   mean length/E^{1/2}")
ed = [1, 5, 10, 20, 40, 60, 80, 100, 120, 160, 200]
for a, b in zip(ed[:-1], ed[1:]):
    s = res[(res[:, 0] >= a) & (res[:, 0] < b)]
    if len(s):
        print(f"[{a:4d},{b:4d})   {len(s):6d}   {np.mean(s[:,1]/s[:,0]):8.3f}  {np.max(s[:,1]/s[:,0]):8.3f}   {np.max(s[:,1]/s[:,0]**1.5):8.3f}        {np.mean(s[:,3]/np.sqrt(s[:,0])):8.3f}")
print(f"overall max K/E = {np.max(res[:,1]/res[:,0]):.3f} at E = {res[np.argmax(res[:,1]/res[:,0]),0]:.3f}; Gaussian prediction area/(pi sqrt 8) = {4*np.pi**2/(np.pi*np.sqrt(8)):.3f}; time {time.time()-t0:.0f} s")
