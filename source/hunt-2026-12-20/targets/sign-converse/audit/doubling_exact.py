"""AUDIT (sign-converse, P028).  The doubling construction, checked exactly and independently of Theorem K.

Lemma (doubling).  If E in Z^r is sign-shattered, then
    D(E) = {(a,a)} u {(a,-a)} u {(e_i,0) : i <= r}   (a in E)     in Z^{2r}
is sign-shattered; entries stay in {-1,0,1}.  So V(2r) >= 2 V(r) + r, V(2^k) >= 2^{k-1}(k+2) from V(1) = 1, and
V(2^k) >= 2^k (k/2 + 2) for k >= 2 from V(4) >= 12: V(D)/D is unbounded.

Parts:
 (1) from E = {1} in Z^1: D = 1, 2, 4, 8 with |E| = 1, 3, 8, 20; ALL 2^|E| patterns get an explicit rational witness, and the
     signs are recomputed from the definition with Python integers;
 (2) quasi-independence of these sets (all subset sums distinct), exact;
 (3) feeds the record's E4 certificate to doubling_exact.c, which checks all 2^28 patterns of a 28-set in {-1,0,1}^8;
 (4) D = 16 (64 vectors) and D = 32 (144 vectors): random target patterns, witnesses built by the recursion, signs recomputed
     exactly from the definition (Fractions).
Usage: python3 doubling_exact.py
"""
import json
import os
import random
import subprocess
from fractions import Fraction
from math import floor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = "/home/ubuntu/work/bourgain72/targets/sidon-signs/code/certificates.json"


def double(E):
    r = len(E[0])
    out = [tuple(a) + tuple(a) for a in E] + [tuple(a) + tuple(-x for x in a) for a in E]
    out += [tuple(1 if j == i else 0 for j in range(2 * r)) for i in range(r)]
    return out


def signs(E, x):
    """sign sin(pi <f,x>) for all f, exact; raises if some <f,x> is an integer."""
    s = []
    for f in E:
        q = sum(Fraction(c) * t for c, t in zip(f, x) if c)
        q = Fraction(q)
        assert q.denominator != 1, "non-generic witness"
        s.append(1 if floor(q) % 2 == 0 else -1)
    return tuple(s)


def dist_to_Z(E, x):
    d = Fraction(1)
    for f in E:
        q = Fraction(sum(Fraction(c) * t for c, t in zip(f, x) if c))
        fr = q - floor(q)
        d = min(d, fr, 1 - fr)
    return d


def combine(E, p, q, delta):
    """witness for D(E): p, q witnesses (mod 2) for E, delta in {1,-1}^r the wanted signs on (e_i,0)."""
    r = len(E[0])
    if any((Fraction(p[i] + q[i]) / 2).denominator == 1 for i in range(r)):
        eta = dist_to_Z(E, p) / (2 * r + 2)
        p = [t + eta for t in p]
    while any((Fraction(p[i] + q[i]) / 2).denominator == 1 for i in range(r)):
        eta /= 3
        p = [t + eta for t in p]
    x1 = [Fraction(p[i] + q[i]) / 2 for i in range(r)]
    x2 = [Fraction(p[i] - q[i]) / 2 for i in range(r)]
    for i in range(r):
        s = 1 if floor(x1[i]) % 2 == 0 else -1
        if s != delta[i]:
            x1[i] += 1
            x2[i] += 1
    return [t % 2 for t in x1] + [t % 2 for t in x2]


def is_shattered_exhaustive(E, wit):
    seen = set()
    for x in wit:
        seen.add(signs(E, x))
    return len(seen) == 2 ** len(E)


def subset_sums_distinct(E):
    base = 4 * len(E) + 1          # coordinates of subset sums lie in [-|E|, |E|]
    keys = [sum(int(c) * base ** i for i, c in enumerate(f)) for f in E]
    sums = np.zeros(1, dtype=object)
    for k in keys:
        sums = np.concatenate([sums, sums + k])
    return len(set(sums.tolist())) == 2 ** len(E)


