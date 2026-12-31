"""(1) case (b): #{n in {-1,0,1}^m : |n| lambda_m(|n|) < b} <= 1 + b e^{1.7 b} for many (m,b);
(2) case (a)(i): sum_{i<=k} C(p,i) 4^i <= (4 e p/k)^k;
(3) the size of the Fourier coefficients of N^t for random fibres in Z (with psi, and with a polynomial psi~), together with
    the value of the mean of int p^t N^t: a sanity check of the mechanism of Section 2;
(4) examples: (i) many translates which are not disjoint; (ii) K = 2 is not enough in (1.1) for a Sidon set;
    (iii) [BW], Remark 1: about log N/(K log 3) rich intervals for a quasi-independent set."""
import math, itertools
import numpy as np
from math import comb
from qlib import q_exact, is_qi
rng = np.random.default_rng(1)

# (1)
for m in [1, 2, 3, 5, 10, 50, 10 ** 3, 10 ** 6, 10 ** 12]:
    for b in [0.5, 1, 1.5, 2, 3, 5, 8, 13, 21, 34, 55]:
        c = 1
        for j in range(1, min(m, int(b)) + 1):
            if j * (1 + math.log(m / j)) < b:
                c += 2 ** j * comb(m, j)
        assert c <= 1 + b * math.exp(1.7 * b), (m, b, c)
print('(1) ok')
# (2)
for p in range(1, 400):
    for k in range(1, p + 1, max(1, p // 37)):
        s = sum(comb(p, i) * 4 ** i for i in range(k + 1))
        assert math.log(s) <= k * math.log(4 * math.e * p / k) + 1e-9
print('(2) ok')

# (3)
def mechanism(d, m, N, seed):
    rng = np.random.default_rng(seed)
    x = [4 * N * 3 ** i for i in range(m)]
    size = 1
    while size < 2.6 * (sum(x) + 40 * N):
        size *= 2
    H = [rng.choice(N, d, replace=False) for _ in range(m)]
    S = []
    for i in range(m):
        c = np.zeros(size, complex)
        c[H[i]] = np.exp(2j * np.pi * rng.random(d)) / np.sqrt(d)
        S.append(np.fft.ifft(c) * size)
    tt = np.linspace(0, d, 20001)
    psi = [s / np.maximum(1, np.abs(s)) for s in S]
    t = np.exp(2j * np.pi * rng.random(m))
    grid = np.arange(size)
    Nt = np.ones(size)
    for i in range(m):
        Nt *= 1 + 0.25 * np.real(t[i] * np.exp(2j * np.pi * ((x[i] * grid) % size) / size) * psi[i])
    c = np.fft.fft(Nt) / size
    mean = np.sqrt(d) / 8 * sum(np.mean(np.minimum(np.abs(s), np.abs(s) ** 2)) for s in S)
    return abs(c[0]), np.max(np.abs(c[1:])), mean / (np.sqrt(d) * m)


for d in (16, 64, 256):
    r = mechanism(d, 5, 4096, d)
    print(f'(3) d={d:4d}, |X|=5: hat N(0)={r[0]:.6f}, max_(chi!=0)|hat N|={r[1]:.4f} (0.12/sqrt d={0.12/math.sqrt(d):.4f}), '
          f'mean of int p N / (sqrt d |X|)={r[2]:.4f} (>= 1/40={1/40})')

# (4)(i)
K, N = 5, 1000
Lam = set(range(1, K + 1)) | {10 ** i for i in range(4, 60)}
rich = [y for y in range(-N, K + 2) if sum(1 for a in range(1, K + 1) if y <= a < y + N) >= K]
print(f'(4)(i) Lambda = {{1..{K}}} u {{10^i}} (Sidon), H=[0,{N}): {len(rich)} translates contain >= {K} elements; (log N)^2 = {math.log(N)**2:.1f}')
# (4)(ii) graph example: Lambda = {x_ab + h_a, x_ab + h_b : a<b<=s} in a free abelian group
for s in (3, 4, 5):
    pairs = list(itertools.combinations(range(s), 2))
    dim = len(pairs) + s
    unit = lambda i: tuple(int(j == i) for j in range(dim))
    add = lambda u, v: tuple(a + b for a, b in zip(u, v))
    Hs = [unit(len(pairs) + a) for a in range(s)]
    Ls = [add(unit(i), Hs[a]) for i, pr in enumerate(pairs) for a in pr]
    # one element for each pair is a quasi-independent set, so q(A) >= |A|/2 for every finite A in Lambda
    assert is_qi([add(unit(i), Hs[pr[0]]) for i, pr in enumerate(pairs)], (None,) * dim)
    print(f'(4)(ii) s={s}: |Lambda_s|={len(Ls)}, q(Y)={len(pairs)}, q(H)={s}, every x in Y has 2 elements of Lambda in x+H')
# (4)(iii)
for (m, k) in [(12, 3), (24, 3), (24, 6)]:
    l = m // k
    Nn = 3 ** m
    L3 = [3 ** (m + i) + 3 ** ((i - 1) * k + j - 1) for i in range(1, l + 1) for j in range(1, k + 1)]
    cnt = {}
    for z in L3:
        cnt[z // Nn] = cnt.get(z // Nn, 0) + 1
    print(f'(4)(iii) N=3^{m}, K={k}: {sum(1 for v in cnt.values() if v >= k)} rich intervals, log N/(K log 3) = {m / k:.1f}')
print('ALL OK')
