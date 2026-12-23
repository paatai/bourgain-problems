"""Audit 5C, test c2: direct test of (9.2) for sites S given in advance (also neighbours), d = 1, eps = 0.02, p = 1, lam = 1.

Newton for the Fourier coefficients of u_x = sum_n a_x(n) e^{-i n.theta}, n_1+..+n_b = 1 (own solver of t5_direct.py, independent
of the KAM scheme).  rho_i^{1/2} := <phi_{j_i}, a(e_i)>; then
   err(x) = sum_n |a_x(n) - sum_i 1_{n = e_i} rho_i^{1/2} phi_{j_i}(x)|   (>= the left side of (9.2) for every theta),
   E1 = max_x e^{dist(x,S)/2} err(x) / |rho|^{5/6},   slope of err and of |omega_i - E_{j_i}| in |rho|.
(9.2) says E1 <= 1 and |omega_i-E_{j_i}| <= |rho|^{1/3} for small rho; perturbation theory predicts the powers 3/2 and 1.
"""
import itertools

import numpy as np
from scipy.integrate import solve_ivp

n0 = 9
xs = np.arange(-n0, n0 + 1)
nx = len(xs)
eps, lam = 0.02, 1.0


def modes(b, Q):
    if b == 1:
        return np.array([[1]]), ()
    m = 2 * Q + 1
    q = np.array(list(itertools.product(*[np.fft.fftfreq(m, 1 / m).astype(int)] * (b - 1)))).reshape(-1, b - 1)
    return np.column_stack((1 - q.sum(1), q)), (m,) * (b - 1)


def grid(a, shape, big, back=False):
    if not shape:
        return a.real.copy() if back else a.astype(complex)
    idx = [np.fft.fftfreq(m, 1 / m).astype(int) % M for m, M in zip(shape, big)]
    ax = tuple(range(1, len(big) + 1))
    if back:
        return (np.fft.fftn(a, axes=ax) / np.prod(big))[np.ix_(range(nx), *idx)].real.reshape(nx, -1)
    A = np.zeros((nx,) + big, complex)
    A[np.ix_(range(nx), *idx)] = a.reshape((nx,) + shape)
    return np.fft.ifftn(A, axes=ax) * np.prod(big)


def solve(H, a, om, n, shape, S, amps):
    big = tuple(2 * m + 1 for m in shape)
    b, nm = len(om), n.shape[0]
    pin = [(j + n0) * nm + int(np.where((n == np.eye(b, dtype=int)[i]).all(1))[0][0]) for i, j in enumerate(S)]
    a.reshape(-1)[pin] = amps
    if shape:
        ix = lambda t: np.ravel_multi_index(tuple(t[..., i] % big[i] for i in range(b - 1)), big)
        id_, is_ = ix(n[:, None, 1:] - n[None, :, 1:]), ix(n[:, None, 1:] + n[None, :, 1:])
    for k in range(40):
        U = grid(a, shape, big)
        R = a * (n @ om)[None, :] - H @ a - grid(lam * np.abs(U) ** 2 * U, shape, big, back=True)
        nr = np.abs(R).max()
        if nr < 1e-17 or (k > 12 and nr < 1e-15):
            break
        J = -np.kron(H, np.eye(nm))
        for x in range(nx):
            if shape:
                c1 = (np.fft.fftn(2 * lam * np.abs(U[x]) ** 2) / np.prod(big)).real.reshape(-1)[id_]
                c2 = (np.fft.fftn(lam * U[x] ** 2) / np.prod(big)).real.reshape(-1)[is_]
            else:
                c1, c2 = np.array([[2 * lam * abs(U[x, 0]) ** 2]]), np.array([[lam * abs(U[x, 0]) ** 2]])
            J[x * nm:(x + 1) * nm, x * nm:(x + 1) * nm] += np.diag(n @ om) - c1 - c2
        for i in range(b):
            J[:, pin[i]] = (a * n[:, i][None, :]).reshape(-1)
        dl = np.linalg.solve(J, -R.reshape(-1))
        for i in range(b):
            om[i] += dl[pin[i]]
            dl[pin[i]] = 0
        a = a + dl.reshape(nx, nm)
    return a, om, nr


