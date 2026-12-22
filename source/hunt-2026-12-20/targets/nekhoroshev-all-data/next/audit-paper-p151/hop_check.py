#!/usr/bin/env python3
"""H_jl of version B (Section 3, Step 3) from the definition of R(v) by summation over all resonances at an
integer point, with random values I_l of the low modes, compared with the closed multi-index formula."""
import itertools, math, random
from collections import defaultdict
from fractions import Fraction
from lemma45_check import chain

def fact(k):
    r = 1
    for c in k.values(): r *= math.factorial(c)
    return r

def run(q, J, nu, kappa, rng):
    ab = [(rng.randint(-3000, 3000), rng.randint(-3000, 3000)) for _ in range(J)]
    f = chain(J, rng.randint(-9*10**6, 9*10**6), ab)
    M, low = f[:J+1], f[J+1:]
    # amplitudes v_l = A_l (real, square roots of I_l): use rational A_l
    A = [Fraction(rng.randint(80, 120), 100) for _ in low]
    modes = [(x, l, 1) for l, x in enumerate(low)] + ([(-x, l, kappa) for l, x in enumerate(low)] if nu == 2 else [])
    def table(size):
        W = defaultdict(Fraction)
        for t in itertools.combinations_with_replacement(range(len(modes)), size):
            k = defaultdict(int); w = Fraction(math.factorial(size)); s = s2 = 0
            for e in t:
                k[e] += 1; x, l, c = modes[e]; w *= c * A[l]; s += x; s2 += x * x
            W[(s, s2)] += w / fact(k)
        return W
    Wq, Wp, Wm = table(q), table(q + 1), table(q - 1)
    H = [[(q+1) * sum(w * Wq.get((s + M[l] - M[j], s2 + M[l]**2 - M[j]**2), 0) for (s, s2), w in Wq.items()) for l in range(J+1)] for j in range(J+1)]
    # contributions which the paper says vanish: conj(z_l), and the modes -M_l for nu = 2
    van = 0
    for j in range(J+1):
        for l in range(J+1):
            for sg in ((1, -1) if nu == 2 else (1,)):
                h = sg * M[l]
                van += sum(abs(w * Wm.get((s - h - M[j], s2 - h*h - M[j]**2), 0)) for (s, s2), w in Wp.items())
                if sg == -1:
                    van += sum(abs(w * Wq.get((s + h - M[j], s2 + h*h - M[j]**2), 0)) for (s, s2), w in Wq.items())
    # closed formula
    n = len(modes)
    def formula(j, l):
        if j < l: j, l = l, j
        s = j - l
        if s == 0:
            tot = 0
            for m in itertools.combinations_with_replacement(range(n), q):
                k = defaultdict(int); w = Fraction(1)
                for e in m: k[e] += 1; w *= A[modes[e][1]]**2
                tot += w * Fraction(math.factorial(q)**2, fact(k)**2)
            return (q+1) * tot
        if 2*s > q: return 0
        rho = [3*(r-1)+c for r in range(l+1, j+1) for c in (0, 1)]
        rhop = [3*(r-1)+2 for r in range(l+1, j+1) for _ in (0, 1)]
        base = Fraction(1)
        for e in rho + rhop: base *= A[e]
        tot = 0
        for m in itertools.combinations_with_replacement(range(n), q - 2*s):
            k, kp = defaultdict(int), defaultdict(int); w = base
            for e in m: k[e] += 1; kp[e] += 1; w *= A[modes[e][1]]**2
            for e in rho: k[e] += 1
            for e in rhop: kp[e] += 1
            tot += w * Fraction(math.factorial(q)**2, fact(k)*fact(kp))
        return (q+1) * tot
    F = [[formula(j, l) for l in range(J+1)] for j in range(J+1)]
    print(f"q={q} J={J} nu={nu} kappa={kappa:+d}: H = formula: {H == F}; vanishing terms: {van == 0}; H_10 = {float(H[1][0]):.3f}" + (f", H_20 = {float(H[2][0]):.3f}" if J > 1 else ""))
    assert H == F and van == 0

rng = random.Random(7)
for q, J, nu, kap in [(2,1,1,1),(2,2,1,1),(2,3,1,1),(2,2,2,1),(2,2,2,-1),(3,1,1,1),(3,2,1,1),(3,3,1,1),(3,2,2,1),(3,2,2,-1),(4,2,1,1),(4,3,1,1),(4,2,2,1),(4,2,2,-1),(5,2,1,1),(5,1,2,-1),(6,1,1,1),(6,2,1,1)]:
    run(q, J, nu, kap, rng)
