"""Size of A, kap_2, L_0 and of the solutions of Theorem F when the constants of (P5) are kept (same method as audit5e-kam/scripts/h_constants.py).
(P5) = Theorem 3(iv) of the eigenvalue paper. For M eigenvalues, a finite L_0-regular set with n points, 0<nu<=1/2, |c|>=1 its proof gives
   P(|c.E|<=eta for some M-tuple) <= 2 exp(C' M^{d+1} log(M+1)) (n^b eta)^s,  1/s = 4+9nu, b = 2M+5+4nu(M+5);
C' is not computed in the paper; here C' = 0 (constant ignored), 1, 10.
(G2') for all integer c, |c|_1 <= M = 2J+2 = 2602, with failure probability <= R_m^{-1} for every m >= 1 needs
   kap_2 >= d b (1+log 3/log R_1) + (1/s)(1 + (log #c + log 2 + C' M^{d+1} log(M+1))/log R_1),  R_1 = A L.
The comparison R_{m+2}^C <= rho_m^{-1/1000} of 12.1 at m = 0 with C = 10 kap_2 reads 10^4 kap_2 log(A^2 L) <= L^beta.
The boundary terms need exp(-ell_1/2) <= rho_2^{1900} in (12.4), i.e. R_1^{(1-beta)/2} >= 3800*10^7. Both conditions are used.
|u| is at most about rho_1^{1/2} = exp(-(A L)^beta/2) = exp(-10^7 L^beta/2)."""
from math import lgamma, log, exp, ceil

def logN(j, k):
    lb = lambda n, i: lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1)
    t = [i * log(2) + lb(j, i) + lb(k, i) for i in range(min(j, k) + 1)]
    m = max(t)
    return m + log(sum(exp(x - m) for x in t))

nu = 1 / 90
sinv = 4 + 9 * nu
M = 2602
lc = logN(M, M)
print("M = %d, number of integer vectors c with |c|_1 <= M: 10^%.0f" % (M, lc / log(10)))
print("beta d  log10(A)  M^{d+1}log(M+1) | C'    kap_2     log2(L_0)  log10(R_1)  log10(-log10 |u|)")
for beta in (0.25, 0.5, 0.75, 0.9):
    la = 7 * log(10) / beta
    for d in (1, 2, 3):
        big = M ** (d + 1) * log(M + 1)
        b = 2 * M + 5 + 4 * nu * (M + 5)
        for Cp in (0, 1, 10):
            def kap2(l):
                lr = l + la
                return d * b * (1 + log(3) / lr) + sinv * (1 + (lc + log(2) + Cp * big) / lr)
            ok = lambda l: log(1e4 * kap2(l) * (l + 2 * la)) <= beta * l
            lo, hi = 1., 5000.
            while hi - lo > 1e-4:
                mid = (lo + hi) / 2
                if ok(mid):
                    hi = mid
                else:
                    lo = mid
            hi = max(hi, 2 / (1 - beta) * log(3.8e10) - la)
            print("%.2f %d %8.1f %14.3g    | %3d %10.3g %8.1f %10.1f %12.1f" % (beta, d, la / log(10), big, Cp, kap2(hi), hi / log(2), (hi + la) / log(10), (beta * (hi + la) - log(2 * log(10))) / log(10)))
