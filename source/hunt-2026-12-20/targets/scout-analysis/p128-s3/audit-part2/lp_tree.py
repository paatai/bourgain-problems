"""Uniformity test for ||lambda|| <= C(delta) ||r* lambda|| (audit of PART2.md).
Tree family: each cell carries one point x of E_*; around x there are m annuli, each with one gap per side; ALL the rest of
the annuli is used for smaller cells of the same kind, down to a smallest size. So the packing constant of the points grows
with the depth K, while the separation delta stays about the same. The theorem predicts that C stays bounded.
Search for bad signs: a point whose multiplier in the LP is 0 can change its sign without increasing the optimum s,
so the greedy search is monotone.
"""
import numpy as np, sys, time, highspy
from lp_core import psi_polys, matrices, sample_points, metric


class Solver:
    def __init__(self, a, h, xs, np_=2, tol=1.03):
        self.a = np.asarray(a, float); self.h = np.asarray(h, float); self.xs = np.asarray(xs, float)
        self.tol = tol
        psis = psi_polys(np_); self.np_ = np_
        self.pts = sample_points(self.a, self.h, self.xs)
        self.AF, AG = matrices(self.a, self.h, self.pts, psis)
        self.AG = AG[np.abs(AG).max(axis=1) > 0]
        self.AFx, _ = matrices(self.a, self.h, self.xs, psis)
        fp = sample_points(self.a, self.h, self.xs, fine=True)
        self.FF, self.FG = matrices(self.a, self.h, fp, psis)
        self.nv = self.AF.shape[1]
        self.m = highspy.Highs(); self.m.setOptionValue("output_flag", False); self.m.setOptionValue("threads", 1)
        inf = highspy.kHighsInf
        for j in range(self.nv): self.m.addVar(-inf, inf)
        self.m.addVar(0.0, inf); self.m.changeColCost(self.nv, -1.0)
        self.sig = np.ones(len(xs))
        idx = np.arange(self.nv + 1)
        for k in range(len(xs)):
            self.m.addRow(0.0, inf, self.nv + 1, idx, np.append(self.AFx[k], -1.0))
        for r in self.AG:
            nz = np.nonzero(r)[0]
            self.m.addRow(-1.0, 1.0, len(nz), nz, r[nz])
        self.active = np.zeros(len(self.pts), bool)
        self.add(np.arange(0, len(self.pts), 5))

    def add(self, ids):
        idx = np.arange(self.nv)
        for i in ids:
            if not self.active[i]:
                self.active[i] = True
                self.m.addRow(-1.0, 1.0, self.nv, idx, self.AF[i])

    def set_sign(self, k, s):
        inf = highspy.kHighsInf
        self.sig[k] = s
        self.m.changeCoeff(k, self.nv, -float(s))
        self.m.changeRowBounds(k, 0.0 if s > 0 else -inf, inf if s > 0 else 0.0)

    def solve(self):
        for it in range(60):
            self.m.run()
            if self.m.getModelStatus() != highspy.HighsModelStatus.kOptimal:
                return None
            sol = self.m.getSolution(); c = np.array(sol.col_value)
            v = np.abs(self.AF @ c[:-1]); bad = np.nonzero((v > self.tol) & ~self.active)[0]
            if len(bad) == 0: break
            self.add(bad[np.argsort(-v[bad])][:max(40, len(self.a) // 2)])
        lam = np.array(sol.row_dual)[:len(self.xs)]
        Fx = self.AFx @ c[:-1]
        nrm = max(1.0, np.abs(self.FF @ c[:-1]).max(), np.abs(self.FG @ c[:-1]).max())
        return c[-1], nrm / c[-1] if c[-1] > 0 else np.inf, lam, Fx, nrm

    def search(self, start, tmax=120, verbose=False):
        t0 = time.time()
        for k, s in enumerate(start): self.set_sign(k, s)
        best = None; tabu = {}; it = 0
        while time.time() - t0 < tmax:
            r = self.solve()
            if r is None: return best
            s, C, lam, Fx, nrm = r
            if best is None or C > best[0]: best = (C, self.sig.copy(), 1 / s, nrm)
            free = [k for k in range(len(self.xs)) if abs(lam[k]) < 1e-9 and self.sig[k] * Fx[k] > s * (1 + 1e-6)
                    and tabu.get(k, 0) < 2]
            if verbose: print("   it", it, "C %.2f" % C, "free", len(free))
            if not free: break
            k = max(free, key=lambda k: self.sig[k] * Fx[k])
            self.set_sign(k, -self.sig[k]); tabu[k] = tabu.get(k, 0) + 1; it += 1
        return best


def tree(m, eta, lmin, rng, outer=True, jitter=0.1):
    xs, a, h, size = [], [], [], []
    stack = [(0.0, 1.0)]
    while stack:
        u, l = stack.pop()
        x = u + l / 2; xs.append(x); size.append(l)
        for side in (1, -1):
            for i in range(m):
                R = l / 2 * 2.0 ** -i; r0 = R / 2
                g = eta * R
                pos = r0 + (R - r0 - g) * (0.5 + jitter * (rng.random() - .5) * 2)
                lo, hi = (x + pos, x + pos + g) if side > 0 else (x - pos - g, x - pos)
                a.append(lo); h.append(g)
                for p, q in ((r0, pos), (pos + g, R)):
                    if q - p >= lmin:
                        stack.append((x + p, q - p) if side > 0 else (x - q, q - p))
    if outer:
        a += [-1.5, 1.5]; h += [1.0, 1.0]
    return np.array(xs), np.array(a), np.array(h), np.array(size)


if __name__ == "__main__":
    m = int(sys.argv[1]); eta = float(sys.argv[2]); tl = float(sys.argv[3]); lmins = [float(v) for v in sys.argv[4].split(",")]
    np_ = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    print(f"tree m={m} eta={eta} functions per gap={np_}")
    print("lmin      n  gaps  packing  delta   4pi/delta   C(random)   C(alternating)  C(greedy)   LP 1/s   time")
    for lmin in lmins:
        rng = np.random.default_rng(7)
        xs, a, h, size = tree(m, eta, lmin, rng)
        D, H = metric(a, h, xs); n = len(xs)
        delta = min(D.min() if n > 1 else np.inf, 2 * H.min())
        t0 = time.time(); S = Solver(a, h, xs, np_)
        gen = np.round(np.log2(1 / size)).astype(int)
        r1 = []
        for t in range(2):
            for k, s in enumerate(rng.choice([-1, 1], n)): S.set_sign(k, s)
            q = S.solve(); r1.append(q[1] if q else np.nan)
        order = np.argsort(np.argsort(xs))
        for k, s in enumerate((-1.0) ** order): S.set_sign(k, s)
        q = S.solve(); alt = q[1] if q else np.nan
        b = S.search((-1.0) ** order, tmax=tl)
        print("%.4f %4d %5d  %6.2f  %6.3f   %7.2f    %8.2f     %8.2f     %8.2f   %8.2f   %.0fs" % (
            lmin, n, len(a), size.sum(), delta, 4 * np.pi / delta, max(r1), alt, b[0] if b else np.nan, b[2] if b else np.nan, time.time() - t0), flush=True)
