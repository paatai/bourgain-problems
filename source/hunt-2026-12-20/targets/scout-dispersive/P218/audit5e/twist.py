# Audit of Theorem E: the twist (Prop. 26, (11.11)-(11.13)), Lemma 23 (b), (c).
# Three rings B_1, B_2, B_3 (max norm), eigenfunctions of the rings, shell blocks Y_2, Y_3, out_3, D_a = Z_a with the exact Z_4 (p = 1).
# (A) d(V,tau) = k.omega + s1 Omega_a + s2 Omega_b is computed from (11.11) (without KAM changes) and differentiated numerically in tau_{n0} and in V_x.
#     Compared with lam rho_q [2 sum_x psi_{n0}^2 D_x - k_{n0} T_{n0 n0}] and with D_x.
# (B) dichotomy: for random and for adversarial k the number  max( 4|B_q| max_x|D_x|/kap , |B_q| |2 sum psi_{n0}^2 D_x - k T|/(0.48 kap) )  must be >= 1.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import itertools, sys
import numpy as np
lam = 1.0

class Sys:
    def __init__(s, d, L, ell, eps, rho, seed, M=3, V=None):
        s.d, s.eps, s.M = d, eps, M; s.R = [0] + [L * 2**m for m in range(1, M + 1)]; s.ell = [0] + ell; s.rho = [0] + rho
        s.X = np.array(list(itertools.product(range(-s.R[M], s.R[M] + 1), repeat=d))); s.N = len(s.X); sup = np.abs(s.X).max(1)
        s.ring = np.zeros(s.N, int)
        for m in range(M, 0, -1): s.ring[sup <= s.R[m]] = m
        s.D1 = np.abs(s.X[:, None] - s.X[None]).sum(-1); s.adj = (s.D1 == 1).astype(float)
        rng = np.random.default_rng(seed); s.V = rng.uniform(-1, 1, s.N) if V is None else V.copy()
        # labels are fixed at the base potential (the cell): centres, types, signs
        s.B = [None] + [np.where(s.ring == m)[0] for m in range(1, M + 1)]; s.modes = []; s.ref = {}
        for m in range(1, M + 1):
            E, W = s.eig(m, s.V); c = s.B[m][np.abs(W).argmax(0)]
            s.ref[m] = np.abs(W).argmax(0)
            dp = s.R[m] + 1 - sup[c]                                              # l^1 distance to the complement of Lam_m
            dm = np.maximum(np.abs(s.X[c]) - s.R[m - 1], 0).sum(1) if m > 1 else np.full(len(c), 10**9)
            out, inn = dp <= s.ell[m], dm <= s.ell[m]
            s.modes.append(dict(c=c, out=np.where(out)[0], inn=np.where(inn)[0], S=np.where(~(out | inn))[0], act=(dp > s.ell[m] / 2) & (dm > s.ell[m] / 2)))
        s.modes = [None] + s.modes
    def eig(s, m, V):
        B = s.B[m]; E, W = np.linalg.eigh(np.diag(V[B]) + s.eps * s.adj[np.ix_(B, B)])
        if m in s.ref: W = W * np.sign(W[s.ref[m], np.arange(len(B))])
        return E, W
    def freqs(s, V, tau, withD=True):
        """tau[m]: vector over all modes of ring m (only S used).  Returns omega[m] (all modes, S used), Omega and psi^2 for blocks Y_2..Y_M and out_M."""
        E, W, Z, T = [None], [None], [None], [None]
        for m in range(1, s.M + 1):
            e, w = s.eig(m, V); P2 = w**2; t = P2.T @ P2; q = s.modes[m]; I = np.zeros(len(e)); I[q['S']] = s.rho[m] * tau[m][q['S']]
            a = q['act']; z = np.where(a, lam * (2 * t @ I - np.diag(t) * I), 0.0)
            E.append(e); W.append(w); Z.append(z); T.append(t)
        om = [None] + [E[m] + Z[m] for m in range(1, s.M + 1)]; blocks = {}
        for m in range(2, s.M + 1):
            o, i = s.modes[m - 1]['out'], s.modes[m]['inn']; g = W[m - 1][:, o].T @ s.adj[np.ix_(s.B[m - 1], s.B[m])] @ W[m][:, i]
            K = np.block([[np.diag(E[m - 1][o]), s.eps * g], [s.eps * g.T, np.diag(E[m][i])]]); D = np.concatenate([Z[m - 1][o], Z[m][i]]) if withD else 0 * np.concatenate([Z[m - 1][o], Z[m][i]])
            mu, eta = np.linalg.eigh(K + np.diag(D)); _, eta0 = np.linalg.eigh(K)
            psi = np.zeros((s.N, len(mu))); psi[np.ix_(s.B[m - 1], range(len(mu)))] = W[m - 1][:, o] @ eta0[:len(o)]; psi[np.ix_(s.B[m], range(len(mu)))] = W[m][:, i] @ eta0[len(o):]
            blocks[m] = (mu, eta, psi, len(o))
        o = s.modes[s.M]['out']; psi = np.zeros((s.N, len(o))); psi[np.ix_(s.B[s.M], range(len(o)))] = W[s.M][:, o]
        blocks['out'] = ((E[s.M] + Z[s.M])[o] if withD else E[s.M][o], None, psi, 0)
        return om, blocks, W, T, E
    def val(s, V, tau, k, lab, withD=True):
        om, bl, W, T, E = s.freqs(V, tau, withD); r = sum(k[m] @ (om[m] if withD else E[m]) for m in range(1, s.M + 1))
        for sg, (q, c) in lab: r += sg * bl[q][0][c]
        return r
    def Dx(s, V, tau, k, lab):
        om, bl, W, T, E = s.freqs(V, tau); r = np.zeros(s.N)
        for m in range(1, s.M + 1): r[s.B[m]] += W[m]**2 @ k[m]
        for sg, (q, c) in lab: r += sg * bl[q][2][:, c]**2
        return r, W, T

