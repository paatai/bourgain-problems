"""P301 audit: exponents of Lemma 2 / Corollary 3 in exact rational arithmetic.

For each d and several r > (d+2)/2: theta_1 = 1, 1/p_2 = 1 - 1/r - 1/p_d (capped at 1/2),
theta_2 from 1/p_2 = (1-theta_2)/2 + theta_2/p_d.  The multiplier estimate X^b -> X^{b-1+eps}
needs some b in (1/2,1) with eps = 1 - b - theta_2 b > 0, i.e. 1/2 < b < 1/(1+theta_2).
"""
from fractions import Fraction as F

half = F(1, 2)
for d in range(1, 13):
    inv_pd = F(d, 2 * (d + 2))
    n = d + 1
    # Bourgain-Demeter Theorem 2.4: exponent (n-1)/2 - (n+1)/p of N, critical p = 2(n+1)/(n-1)
    assert inv_pd == F(n - 1, 2 * (n + 1))
    assert F(n - 1, 2) - (n + 1) * inv_pd == 0
    r_crit = F(d + 2, 2)
    # two free waves (theta_1 = theta_2 = 1) are allowed exactly from r = (d+2)/2 on
    assert 2 * inv_pd + 1 / r_crit == 1
    # at r = r_crit the one-sided estimate has theta_2 = 1, hence no eps > 0 with b > 1/2
    assert 1 - 1 / r_crit - inv_pd == inv_pd
    row = []
    for delta in (F(1, 1000), F(1, 10), F(1), F(20)):
        r = r_crit * (1 + delta)
        inv_p2 = min(half, 1 - 1 / r - inv_pd)
        assert inv_p2 > inv_pd
        theta2 = (half - inv_p2) / (half - inv_pd)
        assert 0 <= theta2 < 1
        assert inv_p2 == (1 - theta2) * half + theta2 * inv_pd
        assert inv_pd + inv_p2 + 1 / r <= 1
        b = (half + min(F(1), 1 / (1 + theta2))) / 2
        eps = 1 - b - theta2 * b
        assert half < b < 1 and eps > 0
        row.append("r=%s: theta2=%s b=%s eps=%s" % (r, theta2, b, eps))
    # r lies in the interval I_d of Burq-Zhu (I_1=[1,oo], I_2=(1,oo], I_d=[d/2,oo])
    assert r_crit > max(F(1), F(d, 2))
    print("d=%2d p_d=%s r_crit=%s | %s" % (d, 1 / inv_pd, r_crit, row[1]))
print("all exponent relations hold for d = 1..12")
