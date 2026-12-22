# Numerical test of the criterion at |lambda| = 1 (no part of the proof): random potentials with coefficients of modulus 1
# that satisfy all necessary conditions. Compare: zeros predicted by linear algebra / minimum of L over a grid of energies.
import random, subprocess, sys
from zeros import *
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
def minL(A, f, steps=1000000):
    h = {}
    for k, c in f.items():
        if k > (0, 0): h[k] = 2*c.real
    top = 2.2 + sum(abs(v) for v in h.values()); nE = int(2*top/0.01) + 1
    arg = ['./lt', *map(str, A), str(steps), str(-top), str(top), str(nE), '1', str(len(h))]
    for k, c in h.items(): arg += [str(k[0]), str(k[1]), str(c)]
    out = subprocess.run(arg, capture_output=True, text=True).stdout.split('\n')
    v = [tuple(map(float, l.split())) for l in out if l.strip()]
    return min((b, a) for a, b in v)
N = int(sys.argv[1])
for A in [(2, 1, 1, 1), (2, 1, 3, 2), (-2, -1, -1, -1), (3, 1, 2, 1), (3, 1, 5, 2)]:
    B = 3 if abs(A[0] + A[3]) < 5 else 4
    pairs = [(i, j) for i in range(-B, B + 1) for j in range(-B, B + 1) if (i, j) > (0, 0)]
    lo = (9, 0); n = 0; zs = 0; tries = 0
    while n < N and tries < 400000:
        tries += 1
        m = random.randint(2, 5); S = random.sample(pairs, m)
        f = real({k: random.choice((1, -1)) for k in S})
        if necessary(A, f): continue
        n += 1; z = zeros(A, f); L = minL(A, f)
        if z: zs += 1; print('  zero', A, S, z, 'min L', L)
        elif L[0] < lo[0]: lo = L; arg = {k: c for k, c in f.items() if k > (0, 0)}
    print(A, 'potentials', n, 'with predicted zero', zs, '| smallest min L among the others', lo, arg)
