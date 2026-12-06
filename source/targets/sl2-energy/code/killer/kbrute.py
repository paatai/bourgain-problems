#!/usr/bin/env python3
"""Brute-force validation of kenergy.c / kquat.c on small N (pure enumeration, no structure used).
usage: python3 kbrute.py sl2 N F|S      or      python3 kbrute.py quat N
Prints #, E, max_{M!=0} r, and the D=0 / D=4 class sums (sl2) for comparison."""
import sys
from collections import Counter
from math import isqrt


def sl2_ball(N, norm):
    R = range(-N, N + 1)
    out = []
    for a in R:
        for b in R:
            for c in R:
                for d in R:
                    if a * d - b * c != 1:
                        continue
                    if norm == 'F' and a * a + b * b + c * c + d * d >= N * N:
                        continue
                    out.append((a, b, c, d))
    return out


def quat_ball(N):
    # x0^2+x1^2-3x2^2-3x3^2 = 1 and x0^2+x1^2+3x2^2+3x3^2 < N^2/2  (i.e. 2(...) < N^2)
    out = []
    B = isqrt(N * N) + 1
    for x0 in range(-B, B + 1):
        for x1 in range(-B, B + 1):
            for x2 in range(-B, B + 1):
                for x3 in range(-B, B + 1):
                    if x0 * x0 + x1 * x1 - 3 * x2 * x2 - 3 * x3 * x3 != 1:
                        continue
                    if 2 * (x0 * x0 + x1 * x1 + 3 * x2 * x2 + 3 * x3 * x3) >= N * N:
                        continue
                    out.append((x0, x1, x2, x3))
    return out


def stats(P, kind):
    r = Counter()
    for g in P:
        for h in P:
            r[(g[0] + h[0], g[1] + h[1], g[2] + h[2], g[3] + h[3])] += 1
    E = sum(v * v for v in r.values())
    nz = [(v, M) for M, v in r.items() if M != (0, 0, 0, 0)]
    mx = max(nz)
    out = {'#': len(P), 'E': E, 'max_r': mx}
    if kind == 'sl2':
        c0 = sum(v * v for M, v in r.items() if M != (0, 0, 0, 0) and M[0] * M[3] - M[1] * M[2] == 0)
        c4 = sum(v * v for M, v in r.items() if M[0] * M[3] - M[1] * M[2] == 4)
        out['D0'] = c0
        out['D4'] = c4
    else:
        nrd = lambda M: M[0] ** 2 + M[1] ** 2 - 3 * M[2] ** 2 - 3 * M[3] ** 2
        out['nrd=4 class'] = sum(v * v for M, v in r.items() if nrd(M) == 4)
        out['max r over nrd!=4'] = max((v, M) for M, v in r.items() if M != (0, 0, 0, 0) and nrd(M) != 4)
    return out


if __name__ == '__main__':
    kind = sys.argv[1]
    N = int(sys.argv[2])
    if kind == 'sl2':
        P = sl2_ball(N, sys.argv[3])
    else:
        P = quat_ball(N)
    print(kind, N, stats(P, kind))
