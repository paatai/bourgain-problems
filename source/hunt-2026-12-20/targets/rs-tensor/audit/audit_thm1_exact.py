"""Hostile check of Theorem 1 (sections 3.2-3.4) in exact Gaussian-rational arithmetic.

Written by the auditor, independent of the constructor's sanity_check.py.

For small systems we choose psi, a bounded biorthogonal phi, and a family (h_z) whose diagonal
E_z[z_n <h_z,psi_n>] is exactly 1 while the off-diagonal beta_{nk} = E_z[z_n <h_z,psi_k>], n != k,
is prescribed and LARGE (modulus up to about 9).  h_z also contains characters of z other than
bar z_n, which do not enter beta but do enter e_k.  Then we build mu on T^3 from the definition
  mu(s,t,t') = E_{z,z'} [tau_{c(s)}(z,z') h_z(t) h_{z'}(t')],   c_n(s) = theta_n phi_n(s),
with tau_c computed straight from the Riesz product nu = prod(1 + eps Re(c_n z_n z'_n)), and check
  (I1)  <mu, psi_k x psi_k x psi_k> = theta_k - e_k      exactly in Q(i),
        where e_k is computed separately from the Fourier formula for rho_c;
  (I2)  |e_k| <= 1/2                                      exactly (as |e_k|^2 <= 1/4);
  (I3)  <mu, psi_j x psi_k x psi_l> is NOT diagonal in general (the third variable only
        separates the family psi_k^{x3});
  (I4)  ||mu||_1 <= 4 kappa^2 / eps;
  (I5)  1/2 sum|a_k| <= |<mu,Psi>| <= ||mu||_1 ||Psi||_inf for random a (theta matched to a);
  (I6)  with two factors only, the same construction leaks: the pairing is
        theta_k + sum_{n != k} theta_n beta_{nk}^2 - e_k, and the leak is huge.
"""
from fractions import Fraction as Fr
from itertools import product
import random, math, sys


