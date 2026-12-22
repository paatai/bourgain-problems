# Lemma 23 (b) without finite differences.  First order perturbation theory in each ring gives
#   d psi_a/dV_x = sum_{b != a, same ring} psi_a(x) psi_b(x) psi_b/(E_a-E_b),
# and so, for the block Y with eigenpair (mu_c, eta) and psi_c = sum_a eta(a) psi_a, EXACTLY
#   d mu_c/dV_x - psi_c(x)^2 = 2 sum_{a in Y} sum_{b not in Y, same ring} eta(a) psi_a(x) psi_b(x) <psi_b, H psi_c>/(E_a-E_b)      (the terms with b in Y vanish).
# Printed: maximum of this over all c and all x; the largest |<psi_b,H psi_c>| (the matrix Err); the smallest gap |E_a-E_b| in a ring;
# and the same maximum by finite differences with step h for the worst pair (c,x), to see for which h a finite difference can be trusted.
import os, sys
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from twist import Sys

def run(d, L, ell, eps, seed, rho=1e-9, m=2):
    s = Sys(d, L, [ell] * 3, eps, [rho] * 3, seed, M=2); one = [None] + [np.ones(len(b)) for b in s.B[1:]]
    nb = lambda V: s.freqs(V, one, False)[1][m]
    mu, eta, psi, no = nb(s.V); out, inn = s.modes[1]['out'], s.modes[2]['inn']
    E1, W1 = s.eig(1, s.V); E2, W2 = s.eig(2, s.V); A = eps * s.adj[np.ix_(s.B[1], s.B[2])]; G = W1.T @ (A @ W2)                 # G[n,n'] = <psi_n, H psi_n'>, n in ring 1, n' in ring 2
    res = np.zeros((len(mu), len(s.B[1]) + len(s.B[2])))
    e1, e2 = eta[:no], eta[no:]
    r1 = G[:, inn] @ e2; r2 = G[out].T @ e1                                                                                     # <psi_b, H psi_c> for b in ring 1, 2
    b1 = np.setdiff1d(np.arange(len(E1)), out); b2 = np.setdiff1d(np.arange(len(E2)), inn); err = max(np.abs(r1[b1]).max(), np.abs(r2[b2]).max())
    for lab, b, E, W, e, r, off in ((out, b1, E1, W1, e1, r1, 0), (inn, b2, E2, W2, e2, r2, len(E1))):
        K = 1 / (E[lab][:, None] - E[b][None, :]); PA, PB = W[:, lab], W[:, b]
        for c in range(len(mu)): res[c, off:off + len(E)] = 2 * ((PA @ (e[:, c][:, None] * K * r[b, c][None, :])) * PB).sum(1)
    gap = min(np.diff(E1).min(), np.diff(E2).min()); sites = np.concatenate([s.B[1], s.B[2]])
    c, ix = np.unravel_index(np.abs(res).argmax(), res.shape); fd = []
    for h in (1e-5, 1e-6, 1e-7, 1e-8):
        V = s.V.copy(); V[sites[ix]] += h; a = nb(V)[0][c]; V[sites[ix]] -= 2 * h; fd.append((a - nb(V)[0][c]) / (2 * h) - psi[sites[ix], c]**2)
    return len(mu), np.abs(res).max(), err, gap, np.diff(mu).min(), res[c, ix], fd

if __name__ == "__main__":
    print(" d   eps ell seed |Y| | exact max|dmu/dV-psi_c^2|  max|Err|  ring gap  block gap | e^{-ell} | at the worst (c,x): exact; finite differences h = 1e-5, 1e-6, 1e-7, 1e-8", flush=True)
    for d, L, eps, ells in ((1, 24, .05, (2, 4, 6, 8, 10, 12)), (1, 24, .2, (4, 8, 12, 16)), (1, 24, .5, (4, 8, 12, 16, 20)), (2, 5, .002, (1, 2, 3, 4)), (2, 5, .01, (1, 2, 3, 4))):
        for seed in (0, 1):
            for ell in ells:
                n, ex, er, g, gb, w, fd = run(d, L, ell, eps, seed)
                print("%2d %.3f %2d %2d %4d | %.1e  %.1e  %.1e  %.1e | %.1e | %+.3e; %s" % (d, eps, ell, seed, n, ex, er, g, gb, np.exp(-ell), w, ' '.join('%+.3e' % f for f in fd)), flush=True)
