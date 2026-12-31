"""Lemma 3.2: sum_{n in N} theta^{s(n)} <= exp(2 theta^2 B^2 r) for quasi-independent Q in Z and theta <= 1/(2B).
Exact rational arithmetic for the left side (constant term of a Laurent polynomial)."""
import itertools, math, random
from fractions import Fraction
random.seed(3)


def quasi(Q):
    s = {0}
    for a in Q:
        t = {x + a for x in s}
        if t & s:
            return False
        s |= t
    return True


def gen(Q, B, th):
    cur = {0: Fraction(1)}
    for a in Q:
        nxt = dict(cur)
        for k in range(1, B + 1):
            for sg in (1, -1):
                for x, c in cur.items():
                    y = x + sg * k * a
                    nxt[y] = nxt.get(y, 0) + c * th
        cur = nxt
    return cur.get(0, Fraction(0))


worst = 0
cnt = 0
sets = [[1, 2, 4, 8, 16, 32], [3, 5, 6, 7], [6, 9, 11, 12, 13], [11, 17, 20, 22, 23, 24], [20, 31, 37, 40, 42, 43, 44],
        [1, 2, 4, 8, 16, 32, 64, 128], [1, 3, 9, 27, 81]]
while len(sets) < 60:
    r = random.randint(2, 7)
    Q = random.sample(range(1, 40 * r), r)
    if quasi(Q):
        sets.append(Q)
for Q in sets:
    assert quasi(Q)
    r = len(Q)
    for B in (1, 2, 3, 4):
        for th in (Fraction(1, 2 * B), Fraction(1, 4 * B), Fraction(1, 200 * B * B)):
            v = gen(Q, B, th)
            bound = math.exp(2 * float(th) ** 2 * B * B * r)
            assert float(v) <= bound * (1 + 1e-12), (Q, B, th, float(v), bound)
            worst = max(worst, (float(v) - 1) / (bound - 1))
            cnt += 1
print(cnt, 'cases; largest (left-1)/(right-1):', worst)
print('ALL OK')
