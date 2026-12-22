"""Referee check E: a numerical illustration of Theorem 1(c),(e) with modes in two rings.

d = 1, sites -12..12, ring 1 = {|x| <= 4}, shell = {5, 6}, ring 2 = {7 <= |x| <= 10}, random V, uniform on [-1,1].
Excited are sites that have no resonant neighbour (|V_j - V_{j+-1}| > 0.3), at most three in each ring; neighbours
are allowed.  The actions of ring 2 are much smaller than those of ring 1.  We compute the invariant torus with a
fixed-point iteration (no Newton step) and check, for every excited site j,
   c_j = Fourier coefficient of U_j at e^{-i theta_j}, divided by rho_j^{1/2}   (Theorem: in [0.9, 1]),
   h   = max_j sup_theta |U_j(theta)/rho_j^{1/2} - c_j e^{-i theta_j}|            (Theorem: <= 0.01),
   |omega_j - V_j| / eps                                                       (Theorem: <= 1).
The point of the test is the outer ring: the tails of the large inner modes must not cover the small outer modes.
A direct integration of the equation checks the solution and the size of |u_j(t)|.
"""
import itertools
import sys
import numpy as np
from scipy.integrate import solve_ivp


def run(seed, eps, lam, p, r1, r2, K):
    rng = np.random.default_rng(seed)
    X = list(range(-12, 13))
    n = len(X)
    V = rng.uniform(-1, 1, n)
    ok = [x for x in X if abs(x) <= 10 and all(abs(V[x+12]-V[x+12+s]) > 0.3 for s in (1, -1))]
    in1 = [x for x in ok if abs(x) <= 4][:3]
    in2 = [x for x in ok if 7 <= abs(x) <= 10][:3]
    S = in1+in2
    b = len(S)
    tau = rng.uniform(1, 2, b)
    rho = np.array([r1 if x in in1 else r2 for x in S])*tau
    H = np.diag(V)+eps*(np.eye(n, k=1)+np.eye(n, k=-1))
    w, Q = np.linalg.eigh(H)
    m = [int(np.argmax(np.abs(Q[x+12, :]))) for x in S]
    if len(set(m)) < b:
        return None
    phi = np.array([Q[:, a]*np.sign(Q[x+12, a]) for a, x in zip(m, S)])
    E = w[m]
    M, N = b-1, 2*K+2
    shape = (N,)*M
    fr = np.fft.fftfreq(N, 1.0/N)
    grids = np.meshgrid(*([fr]*M), indexing='ij')
    sq = np.sqrt(rho)
    ax = tuple(range(1, M+1))
    idx = [tuple(-1 if (c > 0 and q == c-1) else 0 for q in range(M)) for c in range(b)]

    def comb(om):
        s = -om[0]*np.ones(shape)
        for q in range(M):
            s = s+grids[q]*(om[q+1]-om[0])
        return s

    def nonlin(uh):
        u = np.fft.ifftn(uh, axes=ax)*N**M
        return np.fft.fftn(lam*np.abs(u)**(2*p)*u, axes=ax)/N**M, u

    uh = np.zeros((n,)+shape, dtype=complex)
    for c in range(b):
        uh[(slice(None),)+idx[c]] += sq[c]*phi[c]
    om = E.copy()
    mask = np.ones((n,)+shape, dtype=bool)
    for c in range(b):
        mask[(m[c],)+idx[c]] = False
    ch = np.inf
    for it in range(200):
        f, _ = nonlin(uh)
        nom = np.array([E[c]+np.real(np.vdot(phi[c], f[(slice(None),)+idx[c]]))/sq[c] for c in range(b)])
        fe = np.tensordot(Q.T, f, axes=(1, 0))
        den = w.reshape((n,)+(1,)*M)+comb(nom)[None]
        ue = np.where(mask, -fe/np.where(mask, den, 1.0), 0)
        for c in range(b):
            ue[(m[c],)+idx[c]] = sq[c]*np.sign(Q[S[c]+12, m[c]])
        nuh = np.tensordot(Q, ue, axes=(1, 0))
        ch = np.max(np.abs(nuh-uh))+np.max(np.abs(nom-om))
        uh, om = nuh, nom
        if ch < 3e-16 or not np.isfinite(ch) or ch > 10:
            break
    if not ch < 1e-13:
        return f"seed={seed} S={S}: the simple iteration does not converge (small divisor; no test)"
    f, u = nonlin(uh)
    res = np.max(np.abs(np.tensordot(H, uh, axes=(1, 0))+comb(om)[None]*uh+f))
    dmin = np.min(np.abs(den[mask]))
    cs, hs = [], []
    for c, x in enumerate(S):
        coef = uh[(x+12,)+idx[c]].real/sq[c]
        rest = uh[x+12].copy()
        rest[idx[c]] = 0
        cs.append(coef)
        hs.append(np.max(np.abs(np.fft.ifftn(rest)*N**M))/sq[c])
    dv = np.max(np.abs(om-V[[x+12 for x in S]]))/eps
    th = rng.uniform(0, 2*np.pi, b)

    def Uval(t):
        a = th+t*om
        ph = np.ones(shape, dtype=complex)
        for q in range(M):
            ph = ph*np.exp(1j*grids[q]*(a[q+1]-a[0]))
        return np.exp(-1j*a[0])*np.sum(uh*ph[None], axis=ax)
    T = 200.0
    ts = np.linspace(0, T, 401)
    sol = solve_ivp(lambda t, y: -1j*(H@y+lam*np.abs(y)**(2*p)*y), (0, T), Uval(0.0), method='DOP853', rtol=1e-12, atol=1e-16, t_eval=ts)
    err = np.max(np.abs(sol.y[:, -1]-Uval(T)))
    q = np.array([np.abs(sol.y[x+12])/sq[c] for c, x in enumerate(S)])
    k1 = len(in1)
    return (f"seed={seed} lam={lam} p={p} S={S} it={it} residual={res:.1e} min.div={dmin:.1e} c in [{min(cs):.5f},{max(cs):.5f}] "
            f"h(ring1)={max(hs[:k1]):.1e} h(ring2)={max(hs[k1:]):.1e} |om-V|/eps={dv:.1e} "
            f"ODE T={T:.0f}: err={err:.1e}, |u_j|/rho_j^(1/2) in [{q.min():.4f},{q.max():.4f}]")


for lam, p in ((1.0, 1), (-1.0, 1)):
    for seed in range(1, 7):
        # rho << eps, as in the theorem (there rho is smaller than every power of eps)
        r = run(seed, 1e-3, lam, p, 1e-5, 1e-9, 3)
        if r:
            print(r)
            sys.stdout.flush()
