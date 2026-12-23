"""Audit of the PAPER (papers/p284-ids-continuity-random-schroedinger.tex), change (a): the constant a = (2+16 pi^2)^(-1/2) without d.

Part 1.  The proof of Lemma 3 is cell by cell.  For one cell c = [0,h]^d and V = -K (the worst case) the claim is q_c(f) >= 0, where
   q_c(f) = int |grad(theta f)|^2 - int |grad theta|^2 f^2 + lam <theta^2 f, P_c f> - (lam-1) int theta^2 f^2 + e^{-2am} int f^2 ,
   theta = (e^{-a sigma} - e^{-am})_+ .
The Neumann Laplacian of the cell is represented exactly in the cosine basis, so the constant in the Poincare inequality is pi^2/h^2 = lam.
sigma is a maximum-norm distance: "face" s0+x_1, "corner" s0+max x_i, "tent" s0+|x_1-h/2|, "valley" s0+h/2-|x_1-h/2|,
"cone" s0+max|x_i-h/2| (all 1-Lipschitz in the maximum norm, with Euclidean gradient of length 1 a.e.).
Printed: the smallest eigenvalue of q_c at the a of the paper (claim: >= 0), and the factor t* up to which a may be enlarged before the
inequality fails for one of the tested profiles.  A dependence of the admissible a on d would show as a decrease of t* with d.

Part 2.  The torus test of audit/lemma14_check.py for d = 2 (Lemmas 3, 4, 5, 6 of the paper = Lemmas 1, 2, 3, 4 there), with the new a.
"""
import numpy as np, os, re, sys, time
from scipy.linalg import eigvalsh
pi = np.pi
A_PAPER = (2 + 16 * pi**2) ** -0.5

def neumann_1d(n, h):
    x = (np.arange(n) + 0.5) * h / n
    k = np.arange(n)
    C = np.cos(pi * np.outer(k, x) / h); C[0] *= np.sqrt(1 / n); C[1:] *= np.sqrt(2 / n)
    return x, C.T @ np.diag((pi * k / h) ** 2) @ C          # exact eigenvalues (pi k/h)^2

def cell(d, n, lam):
    h = pi / np.sqrt(lam); x, L1 = neumann_1d(n, h); I = np.eye(n)
    L = L1 if d == 1 else sum(np.kron(np.kron(np.eye(n**i), L1), np.eye(n ** (d - 1 - i))) for i in range(d))
    X = np.array(np.meshgrid(*([x] * d), indexing="ij")).reshape(d, -1).T
    return h, L, X

def profiles(X, h):
    c = np.abs(X - h / 2)
    return {"face": X[:, 0], "corner": X.max(1), "tent": c[:, 0], "valley": h / 2 - c[:, 0], "cone": c.max(1)}

def qmin(L, lam, sig, a, m):
    e = np.exp(-a * m); w = np.exp(-a * np.minimum(sig, m)); th = np.maximum(w - e, 0); g2 = np.where(sig < m, (a * w) ** 2, 0.0); N = len(sig)
    P = np.ones((N, N)) / N
    B = (th[:, None] ** 2) * P
    M = th[:, None] * L * th[None, :] + lam * (B + B.T) / 2 + np.diag(-g2 - (lam - 1) * th**2 + e**2)
    s = 1 / w                                                # test with f = u/w, so that the eigenvalue is relative to int w^2 f^2
    return eigvalsh(s[:, None] * M * s[None, :], subset_by_index=[0, 0])[0]

def part1():
    print(f"a of the paper = {A_PAPER:.6f}")
    for lam in (pi**2, 30.0):
        for d, n in ((1, 40), (2, 16), (3, 8)):
            h, L, X = cell(d, n, lam); worst = np.inf; wname = None; tstar = np.inf; tname = None
            for name, s in profiles(X, h).items():
                for m, s0s in ((1.0, (0.0, 0.3, 0.8)), (20.0, (0.0, 10.0, 19.5)), (300.0, (0.0, 150.0, 299.0))):
                    for s0 in s0s:
                        v = qmin(L, lam, s0 + s, A_PAPER, m)
                        if v < worst: worst, wname = v, (name, m, s0)
                        lo, hi = 1.0, 1.0
                        while hi < 40 and qmin(L, lam, s0 + s, hi * A_PAPER, m) >= 0: lo, hi = hi, hi * 1.3
                        if hi < 40:
                            for _ in range(12):
                                mid = (lo + hi) / 2
                                if qmin(L, lam, s0 + s, mid * A_PAPER, m) >= 0: lo = mid
                                else: hi = mid
                            if lo < tstar: tstar, tname = lo, (name, m, s0)
            print(f"lam={lam:6.3f} d={d} grid {n}^{d}: smallest eigenvalue of q_c (relative to int w^2 f^2) = {worst:+.4f} at {wname};  t* = {tstar:.2f} at {tname}")
            assert worst >= 0
            sys.stdout.flush()

def part1b():
    print("The same grid step in every dimension: factor t* for the profile that is worst above ('face', m = 1, s0 = 0)")
    for lam in (pi**2, 30.0):
        for d, n in ((1, 8), (2, 8), (3, 8), (1, 16), (2, 16), (1, 40), (1, 160)):
            h, L, X = cell(d, n, lam); s = profiles(X, h)["face"]; lo, hi = 1.0, 40.0
            for _ in range(20):
                mid = (lo + hi) / 2
                if qmin(L, lam, s, mid * A_PAPER, 1.0) >= 0: lo = mid
                else: hi = mid
            print(f"lam={lam:6.3f} d={d} grid {n}^{d}: t* = {lo:.3f}")

def part2():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lemma14_check.py")).read()
    old = "a = (2 + 16 * pi**2 * d) ** -0.5"; assert src.count(old) == 1
    ns = {"__name__": "torus_test"}; exec(compile(src.replace(old, "a = (2 + 16 * pi**2) ** -0.5"), "torus_test", "exec"), ns)
    run, jumps = ns["run"], ns["jumps"]
    run(2, 8, 1.0, 2.0, 5, [[(3.0, 4.0), (3.0, 4.0)]], 2, jumps(1.0), do_l2=True)
    run(2, 12, 1.0, 2.0, 4, [[(3.0, 4.0), (3.0, 4.0)]], 2.5, jumps(1.0), do_l2=False)
    run(2, 6, 1.0, 2.0, 6, [[(0.0, 5.0), (0.0, 5.0)]], 5, jumps(1.0), do_l2=True)

if __name__ == "__main__":
    t0 = time.time(); part1(); part1b(); print(f"part 1: {time.time()-t0:.0f}s\n"); part2(); print(f"total {time.time()-t0:.0f}s; all assertions passed")
