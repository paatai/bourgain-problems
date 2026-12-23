# Audit of the second P191 note: driver for note_steps.c.  Chain 0, 5, -4; 20 -> 21 (xi = 5, J = 1), lambda = 0, mu = 1.
# The chain is certified here for q = 2, 3, 4 by complete enumeration ((R0), (R1), (R2)); the matrix is counted.
import itertools, math, subprocess, sys
from collections import Counter
X, m = [0, 5, -4], [20, 21]
def mult(l): return list(itertools.combinations_with_replacement(X, l))
def S(ms): return sum(ms), sum(x * x for x in ms)
def o(ms):
    r = math.factorial(len(ms))
    for c in Counter(ms).values(): r //= math.factorial(c)
    return r
def certify(q):
    r0 = all(m[1] != sum(a) - sum(b) for a in mult(q + 1) for b in mult(q))
    r1 = all((lambda n, d: n * n != d or (Counter(a) - Counter(b) == Counter([n]) and not Counter(b) - Counter(a)))(sum(a) - sum(b), S(a)[1] - S(b)[1]) for a in mult(2 * q) for b in mult(2 * q - 1))
    A = [[0, 0], [0, 0]]; r2 = True
    for j in (0, 1):
        for a in mult(q):
            for b in mult(q):
                n = m[j] + sum(b) - sum(a)
                if n * n == m[j] ** 2 + S(b)[1] - S(a)[1]:
                    if n in m: A[j][m.index(n)] += (q + 1) * o(a) * o(b)
                    else: r2 = False
    return r0, r1, r2, A
subprocess.check_call('gcc -O3 -march=native -ffast-math -o /tmp/note_steps note_steps.c -lm', shell=True)
def run(q, A, rho, eta, dt, frac=1.0):
    tau0 = frac * math.pi / 2 / A[0][1]          # frac = 1: complete transfer in the limit
    out = subprocess.check_output(['/tmp/note_steps'] + [str(v) for v in (q, X[1], X[2], m[0], m[1], 128, dt, rho, repr(eta), repr(tau0), A[0][0], A[0][1])]).decode()
    print(out, end='', flush=True)
for q, rhos in ((2, (0.3, 0.24, 0.19, 0.15, 0.12)), (3, (0.36, 0.3, 0.25, 0.2, 0.17)), (4, (0.4, 0.35, 0.3, 0.26))):
    c = certify(q); print('\nq=%d: (R0) %s, (R1) %s, (R2) %s, matrix %s' % ((q,) + c)); A = c[3]
    print('eta = rho/20 (the terms with eta^2 dominate in (6.4)):')
    for rho in rhos: run(q, A, rho, rho / 20, 0.001)
    print('eta = rho^(q+1) (the terms with rho^(2q+1) are of the same size or larger in (6.4); all o(1) tend to 0):')
    for rho in rhos: run(q, A, rho, rho ** (q + 1), 0.001)
print('\ntime step halved:')
A = certify(3)[3]
for rho in (0.3, 0.2): run(3, A, rho, rho ** 4, 0.0005)
