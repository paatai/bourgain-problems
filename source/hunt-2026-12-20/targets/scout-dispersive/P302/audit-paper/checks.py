# AI-generated helper of the referee (audit of the paper on P302, 22 December 2026).
# Small exact checks of the arithmetic in Section 5 and of the last limit in Section 6.
# One core, no input files. Output: checks.txt
import os
os.environ["OMP_NUM_THREADS"] = "1"
import itertools, math
import numpy as np

def primes(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p**0.5) + 1))]

print("1. #{k in F_p^3 : |k|^2 = -1} against p^2 + p (paper, d = 3)")
for p in [3, 5, 7, 11, 13, 17, 19, 23]:
    sq = np.zeros(p, dtype=np.int64)
    for x in range(p):
        sq[x * x % p] += 1
    two = np.array([sum(sq[a] * sq[(b - a) % p] for a in range(p)) for b in range(p)])
    n = sum(int(two[a]) * int(sq[(-1 - a) % p]) for a in range(p))
    print(f"   p={p:2d}: {n} {p*p+p} {'OK' if n == p*p+p else 'WRONG'}")

print("2. Lemma 10 and (5.3): sum over the cone S_p, direct summation")
rng = np.random.default_rng(1)
for d, p in [(4, 5), (4, 13), (6, 5)]:
    grid = np.array(list(itertools.product(range(p), repeat=d)), dtype=np.int64)
    S = grid[(grid**2).sum(1) % p == 0]
    formula0 = p**(d//2 - 1) * (p - 1) + p**(d - 1)
    worst = None
    ks = [np.zeros(d, dtype=np.int64)] + [S[i] for i in rng.choice(len(S), size=40, replace=False)]
    err = 0.0
    for k in ks:
        s = np.exp(2j * np.pi * ((S @ k) % p) / p).sum()
        f = p**(d//2 - 1) * (p - 1) + (p**(d - 1) if (k % p == 0).all() else 0)
        err = max(err, abs(s - f))
        star = s.real - 1
        worst = star if worst is None else min(worst, star)
    print(f"   d={d} p={p}: |S_p|={len(S)} formula {formula0}, bounds p^(d-1)={p**(d-1)} <= |S_p| <= {2*p**(d-1)}: "
          f"{p**(d-1) <= len(S) <= 2*p**(d-1)}; max error {err:.1e}; min over S_p^* sum {worst:.3f} >= p^(d/2)/2 = {p**(d/2)/2}")
# odd d: the sum over S_p vanishes for k not 0 (sentence in Section 1.5)
d, p = 5, 5
grid = np.array(list(itertools.product(range(p), repeat=d)), dtype=np.int64)
S = grid[(grid**2).sum(1) % p == 0]
m = max(abs(np.exp(2j * np.pi * ((S @ k) % p) / p).sum()) for k in S[1:200])
print(f"   d=5 p=5 (odd d): max |sum over S_p| for 199 vectors k != 0 with |k|^2 = 0: {m:.1e}")

def theta_power(d, L):
    """r_d(n) for 0 <= n <= L, exact integers"""
    r = [0] * (L + 1)
    th = [0] * (L + 1)
    j = 0
    while j * j <= L:
        th[j * j] = 1 if j == 0 else 2
        j += 1
    nz = [i for i in range(L + 1) if th[i]]
    r[0] = 1
    for _ in range(d):
        new = [0] * (L + 1)
        for i in nz:
            t = th[i]
            for n in range(i, L + 1):
                new[n] += t * r[n - i]
        r = new
    return r

print("3. r_d(n)/n^(d/2-1): square n and all n (extra question: for d >= 5 no sphere is poor)")
L = 1600
for d in [4, 5, 6, 8]:
    r = theta_power(d, L)
    allq = [r[n] / n**(d / 2 - 1) for n in range(1, L + 1)]
    sqq = [r[m * m] / (m * m)**(d / 2 - 1) for m in range(1, 41)]
    print(f"   d={d}: all n <= {L}: min {min(allq):.3f} max {max(allq):.3f};  n = m^2, m <= 40: min {min(sqq):.3f} max {max(sqq):.3f}")
def sigma(n):
    s = 1
    for p in primes(200):
        e = 0
        while n % p == 0:
            n //= p; e += 1
        s *= (p**(e + 1) - 1) // (p - 1)
    assert n == 1
    return s
R = 1
print("   d=4, R = product of the odd primes <= y: r_4(R^2)/R^2 = 8 sigma(R^2)/R^2")
for p in primes(199)[1:]:
    R *= p
    if p in (3, 7, 13, 31, 61, 127, 199):
        print(f"      y={p:3d}: {8 * sigma(R * R) / R**2:.3f}")
print("   d=4, R = 2^k: r_4(R^2)/R^2 = 24/4^k, for k = 1..5:", [24 / 4**k for k in range(1, 6)])

print("4. last limit in Theorem 4: discrete W^{s,r} norm (periodic grid, d = 1 and d = 2)")
def norm_sr(V, s, r):
    d = V.ndim; n = V.shape[0]
    tot = (np.abs(V)**r).mean()
    for sh in itertools.product(range(n), repeat=d):
        if not any(sh): continue
        dist = math.sqrt(sum(min(a, n - a)**2 for a in sh)) * 2 * math.pi / n
        tot += (np.abs(V - np.roll(V, sh, axis=tuple(range(d))))**r).mean() / dist**(d + s * r) / n**d
    return tot**(1 / r)
def conv(V, K):
    return np.real(np.fft.ifftn(np.fft.fftn(V) * np.fft.fftn(K)))
for d, n in [(1, 128), (2, 20)]:
    r = (d + 2) / 2
    lo, hi = 9.0, 0.0
    for trial in range(60):
        V = rng.standard_cauchy(size=(n,) * d) if trial % 2 else rng.normal(size=(n,) * d)
        K = rng.random(size=(n,) * d)**8; K /= K.sum()
        a = 10.0**rng.uniform(-4, 0)
        K = a * K; K[(0,) * d] += 1 - a                       # nonnegative, integral 1, close to a delta for small a
        s = rng.uniform(0.05, 0.95)
        q = norm_sr(conv(V, K), s, r) / norm_sr(V, s, r)
        lo, hi = min(lo, q), max(hi, q)
    print(f"   d={d}: ratio ||rho*V||/||V|| over 60 random nonnegative kernels of integral 1: between {lo:.4f} and {hi:.6f} (<= 1: {hi <= 1 + 1e-12})")
print("5. constants: cos(1) =", round(math.cos(1), 4), "> 1/2, cos(1/2) =", round(math.cos(.5), 4), "> 1/2")
