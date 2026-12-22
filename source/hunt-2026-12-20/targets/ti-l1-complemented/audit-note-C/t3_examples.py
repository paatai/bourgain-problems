"""T3. The examples of the note, exact arithmetic.
 (a) {+-3^j}, 1 <= j <= J: R = prod (1 + 2 eps cos 3^j t); g = (R-1)/eps. All frequencies sum eta_j 3^j are different; g^ = 1 on +-3^j,
     0 <= g^ <= eps elsewhere, norm of R = R^(0) = 1, so norm g <= 2/eps. Also: the set is NOT k-connected (x_j = 3^j, k = 3..8).
 (b) {1,2,3,...} and its complement are 3-connected: identity, and brute force on [-12, 12].
 (c) 3^l: for all Boolean functions f of l = 1, 2, 3 cosets sum |c_S| over f = sum c_S prod_{S} 1_{K_i} is at most 3^l.
 (d) {+-3^j}, {1,2,..}: not periodic up to a finite set (gaps) - trivial, not computed.
"""
import itertools
from fractions import Fraction as F
for eps in (F(1, 3), F(1, 5), F(49, 100), F(1, 1000)):
    J = 9
    co = {0: F(1)}
    for j in range(1, J + 1):
        new = {}
        for n, c in co.items():
            for d, w in ((0, F(1)), (3 ** j, eps), (-3 ** j, eps)):
                assert n + d not in new or True
                new[n + d] = new.get(n + d, 0) + c * w
        assert len(new) == 3 * len(co)
        co = new
    A = {s * 3 ** j for j in range(1, J + 1) for s in (1, -1)}
    g = {n: (c - (n == 0)) / eps for n, c in co.items()}
    assert all(g[n] == 1 for n in A) and all(0 <= g[n] <= eps for n in g if n not in A) and co[0] == 1
print('(a) coefficients ok for 3^9 frequencies, 4 values of eps')
for k in range(3, 9):
    xs = [3 ** j for j in range(1, k + 1)]; pw = {s * 3 ** j for j in range(1, 40) for s in (1, -1)}
    for e in itertools.product((-1, 0, 1), repeat=k):
        if sum(e) == 1 and sum(map(abs, e)) >= 3: assert sum(a * b for a, b in zip(e, xs)) not in pw
print('(a) {+-3^j} is not k-connected for k = 3..8')
P = range(1, 13); N = range(-12, 1)
for S, ins in ((P, lambda n: n >= 1), (N, lambda n: n <= 0)):
    for x in itertools.product(S, repeat=3): assert any(ins(x[a] - x[b] + x[c]) for a, b, c in ((0, 1, 2), (0, 2, 1), (1, 0, 2)))
print('(b) ok')
for l in (1, 2, 3):
    mx = 0
    pts = list(itertools.product((0, 1), repeat=l))
    for vals in itertools.product((0, 1), repeat=2 ** l):
        f = dict(zip(pts, vals)); s = 0
        for T in pts:           # Moebius inversion
            c = sum((-1) ** (sum(T) - sum(U)) * f[U] for U in pts if all(u <= t for u, t in zip(U, T)))
            s += abs(c)
        mx = max(mx, s)
    assert mx <= 3 ** l
    print('(c) l =', l, 'max sum |c_S| =', mx, '<= 3^l =', 3 ** l)
print('ALL ASSERTIONS PASSED')
