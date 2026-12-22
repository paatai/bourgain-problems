"""Theorem 11 for other odd potentials: a(t) = lam*(cos 2 pi t + g3 cos(6 pi t + ph)), a(t+1/2) = -a(t), and |u| slightly above L(a), the length of
the convex hull of the one-particle spectrum (computed; it is much smaller than 4+2 max|a|).  Same method as t6_bands.py."""
import numpy as np, t6_bands as t
def hull(a, p, q):
    e = []
    for th in np.arange(4) / (4 * q):
        for sg in (1, -1):
            h = np.diag(a(np.arange(q) * p / q + th)) + np.diag(np.ones(q - 1), 1) + np.diag(np.ones(q - 1), -1); h[0, -1] += sg; h[-1, 0] += sg
            e += [*np.linalg.eigvalsh(h)[[0, -1]]]
    return max(e) - min(e)
def bands(a, p, q, s, u, th1, L=4):
    r = np.arange(-L, L + 1); w = 2 * L + 1; ed = []
    for f0 in (1., -1.):
        H = np.zeros((q * w, q * w))
        for n in range(q):
            i0 = n * w; H[np.arange(i0, i0 + w), np.arange(i0, i0 + w)] = a(n * p / q + th1) + a((n + r) * p / q + th1 + .5 + s) + u * (r == 0)
            for i in range(w - 1): H[i0 + i, i0 + i + 1] += 1; H[i0 + i + 1, i0 + i] += 1
            b = (n + 1) % q; f = f0 if n == q - 1 else 1.
            for i in range(1, w): H[b * w + i - 1, i0 + i] += f; H[i0 + i, b * w + i - 1] += f
        ed.append(np.linalg.eigvalsh(H)[-q:])
    return np.sort(np.stack(ed, 1), axis=1)
for lam, g3, ph in ((2.5, 0., 0.), (2., .5, .7), (3., -.3, 0.)):
    a = lambda x: lam * (np.cos(2 * np.pi * x) + g3 * np.cos(6 * np.pi * x + ph))
    La = hull(a, 89, 144); mx = np.abs(a(np.linspace(0, 1, 2001))).max(); u = La + .3
    for c in (.01, .03):
        for zs in (.2, .05, .0125):
            row = []
            for p, q in ((34, 55), (55, 89)):
                B = [bands(a, p, q, c * zs, u, .0123 + j / (3 * q)) for j in range(3)]; row.append(t.measure(B, u, u + zs, 'cap') / zs)
            print(f"lam={lam} g3={g3} ph={ph}: L(a)={La:.4f} (4+2max|a|={4+2*mx:.3f}) u=L(a)+.3={u:.4f} s={c}*zeta_* zeta_*={zs:<7}: cap/zeta_* q=55: {row[0]:.4f}  q=89: {row[1]:.4f}", flush=True)
