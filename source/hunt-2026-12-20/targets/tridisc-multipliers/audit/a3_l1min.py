"""Theorems A and B on the finite group Z_N^3 (sanity check, not a proof).

For a finite set F and signs eps let
    L(eps) = min { ||nu||_1 : nu on Z_N^3, hat nu = eps 1_F on [0,N/2)^3 }      (normalized counting measure).
[0,N/2)^3 plays the role of Z_+^3. The multiplier norm of 1_F is sup_eps L(eps). Theorem B with lambda = 1_F says that
    R = |F|^(1/2) / sup_eps L(eps)
is bounded for F in Lambda_c. The program takes the maximum over a few random eps, so it prints an UPPER bound for R (up to the
discretization). It also prints the ratio of Theorem A, p = 4/3, q = 2, for the minimizer:  ||g||_{4/3} / (||nu||_1 ||g||_2)^(1/2).
Solver: Douglas-Rachford; "gap" is upper bound / lower bound - 1 for L(eps), the lower bound comes from a dual function
f with spectrum in [0,N/2)^3 and sup norm 1.  One core.
"""
import itertools
import os
import sys
import time
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy import fft

rng = np.random.default_rng(7)


def comparable(a, b, c):
    return a >= 1 and b >= 1 and c * b <= a + 1e-12 and c * a <= b + 1e-12


def sets(B, c):
    pts = list(itertools.product(range(B + 1), repeat=3))
    lam = [n for n in pts if any(comparable(n[i], n[j], c) for i, j in ((0, 1), (0, 2), (1, 2)))]
    lam12 = [n for n in pts if comparable(n[0], n[1], c)]
    sig = [n for n in pts if min(n) >= 1 and n not in set(lam)]
    slab = [n for n in pts if n[0] == n[1] >= 1]
    return {"Lambda_c": lam, "one pair": lam12, "n1=n2": slab, "Sigma_c": sig, "full box": pts}


def solve(N, F, eps, iters, tol=4e-3):
    H = N // 2
    data = np.zeros((H, H, H), dtype=complex)
    for n, e in zip(F, eps):
        data[n] = e
    S = np.sqrt(np.sum(np.abs(eps) ** 2))

    def proj(x):                                   # impose the prescribed coefficients
        X = fft.fftn(x, norm="forward", workers=1)
        X[:H, :H, :H] = data
        return fft.ifftn(X, norm="forward", workers=1)

    full = np.zeros((N, N, N), dtype=complex)
    full[:H, :H, :H] = data
    g = fft.ifftn(full, norm="forward", workers=1)
    z = g.copy()
    t = 0.7 * np.mean(np.abs(g))
    up, lo, best = np.inf, 0.0, g
    for k in range(iters):
        x = proj(z)
        y = 2 * x - z
        ay = np.abs(y)
        w = y * np.maximum(1 - t / np.maximum(ay, 1e-300), 0)
        z = z + w - x
        if k % 25 == 24:
            v = np.mean(np.abs(x))
            if v < up:
                up, best = v, x
            D = fft.fftn((y - w) / t, norm="forward", workers=1)       # dual candidate, |.| <= 1
            P = np.zeros_like(D)
            P[:H, :H, :H] = D[:H, :H, :H]
            f = fft.ifftn(P, norm="forward", workers=1)
            m = np.abs(f).max()
            lo = max(lo, abs(np.vdot(P[:H, :H, :H], data)) / m)
            if up / lo - 1 < tol:
                break
    A = np.mean(np.abs(g) ** (4 / 3)) ** 0.75 / np.sqrt(up * S)
    return up, lo, A, S


def main():
    c = 0.5
    plan = [(2, 12, 8, 600), (4, 20, 6, 600), (8, 36, 3, 500)]
    if len(sys.argv) > 1:
        plan = plan[: int(sys.argv[1])]
    print("c = 1/2; columns: set, |F|, max over random signs of L(eps) (upper and lower bound), R, largest ratio of Theorem A, seconds")
    for B, N, reps, iters in plan:
        for name, F in sets(B, c).items():
            if not F:
                continue
            t0 = time.time()
            ups, los, As = [], [], []
            for r in range(reps):
                eps = rng.choice([-1.0, 1.0], size=len(F))
                up, lo, A, S = solve(N, F, eps, iters)
                ups.append(up), los.append(lo), As.append(A)
            i = int(np.argmax(los))
            print(f"box {B} grid {N}^3 {name:9s} |F|={len(F):4d}  L in [{los[i]:.3f},{ups[i]:.3f}]  R <= {S/los[i]:.3f} (>= {S/max(ups):.3f} for these signs)"
                  f"  A={max(As):.3f}  {time.time()-t0:.0f}s", flush=True)


main()
