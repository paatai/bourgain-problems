"""Referee check D: a numerical test of the statement of Theorem 2, formula (1.3).

Small boxes, moderate eps, a potential without resonances. We compute a quasi-periodic solution
    u(t) = sum_k uhat(k) e^{i k.(theta+t omega)},  sum_j k_j = -1  (gauge invariance),
of  i u' = H u + lam |u|^{2p} u  by a fixed-point iteration for the lattice equations
    (H + k.omega) uhat(k) + lam (|u|^{2p}u)^(k) = 0,       <phi_j, uhat(-e_j)> = rho_j^{1/2},
where phi_j are the eigenfunctions of H near j in S.  Then we compare with (1.3):
    r1 = max_j |omega_j-E_j| / |rho|^{1/3},
    r2 = max_x sup_theta |U(theta)_x - sum_j rho_j^{1/2} e^{-i theta_j} phi_j(x)| / (|rho|^{5/6} e^{-dist(x,S)/2}).
Both must be <= 1 for small rho and should tend to 0 with rho.  An independent test integrates the ODE (DOP853) and
compares with U(theta+t omega).  The fixed-point iteration has no Newton step, so |rho| must be small.
"""
import itertools
import sys
import numpy as np
from scipy.integrate import solve_ivp


def box(d, R):
    return [x for x in itertools.product(range(-R, R+1), repeat=d) if sum(map(abs, x)) <= R]


def dist(x, y):
    return sum(abs(a-b) for a, b in zip(x, y))


