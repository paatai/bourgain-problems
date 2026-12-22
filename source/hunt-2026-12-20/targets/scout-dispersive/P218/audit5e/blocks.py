# Audit of Lemma 23: shell blocks Y_m = out_{m-1} u in_m of a double ring.
# For growing ell: max over c, x of |d mu_c^0/dV_x - psi_c(x)^2|  (claimed <= e^{-ell_{m-1}}),
# max over c, n_0 of the error in (c) for q = m-1 and q = m (claimed: exponentially small in ell plus |D|^{...}),
# comparison of spec(B^0) + {E_n, n not in Y} with spec(H_double ring) (claimed <= R^C e^{-4 ell_{m-1}}), gaps, tails of psi_c beyond 2 ell.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from twist import Sys

def run(d, L, ell, eps, seed, rho=1e-9, m=2):
    s = Sys(d, L, [ell] * 3, eps, [rho] * 3, seed, M=2 if m == 2 else 3); one = [None] + [np.ones(len(b)) for b in s.B[1:]]
    nb = lambda V, wD: s.freqs(V, one, wD)[1][m]
    mu0, eta0, psi, no = nb(s.V, False); out, inn = s.modes[m - 1]['out'], s.modes[m]['inn']
    sites = np.concatenate([s.B[m - 1], s.B[m]]); h = 1e-5; e1 = 0
    for x in (sites if len(sites) < 200 else np.random.default_rng(1).choice(sites, 60, replace=False)):
        VV = s.V.copy(); VV[x] += h; a = nb(VV, False)[0]; VV[x] -= 2 * h; b = nb(VV, False)[0]; e1 = max(e1, np.abs((a - b) / (2 * h) - psi[x]**2).max())
    ec = []
    mu, eta, _, _ = nb(s.V, True); W = [None] + [s.eig(q, s.V)[1] for q in (m - 1, m)]
    for q, lab, off, Wq in ((m - 1, out, 0, W[1]), (m, inn, no, W[2])):
        P2 = Wq**2; T = P2.T @ P2; S = s.modes[q]['S']; act = s.modes[q]['act'][lab]
        A = (eta[off:off + len(lab)][act]**2).T @ T[np.ix_(lab[act], S)]; B = (psi[s.B[q]]**2).T @ P2[:, S]; ec.append(np.abs(A - B).max() if len(S) else np.nan)
    HB = np.diag(s.V[sites]) + s.eps * s.adj[np.ix_(sites, sites)]; EH = np.linalg.eigvalsh(HB)
    E1, E2 = s.eig(m - 1, s.V)[0], s.eig(m, s.V)[0]; rest = np.concatenate([np.delete(E1, out), np.delete(E2, inn)])
    dW = np.abs(np.sort(np.concatenate([mu0, rest])) - EH).max()
    # tail of psi_c beyond 2 ell from the interface
    X = s.X; R = s.R[m - 1]; sup = np.abs(X).max(1); dl = np.maximum(np.abs(X) - R, 0).sum(1)
    far = ((s.ring == m) & (dl >= 2 * ell)) | ((s.ring == m - 1) & (R + 1 - sup >= 2 * ell)); tail = np.abs(psi[far]).max() if far.any() else 0
    return len(mu0), e1, ec[0], ec[1], dW, tail, np.diff(EH).min(), np.diff(mu0).min()

if __name__ == "__main__":
    print("d eps ell | |Y|  |dmu/dV - psi^2|   (c) q=m-1   (c) q=m   Weyl   tail>2ell | e^{-ell}  gap(H) gap(B)   (maximum over 5 potentials)")
    for d, L, eps, ells in ((1, 24, .05, (2, 4, 6, 8, 10, 12)), (1, 24, .2, (2, 4, 6, 8, 10, 12, 14)), (1, 24, .5, (4, 8, 12, 16)), (2, 4, .01, (1, 2, 3)), (2, 4, .03, (1, 2, 3))):
        for ell in ells:
            r = [run(d, L, ell, eps, sd) for sd in range(5 if d == 1 else 2)]
            r = [max(x[i] for x in r) for i in range(6)] + [min(x[i] for x in r) for i in (6, 7)]
            print("%d %.2f %2d | %3d  %.1e  %.1e  %.1e  %.1e  %.1e | %.1e  %.1e %.1e" % (d, eps, ell, *r[:6], np.exp(-ell), *r[6:]), flush=True)
