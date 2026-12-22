"""Section 3.5: (3.12) with eps = c3*zeta1 (linear!), and the rotation number rho(zeta) of A^_zeta.
(d) independent check with the original operator: the number of eigenvalues of H below u+zeta in the band near u,
per lattice site, is computed by the inertia of the block-tridiagonal strip matrix; it must be 2*rho(zeta)."""
import numpy as np
from t4_cocycle import Model, interp, rotnum, om
lam, u = 2.5, 12.
def Ahat(s, zeta, full=False):
    md = Model(lam, u, s); md.setup(zeta); R = md.solve(); sg = md.sigma(R); X = md.X(md.p, md.q)
    P0 = np.array([md.N0k(t, u)[0].sum() for t in md.grid]); p0 = P0.mean()
    m = np.fft.fftfreq(md.M, 1 / md.M); c = np.fft.fft(p0 - P0); den = np.exp(2j * np.pi * m * om) - 1; den[0] = 1; c = c / den; c[0] = 0
    b = np.real(np.fft.ifft(c)); bp = md.shiftf(b, om); S = np.sqrt(1 + sg); Sp = md.shiftf(S, om)
    A = X * (Sp / S)[:, None, None]
    L = np.zeros((md.M, 2, 2)); L[:, 0, 0] = L[:, 1, 1] = 1; Li = L.copy(); L[:, 1, 0] = bp; Li[:, 1, 0] = -b
    k = (p0 / zeta) ** .25; K = np.diag([k, 1 / k]); Ki = np.diag([1 / k, k])
    return K @ L @ A @ Li @ Ki, p0, md
def dist(A, th):
    c, s = np.cos(2 * np.pi * th), np.sin(2 * np.pi * th); return max(np.linalg.norm(x - np.array([[c, -s], [s, c]]), 2) for x in A)
def frac_above(s, E, th1=.0321, n=6000, L=5):
    """fraction (per site of the diagonal) of eigenvalues of the original H (strip) that are > E, by Schur complements"""
    r = np.arange(-L, L + 1); T = np.zeros((2 * L + 1,) * 2)     # coupling of (n1,n1+r) to (n1+1,n1+1+r'): r'=r-1
    for i in range(1, 2 * L + 1): T[i, i - 1] = 1.
    off = np.diag(np.ones(2 * L), 1) + np.diag(np.ones(2 * L), -1); cnt = 0; Sinv = None
    for q in range(n):
        d = lam * (np.cos(2 * np.pi * (q * om + th1)) + np.cos(2 * np.pi * ((q + r) * om + th1 + .5 + s))) + u * (r == 0) - E
        B = np.diag(d) + off
        if Sinv is not None: B = B - T.T @ Sinv @ T
        ev, U = np.linalg.eigh(B); cnt += int((ev > 0).sum()); Sinv = (U / ev) @ U.T
    return cnt / n
print("(3.12), eps=c3*zeta1 with c3=.2:  sup|A^_zeta - R_theta(zeta)| / (zeta1+eps*zeta1^-.5) must stay bounded")
for z1 in (.1, .05, .025, .0125, .00625, .003125):
    # eps := sup_R |w| = 2 lam |sin(pi s)|
    s = np.arcsin(.2 * z1 / (2 * lam)) / np.pi; out = []
    for z in (z1, z1 / 2, z1 / 4):
        A, p0, md = Ahat(s, z); th = np.sqrt(z * p0) / (2 * np.pi); eps = 2 * lam * np.sin(np.pi * s)
        rho = rotnum(A, 40000); out.append((dist(A, th) / (z1 + eps * z1 ** -.5), np.abs(np.linalg.det(A) - 1).max(), rho, th))
    print(f" zeta1={z1:.6f} s={s:.2e}: ratios " + ", ".join(f"{o[0]:.2f}" for o in out) + f"; max|det-1|={max(o[1] for o in out):.0e}; rho(zeta1), rho(zeta1/4)={out[0][2]:.5f},{out[2][2]:.5f}; theta={out[0][3]:.5f},{out[2][3]:.5f};"
          f" |rho-theta|/zeta1^.5={max(abs(o[2]-o[3]) for o in out)/z1**.5:.4f}; |rho(I1)|/zeta1^.5={(out[0][2]-out[2][2])/z1**.5:.4f}", flush=True)
print("(d) 2*rho(zeta) against the eigenvalue count of the original operator in a strip of 6000 sites (error about 1/6000=1.7e-4)")
for s, z in ((0., .05), (0., .2), (.0005, .02), (.002, .05), (.002, .2), (.005, .1), (.005, .3)):
    A, p0, md = Ahat(s, z); rho = rotnum(A, 120000); cnt = 1 - frac_above(s, u + z)
    print(f" s={s} zeta={z}: 2 rho={2*rho:.5f}   count={cnt:.5f}   difference {2*rho-cnt:+.1e}", flush=True)
