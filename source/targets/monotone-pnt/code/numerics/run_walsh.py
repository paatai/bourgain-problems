"""Walsh spectrum of Lambda by level (numerical look at input (A) = Bourgain's Prop. 2) and the exact Walsh
identities S3 for the shadows D Lambda, U Lambda (NUMERICAL). Usage: python3 run_walsh.py n1 n2 ...

Normalisation: hat g(S) = 2^-n sum_x g(x) w_S(x), w_S = prod_{j in S} (1 - 2 x_j); S <-> bitmask over digits 0..n-1.
"""
import json
import math
import os
import sys
import time

import numpy as np

import extra
import mpnt
from run_exact import random_lambda

OUT = os.path.join(mpnt.HERE, "results")


def lam_full(LD):
    n = LD.n
    a = np.zeros(1 << n)
    a[LD.X] = LD.L
    for m in range(1, n):
        a[1 << m] = mpnt.LOG2
    return a


def level_masses(hat, n):
    pcS = mpnt.popcount_array(n)
    W = np.bincount(pcS, weights=hat * hat, minlength=n + 1)
    W[0] -= hat[0] ** 2
    W[1] -= hat[1] ** 2
    return W


def shadows(lam, n):
    N = 1 << n
    D = np.zeros(N)
    U = np.zeros(N)
    idx = np.arange(N, dtype=np.int64)
    for j in range(n):
        b = 1 << j
        z = ((idx >> j) & 1) == 0
        D[z] += lam[idx[z] + b]
        U[~z] += lam[idx[~z] - b]
    return D, U


def identity_check(lam, hat, n):
    """max_S |hat(D Lambda)(S) - formula| and the same for U (exact identities S3)."""
    N = 1 << n
    D, U = shadows(lam, n)
    Dh = extra.fwht(D) / N
    Uh = extra.fwht(U) / N
    del D, U
    card = mpnt.popcount_array(n).astype(np.float64)
    fd = (n / 2 - card) * hat
    fu = fd.copy()
    idx = np.arange(N, dtype=np.int64)
    for j in range(n):
        b = 1 << j
        inS = ((idx >> j) & 1) == 1
        nb = hat[idx ^ b]
        fd += np.where(inS, 0.5 * nb, -0.5 * nb)
        fu += np.where(inS, -0.5 * nb, 0.5 * nb)
    out = dict(maxdiff_D=float(np.abs(Dh - fd).max()), maxdiff_U=float(np.abs(Uh - fu).max()),
               Dh_empty=float(Dh[0]), Uh_empty=float(Uh[0]), Dh_0=float(Dh[1]), Uh_0=float(Uh[1]),
               Dh_j=[float(Dh[1 << j]) for j in range(1, n)], Uh_j=[float(Uh[1 << j]) for j in range(1, n)],
               Dh_0j=[float(Dh[1 | (1 << j)]) for j in range(1, n)],
               Uh_0j=[float(Uh[1 | (1 << j)]) for j in range(1, n)])
    return out, Dh, Uh


def run(n, do_identity):
    t0 = time.time()
    LD = mpnt.LambdaData(n)
    lam = lam_full(LD)
    norm2 = float(np.mean(lam * lam))
    hat = extra.fwht(lam.copy()) / (1 << n)
    W = level_masses(hat, n)
    rest = norm2 - hat[0] ** 2 - hat[1] ** 2
    per = rest / ((1 << n) - 2)
    base = np.array([math.comb(n, k) for k in range(n + 1)], dtype=np.float64) * per
    base[0] = 0.0
    base[1] -= per
    lam1 = hat[[1 << j for j in range(1, n)]]
    lam01 = hat[[1 | (1 << j) for j in range(1, n)]]
    res = dict(n=n, hat_empty=float(hat[0]), hat_0=float(hat[1]), norm2=norm2,
               max_hat_j=float(np.abs(lam1).max()), max_hat_0j_plus_hat_j=float(np.abs(lam01 + lam1).max()),
               W=[float(x) for x in W], baseline=[float(x) for x in base],
               n0_prop2=n ** (4 / 7) / math.log(n) ** 2, prop2_bound=math.exp(-n ** (3 / 7)))
    # Cramer model for comparison
    rng = np.random.default_rng(77 + n)
    lr = np.zeros(1 << n)
    lr[1::2] = random_lambda(n, rng, 0)
    hr = extra.fwht(lr) / (1 << n)
    Wr = level_masses(hr, n)
    res["W_cramer"] = [float(x) for x in Wr]
    del lr, hr
    if do_identity:
        idc, Dh, Uh = identity_check(lam, hat, n)
        res["identity"] = idc
        # levels >= 2 l2 mass of the shadows (beyond the level <= 1 table) and their L2 norms
        pcS = mpnt.popcount_array(n)
        for name, G in [("D", Dh), ("U", Uh)]:
            WG = np.bincount(pcS, weights=G * G, minlength=n + 1)
            res[f"W_{name}"] = [float(x) for x in WG]
            res[f"norm_{name}_over_n"] = float(math.sqrt(WG.sum()) / n)
        del Dh, Uh
    print(f"n={n}: hat(empty)-1={hat[0] - 1:+.2e} hat(0)+hat(empty)={hat[0] + hat[1]:+.2e} "
          f"max_j|hat(j)|={res['max_hat_j']:.2e} W1..4={[f'{x:.2e}' for x in W[1:5]]} "
          f"base1..4={[f'{x:.2e}' for x in base[1:5]]} ({time.time() - t0:.1f}s)", flush=True)
    if do_identity:
        print(f"   identities: max diff D {res['identity']['maxdiff_D']:.2e}, U {res['identity']['maxdiff_U']:.2e}; "
              f"Dh(empty)={res['identity']['Dh_empty']:.5f} vs (n+1)/2={(n + 1) / 2}; "
              f"Uh(empty)={res['identity']['Uh_empty']:.5f} vs (n-1)/2={(n - 1) / 2}; "
              f"||D L||/n={res['norm_D_over_n']:.4f} ||U L||/n={res['norm_U_over_n']:.4f}", flush=True)
    with open(os.path.join(OUT, f"walsh_n{n}.json"), "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        n = int(a)
        run(n, do_identity=(n <= 24))
