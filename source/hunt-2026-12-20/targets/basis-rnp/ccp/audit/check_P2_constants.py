"""Addendum (after the first verdict): the constants of audit-PCP/P2-local-basis-property.md, K = 16(7C+9).
High precision arithmetic (50 digits).  Every line: value, bound claimed in the text, ok.
"""
from decimal import Decimal as D, getcontext
getcontext().prec = 50
two = D(2)
r = lambda x: two ** D(x)              # 2^x
S0 = 1 / (1 - r('-0.5'))               # sum_{i>=0} 2^{-i/2}
S1 = S0 - 1                            # sum_{d>=1} 2^{-d/2}
q14 = 1 / (r('0.25') - 1)              # sum_{d>=1} 2^{-d/4}
q34 = 1 / (r('0.75') - 1)              # sum_{d>=1} 2^{-3d/4}
ok = True


def line(name, val, bound):
    global ok
    good = val <= D(bound)
    ok &= good
    print("%-58s %.5f <= %s  %s" % (name, val, bound, good))


line("Step 1 (iv): 4 + 6 + 6", D(16), '16')
line("Step 3: a_0-part, coefficient of C N(a): (1/2) S0 * 4", S0 / 2 * 4, '6.83')
line("Step 3: N(b), shifts: 2.02*(1/2)*2*S1", D('2.02') / 2 * 2 * S1, '4.88')
line("   factor of one shift: 2.002*1.003", D('2.002') * D('1.003'), '2.02')
line("Step 3: N(b), diagonal + shifts", D('1.001') + D('4.88'), '5.9')
line("Step 3: N(b), a_0-terms: (1/2)*S0*2", S0, '3.42')
line("Step 3: H(b): 1 + (1/2)(q34 + q14)", 1 + (q34 + q14) / 2, '4.4')
line("Step 3: H(b), a_0-term: (1/2) S0^{1/2}", S0.sqrt() / 2, '0.93')
line("Step 3: total, |a_0|: 1 + 3.42 + 0.93", D(1) + D('3.42') + D('0.93'), '5.35')
for C in ['1', '1.001', '2', '10', '1000']:
    c = D(C)
    line("Step 3: max of the coefficients minus (7C+6), C=%s" % C,
         max(D('5.35'), D('6.83') * c + D('5.9'), D('4.4')) - (7 * c + 6), '0')
line("Step 4: (sum_{j<h} 2^{j/2})^{1/2} / 2^{h/4}", (1 / (r('0.5') - 1)).sqrt(), '1.56')
line("Step 4: 1 + 2/(2^{1/2}-1)", 1 + 2 / (r('0.5') - 1), '5.83')
line("Step 4: 5.83*1.56", D('5.83') * D('1.56'), '9.1')
line("Step 4: 9.1/10 (because 2^{h/4} >= 10 D^{3/2})", D('0.91'), '1')
line("Step 4: (1/(2^{3/2}-1))^{1/2}", (1 / (r('1.5') - 1)).sqrt(), '0.74')
line("Step 4: 0.74*1.56", D('0.74') * D('1.56'), '1.2')
line("Step 4: total 6 + 1 + 1.2", D('8.2'), '9')
eps = D(1) / D(112)
line("K for C = 1 + 1/112: 16(7C+9)", 16 * (7 * (1 + eps) + 9), '257')
print("all ok:", ok)
