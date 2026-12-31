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

