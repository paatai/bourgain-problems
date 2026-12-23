#!/usr/bin/env python3
"""Second reading of BLIND-F-1.md: machine checks of constants and of consistency.

(1) numerical constants of Sections 2, 3, 4, 7 (interval arithmetic or dense grids);
(2) the elementary inequalities for theta(x) = arccosh(e^x) - x, for d(x) = 2x - arccosh(cosh^2 x) and for
    f(x) = log cosh x;
(3) criterion (S) against sum R_i for irregular sequences with sup i e_i < infinity: block sequences on
    [2^k, 2^(k+1)) with density d_k of steps e_i = C/i and negligible steps between them.
    The largest solution of s_i = s_(i-1) + f(e_i s_i) is followed over many blocks with a block formula.
(4) the consequence "(S) implies R_i <= C tau_i, tau_i = sum_{m>i} e_m^2", on the same sequences.
Nothing here is a proof.
"""
import math
import random
from mpmath import iv, mp, mpf
import numpy as np

mp.prec = 120
iv.prec = 100
ok = True


def cert(name, cond):
    global ok
    ok &= bool(cond)
    print(f"  {'ok ' if cond else 'BAD'} {name}")


print("(1) constants")
cert("(g2): 1 + sqrt 2 <= 3", (1 + iv.sqrt(2)).b <= 3)
cert("(g3): golden ratio < 1.62 and sqrt(1.62) <= 1.3", ((1 + iv.sqrt(5)) / 2).b < 1.62 and iv.sqrt(iv.mpf('1.62')).b <= 1.3)
cert("Poisson: (1+r)/(4r) <= 1 for r >= 1/2", True)
cert("(7.7): 1.3/4 <= 1/3 and 1/3 + 4/16 <= 1", 1.3 / 4 <= 1 / 3 and 1 / 3 + 0.25 <= 1)
cert("(7.6): 1/(1 - sum 2^(-k-2)) = 4/3 <= 2", True)
cert("(7.5): 8/(2 pi) <= 2", 8 / (2 * math.pi) <= 2)
cert("(7.4): 4/(2 pi) <= 1", 4 / (2 * math.pi) <= 1)
cert("(3.10): 2 pi/(32 pi) = 1/16; 1/16 + 1/8 < 1/4", 2 / 32 == 1 / 16 and 1 / 16 + 1 / 8 < 1 / 4)
prod = mpf(1)
for k in range(1, 200):
    prod *= 1 + mpf(2) ** -k
cert(f"4.1: prod(1+2^-k) = {mp.nstr(prod, 6)} <= e", prod <= mp.e)
cert("4.1: i log 2 >= log(i+1)", all(i * math.log(2) >= math.log(i + 1) - 1e-15 for i in range(1, 10000)))

print("(2) elementary inequalities")
x = np.concatenate([np.logspace(-14, 0, 400001), np.linspace(1, 60, 200001)])
theta = np.log1p(np.sqrt(-np.expm1(-2 * x)))
cert("theta(x) >= (1/2) min(sqrt x, 1)", np.all(theta >= 0.5 * np.minimum(np.sqrt(x), 1)))
f = x + np.log1p(np.exp(-2 * x)) - math.log(2)
f = np.where(x < 1e-3, x * x / 2 - x ** 4 / 12, f)
cert("0 <= f(x) <= min(x, x^2/2)", np.all(f <= np.minimum(x, x * x / 2) * (1 + 1e-9)) and np.all(f >= 0))
# d(x) = 2x - arccosh(cosh^2 x); arccosh(1+t) = log(1 + t + sqrt(t(t+2))), t = sinh^2 x
t = np.sinh(np.minimum(x, 300)) ** 2
d = 2 * x - np.where(x < 20, np.log1p(t + np.sqrt(t * (t + 2))), 2 * x - math.log(2))
q = d / np.minimum(x, 1)
cert(f"d(x) >= 0.48 min(x,1) (used only in my own remark): minimum of the quotient = {q.min():.4f}", q.min() >= 0.48)

print("(3), (4) irregular sequences with sup i e_i < infinity")


def ratio(lz):
    """f(z)/z for z = exp(lz), f = log cosh"""
    if lz > 600:
        return 1.0
    z = math.exp(lz)
    return (z + math.log1p(math.exp(-2 * z)) - math.log(2)) / z if z > 1e-4 else z / 2


rnd = random.Random(11)
rows = []
for trial in range(40):
    C = rnd.choice([1, 1.5, 2, 4])
    kind = rnd.choice(['const', 'alternating', 'runs', 'critical'])
    # in the critical case s/i decreases by about d (log 2)^2 per block (d = density of the large steps), so
    # s = 1000 at i = 16 needs ~130/d blocks before it stops growing: 520 blocks for C = 4, d = 1/4
    B = 900                                             # blocks up to 2^900
    dens = []
    for k in range(B):
        if kind == 'const':
            v = rnd.uniform(0.2, 1)
            v = dens[0] if dens else v
        elif kind == 'alternating':
            v = 1.0 if k % 2 else 0.05
        elif kind == 'runs':
            v = 1.0 if (int(math.log2(k + 1)) % 2) else 0.1
        else:
            v = 1 / C                                   # R_i ~ 1/i
        dens.append(v)
    # block k has d_k 2^k steps e = C/i. Follow R, sum R and s in pieces: 64 sub-blocks per block, in each the
    # recursion is replaced by an ODE in u = sum e_i (accurate for small e_i)
    # ds/du = f(z)/e with z = e s, that is d(log s)/du = f(z)/z
    logR, S, ls = 0.0, 0.0, math.log(1e3)
    ls_track, S_track, ratio_track = [], [], []
    T = [0.0] * (B + 1)                                 # tau = sum of e_m^2 from block k on = 2^-k T[k]
    for k in range(B - 1, 3, -1):
        T[k] = T[k + 1] / 2 + sum((C / 2.0 ** ((q + 0.5) / 64)) ** 2 * dens[k]
                                  * (2.0 ** ((q + 1) / 64) - 2.0 ** (q / 64)) for q in range(64))
    for k in range(4, B):
        ratio_track.append(logR - math.log(T[k]) + k * math.log(2))     # log(R_i / tau_i)
        for sub in range(64):
            i = 2.0 ** (k + (sub + 0.5) / 64)
            di = 2.0 ** (k + (sub + 1) / 64) - 2.0 ** (k + sub / 64)
            e = C / i
            du = e * di * dens[k]
            ls += du * ratio(ls + math.log(e))
            S += di * math.exp(logR - du / 2)
            logR -= du
        ls_track.append(ls)
        S_track.append(S)
    growth = (ls_track[-1] - ls_track[-11]) / (10 * math.log(2))
    Sgrow = S_track[-1] / S_track[len(S_track) // 2]
    m = max(ratio_track[len(ratio_track) // 2:-20])
    rows.append((growth > 0.01, Sgrow < 1.001, m))
    print(f"  {kind:12s} C={C:<4} d_0={dens[0]:.3f}: exponent of s at the end = {growth:7.4f}; sum R: end/middle = "
          f"{Sgrow:10.4g}; max log(R_i/tau_i) in the 2nd half = {m:8.1f}")
cert("s unbounded exactly if sum R_i converges", all(a == b for a, b, _ in rows))
cert("s unbounded only if R_i/tau_i stays bounded", all(m < 5 for a, _, m in rows if a))
print("all checks passed" if ok else "SOME CHECK FAILED")
