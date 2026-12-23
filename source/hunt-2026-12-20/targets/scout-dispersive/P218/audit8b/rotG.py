# Audit of Theorem G: Prop. 38(e) for p = 1, 2, 3.  Chain, old ring {0..2L-1}, new ring {2L..6L-1}.  The form (1/(p+1)) sum_x |v_x|^{2p+2} of the old ring WITHOUT the monomials of the set A_2 (only active z_a, alpha != beta)
# is rotated with eta_c(a); the coefficient of I_{n0}^p in dZ/dI_n is compared with (p+1-p delta) T^(p)_{n n0} (unperturbed psi).  The same for y_l I_{n0}^p (A_1).  Counterfactual: all monomials alpha != beta removed (inactive ones too).
import os; os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np, itertools, time
def test(p, eps, ell, L=14, seed=3, res_pair=True):
    g = np.random.default_rng(seed); Nn = 6 * L; V = g.uniform(-1, 1, Nn); cut = 2 * L
    if res_pair: V[cut] = V[cut - 1] + eps / 5
    H = np.diag(V) + eps * (np.eye(Nn, k=1) + np.eye(Nn, k=-1)); W = np.zeros((Nn, Nn))
    for I in (np.arange(cut), np.arange(cut, Nn)): W[np.ix_(I, I)] = np.linalg.eigh(H[np.ix_(I, I)])[1]
    cen = np.abs(W).argmax(0); dp = cut - cen; dm = cen - cut + 1
    out = np.where((cen < cut) & (dp <= ell))[0]; inn = np.where((cen >= cut) & (dm <= ell))[0]; act = np.where(dp[out] > ell / 2)[0]; S = np.where((cen < cut) & (dp > ell))[0]
    Dl = 1e-6 * g.uniform(-1, 1, len(out)); Y = np.concatenate([out, inn]); B0 = W[:, Y].T @ H @ W[:, Y]; eta0 = np.linalg.eigh(B0)[1]; eta = np.linalg.eigh(B0 + np.diag(np.concatenate([Dl, np.zeros(len(inn))])))[1]
    psi = W[:, Y] @ eta0; psiD = W[:, Y] @ eta; x1 = np.arange(cut); x2 = np.arange(cut, Nn); no = len(out); nY = len(Y); Fac = p + 1 - p * np.eye(nY)
    P1 = W[np.ix_(x1, out)]; T = (psi**2).T @ psi**(2 * p); outer = (psiD[x2]**2).T @ psiD[x2]**(2 * p); vin = P1 @ eta[:no]; full = (vin**2).T @ vin**(2 * p)
    def removed(idx):
        """sum over x of the products of two monomials with different multisets of indices from idx"""
        R = np.zeros((nY, nY)); R1 = np.zeros((len(S), nY)); f = np.einsum('xa,ac->xac', P1[:, idx], eta[idx]); ms = list(itertools.combinations_with_replacement(range(len(idx)), p + 1)); ms1 = list(itertools.combinations_with_replacement(range(len(idx)), p)); WS = W[np.ix_(x1, S)]**2
        for n0 in range(nY):
            s1 = np.zeros((len(x1), nY)); s2 = np.zeros((len(x1), nY))
            for gam in ms:                                                                 # V_gam(x) for all n at once: sum over the arrangements of gam with the first factor carrying n
                v = np.zeros((len(x1), nY))
                for a in set(gam):
                    rest = list(gam); rest.remove(a); c = np.prod(np.arange(1, p + 1)) / np.prod([np.prod(np.arange(1, rest.count(b) + 1)) for b in set(rest)]) if p else 1
                    v += c * f[:, a, :] * np.prod(f[:, rest, n0], axis=1)[:, None]
                s1 += v; s2 += v**2
            R[:, n0] = (s1**2 - s2).sum(0); t1 = np.zeros(len(x1)); t2 = np.zeros(len(x1))
            for gam in ms1:
                c = np.prod(np.arange(1, p + 1)) / np.prod([np.prod(np.arange(1, gam.count(b) + 1)) for b in set(gam)]); v = c * np.prod(f[:, list(gam), n0], axis=1); t1 += v; t2 += v**2
            R1[:, n0] = WS.T @ (t1**2 - t2)
        return R, R1
    A2, A1 = removed(act); C = Fac * (full - A2 + outer); err = np.abs(C - Fac * T).max(); TS = (W[:, S]**2).T @ psi**(2 * p); ly = (p + 1) * np.abs((W[np.ix_(x1, S)]**2).T @ vin**(2 * p) - A1 - TS).max()
    B2, _ = removed(np.arange(no)); naive = np.abs(Fac * (full - B2 + outer - T)).max(); return no, len(act), len(inn), np.abs(Fac * A2).max(), err, ly, naive
print("modes in out_m, active ones, modes in in_{m+1}; max contribution of A_2; max|C_{n n0} - (p+1-p delta)T^(p)|; the same for y_l I_{n0}^p (l in S_m) with A_1; counterfactual (inactive monomials removed too)"); t0 = time.time()
for p in (1, 2, 3):
    for eps, ell, rp in ((.02, 4, True), (.1, 4, True), (.1, 6, True), (.1, 8, True), (.1, 8, False)):
        print("p = %d, eps = %.2f, ell = %d, resonant pair %s: %d %d %d; %.1e; %.1e; %.1e; %.1e  (%.0f s)" % ((p, eps, ell, rp) + test(p, eps, ell, res_pair=rp) + (time.time() - t0,)), flush=True)
