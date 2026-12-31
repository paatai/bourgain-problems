"""Scalar inequalities used in Sections 0, 2 and 3 (interval arithmetic where a strict inequality is close)."""
import sys, math
sys.path.insert(0, __file__.rsplit('/checks/', 1)[0] + '/pylib')
from mpmath import iv, mp, mpf
iv.dps = 40
mp.dps = 40
ok = True


def lt(name, a, b):
    global ok
    a, b = iv.mpf(a), iv.mpf(b)
    good = a.b < b.a
    ok &= bool(good)
    print(('ok   ' if good else 'FAIL ') + name, mp.nstr(mpf(a.b), 8), '<', mp.nstr(mpf(b.a), 8))


F = lambda p, q=1: iv.mpf(p) / iv.mpf(q)
# (2.5): sup_{e>=1} e 2^-e = 1/2, eta <= delta/6
assert max(e / 2 ** e for e in range(1, 60)) == 0.5
# sum over p
lt('exp(0.07)/2 < 0.54', iv.exp(F(7, 100)) / 2, F(54, 100))
lt('5/12*0.54/0.46 < 1', F(5, 12) * F(54, 46), 1)
# case (b)
lt('log2 + 1 < 1.7', iv.log(2) + 1, F(17, 10))
lt('2.7/100 < 0.03', F(27, 1000), F(3, 100))
for i in range(1, 4000):
    b = i / 100
    assert 1 + b * math.exp(1.7 * b) <= math.exp(2.7 * b)
# contradiction at the end of Section 2
assert F(1, 8) * (F(1, 4) - F(1, 20)) in F(1, 40) + iv.mpf([-1e-30, 1e-30])
lt('(1/50) sqrt(16/15) < 1/48', iv.sqrt(F(16, 15)) / 50, F(1, 48))
lt('1/48 < 1/40', F(1, 48), F(1, 40))
# random choice of the fibres
lt('e/8 < 1/e', iv.exp(1) / 8, iv.exp(-1))
# Lemma 3.2
lt('1/50 < 1/(4e^2) - 1/100', F(1, 50), 1 / (4 * iv.exp(2)) - F(1, 100))
# Prop 3.3: Chebyshev with p=1/8
assert (7 / 64) * 256 == 28 and 28 / 64 < 0.5
# Corollary 3
for m in range(1, 200001):
    a = math.ceil(math.log(1 + math.log(m), 3) - 1e-12) if m > 1 else 0
    assert a <= m / 2, m
for i in range(1, 60):
    assert 2 * 3 ** (i - 1) > i
# (0.1): u = ceil(k/q) <= 2k/q for k>q and 1+ceil(log2 u) <= 3+log2(k/q)
for q in range(1, 60):
    for k in range(q + 1, 40 * q):
        u = -(-k // q)
        assert u * q <= 2 * k and u * q >= k
        clog = (u - 1).bit_length()          # ceil(log2 u)
        assert 2 ** (clog + 1 - 3) * q <= k, (q, k)
# Example: sup_{u>=1} (1+log u)/sqrt(u) = 2/sqrt(e) < 2; central binomials
lt('2/sqrt(e) < 2', 2 / iv.sqrt(iv.exp(1)), 2)
lt('log3/20 < 0.056', iv.log(3) / 20, F(56, 1000))
lt('0.071 < 1/14', F(71, 1000), F(1, 14))
from math import comb
for j in range(1, 1500):
    c = comb(j, j // 2)
    assert 2 * c <= 2 ** j                       # <= 1/2
    assert c * c * j <= 4 ** j                   # <= j^(-1/2)
print('ALL OK' if ok else 'SOMETHING FAILED')
