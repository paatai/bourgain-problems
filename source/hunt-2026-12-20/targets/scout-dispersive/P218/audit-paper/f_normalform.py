"""Proposition 27 and Section 8.6-8.9 of the paper, finite toy model (N sites, p = 1, K = 1, 2).
The kernels g_1, phi_1, g_2, phi_2 are built from the PRINTED recursion (8.10) ff. as real tensors; then
  R(z) = i DPhi(z)[-i Omega(z) z] - E Phi(z) - lam F(Phi(z))
is evaluated directly (DPhi by multilinearity, not by (8.6)), and its order in z is measured:
expected 2p(K+1)+1 = 5 for K = 1 and 7 for K = 2.
Then the weights of Theorem 7(ii): the inequality (1.9) for w_y(x) = [y]^s e^{a1|x-y|} with C_0 = 1 and
c_0 = inf_j e^{a1 j}(1+j)^{-s}, and the scaling step delta <= delta_0, delta^{M_1} <= |lam|^M, on random parameters.
Fixed seed, one core.
"""
import numpy as np

rng = np.random.default_rng(3)
N = 5
lam = 0.7
eps = 0.6
H = np.diag(rng.uniform(-1, 1, N)) + eps * (np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1))
E, U = np.linalg.eigh(H)
psi = U.T                                     # psi[n, y]
f0 = np.einsum('ny,ay,by,cy->nabc', psi, psi, psi, psi)


def mult(g, r, zs):
    """map with kernel g, zs = list of 2r-1 sequences; the last r-1 are conjugated."""
    T = g
    for i in range(2 * r - 2, -1, -1):
        v = zs[i] if i < r else np.conj(zs[i])
        T = T @ v
    return T


def G(g, r, z):
    return mult(g, r, [z] * (2 * r - 1))


def DG(g, r, z, v):
    s = 0
    for i in range(2 * r - 1):
        zs = [z] * (2 * r - 1)
        zs[i] = v
        s = s + mult(g, r, zs)
    return s


def split(g, r):
    """resonant part, non-resonant part, Delta"""
    idx = np.indices(g.shape).reshape(2 * r, -1)
    n, k, l = idx[0], idx[1:1 + r], idx[1 + r:]
    left = np.sort(k, axis=0)
    right = np.sort(np.vstack([n[None], l]), axis=0)
    res = np.all(left == right, axis=0).reshape(g.shape)
    D = (E[k].sum(axis=0) - E[l].sum(axis=0) - E[n]).reshape(g.shape)
    return np.where(res, g, 0), np.where(res, 0, g), D, res


g1 = lam * f0
g1r, g1n, D1, res1 = split(g1, 2)
phi1 = np.where(res1, 0, g1n / np.where(res1, 1, D1))
print(f"N={N}: smallest |Delta| at non-resonant indices, r=2: {np.min(np.abs(D1[~res1])):.2e}")
# G_2 = lam sum F(Phi_1 in one place) - i DPhi_1[-i Omega_1 z]
# output index order (n; k1,k2,k3; l1,l2)
g2 = lam * (np.einsum('nmkl,mabc->nabkcl', f0, phi1) + np.einsum('nkml,mabc->nkabcl', f0, phi1) + np.einsum('nkqm,mabc->nkqcab', f0, phi1))
g2 = g2 - (np.einsum('nmkl,mabc->nabkcl', phi1, g1r) + np.einsum('nkml,mabc->nkabcl', phi1, g1r) - np.einsum('nkqm,mabc->nkqcab', phi1, g1r))
g2r, g2n, D2, res2 = split(g2, 3)
phi2 = np.where(res2, 0, g2n / np.where(res2, 1, D2))
print(f"        r=3: {np.min(np.abs(D2[~res2])):.2e}")


def omega(gr, r, z):
    """omega_n with (map with kernel gr)(z)_n = omega_n z_n; computed from |z| only."""
    a = np.abs(z)
    out = np.zeros(N)
    it = np.argwhere(gr != 0)
    vals = gr[tuple(it.T)]
    w = vals * np.prod(a[it[:, 1 + r:]] ** 2, axis=1)
    np.add.at(out, it[:, 0], w)
    return out


