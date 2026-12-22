# Audit of the paper p027 (version sha256 6de5c0cf...): Lemma 6, Remark 7(2), numbers of Section 4.
# Exact rational arithmetic, except for ||rho||_1 (FFT) and the logarithms (mpmath, 40 digits).
# Written by the auditing agent. The proof in the paper does not use any computation.
from fractions import Fraction as Fr
from itertools import product
from math import comb, isqrt, ceil
import numpy as np
import mpmath as mp

mp.mp.dps = 40


def I_exact(p, nu):
    """I_p = int (sin y)^p dmu(y), dmu = sin(nu y) F_nu(y) dy / 2 pi, straight from the definition.
    All functions are written as finite Fourier series with coefficients in Q(i); mean value of the product."""
    # (sin y)^p = (2i)^{-p} sum_r C(p,r) (-1)^r e^{i(p-2r)y}
    # sin(nu y) = (e^{i nu y} - e^{-i nu y})/(2i)
    # total factor (2i)^{-(p+1)} times an integer combination of values of the Fejer coefficients
    def fej(k):
        return max(Fr(0), 1 - Fr(abs(k), nu))
    s = Fr(0)
    for r in range(p + 1):
        c = comb(p, r) * (-1) ** r
        k = p - 2 * r
        s += c * (fej(-(k + nu)) - fej(-(k - nu)))
    # multiply by (2i)^{-(p+1)}: real iff p+1 even; for p+1 odd s must vanish (parity)
    if (p + 1) % 2:
        assert s == 0
        return Fr(0)
    return s * Fr(1, 2 ** (p + 1)) * (-1) ** ((p + 1) // 2)   # 1/i^{2l} = (-1)^l


def smallest_nu(n):
    nu = 1
    while 4 ** nu < n:       # 2^{-nu} <= n^{-1/2}  <=>  4^nu >= n
        nu += 1
    return nu


print("Lemma 6, exact. n, nu, all assertions, max_{k not -4^j} |coef| * sqrt(n), degree < N/3, ||rho||_1 (numerical)")
for n in range(1, 10):
    nu = smallest_nu(n)
    N = 4 ** (n + 1)
    I = [I_exact(p, nu) for p in range(n + 1)]
    assert I[0] == 0 and I[1] == Fr(1, 2 * nu)
    assert all(I[p] == 0 for p in range(2, min(nu, n) + 1))
    assert all(abs(I[p]) <= 1 for p in range(n + 1))
    coef = {}
    for e in product((-1, 0, 1), repeat=n):
        k = sum(ej * 4 ** (j + 1) for j, ej in enumerate(e))
        assert k not in coef
        sig, a = sum(e), sum(map(abs, e))
        coef[k] = Fr(2) * Fr(1, 2 ** a) * I[a] if sig == -1 else Fr(0)
    main = {-4 ** j for j in range(1, n + 1)}
    assert all(coef[k] == Fr(1, 2 * nu) for k in main)
    assert coef[0] == 0
    others = [abs(v) for k, v in coef.items() if k not in main]
    mx = max(others)
    assert mx * mx * n <= 1                              # |coef| <= n^{-1/2}
    assert 3 * max(abs(k) for k in coef) < N
    assert nu <= 1 + mp.log(n)
    if n <= 7:
        L = 8 * N
        a = np.zeros(L, complex)
        for k, v in coef.items():
            a[k % L] = float(v)
        l1 = np.abs(np.fft.ifft(a) * L).mean()
        assert l1 <= 2
        l1s = "%.4f" % l1
    else:
        l1s = "-"
    print(n, nu, "ok", "%.4f" % (float(mx) * n ** 0.5), "ok", l1s)

print("\nnu <= 1 + log n for all n < 5000 and at the critical points n = 4^l + 1, l <= 200:")
ok = all(smallest_nu(n) <= 1 + np.log(n) + 1e-12 for n in range(1, 5000)) \
    and all(l + 1 <= 1 + mp.log(mp.mpf(4) ** l + 1) for l in range(0, 201))
print(ok)

print("\nThe integrals I_p for nu = 1..8, p <= 40: I_1 = 1/(2nu), I_p = 0 for p = 0 and 2 <= p <= nu, |I_p| <= 1")
for nu in range(1, 9):
    v = [I_exact(p, nu) for p in range(41)]
    assert v[0] == 0 and v[1] == Fr(1, 2 * nu) and all(x == 0 for x in v[2:nu + 1]) and max(map(abs, v)) <= 1
    # total variation of mu, numerically
    y = (np.arange(1 << 16) + 0.5) * 2 * np.pi / (1 << 16)
    F = np.ones_like(y) + 2 * sum((1 - k / nu) * np.cos(k * y) for k in range(1, nu))
    tv = np.abs(np.sin(nu * y) * F).mean()
    assert F.min() > -1e-9 and tv <= 1
    print(nu, "ok; max_{p>nu} |I_p| = %.5f, total variation of mu = %.5f" % (max(float(abs(x)) for x in v[nu + 1:]), tv))

print("\nRemark 7(2), first function (sin y replaced by a, no integral over y), and second function (two Riesz products)")
for n in range(1, 9):
    for a in (Fr(1), Fr(1, 2), Fr(1, 3)):
        for e in product((-1, 0, 1), repeat=n):
            s, ab = sum(e), sum(map(abs, e))
            if s == -1:
                c = 2 * (a / 2) ** ab
                assert (c == a) if ab == 1 else (ab >= 3 and c <= 2 * (a / 2) ** 3)
            if ab:
                # 1 - i prod(-i e_j) as Gaussian rational
                z = (1, 0)
                for ej in e:
                    if ej:
                        z = (z[1] * ej, -z[0] * ej)      # multiply by -i e_j
                w = (1 + z[1], -z[0])                    # 1 - i z
                c2 = ((a / 2) ** ab) ** 2 * (w[0] ** 2 + w[1] ** 2)
                if ab == 1:
                    ej = s
                    assert (w == (0, 0)) if ej == 1 else (w == (2, 0))
                else:
                    assert c2 <= (a * a / 2) ** 2
print("ok for n = 1..8, a = 1, 1/2, 1/3")
print("conditions (3.1): a^3/4 <= 2 n^{-1/2} for a = n^{-1/6}: 1/4 <= 2; a^2/2 <= 4 n^{-1/2} for a = n^{-1/4}: 1/2 <= 4")

print("\nSection 4. Smallest n0 with sqrt(n) >= 16(1+log n) for all n >= n0:")
f = lambda n: mp.sqrt(n) - 16 * (1 + mp.log(n))
lo, hi = 1024, 10 ** 6            # f is increasing for n >= 1024: derivative 1/(2 sqrt n) - 16/n > 0 iff n > 1024
assert f(lo) < 0 < f(hi)
while hi - lo > 1:
    mid = (lo + hi) // 2
    if f(mid) >= 0:
        hi = mid
    else:
        lo = mid
n0 = hi
print("n0 =", n0, " f(n0-1) =", mp.nstr(f(n0 - 1), 5), " f(n0) =", mp.nstr(f(n0), 5))
print("log d >= (n+1) log 4 >= n and log(n+1) + (n+2) log 4 <= 2n: first n from which the second holds:",
      next(n for n in range(1, 100) if all(mp.log(k + 1) + (k + 2) * mp.log(4) <= 2 * k for k in range(n, 400))))
print("chain at n = n0, 10^5, 10^8, 10^20: (4.2)/(42 sqrt(1+log n)), n^{1/2}/(168 (1+log n)^{3/2}), bound with log d at both ends")
for n in (n0, 10 ** 5, 10 ** 8, 10 ** 20):
    n = mp.mpf(n)
    a = (mp.sqrt(n) / (2 * (1 + mp.log(n))) - 4) / (42 * mp.sqrt(1 + mp.log(n)))
    b = mp.sqrt(n) / (168 * (1 + mp.log(n)) ** 1.5)
    out = []
    for logd in (mp.log(n) + (n + 1) * mp.log(4), mp.log(n + 1) + (n + 2) * mp.log(4)):
        c = mp.sqrt(logd / 2) / (168 * (1 + mp.log(logd)) ** 1.5)
        assert a >= b * (1 - mp.mpf(10) ** -30) and b >= c
        out.append(mp.nstr(c, 6))
    print("n = %s:" % mp.nstr(n, 8), mp.nstr(a, 6), ">=", mp.nstr(b, 6), ">=", out)
print("constants: sqrt(48) =", mp.nstr(mp.sqrt(48), 6), "<= 7;  50 e^{-5} =", mp.nstr(50 * mp.e ** -5, 6), "< 1;  4 tau = 48 + 8 log n <= 48(1+log n)")
print("first n at which (3.5) says ||V|| > 0:", next(n for n in range(2, 10 ** 6) if n ** 0.5 / (2 * (1 + np.log(n))) > 4),
      "; first power of 10 at which the bound for ||U|| in Section 4 exceeds 1 = ||u_d||:",
      next("10^%d" % k for k in range(1, 60) if mp.sqrt(mp.mpf(10) ** k) / (168 * (1 + k * mp.log(10)) ** 1.5) > 1))
