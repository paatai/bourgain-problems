"""Referee check: a very small analogue in which norm-preserving extension already fails.

Target X = C^M with norm max( max_s |x_s|, N^{-1/2}|x|_2 ), lam = sqrt(M/N), S = M-th roots of unity, M > 2D (Step 2 of the claim
without the matrix G).  For a multiplier (m_0,...,m_D) let  w(f) = ( sum_k m_k fhat(k) s^k )_{s in S}.
 * norm on A:      ||w|| <= NA(m) = max( ||m||_{A^*}, lam max_k |m_k| ),   ||m||_{A^*} = min_h || sum_k m_k z^{-k} + h ||_1,
                   h running through the functions with positive frequencies only (these annihilate A).
 * any extension:  by averaging over S,  ||W|| >= K(m), where for every trigonometric polynomial g and finite sequence b
                   with ghat(k) + b_k = 0 for k < 0
                       K(m) >= | sum_{k>=0} (ghat(k)+b_k) m_k | / ( ||g||_inf + sum_k |b_k| / lam ).               (dual)
Search for m with K(m)/NA(m) > 1.  Start: a finite Blaschke product B and a
density p >= 0 with int p = 1; the functional with density conj(B) p has norm 1 on A and conj(B) p is its ONLY extension of norm 1.
We choose p (a convex problem) so that the coefficients at k >= 0 are at most 1/lam, zero for k > D, and the coefficient at one
negative frequency -j is as large as possible.  If that is larger than 1/lam, no extension has norm NA(m).  Then the two convex
problems (best g, b for m;  best m for f = g + b) are alternated; the quotient cannot decrease.
Final numbers are recomputed from the found m, h, g, b: L^1 norm by quadrature on a fine grid (no solver tolerance involved),
sup norm by a fine grid with the factor 1/cos(pi d/M'), so that a printed RATIO > 1 is a (floating point) certificate.
"""
import sys
import time
import warnings
import numpy as np
import cvxpy as cp

warnings.filterwarnings("ignore")
rng = np.random.default_rng(5)


def values(freq, coef, M):
    a = np.zeros(M, dtype=complex)
    np.add.at(a, np.mod(freq, M), coef)
    return np.fft.ifft(a) * M


class Problem:
    def __init__(self, D, d, lam):
        self.D, self.d, self.lam = D, d, lam
        M = self.M = 6 * d
        x = self.x = 2 * np.pi * np.arange(M) / M
        self.k = np.arange(-d, d + 1)
        E = np.exp(1j * np.outer(x, self.k))
        self.mpar = cp.Parameter(D + 1, complex=True)
        self.g = cp.Variable(2 * d + 1, complex=True)
        self.b = cp.Variable(D + 1, complex=True)
        t = cp.Variable()
        self.ext = cp.Problem(cp.Maximize(cp.real(self.mpar @ (self.g[d:d + D + 1] + self.b))),
                              [cp.abs(E @ self.g) <= t,
                               t + (cp.sum(cp.abs(self.g[:d])) + cp.sum(cp.abs(self.b))) / lam <= 1])
        self.fpar = cp.Parameter(D + 1, complex=True)
        self.m = cp.Variable(D + 1, complex=True)
        self.h = cp.Variable(d, complex=True)
        En = np.exp(-1j * np.outer(x, np.arange(D + 1)))
        Ep = np.exp(1j * np.outer(x, np.arange(1, d + 1)))
        self.mul = cp.Problem(cp.Maximize(cp.real(self.fpar @ self.m)),
                              [cp.sum(cp.abs(En @ self.m + Ep @ self.h)) / M <= 1, lam * cp.abs(self.m) <= 1])

    def start(self, zeros, j):
        z = np.exp(1j * self.x)
        B = np.ones_like(z)
        for a in zeros:
            B = B * (z - a) / (1 - np.conj(a) * z)
        p = cp.Variable(self.M, nonneg=True)
        F = lambda ks: (np.exp(1j * np.outer(ks, self.x)) * np.conj(B)[None, :]) / self.M      # density conj(B) p, moment k
        cons = [cp.sum(p) / self.M == 1, self.lam * cp.abs(F(np.arange(self.D + 1)) @ p) <= 1,
                F(np.arange(self.D + 1, self.d + 1)) @ p == 0]
        pr = cp.Problem(cp.Maximize(cp.real((F(np.array([-j])) @ p)[0])), cons)
        pr.solve(solver=cp.CLARABEL)
        if p.value is None:
            return None, 0
        dens = np.conj(B) * p.value
        c = np.fft.fft(dens) / self.M                          # coefficients of the density; m_k = coefficient at -k
        m = np.array([c[-k] for k in range(self.D + 1)])
        return m, pr.value * self.lam

    def certify(self, m, h, g, b):
        D, d, lam = self.D, self.d, self.lam
        fr = np.concatenate([-np.arange(D + 1), np.arange(1, d + 1)])
        l1 = np.abs(values(fr, np.concatenate([m, h]), 256 * d)).mean()
        NA = max(l1, lam * np.abs(m).max())
        Mf = 256 * d
        sup = np.abs(values(self.k, g, Mf)).max() / np.cos(np.pi * d / Mf)
        K = abs(m @ (g[d:d + D + 1] + b)) / (sup + (np.abs(g[:d]).sum() + np.abs(b).sum()) / lam)
        return NA, K

    def run(self, m, iters):
        best = (0, None)
        for _ in range(iters):
            self.mpar.value = m
            self.ext.solve(solver=cp.CLARABEL)
            f = self.g.value[self.d:self.d + self.D + 1] + self.b.value
            g, b = self.g.value.copy(), self.b.value.copy()
            self.fpar.value = f / np.abs(f).max()
            self.mul.solve(solver=cp.CLARABEL)
            m = self.m.value.copy()
            NA, K = self.certify(m, self.h.value, g, b)
            r = K / NA
            if r > best[0] + 1e-5:
                best = (r, (m, self.h.value.copy(), g, b, NA, K))
            else:
                break
        return best


if __name__ == "__main__":
    for D, d, lams, starts in ((12, 24, (1.5, 2.0, 2.5), 16), (24, 48, (2.0, 2.5, 3.0), 12)):
        for lam in lams:
            t0 = time.time()
            P = Problem(D, d, lam)
            res = (0, None, None)
            for _ in range(starts):
                nz = int(rng.integers(3, 9))
                zeros = np.sqrt(rng.random(nz)) * 0.85 * np.exp(2j * np.pi * rng.random(nz))
                j = int(rng.integers(1, 5))
                m, viol = P.start(zeros, j)
                if m is None:
                    continue
                r = P.run(m, 60)
                if r[0] > res[0]:
                    res = (r[0], r[1], (nz, j, viol))
            if res[1] is None:
                print(f"D={D} d={d} lam={lam}: no admissible start found")
                continue
            m, h, g, b, NA, K = res[1]
            print(f"D={D} d={d} lam={lam}: NA(m)={NA:.5f}  K(m)>={K:.5f}  RATIO>={res[0]:.4f}  "
                  f"(start: degree {res[2][0]}, j={res[2][1]}, lam*coefficient {res[2][2]:.3f})  [{time.time()-t0:.0f}s]")
            np.savez(f"analogue_D{D}_lam{lam}.npz", m=m, h=h, g=g, b=b)
            sys.stdout.flush()
