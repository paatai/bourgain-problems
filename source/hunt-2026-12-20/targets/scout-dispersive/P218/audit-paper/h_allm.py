"""Section 4.4 of the paper (Theorem 3(ii), all m at once): is there ONE constant A for all m, M, g?
All constants that the text calls C (sans serif: independent of m) are replaced by one number K, and mu by a small number.
With  Z = m^{d+1}log(m+1) + m log(2M) + log(1/g),  eta = e^{-AZ},  zeta = eta/(4 W1 m M),  R = ceil(A^2 Z),
      n = (2M+2R+1)^d,  log u = -K m^{d+1}log(m+1) - m log 2 - log M + log g
the three bounds of the proof
  (1) K M^d zeta^{-2} e^{-mu R/2},   (2) K n^2 zeta,   (4) (3M)^m e^{K m^{d+1}} n^{4m+15} u^{-8} 2 eta
must be <= e^{-Z} for all m >= 1, M in {1,2,4,...}, g in (0,1], as soon as A >= A_0(K,mu,d).  Logs are compared.
Also: L_0 <= K m^{d+1} <= R, zeta <= 1/4, and the final conversion with C = 3A+8.
"""
import math

W1 = 5.0


def slack(m, lM, lg, A, K, mu, d):
    """max over (1),(2),(4) of (log of the bound + Z)/Z; negative = fine"""
    lM2 = lM + math.log(2)
    Z = m ** (d + 1) * math.log(m + 1) + m * lM2 + lg
    leta = -A * Z
    lzeta = leta - math.log(4 * W1 * m) - lM
    R = A * A * Z                                         # ceil only helps in (1); add 1 in n
    ln = d * (math.log(2) + max(lM, math.log(R + 1.5)) + math.log(2))       # n <= (2M+2R+3)^d
    lu = -K * m ** (d + 1) * math.log(m + 1) - m * math.log(2) - lM - lg
    b1 = math.log(K) + d * lM - 2 * lzeta - mu * R / 2
    b2 = math.log(K) + 2 * ln + lzeta
    b4 = m * (math.log(3) + lM) + K * m ** (d + 1) + (4 * m + 15) * ln - 8 * lu + math.log(2) + leta
    okL = K * m ** (d + 1) <= R
    okz = lzeta <= math.log(0.25)
    return max(b1, b2, b4) / Z + 1, okL and okz


ms = [1, 2, 3, 4, 5, 7, 10, 20, 50, 100, 1000, 10 ** 4, 10 ** 6]
lMs = [j * math.log(2) for j in (0, 1, 2, 5, 10, 30, 100, 1000, 10 ** 5)]
lgs = [0.0, 0.1, 1.0, 10.0, 100.0, 1e4, 1e7]
for d in (1, 2, 3):
    for K in (2.0, 20.0, 200.0):
        for mu in (1.0, 0.01):
            A = 1.0
            hist = []
            while True:
                w = max(slack(m, lM, lg, A, K, mu, d) for m in ms for lM in lMs for lg in lgs)
                ok = all(slack(m, lM, lg, A, K, mu, d)[1] and slack(m, lM, lg, A, K, mu, d)[0] <= 0 for m in ms for lM in lMs for lg in lgs)
                if ok:
                    break
                A *= 2
                if A > 1e12:
                    print("NO A FOUND", d, K, mu)
                    break
            # monotone: larger A must work too
            mono = all(slack(m, lM, lg, A * t, K, mu, d)[1] and slack(m, lM, lg, A * t, K, mu, d)[0] <= 0
                       for t in (2, 10, 1e3, 1e6) for m in ms for lM in lMs for lg in lgs)
            print(f"d={d} K={K:5.0f} mu={mu:<5}: A = {A:.0f} works for all tested (m,M,g); larger A too: {mono}")

# final conversion: e^{-AZ} >= g^A e^{-3A m^{d+1}log(m+1)} (|k|(1+X))^{-Am} with M = smallest power of 2 >= max(|k|,X)
bad = 0
for d in (1, 2, 3):
    for m in (1, 2, 3, 10, 50):
        for k in (1, 2, 3, 17, 1000):
            for X in (0, 1, 2, 5, 63, 64, 65, 10 ** 6):
                M = 1
                while M < max(k, X):
                    M *= 2
                bad += 2 * M > 4 * k * (1 + X)
                a = m ** (d + 1) * math.log(m + 1) + m * math.log(2 * M)
                b = 3 * m ** (d + 1) * math.log(m + 1) + m * math.log(k * (1 + X))
                bad += a > b + 1e-9
print("conversion of e^{-AZ} into the form (1.4): violations", bad)
# e^{-Z} <= (2M)^{-m} g <= 2^{-m} M^{-1} g is immediate from Z >= m log(2M) + log(1/g) and M^m >= M.
