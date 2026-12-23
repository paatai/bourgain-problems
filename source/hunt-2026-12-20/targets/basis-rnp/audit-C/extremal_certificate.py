"""AUDIT-C: exact certificate that the best constants in the two telescoping lemmas are 19 (frozen text, Lemma 9) and 11 (paper, Lemma 5).
Only fractions, no search.  Notation of telescoping_extremal.py: 3 blocks, 2 indices, c = eta*b, unit vectors h^ and zeta (all independent),
    x = sum K c_i^t h^_i^t + sum d_i^t zeta_i^t,   d_i^t = c_i^t - c_i^{t+1},
unit ball B = conv{ +-h^, +-zeta, +-x, +-P_t x/c_t },  P_t = projection to U_1+..+U_t.

Checked for each example:
 (1) a functional f with |f| <= 1 on all generators of B and f(x') = value, so ||x|| <= 1 and ||x'|| >= value;
 (2) lower l_1-estimate with 1/2: for every sign pattern e there is g with |g| <= 1 on B and g(zeta) = e/2 (the upper estimate is clear);
 (3) monotonicity.  ||P_t|| <= c_t on the whole space, because it holds on every generator: P_t h^ in {h^,0}, P_t zeta = 0, P_t x in c_t B,
     P_t(P_s x/c_s) = P_min(s,t) x/c_s, of norm <= c_min(s,t)/c_s <= c_t (true for c = (2,2,2) and for (4,4,2)).
     Paper: c_t = 2 is the hypothesis.  Frozen text: (b) is c_3 = 2; for (a), w in B with zeta-part 0 uses x with a coefficient beta that costs
     |beta|(1+v), v = sum|d|, and then ||P_t w|| <= max(1, 4/(1+v), c_min/c_s) <= 2 if v >= 1.
Upper bounds (by hand):  x' = (full blocks before r) + (part of block r) + V'.  The part of block r may be written as the sum over I' or as the full
block r minus the sum over the other indices; the better choice costs <= K*(eta v)/2 <= 3K.  So
    paper: 2 + 3 + 6 = 11,   frozen text: 4 + 9 + 6 = 19.
"""
from fractions import Fraction as Fr
from itertools import product


def check(name, K, cs, c, f_h, f_z, value):
    q, J = 3, 2
    d = [[c[t][i] - (c[t+1][i] if t+1 < q else 0) for i in range(J)] for t in range(q)]
    v = sum(abs(a) for r in d for a in r)

    def P(fh, t):                                        # f(P_t x), t = 1..q
        return sum(K*c[s][i]*fh[s][i] for s in range(t) for i in range(J))

    def bounded(fh, fz):
        fx = P(fh, q) + sum(d[t][i]*fz[t][i] for t in range(q) for i in range(J))
        return (all(abs(a) <= 1 for r in fh for a in r) and all(abs(a) <= 1 for r in fz for a in r)
                and abs(fx) <= 1 and all(abs(P(fh, t)) <= cs[t-1] for t in range(1, q+1)))

    cp = [[c[0][0], c[0][1]], [c[1][0], Fr(0)], [Fr(0), Fr(0)]]          # x' = block 1 and the first vector of block 2
    dp = [[cp[t][i] - (cp[t+1][i] if t+1 < q else 0) for i in range(J)] for t in range(q)]
    fxp = sum(K*cp[t][i]*f_h[t][i] + dp[t][i]*f_z[t][i] for t in range(q) for i in range(J))
    ok1 = bounded(f_h, f_z) and fxp == value
    ok2 = True
    for e in product((1, -1), repeat=q*J):
        gz = [[Fr(e[t*J+i], 2) for i in range(J)] for t in range(q)]
        s = -sum(d[t][i]*gz[t][i] for t in range(q) for i in range(J))
        s = max(Fr(-2), min(Fr(2), s))                                   # wanted value of g(P_1 x) = g(P_2 x) = g(P_3 x)
        a = s/(K*(c[0][0]+c[0][1]))
        gh = [[a, a], [Fr(0)]*2, [Fr(0)]*2]
        ok2 = ok2 and bounded(gh, gz)
    print("%s: v = %s, f(x') = %s, (1) %s, (2) %s, (3) v >= 1: %s" % (name, v, fxp, ok1, ok2, v >= 1))


F = Fr
check("paper, Lemma 5      ", 1, (2, 2, 2), [[F(3), F(3)], [F(3), F(3)], [F(18, 25), F(54, 25)]],
      [[F(1, 3), F(1, 3)], [F(1), F(-1)], [F(0), F(0)]], [[F(0), F(1)], [F(1), F(-1)], [F(-1), F(-1)]], 11)
check("frozen text, Lemma 9", 3, (4, 4, 2), [[F(3), F(3)], [F(3), F(3)], [F(12, 5), F(2)]],
      [[F(2, 9), F(2, 9)], [F(1), F(-1)], [F(0), F(-1, 3)]], [[F(0), F(1)], [F(1), F(-1)], [F(-1), F(0)]], 19)
