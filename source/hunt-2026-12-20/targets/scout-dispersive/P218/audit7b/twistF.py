# Audit of Theorem F: Lemma 28 (b), (c), Prop. 30(e), (12.2), (12.7), (12.8) and the dichotomy of Prop. 33 when the shell modes are opened.
# Three rings B_1, B_2, B_3 (max norm).  All modes of S = S^(1) u S^(2) u S^(3) (ring modes and shell modes (m,c)^*) have an amplitude, X = out_3 are normal modes.
# The frequencies are computed as in the text (leading order, without KAM changes), step by step:
#   stage q: rotation z_a = sum_c eta_c(a) q_c with the matrix B^0+D, D_a = Omega_a-E_a (a in out_{q-1}); then delta_q(n) = lam rho_q sum_{c in S^(q)} C_nc tau_c with
#   C_nc = 2 sum_{a in out_{q-1}} T_na eta_c(a)^2 (n old), = (2-delta_nc) T^D_nc (n, c new; T^D with the rotated functions psi^D over B_{q-1} u B_q).
# (A) difference quotients of d = k.omega+j.Omega in tau_{n0} and V_x against lam rho_q[2 sum_x psi_{n0}^2 D_x-k_{n0}T_{n0n0}] and D_x, also with n0 a shell mode.
# (B) the dichotomy for adversarial k: max(4|Bh_q| max_x|D_x|/kap, |Bh_q||[...]|/(0.48 kap)) >= 1.
import os, sys, itertools
sys.dont_write_bytecode = True
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
lam = 1.0

