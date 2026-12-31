"""Lemma 1, Lemma 3 (sequential coupling, exact), Theorem 1 steps 1-4 ((3.1),(3.2),(3.3), masses), Theorem 3.
Finite groups G = Z_N1 x Z_N2 ..., J random (complex transforms, not symmetric), X arbitrary (with relations).
Everything is computed exactly up to double precision; the test looks for violations of the inequalities / identities."""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(20261231)
mu4 = np.array([1, 1j, -1, -1j])

def group(mods):
    els = list(itertools.product(*[range(m) for m in mods]))
    return els

def chars(mods):
    els = group(mods)
    n = len(els)
    A = np.array(els, float) / np.array(mods, float)
    B = np.array(els, float)
    return els, np.exp(2j * np.pi * (B @ A.T))      # row = character, column = point g

def hat(Ch, nu):          # nu = masses on G ; hat nu(chi)=int bar chi d nu
    return Ch.conj() @ nu

def P_matrix(Ch, X):      # P[g, w], w enumerated in itertools.product order
    n = len(X); G = Ch.shape[1]
    W = list(itertools.product(range(4), repeat=n))
    P = np.ones((G, len(W)))
    for k, w in enumerate(W):
        for i, x in enumerate(X):
            P[:, k] *= 1 + (np.conj(mu4[w[i]]) * Ch[x]).real
    return np.array(W, int).reshape(len(W), n), P

def D_of(phi):
    p = phi[phi > 1e-300]
    return float(np.sum(p * np.log(p)) / len(phi))

def coupling(phi, n):
    """Marton's sequential coupling: returns gamma[w,W] with marginals phi*u and u."""
    M = 4 ** n
    u = 1.0 / M
    law = (phi * u).reshape((4,) * n) if n else np.array([1.0])
    # marginals of prefixes
    pref = [None] * (n + 1)
    pref[n] = law
    for i in range(n - 1, -1, -1):
        pref[i] = pref[i + 1].sum(axis=i)
    gam = {((), ()): 1.0}
    for i in range(n):
        new = {}
        for (w, W), m in gam.items():
            if m <= 0: continue
            base = pref[i][w] if i else pref[0]
            if base <= 0: continue
            pi = np.array([pref[i + 1][w + (z,)] for z in range(4)]) / base
            q = np.full(4, .25)
            mn = np.minimum(pi, q); a = np.maximum(pi - q, 0); b = np.maximum(q - pi, 0); t = a.sum()
            for s in range(4):
                if mn[s] > 0:
                    k = (w + (s,), W + (s,)); new[k] = new.get(k, 0) + m * mn[s]
            if t > 1e-15:
                for s in range(4):
                    for s2 in range(4):
                        v = a[s] * b[s2] / t
                        if v > 0:
                            k = (w + (s,), W + (s2,)); new[k] = new.get(k, 0) + m * v
        gam = new
    return gam

def idx(w):
    r = 0
    for z in w: r = 4 * r + z
    return r

