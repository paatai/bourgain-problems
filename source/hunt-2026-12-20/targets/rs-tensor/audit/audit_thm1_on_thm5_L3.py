"""Theorem 1's construction on the Theorem 5 system with L = 3 (N = 7, |U| = 112, p = 7/8).

Written by the auditor.  This is the smallest case with p < 1, and here the leak is as large as it can be.

Sign multipliers z = (eps, eps') in {-1,1}^14 replace mu_4 (real coefficients only; the Riesz product is
nu = prod(1 + e c_n z_n z'_n), tau = (nu - 1)/e, no conjugate-linear part, bilinear error <= e).

Explicit interpolating family (the auditor's, read off from Step 4, no Hahn-Banach):
  given (eps, eps'), let x_n = eps_n if eps_n = eps'_n and x_n = an independent fair sign otherwise;
  h_z = (2 sqrt2 / p) * law of x restricted to U (y uniform).  So ||h_z||_1 <= 2 sqrt2 / p <= 4 sqrt2.
Expected: beta = [[I, I], [I, I]] in the (f, g) block form: the partner of f_n leaks with weight exactly 1.
With two factors and theta = (+1 on f, -1 on g) the main term is theta_k + theta_partner = 0: the k = 2
argument fails exactly at the coefficients of Theorem 5.  With three factors it must be theta_k.
"""
import numpy as np
from fractions import Fraction as Fr

L, N = 3, 7
W = np.array([[(-1) ** bin(n & y).count("1") for y in range(N + 1)] for n in range(1, N + 1)], dtype=np.int64)
cube = 1 - 2 * ((np.arange(2 ** N)[:, None] >> np.arange(N)) & 1)
t2 = 2 * N * np.log(4 * N + 4)
inU = (np.abs(cube @ W).max(axis=1) ** 2 <= t2)
U = cube[inU]
nU = len(U)
p = Fr(nU, 2 ** N)
print("|U| =", nU, " p =", p)
M = 2 * N
Z = 1 - 2 * ((np.arange(2 ** M)[:, None] >> np.arange(M)) & 1)      # z = (eps, eps')
eps, epsp = Z[:, :N], Z[:, N:]
ok = True

# law of x given z:  prod_n (1 + x_n (eps_n + eps'_n)/2) / 2 ; times 2^7 it is an integer
half = (eps + epsp) // 2
law = np.ones((2 ** M, nU), dtype=np.int64)
for n in range(N):
    law *= 1 + half[:, n:n + 1] * U[:, n][None, :]                    # P(x | z) * 2^7, integer
mass = law.sum(axis=1)                                                # P(U | z) * 2^7
ok &= mass.max() <= 2 ** N
print("max_z P(x in U | z) =", Fr(int(mass.max()), 2 ** N), " min =", Fr(int(mass.min()), 2 ** N))

# G_n(z) = E[x_n 1_U(x) | z] * 2^7 ;  H_{f_n} = H_{g_n} = (2/p) E[x_n 1_U | z]   (for psi = f_n, g_n)
G = law @ U                                                           # (2^14, 7), integers
beta_int = Z.T @ G                                                    # sum_z z_n G_k(z)
beta = [[Fr(2) / p * Fr(int(beta_int[n, k]), 2 ** M * 2 ** N) for k in range(N)] for n in range(M)]
target = [[Fr(int(n % N == k)) for k in range(N)] for n in range(M)]
ok &= beta == target
print("beta is exactly [[I, I], [I, I]]:", beta == target)

# Normalisation of Corollary 2 with M = sqrt2: phi~ = psi/sqrt2, psi~ = sqrt2 psi, C' = 2, h~ = h/sqrt2.
kap = float(2 / p)                                                    # bound for ||h~_z||_1
C1 = 2.0
e = 1.0 / (2 * kap ** 2 * C1 ** 3)
X = np.repeat(U, N + 1, axis=0).astype(float)                         # points s = (x, y)
WY = np.tile(W.T, (nU, 1)).astype(float)
psi = np.hstack([X + WY, X - WY]) / np.sqrt(2)                        # |T| x 14
S = len(psi)
ok &= np.allclose(psi.T @ psi / S, np.eye(M))
phi_t, psi_t = psi / np.sqrt(2), psi * np.sqrt(2)
ok &= np.allclose(phi_t.T @ psi_t / S, np.eye(M)) and np.abs(phi_t).max() <= 1 + 1e-12