class Rings:
    def __init__(s, d, R, ell, eps, rho, seed, V=None):
        s.d, s.eps, s.M, s.R, s.ell, s.rho = d, eps, len(R), [0] + R, [0] + ell, [0] + rho
        s.X = np.array(list(itertools.product(range(-R[-1], R[-1] + 1), repeat=d))); s.N = len(s.X); sup = np.abs(s.X).max(1)
        s.ring = np.zeros(s.N, int)
        for m in range(s.M, 0, -1): s.ring[sup <= s.R[m]] = m
        s.adj = (np.abs(s.X[:, None] - s.X[None]).sum(-1) == 1).astype(float)
        s.V = np.random.default_rng(seed).uniform(-1, 1, s.N) if V is None else V.copy()
        s.B = [None] + [np.where(s.ring == m)[0] for m in range(1, s.M + 1)]; s.ref = {}; s.ty = [None]
        for m in range(1, s.M + 1):
            E, W = s.eig(m, s.V); s.ref[m] = np.abs(W).argmax(0); c = s.B[m][s.ref[m]]
            dp = s.R[m] + 1 - sup[c]; dm = np.maximum(np.abs(s.X[c]) - s.R[m - 1], 0).sum(1) if m > 1 else np.full(len(c), 10**9)
            o = dp <= s.ell[m]; i = (dm <= s.ell[m]) & ~o
            s.ty.append(dict(out=np.where(o)[0], inn=np.where(i)[0], S=np.where(~(o | i))[0], act=dp > s.ell[m] / 2, dp=dp))
        s.etaref = {}
        # labels: S^(1), S^(2), S^(3): ('r', m, i) ring mode, ('s', m, c) shell mode; X = out_M
        s.lab = []
        for m in range(1, s.M + 1):
            if m > 1: s.lab += [('s', m, c) for c in range(len(s.ty[m - 1]['out']) + len(s.ty[m]['inn']))]
            s.lab += [('r', m, i) for i in s.ty[m]['S']]
        s.nS = len(s.lab); s.lab += [('r', s.M, i) for i in s.ty[s.M]['out']]; s.q = np.array([l[1] for l in s.lab]); s.nl = len(s.lab)
        s.psi0 = None; om, s.psi0 = s.freq(s.V, np.ones(s.nS))
    def eig(s, m, V):
        B = s.B[m]; E, W = np.linalg.eigh(np.diag(V[B]) + s.eps * s.adj[np.ix_(B, B)])
        if m in s.ref: W = W * np.sign(W[s.ref[m], np.arange(len(B))])
        return E, W
    def freq(s, V, tau):
        """returns the frequencies of all labels and the static functions psi_n (columns)"""
        e, W = {}, {}
        for m in range(1, s.M + 1): e[m], w = s.eig(m, V); W[m] = np.zeros((s.N, len(e[m]))); W[m][s.B[m]] = w
        idx = {l: i for i, l in enumerate(s.lab)}; om = np.zeros(s.nl); psi = np.zeros((s.N, s.nl)); psiD = np.zeros((s.N, s.nl)); Om_out = None
        for m in range(1, s.M + 1):
            t = s.ty[m]; new = [i for i, l in enumerate(s.lab) if l[1] == m and i < s.nS]; ringS = [i for i in new if s.lab[i][0] == 'r']; old = [i for i in range(s.nS) if s.q[i] < m]
            for i in ringS: om[i] = e[m][s.lab[i][2]]; psi[:, i] = psiD[:, i] = W[m][:, s.lab[i][2]]
            if m > 1:
                o, n = s.ty[m - 1]['out'], t['inn']; a = np.hstack([W[m - 1][:, o], W[m][:, n]]); Ea = np.concatenate([e[m - 1][o], e[m][n]])
                g = W[m - 1][:, o].T @ s.adj @ W[m][:, n]; K = np.block([[np.diag(Ea[:len(o)]), s.eps * g], [s.eps * g.T, np.diag(Ea[len(o):])]])
                D = np.concatenate([Om_out - e[m - 1][o], np.zeros(len(n))]); mu, eta = np.linalg.eigh(K + np.diag(D)); mu0, eta0 = np.linalg.eigh(K)
                sh = [idx[('s', m, c)] for c in range(len(mu))]; om[sh] = mu; psi[:, sh] = a @ eta0; psiD[:, sh] = a @ eta
                s.last = dict(eta=eta, eta0=eta0, D=D, gaps=np.diff(mu).min() if len(mu) > 1 else 1.)
            outW = W[m][:, t['out']]; Om_o = e[m][t['out']].copy(); c = np.array(new); I = s.rho[m] * tau[c]
            Tn = lambda A: 2 * (A**2).T @ (psiD[:, c]**2)                                     # 2 T^D
            if len(old):                                                                      # C_{lc} = 2 sum_{a in out_{m-1}} T_la eta_c(a)^2 for shell modes c, 0 for ring modes c
                C = np.zeros((len(old), len(c))); Wo = W[m - 1][:, s.ty[m - 1]['out']]; Tla = (psiD[:, old]**2).T @ Wo**2
                for u, i in enumerate(c):
                    if s.lab[i][0] == 's': C[:, u] = 2 * Tla @ eta[:Wo.shape[1], s.lab[i][2]]**2
                om[old] += lam * C @ I
            Cn = Tn(psiD[:, c]); Cn[np.arange(len(c)), np.arange(len(c))] *= .5; om[c] += lam * Cn @ I
            act = t['act'][t['out']]; Om_o += np.where(act, lam * Tn(outW) @ I, 0.); Om_out = Om_o
        X = np.arange(s.nS, s.nl); om[X] = Om_out; psi[:, X] = outW
        if s.psi0 is not None:                                                                # fix signs / order at the base potential
            psi = psi * np.sign((psi * s.psi0).sum(0))
        return om, psi
    def coef(s, rng, size, dens, nj):
        k = np.zeros(s.nl); k[:s.nS] = rng.integers(-size, size + 1, s.nS) * (rng.random(s.nS) < dens)
        if not np.abs(k[:s.nS]).max(): k[rng.integers(s.nS)] = 1
        for _ in range(nj):
            if s.nl > s.nS: k[rng.integers(s.nS, s.nl)] += rng.choice([-1, 1])
        return k
    def bracket(s, k, psi):
        kap = np.abs(k[:s.nS]).max(); n0 = int(np.where(np.abs(k[:s.nS]) == kap)[0][0]); q = s.q[n0]; D = psi**2 @ k; p = psi[:, n0]**2
        Bh = np.where((s.ring == q) | (s.ring == q - 1))[0]
        return kap, n0, q, D, Bh, 2 * p @ D - k[n0] * p @ p

