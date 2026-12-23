"""Sanity checks for CONSTRUCTOR.md (P372, RS => tensor-3 Sidon).

NOT part of any proof.  The proof in CONSTRUCTOR.md is complete without it.
These checks only guard against algebra slips (signs, conjugations,
normalisations) in Lemma 3 and in the final pairing identity.

Part A uses exact arithmetic (Python Fractions; complex numbers as pairs of
rationals) for Lemma 3 with N = 2 and N = 3.
Part B is a floating-point run of the whole construction of Section 3.4 on a
small random system, checking the identity
    <mu, psi_k^{(x)3}> = theta_k - e_k
and the bounds ||mu||_1 <= 4 kappa^2 / eps and |e_k| <= C' (eps/2) ||H_k||_2^2.

Run:  python3 sanity_check.py   (output saved in sanity_check_output.txt)
"""
from fractions import Fraction as Fr
import itertools
import numpy as np

# ---------------------------------------------------------------- Part A ---
# exact complex arithmetic over Q(i)


class Q:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = Fr(re)
        self.im = Fr(im)

    def __add__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.re - o.re, self.im - o.im)

    def __rsub__(self, o):
        return Q(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def conj(self):
        return Q(self.re, -self.im)

    def abs2(self):
        return self.re * self.re + self.im * self.im

    def __eq__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return self.re == o.re and self.im == o.im

    def __repr__(self):
        return f"({self.re}+{self.im}i)"


MU4 = [Q(1), Q(0, 1), Q(-1), Q(0, -1)]


def lemma3_exact(N, c, eps):
    """Check Lemma 3 exactly for coefficients c (list of Q, |c_n| <= 1)."""
    G = list(itertools.product(range(4), repeat=N))   # z = (i^{g_1},...,i^{g_N})
    zval = {g: [MU4[k] for k in g] for g in G}
    size = len(G) ** 2

    def rew(w):  # Re w as an element of Q
        return Q(w.re)

    def nu(g, gp):
        p = Q(1)
        for n in range(N):
            w = c[n] * zval[g][n] * zval[gp][n]
            p = p * (Q(1) + eps * rew(w))
        return p

    def lin(g, gp):  # sum_n Re(c_n z_n z'_n)
        s = Q(0)
        for n in range(N):
            s = s + rew(c[n] * zval[g][n] * zval[gp][n])
        return s

    def rot(g, k):  # omega z with omega = i^k
        return tuple((x + k) % 4 for x in g)

    ok = True
    # nu >= 0 and real, E nu = 1
    nuv = {(g, gp): nu(g, gp) for g in G for gp in G}
    tot = Q(0)
    for v in nuv.values():
        ok &= (v.im == 0 and v.re >= 0)
        tot = tot + v
    ok &= (tot == Q(size))
    # tau', rho', tau, rho
    taup = {}
    rhop = {}
    for g in G:
        for gp in G:
            t = (nuv[(g, gp)] - Q(1)) * Q(1 / Fr(eps))
            taup[(g, gp)] = t
            rhop[(g, gp)] = lin(g, gp) - t
    half = Q(Fr(1, 2))
    for g in G:
        for gp in G:
            tau = Q(0)
            rho = Q(0)
            for k in range(4):
                wbar = MU4[k].conj()
                tau = tau + wbar * taup[(rot(g, k), gp)]
                rho = rho + wbar * rhop[(rot(g, k), gp)]
            tau = half * tau
            rho = half * rho
            D = Q(0)
            for n in range(N):
                D = D + c[n] * zval[g][n] * zval[gp][n]
            ok &= ((tau + rho) == D)
    # Fourier coefficients of rho': rho'(z,z') = sum_e lam_e chi_e(z) chi_e(z')
    # lam_e = E[rho'(z,z') conj(chi_e(z)) conj(chi_e(z'))]; check
    # (i) lam_e = 0 unless e has >= 2 nonzero entries, all in {1,3};
    # (ii) |lam_e|^2 <= (eps/4)^2;  (iii) cross terms chi_e(z)chi_f(z'), e != f vanish.
    def chi(e, g):
        p = Q(1)
        for n in range(N):
            p = p * MU4[(e[n] * g[n]) % 4]
        return p

    E = list(itertools.product(range(4), repeat=N))
    bound2 = (Fr(eps) / 4) ** 2
    worst = Fr(0)
    chibar = {(e, g): chi(e, g).conj() for e in E for g in G}
    # separable transform: S[e, g'] = sum_g rho'(g, g') conj chi_e(g)
    S = {}
    for e in E:
        for gp in G:
            acc = Q(0)
            for g in G:
                acc = acc + rhop[(g, gp)] * chibar[(e, g)]
            S[(e, gp)] = acc
    for e in E:
        for f in E:
            s = Q(0)
            for gp in G:
                s = s + S[(e, gp)] * chibar[(f, gp)]
            lam = s * Q(Fr(1, size))
            if e != f:
                ok &= (lam == Q(0))
                continue
            nz = [x for x in e if x != 0]
            admissible = len(nz) >= 2 and all(x in (1, 3) for x in nz)
            if not admissible:
                ok &= (lam == Q(0))
            else:
                worst = max(worst, lam.abs2())
                ok &= (lam.abs2() <= bound2)
    return ok, worst, bound2


def part_a(out):
    out.append("Part A (exact arithmetic, Lemma 3)")
    tests = [
        (2, [Q(Fr(3, 5), Fr(4, 5)), Q(Fr(-1, 2), Fr(1, 3))], Fr(1)),
        (2, [Q(1), Q(0, 1)], Fr(1, 2)),
        (3, [Q(Fr(3, 5), Fr(-4, 5)), Q(Fr(1, 2)), Q(0, Fr(-2, 3))], Fr(1)),
    ]
    allok = True
    for N, c, eps in tests:
        assert all(x.abs2() <= 1 for x in c)
        ok, worst, b2 = lemma3_exact(N, c, eps)
        allok &= ok
        out.append(f"  N={N} c={c} eps={eps}: all exact identities hold: {ok};"
                   f" max |lam|^2 = {worst} <= (eps/4)^2 = {b2}")
    return allok


# ---------------------------------------------------------------- Part B ---


def part_b(out, seed=1, N=3, M=7, eps_override=None):
    rng = np.random.default_rng(seed)
    out.append(f"Part B (floating point, full construction), seed={seed}, N={N}, |T|={M},"
               f" eps_override={eps_override}")
    # T = {0..M-1} with uniform measure; integrals are means.
    Psi = rng.choice([-1.0, 1.0], size=(M, N)) + 0.3j * rng.standard_normal((M, N))
    # biorthogonal Phi: mean_s Phi[s,n] Psi[s,k] = delta_{nk}
    Phi = M * np.linalg.pinv(Psi).T          # Phi.T @ Psi / M = I
    assert np.allclose(Phi.T @ Psi / M, np.eye(N))
    s_ = np.abs(Phi).max()
    Phi = Phi / s_
    Psi = Psi * s_
    Cp = np.abs(Psi).max()
    assert np.allclose(Phi.T @ Psi / M, np.eye(N)) and np.abs(Phi).max() <= 1 + 1e-12
    # group G = mu_4^N
    G = np.array(list(itertools.product(range(4), repeat=N)))
    Z = (1j) ** G                            # |G| x N
    nG = len(G)
    # h_z: diagonal-1 family with nonzero leakage and some nonlinear terms
    g = rng.standard_normal((N, M)) + 1j * rng.standard_normal((N, M))
    for n in range(N):  # make <g_n, psi_n> = 0
        g[n] -= (np.mean(g[n] * Psi[:, n]) / np.mean(Phi[:, n] * Psi[:, n])) * Phi[:, n]
    extra = rng.standard_normal((3, M)) + 1j * rng.standard_normal((3, M))
    H = np.zeros((nG, M), dtype=complex)    # H[z, t] = h_z(t)
    for iz in range(nG):
        z = Z[iz]
        H[iz] = sum(np.conj(z[n]) * (Phi[:, n] + 0.7 * g[n]) for n in range(N))
        # higher-degree terms: no effect on the diagonal beta_nn, but the
        # degree-3 ones feed the remainder rho (degree-2 ones are removed by
        # the rotation average)
        H[iz] += (z[0] * z[1]) * extra[0]
        H[iz] += 3 * (np.conj(z[0] * z[1]) * z[2]) * extra[1]
        H[iz] += 3 * (z[0] * z[1] * z[2]) * extra[2]
    Hk = H @ Psi / M                         # Hk[z, k] = <h_z, psi_k>
    beta = (Z.T @ Hk) / nG                   # beta[n, k] = E_z z_n <h_z, psi_k>
    assert np.allclose(np.diag(beta), 1.0)
    kappa = (np.abs(H).mean(axis=1)).max()   # max_z ||h_z||_1
    a = rng.standard_normal(N) + 1j * rng.standard_normal(N)
    theta = np.conj(a) / np.abs(a)           # theta_n a_n = |a_n|
    eps = min(1.0, 1.0 / (kappa ** 2 * Cp ** 3)) if eps_override is None else eps_override
    rotidx = [np.array([np.where((G == (G[i] + k) % 4).all(axis=1))[0][0]
                        for i in range(nG)]) for k in range(4)]
    mu4 = np.array([1, 1j, -1, -1j])

    def decomposition(c):
        # nu(z,z') = prod_n (1 + eps Re(c_n z_n z'_n))
        W = c[None, None, :] * Z[:, None, :] * Z[None, :, :]
        nu = np.prod(1 + eps * W.real, axis=2)
        lin = W.real.sum(axis=2)
        taup = (nu - 1) / eps
        rhop = lin - taup
        tau = 0.5 * sum(np.conj(mu4[k]) * taup[rotidx[k], :] for k in range(4))
        rho = 0.5 * sum(np.conj(mu4[k]) * rhop[rotidx[k], :] for k in range(4))
        D = (c[None, None, :] * Z[:, None, :] * Z[None, :, :]).sum(axis=2)
        assert np.allclose(tau + rho, D)
        assert nu.min() >= -1e-12 and abs(nu.mean() - 1) < 1e-12
        return tau, rho

    mu = np.zeros((M, M, M), dtype=complex)
    e = np.zeros(N, dtype=complex)
    maxtau = 0.0
    for s in range(M):
        c = theta * Phi[s]
        tau, rho = decomposition(c)
        maxtau = max(maxtau, np.abs(tau).mean())
        # rho bilinear bound: operator norm of rho/|G| on l2(G, uniform) <= eps/2
        opn = np.linalg.norm(rho / nG, 2)
        assert opn <= eps / 2 + 1e-12, (opn, eps / 2)
        mu[s] = np.einsum("ab,at,bu->tu", tau, H, H) / nG ** 2
        for k in range(N):
            e[k] += Psi[s, k] * (Hk[:, k] @ rho @ Hk[:, k]) / nG ** 2 / M
    pair = np.einsum("stu,sk,tk,uk->k", mu, Psi, Psi, Psi) / M ** 3
    out.append(f"  kappa={kappa:.4f} C'={Cp:.4f} eps={eps:.3e}; max_s E|tau| = {maxtau:.3f} <= 4/eps = {4/eps:.3f}")
    out.append(f"  ||mu||_1 = {np.abs(mu).mean():.4f} <= 4 kappa^2/eps = {4*kappa**2/eps:.4f}")
    out.append(f"  off-diagonal leakage max|beta_nk| (n != k) = {np.abs(beta - np.diag(np.diag(beta))).max():.3f}")
    ok = True
    for k in range(N):
        lhs = pair[k]
        rhs = theta[k] - e[k]
        bnd = Cp * eps / 2 * np.mean(np.abs(Hk[:, k]) ** 2)
        out.append(f"  k={k}: <mu,psi_k^3> = {lhs:.6f}; theta_k - e_k = {rhs:.6f}; |e_k| = {abs(e[k]):.2e} <= {bnd:.2e}")
        ok &= bool(np.isclose(lhs, rhs, atol=1e-10) and abs(e[k]) <= bnd + 1e-12)
    ok &= bool(np.abs(mu).mean() <= 4 * kappa ** 2 / eps + 1e-9)
    if eps_override is not None:
        return ok
    # final inequality check: sum|a| <= 8 kappa^4 C'^3 ||Psi_a||_inf
    Psia = np.einsum("k,sk,tk,uk->stu", a, Psi, Psi, Psi)
    lhs = np.abs(a).sum()
    rhs = 8 * kappa ** 4 * Cp ** 3 * np.abs(Psia).max()
    out.append(f"  sum|a_k| = {lhs:.4f} <= 8 kappa^4 C'^3 ||Psi||_inf = {rhs:.4f}: {lhs <= rhs}")
    return ok and lhs <= rhs


if __name__ == "__main__":
    out = []
    okA = part_a(out)
    okB = all([part_b(out, seed=s) for s in (1, 2, 3)]
              + [part_b(out, seed=s, eps_override=1.0) for s in (4, 5)])
    out.append(f"ALL CHECKS PASSED: {okA and okB}")
    print("\n".join(out))
