"""Exponent bookkeeping for Section 10 of v02.tex (Theorem 2, general exponent p). Own script.

rho = rho_m, rho_+ = rho^a, a = A^alpha in [a_min, 2 a_min], a_min = 10^4 p (2 J beta_2 + 2).
"X <= Y" for X = rho^x, Y = rho^y means x >= y.
Powers of R_{m+2} and constants are replaced by rho^(-dl), dl = 1/(1000 p) (l. 1535).
exp(-c nu l_m) is replaced by rho^BIG (BIG larger than every exponent that occurs).
The first column of the output is the line of v02.tex.
"""
from fractions import Fraction as F
import math

bad = []
count = 0
tight = {}


def run(p, afac):
    global count
    b1 = F((p + 1) * (p + 2))
    b2 = b1 + 4
    b3 = 100 * p * p * b1
    J = 5 * b3
    amin = F(10**4 * p) * (2 * J * b2 + 2)
    a = amin * afac
    dl = F(1, 1000 * p)
    rini = F(11, 10)
    rfin = 2 * J * b2 + 2
    BIG = 1000 * a * a

    def le(line, name, x, y):
        global count
        count += 1
        s = x - y
        if s < 0:
            bad.append((p, float(afac), line, name, float(s)))
        key = (line, name)
        tight[key] = min(tight.get(key, 1e99), float(s))

    # 10.2, 10.3
    le(1534, "M = 2J+2 (6002, 48002, 180002)", 0 if p > 3 or 2 * J + 2 == {1: 6002, 2: 48002, 3: 180002}[p] else -1, 0)
    le(1582, "KAM: gamma^-(p+1) hat e = hat e^0.98", 1 - F(1, 50 * (p + 1)) * (p + 1), F(98, 100))
    # 10.7
    le(1681, "bp: R^C delta <= rho^0.9", p - F(5, 100) - dl, F(9, 10))
    le(1696, "R^C delta^2 <= rho^(p+0.8)", 2 * (p - F(5, 100)) - dl, p + F(8, 10))
    le(1703, "K_old", rini - 1 - dl, 0)
    le(1712, "K_new", 2 * p * rini - dl, 0)
    le(1703, "P^sm", 4 * b3 * a - dl, (4 * b3 - F(1, 2)) * a)
    le(1718, "r_fin >= rho_+^(1/(10^4 p))", a * F(1, 10**4 * p), rfin)
    le(1736, "bar r_{2J+3} >= r_fin", rfin, 2 * J * b2 + rini + dl)
    le(1738, "inverse divisor k != 0", -(p + 2) * (p + 1) - dl, -b1 - F(1, 10))
    for D in (3, 4, 2 * p + 1, 2 * p + 2, 2 * J + 2):
        if D >= 3:
            le(1741, "chi_D at bar r'", b2 * (D - 2) - b1 - F(1, 10) - dl, F(35, 10))
    le(1741, "ff <= rho^3.4", F(35, 10) - dl, F(34, 10))
    le(1741, "16 ff <= rho", F(34, 10) - dl, 1)
    le(1743, "(4 rho^-2b2)^(2J) rho^-1.8 <= r_fin^-3", -4 * J * b2 - F(18, 10) - 2 * J * F(1, 100), -3 * rfin)
    le(1743, "r_fin^-3 <= rho_+^-0.0003", -3 * rfin, -F(3, 10**4) * a)
    le(1743, "P^sm,1", (4 * b3 - F(1, 2)) * a - 3 * rfin, (4 * b3 - 1) * a)
    # size of X_D : exact recursion x_{D+1} <= x_D + rho^{-b1-0.4}(rho^{b3/2-0.1} + x_D)
    x = None  # x_3 = 0
    for D in range(3, 2 * p + 2):
        k = b3 / 2 - F(1, 10)
        kd = k if x is None else min(k, x)  # exponent of K_D' (up to a factor 2)
        new = -b1 - F(4, 10) + kd - F(1, 100)
        x = new if x is None else min(x, new) - F(1, 100)
        le(1757, "x_{D+1} bound", x, b3 / 2 - (D + 1 - 3) * (b1 + 1) - F(1, 10))
        # chi_D at radius bar r'
        le(1759, "chi_D at bar r' (small)", kd - F(1, 100) - b1 - F(1, 10), b3 / 2 - 2 * p * (b1 + 1))
        le(1759, "bar r' >= rho^(2 p b2)", 2 * p * b2, (D - 3) * b2 + rini + b2 + dl)
    le(1763, "2p(b1+1)+2p b2 <= b3/4", b3 / 4, 2 * p * (b1 + 1) + 2 * p * b2)
    le(1763, "4p b1 + 10 p = 2p(b1+1)+2p b2", 0 if 2 * p * (b1 + 1) + 2 * p * b2 == 4 * p * b1 + 10 * p else -1, 0)
    le(1763, "4p b1 + 10p <= 6 p b1", 6 * p * b1, 4 * p * b1 + 10 * p)
    le(1765, "bar r_{2p+2} >= rho^(2 p b2)", 2 * p * b2, (2 * p - 1) * b2 + rini + dl)
    le(1765, "coefficients of X_{2p+2} <= rho", b3 / 2 - 2 * p * (b1 + 1) - 4 * p * p * b2, 1)
    le(1767, "Err: R^C rho^0.7 <= rho^0.65", F(7, 10) - dl, F(65, 100))
    le(1769, "psi^b -> psi: R^C delta <= rho^0.8", p - F(5, 100) - dl, F(8, 10))
    le(1727, "total <= rho^0.6", F(65, 100) - dl, F(6, 10))
    # 10.8
    qs = F(4, 10) * a - dl
    le(1775, "q_*/r_fin <= rho_+^0.39", qs - rfin, F(39, 100) * a)
    le(1775, "r_fin^-(2p+2) <= rho_+^-0.0004", -(2 * p + 2) * rfin, -F(4, 10**4) * a)
    le(1816, "(A),(B),(D>=2) at rho_+", 2 * (a - rfin) - dl, F(195, 100) * a)
    le(1804, "(C)", BIG - 2 * (b3 + 10) * a - dl, 2 * b3 * a)
    r0 = (b3 + 10) * a
    jp = 10 * b3 - 2 * p
    le(1806, "(E): j' = 2J+3-2-(2p+1)", 0 if 2 * J + 3 - 2 - (2 * p + 1) == jp else -1, 0)
    le(1806, "(E): 0.39 j' >= 3.7 b3", F(39, 100) * jp * a - dl - F(1, 100), F(37, 10) * b3 * a)
    le(1806, "(E) at rho_+^(b3+10)", F(37, 10) * b3 * a + 2 * rfin - 2 * r0, (b3 + 60) * a)
    le(1806, "(E) at rho_+", F(37, 10) * b3 * a + 2 * rfin - 2 * a, 3 * b3 * a)
    le(1808, "P^sm,1 at rho_+^(b3+10)", (4 * b3 - 1) * a + 2 * rfin - 2 * r0 - dl, (b3 + 60) * a)
    le(1808, "P^sm,1 at rho_+", (4 * b3 - 1) * a + 2 * rfin - 2 * a - dl, 3 * b3 * a)
    le(1814, "3 rho_+/r_fin^2 small", a - 2 * rfin - dl, F(98, 100) * a)
    le(1816, "sum at first radius", (b3 + 60) * a - dl, (b3 + 50) * a)
    le(1816, "sum at rho_+", 3 * b3 * a - dl, 2 * b3 * a)
    le(1816, "P>=3 <= rho_+^1.9", F(195, 100) * a - dl, F(19, 10) * a)
    le(1818, "|d_n| <= rho_+^0.96", a - 2 * rfin - dl, F(96, 100) * a)
    le(1818, "|d_n| <= rho_+^(p-0.04), n in O_+", p * (a - 2 * rfin) - dl, (p - F(4, 100)) * a)
    le(1818, "|i| >= p+1 : rho_+^(p+0.9)", (p + 1) * (a - 2 * rfin) - dl, (p + F(9, 10)) * a)
    le(1822, "coefficients rho_+^(2b3-2p) <= rho_+", (2 * b3 - 2 * p) * a, a)
    le(1824, "(c2): rho_+ r_fin^-(2p+2) <= rho_+^0.9", a - (2 * p + 2) * rfin - dl, F(9, 10) * a)
    le(1834, "(c3): r_fin^-2p rho_+^0.78 <= rho_+^0.75", F(78, 100) * a - 2 * p * rfin - dl, F(75, 100) * a)
    # KAM steps
    le(1839, "P<=2 at r_0: rho_+^(b3+50) <= e_0", (b3 + 50) * a, b3 * a)
    le(1841, "r_0 <= e_0 bar r_0", (b3 + 10) * a, (b3 + 1) * a)
    le(1839, "hat e_N <= rho_{m+2}^(9 b3)", (b3 * a - dl) * 10 * a, 9 * b3 * a * a)
    le(1848, "e_N <= rho_{m+2}^(4 b3)", 9 * b3, 4 * b3)
    le(1841, "g_{m+1} >= hat e_0^(1/(50(p+1)))", b3 * a * F(1, 50 * (p + 1)), 1)
    le(1852, "sum hat e^0.85 <= rho_+^(0.84 b3)", F(85, 100) * b3 * a - dl, F(84, 100) * b3 * a)
    le(1852, "(c1): <= rho_+^(b3/2)", F(84, 100) * b3 * a - dl, b3 * a / 2)
    le(1852, "coefficients: 0.84 b3 - 2p - 1 >= 1", F(84, 100) * b3 - 2 * p - 1, 1)
    le(1852, "R^C rho_+^0.75 <= rho_+^0.7", F(75, 100) * a - dl, F(7, 10) * a)
    le(1854, "delta <= rho_+^0.95", F(96, 100) * a - dl, F(95, 100) * a)
    le(1854, "delta(O_+) <= rho_+^(p-0.05)", (p - F(4, 100)) * a - dl, (p - F(5, 100)) * a)
    le(1854, "2 rho_+^b3 <= rho_+^(p+1)", b3 * a - dl, (p + 1) * a)
    le(1856, "twist error <= rho_+^p rho^0.55", min(p * a + F(6, 10), (p + F(9, 10)) * a, b3 * a) - dl, p * a + F(55, 100))
    # 10.9
    le(1884, "rho_{q+1}^0.4 <= rho_q^(p+1)", F(4, 10) * a, p + 1)
    le(1891, "p - (p+1)/3.9 >= 0.48", p - F(p + 1) / F(39, 10), F(48, 100))
    le(1902, "gamma exponent b3/(50(p+1)) = 2p^2(p+2) >= p+2", F(b3) / (50 * (p + 1)), p + 2)
    le(1902, "b3/(50(p+1)) = 2p^2(p+2)", 0 if F(b3) / (50 * (p + 1)) == 2 * p * p * (p + 2) else -1, 0)
    le(1907, "R^C rho^(2/p) small", F(2, p) - dl, F(1, p))
    # 10.10
    le(1915, "0.89 b3 >= 200", F(89, 100) * b3, 200)
    le(1917, "b3/4 >= 150", b3 / 4, 150)
    rs = a / 2 - dl
    le(1917, "2p rho^(b3/4) r_* <= c_{m+1}/2", b3 / 4 + rs - dl, 120 + a / 2)
    le(1917, "(r_*/r_fin)^2p <= c_{m+1}/2", 2 * p * (rs - rfin) - dl, 120 + a / 2)
    le(1919, "rational independence", F(9, 10) * a - dl, p + 2)
    # estimates of Section 8 that use the exponents of A
    le(1337, "rho_q^0.4 <= rho_0^100", F(4, 10) * a, 100)
    le(1298, "rho_+^0.09 <= rho/2", F(9, 100) * a - dl, 1)


for p in list(range(1, 13)) + [20, 50, 200, 1000]:
    for afac in (F(1), F(3, 2), F(2)):
        run(p, afac)

print("inequalities checked:", count, " violated:", len(bad))
for b in bad:
    print("  VIOLATED p=%d afac=%.1f line %d  %s  slack %.4g" % b)
print("smallest slack (all p):")
for (line, name), s in sorted(tight.items()):
    if s < 0.05:
        print("  l.%d %-50s %.5f" % (line, name, s))
# numbers in l. 1535
for p in (1, 2, 3):
    b1 = (p + 1) * (p + 2)
    J = 500 * p * p * b1
    print("p=%d: beta = %d, %d, %d;  J = %d, 2J+2 = %d, A^alpha >= %.3g, r_fin = rho^%d" % (
        p, b1, b1 + 4, 100 * p * p * b1, J, 2 * J + 2, 1e4 * p * (2 * J * (b1 + 4) + 2), 2 * J * (b1 + 4) + 2))
