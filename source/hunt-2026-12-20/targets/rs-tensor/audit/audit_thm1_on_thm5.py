"""Theorem 1's construction run on the Theorem 5 systems (L = 1, 2), plus a numerical test of Lemma 2.

Written by the auditor.  Double precision; residuals are printed.

Part 1.  psi~ = sqrt2 psi takes values in {-2,0,2}, phi~ = psi / sqrt2 in {-1,0,1},
<phi~_n, psi~_k> = delta_nk, C' = 2.  h_z is the extremal choice of Lemma 2: the average over all
points t maximising |sum z_n psi~_n(t)| of the norming functional at t, rescaled so that the
diagonal is 1.  The coefficient pattern is the critical one, theta = +1 on the f's, -1 on the g's.
Part 2.  Lemma 2 on random systems WITHOUT symmetry: the smallest kappa for which a family (h_z)
with unit diagonal exists (a linear program, |.| replaced by a regular 32-gon) is compared with
the dual value sup_c |sum c_n| / E_z||sum c_n z_n psi_n|| and with the RS constant alpha.
"""
from itertools import product
import numpy as np
from scipy.optimize import linprog

I4 = np.array([1, 1j, -1, -1j])


def thm5_system(L):
    N = 2 ** L - 1
    W = np.array([[(-1) ** bin(n & y).count("1") for y in range(N + 1)] for n in range(1, N + 1)])
    t = np.sqrt(2 * N * np.log(4 * N + 4))
    U = [x for x in product((-1, 1), repeat=N) if np.abs(np.array(x) @ W).max() <= t]
    pts = [(np.array(x), y) for x in U for y in range(N + 1)]
    f = np.array([[(x[n] + W[n, y]) for x, y in pts] for n in range(N)])  # sqrt2 f_n
    g = np.array([[(x[n] - W[n, y]) for x, y in pts] for n in range(N)])  # sqrt2 g_n
    return np.vstack([f, g]).astype(float), len(U) / 2 ** N


def part1(L):
    Psi, p = thm5_system(L)                       # psi~, shape (2N, |T|)
    K, nT = Psi.shape
    N = K // 2
    phi = Psi / 2
    m = np.full(nT, 1 / nT)
    print(f"L={L}: {K} functions on |T|={nT} points, p={p}")
    print("   biorthogonality residual", np.abs((phi * m) @ Psi.T - np.eye(K)).max())
    G = np.array(list(product(range(4), repeat=K)))
    Z = I4[G]
    F = Z @ Psi                                   # (4^K, |T|)
    ab = np.round(np.abs(F) ** 2).astype(int)     # exact Gaussian integers
    top = ab.max(axis=1, keepdims=True)
    M = (ab == top)
    h = np.where(M, np.conj(F) / np.sqrt(np.maximum(ab, 1)), 0) / M.sum(axis=1, keepdims=True) / m
    H = (h * m) @ Psi.T
    beta = Z.T @ H / len(G)
    d = np.diag(beta).real
    print("   diagonal of beta before scaling: min, max =", d.min(), d.max())
    h, H, beta = h / d[0], H / d[0], beta / d[0]
    kappa = (np.abs(h) * m).sum(axis=1).max()
    Cp = 2.0
    eps = 1 / (kappa ** 2 * Cp ** 3)
    off = beta - np.eye(K)
    print(f"   kappa={kappa:.6f}, eps={eps:.6f}, largest off-diagonal |beta_nk|={np.abs(off).max():.4f}",
          f"(between f_n and g_n: {abs(beta[0, N]):.4f})")
    theta = np.array([1.0] * N + [-1.0] * N)
    hh = np.fft.fftn(h.reshape((4,) * K + (nT,)), axes=range(K)) / len(G)  # hat h(e) = E bar chi_e h
    lam_shape = (4,) * K
    neg = lambda a: a.reshape(lam_shape + (-1,))
    mu1 = 0.0
    pairD, e_dir = np.zeros(K, complex), np.zeros(K, complex)
    # E[chi_e h_z] = hat h(-e)
    idx = np.ravel_multi_index(tuple(((-G) % 4).T), lam_shape)
    hp = hh.reshape(len(G), nT)[idx]
    Hp = (hp * m) @ Psi.T
    exps = np.arange(4)
    for s in range(nT):
        c = theta * phi[:, s]
        # nu as a function of d = zz' on mu_4^K
        nu = np.ones((1,))
        for n in range(K):
            nu = np.multiply.outer(nu, 1 + eps * (c[n] * I4).real)
        nu = nu.reshape(lam_shape)
        assert nu.min() >= 0 and abs(nu.mean() - 1) < 1e-12
        T = np.zeros(lam_shape, complex)
        for om in range(4):
            rolled = nu
            for ax in range(K):
                rolled = np.roll(rolled, -om, axis=ax)
            T += np.conj(I4[om]) * (rolled - 1) / eps
        T /= 2
        assert np.abs(T).mean() <= 4 / eps + 1e-9
        lam = (np.fft.fftn(T) / len(G)).reshape(-1)       # T(d) = sum lam_e chi_e(d)
        mus = (hp * lam[:, None]).T @ hp                  # mu(s,t,t')
        mu1 += m[s] * (np.abs(mus) * np.outer(m, m)).sum()
        MP = (Psi * m) @ mus @ (Psi * m).T
        pairD += m[s] * Psi[:, s] * np.diag(MP)
        D = np.zeros(len(G), complex)
        for n in range(K):
            e = np.zeros(K, int); e[n] = 1
            D[np.ravel_multi_index(tuple(e), lam_shape)] = c[n]
        r = D - lam
        e_dir += m[s] * Psi[:, s] * ((r[:, None] * Hp * Hp).sum(axis=0))
    print("   max_k |<mu,psi_k^{x3}> - (theta_k - e_k)| =", np.abs(pairD - (theta - e_dir)).max())
    print(f"   max_k |e_k| = {np.abs(e_dir).max():.4g} (proved: <= 1/2)")
    print(f"   ||mu||_1 = {mu1:.4f} (proved: <= 4 kappa^2/eps = {4 * kappa ** 2 / eps:.2f})")
    leak = np.array([sum(theta[n] * beta[n, k] ** 2 for n in range(K) if n != k) for k in range(K)])
    print("   two-factor pairing main term theta_k + leak_k, k = f_1 and g_1:",
          np.round((theta + leak)[[0, N]], 4), " leak:", np.round(leak[[0, N]], 4))
    return np.abs(pairD - (theta - e_dir)).max() < 1e-10 and np.abs(e_dir).max() <= .5