def testA(s, seed, nt):
    rng = np.random.default_rng(seed); tau = 1 + rng.random(s.nS); om, psi = s.freq(s.V, tau); wt = {'r': 0., 's': 0.}; wv = 0; cnt = {'r': 0, 's': 0}
    for t in range(nt):
        k = s.coef(rng, int(rng.integers(1, 20)), [1., .3, .05][t % 3], [0, 1, 4][(t // 3) % 3])
        if t % 2:                                                                             # force n0 to be a shell mode
            sh = [i for i in range(s.nS) if s.lab[i][0] == 's']; k[rng.choice(sh)] = rng.choice([-1, 1]) * (np.abs(k[:s.nS]).max() + 1)
        kap, n0, q, D, Bh, br = s.bracket(k, psi); h = 1e-2; f = []
        for sg in (1, -1): tt = tau.copy(); tt[n0] += sg * h; f.append(s.freq(s.V, tt)[0] - om)
        num = (k @ (f[0] - f[1])) / (2 * h) / (lam * s.rho[q]); ty = s.lab[n0][0]; wt[ty] = max(wt[ty], abs(num - br) / kap); cnt[ty] += 1
        x = rng.integers(s.N); hv = 1e-6; g = []
        for sg in (1, -1): VV = s.V.copy(); VV[x] += sg * hv; g.append(s.freq(VV, tau)[0] - om)
        wv = max(wv, abs(k @ (g[0] - g[1]) / (2 * hv) - D[x]) / kap)
    return cnt, wt, wv

def lemma28(s):
    """worst values in Lemma 28 (b), (c) for the last shell block (stage M)"""
    om, psi = s.freq(s.V, np.ones(s.nS)); o = s.ty[s.M - 1]['out']; act = s.ty[s.M - 1]['act'][o]; eta = s.last['eta']; m = s.M - 1; w = np.zeros((s.N, len(s.B[m]))); w[s.B[m]] = s.eig(m, s.V)[1]
    sec = 0; cs = []
    for u in range(len(o)):
        if act[u]: v = np.sort(np.abs(eta[u]))[::-1]; sec = max(sec, v[1] if len(v) > 1 else 0); cs.append(np.abs(eta[u]).argmax())
    old = [i for i in range(s.nS) if s.q[i] <= m]; Tla = (psi[:, old]**2).T @ w[:, o]**2; ina = Tla[:, ~act].max() if (~act).any() and len(old) else 0.
    sh = [i for i in range(s.nS) if s.lab[i][0] == 's' and s.q[i] == s.M]; dev = np.abs(Tla @ eta[:len(o)]**2 - (psi[:, old]**2).T @ psi[:, sh]**2).max()
    return len(cs), len(set(cs)), sec, ina, dev, np.abs(s.last['D']).max()

if __name__ == "__main__":
    print("(A) and Lemma 28.  Errors divided by kap; 'ring'/'shell': type of n0.  Lemma 28: active a in out_2: number, number of different c(a), largest second entry |eta_c(a)|; max T_la (a inactive); max |sum eta_c(a)^2 T_la - T_ln|; max|D|")
    for d, R, ell, eps, rho, seed in ((1, [8, 24, 72], [3, 5, 8], .10, [1e-4, 1e-7, 1e-10], 1), (1, [8, 24, 72], [3, 5, 8], .02, [1e-4, 1e-7, 1e-10], 1), (1, [12, 36, 108], [6, 9, 14], .10, [1e-5, 1e-8, 1e-11], 2), (1, [12, 36, 108], [6, 9, 14], .10, [1e-3, 1e-6, 1e-9], 2),
                                      (2, [2, 5, 11], [1, 2, 3], .02, [1e-5, 1e-7, 1e-9], 4)):
        s = Rings(d, R, ell, eps, rho, seed); c, wt, wv = testA(s, seed, 60 if d == 1 else 18); l = lemma28(s)
        print("d=%d R=%s ell=%s eps=%.2f rho=%s: |S|=%d, of these shell modes %d, |X|=%d; error tau: ring %.1e (%d), shell %.1e (%d), error V %.1e; 1/|Bh_3| = %.1e | Lemma 28: %d %d %.1e %.1e %.1e %.1e" % (
              d, R, ell, eps, rho, s.nS, sum(l_[0] == 's' for l_ in s.lab), s.nl - s.nS, wt['r'], c['r'], wt['s'], c['s'], wv, 1 / (s.N - len(s.B[1])), *l), flush=True)
    print("(B) dichotomy, min over k of max(a,b), a = 4|Bh_q| max|D_x|/kap, b = |Bh_q||[...]|/(0.48 kap) (must be >= 1); 'exact null': k integer, sum k_n psi_n^2 = 0 up to rounding")
    rng = np.random.default_rng(7)
    for name, d, R, ell, eps, V in (("random V", 1, [6, 18, 54], [2, 4, 6], .3, None), ("V = 0", 1, [5, 15, 45], [2, 3, 5], 1., 0), ("V symmetric (pairs)", 1, [6, 18, 40], [2, 4, 6], .2, 's'), ("V 2-periodic", 1, [6, 18, 40], [2, 4, 6], .4, 'p'), ("d=2 random", 2, [1, 4, 9], [1, 1, 2], .05, None)):
        if V is not None:
            s0 = Rings(d, R, ell, eps, [1e-4] * 3, 5); v = np.zeros(s0.N) if V == 0 else np.array([s0.V[np.where((np.abs(s0.X) == np.abs(x)).all(1))[0].max()] for x in s0.X]) if V == 's' else (s0.X[:, 0] % 2) * .7
            V = v + 1e-9 * np.random.default_rng(1).uniform(-1, 1, s0.N)
        s = Rings(d, R, ell, eps, [1e-4] * 3, 5, V=V); psi = s.freq(s.V, np.ones(s.nS))[1]; best = (9e9,); nv = 0; bsh = 9e9
        def ev(k, nm):
            global best, nv, bsh
            kap, n0, q, D, Bh, br = s.bracket(k, psi); a = 4 * len(Bh) * np.abs(D[Bh]).max() / kap; b = len(Bh) * abs(br) / (.48 * kap); nv += 1
            if max(a, b) < best[0]: best = (max(a, b), a, b, nm, s.lab[n0][0], q)
            if s.lab[n0][0] == 's': bsh = min(bsh, max(a, b))
        sets = [np.arange(s.nS)] + [np.where(s.q[:s.nS] == m)[0] for m in (1, 2, 3)] + [np.where((s.q[:s.nS] == m) | (s.q[:s.nS] == m + 1))[0] for m in (1, 2)] + [np.array([i for i in range(s.nS) if s.lab[i][0] == 's'])]
        for S in sets:
            U, sv, Vt = np.linalg.svd(psi[:, S]**2)
            for j in range(1, min(16, len(S)) + 1):
                for K in (1, 3, 30, 1000, 10**6):
                    v = Vt[-j] / np.abs(Vt[-j]).max(); kk = np.zeros(s.nl); kk[S] = np.round(K * v)
                    if np.abs(kk).max(): ev(kk, 'null j=%d K=%d' % (j, K))
        for t in range(3000 if d == 1 else 500): ev(s.coef(rng, int(rng.integers(1, 9)), [1., .2, .05][t % 3], [0, 1, 4][(t // 3) % 3]), 'random')
        print("%s: %d vectors k; min max(a,b) = %.2f at a = %.2g, b = %.2f (%s; type of n0: %s, q = %d); min with n0 a shell mode %.2f" % (name, nv, *best, bsh), flush=True)
