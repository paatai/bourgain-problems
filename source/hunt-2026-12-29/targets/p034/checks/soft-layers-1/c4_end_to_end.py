"""(1) Theorem 3 end to end: R arbitrary finite subset of the dual (its last property does not use what R is, only the maximality
    of X among the subsets of R with D_J(X)<=eta|X|); brute force over all subsets of R.
(2) Theorem 1, Steps 1-4 under its real hypothesis D_J(X)<=tau^2|X|/256: letters with eps_x<=tau/(8 sqrt2) are at least |X|/2,
    and |c_0 I|>=tau/4 on x+cl_tau(J).
(3) 'Norm', second derivation: lambda*sup_g sum|S^u_x(g)| <= D(J||dg)+log int exp(lambda Sigma)  for every lambda>0,
    and the constants 20 sqrt(2e)<47, sqrt(512)=16 sqrt 2, (sqrt2-1/2)/pi>1/4, k''(t)=(4/3)(log t+1/t-1)."""
import itertools, math, numpy as np
from c1_lib import chars, P_matrix, D_of, coupling, idx, mu4, hat
rng = np.random.default_rng(11)

# ---------- (1)
bad = 0; minratio = 9; ncase = 0; nonempty = 0
for trial in range(120):
    mods = [(7,), (9,), (11,), (2, 2, 2), (3, 3), (12,), (2, 6), (16,)][rng.integers(8)]
    els, Ch = chars(mods); N = len(els)
    k = rng.integers(3)
    if k == 0: J = rng.dirichlet(np.full(N, 3.))
    elif k == 1: J = rng.dirichlet(np.full(N, .4))
    else:
        f = np.abs(Ch[rng.choice(N, size=rng.integers(1, 4), replace=False)].sum(axis=0)) ** 2; J = .5 * f / f.sum() + .5 / N
    R = list(rng.choice(N, size=min(N, 6), replace=False))
    eta = [1 / 256, .01, .03, .1][rng.integers(4)]
    best = ()
    for r in range(len(R), 0, -1):
        if best: break
        if r > 5: continue                       # 4^6 letters: skip only if some set of size 6 qualifies (checked below)
        for X in itertools.combinations(R, r):
            W, P = P_matrix(Ch, X)
            if D_of(J @ P) <= eta * r: best = X; break
    if len(best) == 5:                           # check size 6 as well
        W, P = P_matrix(Ch, R)
        if D_of(J @ P) <= eta * 6: best = tuple(R)
    W, P = P_matrix(Ch, best); phi = J @ P; u = 1 / len(W); hJp = np.zeros(N)
    for w in range(len(W)):
        if phi[w] > 0: hJp += u * phi[w] * np.abs(hat(Ch, P[:, w] * J / phi[w])) ** 2
    ncase += 1; nonempty += bool(best)
    for chi in R:
        need = .25 if chi in best else 2 * eta
        minratio = min(minratio, hJp[chi] / need)
        if hJp[chi] < need - 1e-12: bad += 1
print('(1) cases', ncase, 'with X nonempty', nonempty, 'violations', bad, 'min J\'^(chi)/bound', minratio)

# ---------- (2)
c0 = 2 * math.sqrt(2) / math.pi; hits = 0; worst = 9; bad = 0; relhits = 0
for trial in range(4000):
    mods = [(16,), (31,), (2, 2, 2, 2), (4, 4), (3, 9), (8, 3)][rng.integers(6)]
    els, Ch = chars(mods); N = len(els)
    # density = 1 + a few coefficients of size about tau (complex), so that cl_tau(J) is not trivial
    dens = np.ones(N)
    for c in rng.choice(np.arange(1, N), size=rng.integers(1, 4), replace=False):
        dens = dens + rng.uniform(.3, .9) * (np.exp(2j * np.pi * rng.random()) * Ch[c]).real
    if dens.min() < 0: continue
    J = dens / dens.sum(); hJ = hat(Ch, J)
    n = int(rng.integers(1, 4)); X = list(rng.choice(np.arange(1, N), size=n, replace=False))
    W, P = P_matrix(Ch, X); phi = J @ P; D = D_of(phi)
    nz = np.abs(hJ) > 1e-9
    tau = float(rng.choice(np.abs(hJ[nz])));
    if D > tau ** 2 * n / 256: continue
    hits += 1; relhits += D > 1e-12
    gam = coupling(phi, n); M = len(W); u = 1 / M
    eps = np.zeros(n); T = np.zeros((M, N))
    for (w, w2), m in gam.items():
        for i in range(n): eps[i] += m * (w[i] != w2[i])
        k = idx(w)
        if phi[k] > 0: T[idx(w2)] += m / (u * phi[k]) * P[:, k] * J
    hT = T @ Ch.conj().T
    good = [i for i in range(n) if eps[i] <= tau / (8 * math.sqrt(2))]
    if len(good) < n / 2: bad += 1
    for i in good:
        I = u * (mu4[W[:, i]] @ hT)
        for h in range(N):
            if abs(hJ[h]) >= tau - 1e-12:
                b = els.index(tuple((np.array(els[h]) + np.array(els[X[i]])) % np.array(mods)))
                worst = min(worst, c0 * abs(I[b]) / tau)
print('(2) cases', hits, 'with D>0', relhits, 'bad', bad, ' min |a|/tau =', worst, ' claimed >= ', (math.sqrt(2) - .5) / math.pi)

# ---------- (3)
mx = -9
for trial in range(300):
    N = int(rng.integers(11, 40)); g = np.arange(N); Ch = np.exp(2j * np.pi * np.outer(g, g) / N)
    J = rng.dirichlet(np.full(N, [.2, 1, 5][rng.integers(3)])); hJ = Ch.conj() @ J
    nX = int(rng.integers(1, 4)); d = int(rng.integers(1, 1 + (N - 1) // nX)); A = rng.permutation(np.arange(N))[:nX * d].reshape(nX, d)
    z = rng.integers(0, N, nX); Su = np.zeros(N); Sg = np.zeros(N)
    for x in range(nX):
        e = np.exp(2j * np.pi * rng.random(d)); ub = rng.random(d)
        Su += np.abs((ub * e) @ Ch[A[x]]) / math.sqrt(d)
        Sg += np.abs((ub * e / hJ[(A[x] - z[x]) % N]) @ Ch[(A[x] - z[x]) % N]) / math.sqrt(d)
    DJ = np.sum(J[J > 0] * np.log(J[J > 0] * N)); lam = 10 ** rng.uniform(-2, .5)
    e = lam * Sg; mm = e.max(); lme = mm + math.log(np.mean(np.exp(e - mm)))
    mx = max(mx, lam * Su.max() - DJ - lme)
print('(3) max(lhs-rhs) must be <=0:', mx)
print('constants:', 20 * math.sqrt(2 * math.e), math.sqrt(512) / (16 * math.sqrt(2)), (math.sqrt(2) - .5) / math.pi, 48 * math.e / 256)
t = np.linspace(1e-6, 60, 2000001); h = t * np.log(t) - t + 1
print('min k(t) on a grid:', ((4 / 3 + 2 * t / 3) * h - (t - 1) ** 2).min(), ' k(0)=', 4 / 3 - 1)
