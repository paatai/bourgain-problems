"""Audit test 4: Section 5 of CONSTRUCTOR.md for one coordinate n (one tree), own code.

eps_m(L)^2 = sum_{m<l<=L} eta_l^2 (finite tail, sharper than the text), beta = 4 eps/(1-4 eps).

 A. exact fractions, L <= 7: Lemma 5; small members; (5.8) ||K u|| <= 2||u||; the factorisation K = Gamma A and the bound of
    Gamma; (5.10); step (b) for both signs; step (c) as a pointwise/norm estimate.  Optimal measures Q with ADVERSARIAL tie
    breaking, theta with ties, partitions with singletons.
 B. floats, L = 12: thin sets that maximise V_s(theta 1_I)/E_Q[theta 1_I | s] (many small members), local search for the worst
    gain in step (b).
 C. Lemma 6, the downward induction: explicit h^{k_j} with V_s(h^{k_j}) >= 3/4 H(s) on |s| = m_j, disjoint supports, exact.
 D. A whole run of 5.5-5.6 on one tree with L = 12: ||R^J|| <= ||theta|| + sum of the allowed increments, E[e_j R] = f^j theta.
"""
import numpy as np, math, random, itertools
from fractions import Fraction as F
eta = lambda l: F(1, 4*l)
def lev(f, L, m):
    v = [abs(x) for x in f]
    for l in range(L, m, -1):
        h = eta(l); v = [(v[2*i]+v[2*i+1])/2 + h*abs(v[2*i]-v[2*i+1])/2 for i in range(len(v)//2)]
    return v
def nrm(f, L): return lev(f, L, 0)[0]
def eps(m, L): return math.sqrt(sum(1/l**2 for l in range(m+1, L+1)))/4
def upper(x):                                    # a rational upper bound for a float (for one sided comparisons)
    return F(x)+F(1, 10**12)

def optimal(theta, L, tie):
    """Q optimal for theta; tie(node level, index) = +-1 decides when both children have the same value"""
    vs = [None]*(L+1); vs[L] = [abs(x) for x in theta]
    for l in range(L, 0, -1):
        h = eta(l); w = vs[l]; vs[l-1] = [(w[2*i]+w[2*i+1])/2+h*abs(w[2*i]-w[2*i+1])/2 for i in range(len(w)//2)]
    q = [F(1)]
    for l in range(1, L+1):
        h = eta(l); nq = []
        for i in range(2**(l-1)):
            a, b = vs[l][2*i], vs[l][2*i+1]
            s = 1 if a > b else -1 if a < b else tie(l-1, i)
            nq += [q[i]*(1+s*h)/2, q[i]*(1-s*h)/2]
        q = nq
    return q

random.seed(2026)
stat = dict(lem5=0, small=0, nsmall=0, nbig=0, K=0, Gam=0, b=0, c=0)
for tr in range(700):
    L = random.randint(2, 7); m = random.randint(1, L); n = 2**L; w = L-m
    e = eps(m, L); assert 4*e < 1; beta = upper(4*e/(1-4*e))
    kind = random.random()
    if kind < .35: theta = [F(1)]*n
    elif kind < .7: theta = [F(random.choice([1, 1, 1, 2, 8])) for _ in range(n)]
    else: theta = [1+F(random.randint(0, 40), random.randint(1, 9)) for _ in range(n)]
    tb = random.choice([1, -1, 0]); Q = optimal(theta, L, lambda l, i: tb if tb else random.choice([1, -1]))
    assert sum(Q) == 1
    cyl = lambda s: range(s << w, (s+1) << w)
    Qs = [sum(Q[t] for t in cyl(s)) for s in range(2**m)]
    mean = lambda u: [sum(Q[t]*u[t] for t in cyl(s))/Qs[s] for s in range(2**m)]
    Vth = lev(theta, L, m); assert mean(theta) == Vth
    # Lemma 5
    h = [theta[t]*random.choice([F(0), F(1), F(random.randint(0, 8), 8)]) for t in range(n)]
    Vh, Mh = lev(h, L, m), mean(h)
    for s in range(2**m):
        assert Mh[s] <= Vh[s] <= Mh[s]+beta*Vth[s]
        if beta > F(1, 10**9): stat['lem5'] = max(stat['lem5'], float((Vh[s]-Mh[s])/(beta*Vth[s])))
    # partition F^j with d_j classes, some of them thin
    dj = random.randint(1, 4)
    pr = random.random(); lab = [random.randrange(dj) if random.random() < pr else 0 for _ in range(n)]
    classes = {}
    for t in range(n): classes.setdefault((t >> w, lab[t]), []).append(t)
    mu = {I: sum(Q[t]*theta[t] for t in T) for I, T in classes.items()}
    small = set()
    for (s, D), T in classes.items():
        ind = [F(0)]*n
        for t in T: ind[t] = theta[t]
        v = lev(ind, L, m); assert all(v[r] == 0 for r in range(2**m) if r != s)
        M = mu[(s, D)]/Qs[s]
        if v[s] > 2*M:
            small.add((s, D)); assert v[s] <= 2*beta*Vth[s]
            stat['small'] = max(stat['small'], float(v[s]/(2*beta*Vth[s]))); stat['nsmall'] += 1
        else:
            stat['nbig'] += 1
            g = nrm([z/mu[(s, D)] for z in ind], L); bd = 2*F(8, 3)**m
            assert g <= bd; stat['Gam'] = max(stat['Gam'], float(g/bd))
    inZ = [False]*n
    for I in small:
        for t in classes[I]: inZ[t] = True
    thZ = [theta[t] if inZ[t] else F(0) for t in range(n)]
    assert all(a <= 2*dj*beta*b for a, b in zip(lev(thZ, L, m), Vth))
    def Kop(u):
        out = [F(0)]*n
        for I, T in classes.items():
            if I in small: continue
            c = sum(Q[t]*u[t] for t in T)/mu[I]
            for t in T: out[t] = c*theta[t]
        return out
    for _ in range(2):
        u = [F(random.randint(-5, 5)) if random.random() < .5 else F(0) for _ in range(n)]
        if random.random() < .5: u = [F(0)]*n; u[random.randrange(n)] = F(1)
        nu = nrm(u, L)
        if nu: r = nrm(Kop(u), L)/nu; assert r <= 2; stat['K'] = max(stat['K'], float(r))
    # step j -> j+1
    j = random.randint(0, 3); cD = [F(random.randint(0, 16), 16)*2**j for _ in range(dj)]
    R = [cD[lab[t]]*theta[t] for t in range(n)]
    tau = F(1, random.choice([2, 5, 16]))
    g = [F(random.randint(-32, 32), 32) for _ in range(n)] if random.random() < .5 else [F(random.choice([1, -1])) for _ in range(n)]
    gt = [(abs(x)//tau)*tau*(1 if x > 0 else -1) for x in g]; assert all(abs(a-b) <= tau and abs(b) <= abs(a) for a, b in zip(g, gt))
    assert len(set(gt)) <= 2/tau+1
    f = [F(0)]*n
    for I, T in classes.items():
        if I in small: continue
        c = sum(Q[t]*theta[t]*gt[t] for t in T)/mu[I]
        for t in T: f[t] = (gt[t]-c)/2
        assert sum(Q[t]*theta[t]*f[t] for t in T) == 0
    assert all(abs(x) <= 1 for x in f)
    VR = lev(R, L, m)
    for sg in (1, -1):
        VV = lev([R[t]*(1+sg*f[t]) for t in range(n)], L, m)
        for s in range(2**m):
            bd = 2**(j+1)*dj*beta*Vth[s]; assert VV[s] <= VR[s]+bd
            if beta > F(1, 10**9): stat['b'] = max(stat['b'], float((VV[s]-VR[s])/bd))
    # step (c), with xi = psi = g theta on this coordinate (n not in M_i)
    C = nrm(theta, L); psi = [g[t]*theta[t] for t in range(n)]; Kp = Kop(psi)
    lhs = nrm([2*f[t]*theta[t]-(psi[t]-Kp[t]) for t in range(n)], L)
    rhs = 2*tau*C+nrm(thZ, L)
    assert lhs <= rhs; stat['c'] = max(stat['c'], float(lhs/rhs))
print("A. exact, 700 random trees (L <= 7): all inequalities hold; largest used fraction of each bound:")
print("   ", {k: (v if isinstance(v, int) else round(v, 3)) for k, v in stat.items()})

# B -----------------------------------------------------------------------------------------------------------------
ef = lambda l: 1/(4*l)
def levf(f, L, m):
    v = np.abs(f)
    for l in range(L, m, -1):
        a, b = v[..., 0::2], v[..., 1::2]; v = (a+b)/2+ef(l)*np.abs(a-b)/2
    return v
L = 12; n = 2**L
rng = np.random.default_rng(1)
tot = [0, 0]; worst = 0; wK = 0; wb = 0
for m in (1, 2, 3, 4):
    e = eps(m, L); beta = 4*e/(1-4*e); w = L-m; cyl = np.arange(n) >> w
    for rep in range(12):
        # theta = 1 (all ties) with Q tilted always to the child 0, or theta slightly tilted
        base = np.ones(1)
        for l in range(1, L+1): base = np.stack([base*(1+ef(l))/2, base*(1-ef(l))/2], -1).ravel()
        theta = np.ones(n); Q = base
        Qs = np.bincount(cyl, Q); bits = np.array([bin(t & (2**w-1)).count("1") for t in range(n)])
        # classes: thin sets = leaves with many 1's below level m
        thr = rng.integers(w//2, w+1); lab = np.where(bits >= thr, 1+(rng.random(n) < .5), 0); dj = 3
        G = cyl*dj+lab; mu = np.bincount(G, Q*theta, 2**m*dj); small = np.zeros(2**m*dj, bool)
        Vth = levf(theta, L, m)
        for D in range(dj):
            v = levf(theta*(lab == D), L, m); M = mu[np.arange(2**m)*dj+D]/Qs
            sm = v > 2*M; small[np.arange(2**m)*dj+D] = sm & (M > 0)
            tot[0] += int((sm & (M > 0)).sum()); tot[1] += int((~sm & (M > 0)).sum())
            if sm.any(): assert np.all(v[sm] <= 2*beta*Vth[sm]*(1+1e-12)); worst = max(worst, (v[sm]/(2*beta*Vth[sm])).max())
        inZ = small[G]
        for _ in range(20):
            p = rng.choice([.001, .01, .1, 1]); u = rng.standard_normal(n)*(rng.random(n) < p)
            if rng.random() < .5: u = np.abs(u)*(lab > 0)
            if not u.any(): continue
            c = np.bincount(G, Q*u, 2**m*dj)/np.where(mu > 0, mu, 1); Ku = np.where(inZ, 0, c[G]*theta)
            r = levf(Ku, L, 0)[0]/levf(u, L, 0)[0]; assert r <= 2+1e-12; wK = max(wK, r)
        # local search for the largest gain of V_root-type quantity in step (b)
        j = 2; cD = rng.random(dj)*4; R = cD[lab]*theta
        def gain(g):
            c = np.bincount(G, Q*theta*g, 2**m*dj)/np.where(mu > 0, mu, 1); f = np.where(inZ, 0, (g-c[G])/2)
            return ((levf(R*(1+f), L, m)-levf(R, L, m))/(2**(j+1)*dj*beta*Vth)).max()
        g = rng.choice([-1., 1.], n); cur = gain(g)
        for it in range(250):
            d = rng.integers(0, w+1); s = rng.integers(0, 2**(m+d)); sl = slice(s << (w-d), (s+1) << (w-d))
            g2 = g.copy(); g2[sl] = rng.choice([-1., 1.]) if rng.random() < .7 else -g2[sl]
            z = gain(g2)
            if z >= cur: g, cur = g2, z
        assert cur <= 1; wb = max(wb, cur)
print("B. L=12, thin sets: %d small and %d big members; V(theta 1_I)/(2 beta V(theta)) <= %.3f; ||K|| seen %.3f (<= 2); step (b), worst gain/bound %.3f"
      % (tot[0], tot[1], worst, wK, wb))

# C -----------------------------------------------------------------------------------------------------------------
random.seed(9); wC = 9
for tr in range(150):
    L = 8; ms = sorted(random.sample(range(1, 8), random.randint(2, 4))); r = len(ms)
    # H on the nodes of level L (then all levels by the recursion)
    Hleaf = [F(random.choice([0, 0, 1, 2, 5, 20])) for _ in range(2**L)]
    if not any(Hleaf): continue
    H = {l: lev(Hleaf, L, l) for l in range(L+1)}
    hs = []
    for j, mj in enumerate(ms):
        # for each node s of level mj choose a sparse nonnegative function below s with V_s = u H(s), u in [3/4, 1]
        h = [F(0)]*2**L
        for s in range(2**mj):
            if H[mj][s] == 0: continue
            block = [F(random.randint(1, 9)) if random.random() < .3 else F(0) for _ in range(2**(L-mj))]
            if not any(block): block[random.randrange(len(block))] = F(1)
            full = [F(0)]*2**L; full[s << (L-mj):(s+1) << (L-mj)] = block
            v = lev(full, L, mj)[s]; u = F(random.choice([3, 4]), 4)
            for i, z in enumerate(block): h[(s << (L-mj))+i] = z*u*H[mj][s]/v
        assert all(lev(h, L, mj)[s] >= F(3, 4)*H[mj][s] for s in range(2**mj)); hs.append(h)
    a = [F(random.randint(0, 9)) for _ in range(r)]
    if not any(a): continue
    x = [sum(a[j]*hs[j][t] for j in range(r)) for t in range(2**L)]
    c1 = .75*math.prod(max(0, 1-4*eps(mj, L)) for mj in ms)
    val = float(nrm(x, L)/(sum(a)*H[0][0])); assert val >= c1-1e-12; wC = min(wC, val/c1)
print("C. Lemma 6, combination of h^{k_1},...,h^{k_r}: smallest (value / bound c_1) = %.3f (must be >= 1), exact evaluation" % wC)

# D -----------------------------------------------------------------------------------------------------------------
L = 12; n = 2**L
theta = 1+np.exp(rng.normal(size=n)); mt = [1, 4, 8]; J = 3
q = np.ones(1); vs = [levf(theta, L, l) for l in range(L+1)]
for l in range(1, L+1):
    a, b = vs[l][0::2], vs[l][1::2]; s = np.where(a >= b, 1., -1.); q = np.stack([q*(1+s*ef(l))/2, q*(1-s*ef(l))/2], -1).ravel()
Q = q; C = levf(theta, L, 0)[0]; assert abs((Q*theta).sum()-C) < 1e-9
lab = np.zeros(n, int); fs = []; bound = C
for j in range(J):
    m = mt[j]; w = L-m; e = eps(m, L); beta = 4*e/(1-4*e); dj = lab.max()+1
    G = (np.arange(n) >> w)*dj+lab; G = np.unique(G, return_inverse=True)[1]
    g = rng.choice([-1., 1.], 2**(m+2))[np.arange(n) >> (w-2)]           # signs that change two levels below m
    mu = np.bincount(G, Q*theta); f = (g-(np.bincount(G, Q*theta*g)/mu)[G])/2
    fs.append(f); bound += 2**(j+1)*dj*beta*C
    lab = np.unique(np.stack([G, g > 0]), axis=1, return_inverse=True)[1].ravel()
mean = np.zeros((J, n)); mxR = 0
for sg in itertools.product((1, -1), repeat=J):
    R = theta.copy()
    for s, f in zip(sg, fs): R = R*(1+s*f)
    assert np.all(R >= 0); mxR = max(mxR, levf(R, L, 0)[0])
    for j in range(J): mean[j] += sg[j]*R/2**J
assert max(np.abs(mean[j]-fs[j]*theta).max() for j in range(J)) < 1e-9
print("D. Riesz products on one tree, L=12, levels m = %s: ||theta|| = %.4f, max ||R|| = %.4f, E[e_j R] = f^j theta ok (allowed bound %.1f)" % (mt, C, mxR, bound))