def run(d, R, S, eps, lam, p, rho, seed, K, odecheck=False):
    rng = np.random.default_rng(seed)
    sites = box(d, R)
    n, b = len(sites), len(S)
    V = rng.uniform(-1, 1, n)
    for c, j in enumerate(S):
        V[sites.index(j)] = 1.3+0.37*c+0.05*np.sqrt(2+c)
    H = np.diag(V)
    for a, x in enumerate(sites):
        for e, y in enumerate(sites):
            if dist(x, y) == 1:
                H[a, e] = eps
    w, U = np.linalg.eigh(H)
    phi, E = [], []
    for j in S:
        m = int(np.argmax(np.abs(U[sites.index(j), :])))
        v = U[:, m]*np.sign(U[sites.index(j), m])
        phi.append(v)
        E.append(w[m])
    phi, E = np.array(phi), np.array(E)
    # theta grid; by gauge invariance u(theta)=e^{-i theta_1} g(theta_j-theta_1, j>1); keep all b-1 relative angles
    N = 2*K+2
    M = b-1
    shape = (N,)*M
    freqs = [np.fft.fftfreq(N, 1.0/N)]*M
    grids = np.meshgrid(*freqs, indexing='ij') if M else []
    # mode k=(k_1,...,k_b) with k_j = relative frequency (j>=2), k_1 = -1 - sum
    sq = np.sqrt(np.array(rho))

    def comb(om):
        s = -om[0]*np.ones(shape)
        for q in range(M):
            s = s+grids[q]*(om[q+1]-om[0])
        return s                                        # k.omega

    def nonlin(uh):
        u = np.fft.ifftn(uh, axes=tuple(range(1, M+1)))*N**M if M else uh
        f = lam*np.abs(u)**(2*p)*u
        return (np.fft.fftn(f, axes=tuple(range(1, M+1)))/N**M if M else f), u

    uh = np.zeros((n,)+shape, dtype=complex)
    idx = []
    for c in range(b):
        k = [0]*M
        if c > 0:
            k[c-1] = -1                                  # e^{-i theta_c} = e^{-i theta_1} e^{-i(theta_c-theta_1)}
        idx.append(tuple(k))
        uh[(slice(None),)+tuple(k)] += sq[c]*phi[c]
    om = E.copy()
    for it in range(400):
        f, _ = nonlin(uh)
        new_om = np.array([E[c]+np.real(np.vdot(phi[c], f[(slice(None),)+idx[c]]))/sq[c] for c in range(b)])
        ko = comb(new_om)
        # solve (H + k.omega) uh = -f in the eigenbasis of H
        fe = np.tensordot(U.T, f, axes=(1, 0))
        den = w.reshape((n,)+(1,)*M)+ko[None]
        ue = np.zeros_like(fe)
        mask = np.ones_like(fe, dtype=bool)
        for c in range(b):
            m = int(np.argmin(np.abs(w-E[c])))
            mask[(m,)+idx[c]] = False
        ue[mask] = -(fe/den)[mask] if False else (-fe[mask]/np.broadcast_to(den, fe.shape)[mask])
        for c in range(b):
            m = int(np.argmin(np.abs(w-E[c])))
            ue[(m,)+idx[c]] = sq[c]*np.sign(U[sites.index(S[c]), m])
        newuh = np.tensordot(U, ue, axes=(1, 0))
        ch = np.max(np.abs(newuh-uh))+np.max(np.abs(new_om-om))
        uh, om = newuh, new_om
        if ch < 1e-16 or not np.isfinite(ch) or ch > 10:
            break
    if not ch < 1e-13:
        print(f"d={d} n={n} b={b} p={p} lam={lam} eps={eps} |rho|={max(rho):.1e}: the simple iteration does not converge (no Newton step here; no test)")
        return
    f, u = nonlin(uh)
    res = np.tensordot(H, uh, axes=(1, 0))+comb(om)[None]*uh+f
    dmin = np.min(np.abs((w.reshape((n,)+(1,)*M)+comb(om)[None])[mask]))
    lin = np.zeros_like(uh)
    for c in range(b):
        lin[(slice(None),)+idx[c]] += sq[c]*phi[c]
    diff = np.fft.ifftn(uh-lin, axes=tuple(range(1, M+1)))*N**M if M else uh-lin
    sup = np.max(np.abs(diff), axis=tuple(range(1, M+1))) if M else np.abs(diff)
    rm = max(rho)
    ds = np.array([min(dist(x, j) for j in S) for x in sites])
    r1 = np.max(np.abs(om-E))/rm**(1/3)
    r2 = np.max(sup/(rm**(5/6)*np.exp(-ds/2)))
    out = f"d={d} n={n} b={b} p={p} lam={lam} eps={eps} |rho|={rm:.1e} it={it} change={ch:.1e} residual={np.max(np.abs(res)):.1e} min.div={dmin:.1e} r1={r1:.2e} r2={r2:.2e}"
    if odecheck:
        th = rng.uniform(0, 2*np.pi, b)

        def Uval(t):
            a = th+t*om
            s = np.exp(-1j*a[0])
            ph = np.ones(shape, dtype=complex)
            for q in range(M):
                ph = ph*np.exp(1j*grids[q]*(a[q+1]-a[0]))
            return s*np.sum(uh*ph[None], axis=tuple(range(1, M+1)))
        T = 300.0
        sol = solve_ivp(lambda t, y: -1j*(H@y+lam*np.abs(y)**(2*p)*y), (0, T), Uval(0.0), method='DOP853', rtol=1e-12, atol=1e-15)
        err = np.max(np.abs(sol.y[:, -1]-Uval(T)))
        linerr = np.max(np.abs(sol.y[:, -1]-sum(sq[c]*np.exp(-1j*(th[c]+T*E[c]))*phi[c] for c in range(b))))
        out += f" ODE: |u(T)-U(theta+T om)|={err:.1e} (linear solution: {linerr:.1e}), T={T:.0f}"
    print(out)
    sys.stdout.flush()


for d, R, S in ((1, 5, [(0,), (1,)]), (1, 6, [(0,), (1,), (3,)]), (2, 3, [(0, 0), (1, 0)]), (2, 3, [(0, 0), (1, 0), (0, 1)])):
    for p in (1, 2):
        for lam in (1.0, -1.0):
            for r in ((1e-2, 1e-3, 1e-4) if len(S) == 2 else (1e-3, 1e-4, 1e-5)):
                # ratios of the amplitudes: one mode is much smaller than the others
                rho = [r, r*0.013, r*0.4][:len(S)]
                run(d, R, S, 0.02, lam, p, rho, seed=3, K=7, odecheck=(r == (1e-2 if len(S) == 2 else 1e-3) and lam == 1.0))
