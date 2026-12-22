# AUDIT-2, test 5 (AI-generated referee code).  Search for a counterexample to Theorem 1(a)=>(c).
# Unknown: polygonal profile on a fixed grid of |y| (slopes 0 <= p_1 <= ... <= p_N, belt b >= 0, height normalised to 1).
# Residual: log h_{Pi^2K}/h_K minus its mean, at 60 directions, by direct geometry (revbody.py; no formula of the claim).
# Many random starts, Levenberg-Marquardt type least squares.  A solution other than ellipsoid / cylinder would show up as a small residual
# with another shape.  This is evidence only, not a proof.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import sys
import numpy as np
from scipy.optimize import least_squares
from revbody import *

rng = np.random.default_rng(2026)
A = grid(260, 1e-4, 1e4)
DIR = np.arctan(np.exp(np.linspace(-4.5, 4.5, 60)))
N = 14
X = np.sin(np.linspace(0, np.pi / 2, N + 1))


def make(q, n):
    """q: N+1 real parameters; slopes are cumulative sums of squares, belt = square"""
    p = np.cumsum(q[:N] ** 2); b = q[N] ** 2
    d = p * np.diff(X); H = d.sum() + b
    d, b = d / H, b / H
    z = 1 - np.concatenate([[0], np.cumsum(d)]); z[-1] = b
    return Rev(np.concatenate([X, [1]]), np.concatenate([z, [0]]), n), p / H, b


def res(q, n):
    K, _, _ = make(q, n)
    v = np.log(K.Pi(A).hPi(DIR)[0] / K.h(DIR))
    return v - v.mean()


def dist(K):
    a = np.linspace(1e-4, np.pi / 2 - 1e-4, 400); h = K.h(a)
    return np.abs(h - 1).max(), np.abs(h - np.sin(a) - np.cos(a)).max()


if __name__ == "__main__":
    for n in (3, 4):
        zb = np.sqrt(np.maximum(1 - X ** 2, 0)); pb = -np.diff(zb) / np.diff(X)
        qb = np.sqrt(np.maximum(np.diff(np.concatenate([[0], pb])), 0)); qb = np.concatenate([qb, [0]])
        rb = np.abs(res(qb, n)).max()
        print(f"n={n}: residual (sup norm) of the inscribed {N}-gon ball: {rb:.2e}; of the cylinder: {np.abs(res(np.concatenate([np.zeros(N), [1.0]]), n)).max():.1e}")
        out = []
        for tr in range(int(sys.argv[1]) if len(sys.argv) > 1 else 40):
            q = rng.random(N + 1) ** rng.integers(1, 7) * np.exp(rng.normal(size=N + 1))
            j = rng.integers(0, N) if rng.random() < .7 else 0
            q[:j] = 1e-3 * rng.random(j)                      # a (nearly) flat top of radius X[j]
            q[N] *= rng.random() < .7
            q = q / np.linalg.norm(q) + 1e-6
            r = least_squares(res, q, args=(n,), max_nfev=250, xtol=1e-12, ftol=1e-12, gtol=1e-12)
            K, p, b = make(r.x, n); dB, dC = dist(K)
            r0 = X[np.searchsorted(p, 1e-2)] if p[-1] > 1e-2 else 1.0
            out.append((np.abs(r.fun).max(), K.P(A), dB, dC, r0, b, X[j]))
        out.sort()
        nb = sum(o[2] < .03 for o in out); nc = sum(o[3] < .03 for o in out)
        print(f"   {len(out)} starts: end near the ball (sup dist < .03): {nb}, near the cylinder: {nc}, elsewhere: {len(out) - nb - nc}")
        for o in out:
            if o[2] >= .03 and o[3] >= .03:
                print("   elsewhere: residual %.2e  P=%.4f  dist(ball)=%.3f dist(cyl)=%.3f  r0(slope<.01)=%.3f belt=%.3f  (start flat top %.2f)" % o)
        print("   largest residual among the runs that ended near ball / cylinder: %.1e / %.1e" % (max([o[0] for o in out if o[2] < .03] + [0]), max([o[0] for o in out if o[3] < .03] + [0])))