worst = dict(b=-9, c=-9, m=-9, id32=0, in33=-9, mass=0, t3a=-9, t3b=-9, t3x=-9, size=-9, d=-9, infl=9)
count = 0; nq = 0
for trial in range(400):
    mods = [(5,), (7,), (8,), (12,), (2, 2, 2), (2, 2, 2, 2), (3, 3), (4, 4), (2, 6), (16,), (3, 9)][rng.integers(11)]
    els, Ch = chars(mods); N = len(els)
    kind = rng.integers(4)
    if kind == 0:  J = rng.dirichlet(np.full(N, .3))
    elif kind == 1: J = rng.dirichlet(np.full(N, 5.))
    elif kind == 2:
        S = rng.choice(N, size=rng.integers(1, N), replace=False); J = np.zeros(N); J[S] = 1 / len(S)
    else:
        f = np.abs(Ch[rng.choice(N, size=rng.integers(1, 5), replace=False)].sum(axis=0)) ** 2; J = f / f.sum()
    normJ = J.max() * N
    n = int(rng.integers(1, 5)); n = min(n, N)
    X = list(rng.choice(N, size=n, replace=False))
    if rng.random() < .3 and 0 not in X: X[0] = 0
    hJ = hat(Ch, J)
    W, P = P_matrix(Ch, X); M = len(W); u = 1 / M
    phi = J @ P
    D = D_of(phi)
    # addition in the dual
    def add(vec):
        s = np.zeros(len(mods), int)
        for c, x in zip(vec, X): s += c * np.array(els[x])
        return els.index(tuple(s % np.array(mods)))
    ns = list(itertools.product((-1, 0, 1), repeat=n))
    sm = sum(4.0 ** (-sum(map(abs, v))) * abs(hJ[add(v)]) ** 2 for v in ns)
    worst['b'] = max(worst['b'], D - math.log(sm))                                  # Lemma 1 b
    # (1.1)
    ph2 = np.array([sum(2.0 ** (-sum(map(abs, v))) * np.prod(mu4[w] ** (-np.array(v))) * np.conj(hJ[add(v)]) for v in ns) for w in W])
    assert np.max(np.abs(ph2 - phi)) < 1e-9
    # Lemma 1 c
    if n > 1:
        W0, P0 = P_matrix(Ch, X[:-1]); worst['c'] = max(worst['c'], D_of(J @ P0) - D)
    qi = all(add(v) != 0 for v in ns if any(v))
    if qi:
        nq += 1; worst['d'] = max(worst['d'], D - math.log(normJ))                 # Lemma 1 d
    gam = coupling(phi, n)
    m1 = np.zeros(M); m2 = np.zeros(M); eps = np.zeros(n)
    for (w, w2), m in gam.items():
        m1[idx(w)] += m; m2[idx(w2)] += m
        for i in range(n):
            if w[i] != w2[i]: eps[i] += m
    worst['mass'] = max(worst['mass'], np.abs(m1 - phi * u).max(), np.abs(m2 - u).max())
    worst['m'] = max(worst['m'], eps.sum() - math.sqrt(n / 2 * max(D, 0)))                 # Lemma 3
    T = np.zeros((M, N))
    for (w, w2), m in gam.items():
        k = idx(w)
        if phi[k] > 0: T[idx(w2)] += m / (u * phi[k]) * P[:, k] * J
    worst['mass'] = max(worst['mass'], np.abs(T.sum(axis=1) - 1).max())
    hT = T @ Ch.conj().T                                                          # hT[W,b]
    for i, x in enumerate(X):
        I = u * (mu4[W[:, i]] @ hT)
        # (3.2)
        lhs = u * (mu4[W[:, i]] @ ((P * J[:, None]).T @ Ch.conj().T))
        sub = np.array([els.index(tuple((np.array(els[b]) - np.array(els[x])) % np.array(mods))) for b in range(N)])
        worst['id32'] = max(worst['id32'], np.abs(lhs - .5 * hJ[sub]).max())
        worst['in33'] = max(worst['in33'], (np.abs(I - .5 * hJ[sub]) - 2 * eps[i]).max())
    # Theorem 3 construction for this X (without maximality): identities behind it
    hJp = np.zeros(N); Jp = np.zeros(N)
    for k in range(M):
        if phi[k] > 0:
            Tw = P[:, k] * J / phi[k]; h = hat(Ch, Tw); hJp += u * phi[k] * np.abs(h) ** 2
    Jpd = (Ch.T @ hJp).real / 1.0                                                  # density (inverse transform) wrt normalised Haar
    worst['size'] = max(worst['size'], Jpd.max() / (2 ** n * normJ) - 1)
    assert Jpd.min() > -1e-9 and abs(Jpd.mean() - 1) < 1e-9
    worst['t3a'] = max(worst['t3a'], (np.abs(hJ) ** 2 - hJp).max())
    for i, x in enumerate(X): worst['t3x'] = max(worst['t3x'], .25 - hJp[x])
    for chi in range(N):
        if chi in X: continue
        W2, P2 = P_matrix(Ch, X + [chi]); D2 = D_of(J @ P2)
        worst['t3b'] = max(worst['t3b'], (D2 - D) - .5 * hJp[chi])
        if n >= 3 and N > 9 and rng.random() < .7: continue
    count += 1
print('trials', count, 'quasi-independent X in', nq)
print('all entries must be <= ~1e-9 (violations would be positive):')
for k, v in worst.items():
    if k != 'infl': print(k, v)
