#!/usr/bin/env python3
"""Audit of Lemma 1 (CONSTRUCTOR.md), check 1: exhaustive search over a small finite field.

It does NOT use the structure derived in the proof (orders, zero counts, formula (2.2)).
It lists ALL pairs of rational functions R1, R2 in F_p(q) of degree <= n with

    a(q) := R2(q^K) + 1/R1(q)  =  R1(q^K) + 1/R2(q),     a a Laurent polynomial.        (2.1)

The proof of Lemma 1 works over every field whose characteristic does not divide K, so each
finite field is an exact test of the lemma.

Method.  Every rational function r has a unique decomposition r = Laur(r) + pol(r), with Laur(r) in
F_p[q,1/q] and pol(r) = num/den, den monic, den(0) != 0, deg num < deg den, gcd(num,den) = 1.
R2(q^K) + 1/R1(q) is a Laurent polynomial iff pol(R2(q^K)) = pol(-1/R1(q)).  Look-up in a dictionary.

usage: lemma1_bruteforce.py p K n
"""
import sys, itertools, time
from collections import defaultdict

p, K, n = map(int, sys.argv[1:4])
assert K % p != 0 and K >= 2
INV = [0] + [pow(i, p - 2, p) if p > 2 else 1 for i in range(1, p)]


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def mul(a, b):
    if not a or not b:
        return ()
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return trim([x % p for x in r])


def divmod_(a, b):
    a = list(a)
    db = len(b) - 1
    ib = INV[b[-1]]
    q = [0] * max(0, len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i] * ib % p
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] = (a[i - db + j] - c * b[j]) % p
    return trim(q), trim(a[:db])


def gcd(a, b):
    while b:
        a, b = b, divmod_(a, b)[1]
    return a


def decompose(N, D):
    """N/D reduced, D != 0 -> (Laurent part as dict, (num, den))"""
    s = 0
    while D[s] == 0:
        s += 1
    D1 = D[s:]
    c = INV[D1[-1]]
    D1 = tuple(x * c % p for x in D1)
    N = tuple(x * c % p for x in N)
    A = []
    if s:
        # A = N / D1 mod q^s
        ser = []
        i0 = INV[D1[0]]
        for i in range(s):
            t = N[i] if i < len(N) else 0
            for j in range(1, min(i, len(D1) - 1) + 1):
                t -= D1[j] * ser[i - j]
            ser.append(t * i0 % p)
        A = ser
        AD = mul(trim(A), D1)
        m = max(len(N), len(AD))
        B = [((N[i] if i < len(N) else 0) - (AD[i] if i < len(AD) else 0)) % p for i in range(m)]
        assert all(x == 0 for x in B[:s])
        B = trim(B[s:])
    else:
        B = N
    Q, r = divmod_(B, D1) if B else ((), ())
    L = {}
    for i, x in enumerate(A):
        if x:
            L[i - s] = x
    for i, x in enumerate(Q):
        if x:
            L[i] = x
    return L, (r, D1 if r else (1,))


def sub(L, k):
    return {e * k: c for e, c in L.items()}


def expand(t, k):
    if not t:
        return t
    r = [0] * ((len(t) - 1) * k + 1)
    for i, x in enumerate(t):
        r[i * k] = x
    return tuple(r)


def add(L, M, s=1):
    r = dict(L)
    for e, c in M.items():
        r[e] = (r.get(e, 0) + s * c) % p
    return {e: c for e, c in r.items() if c}


t0 = time.time()
data = []
index = defaultdict(list)
polys = [trim(t) for d in range(n + 1) for t in itertools.product(range(p), repeat=d + 1) if t[-1] != 0]
monic = [t for t in polys if t[-1] == 1]
for D in monic:
    for N in polys:
        if len(gcd(N, D)) != 1:
            continue
        L1, P1 = decompose(N, D)        # R
        L2, P2 = decompose(D, N)        # 1/R
        k = len(data)
        data.append((N, D, L1, P1, L2, P2))
        neg = (tuple((-x) % p for x in P2[0]), P2[1])
        index[neg].append(k)            # pol(-1/R)
print(f"p={p} K={K} degree<={n}: {len(data)} rational functions R (not 0, not infinity), {time.time()-t0:.0f} s", flush=True)

sol = []
for k2, (N2, D2, L12, P12, L22, P22) in enumerate(data):
    key = (expand(P12[0], K), expand(P12[1], K))
    for k1 in index.get(key, ()):
        N1, D1, L11, P11, L21, P21 = data[k1]
        key1 = (expand(P11[0], K), expand(P11[1], K))
        if key1 != (tuple((-x) % p for x in P22[0]), P22[1]):
            continue
        a = add(sub(L12, K), L21)
        b = add(sub(L11, K), L22)
        if a == b:
            sol.append((a, (N1, D1), (N2, D2)))

const = [s for s in sol if set(s[0]) <= {0}]
mono = []
other = []
for a, (N1, D1), (N2, D2) in sol:
    if set(a) <= {0}:
        continue
    is_mono = (N1, D1) == (N2, D2) and sum(map(bool, N1)) == 1 and sum(map(bool, D1)) == 1
    if is_mono:
        m = len(N1) - len(D1)
        c = N1[-1]
        ok = a == add({K * m: c}, {-m: INV[c]})
        assert ok
        mono.append((m, c))
    else:
        other.append((a, (N1, D1), (N2, D2)))
sym = [s for s in sol if s[0] and min(s[0]) == -max(s[0]) and max(s[0]) >= 1]
print(f"  solutions of (2.1): {len(sol)}")
print(f"    a constant:                         {len(const)}")
print(f"    a = c q^(Km) + q^(-m)/c, R1=R2=c q^m: {len(mono)}  with m in {sorted(set(m for m, c in mono))}")
print(f"    a non-constant, not of that form:   {len(other)}")
print(f"    a with extreme exponents -D, D, D>=1 (excluded by Lemma 1): {len(sym)}")
for o in other[:20]:
    print("      ", o)
print(f"  time {time.time()-t0:.0f} s")
