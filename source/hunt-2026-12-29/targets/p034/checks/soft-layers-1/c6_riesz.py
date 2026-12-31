"""Riesz products and Fejer-type J, X made of the letters of J and of short words over them (many relations, X inside cl_tau(J)),
exponent 2 included.  Checks: (3.3); Lemma 1 (b),(d); D_J(X) >= (1/8) sum |J^(x)|^2 ; the claim (1/8) sum E|m_i|^2 <= D_J+n rho^2/2
for the centred kernel; J'^ >= |J^|^2 ; x with 0 in x+cl_tau(J) has eps_x >= |J^(x)|/4."""
import itertools, math, numpy as np
from c1_lib import chars, P_matrix, D_of, coupling, idx, mu4, hat
from c3_lib import kernel
rng = np.random.default_rng(99)
w33 = wb = wl = wc = wp = wz = wd = -9; cnt = 0; qn = 0; rel = 0
for trial in range(260):
    mods = [(31,), (2, 2, 2, 2), (3, 3, 3), (2, 2, 2, 2, 2), (5, 5), (4, 4), (32,)][rng.integers(7)]
    els, Ch = chars(mods); N = len(els); M = np.array(mods)
    k = int(rng.integers(1, 4)); Y = rng.choice(np.arange(1, N), size=k, replace=False)
    if rng.random() < .7:
        dens = np.ones(N)
        for y in Y: dens = dens * (1 + rng.uniform(.2, 1) * (np.exp(2j * np.pi * rng.random()) * Ch[y]).real)
    else: dens = np.abs(1 + Ch[Y].sum(axis=0)) ** 2
    J = dens / dens.sum(); hJ = hat(Ch, J)
    pool = {els.index(tuple(sum(c * np.array(els[y]) for c, y in zip(v, Y)) % M)) for v in itertools.product((-1, 0, 1), repeat=k)}
    pool |= {int(v) for v in rng.integers(0, N, 2)}; pool = np.array(sorted(pool))
    n = min(int(rng.integers(1, 5)), len(pool)); X = [int(v) for v in rng.choice(pool, size=n, replace=False)]
    W, P = P_matrix(Ch, X); phi = J @ P; D = D_of(phi); u = 1 / len(W)
    add = lambda v: els.index(tuple(sum(c * np.array(els[x]) for c, x in zip(v, X)) % M))
    ns = list(itertools.product((-1, 0, 1), repeat=n))
    wb = max(wb, D - math.log(sum(4.0 ** (-sum(map(abs, v))) * abs(hJ[add(v)]) ** 2 for v in ns)))
    qi = all(add(v) != 0 for v in ns if any(v)); qn += qi; rel += not qi
    if qi: wd = max(wd, D - math.log(J.max() * N))
    wl = max(wl, sum(abs(hJ[x]) ** 2 for x in X) / 8 - D)
    gam = coupling(phi, n); eps = np.zeros(n); T = np.zeros((len(W), N))
    for (a, b), m in gam.items():
        for i in range(n): eps[i] += m * (a[i] != b[i])
        kk = idx(a)
        if phi[kk] > 0: T[idx(b)] += m / (u * phi[kk]) * P[:, kk] * J
    hT = T @ Ch.conj().T
    for i, x in enumerate(X):
        I = u * (mu4[W[:, i]] @ hT)
        sub = np.array([els.index(tuple((np.array(els[b]) - np.array(els[x])) % M)) for b in range(N)])
        w33 = max(w33, (np.abs(I - .5 * hJ[sub]) - 2 * eps[i]).max()); wz = max(wz, abs(hJ[x]) / 4 - eps[i])
    rho = float(rng.choice([1 / 16, 1 / 8, 1 / 4])); Em2 = kernel(Ch, X, J, rho, 4)[2]
    wc = max(wc, Em2.sum() / 8 - D - n * rho ** 2 / 2)
    hJp = sum(u * phi[w] * np.abs(hat(Ch, P[:, w] * J / phi[w])) ** 2 for w in range(len(W)) if phi[w] > 1e-14)
    wp = max(wp, (np.abs(hJ) ** 2 - hJp).max()); cnt += 1
print('cases', cnt, 'quasi-independent', qn, 'with relations', rel)
for k, v in dict(L1b=wb, L1d=wd, lower=wl, eq33=w33, eps_absorbed=wz, claimB=wc, thm3=wp).items(): print(k, v, '(must be <= rounding)')
