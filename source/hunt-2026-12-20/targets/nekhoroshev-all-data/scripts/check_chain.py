# Exact check of the combinatorial lemma on chains (loss of the strip). Illustration only, not used in the proof.
# M_0 = 1, M_j = M_{j-1}(1 + 1/(xi_j^2 - xi_j)), al_j = M_{j-1}/(xi_j - 1), be_j = -M_{j-1}/xi_j.
# Low modes: zeta + {0, al_1, be_1, ..., al_J, be_J}; high modes: zeta + M_j. Odd/even case: all signs.
from itertools import product
from fractions import Fraction as F
from math import lcm
import sys

def chain(xis):
    M = [F(1)]; low = [F(0)]
    for xi in xis:
        low += [M[-1]/(xi-1), -M[-1]/xi]
        M.append(M[-1]*(1+1/(xi*xi-xi)))
    return low, M

def check(xis, zeta, symmetric):
    low, M = chain(xis)
    low = [l+zeta for l in low]; M = [x+zeta for x in M]
    q = 1
    for x in low+M: q = lcm(q, x.denominator)
    low = [int(x*q) for x in low]; M = [int(x*q) for x in M]
    X = low + ([-x for x in low] if symmetric else [])
    if len(set(X)) != len(X): return q, 'low modes not distinct'
    lab = {x: i % len(low) for i, x in enumerate(X)}
    # (K1): five entries in X
    v1 = 0
    for a in product(X, repeat=3):
        s = sum(a); t = sum(x*x for x in a); la = sorted(lab[x] for x in a)
        for b in product(X, repeat=2):
            n = s-b[0]-b[1]
            if n*n == t-b[0]**2-b[1]**2:
                if n not in lab or la != sorted([lab[b[0]], lab[b[1]], lab[n]]): v1 += 1
    # (K2): 5-tuples ending at m_j with exactly one entry outside X
    v2 = 0; counts = []
    J = len(xis)
    for j in range(J+1):
        m = M[j]; cnt = {}
        # outside entry at an odd position (3 choices): m = n' + c1 + c2 - b1 - b2
        for c in product(X, repeat=2):
            for b in product(X, repeat=2):
                n1 = m-c[0]-c[1]+b[0]+b[1]
                if n1 in lab: continue
                if n1*n1 == m*m-c[0]**2-c[1]**2+b[0]**2+b[1]**2:
                    if n1 == m:
                        if sorted(lab[x] for x in c) != sorted(lab[x] for x in b): v2 += 1
                    elif j < J and n1 == M[j+1]:
                        if not (c == (low[0], low[0]) and sorted(b) == sorted((low[2*j+1], low[2*j+2]))): v2 += 1
                        cnt['up'] = cnt.get('up', 0)+3
                    elif j > 0 and n1 == M[j-1]:
                        if not (b == (low[0], low[0]) and sorted(c) == sorted((low[2*j-1], low[2*j]))): v2 += 1
                        cnt['down'] = cnt.get('down', 0)+3
                    else: v2 += 1
        # outside entry at an even position (2 choices): m = c1 + c2 + c3 - b - n'
        for c in product(X, repeat=3):
            for b in X:
                n1 = sum(c)-b-m
                if n1 in lab: continue
                if n1*n1 == sum(x*x for x in c)-b*b-m*m: v2 += 1
        counts.append(cnt)
    return q, 'L0=%.3f M_J=%.3f' % (max(low)/q-float(zeta), M[-1]/q-float(zeta)), 'violations K1', v1, 'K2', v2, counts

pts = [((F(4), F(5)), F(1, 11)), ((F(10, 3), F(11, 3)), F(1, 13)), ((F(16, 5), F(7, 2)), F(1, 7)),
       ((F(3), F(4)), F(1, 9)), ((F(13, 4), F(18, 5)), F(1, 17)),
       ((F(10, 3), F(11, 3), F(23, 6)), F(1, 13)), ((F(16, 5), F(7, 2), F(15, 4)), F(1, 19))]
for xis, z in pts:
    print('xi =', [str(x) for x in xis], '| periodic:', *check(xis, F(0), False))
    sys.stdout.flush()
    if len(xis) <= 2 or '--long' in sys.argv:
        print('   zeta =', z, '| odd/even:', *check(xis, z, True))
        sys.stdout.flush()