def randk(s, rng, size, dens):
    k = [None]
    for m in range(1, s.M + 1):
        v = np.zeros(len(s.B[m])); S = s.modes[m]['S']; v[S] = rng.integers(-size, size + 1, len(S)) * (rng.random(len(S)) < dens); k.append(v)
    return k

def first_max(s, k):
    kap = max(np.abs(k[m]).max() for m in range(1, s.M + 1))
    for m in range(1, s.M + 1):
        i = np.where(np.abs(k[m]) == kap)[0]
        if len(i): return kap, m, i[0]

def testA(s, seed, ntest):
    rng = np.random.default_rng(seed); tau = [None] + [1 + rng.random(len(s.B[m])) for m in range(1, s.M + 1)]
    om, bl, W, T, E = s.freqs(s.V, tau); keys = [q for q in bl if len(bl[q][0])]; wt = wv = 0; cnt = 0; kinds = {}
    for t in range(ntest):
        k = randk(s, rng, int(rng.integers(1, 30)), [1., .3, .05][t % 3]); 
        if not any(np.abs(k[m]).max() > 0 for m in range(1, s.M + 1)): continue
        nl = t % 3; lab = []
        for u in range(nl): q = keys[rng.integers(len(keys))]; lab.append((rng.choice([-1, 1]), (q, rng.integers(len(bl[q][0])))))
        kap, q, n0 = first_max(s, k); Dx, W_, T_ = s.Dx(s.V, tau, k, lab); B = s.B[q]
        pred = 2 * (W_[q][:, n0]**2 @ Dx[B]) - k[q][n0] * T_[q][n0, n0]
        h = 1e-3; f = []
        for sg in (1, -1): tt = [None] + [x.copy() for x in tau[1:]]; tt[q][n0] += sg * h; f.append(s.val(s.V, tt, k, lab))
        num = (f[0] - f[1]) / (2 * h) / (lam * s.rho[q]); wt = max(wt, abs(num - pred) / kap)
        x = rng.integers(s.N); hv = 1e-5; g = []
        for sg in (1, -1): VV = s.V.copy(); VV[x] += sg * hv; g.append(s.val(VV, tau, k, lab))
        wv = max(wv, abs((g[0] - g[1]) / (2 * hv) - Dx[x]) / kap); cnt += 1
    return cnt, wt, wv

