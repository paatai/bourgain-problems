"""AUDIT-C, P178: the boundary data exp(i lam z) in the limit lam -> infinity with q = lam*eps fixed.
Near a flat boundary the minimizer does not depend on the third variable; in units of 1/lam it is a minimizer on
(R/2 pi Z) x (0,H), u(z,0)=exp(iz), natural condition at d=H, with eps replaced by q. ||g||^2 per period = 2 pi.
Printed: TB = int e/log(2+d/q), Z = int zeta^{1/2}|grad u|^2, J = int |det grad u|, V, each divided by 2 pi.
Usage: halfplane.py q1,q2,... points_per_q H
"""
import sys, time, os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

T0 = time.time()


class Strip:
    def __init__(s, q, ppq, H):
        s.q = q
        h = min(q / ppq, 0.02)
        s.M = int(np.ceil(2 * np.pi / h / 2) * 2)
        s.h = 2 * np.pi / s.M
        s.K = int(round(H / s.h))
        s.z = s.h * np.arange(s.M)
        s.d = s.h * np.arange(s.K + 1)
        s.wt = np.ones(s.K + 1)
        s.wt[0] = s.wt[-1] = .5
        lam = (2 - 2 * np.cos(2 * np.pi * np.arange(s.M) / s.M)) / s.h ** 2
        s.lam = lam

    def factor(s, c):
        """LU of the tridiagonal systems for -Lap + c, Dirichlet at k=0, natural at k=K (row K halved)."""
        K, h2 = s.K, s.h ** 2
        s.off = -1 / h2
        dg = s.lam + c + 2 / h2
        s.piv = np.empty((K, s.M))
        s.piv[0] = dg
        for k in range(1, K):
            dk = dg if k < K - 1 else dg / 2
            s.piv[k] = dk - s.off ** 2 / s.piv[k - 1]

    def prec(s, r):
        f = np.fft.fft(r[1:], axis=1)
        for k in range(1, s.K):
            f[k] -= s.off / s.piv[k - 1] * f[k - 1]
        f[-1] /= s.piv[-1]
        for k in range(s.K - 2, -1, -1):
            f[k] = (f[k] - s.off * f[k + 1]) / s.piv[k]
        out = np.zeros_like(r)
        out[1:] = np.fft.ifft(f, axis=1)
        return out

    def stiff(s, u):
        """gradient of (1/2) int |grad u|^2, divided by h^2 (row K has half weight)."""
        g = s.wt[:, None] * (2 * u - np.roll(u, 1, 1) - np.roll(u, -1, 1))
        d = np.diff(u, axis=0)
        g[1:] += d
        g[:-1] -= d
        g[0] = 0
        return g / s.h ** 2

    def energy(s, u):
        a = np.abs(np.roll(u, -1, 1) - u) ** 2 * s.wt[:, None]
        b = np.abs(np.diff(u, axis=0)) ** 2
        return .5 * (a.sum() + b.sum()) + s.h ** 2 * np.sum(s.wt[:, None] * (1 - np.abs(u) ** 2) ** 2) / (4 * s.q ** 2)

    def solve(s, u, itmax=3000, tol=1e-9, tlim=400):
        W = s.wt[:, None] * s.h ** 2
        kap = 1 / (4 * s.q ** 2)
        s.factor(min(1 / s.q ** 2, 50.) * .5)
        D = None
        hist = []
        t1 = time.time()
        for it in range(itmax):
            a = 1 - np.abs(u) ** 2
            Su = s.stiff(u)
            R = -(Su - 4 * kap * s.wt[:, None] * a * u)
            R[0] = 0
            P = s.prec(R)
            rz = np.sum((R.conj() * P).real)
            if D is None:
                D = P
            else:
                be = max(0., np.sum(((R - Ro).conj() * P).real) / rzo)
                D = P + be * D
                if np.sum((R.conj() * D).real) <= 0:
                    D = P
            SD = s.stiff(D)
            b = -2 * (u.conj() * D).real
            c = -np.abs(D) ** 2
            h2 = s.h ** 2
            c1 = h2 * np.sum((D.conj() * Su).real) + 2 * kap * np.sum(W * a * b)
            c2 = .5 * h2 * np.sum((D.conj() * SD).real) + kap * np.sum(W * (b * b + 2 * a * c))
            c3 = 2 * kap * np.sum(W * b * c)
            c4 = kap * np.sum(W * c * c)
            ro = np.roots([4 * c4, 3 * c3, 2 * c2, c1])
            ro = ro[abs(ro.imag) < 1e-9 * (1 + abs(ro.real))].real
            ro = ro[ro > 0]
            if len(ro) == 0:
                break
            v = c1 * ro + c2 * ro ** 2 + c3 * ro ** 3 + c4 * ro ** 4
            u = u + ro[np.argmin(v)] * D
            Ro, rzo = R, rz
            hist.append(-v.min())
            if it > 30 and sum(hist[-10:]) < tol:
                break
            if time.time() - t1 > tlim:
                break
        return u, it

    def report(s, u, it):
        q, h = s.q, s.h
        # cell averages
        dz = (np.roll(u, -1, 1) - u) / h
        dd = np.diff(u, axis=0) / h
        uz = .5 * (dz[1:] + dz[:-1])
        ud = .5 * (dd + np.roll(dd, -1, 1))
        G2 = .5 * (np.abs(dz[1:]) ** 2 + np.abs(dz[:-1]) ** 2 + np.abs(dd) ** 2 + np.abs(np.roll(dd, -1, 1)) ** 2)
        m2 = np.abs(u) ** 2
        z0 = np.maximum(1 - m2, 0)
        zc = .25 * (z0[1:] + z0[:-1] + np.roll(z0, -1, 1)[1:] + np.roll(z0, -1, 1)[:-1])
        V = zc ** 2 / (4 * q * q)
        dc = .5 * (s.d[1:] + s.d[:-1])[:, None]
        e = .5 * G2 + V
        J = np.abs((uz.conj() * ud).imag)
        A = h * h / (2 * np.pi)
        TB = np.sum(e / np.log(2 + dc / q)) * A
        Z = np.sum(np.sqrt(zc) * G2) * A
        k, j = np.unravel_index(np.argmin(np.abs(u)), u.shape)
        print(f"q={q:7.4f} grid {s.M}x{s.K} it={it:4d} E/(2pi)={s.energy(u)/(2*np.pi):7.4f} min|u|={abs(u[k,j]):.3f} at d={s.d[k]:.3f} | "
              f"TB={TB:.4f} Z={Z:.4f} J={np.sum(J)*A:.4f} V={np.sum(V)*A:.4f}  top |grad u|={np.sqrt(G2[-1].max()):.1e}  t={time.time()-T0:.0f}s", flush=True)


if __name__ == "__main__":
    qs = [float(x) for x in sys.argv[1].split(",")]
    ppq = float(sys.argv[2])
    H = float(sys.argv[3])
    for q in qs:
        s = Strip(q, ppq, H)
        best = None
        for d0 in ((.7, 1.5) if q > .03 else (1.0,)):
            t = np.clip(s.d - d0 + .5, 0, 1)[:, None]
            v = (1 - t) * np.exp(1j * s.z)[None, :] + t
            u = v / np.maximum(np.abs(v), .3)
            u[0] = np.exp(1j * s.z)
            u, it = s.solve(u)
            E = s.energy(u)
            if best is None or E < best[0] - 1e-9:
                best = (E, u, it)
        s.report(best[1], best[2])
