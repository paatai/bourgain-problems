"""Lemmas 12-14, formula (3.8), normal form (3.12), rotation number, and the comparison with the ORIGINAL operator.

For a phase theta the matrix N_theta(u+zeta) is computed in a finite window (off-diagonal strip), the fixed point
(3.6) is solved on a grid of phases theta in [0,1) with trigonometric interpolation, and then
 (a) the identity (3.8),
 (b) the residual of the original operator on the two-particle function built from the recursion (Lemma 13),
 (c) the distance (3.12) of the normal form to the rotation, for zeta1 -> 0 with eps = c3*zeta1,
 (d) 2*rotation number against the number of eigenvalues of the original operator in (u,u+zeta) per site
are printed.
"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from common import strip, GOLD

om = GOLD
class Model:
    def __init__(s, lam, u, shift, Lwin=14, W=8, ngrid=64, kmax=8):
        # shift = theta2-theta1-1/2 ; w(theta)=a(theta)-a(theta+shift), a=lam cos
        s.lam, s.u, s.shift, s.Lw, s.W, s.M, s.kmax = lam, u, shift, Lwin, W, ngrid, kmax
        s.a = lambda x: lam * np.cos(2 * np.pi * x)
        s.w = lambda x: s.a(x) - s.a(x + shift)
        # window of sites (n,m), |n-m|<=W, n in [-Lw,Lw]
        n = np.arange(-Lwin, Lwin + 1)
        s.sites = [(i, i + r) for i in n for r in range(-W, W + 1) if r != 0 and abs(i + r) <= Lwin]
        s.ix = {p: q for q, p in enumerate(s.sites)}
        r, c, v = [], [], []
        for (i, j), q in s.ix.items():
            for (di, dj, val) in ((1, 0, 1.), (-1, 0, 1.), (0, 1, -1.), (0, -1, -1.)):
                p = s.ix.get((i + di, j + dj))
                if p is not None: r.append(q); c.append(p); v.append(val)
        s.hop = sp.csc_matrix((v, (r, c)), shape=(len(s.sites),) * 2)
        s.nn = np.array([p[0] for p in s.sites]); s.mm = np.array([p[1] for p in s.sites])
        J = sp.lil_matrix((len(s.sites), 2 * Lwin))            # f_n on bonds n=-Lw..Lw-1
        for b, i in enumerate(range(-Lwin, Lwin)):
            J[s.ix[(i, i + 1)], b] = 1; J[s.ix[(i + 1, i)], b] = -1
        s.J = J.tocsc()
    def pot(s, th):
        return s.a(th + s.nn * om) - s.a(th + s.mm * om) + s.w(th + s.mm * om)
    def N0k(s, th, z):
        """row N_theta(z)_{0,k}, k=-kmax..kmax"""
        A = sp.diags(z - s.pot(th)) - s.hop
        X = sla.spsolve(A.tocsc(), s.J).toarray()
        Mm = s.J.T @ X
        Nn = np.linalg.inv(Mm); s.lastM = Mm
        c = s.Lw
        return Nn[c, c - s.kmax:c + s.kmax + 1], Nn
    def setup(s, zeta):
        s.zeta = zeta; g = np.arange(s.M) / s.M
        s.Nk = np.array([s.N0k(t, s.u + zeta)[0] for t in g])   # grid x (2kmax+1)
        s.grid = g
    def shiftf(s, F, d):
        """values on the grid of F(.+d) for a function given on the grid (trigonometric interpolation)"""
        m = np.fft.fftfreq(s.M, 1 / s.M)
        return np.real(np.fft.ifft(np.fft.fft(F, axis=0) * np.exp(2j * np.pi * m * d).reshape((-1,) + (1,) * (F.ndim - 1)), axis=0))
    def X(s, p, q):
        g = s.grid; h = s.w(g + om) - s.zeta
        return np.stack([np.stack([1 + h * p, h * (1 + q)], -1), np.stack([p, 1 + q], -1)], -2)
    def rows(s, p, q):
        K = s.kmax; X = s.X(p, q); out = np.zeros((s.M, 2 * K + 1, 2)); P = np.tile(np.eye(2), (s.M, 1, 1)); out[:, K] = P[:, 0]
        for k in range(1, K + 1):                               # X^{(k)} = X(theta_{k-1}) X^{(k-1)}
            P = s.shiftf(X, (k - 1) * om) @ P; out[:, K + k] = P[:, 0]
        P = np.tile(np.eye(2), (s.M, 1, 1))
        for k in range(1, K + 1):                               # X^{(-k)} = X(theta_{-k})^{-1} X^{(-k+1)}
            P = np.linalg.inv(s.shiftf(X, -k * om)) @ P; out[:, K - k] = P[:, 0]
        return out
    def solve(s, it=60):
        p = s.Nk.sum(1); q = 0 * p; hist = []
        for _ in range(it):
            R = s.rows(p, q); new = np.einsum('gk,gkc->gc', s.Nk, R)
            hist.append(abs(new[:, 0] - p).max() + abs(new[:, 1] - q).max()); p, q = new[:, 0], new[:, 1]
            if hist[-1] < 1e-13: break
        s.p, s.q, s.hist = p, q, hist; return s.rows(p, q)
    def sigma(s, R):
        """sigma(theta)=sum_{i>=0>m} N_theta(u+zeta)_{i,m}(x_i1 x_m2-x_i2 x_m1);  N_{i,m}=N_{m-i}(theta_i)"""
        K = s.kmax; sg = np.zeros(s.M)
        for i in range(0, K):
            Ni = s.shiftf(s.Nk, i * om)
            for m in range(-K + i, 0):
                sg += Ni[:, K + m - i] * (R[:, K + i, 0] * R[:, K + m, 1] - R[:, K + i, 1] * R[:, K + m, 0])
        return sg
def interp(F, x):
    M = F.shape[0]; m = np.fft.fftfreq(M, 1 / M); c = np.fft.fft(F, axis=0) / M
    return np.real(np.tensordot(np.exp(2j * np.pi * np.outer(np.atleast_1d(x), m)), c, axes=(1, 0)))

def rotnum(A, n=200000, th0=.1234):
    """rotation number in full turns of the cocycle given on a grid (A close to a small rotation: lift by continuity)"""
    m = np.fft.fftfreq(A.shape[0], 1 / A.shape[0]); x = th0 + om * np.arange(n)
    B = interp(A, x % 1.)
    y = np.array([1., 0.]); tot = 0.
    b = B.reshape(n, 4).tolist(); y0, y1 = 1., 0.
    from math import atan2, hypot
    for (a11, a12, a21, a22) in b:
        z0, z1 = a11 * y0 + a12 * y1, a21 * y0 + a22 * y1
        tot += atan2(y0 * z1 - y1 * z0, y0 * z0 + y1 * z1); r = hypot(z0, z1); y0, y1 = z0 / r, z1 / r
    return tot / (2 * np.pi * n)

if __name__ == '__main__':
    lam, u = 2.5, 12.
    print("(L12) beta/4 <= N_theta, 1/u <= M_theta <= 4/beta  (beta = u-L(a), L(a) from finite sections of h_theta)")
    n = np.arange(-400, 401); h = np.diag(lam * np.cos(2 * np.pi * (n * om + .1))) + np.diag(np.ones(800), 1) + np.diag(np.ones(800), -1)
    e = np.linalg.eigvalsh(h); La = e[-1] - e[0]; beta = u - La
    for sh in (0., .003):
        md = Model(lam, u, sh); lo, hi, nmin, dec = 9, 0, 9, []
        for t in np.arange(12) / 12:
            r, Nn = md.N0k(t, u); ev = np.linalg.eigvalsh((md.lastM + md.lastM.T) / 2); lo = min(lo, ev[0]); hi = max(hi, ev[-1]); nmin = min(nmin, np.linalg.eigvalsh((Nn + Nn.T) / 2)[0]); dec.append(np.abs(r))
        print(f"  shift={sh}: L(a)={La:.4f} beta={beta:.4f};  1/u={1/u:.4f} <= [{lo:.4f},{hi:.4f}] <= 4/beta={4/beta:.4f};  min N={nmin:.4f} >= beta/4={beta/4:.4f};  max_theta|N_k|, k=0..6:", np.round(np.max(dec, 0)[md.kmax:md.kmax + 7], 6))
    print("(L14, (3.8), L13)")
    for sh, z in ((0., .02), (.0005, .02), (.002, .05), (.004, .1), (.01, .2), (.003, -.05)):
        md = Model(lam, u, sh); md.setup(z); R = md.solve(); sg = md.sigma(R); X = md.X(md.p, md.q)
        det = np.linalg.det(X); res = (1 + md.shiftf(sg, om)) * det - (1 + sg)
        P0 = np.array([md.N0k(t, u)[0].sum() for t in md.grid])
        nu = abs(z) + max(abs(md.w(md.grid)))
        # Lemma 13: build D,f from the recursion at theta=.2718, then R, and test the original operator
        th = .2718; LL = 40; Y = {0: np.array([.3, 1.])}
        for k in range(LL): Y[k + 1] = interp(X, (th + k * om) % 1)[0] @ Y[k]
        for k in range(LL): Y[-k - 1] = np.linalg.solve(interp(X, (th - (k + 1) * om) % 1)[0], Y[-k])
        D = {k: Y[k][1] for k in Y}
        big = Model(lam, u, sh, Lwin=LL, W=8)
        dD = np.array([D[i + 1] - D[i] for i in range(-LL, LL)])
        Rv = sla.spsolve((sp.diags(u + z - big.pot(th)) - big.hop).tocsc(), big.J @ dD)
        # original H: psi(n,m)=(-1)^m A(n,m)
        A = {p: Rv[q] for p, q in big.ix.items()}; A.update({(i, i): D[i] for i in D})
        psi = lambda i, j: (-1) ** abs(j) * A.get((i, j), 0.)
        V = lambda i, j: lam * (np.cos(2 * np.pi * (i * om + th)) + np.cos(2 * np.pi * (j * om + th + .5 + sh))) + u * (i == j)
        rr = max(abs(psi(i + 1, j) + psi(i - 1, j) + psi(i, j + 1) + psi(i, j - 1) + (V(i, j) - u - z) * psi(i, j))
                 for i in range(-20, 21) for j in range(i - 6, i + 7))
        mx = max(abs(v) for k, v in D.items() if abs(k) <= 21)
        print(f"  s={sh} zeta={z:+.3f} nu={nu:.4f}: fixed point error {md.hist[-1]:.1e} in {len(md.hist)} it.; |q|/nu={abs(md.q).max()/nu:.2f} |p-P|/nu^.5={abs(md.p-P0).max()/nu**.5:.2f} |sigma|/nu={abs(sg).max()/nu:.2f}; |det X-1|={abs(det-1).max():.1e}, (3.8) residual {abs(res).max():.1e}; |(H-E)psi|/max|D|={rr/mx:.1e}", flush=True)
