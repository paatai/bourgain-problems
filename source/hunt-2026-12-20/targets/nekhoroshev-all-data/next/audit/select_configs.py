#!/usr/bin/env python3
"""Which small chains satisfy (R1) up to length 2q and (R2)?  Second-order coefficient of the resonance function.
h_6 = -(lam^2/2) sum_{a != b} I_a^2 I_b/(a-b)^2  (derived by hand in the audit; the terms with three different
modes cancel because 1/((a-b)(c-b)) + 1/((a-c)(b-c)) + 1/((b-a)(c-a)) = 0).
So omega_n^(2) = -(lam^2/2) [ 2 I_n sum_{b != n} I_b/(n-b)^2 + sum_{a != n} I_a^2/(a-n)^2 ]."""
from fractions import Fraction as Fr
from relations_bruteforce import check, chain
def om2(n, I):
    s = Fr(0)
    for b, Ib in I.items():
        if b != n: s += 2 * I.get(n, Fr(0)) * Ib / (n - b) ** 2 + Ib ** 2 / Fr((n - b) ** 2)
    return -s / 2
def F2(m0, m1, x0, xp, xm, I):
    return om2(m1, I) - om2(m0, I) + 2 * om2(x0, I) - om2(xp, I) - om2(xm, I)
if __name__ == '__main__':
    I = {0: Fr(1), 4: Fr(1), -3: Fr(1)}
    v = F2(12, 13, 0, 4, -3, I)
    print('constructor\'s configuration 0,4,-3; 12->13: F2 =', v, float(v))
    for q, xis in [(3, [3]), (3, [Fr(7, 2)]), (3, [Fr(5, 2)]), (3, [5]), (3, [2]), (4, [3]), (4, [3, 3]), (4, [3, 4]), (4, [4, 3]), (4, [4, 4]), (3, [3, 3]), (3, [3, 4]), (3, [2, 3]), (4, [2, 3]), (4, [2, 2])]:
        xis = [Fr(t) for t in xis]
        res, bad, smat = check(q, xis)
        D, x, m, L0 = chain(xis)
        bad = [b for b in bad]
        line = f"q={q} xi={[str(t) for t in xis]} X={res['X']} m={res['m']} (5.3):{res['ok53']}"
        J = len(xis)
        for r in range(1, J + 1):
            I = {t: Fr(1) for t in res['X']}
            line += ' F2=%.6f' % float(F2(m[r - 1], m[r], 0, x[(r, 1)], x[(r, 2)], I))
        print(line, 'matrix', smat, 'violations', bad[:4])
