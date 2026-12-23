"""Theorem 1(a) with s0 LINEAR in zeta_*: rational approximants om=p/q of the golden mean, original operator in the strip
|n1-n2|<=L with Floquet boundary conditions along the diagonal.  Bands of the family for 3 phases theta1; printed are the
measures of the intersection (over theta1) and of the union of the bands inside (u,u+zeta_*), divided by zeta_*.
For u<0 the interval is (u-zeta_*,u)."""
import numpy as np
lam = 2.5
def bands(p, q, s, u, th1, L=3):
    r = np.arange(-L, L + 1); w = 2 * L + 1; dim = q * w; om = p / q; ed = []
    for kap in (0., np.pi):
        H = np.zeros((dim, dim), complex if 0 < kap < np.pi else float)
        ph = np.cos(kap)
        for a in range(q):
            i0 = a * w; H[np.arange(i0, i0 + w), np.arange(i0, i0 + w)] = lam * (np.cos(2*np.pi*(a*om+th1)) + np.cos(2*np.pi*((a+r)*om+th1+.5+s))) + u * (r == 0)
            for i in range(w - 1): H[i0 + i, i0 + i + 1] += 1; H[i0 + i + 1, i0 + i] += 1       # n2 -> n2+1
            b = (a + 1) % q; f = ph if a == q - 1 else 1.
            for i in range(1, w): H[b * w + i - 1, i0 + i] += f; H[i0 + i, b * w + i - 1] += f   # n1 -> n1+1, r -> r-1
        e = np.linalg.eigvalsh(H); ed.append(e[-q:] if u > 0 else e[:q])
    return np.sort(np.stack(ed, 1), axis=1)
def measure(sets, lo, hi, how):
    pts = np.unique(np.concatenate([[lo, hi]] + [np.clip(b.ravel(), lo, hi) for b in sets])); m = 0
    for x, y in zip(pts[:-1], pts[1:]):
        c = (x + y) / 2; ins = [bool(((b[:, 0] < c) & (c < b[:, 1])).any()) for b in sets]
        m += (y - x) * (all(ins) if how == 'cap' else any(ins))
    return m
if __name__ == '__main__':
    for u in (12., -12.):
        for c in (.02, .1):
            for zs in (.4, .2, .1, .05, .025, .0125):
                s = c * zs; row = []
                for p, q in ((34, 55), (89, 144)):
                    B = [bands(p, q, s, u, .0123 + j / (3 * q)) for j in range(3)]
                    lo, hi = (u, u + zs) if u > 0 else (u - zs, u)
                    row.append((measure(B, lo, hi, 'cap') / zs, measure(B, lo, hi, 'cup') / zs, sum(((b[:, 0] < hi) & (b[:, 1] > lo)).sum() for b in B) // 3))
                print(f"u={u:+.0f} s={c}*zeta_*  zeta_*={zs:<7}  lam*|u|*sin(pi s)={lam*abs(u)*np.sin(np.pi*s):.3f} (<2):  " + "   ".join(f"q={q}: cap {r[0]:.4f} cup {r[1]:.4f} ({r[2]} bands)" for q, r in zip((55, 144), row)), flush=True)
    print("control: total measure of the intersection of all bands near u, u=12, for larger s (heuristic threshold lam*u*|sin(pi s)|=2, s=.0212)")
    for s in (0., .005, .01, .015, .02, .025, .03, .05, .25, .5):
        row = []
        for p, q in ((13, 21), (34, 55), (89, 144)):
            B = [bands(p, q, s, 12., .0123 + j / (3 * q)) for j in range(3)]; row.append((measure(B, 9.2, 18., 'cap'), measure(B, 9.2, 18., 'cup')))
        print(f"  s={s:<6} " + "  ".join(f"q={q}: cap {r[0]:.4f} cup {r[1]:.4f}" for q, r in zip((21, 55, 144), row)), flush=True)