def dich(s, k, lab=()):
    tau = [None] + [np.ones(len(s.B[m])) for m in range(1, s.M + 1)]
    kap, q, n0 = first_max(s, k); Dx, W, T = s.Dx(s.V, tau, k, lab); B = s.B[q]
    a = 4 * len(B) * np.abs(Dx[B]).max() / kap; b = len(B) * abs(2 * (W[q][:, n0]**2 @ Dx[B]) - k[q][n0] * T[q][n0, n0]) / (0.48 * kap)
    return a, b

if __name__ == "__main__":
    print("(A) derivative of d in tau_{n0} against lam rho_q[2 sum psi_{n0}^2 D_x - k T], derivative in V_x against D_x; errors divided by kap")
    for d, L, ell, eps, rho, seed in ((1, 8, [5, 7, 9], .05, [1e-4, 1e-6, 1e-8], 1), (1, 8, [5, 7, 9], .3, [1e-4, 1e-6, 1e-8], 2), (1, 12, [8, 10, 12], .1, [1e-5, 1e-7, 1e-9], 3), (2, 2, [2, 2, 3], .03, [1e-5, 1e-6, 1e-7], 4)):
        s = Sys(d, L, ell, eps, rho, seed); c, wt, wv = testA(s, seed, 60 if d == 1 else 24)
        print("d=%d R=%s |B|=%s |S|=%s blocks |Y|=%s out=%d eps=%.2f: %d functions d; error tau %.1e, error V %.1e (1/|B_3| = %.1e)" % (d, s.R[1:], [len(b) for b in s.B[1:]], [len(q['S']) for q in s.modes[1:]],
              [len(s.modes[m - 1]['out']) + len(s.modes[m]['inn']) for m in range(2, s.M + 1)], len(s.modes[s.M]['out']), eps, c, wt, wv, 1 / len(s.B[3])), flush=True)
    print("(B) dichotomy: min over k of max(a,b), a = 4|B| max|D_x|/kap, b = |B||[...]|/(0.48 kap); must be >= 1")
    rng = np.random.default_rng(7)
    for name, d, L, ell, eps, V in (("random V", 1, 8, [5, 7, 9], .3, None), ("V = 0 (extended eigenfunctions, psi_n^2 = psi_{N+1-n}^2)", 1, 6, [2, 2, 2], 1., 0), ("V symmetric (pairs)", 1, 8, [3, 4, 5], .2, 's'), ("d=2 random", 2, 2, [1, 2, 2], .05, None)):
        s0 = Sys(d, L, ell, eps, [1e-4] * 3, 5)
        if V is not None:
            v = np.zeros(s0.N) if isinstance(V, int) else np.array([s0.V[np.where((np.abs(s0.X) == np.abs(x)).all(1))[0].max()] for x in s0.X])
            v = v + 1e-9 * np.random.default_rng(1).uniform(-1, 1, s0.N); s0 = Sys(d, L, ell, eps, [1e-4] * 3, 5, V=v)
        s = s0; best = (9e9,); nv = 0
        for q in range(1, 4):                                                       # adversarial: k = rounded null vectors of the matrix psi_n(x)^2, scaled
            S = s.modes[q]['S']; W = s.eig(q, s.V)[1]; U, sv, Vt = np.linalg.svd(W[:, S]**2)
            for j in range(1, min(12, len(S)) + 1):
                for K in (1, 3, 30, 1000, 10**6):
                    v = Vt[-j] / np.abs(Vt[-j]).max(); kk = [None] + [np.zeros(len(b)) for b in s.B[1:]]; kk[q][S] = np.round(K * v); a, b = dich(s, kk); nv += 1; best = min(best, (max(a, b), a, b, 'null', q, j, K))
        for t in range(1500 if d == 1 else 300):
            k = randk(s, rng, int(rng.integers(1, 9)), [1., .2, .05][t % 3])
            if any(np.abs(k[m]).max() > 0 for m in range(1, 4)): a, b = dich(s, k); nv += 1; best = min(best, (max(a, b), a, b, 'random'))
        print("%s: %d vectors k, min max(a,b) = %.2f at a = %.2g, b = %.2f %s; smallest singular value of psi_n(x)^2 in the last ring %.1e" % (name, nv, best[0], best[1], best[2], best[3:], sv[-1]), flush=True)
