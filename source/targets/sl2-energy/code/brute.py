"""Brute-force E(S_N) for small N (validation of energy.c).
usage: python3 brute.py N F|S"""
import sys
from collections import Counter

def elements(N, nt):
    L = N - 1 if nt == 'F' else N
    out = []
    for a in range(-L, L + 1):
        for b in range(-L, L + 1):
            for c in range(-L, L + 1):
                for d in range(-L, L + 1):
                    if a * d - b * c != 1:
                        continue
                    if nt == 'F' and a*a + b*b + c*c + d*d >= N*N:
                        continue
                    out.append((a, b, c, d))
    return out

def energy(S):
    r = Counter()
    for g in S:
        for h in S:
            r[(g[0]+h[0], g[1]+h[1], g[2]+h[2], g[3]+h[3])] += 1
    E = sum(v*v for v in r.values())
    cls = {'M0': 0, 'det0': 0, 'det4': 0, 'generic': 0}
    for M, v in r.items():
        det = M[0]*M[3] - M[1]*M[2]
        k = 'M0' if M == (0, 0, 0, 0) else ('det0' if det == 0 else ('det4' if det == 4 else 'generic'))
        cls[k] += v*v
    return E, cls

if __name__ == '__main__':
    N = int(sys.argv[1]); nt = sys.argv[2]
    S = elements(N, nt)
    E, cls = energy(S)
    print(f"N={N} norm={nt} size={len(S)} E={E} cls={cls}")
