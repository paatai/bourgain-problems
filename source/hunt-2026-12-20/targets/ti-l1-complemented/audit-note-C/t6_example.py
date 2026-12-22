r"""T6. Lemma 5 and the choice (2.1) followed through on one example: Gamma = Z, A = 2Z u {3^j : j >= 1}.
A point of S is seen through the window |y| <= W: (1_A(x+y))_y, (1_A(-x+y))_y.  With exponents >= 12 > log_3(2W) all limits are reached.
Claims (derived by hand in the report):  p = lim 3^j;  S = Z. u (p+Z) u (-p+Z) u {e, o};  p+p = p-p = e = e+e;  p+e = o = 1+e;
p in [A], p + m(p-p) = o not in [A].  Minimal ideal that is not good: Y = (p+Z) u {e,o};  Y' = {e,o};  C = 2Z;  [A ^ C] n Y = {p}.
"""
import itertools
W = 40
pw = {3 ** j for j in range(1, 400)}
inA = lambda n: n % 2 == 0 or n in pw
def pat(x): return tuple(inA(x + y) for y in range(-W, W + 1)), tuple(inA(-x + y) for y in range(-W, W + 1))
ev = tuple(y % 2 == 0 for y in range(-W, W + 1)); od = tuple(y % 2 != 0 for y in range(-W, W + 1))
e = (ev, ev); o = (od, od)
def shifted(z, s):     # pattern of s*p + z, s = 1 or -1
    par = tuple((y + z) % 2 != 0 or (y + z == 0 and s == 1) for y in range(-W, W + 1))
    par2 = tuple((y - z) % 2 != 0 or (y - z == 0 and s == -1) for y in range(-W, W + 1))
    return par, par2
big = [3 ** j for j in range(12, 40, 3)]
for a in big:
    for z in range(-30, 31):
        assert pat(a + z) == shifted(z, 1) and pat(-a + z) == shifted(z, -1)
for a, b in itertools.permutations(big, 2):
    assert pat(a + b) == e and pat(a - b) == e and pat(a - b + 2) == e and pat(a + b + 1) == o
for a, b, c in itertools.permutations(big, 3):
    assert pat(a + b - c) == o                       # p + (p-p) = p + e = o
for t in itertools.permutations(big, 5):
    if t[0] < t[1] < t[2] and t[3] < t[4]: assert pat(sum(t[:3]) - t[3] - t[4]) == o      # p + 2(p-p) = o
assert e[0][W] and not o[0][W] and shifted(0, 1)[0][W]   # e in [A], o not in [A], p in [A]
print('semigroup of the example: ok')
for k in (3, 4, 5, 6):
    xs = []
    for c in [3 ** j for j in range(1, 60)]:
        ys = xs + [c]
        if all(not inA(sum(a * b for a, b in zip(et, ys))) for et in itertools.product((-1, 0, 1), repeat=len(ys)) if sum(et) == 1 and sum(map(abs, et)) >= 3): xs = ys
        if len(xs) == k: break
    assert len(xs) == k
print('(2.1): A is not k-connected, k = 3..6; x =', xs)
print('ALL ASSERTIONS PASSED')
