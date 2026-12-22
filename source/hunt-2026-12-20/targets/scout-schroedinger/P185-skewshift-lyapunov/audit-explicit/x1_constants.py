# Own interval check of every numerical inequality in Section 7 (7.2 - 7.7), from my own derivation.
# mpmath.iv: outward rounded intervals.  Written before opening explicit_iv.py.
from mpmath import iv, mp
from fractions import Fraction as Fr
iv.dps = 60
I = iv.mpf
def q(a, b=1): return I(a) / I(b)
exp, log, pi, sqrt = iv.exp, iv.log, iv.pi, iv.sqrt
def sinh(x): return (exp(x) - exp(-x)) / 2
def cosh(x): return (exp(x) + exp(-x)) / 2
sin = iv.sin
def arcsin(x):
    # monotone: bracket by bisection with interval sin, x point-like interval in [0, 1/2]
    lo, hi = mp.mpf(0), mp.mpf(1)
    for _ in range(190):
        m = (lo + hi) / 2
        if sin(I(m)).b < x.a: lo = m
        elif sin(I(m)).a > x.b: hi = m
        else: break
    return iv.mpf([lo, hi])
n = 0; bad = 0
def ge(name, x, y):
    global n, bad
    n += 1; ok = x.a >= y.b
    bad += not ok
    f = lambda t: mp.nstr(mp.mpf(t), 9)
    print(('ok  ' if ok else 'BAD ') + f'{name}: {f(x.a.a)} >= {f(y.b.b)}')
def eq(name, x, y):     # exact rational comparison
    global n, bad
    n += 1; ok = x == y; bad += not ok
    print(('ok  ' if ok else 'BAD ') + f'{name}: {x} = {y} (exact)')
mp.dps = 60
e6 = q(1, 10**6); u0 = 1 / sqrt(I(33)); s0 = I(35)
print('--- 7.2')
ge('s\' >= 33', q(99, 100) * 35, I(33))
ge('iota: 2|a|^-2 <= 1e-132', I(10)**-132, 2 * exp(-s0**2 / 4 + q(1, 100)))
print('--- 7.4, interval of heights')
ge('(a) 66(cosh1/2-cosh1/4) >= 2pi', 66 * (cosh(q(1, 2)) - cosh(q(1, 4))), 2 * pi)
ge('(b) 2.7^2-1 >= 2pi', q(27, 10)**2 - 1, 2 * pi)
ge('2.7/sqrt33 <= .4701', q(4701, 10000), q(27, 10) * u0)
print('--- 7.4, |D|>=1')
ge('(a) .399', exp(-1 - e6) * (2 * cosh(I(1)) - 2), q(399, 1000)); ge('.399>9/25', q(399, 1000), q(9, 25))
ge('(b) .424', exp(-q(9402, 10000) - e6) * (2 * cosh(I(1)) - 2), q(424, 1000)); ge('.424>1/4', q(424, 1000), q(1, 4))
r = -log(1 - exp(I(-1))) / exp(I(-1)); print('     quotient at 1/e =', mp.nstr(mp.mpf(r.a.a), 12)); ge('quotient <= 5/4', q(5, 4), r)
print('--- 7.4 (a), |D|<1')
c = (q(3, 2) + e6) / (2 * sinh(q(1, 4))); ge('t<=2.97/s\'', q(297, 100), c); eq('2.97/33=.09', Fr(297, 3300), Fr(9, 100))
ge('arcsin factor: 2.975', q(2975, 1000), q(297, 100) * arcsin(q(9, 100)) / q(9, 100))
ge('15.94', q(1594, 100), cosh(q(1, 2)) * q(2975, 1000)**2 + 2 * q(2975, 1000)); ge('.4831', q(4831, 10000), q(1594, 3300))
ge('.4831<pi/2', pi / 2, q(4831, 10000)); ge('1.07', 2 - 2 * sin(q(4831, 10000)), q(107, 100)); ge('.393', q(107, 100) * exp(-1 - e6), q(393, 1000)); ge('.393>9/25', q(393, 1000), q(9, 25))
print('--- 7.4 (b), |D|<1')
ds = arcsin((q(1, 2) + u0 + e6 / 2) * u0); ge('delta*', q(1177, 10000), ds)
rt = cosh(q(27, 10) * u0) * (ds / u0)**2 + 2 * ds; ge('r_tau <= .7432', q(7432, 10000), rt)
ge('1.3535', q(13535, 10000), 2 * sin(q(7432, 10000))); ge('.252', exp(-q(9402, 10000) - e6) * (2 - q(13535, 10000)), q(252, 1000)); ge('.252>1/4', q(252, 1000), q(1, 4))
for d1, d2, v in ((q(0), q(1, 2), q(29, 100)), (q(1, 2), q(3, 4), q(16, 100)), (q(3, 4), q(1), q(6, 100))):
    ge(f'g on [{mp.nstr(mp.mpf(d1.a.a),3)},{mp.nstr(mp.mpf(d2.a.a),3)}]', log(2 * cosh(d1) - q(13535, 10000)) / 2 - d2 / 2 + q(5, 4) * exp(-d2), v)