class Q:
    """Gaussian rational."""
    __slots__ = ("r", "i")

    def __init__(self, r=0, i=0):
        self.r = r if isinstance(r, Fr) else Fr(r)
        self.i = i if isinstance(i, Fr) else Fr(i)

    def __add__(s, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(s.r + o.r, s.i + o.i)
    __radd__ = __add__

    def __neg__(s):
        return Q(-s.r, -s.i)

    def __sub__(s, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(s.r - o.r, s.i - o.i)

    def __mul__(s, o):
        if not isinstance(o, Q):
            return Q(s.r * o, s.i * o)
        return Q(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    __rmul__ = __mul__

    def conj(s):
        return Q(s.r, -s.i)

    def inv(s):
        d = s.r * s.r + s.i * s.i
        return Q(s.r / d, -s.i / d)

    def n2(s):
        return s.r * s.r + s.i * s.i

    def __abs__(s):
        return math.sqrt(float(s.n2()))

    def ub(s):
        """rational upper bound for the modulus, relative error < 1e-9"""
        n = s.n2()
        if n == 0:
            return Fr(0)
        k = 10 ** 24
        return Fr(math.isqrt(n.numerator * k * k // n.denominator) + 1, k)

    def __eq__(s, o):
        o = o if isinstance(o, Q) else Q(o)
        return s.r == o.r and s.i == o.i

    def __repr__(s):
        return f"({float(s.r):.4g}{float(s.i):+.4g}i)"


I4 = [Q(1), Q(0, 1), Q(-1), Q(0, -1)]


def solve(A, B):
    """X with A X = B over Q(i), Gauss-Jordan."""
    n = len(A)
    M = [list(A[i]) + list(B[i]) for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c].n2() != 0)
        M[c], M[p] = M[p], M[c]
        v = M[c][c].inv()
        M[c] = [x * v for x in M[c]]
        for r in range(n):
            if r != c and M[r][c].n2() != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]


def pair(f, g, m):
    return sum((f[t] * g[t] * m[t] for t in range(len(m))), Q(0))


def run(name, N, nT, B, extras, theta, seed, real=False, eps_override=None, amp=Fr(1, 2)):
    rnd = random.Random(seed)
    rq = lambda: Q(Fr(rnd.randint(-4, 4), rnd.randint(1, 3)),
                   0 if real else Fr(rnd.randint(-4, 4), rnd.randint(1, 3)))
    w = [rnd.randint(1, 5) for _ in range(nT)]
    m = [Fr(x, sum(w)) for x in w]
    psi = [[rq() for _ in range(nT)] for _ in range(N)]
    A = [[rq() for _ in range(nT)] for _ in range(N)]
    Gm = [[pair(A[i], psi[k], m) for k in range(N)] for i in range(N)]
    phi = solve(Gm, A)
    # normalise so that |phi_n| <= 1 everywhere
    for n in range(N):
        c = max(phi[n][t].ub() for t in range(nT))
        phi[n] = [x * (1 / c) for x in phi[n]]
        psi[n] = [x * c for x in psi[n]]
    ok = all(pair(phi[n], psi[k], m) == (1 if n == k else 0) for n in range(N) for k in range(N))
    ok &= all(phi[n][t].n2() <= 1 for n in range(N) for t in range(nT))
    Cp = max(psi[n][t].ub() for n in range(N) for t in range(nT))

    # g_n with <g_n,psi_k> = B[n][k], plus a random part orthogonal to all psi_k
    def noise():
        r = [rq() for _ in range(nT)]
        co = [pair(r, psi[k], m) for k in range(N)]
        return [r[t] - sum((co[k] * phi[k][t] for k in range(N)), Q(0)) for t in range(nT)]
    g = []
    for n in range(N):
        ns = noise()
        g.append([sum((B[n][j] * phi[j][t] for j in range(N)), Q(0)) + ns[t] * Fr(1, 4) for t in range(nT)])
    G = list(product(range(4), repeat=N))
    Z = [[I4[e] for e in z] for z in G]
    ch = lambda e, z: I4[sum(a * b for a, b in zip(e, z)) % 4]
    ex = [(e, [rq() * amp for _ in range(nT)]) for e in extras]
    h = []
    for z in G:
        row = [Q(0)] * nT
        for n in range(N):
            zb = I4[(-z[n]) % 4]
            row = [row[t] + zb * g[n][t] for t in range(nT)]
        for e, q in ex:
            row = [row[t] + ch(e, z) * q[t] for t in range(nT)]
        h.append(row)
    kappa = max(sum((h[a][t].ub() * m[t] for t in range(nT)), Fr(0)) for a in range(len(G)))
    H = [[pair(h[a], psi[k], m) for k in range(N)] for a in range(len(G))]
    beta = [[sum((Z[a][n] * H[a][k] for a in range(len(G))), Q(0)) * Fr(1, len(G)) for k in range(N)]
            for n in range(N)]
    ok &= all(beta[n][k] == B[n][k] for n in range(N) for k in range(N))
    ok &= all(beta[k][k] == 1 for k in range(N))
    eps = 1 / (kappa ** 2 * Cp ** 3)
    if eps_override is not None:   # (I1) must hold for every eps in (0,1]; only (I2) needs the small eps
        eps = eps_override
    ok &= 0 < eps <= 1

    def tau_table(c):
        """tau_c(z,z') depends on (z,z') only through zz' : tau_c(z,z') = T[(e_n+e'_n)_n]."""
        nu = {}
        for d in G:
            v = Fr(1)
            for n in range(N):
                v *= 1 + eps * (c[n] * I4[d[n]]).r
            nu[d] = v
        assert all(v >= 0 for v in nu.values())
        assert sum(nu.values()) == len(G)
        T = {}
        for d in G:
            x = Q(0)
            for om in range(4):
                dd = tuple((di + om) % 4 for di in d)
                x = x + I4[(-om) % 4] * ((nu[dd] - 1) / eps)
            T[d] = x * Fr(1, 2)
        return T

    def rho_coeffs(c):
        """Fourier coefficients of rho_c: only |beta|-|gamma| = 1 mod 4, |alpha| >= 3 survive."""
        out = {}
        for e in product((0, 1, 3), repeat=N):
            a = sum(1 for x in e if x)
            if a < 2:
                continue
            nb, ng = e.count(1), e.count(3)
            if (nb - ng) % 4 != 1:
                continue
            cc = Q(1)
            for n in range(N):
                if e[n] == 1:
                    cc = cc * c[n]
                elif e[n] == 3:
                    cc = cc * c[n].conj()
            out[e] = cc * (-2 * eps ** (a - 1) * Fr(1, 2 ** a))
        return out

    cs = [[theta[n] * phi[n][s] for n in range(N)] for s in range(nT)]
    # h^(d) convolution form: mu(s,t,t') = |G|^{-2} sum_{z,z'} T(zz') h_z(t) h_{z'}(t')
    idx = {z: a for a, z in enumerate(G)}
    mu = {}
    for s in range(nT):
        T = tau_table(cs[s])
        # inner[a][t] = sum_{z'} T(z z') h_{z'}(t)
        inner = []
        for z in G:
            row = [Q(0)] * nT
            for z2 in G:
                tv = T[tuple((x + y) % 4 for x, y in zip(z, z2))]
                hz = h[idx[z2]]
                row = [row[t] + tv * hz[t] for t in range(nT)]
            inner.append(row)
        for t in range(nT):
            for t2 in range(nT):
                x = Q(0)
                for a in range(len(G)):
                    x = x + h[a][t] * inner[a][t2]
                mu[s, t, t2] = x * Fr(1, len(G) ** 2)

    def pmu(f1, f2, f3):
        return sum((mu[s, t, u] * f1[s] * f2[t] * f3[u] * (m[s] * m[t] * m[u])
                    for s in range(nT) for t in range(nT) for u in range(nT)), Q(0))

    # e_k from the Fourier side: E[rho H_k(z) H_k(z')] = sum_e coeff(e) (E[chi_e H_k])^2
    hatH = {}
    for e in product((0, 1, 3), repeat=N):
        for k in range(N):
            hatH[e, k] = sum((ch(e, z) * H[a][k] for a, z in enumerate(G)), Q(0)) * Fr(1, len(G))
    ek = []
    for k in range(N):
        x = Q(0)
        for s in range(nT):
            y = Q(0)
            for e, co in rho_coeffs(cs[s]).items():
                y = y + co * hatH[e, k] * hatH[e, k]
            x = x + psi[k][s] * y * m[s]
        ek.append(x)
    P = [pmu(psi[k], psi[k], psi[k]) for k in range(N)]
    i1 = all(P[k] == theta[k] - ek[k] for k in range(N))
    # general form of the bound: |e_k| <= C' (eps/2) (kappa C')^2, which is 1/2 for the eps of the proof
    i2 = all(ek[k].n2() <= (Cp * eps / 2 * (kappa * Cp) ** 2) ** 2 for k in range(N))
    offd = max(abs(pmu(psi[j], psi[k], psi[l])) for j in range(N) for k in range(N) for l in range(N)
               if not (j == k == l))
    nmu = sum(abs(mu[s, t, u]) * float(m[s] * m[t] * m[u]) for s in range(nT) for t in range(nT) for u in range(nT))
    i4 = nmu <= float(4 * kappa ** 2 / eps)
    # leak for two factors
    leak = [sum((theta[n] * beta[n][k] * beta[n][k] for n in range(N) if n != k), Q(0)) for k in range(N)]
    # final inequality with a_k = |a_k| / theta_k
    i5, tight = True, 0.0
    for _ in range(200):
        aa = [rnd.random() ** 3 for _ in range(N)]
        a = [aa[k] / complex(theta[k].r, theta[k].i) for k in range(N)]
        cv = lambda x: complex(x.r, x.i)
        sup = max(abs(sum(a[k] * cv(psi[k][s]) * cv(psi[k][t]) * cv(psi[k][u]) for k in range(N)))
                  for s in range(nT) for t in range(nT) for u in range(nT))
        val = abs(sum(a[k] * cv(P[k]) for k in range(N)))
        i5 &= (eps_override is not None or 0.5 * sum(aa) <= val * (1 + 1e-12)) and val <= nmu * sup * (1 + 1e-12)
        tight = max(tight, 0.5 * sum(aa) / (nmu * sup))
    print(f"{name}: N={N} |T|={nT} real={real}")
    print(f"   C'={float(Cp):.3f} kappa={float(kappa):.3f} eps={float(eps):.3e}")
    print("   max off-diagonal |beta| =", round(max(abs(beta[n][k]) for n in range(N) for k in range(N) if n != k), 3))
    print("   setup exact (biorthogonal, |phi|<=1, beta as prescribed, diagonal 1):", ok)
    print("   I1 <mu,psi_k^3> = theta_k - e_k exactly:", i1, "  |e_k| =", [f"{abs(x):.2e}" for x in ek])
    print(f"   I2 |e_k| <= C'(eps/2)(kappa C')^2 = {float(Cp*eps/2*(kappa*Cp)**2):.4g} exactly:", i2)
    print(f"   I3 largest non-diagonal pairing |<mu,psi_j x psi_k x psi_l>| = {offd:.3g}")
    print(f"   I4 ||mu||_1 = {nmu:.4g} <= 4 kappa^2/eps = {float(4*kappa**2/eps):.4g}:", i4)
    print("   I5 final chain for 200 random a:", i5, f" (largest ratio (sum|a|/2)/(||mu|| ||Psi||) = {tight:.3g})")
    print("   I6 leak with two factors, |sum_(n!=k) theta_n beta_nk^2| =", [round(abs(x), 2) for x in leak])
    return ok and i1 and i2 and i4 and i5


if __name__ == "__main__":
    allok = True
    q = Q
    allok &= run("A", 2, 4, [[q(1), q(7)], [q(-5), q(1)]], [], [q(1), q(-1)], 1, real=True)
    allok &= run("B", 2, 5, [[q(1), q(3, 4)], [q(-2, 5), q(1)]],
                 [(1, 1), (0, 0), (2, 0), (3, 1), (1, 2)], [q(1), q(0, 1)], 2)
    allok &= run("C", 2, 4, [[q(1), q(0, 9)], [q(9), q(1)]], [(3, 3), (1, 1), (0, 2)],
                 [q(Fr(3, 5), Fr(4, 5)), q(Fr(-5, 13), Fr(12, 13))], 3)
    allok &= run("D", 3, 4, [[q(1), q(3), q(0, -4)], [q(-2, 2), q(1), q(5)], [q(4), q(0, 3), q(1)]],
                 [(1, 1, 1), (3, 3, 1), (1, 3, 3), (0, 0, 0), (2, 1, 0)],
                 [q(1), q(-1), q(0, 1)], 4)
    # variants of D, and a system with N=4, now with eps = 1 and larger extra characters in h_z
    # (e_k only sees bar chi_e in h with |beta|-|gamma| = 1 mod 4, |alpha| >= 3): e_k is not small
    allok &= run("D1", 3, 4, [[q(1), q(3), q(0, -4)], [q(-2, 2), q(1), q(5)], [q(4), q(0, 3), q(1)]],
                 [(1, 1, 1), (3, 3, 1), (1, 3, 3), (0, 0, 0), (2, 1, 0)],
                 [q(1), q(-1), q(0, 1)], 4, eps_override=Fr(1), amp=Fr(4))
    allok &= run("E1", 4, 4, [[q(1), q(2), q(0, 1), q(-1)], [q(1, 1), q(1), q(2), q(0, 2)],
                              [q(-2), q(0, 1), q(1), q(1)], [q(0, -1), q(2), q(1, 2), q(1)]],
                 [(3, 3, 1, 0), (3, 1, 3, 0), (1, 1, 1, 0), (0, 3, 3, 1), (1, 1, 1, 2)],
                 [q(1), q(-1), q(0, 1), q(1)], 5, eps_override=Fr(1), amp=Fr(3))
    print("ALL THEOREM 1 EXACT CHECKS PASSED:", allok)
    sys.exit(0 if allok else 1)