for z in (rng.normal(size=N) + 1j * rng.normal(size=N) for _ in range(3)):
    assert np.allclose(G(g1r, 2, z), omega(g1r, 2, z) * z) and np.allclose(G(g2r, 3, z), omega(g2r, 3, z) * z)
print("omega_n: real, depends on |z| only, and gives the map with the resonant kernel: OK")


def R(z, K):
    Ph = z + G(phi1, 2, z) + (G(phi2, 3, z) if K == 2 else 0)
    Om = E + omega(g1r, 2, z) + (omega(g2r, 3, z) if K == 2 else 0)
    v = -1j * Om * z
    D = v + DG(phi1, 2, z, v) + (DG(phi2, 3, z, v) if K == 2 else 0)
    return 1j * D - E * Ph - lam * G(f0, 2, Ph)


for K in (1, 2):
    z = rng.normal(size=N) + 1j * rng.normal(size=N)
    z /= np.sum(np.abs(z))
    ss = np.array([2.0 ** -j for j in range(1, 7)])
    v = np.array([np.sum(np.abs(R(s * z, K))) for s in ss])
    print(f"K={K}: |R(s z)| =", " ".join(f"{t:.2e}" for t in v), " slopes", " ".join(f"{t:.2f}" for t in np.diff(np.log(v)) / np.diff(np.log(ss))), f" expected {2*(K+1)+1}")

# approximate solution of part (iii): residual of U is R(z-hat), constant in time in order
z = rng.normal(size=N) + 1j * rng.normal(size=N)
z = 0.05 * z / np.sum(np.abs(z))
Om = E + omega(g1r, 2, z) + omega(g2r, 3, z)
mx = 0
for t in rng.uniform(-1e6, 1e6, 200):
    zt = np.exp(-1j * Om * t) * z
    # coefficients of iU_t - HU - lam|U|^2U with U = Phi(z-hat)
    v = -1j * Om * zt
    D = v + DG(phi1, 2, zt, v) + DG(phi2, 3, zt, v)
    Ph = zt + G(phi1, 2, zt) + G(phi2, 3, zt)
    mx = max(mx, np.sum(np.abs(1j * D - E * Ph - lam * G(f0, 2, Ph))))
print(f"part (iii): sup over 200 random times |t|<=1e6 of the residual {mx:.2e}, |z| = 0.05, |z|^7 = {0.05**7:.1e}")

print("Theorem 7(ii): weights and scaling")
bad = 0
for _ in range(20000):
    d = rng.integers(1, 4)
    s, a1 = rng.uniform(0.5, 30), rng.uniform(0.05, 2)
    x, x2, y = (rng.integers(-40, 41, d) for _ in range(3))
    nn = lambda q: float(np.max(np.abs(q)))
    lw = lambda q: s * np.log(1 + nn(y)) + a1 * nn(q - y)
    j = np.arange(0, 5000)
    lc0 = np.min(a1 * j - s * np.log(1 + j))
    bad += lw(x) > lw(x2) + a1 * nn(x - x2) + 1e-9
    bad += lw(x) < lc0 + s * np.log(1 + nn(x)) - 1e-9
    bad += lw(x) < 0
for _ in range(200000):
    p, M = rng.integers(1, 5), rng.uniform(1, 9)
    S = rng.uniform(1, 60)                                   # sigma_* + A_0 + 1
    ly = np.log(1 + rng.integers(0, 10 ** 6))
    ld0, lC4R0 = -rng.uniform(0, 30), rng.uniform(-10, 30)    # logs of delta_0 <= 1 and C_4 R_0
    ll0 = min(2 * p * (ld0 - lC4R0), -2 * p * (M + 1) * lC4R0)
    ll = ll0 - 2 * p * (M + 1) * S * ly - rng.exponential(3)
    ldelta = ll / (2 * p) + S * ly + lC4R0
    bad += ldelta > ld0 + 1e-6 * (1 + abs(ld0))
    bad += 2 * p * (M + 1) * ldelta > M * ll + 1e-6 * (1 + abs(ll) * M)
print("  violations:", bad)
