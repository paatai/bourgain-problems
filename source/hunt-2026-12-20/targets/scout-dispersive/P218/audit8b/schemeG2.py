# As schemeG.py, but with TWO active waiting modes: the critical case of (c1), because then monomials with k = 0 and alpha != beta exist (e.g. rho z_2 conj(z_3)|z_2|^2).
# Chain with 6 sites, ring 1 = {1,2,3,4}: 1 opened, 2, 3 waiting and active, 4 waiting and inactive; ring 2 = {5,6}: 5 in the shell block, 6 pure ring mode.  NF = 0: no normal form before the opening (counterfactual).
import numpy as np, math, time, itertools, sys
from schemeG import br, lin, step, form, linsub, binom, isact, deg
from collections import defaultdict
def run(p, eps, V, rho, NF):
    t0 = time.time(); H = np.diag(V) + eps * (np.eye(6, k=1) + np.eye(6, k=-1)); I1, I2 = np.arange(4), np.arange(4, 6)
    def eig(I):
        E, W = np.linalg.eigh(H[np.ix_(I, I)]); o = np.argsort(np.abs(W).argmax(0)); W = W[:, o]; return E[o], W * np.sign(W[range(len(I)), range(len(I))])
    E1, W1 = eig(I1); E2, W2 = eig(I2); o0 = np.zeros(0)
    # only the monomials that can reach degree <= 2p+4 in the end with the wanted accuracy are kept: total degree <= Dm
    Dm = 2 * p * (NF + 1) + 2; K = form(W1, p, 4, 1 / (p + 1), 0)
    for D in range(2 * p + 2, 2 * p * NF + 3, 2): K, _ = step(K, o0, E1, lambda m: deg(m) == D and m[2][3] + m[3][3] == 0 and m[2] != m[3], Dm)
    D2 = 2 * p + 4; P = defaultdict(float)
    for m, v in K.items():
        a, c = m[2][0], m[3][0]; rest = deg(m) - a - c
        for l in range(0, (D2 - rest) // 2 + 1): P[((c - a,), (l,), m[2][1:], m[3][1:])] += v * binom((a + c) / 2, l) * rho**((a + c) / 2 - l)
    P = dict(P); om = E1[:1].copy(); Om = E1[1:].copy(); lo = []
    for it in range(6):
        nl = {m: v for m, v in P.items() if deg(m) <= 2 and isact(m)}
        for m, v in nl.items():
            if m[1] == (1,): om += v
            for a in range(3):
                if m[2][a] == 1: Om[a] += v
        P = {m: v for m, v in P.items() if m not in nl}; lo.append(max([abs(v) for m, v in P.items() if deg(m) <= 2] + [0.]))
        if lo[-1] < 1e-18: break
        P, _ = step(P, om, Om, lambda m: deg(m) <= 2, D2, 3)
    Ph = {m: v for m, v in P.items() if 3 <= deg(m) <= 2 * p + 2}; print("p = %d, eps = %.3f, rho = %.0e, NF = %d (normal form up to degree %d, %d monomials); P^low: %s" % (p, eps, rho, NF, 2 * p * NF + 2 if NF else 0, len(K), " ".join("%.0e" % x for x in lo)))
    ina = lambda m: m[2][2] + m[3][2] > 0; mx = lambda s: max([abs(v) for v in s] + [0.])
    for D in range(3, 2 * p + 2):
        print("  (c1) D = %d: Z_D %.1e; active, k = 0, alpha != beta: %.1e; active, k != 0: %.1e; with the inactive mode: %.1e" % (D, mx(v for m, v in Ph.items() if deg(m) == D and isact(m) and not ina(m)),
            mx(v for m, v in Ph.items() if deg(m) == D and m[1][0] <= 1 and m[0] == (0,) and m[2] != m[3] and not ina(m)), mx(v for m, v in Ph.items() if deg(m) == D and m[1][0] <= 1 and m[0] != (0,) and not ina(m)), mx(v for m, v in Ph.items() if deg(m) == D and ina(m))))
    F6 = form(W1[:, 1:], p, 3, 1 / (p + 1), 1); F4 = {}
    for x in range(4): F4 = lin((1, F4), ((p + 1) * W1[x, 0]**2, form(W1[x:x+1, 1:], p - 1, 3, 1., 1)))
    keep = lambda m: not (not ina(m) and m[2] != m[3]); tgt = {m: v for m, v in F6.items() if keep(m)}; tgt.update({(m[0], (1,), m[2], m[3]): v for m, v in F4.items() if keep(m)})
    got = {m: v for m, v in Ph.items() if deg(m) == 2 * p + 2 and m[0] == (0,) and m[1][0] <= 1}; er = max(abs(got.get(m, 0.) - tgt.get(m, 0.)) for m in set(got) | set(tgt)); print("  (c2), (c3): largest error %.1e = %.1e rho" % (er, er / rho))
    B0 = np.diag(np.concatenate([E1[1:], E2[:1]])); gm = eps * np.outer(W1[3, 1:], W2[0, :1]); B0[:3, 3:] = gm; B0[3:, :3] = gm.T; Dd = np.concatenate([Om - E1[1:], [0.]])
    def srt(M): mu, eta = np.linalg.eigh(M); return mu, eta * np.sign(eta[np.abs(eta).argmax(0), range(4)])
    mu0, eta0 = srt(B0); mu, eta = srt(B0 + np.diag(Dd))
    def full(et): A = np.zeros((6, 5)); A[:4, :4] = W1[:, 1:] @ et[:3]; A[4:, :4] = W2[:, :1] @ et[3:]; A[4:, 4] = W2[:, 1]; return A
    psi, psiD = full(eta0), full(eta); Rot = np.zeros((3, 5)); Rot[:, :4] = eta[:3]
    K = lin((1, linsub(Ph, Rot, 5)), (1, form(psiD[4:], p, 5, 1 / (p + 1), 1))); OmN = np.concatenate([mu, E2[1:]]); chi = {}
    e5 = lambda n, q: tuple(q if i == n else 0 for i in range(5)); ps = np.zeros((6, 6)); ps[:4, 0] = W1[:, 0]; ps[:, 1:] = psi; T = (ps**2).T @ psi**(2 * p); Fac = (p + 1) * np.ones((6, 5)); Fac[1:, :] -= p * np.eye(5)
    act = [c for c in range(4) if eta0[2, c]**2 < .02 and eta0[3, c]**2 < .02] ; print("  shell block: weights of the inactive mode 4 and of the new mode 5 in the four eigenvectors:", np.array2string(eta0[2:]**2, precision=4).replace("\n", ""))
    def coef(K):
        C = np.zeros((6, 5))
        for n0 in range(5):
            C[0, n0] = K.get(((0,), (1,), e5(n0, p), e5(n0, p)), 0.)
            for n in range(5): a = tuple(np.add(e5(n0, p), e5(n, 1)).tolist()); C[n + 1, n0] = K.get(((0,), (0,), a, a), 0.) * (p + 1 if n == n0 else 1)
        return C
    for D in range(3, 2 * p + 3):
        K, f = step(K, om, OmN, lambda m: deg(m) == D and m[1][0] <= 1 and not isact(m), 2 * p + 2)
        chi[D] = mx(f.values())
    er = np.abs(coef(K) - Fac * T); bad = sum(1 for m in K if deg(m) <= 2 * p + 1 and m[2][4] + m[3][4] > 0)
    print("  chi_D: %s\n  (b'): %d bad monomials; (e): largest error %.1e = %.1e rho  (%.0f s)" % ("; ".join("D = %d: %.1e" % t for t in chi.items()), bad, er.max(), er.max() / rho, time.time() - t0), flush=True)
if __name__ == "__main__":
    for name, V in (("no resonance between the two active waiting modes", [.93, -.41, .37, -.752, -.75, .55]), ("the two active waiting modes in resonance, V_2-V_3 = 0.002", [.93, .372, .37, -.752, -.75, .55])):
        print("=== " + name)
        for NF in (0, 1, 2):
            for rho in (1e-2, 1e-3): run(2, .02, V, rho, NF)