def part2(seed, N=2, nT=4, J=32):
    r = np.random.default_rng(seed)
    m = r.dirichlet(np.ones(nT) * 3)
    psi = r.normal(size=(N, nT)) + 1j * r.normal(size=(N, nT))
    psi[1] = 0.8 * psi[0] + 0.45 * psi[1]           # strongly correlated: off-diagonals are natural
    Z = I4[np.array(list(product(range(4), repeat=N)))]
    nz = len(Z)
    # variables: Re h, Im h (nz*nT each), u (nz*nT), kappa
    nv = 3 * nz * nT + 1
    re = lambda a, t: a * nT + t
    im = lambda a, t: nz * nT + a * nT + t
    uu = lambda a, t: 2 * nz * nT + a * nT + t
    A, b = [], []
    for a in range(nz):
        for t in range(nT):
            for j in range(J):
                row = np.zeros(nv); an = 2 * np.pi * j / J
                row[re(a, t)], row[im(a, t)], row[uu(a, t)] = np.cos(an), np.sin(an), -1
                A.append(row); b.append(0)
        row = np.zeros(nv)
        for t in range(nT):
            row[uu(a, t)] = m[t]
        row[-1] = -1
        A.append(row); b.append(0)
    Ae, be = [], []
    for n in range(N):
        rr, ri = np.zeros(nv), np.zeros(nv)
        for a in range(nz):
            for t in range(nT):
                w = Z[a, n] * psi[n, t] * m[t] / nz
                rr[re(a, t)] += w.real; rr[im(a, t)] += -w.imag
                ri[re(a, t)] += w.imag; ri[im(a, t)] += w.real
        Ae += [rr, ri]; be += [1, 0]
    cost = np.zeros(nv); cost[-1] = 1
    s = linprog(cost, A_ub=np.array(A), b_ub=b, A_eq=np.array(Ae), b_eq=be,
                bounds=[(None, None)] * (nv - 1) + [(0, None)], method="highs")
    kl = s.fun
    # dual value and RS constants by a fine grid over c = (rho, (1-rho) e^{i phi})
    rho = np.linspace(0, 1, 401); ph = np.linspace(0, 2 * np.pi, 721)
    C = np.array([(x, (1 - x) * np.exp(1j * y)) for x in rho for y in ph])
    eps = np.array(list(product((1, -1), repeat=N)))
    E4 = np.mean([np.abs((C * z) @ psi).max(axis=1) for z in Z], axis=0)
    E2 = np.mean([np.abs((C * e) @ psi).max(axis=1) for e in eps], axis=0)
    dual = (np.abs(C.sum(axis=1)) / E4).max()
    a4, a2 = (1 / E4).max(), (1 / E2).max()
    ok = kl <= dual * 1.002 and dual <= kl / np.cos(np.pi / J) * 1.002 and dual <= a4 * (1 + 1e-9) and a4 <= a2 * (1 + 1e-9)
    print(f"   seed {seed}: minimal kappa in [{kl:.4f}, {kl / np.cos(np.pi / J):.4f}], dual value {dual:.4f}, "
          f"mu_4-constant {a4:.4f}, RS constant alpha {a2:.4f}: {ok}")
    return ok


if __name__ == "__main__":
    ok = part1(1)
    ok &= part1(2)
    print("Lemma 2 by linear programming (no symmetry, correlated psi_1, psi_2):")
    for sd in range(6):
        ok &= part2(sd)
    print("ALL CHECKS PASSED:", bool(ok))
