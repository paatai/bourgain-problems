"""Sanity checks (not part of the proof) for Section 5 of CONSTRUCTOR.md: Lemma 5 and one step of the inductive
construction in 5.5, for a single coordinate n (one tree). Floating point.

A 'tree' here has levels 1..L, eta_l = 1/(4 l).  Level m is the level of the cylinders [s]."""
import numpy as np, math
rng = np.random.default_rng(7)
eta = lambda l: 1/(4*l)

def levels(f, L, m):
    """V_s(f) for |s| = m, f on {0,1}^L (last axis)"""
    v = np.abs(f)
    for l in range(L, m, -1):
        a, b = v[..., 0::2], v[..., 1::2]
        v = (a+b)/2 + eta(l)*np.abs(a-b)/2
    return v
def norm(f, L): return levels(f, L, 0)[..., 0]
def optimal(theta, L):
    """admissible measure Q optimal for theta (as a density on leaves)"""
    vs = [np.abs(theta)]
    for l in range(L, 0, -1):
        a, b = vs[-1][0::2], vs[-1][1::2]
        vs.append((a+b)/2 + eta(l)*np.abs(a-b)/2)
    q = np.ones(1)
    for l in range(1, L+1):
        v = vs[L-l]                      # values at level l
        a, b = v[0::2], v[1::2]
        sg = np.where(a >= b, 1.0, -1.0)
        nq = np.empty(2**l); nq[0::2] = q*(1+sg*eta(l))/2; nq[1::2] = q*(1-sg*eta(l))/2
        q = nq
    return q
def cascade(L, spread):
    v = np.ones(1)
    for l in range(L):
        w = np.empty(2*len(v)); w[0::2] = v*np.exp(spread*rng.normal(size=len(v))); w[1::2] = v*np.exp(spread*rng.normal(size=len(v)))
        v = w
    return v
def eps(m): return math.sqrt(math.pi**2/6 - sum(1/l**2 for l in range(1, m+1)))/4

res = dict(opt=0, lem5=0, small=0, K=0, mean=0, riesz=0, nsmall=0, nbig=0)
for trial in range(1500):
    L = int(rng.integers(5, 12)); m = int(rng.integers(1, L-1))
    e = eps(m); assert 4*e < 1
    beta = 4*e/(1-4*e)
    theta = 1 + cascade(L, rng.choice([0, .3, 1.0])) * rng.choice([0, 1, 10])
    Q = optimal(theta, L)
    cyl = np.arange(2**L) >> (L-m)
    Qs = np.bincount(cyl, Q, 2**m)
    mean = lambda u: np.bincount(cyl, Q*u, 2**m)/Qs
    Vth = levels(theta, L, m)
    res['opt'] = max(res['opt'], np.max(np.abs(mean(theta)-Vth)/Vth))
    # Lemma 5
    kind = rng.integers(0, 3)
    r = [rng.random(2**L), (rng.random(2**L) < rng.random()).astype(float), np.minimum(1, cascade(L, .7)*.3)][kind]
    h = theta*r
    Vh = levels(h, L, m)
    assert np.all(mean(h) <= Vh*(1+1e-12)) and np.all(Vh <= mean(h) + beta*Vth*(1+1e-12))
    res['lem5'] = max(res['lem5'], np.max((Vh-mean(h))/(beta*Vth)))
    # partition F^j: d_j classes; G = refinement by cylinders of level m
    dj = int(rng.integers(1, 5))
    pk = rng.integers(0, 3)
    if pk == 0: F = rng.integers(0, dj, 2**L)
    elif pk == 1: F = np.minimum(dj-1, (cascade(L, .5)*dj/3).astype(int))
    else:   # rare classes (to get small members)
        F = np.where(rng.random(2**L) < .02, rng.integers(0, dj, 2**L), 0)
    G = cyl*dj + F
    mu = np.bincount(G, Q*theta, 2**m*dj)
    small = np.zeros(2**m*dj, bool)
    for c in range(dj):
        ind = theta*(F == c)
        V = levels(ind, L, m); M = mean(ind)
        sm = (V > 2*M) & (M > 0)
        small[np.arange(2**m)*dj+c] = sm
        if sm.any():
            assert np.all(V[sm] <= 2*beta*Vth[sm]*(1+1e-12)); res['small'] = max(res['small'], np.max(V[sm]/(2*beta*Vth[sm])))
        res['nsmall'] += int(sm.sum()); res['nbig'] += int(((M > 0) & ~sm).sum())
    inZ = small[G]
    # operator K
    for _ in range(3):
        u = [rng.normal(size=2**L), cascade(L, 1.2)*rng.choice([-1, 1], 2**L), (rng.random(2**L) < .01)*1.0][rng.integers(0, 3)]
        coef = np.bincount(G, Q*u, 2**m*dj)/np.where(mu > 0, mu, 1)
        Ku = np.where(inZ, 0, coef[G]*theta)
        nu = norm(u, L)
        if nu > 0:
            assert norm(Ku, L) <= 2*nu*(1+1e-12); res['K'] = max(res['K'], norm(Ku, L)/nu)
    # Riesz step: R = c_D theta, 0<=c_D<=2^j; f = (g - E_mu[g|G])/2 off Z
    j = int(rng.integers(0, 4))
    c = rng.random(dj)*2**j; R = c[F]*theta
    tau = rng.choice([.5, .1, .02])
    g = np.trunc((2*rng.random(2**L)-1)/tau)*tau if rng.random() < .5 else rng.choice([-1., 1., 0.], 2**L)
    cond = np.bincount(G, Q*theta*g, 2**m*dj)/np.where(mu > 0, mu, 1)
    f = np.where(inZ, 0, (g-cond[G])/2)
    assert np.all(np.abs(f) <= 1+1e-12)
    res['mean'] = max(res['mean'], np.max(np.abs(np.bincount(G, Q*theta*f, 2**m*dj))/np.where(mu > 0, mu, 1)))
    for sgn in (1, -1):
        gain = levels(R*(1+sgn*f), L, m) - levels(R, L, m)
        bound = 2**(j+1)*dj*beta*Vth
        assert np.all(gain <= bound*(1+1e-12)); res['riesz'] = max(res['riesz'], np.max(gain/bound))
print("1500 random trees, L <= 11, all inequalities hold (floating point)")
print("optimality of Q, max relative error            : %.1e" % res['opt'])
print("Lemma 5, max (V(h)-E_Q h)/(beta_m V(theta))     : %.3f (must be <= 1)" % res['lem5'])
print("small members, max V(theta 1_I)/(2 beta_m V)    : %.3f (must be <= 1); small %d, big %d" % (res['small'], res['nsmall'], res['nbig']))
print("(5.6), max ||K u||/||u||                        : %.3f (must be <= 2)" % res['K'])
print("(5.8), max |E_Q[theta f 1_I]|/mu(I)             : %.1e (must be 0)" % res['mean'])
print("step (b), max gain/(2^(j+1) d_j beta_m V(theta)): %.3f (must be <= 1)" % res['riesz'])