def run(seed, S, ratio, Q, scales, integrate=False):
    rng = np.random.default_rng(seed)
    b = len(S)
    while True:                                              # S consists of good sites: gaps to the two next neighbours
        V = rng.uniform(-1, 1, nx)
        gap = min(abs(V[j + n0] - V[j + n0 + s]) for j in S for s in (-2, -1, 1, 2))
        if gap > 0.12:
            break
    H = np.diag(V) + eps * (np.eye(nx, k=1) + np.eye(nx, k=-1))
    w, Q_ = np.linalg.eigh(H)
    phi = np.zeros((nx, b)); E = np.zeros(b)
    for i, j in enumerate(S):
        k = np.argmax(np.abs(Q_[j + n0]))
        phi[:, i] = Q_[:, k] * np.sign(Q_[j + n0, k]); E[i] = w[k]
    n, shape = modes(b, Q)
    ds = np.min(np.abs(xs[:, None] - np.array(S)[None, :]), axis=1)
    rows = []
    a, om = np.zeros((nx, n.shape[0])), E.copy()
    for t in scales:
        amps = t * np.array(ratio)
        a0 = np.zeros((nx, n.shape[0])); ei = []
        for i in range(b):
            c = int(np.where((n == np.eye(b, dtype=int)[i]).all(1))[0][0]); ei.append(c)
        for i in range(b):
            a0[:, ei[i]] = amps[i] * phi[:, i] / phi[S[i] + n0, i]
        a, om, nr = solve(H, a0, E.copy(), n, shape, S, amps)
        sq = np.array([phi[:, i] @ a[:, ei[i]] for i in range(b)])
        lin = np.zeros_like(a)
        for i in range(b):
            lin[:, ei[i]] = sq[i] * phi[:, i]
        err = np.abs(a - lin).sum(1)
        rho = sq.max() ** 2
        rows.append((rho, (np.exp(ds / 2) * err).max(), np.abs(om - E).max(), nr, om.copy(), a.copy()))
    r = np.array([[q[0], q[1], q[2]] for q in rows])
    sl = lambda c: np.polyfit(np.log(r[:, 0]), np.log(r[:, c]), 1)[0]
    print(f"seed {seed} S={S} ratio {ratio} V_S={np.round([V[j+n0] for j in S],3)} gap {gap:.2f}: residual {max(q[3] for q in rows):.0e}, "
          f"max err/|rho|^(5/6) = {(r[:,1]/r[:,0]**(5/6)).max():.1e}, slope {sl(1):.3f}; max |om-E|/|rho|^(1/3) = {(r[:,2]/r[:,0]**(1/3)).max():.1e}, slope {sl(2):.3f}")
    if integrate:
        rho, _, _, _, om, a = rows[0]
        th = rng.uniform(0, 2 * np.pi, b)
        tor = lambda t: a @ np.exp(-1j * (n @ (th + t * om)))
        ts = np.linspace(0, 1000, 51)
        sol = solve_ivp(lambda t, u: -1j * (H @ u + lam * np.abs(u) ** 2 * u), (0, 1000), tor(0.0).astype(complex), method="DOP853",
                        rtol=1e-12, atol=1e-15, t_eval=ts)
        print(f"    integration to T = 1000: deviation from the torus {max(np.abs(sol.y[:, i]-tor(t)).max() for i, t in enumerate(ts)):.1e} at |rho| = {rho:.3f}")


if __name__ == "__main__":
    sc = [0.2, 0.1, 0.05, 0.025]
    for seed in (1, 2, 3):
        run(seed, (0, 1), (1.0, 1.0), 6, sc, integrate=(seed == 1))
        run(seed, (0, 1), (1.0, 0.03), 6, sc)
        run(seed, (0, 1), (0.03, 1.0), 6, sc)
    for seed in (4, 5):
        run(seed, (0, 1, 3), (1.0, 0.2, 0.5), 3, sc[1:], integrate=(seed == 4))
    run(6, (0,), (1.0,), 0, sc)
