"""Accidental degeneracies away from symmetric coins: sample Haar coins, take those with the smallest gap of R_N,
Newton-project them onto the set where that pair is exactly degenerate, and search the projected coin for
symmetries of the Lemma A type (same projection and search as run_degenerate_search.py)."""
import sys
import numpy as np
from qwR import *
import run_degenerate_search as rds

M = int(sys.argv[1]) if len(sys.argv) > 1 else 96
nsample = int(sys.argv[2]) if len(sys.argv) > 2 else 40
nproj = int(sys.argv[3]) if len(sys.argv) > 3 else 2
lattices = sys.argv[4].split(",") if len(sys.argv) > 4 else ["square", "tri"]
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 23
Mref = int(sys.argv[6]) if len(sys.argv) > 6 else 0
rds.M = M
rng = np.random.default_rng(seed)

for name, V, d in [("square", SQUARE, 4), ("tri", TRI, 3)]:
    if name not in lattices:
        continue
    HB = rds.herm_basis(d)
    coins = [haar_unitary(d, rng) for _ in range(nsample)]
    gaps = [np.diff(np.linalg.eigvalsh(rds.Rof(C, V))).min() for C in coins]
    order = np.argsort(gaps)
    print("%s (M=%d): %d Haar coins, smallest gaps %s" % (name, M, nsample,
          " ".join("%.1e" % gaps[i] for i in order[:nproj])), flush=True)
    for i in order[:nproj]:
        w0, Y = np.linalg.eigh(rds.Rof(coins[i], V))
        k = np.argmin(np.diff(w0))
        C, w, fs = rds.project(coins[i], V, Y[:, k:k + 2], HB, maxit=25)
        rds.report("Haar coin %d" % i, C, coins[i], V, w, fs)
        if Mref:
            rds.M = Mref
            w1, Y1 = np.linalg.eigh(rds.Rof(C, V))
            k1 = np.argmin(np.diff(w1))
            C1, w1, fs1 = rds.project(C, V, Y1[:, k1:k1 + 2], HB, maxit=25)
            rds.report("   refined at M=%d (C_start = the M=%d coin)" % (Mref, M), C1, C, V, w1, fs1)
            rds.M = M
