"""Second derivation of Theorem 1 (centred kernel, no coupling). Exact finite sums, W in mu_4^X or mu_5^X (only the first
two moments of a letter are used, so mu_R with R>=3 gives the same formulas as the circle).
Checks:  (A) a(b,x_i) = (rho/2)( J^(b-x_i) - E[ m_i J_{i-1}^(b) ] ), T_W >= 0, mass 1, mean over W of T_W = J
         (B) (1/8) sum_i E|m_i|^2 <= D_J(X) + n rho^2/2
         (C) for quasi-independent X, rho=1/8:  sum_i E|m_i|^2 <= (32/5) log||J||_oo
"""
import itertools, math, numpy as np
rng = np.random.default_rng(5)
mu4 = np.array([1, 1j, -1, -1j])

def chars(mods):
    els = list(itertools.product(*[range(m) for m in mods]))
    A = np.array(els, float) / np.array(mods, float); B = np.array(els, float)
    return els, np.exp(2j * np.pi * (B @ A.T))

def DJ(Ch, X, J):
    n = len(X); s = 0
    for w in itertools.product(range(4), repeat=n):
        P = np.ones(Ch.shape[1])
        for i, x in enumerate(X): P = P * (1 + (np.conj(mu4[w[i]]) * Ch[x]).real)
        p = P @ J
        if p > 1e-300: s += p * math.log(p)
    return s / 4 ** n

def kernel(Ch, X, J, rho, R):
    mu = np.exp(2j * np.pi * np.arange(R) / R)
    level = {(): J}; Em2 = []; prod = []
    for i, x in enumerate(X):
        new = {}; s = 0; pr = np.zeros(Ch.shape[0], complex)
        for W, Ji in level.items():
            m = Ch[x] @ Ji; s += abs(m) ** 2; pr += m * (Ch.conj() @ Ji)
            for k in range(R):
                new[W + (k,)] = Ji * (1 + rho * (np.conj(mu[k]) * (Ch[x] - m)).real)
        Em2.append(s / len(level)); prod.append(pr / len(level)); level = new
    return mu, level, np.array(Em2), prod

wA = wB = wC = -9; mn = 9; wm = 0; nq = 0; tight = 0
for trial in range(600):
    mods = [(5,), (7,), (8,), (12,), (2, 2, 2), (2, 2, 2, 2), (3, 3), (4, 4), (2, 6), (16,), (3, 9), (31,)][rng.integers(12)]
    els, Ch = chars(mods); N = len(els)
    kind = rng.integers(4)
    if kind == 0:  J = rng.dirichlet(np.full(N, .3))
    elif kind == 1: J = rng.dirichlet(np.full(N, 5.))
    elif kind == 2:
        S = rng.choice(N, size=rng.integers(1, N), replace=False); J = np.zeros(N); J[S] = 1 / len(S)
    else:
        f = np.abs(Ch[rng.choice(N, size=rng.integers(1, 5), replace=False)].sum(axis=0)) ** 2; J = f / f.sum()
    n = int(rng.integers(1, 5)); X = list(rng.choice(N, size=n, replace=False)); R = int(rng.integers(3, 6))
    rho = [1 / 8, 1 / 4, 1 / 2, .01][rng.integers(4)]
    hJ = Ch.conj() @ J
    mu, lev, Em2, prod = kernel(Ch, X, J, rho, R)
    keys = np.array(list(lev.keys())); T = np.array([lev[tuple(k)] for k in keys]); hT = T @ Ch.conj().T
    mn = min(mn, T.min()); wm = max(wm, np.abs(T.sum(axis=1) - 1).max(), np.abs(T.mean(axis=0) - J).max())
    for i, x in enumerate(X):
        a = (mu[keys[:, i]][:, None] * hT).mean(axis=0)
        sub = np.array([els.index(tuple((np.array(els[b]) - np.array(els[x])) % np.array(mods))) for b in range(N)])
        wA = max(wA, np.abs(a - rho / 2 * (hJ[sub] - prod[i])).max())
    D = DJ(Ch, X, J)
    wB = max(wB, Em2.sum() / 8 - D - n * rho ** 2 / 2)
    if D > 1e-9: tight = max(tight, (Em2.sum() / 8 - n * rho ** 2 / 2) / D)
    ns = itertools.product((-1, 0, 1), repeat=n)
    qi = all(any(np.array(sum((c * np.array(els[x]) for c, x in zip(v, X)), np.zeros(len(mods), int))) % np.array(mods)) for v in ns if any(v))
    if qi:
        nq += 1; mu, lev, E8, _ = kernel(Ch, X, J, 1 / 8, R)
        wC = max(wC, E8.sum() - 32 / 5 * math.log(J.max() * N))
print('min T_W', mn, ' mass/mean err', wm, ' (A) err', wA)
print('(B) max(lhs-rhs) must be <=0:', wB, ' largest ratio (lhs - n rho^2/2)/D', tight)
print('(C) quasi-independent cases', nq, ' max(lhs-rhs) must be <=0:', wC)
