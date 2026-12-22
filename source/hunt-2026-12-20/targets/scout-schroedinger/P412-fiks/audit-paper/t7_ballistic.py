"""Theorem 1(b), uniformity in theta1 and k: original operator (1.1) in the strip |n1-n2|<=L.
Printed: min and max over (theta1,k) of  m(T) = T^-1 int_0^T sum_{|x-(k,k)|>=c0 T} |psi_t(x)|^2 dt  for c0=.05, .1
and of M_2(k,T)^(1/2)/T.  Controls: larger s, equal phases, u=0."""
import numpy as np
from common import strip, GOLD, Cheb
rng = np.random.default_rng(5)
def one(lam, u, s, th, k, T, L=4, dt=None, N=None):
    v = 4 / max(abs(u) - 2, 2.); N = N or int(k_abs(k) + v * T + 60)
    H, n1, n2, idx = strip(N, L, lam, GOLD, th, th + .5 + s, u); ch = Cheb(H)
    psi = np.zeros(H.shape[0], complex); psi[idx(k, k)] = 1; d = np.maximum(abs(n1 - k), abs(n2 - k))
    dt = dt or T / 40; ts = [0.]; P = [np.abs(psi) ** 2]
    for j in range(int(round(T / dt))): psi = ch.step(psi, dt); ts.append((j + 1) * dt); P.append(np.abs(psi) ** 2)
    P = np.array(P); out = []
    for c0 in (.05, .1): out.append(P[:, d >= c0 * T].sum(1).mean())
    return out + [np.sqrt((P * d ** 2).sum(1).mean()) / T, P[:, np.abs(n1) > N - 5].sum(1).max()]
def k_abs(k): return abs(k)
def table(tag, lam, u, s, Ts, pts, **kw):
    for T in Ts:
        A = np.array([one(lam, u, s, th, k, T, **kw) for th, k in pts])
        print(f"{tag:26s} lam={lam} u={u:+.1f} s={s:+.4f} T={T:5d}: mass beyond .05T in [{A[:,0].min():.4f},{A[:,0].max():.4f}], beyond .1T in [{A[:,1].min():.4f},{A[:,1].max():.4f}], M_2^.5/T in [{A[:,2].min():.4f},{A[:,2].max():.4f}]   (boundary {A[:,3].max():.0e})", flush=True)
pts = [(t, 0) for t in rng.random(7)] + [(.25, 0), (0., 0), (.3, 23), (.3, -40)]
table("close to 1/2", 2.5, 12., .003, (300, 1200), pts)
table("close to 1/2", 2.5, 12., -.006, (300, 1200), pts)
table("close to 1/2, u<0", 2.5, -12., .003, (300, 1200), pts)
table("exactly 1/2", 2.5, 12., 0., (300, 1200), pts)
table("exactly 1/2, near threshold", 2.5, 9.1, 0., (300, 1200), pts)
table("control: s=.05", 2.5, 12., .05, (300, 1200), pts)
table("control: equal phases", 2.5, 12., .5, (300, 1200), pts)
table("control: no interaction", 2.5, 0., .003, (300, 1200), pts[:5], N=60, L=40)
