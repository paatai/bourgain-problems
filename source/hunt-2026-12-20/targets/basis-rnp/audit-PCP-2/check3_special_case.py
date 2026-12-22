"""Check of SPECIAL-CASE-lp.md: the space V of E-valued functions on dyadic atoms with the norm
|||v||| = |v_0| + N(v) + H(v).  Two tests.
(1) exact: Haar coefficients of 1_{[0,t)} v against the formula with theta, c, q, r, and their bounds.
(2) numerical: lower bounds for the norms of M_t and of the partial sum operators P by subgradient ascent,
    to be compared with the proved bounds 5.86 (M_t) and 31.3 (P).
"""
import itertools, math, sys, time
from fractions import Fraction as Fr
import numpy as np

t0 = time.time()

# ---------- (1) exact check, scalar case (the formulas are linear in the values) ----------
def haar_exact(vals, h):
    """vals: list of 2^h Fractions; returns mean and dict (level, k) -> coefficient of h_I."""
    n = len(vals)
    pre = [Fr(0)]
    for x in vals:
        pre.append(pre[-1] + x)
    d = {}
    for i in range(h):
        L = n >> i
        for k in range(1 << i):
            a, m, b = k * L, k * L + L // 2, (k + 1) * L
            d[i, k] = Fr(1, 2) * ((pre[m] - pre[a]) - (pre[b] - pre[m])) / (L // 2)
    return pre[n] / n, d

viol = 0
mx = dict(c=Fr(0), q=Fr(0), r=Fr(0), th=Fr(0))
for h in range(1, 6):
    n = 1 << h
    for src in [("0", None)] + [("d", (i, k)) for i in range(h) for k in range(1 << i)]:
        v = [Fr(0)] * n
        if src[0] == "0":
            v = [Fr(1)] * n
        else:
            i, k = src[1]
            L = n >> i
            for s in range(L):
                v[k * L + s] = Fr(1) if s < L // 2 else Fr(-1)
        for t in range(1, n):
            w = [v[s] if s < t else Fr(0) for s in range(n)]
            w0, d = haar_exact(w, h)
            if src[0] == "0":
                viol += (w0 != Fr(t, n))
                for (i, k), x in d.items():
                    L = n >> i
                    inside = k * L < t < (k + 1) * L
                    if not inside:
                        viol += (x != 0)
                    else:
                        viol += not (0 <= x <= Fr(1, 2)); mx["c"] = max(mx["c"], x)
            else:
                i0, k0 = src[1]
                L0 = n >> i0
                in0 = k0 * L0 < t < (k0 + 1) * L0
                viol += not (0 <= w0 <= Fr(1, 2 ** (i0 + 1))); mx["r"] = max(mx["r"], w0 * 2 ** (i0 + 1))
                for (i, k), x in d.items():
                    L = n >> i
                    inside = k * L < t < (k + 1) * L
                    if (i, k) == (i0, k0):
                        viol += not (0 <= x <= 1); mx["th"] = max(mx["th"], x)
                    elif i < i0:      # I larger than the source: q
                        if inside and in0 and (k0 >> (i0 - i)) == k:
                            viol += not (abs(x) <= Fr(1, 2) / 2 ** (i0 - i))
                            mx["q"] = max(mx["q"], abs(x) * 2 ** (i0 - i + 1))
                        else:
                            viol += (x != 0)
                    elif i > i0:      # I smaller than the source: c times a sign
                        if inside and (k >> (i - i0)) == k0:
                            viol += not (abs(x) <= Fr(1, 2))
                        else:
                            viol += (x != 0)
                    else:
                        viol += (x != 0)
print("exact check h=1..5: violations", viol, "| attained: c", mx["c"], " q*2^(delta+1)", mx["q"],
      " r*2^(i+1)", mx["r"], " theta", mx["th"])

# ---------- (2) numerical lower bounds ----------
class Space:
    def __init__(self, D, h, p, seed, kind):
        rng = np.random.default_rng(seed)
        self.D, self.h, self.p, self.n = D, h, p, 1 << h
        if kind == "random":                     # unit vectors stay (almost) Auerbach
            A = rng.standard_normal((3 * D, D)); A /= np.abs(A).max()
            self.F = np.vstack([np.eye(D), A])
        else:                                    # l_infty^D sums: |sum_{i<=k} x_i| and coordinates
            self.F = np.vstack([np.eye(D), 0.5 * np.tril(np.ones((D, D)))])
        nv = np.abs(self.F).max(axis=0)
        self.F = self.F / nv                      # |e_j| = 1, |e_j^*| <= 1
        self.lev = np.concatenate([np.full(1 << i, i) for i in range(h)])

    def coeffs(self, v):
        d, u = [], v
        for i in range(self.h - 1, -1, -1):
            a, b = u[0::2], u[1::2]
            d.append((a - b) / 2); u = (a + b) / 2
        return u[0], np.vstack(d[::-1])

    def adj(self, g0, gd):
        u, pos = g0[None, :], 0
        for i in range(self.h):
            k = 1 << i
            G = gd[pos:pos + k]; pos += k
            w = np.empty((2 * k, self.D)); w[0::2] = (u + G) / 2; w[1::2] = (u - G) / 2
            u = w
        return u

    def lp(self, x):
        """value and gradient of the l_p norm of a nonnegative vector"""
        if self.p == np.inf:
            j = int(np.argmax(x)); g = np.zeros_like(x); g[j] = 1.0
            return x[j], g
        s = (x ** self.p).sum() ** (1 / self.p)
        return s, ((x / s) ** (self.p - 1) if s > 0 else np.zeros_like(x))

    def norm(self, v):
        v0, d = self.coeffs(v)
        w1, w2 = 2.0 ** (-self.lev / 2), 2.0 ** (-self.lev / 4)
        s0 = self.F @ v0; j0 = int(np.argmax(np.abs(s0)))
        S = d @ self.F.T; J = np.argmax(np.abs(S), axis=1); idx = np.arange(len(J))
        nd = np.abs(S[idx, J]); N, gN = self.lp(w1 * nd)
        if self.p == np.inf:
            hd = np.abs(d).max(axis=1); jj = np.argmax(np.abs(d), axis=1)
            gh = np.zeros_like(d); gh[idx, jj] = np.sign(d[idx, jj]); c = 1.0
        else:
            c = self.D ** (-1 / self.p)
            hd = (np.abs(d) ** self.p).sum(axis=1) ** (1 / self.p)
            gh = np.where(hd[:, None] > 0, np.sign(d) * (np.abs(d) / np.maximum(hd[:, None], 1e-300)) ** (self.p - 1), 0)
        H, gH = self.lp(w2 * c * hd)
        val = abs(s0[j0]) + N + H
        g0 = np.sign(s0[j0]) * self.F[j0]
        gd = (gN * w1 * np.sign(S[idx, J]))[:, None] * self.F[J] + (gH * w2 * c)[:, None] * gh
        return val, self.adj(g0, gd)

def ascent(sp, mask, iters, rng, starts):
    best = 0.0
    for v in starts:
        v = v.copy(); step = 0.5
        nv, gv = sp.norm(v); v /= nv
        cur = sp.norm(v * mask)[0]
        for it in range(iters):
            a, ga = sp.norm(v * mask); b, gb = sp.norm(v)
            r = a / b
            g = ga * mask / a - gb / b if a > 0 else -gb / b
            g /= np.linalg.norm(g) + 1e-300
            u = v + step * np.linalg.norm(v) * g
            ru = sp.norm(u * mask)[0] / sp.norm(u)[0]
            if ru > r: v = u / sp.norm(u)[0]; step *= 1.2
            else: step *= 0.7
            best = max(best, r, ru)
            if step < 1e-6: break
    return best

rng = np.random.default_rng(7)
for D, h in [(2, 4), (3, 7), (4, 8)]:
    for p in [1.0, 2.0, np.inf]:
        bM = bP = 0.0
        for kind in ["random", "sum"]:
            sp = Space(D, h, p, 11 * D, kind)
            n = 1 << h
            for t in sorted({n // 2, n // 3, n // 3 + 1, n - 1, 1, (5 * n) // 7}):
                if time.time() - t0 > 900: break
                base = [np.ones((n, 1)) * rng.standard_normal(D), rng.standard_normal((n, D))]
                spike = np.zeros((n, D)); spike[t % n] = rng.standard_normal(D); base.append(spike + 0.01 * rng.standard_normal((n, D)))
                m = np.zeros((n, D)); m[:t] = 1
                bM = max(bM, ascent(sp, m, 150, rng, base))
                for j in {1, D // 2, D - 1} - {0}:
                    q = m.copy(); q[t % n, :j] = 1
                    bP = max(bP, ascent(sp, q, 150, rng, base))
        print(f"D={D} h={h} p={p}: ||M_t|| >= {bM:.3f} (proved <= 5.86), ||P|| >= {bP:.3f} (proved <= 31.3)", flush=True)
print("time %.1f s" % (time.time() - t0))
