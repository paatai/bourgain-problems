"""KILLER check 5 (NUMERICAL): singular-series average behind the pair sieve (C).

For h = 2^k - 2^j (1 <= j < k) the twin-prime singular series is S(h) = 2 C_2 F(k-j), with
F(m) = prod_{p odd prime, p | 2^m - 1} (p-1)/(p-2) = prod_{p: ord_p(2) | m} (p-1)/(p-2).
(C) needs sum_{j != k} S(2^k - 2^j) << n^2, i.e. bounded Cesaro means of F (Romanoff-type lemma),
while F itself is unbounded (so the per-pair bound arXiv (3.4) cannot hold with an absolute constant).
Primes p < P only (truncation changes F(m) by a factor <= (1 + 1/P)^{m / log2 P}).
"""
import numpy as np

P = 10 ** 7
M = 20000


def spf_sieve(N):
    spf = np.zeros(N, dtype=np.int64)
    for p in range(2, N):
        if spf[p] == 0:
            spf[p::p][spf[p::p] == 0] = p
    return spf


def main():
    isp = np.ones(P, dtype=bool)
    isp[:2] = False
    for p in range(2, int(P ** 0.5) + 1):
        if isp[p]:
            isp[p * p::p] = False
    primes = np.nonzero(isp)[0][1:]  # odd primes
    logF = np.zeros(M + 1)
    for p in primes:
        p = int(p)
        # order of 2 mod p: smallest divisor e of p-1 with 2^e = 1
        q = p - 1
        e = q
        m = q
        f = 2
        fac = []
        while f * f <= m:
            if m % f == 0:
                fac.append(f)
                while m % f == 0:
                    m //= f
            f += 1
        if m > 1:
            fac.append(m)
        for r in fac:
            while e % r == 0 and pow(2, e // r, p) == 1:
                e //= r
        if e <= M:
            logF[e::e] += np.log((p - 1) / (p - 2))
    F = np.exp(logF[1:])
    for MM in (10, 100, 1000, 10000, 20000):
        print(f"mean_(m<={MM}) F(m) = {F[:MM].mean():.4f}   max = {F[:MM].max():.4f} "
              f"(at m = {int(np.argmax(F[:MM])) + 1})")
    C2 = 0.6601618158
    for n in (20, 24, 50, 100, 1000, 10000):
        ms = np.arange(1, n - 1)
        pair_avg = np.sum(2 * (n - 1 - ms) * F[ms - 1]) / ((n - 1) * (n - 2))
        print(f"n={n}: average over 1<=j!=k<=n-1 of S(2^k-2^j) = 2C_2 * {pair_avg:.4f} = "
              f"{2 * C2 * pair_avg:.4f};  heuristic ||U Lam||_2^2/n^2 -> (log2 + C_2*avgF)/2 = "
              f"{(np.log(2) + C2 * pair_avg) / 2:.4f}")


if __name__ == '__main__':
    main()