print('--- 7.5')
ge('2.27', q(227, 100), q(1, 100) + 2 * log(2 * cosh(I(1))) + I(10)**-100); ge('1.187', q(1187, 1000), q(101, 100) * sinh(I(1)))
ge('1.397', q(1397, 1000), q(1, 100) + 2 * log(I(2)) + I(10)**-100)
ge('1/(100U) <= 1e-100', I(10)**-100, exp(-s0**2 / 4 + q(1, 100)) / 400)
ge('.53', q(53, 100), q(101, 100) * sinh(q(1, 2)))
X = exp(q(1, 2) - e6)
ge('||e|| >= 1.627', sqrt(1 + X), q(1627, 1000)); ge('-.98', log(q(39, 100) * q(6, 10) * (q(1627, 1000) - I(10)**-120)) - q(1, 100), -q(98, 100))
ge('cone .398', (X - 1) / sqrt(1 + X), q(398, 1000)); ge('||l||<=2', I(2), sqrt(1 + exp(I(1))))
ge('cone closes with .39', (q(398, 1000) * q(1627, 1000) - 2 * I(10)**-120) / (q(1627, 1000) + I(10)**-120), q(39, 100))
# the three errors in Lemma 4 (own bounds): eta1*||e||, eta2, matrix error; in units exp(.53 s)|a|^-2
e1 = sqrt(1 + exp(I(1))) * exp(-q(1, 4)) / (q(39, 100) * q(6, 10)); e2 = (exp(-q(1, 4)) + I(10)**-100) / q(6, 10); e3 = q(1, 100) / (q(39, 100) * q(6, 10))
print('     contributions', [mp.nstr(mp.mpf(t.b.b), 5) for t in (e1, e2, e3)]); ge('sum <= 12', I(12), e1 + e2 + e3)
ge('1e-120', I(10)**-120, 12 * exp(q(53, 100) * 35 + q(1, 100) - s0**2 / 4))
eq('4.23', 2 * Fr(98, 100) + Fr(227, 100), Fr(423, 100)); ge('5.24', q(524, 100), 4 * q(423, 100) / 35 + 4 * q(1187, 1000)); ge('10.5', q(105, 10), 2 * q(524, 100))
ge('22.4', q(224, 10), 16 * q(1397, 1000)); ge('23', I(23), q(224, 10)); ge('.33', q(33, 100), q(23, 70))
print('--- 7.6')
# 1/tau <= sqrt(1.01 s); all functions of s below decrease for s >= 35
it = sqrt(q(101, 100) * 35)
ge('(100/tau)e^{.53s}|a|^-2 <= omega', exp(-s0**2 / 8), 100 * it * exp(q(53, 100) * 35 + q(1, 100) - s0**2 / 4)); ge('100 omega/tau <= 1e-60', I(10)**-60, 100 * it * exp(-s0**2 / 8))
ge('||e_K||, ||l_K|| <= 2', q(19, 10), sqrt(1 + exp(q(9402, 10000))))
ge('r\' <= omega', 100 / q(4701, 10000), q(21, 10) + q(5, 100) / q(4701, 10000) + 10)
ge('-2 from start and end', I(2), log(I(2)) + log(q(19, 10)))
r33 = sqrt(I(33))
ge('.401', q(401, 1000), 2 / (sqrt(I(3)) * pi) + q(2, 3) * exp(I(1)) * r33 * exp(-r33)); eq('.50125', Fr(5, 4) * Fr(401, 1000), Fr(50125, 100000))
x = q(27, 10) * u0
ge('2.305', q(2305, 1000), 4 / pi * 33 * sinh(x) * (cosh(x) - 1)); ge('tau-log cosh 2tau >= .08', q(4701, 10000) - log(cosh(q(9402, 10000))), q(8, 100))
ge('.1746', q(1746, 10000), q(10025, 10000) * u0); ge('3.88', q(388, 100), q(1, 100) + q(2305, 1000) + 2 * log(I(2)) + q(1746, 10000) + I(10)**-49)
ge('62.1', q(621, 10), 16 * q(388, 100)); ge('63', I(63), q(621, 10)); ge('.98', 1 - q(63, 4900), q(98, 100))
print('--- 7.7')
ge('.98/16 >= 1/17', q(98, 1600), q(1, 17)); ge('252 = 4*63', I(252), I(4) * 63)
print(n, 'inequalities,', bad, 'false')
