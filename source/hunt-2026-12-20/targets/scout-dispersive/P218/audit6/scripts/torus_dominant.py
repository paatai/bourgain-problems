"""Audit of CONSTRUCTOR6.md: a quasi-periodic solution built on p-dominant modes that are far from theta_p-good
(max psi_s(x)^2 < 0.94), d = 1, 9 sites, hopping 0.2.  Uses the harmonic-balance solver of audit4/scripts/torus_check2.py.
Checked: omega_s-E_s = d_sZ_1(I)+O(delta^{4p}); components outside S O(delta^{2p+1}); agreement with direct integration of
(NLS); the sign (2.2) for Z_1 on the same lattice, over all n, m not in S."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import pathlib
src = pathlib.Path(__file__).resolve().parents[2] / 'audit4/scripts/torus_check2.py'
code = src.read_text().split("\nfor p, eps, tries, deltas, T in")[0]
exec(code)
L = 9
rng = np.random.default_rng(5)


def dominant(U2, p):
    T = U2.T @ U2 ** p
    tau = np.diag(T).copy()
    np.fill_diagonal(T, 0)
    return [int(n) for n in np.where(4 * (p + 1) * T.max(0) <= tau)[0]]


for p, eps, tries, deltas, T in ((1, 0.2, 4000, (0.08, 0.04, 0.02), 400.), (2, 0.2, 4000, (0.3, 0.2, 0.14), 400.)):
    best = None
    ncand = 0
    for _ in range(tries):
        V = rng.uniform(-1, 1, L)
        E, U = np.linalg.eigh(np.diag(V) + eps * (np.eye(L, k=1) + np.eye(L, k=-1)))
        U2 = U ** 2
        D = [n for n in dominant(U2, p) if U2[:, n].max() < 0.94]
        if len(D) < 3:
            continue
        ncand += 1
        S = [int(i) for i in rng.choice(D, 3, replace=False)]
        g = divisor(E, S, p)
        if best is None or g > best[0]:
            best = (g, V, E, U.T, S)
    g, V, E, psi, S = best
    H = np.diag(V) + eps * (np.eye(L, k=1) + np.eye(L, k=-1))
    print(f'p={p}: hopping {eps}, {L} sites, {ncand} of {tries} samples have >= 3 dominant modes with max psi^2 < 0.94; chosen S: centres '
          f'{[int(np.argmax(psi[s]**2)) for s in S]}, max psi_s^2 = {[round(float((psi[s]**2).max()), 3) for s in S]}, first divisors >= {g:.3f}')
    for de in deltas:
        a = de * np.sqrt(np.array([1.0, 1.7, 1.3]))
        om, c, r, ev = torus(H, E, psi, S, a, p)
        pred = np.array([grad_hess(psi, S, a**2, p, j)[0] for j in range(3)])
        err = np.abs(om - E[S] - pred).max()
        off = max(np.abs(c[n]).max() for n in range(L) if n not in S)
        print(f'   delta={de}: omega-E = {om - E[S]}, dZ_1 = {pred}, difference {err:.2e} = {err / de**(4 * p):.2e} delta^{4 * p};'
              f' modes outside S {off:.1e} = {off / de**(2 * p + 1):.3f} delta^{2 * p + 1}; residual {r:.1e}')
        if de == deltas[0]:
            f = lambda t, u: -1j * (H @ u + lam * np.abs(u)**(2 * p) * u)
            sol = solve_ivp(f, (0, T), ev(0.).astype(complex), method='DOP853', rtol=1e-12, atol=1e-14, t_eval=[T / 2, T])
            print('      direct integration (NLS): max difference at t =', sol.t, 'is', [f'{np.abs(sol.y[:, i] - ev(t)).max():.1e}' for i, t in enumerate(sol.t)])
    lo = 9.
    for _ in range(10):
        y = list(rng.uniform(1, 2, 3))
        for j in range(3):
            tau = (psi[S[j]] ** (2 * p + 2)).sum()
            hs = {n: grad_hess(psi, (list(S) if n in S else list(S) + [n]), y + ([] if n in S else [0.]), p, j)[1]
                  [(list(S) if n in S else list(S) + [n]).index(n)] for n in range(L)}
            val = hs[S[j]] - sum(abs(hs[s]) for s in S if s != S[j]) - 2 * max(hs[n] for n in range(L) if n not in S)
            val0 = hs[S[j]] - 2 * max(hs[n] for n in range(L) if n not in S)
            lo = min(lo, val0 / (p * lam * tau))
    print(f'   (2.2), Z_1, eta = 1, S\' = one or more modes, terms n, m not in S only: minimum/(p lam tau_j) = {lo:.3f}  '
          f'(the terms s in S need the distance |x_s-x_j| large, which 9 sites do not have)')
