#!/usr/bin/env python3
"""NUMERICAL (floating point) sanity checks -- NOT part of any certificate.

For each certificate: with P = W M (witness basis) and A_P(xi) = [P^1 xi | ... | P^R xi],
 m_P = min_{|xi|=|eta|=1} |B_P(xi,eta)| = min_{|xi|=1} sigma_n(A_P(xi))
estimated by random sampling + local refinement (Nelder-Mead on the sphere).  The exact certificate
proves m_P >= sqrt(ab) - sqrt(lambda_max(G)) (= 1 for exactly normed P, = 1/2 for the one-entry
perturbations), so the numbers below must respect these bounds.
"""
import glob
import json
import os
import sys
from fractions import Fraction

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))


def load(p):
    c = json.load(open(p))
    M = [np.array([[float(Fraction(v)) for v in row] for row in m]) for m in c["M"]]
    W = np.array([[float(Fraction(v)) for v in row] for row in c["witness"]["W"]])
    P = [sum(W[s, t] * M[t] for t in range(len(M))) for s in range(W.shape[0])]
    return c, M, P


def smin(P, xi):
    xi = xi / np.linalg.norm(xi)
    A = np.stack([Ps @ xi for Ps in P], axis=1)
    return np.linalg.svd(A, compute_uv=False)[-1]


def estimate_min(P, n, samples=4000, refine=40, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(samples, n))
    vals = np.array([smin(P, x) for x in X])
    best = vals.min()
    for i in np.argsort(vals)[:refine]:
        res = minimize(lambda x: smin(P, x), X[i], method="Nelder-Mead",
                       options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
        best = min(best, res.fun)
    return best


def main():
    paths = sys.argv[1:] or sorted(glob.glob(os.path.join(HERE, "certs", "r_n*.json")))
    for p in paths:
        c, M, P = load(p)
        n = c["n"]
        mP = estimate_min(P, n)
        pert = "perturbed (certified >= 1/2)" if "perturbation" in c else "exactly normed (certified = 1)"
        dets = max(abs(np.linalg.det(m)) for m in M)
        print("%s: n=%d r=%d  min |B_P| on S x S ~ %.6f   [%s]   max |det M^t| (float) = %.1e"
              % (os.path.basename(p), n, c["r"], mP, pert, dets))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