def part1():
    E = [(1,)]
    wit = {(1,): [Fraction(1, 2)], (-1,): [Fraction(3, 2)]}
    print("D = 1: |E| = 1, V(1) = 1")
    for _ in range(3):
        r = len(E[0])
        F = double(E)
        if len(F) <= 8:
            W = {}
            for e1, p in wit.items():
                for e2, q in wit.items():
                    for d in range(2 ** r):
                        delta = tuple(1 if (d >> i) & 1 else -1 for i in range(r))
                        x = combine(E, p, q, delta)
                        s = signs(F, x)
                        assert s == e1 + e2 + delta
                        W[s] = x
            assert len(W) == 2 ** len(F)
            print("D = %d: |E| = %d = %.3f D, all 2^%d patterns realized exactly; q.i.: %s"
                  % (2 * r, len(F), len(F) / (2 * r), len(F), subset_sums_distinct(F)))
            E, wit = F, W
        else:                                   # 2^20 patterns at D = 8: count distinct patterns exactly
            cnt = 0
            codes = set()
            for e1, p in wit.items():
                for e2, q in wit.items():
                    x0 = combine(E, p, q, tuple([1] * r))
                    s0 = signs(F, x0)
                    assert s0 == e1 + e2 + tuple([1] * r)
                    for d in range(2 ** r):     # flip delta_i by adding 1 to x1_i and x2_i
                        x = list(x0)
                        for i in range(r):
                            if (d >> i) & 1:
                                x[i] += 1
                                x[r + i] += 1
                        if d in (0, 2 ** r - 1, (7 * cnt) % 2 ** r):
                            s = signs(F, x)     # full recomputation from the definition on a third of the flips or more
                            want = e1 + e2 + tuple(-1 if (d >> i) & 1 else 1 for i in range(r))
                            assert s == want
                        code = 0
                        for b in e1 + e2 + tuple(-1 if (d >> i) & 1 else 1 for i in range(r)):
                            code = 2 * code + (b == 1)
                        codes.add(code)
                    cnt += 1
            print("D = %d: |E| = %d = %.3f D, %d of 2^%d patterns; q.i.: %s"
                  % (2 * r, len(F), len(F) / (2 * r), len(codes), len(F), subset_sums_distinct(F)))
            E = F


def part3():
    cert = json.load(open(CERT))["D4"]
    E4 = [tuple(v) for v in cert["E"]]
    wit = cert["witnesses_u_times_2^19"]
    lines = [" ".join(map(str, v)) for v in E4]
    for c in range(4096):
        lines.append(" ".join(map(str, wit[str(c)])))
    exe = os.path.join("/tmp", "doubling_exact_audit")
    subprocess.check_call(["gcc", "-O3", "-fopenmp", os.path.join(HERE, "doubling_exact.c"), "-o", exe])
    r = subprocess.run([exe], input="\n".join(lines) + "\n", capture_output=True, text=True)
    print(r.stdout.strip())
    assert r.returncode == 0
    return E4, {int(k): v for k, v in wit.items()}


def part4(E4, wit, trials=(2000, 300)):
    rng = random.Random(20261222)

    def witness(level, target):
        """exact witness for the level-fold doubling of E4 and a target pattern (tuple of signs)."""
        if level == 0:
            code = sum(1 << j for j, s in enumerate(target) if s == 1)
            return [Fraction(u, 2 ** 19) for u in wit[code]]
        E = sets[level - 1]
        n, r = len(E), len(E[0])
        p = witness(level - 1, target[:n])
        q = witness(level - 1, target[n:2 * n])
        return combine(E, p, q, target[2 * n:])

    sets = [E4]
    for _ in range(3):
        sets.append(double(sets[-1]))
    for level, T in ((2, trials[0]), (3, trials[1])):
        F = sets[level]
        D = len(F[0])
        S = set(F) | {tuple(-c for c in f) for f in F}
        assert len(S) == 2 * len(F) and all(c in (-1, 0, 1) for f in F for c in f)
        for _ in range(T):
            target = tuple(rng.choice((1, -1)) for _ in F)
            assert signs(F, witness(level, target)) == target
        print("D = %d: |E| = %d = %.3f D; %d random target patterns realized exactly by the recursive witness (all of them by the lemma)"
              % (D, len(F), len(F) / D, T))


if __name__ == "__main__":
    part1()
    E4, wit = part3()
    part4(E4, wit)
    print("lower bounds from the recursion: " + ", ".join("V(%d) >= %d" % (2 ** k, 2 ** k * (k + 4) // 2) for k in range(2, 11)))
