"""Theorem 4: signs and identities.
(i)   S^u_x(g) = z_x(g) * int S~_x(g-y) dJ(y) with J^ complex (not symmetric);
(ii)  Hoelder step (2.4) in the exact form  sum_x |S^u_x(g)| <= ||J||_oo^{1/r} ||Sigma||_r ;
(iii) nu^t computed as the LAW of y+s-s' (double sums over the group, letters in mu_8^X instead of T^X) against (2.8);
      nu^t >= 0 and total mass 1 ;
(iv)  average over t of int p^t d nu^t against (beta^2 sqrt d/4) sum_x int min(|S_x|,|S_x|^2) (t in mu_8^X; the products only
      contain t^n, n in {-1,0,1}, so mu_8 gives the same averages as T);
(v)   chi != 0, n = 0 gives 0 although a(chi,0) is not 0."""
import itertools, numpy as np
rng = np.random.default_rng(7)
R = 8
muR = np.exp(2j * np.pi * np.arange(R) / R)

def psi(u): return u / np.maximum(1, np.abs(u))

def run(N, nX, d):
    g = np.arange(N); Ch = np.exp(2j * np.pi * np.outer(g, g) / N)      # Ch[chi,g]
    J = rng.dirichlet(np.full(N, .7)); hJ = Ch.conj() @ J
    # disjoint A''_x, z_x arbitrary
    perm = rng.permutation(np.arange(1, N))[: nX * d].reshape(nX, d)
    z = rng.integers(0, N, nX)
    # arbitrary kernel on mu_R^X
    WW = np.array(list(itertools.product(range(R), repeat=nX)))
    T = rng.dirichlet(np.full(N, .5), size=len(WW))
    # give the kernel real influences: tilt
    for k, w in enumerate(WW):
        dens = np.ones(N)
        for x in range(nX):
            for b in perm[x]:
                dens = dens * (1 + .9 * (np.conj(muR[w[x]]) * Ch[b]).real)
        dens = np.maximum(dens, 0) * (T[k] * 0.3 + 0.7 / N) ; T[k] = dens / dens.sum()
    hT = T @ Ch.conj().T                                                 # [w,chi]
    def a(chi, n):                                                       # int w^n hat T_w(chi)
        ph = np.ones(len(WW), complex)
        for x in range(nX): ph = ph * muR[WW[:, x]] ** n[x]
        return (ph * hT[:, chi]).mean()
    infl = {b: a(b, tuple(int(i == x) for i in range(nX))) for x in range(nX) for b in perm[x]}
    beta = min(abs(v) for v in infl.values())
    ub = {b: beta ** 2 / abs(v) ** 2 for b, v in infl.items()}
    eps = {b: np.exp(2j * np.pi * rng.random()) for b in infl}
    S = np.array([sum(eps[b] * Ch[b] for b in perm[x]) / np.sqrt(d) for x in range(nX)])
    Su = np.array([sum(ub[b] * eps[b] * Ch[b] for b in perm[x]) / np.sqrt(d) for x in range(nX)])
    St = np.array([sum(ub[b] / hJ[(b - z[x]) % N] * eps[b] * Ch[(b - z[x]) % N] for b in perm[x]) / np.sqrt(d) for x in range(nX)])
    # (i)
    e1 = 0
    for x in range(nX):
        conv = np.array([sum(St[x][(gg - y) % N] * J[y] for y in range(N)) for gg in range(N)])
        e1 = max(e1, np.abs(Su[x] - Ch[z[x]] * conv).max())
    # (ii)
    Sig = np.abs(St).sum(axis=0); r = 1 + 3 * rng.random()
    e2 = (np.abs(Su).sum(axis=0) - (J.max() * N) ** (1 / r) * np.mean(Sig ** r) ** (1 / r)).max()
    # (iii)
    idx = {tuple(w): k for k, w in enumerate(WW)}
    autoc = np.zeros((len(WW), N))                                       # law of s-s' averaged over W, for given w
    fT = np.fft.fft(T, axis=1)
    for k, w in enumerate(WW):
        perm2 = [idx[tuple((w + W) % R)] for W in WW]
        autoc[k] = np.fft.ifft((fT[perm2] * fT.conj()).mean(axis=0)).real
    acc = 0; e3 = 0; e3b = 0; mn = 9; e5 = 0
    ns = list(itertools.product((-1, 0, 1), repeat=nX))
    A2 = {n: np.array([abs(a(chi, n)) ** 2 for chi in range(N)]) for n in ns}
    tt = WW if nX <= 2 else WW[rng.choice(len(WW), 40, replace=False)]
    for t in WW:
        tv = muR[t]
        Nt = np.ones((N, len(WW)))
        for x in range(nX):
            Nt *= 1 + .5 * (tv[x] * muR[WW[:, x]][None, :] * psi(S[x])[:, None]).real
        # law of y + (s-s')
        nu = np.zeros(N)
        for k in range(len(WW)):
            nu += np.fft.ifft(np.fft.fft(Nt[:, k] / N) * np.fft.fft(autoc[k])).real / len(WW)
        mn = min(mn, nu.min()); e3b = max(e3b, abs(nu.sum() - 1))
        hnu = Ch.conj() @ nu
        rhs = np.zeros(N, complex)
        for n in ns:
            prod = np.ones(N, complex)
            for x in range(nX):
                if n[x] == 1: prod = prod * psi(S[x]) * tv[x] / 4
                if n[x] == -1: prod = prod * np.conj(psi(S[x]) * tv[x]) / 4
            hN = (Ch.conj() @ prod) / N
            rhs += A2[n] * hN
        e3 = max(e3, np.abs(hnu - rhs).max())
        p = np.sqrt(d) * sum(tv[x] * Su[x] for x in range(nX))
        acc += (p * nu).sum() / len(WW)
    target = beta ** 2 * np.sqrt(d) / 4 * sum(np.minimum(np.abs(S[x]), np.abs(S[x]) ** 2).mean() for x in range(nX))
    pars = max(sum(abs(a(chi, n)) ** 2 for n in ns) for chi in range(N))
    return e1, e2, e3, e3b, mn, abs(acc - target), target, beta, pars

print('cols: (i) err | (ii) max(lhs-rhs) must be <=0 | (2.8) err | mass err | min nu^t >=0 | Step 6 err | Step 6 value | beta | sum|a|^2<=1')
for N, nX, d in [(11, 1, 3), (13, 2, 3), (17, 2, 4), (12, 2, 3), (16, 2, 2), (23, 2, 5)]:
    print((N, nX, d), ' '.join('%.3g' % v for v in run(N, nX, d)))
