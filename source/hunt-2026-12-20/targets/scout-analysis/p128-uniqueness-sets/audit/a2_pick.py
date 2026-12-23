"""Audit check A2 (P128, Theorem 2(b), (c) and the printed examples): Nevanlinna-Pick constants in high precision.

If the gaps of E inside an arc (-d, c) are arbitrarily small, only those Phi in J_E survive that are real on this arc.  They are exactly the
functions f(w), f bounded analytic in {Re w > 0} and real on (0,oo), where w^2 = const (z - e^{-id})/(z - e^{ic}) is positive on the arc.
The smallest C such that all data sigma_k in {-1,1} at given points b_1..b_N of the arc are values of such a Phi with |Phi| <= C, Phi(0) = 0, is
   gamma_N = max over sigma of sqrt( lambda_max(B^{-1} A) ),  B = [1/(w_j + conj w_k)],  A = [s_j conj(s_k)/(w_j + conj w_k)]
(Pick's theorem, with the two extra nodes w(0), conj w(0) and the value 0 there).  Expected if Theorem 2 is right:
  * E in [0, pi/2], beta_k = pi/2^k (the sets of p. 102 and p. 120 of Vymenets): gamma_N bounded;
  * E in [0, 1], b_k = (k+1)^{-4}: gamma_N unbounded;
  * two-sided, E in [-pi/64, pi/2], the same beta_k = pi/2^k: gamma_N explodes (the points accumulate inside the arc).
"""
import itertools
import random
import mpmath as mp

random.seed(7)


def slit_map(d, c):
    """w for the complement of the arc from c to 2 pi - d; w > 0 on (-d, c)"""
    a, b = mp.e ** (-1j * d), mp.e ** (1j * c)
    m = lambda z: (z - a) / (z - b)
    k = 1 / m(mp.e ** (1j * (c - d) / 2))
    return lambda z: mp.sqrt(k * m(z))


def gamma(points, d, c, npat=128):
    w = slit_map(d, c)
    W = [mp.mpc(mp.re(w(mp.e ** (1j * x)))) for x in points]
    assert max(abs(mp.im(w(mp.e ** (1j * x)))) for x in points) < mp.mpf(10) ** (-mp.mp.dps + 10)
    W += [w(mp.mpc(0)), mp.conj(w(mp.mpc(0)))]
    n, m = len(W), len(points)
    B = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            B[i, j] = 1 / (W[i] + mp.conj(W[j]))
    Binv = B ** -1
    if 2 ** (m - 1) <= npat:
        pats = [(1,) + p for p in itertools.product((1, -1), repeat=m - 1)]
    else:
        pats = [tuple((-1) ** k for k in range(m)), tuple(1 for _ in range(m)), tuple((-1) ** (k // 2) for k in range(m))]
        pats += [tuple(random.choice((1, -1)) for _ in range(m)) for _ in range(12)]
    best = mp.mpf(0)
    for s in pats:
        # nonzero eigenvalues of B^{-1} D B D, D = diag(s, 0, 0)
        Y = mp.matrix(m, m)
        for i in range(m):
            for j in range(m):
                Y[i, j] = mp.fsum(Binv[i, l] * s[l] * B[l, j] * s[j] for l in range(m))
        v = mp.matrix([mp.mpf(1) + mp.mpf(k) / 7 for k in range(m)])
        lam = mp.mpf(0)
        for it in range(300):
            u = Y * v
            nu = mp.norm(u)
            done = it > 5 and abs(nu - lam) < mp.mpf(10) ** -10 * nu
            lam, v = nu, u / nu
            if done:
                break
        best = max(best, mp.sqrt(lam))
    return best


def table(name, d, c, pts, Ns):
    print("  " + name)
    print("     N       : " + "  ".join("%9d" % N for N in Ns))
    print("     gamma_N : " + "  ".join("%9s" % mp.nstr(gamma(pts[:N], d, c), 6) for N in Ns), flush=True)


mp.mp.dps = 70
print("A2. interpolation constants gamma_N = sup over signs of min |Phi|, Phi real on the arc that carries E, Phi(0) = 0", flush=True)
dy = [mp.pi / 2 ** k for k in range(2, 80)]
table("one-sided, arc (0, pi/2), points pi/4, pi/8, ..., pi/2^(N+1)", mp.mpf(0), mp.pi / 2, dy, (2, 4, 6, 8, 12, 16, 24, 32, 48, 64))
qu = [mp.mpf(k + 1) ** -4 for k in range(1, 40)]
table("one-sided, arc (0, 1), points (k+1)^(-4), k = 1..N", mp.mpf(0), mp.mpf(1), qu, (2, 3, 4, 5, 6, 7, 8, 12, 16, 24))
sq = [mp.mpf(k + 1) ** -2 for k in range(1, 40)]
table("one-sided, arc (0, 1), points (k+1)^(-2), k = 1..N", mp.mpf(0), mp.mpf(1), sq, (2, 3, 4, 5, 6, 7, 8, 12, 16, 24))
mp.mp.dps = 220
table("two-sided, arc (-pi/64, pi/2), points pi/4, ..., pi/2^(N+1)", mp.pi / 64, mp.pi / 2, dy, (2, 3, 4, 5, 6, 7, 8, 12, 16))
