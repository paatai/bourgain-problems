# Exact integer checks (they illustrate Lemma 2; the proof in CONSTRUCTOR.md does not use them).
# modes: S = k*{0, alpha*beta, -beta*(alpha-beta)}, m1 = k*alpha*(alpha-beta), m2 = m1 + k*beta^2
from itertools import product
from fractions import Fraction as F
from math import isqrt, gcd

def omega3(n, n1, n2, n3):
    return n*n - n1*n1 - n2*n2 + n3*n3

def q_lambda2(p, n):
    """coefficient of lambda^2 in q(p) for a resonant ordered 5-tuple p=(p1,p2,p3;p4,p5) -> n"""
    p1, p2, p3, p4, p5 = p
    t = F(0)
    o = omega3(n, p1+p2-p4, p3, p5)
    if o: t += F(1, o)
    o = omega3(n, p1, p2+p3-p4, p5)
    if o: t += F(1, o)
    o = omega3(n, p1, p2, p4+p5-p3)
    if o: t -= F(1, o)
    return t

def check(alpha, beta, k=1):
    x = k*alpha*beta; y = -k*beta*(alpha-beta); m1 = k*alpha*(alpha-beta); m2 = m1 + k*beta*beta
    S = [0, x, y]
    bad = []
    # (R1): five entries in S, sixth arbitrary
    for p in product(S, repeat=5):
        n = p[0]+p[1]+p[2]-p[3]-p[4]
        if n*n == p[0]**2+p[1]**2+p[2]**2-p[3]**2-p[4]**2:
            if sorted(p[:3]) != sorted([p[3], p[4], n]):
                bad.append((p, n))
    # (R2): exactly one entry m1, four in S, sixth entry m2
    main = []
    for pos in range(5):
        for q in product(S, repeat=4):
            p = list(q); p.insert(pos, m1); p = tuple(p)
            n = p[0]+p[1]+p[2]-p[3]-p[4]
            if n == m2 and n*n == p[0]**2+p[1]**2+p[2]**2-p[3]**2-p[4]**2:
                main.append(p)
    s = sum(q_lambda2(p, m2) for p in main)
    return bad, main, s

for alpha in range(2, 14):
    for beta in range(1, alpha):
        if gcd(alpha, beta) != 1: continue
        if alpha < 2*beta: continue
        bad, main, s = check(alpha, beta)
        flag = 'xi>=3' if alpha >= 3*beta else 'xi<3 '
        print(alpha, beta, flag, 'R1 violations:', len(bad), '| main tuples:', len(main), '| lambda^2 sum over main tuples:', s)