def wht(a):
    a = a.copy(); n = a.shape[0]; h = 1
    while h < n:
        b = a.reshape(n // (2 * h), 2, h, -1)
        a = np.concatenate([b[:, 0:1] + b[:, 1:2], b[:, 0:1] - b[:, 1:2]], axis=1).reshape(n, -1)
        h *= 2
    return a


H = float(2 / p) * np.hstack([G, G]) / 2 ** N                         # H~_k(z) = <h~_z, psi~_k>, 14 columns
Hh = wht(H) / 2 ** M                                                  # Walsh coefficients, index alpha
size = np.array([bin(a).count("1") for a in range(2 ** M)])
print("max |H~_k| =", np.abs(H).max(), "<= kappa C' =", kap * C1)


def monomials(c):
    """c: (S, 14) -> (2^14, S) array of prod_{n in alpha} c_n(s)."""
    out = np.ones((2 ** M, c.shape[0]))
    for n in range(M):
        b = 1 << n
        out[b:2 * b] = out[:b] * c[:, n][None, :]
    return out


for name, th in (("theta = (+ on f, - on g)", np.r_[np.ones(N), -np.ones(N)]),
                 ("theta random", np.random.default_rng(1).choice([-1.0, 1.0], M))):
    # two factors, constant coefficients c_n = theta_n
    mon = monomials(th[None, :])[:, 0]
    wt = np.where(size >= 1, e ** (size - 1.0), 0.0)
    pair2 = (wt * mon) @ Hh ** 2
    main2 = th + np.r_[th[N:], th[:N]]
    err2 = main2 - pair2
    # three factors
    monS = monomials(phi_t * th)                                      # (2^14, S)
    avg = monS @ psi_t / S                                            # int psi~_k(s) c_alpha(s) dm(s)
    pair3 = ((wt[:, None] * avg) * Hh ** 2).sum(axis=0)
    ek = th - pair3
    rest = ((np.where(size >= 2, e ** (size - 1.0), 0.0)[:, None] * avg) * Hh ** 2).sum(axis=0)
    ok &= np.allclose(ek, -rest, atol=1e-12) and np.abs(ek).max() <= 0.5 and np.abs(err2).max() <= 0.5
    print(f"{name}: two factors  <mu2, psi_k x psi_k> in [{pair2.min():+.4f}, {pair2.max():+.4f}], main term "
          f"theta_k + theta_partner in {sorted(set(main2))}")
    print(f"      three factors theta_k <mu, psi_k^x3> in [{(th * pair3).min():.6f}, {(th * pair3).max():.6f}], "
          f"max |e_k| = {np.abs(ek).max():.2e} (bound 1/2)")
    # ||mu||_1 exactly up to rounding: h~_z depends on x only
    hz = float(2 / p) * law / 2 ** N * nU / 1.0                       # density w.r.t. uniform probability on U
    hh = wht(hz) / 2 ** M                                             # (2^14, |U|)
    tot = 0.0
    for s in range(S):
        K = hh.T @ ((wt * monS[:, s])[:, None] * hh)
        tot += np.abs(K).mean()
    mu1 = tot / S
    ok &= mu1 <= 2 * kap ** 2 / e
    # test: the coefficients of Theorem 5 in the 3-fold tensor, at points where it is large
    print(f"      ||mu||_1 = {mu1:.3f} <= 2 kappa^2 / e = {2 * kap ** 2 / e:.1f}; "
          f"resulting 3-fold constant (original system) = {mu1 / (1 - np.abs(ek).max()) * 2 ** 1.5:.2f}")
print("ALL CHECKS PASSED:", bool(ok))
