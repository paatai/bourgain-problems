"""Audit check A6 (P128): the two-sided repair of the printed Proposition (Remark D of AUDIT.md, Section 4.6), and point (a) on p. 103 of Vymenets.

Notation: beta_n = pi/2^n, x_j = sin(beta_j/2), n = m_j = ceil((2 log(1/x_j) + log log(1/x_j))/x_j) as printed, M = cot(beta_j/2),
A_i = cot(beta_{j+i}/2), i = 1..n;  x = cot(theta/2);  kappa_b(theta) = cot((beta - theta)/2) = (A x + 1)/(x - A).

Part 1.  R(x) = (1 - T(x) Pi(xi)/(T(xi) Pi(x)))/(x - xi), T(x) = T_n(x/M) (Chebyshev), Pi = prod (x - A_i), t_i = Res_{A_i} R/(A_i^2 + 1).
   Checked: sum_i t_i kappa_{b_{j+i}} -> K_xi/(xi^2 + 1), K_xi(x) = (xi x + 1)/(x - xi), uniformly on |x| <= M (that is on beta_j <= theta <= 2 pi - beta_j)
   if |Im xi| > 1;  sum_i t_i -> 1/(xi^2 + 1);  sum_i |t_i| is much smaller than B_j = sum_k 1/prod_{l != k} |b_k - b_l|.
   The sum is computed from the numbers t_i themselves, in high precision.
Part 2.  The measure of the printed Lemma 3 (p. 89): S_mu(b) = 1, S_mu(w_l) = 0 with cot(omega_l/2) = the zeros of T_{n-1}(x/M).
   Checked: the coefficients have one common complex phase, which is not real in general; so S_mu(b) = 1 does not give P_mu(b) = 1 and
   conjugate P_mu(b) = 0, which is written as (a) on p. 103.
"""
import mpmath as mp


def cheb(n, z):
    """T_n(z) for complex z"""
    r = mp.sqrt(z * z - 1)
    w = z + r if abs(z + r) >= 1 else z - r
    return (w ** n + w ** (-n)) / 2


def part1(j, xi, digits):
    mp.mp.dps = digits
    beta = lambda k: mp.pi / mp.mpf(2) ** k
    x_j = mp.sin(beta(j) / 2)
    n = int(mp.ceil((2 * mp.log(1 / x_j) + mp.log(mp.log(1 / x_j))) / x_j))
    M = mp.cot(beta(j) / 2)
    A = [mp.cot(beta(j + i) / 2) for i in range(1, n + 1)]
    Txi = cheb(n, xi / M)
    t = []
    for i in range(n):
        q = mp.mpf(1)
        for l in range(n):
            if l != i:
                q *= (A[l] - xi) / (A[l] - A[i])
        # Res of R at A_i = - T(A_i) Pi(xi) / ((A_i - xi) T(xi) Pi'(A_i)); the signs of the two products are the same
        t.append(cheb(n, A[i] / M) * q / (Txi * (A[i] ** 2 + 1)))
    K = lambda x: (xi * x + 1) / (x - xi)
    err = mp.mpf(0)
    for s in range(0, 241):
        x = M * mp.cos(mp.pi * mp.mpf(s) / 240)
        v = mp.fsum(t[i] * (A[i] * x + 1) / (x - A[i]) for i in range(n))
        err = max(err, abs(v - K(x) / (xi * xi + 1)))
    b = [mp.expj(beta(j + i)) for i in range(1, n + 1)]
    B = mp.mpf(0)
    for k in range(n):
        q = mp.mpf(1)
        for l in range(n):
            if l != k:
                q /= abs(b[k] - b[l])
        B += q
    st = mp.fsum(t)
    print("  j=%d  m_j=%3d  xi=%-12s max error on beta_j <= theta <= 2 pi - beta_j: %s;  |sum t - 1/(xi^2+1)| = %s;  log10(sum|t|) = %s, log10(B_j) = %s"
          % (j, n, mp.nstr(xi, 3), mp.nstr(err, 3), mp.nstr(abs(st - 1 / (xi * xi + 1)), 3), mp.nstr(mp.log10(mp.fsum(abs(c) for c in t)), 6),
             mp.nstr(mp.log10(B), 6)), flush=True)


def part2(j, b, digits=400):
    mp.mp.dps = digits
    beta = lambda k: mp.pi / mp.mpf(2) ** k
    x_j = mp.sin(beta(j) / 2)
    n = int(mp.ceil((2 * mp.log(1 / x_j) + mp.log(mp.log(1 / x_j))) / x_j))
    M = mp.cot(beta(j) / 2)
    a = [mp.expj(beta(j + i)) for i in range(1, n + 1)]
    y = [M * mp.cos(mp.pi * (2 * l + 1) / (2 * (n - 1))) for l in range(n - 1)]
    w = [mp.expj(2 * mp.acot(v)) for v in y]
    N = mp.matrix(n, n)
    for k in range(n):
        N[0, k] = (a[k] + b) / (a[k] - b) / (2 * mp.pi)
        for l in range(n - 1):
            N[l + 1, k] = (a[k] + w[l]) / (a[k] - w[l]) / (2 * mp.pi)
    r = mp.matrix(n, 1)
    r[0] = 1
    c = mp.lu_solve(N, r)
    ph = [mp.arg(c[k] / c[0]) for k in range(n)]
    dev = max(min(abs(p), abs(abs(p) - mp.pi)) for p in ph)
    P = mp.fsum(c[k] * mp.re((a[k] + b) / (a[k] - b)) for k in range(n)) / (2 * mp.pi)
    Q = mp.fsum(c[k] * mp.im((a[k] + b) / (a[k] - b)) for k in range(n)) / (2 * mp.pi)
    phi = 1j * (b + 1) / (b - 1)
    print("  j=%d  n=%3d  b=%-16s Re phi(b)^2 = %s (<= -1);  phases equal mod pi up to %s;  P_mu(b) = %s, conjugate P_mu(b) = %s"
          % (j, n, mp.nstr(b, 3), mp.nstr(mp.re(phi * phi), 4), mp.nstr(dev, 2), mp.nstr(P, 5), mp.nstr(Q, 5)), flush=True)


print("A6, part 1: approximation of the kernel K_xi/(xi^2+1) by combinations of kappa_{b_k}, k = j+1..j+m_j")
for xi in (mp.mpc(0, -2), mp.mpc(0.5, -1.5)):
    for j, d in ((2, 200), (3, 400), (4, 1500), (5, 7500)):
        part1(j, xi, d)
print("A6, part 2: the measure of the printed Lemma 3")
for b in (mp.mpc(0, 0), mp.mpc(0.2, 0), mp.mpc(0.2, 0.1), mp.mpc(0.3, -0.2)):
    part2(3, b)
