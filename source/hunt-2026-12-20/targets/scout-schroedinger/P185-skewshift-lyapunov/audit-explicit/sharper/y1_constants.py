# own interval check of every constant in part5.tex (sha256 0463cd9d...), s >= 15, h0 = exp(-s^2/16), h in [h0, 3 h0]
# all quantities are bounded for s in [15,16],[16,17],... by monotonicity: h0 decreasing, everything else explicit
from mpmath import iv, mp
iv.dps = 50; mp.dps = 50
R = iv.mpf; n = bad = 0
def ck(name, a, rel, b):
    global n, bad
    a, b = R(a), R(b); n += 1; g = (a.b <= b.a) if rel == '<=' else (a.a >= b.b) if rel == '>=' else (a.b < b.a) if rel == '<' else (a.a > b.b); bad += not g
    print(('ok  ' if g else 'BAD ') + '%s: %s %s %s' % (name, mp.nstr(mp.mpf(a.b if rel[0] == '<' else a.a), 12), rel, mp.nstr(mp.mpf(b.mid), 12)))
F = lambda p, q: R(p) / q
pi = iv.pi; exp, log, sqrt = iv.exp, iv.log, iv.sqrt
sinh = lambda x: (exp(x) - exp(-x)) / 2
cosh = lambda x: (exp(x) + exp(-x)) / 2
H = R([0, exp(-R(225) / 16).b])            # all possible h0
s0 = R(15); vp = R([0, H.b / 100])         # varpi
print('--- setting');
ck('h0 <= 1e-6', exp(-R(225) / 16), '<=', R('1e-6')); ck('s h0 at 15 <= 1e-4 (s e^{-s^2/16} decreases for s^2 >= 8)', 15 * exp(-R(225) / 16), '<=', R('1e-4'))
ck('g <= e^{varpi} h0^4 <= 1.01 h0^4', exp(vp), '<=', R('1.01'))
# iota = -log(1-g) <= g/(1-g) <= h0^3  <=>  1.01 h0/(1-g) <= 1
ck('iota/h0^3 <= 1', R('1.01') * H / (1 - R('1.01') * H**4), '<=', 1)
h = R([0, (3 * H).b]); sp = s0 - vp        # s' >= 15 - varpi
print('--- Lemma heights (delta0 = s\' h0^2/2)')
ck('e^{h+iota/2} <= 1.01', exp(h + H**3 / 2), '<=', R('1.01')); ck('pi/2*1.01 <= 1.59', pi / 2 * R('1.01'), '<=', R('1.59'))
ck('sigma <= (1/s\')(1+h0^2/2) <= .07', (1 + H**2 / 2) / sp, '<=', R('.07'))
ck('1.01/2 <= .51', R('1.01') / 2, '<=', R('.51')); ck('.51 delta0/(s\' h) = .255 h0^2/h <= h0', R('.51') / 2, '<=', 1)
ck('|cos w| >= sqrt(1-(.07+h0)^2) >= .99', sqrt(1 - (R('.07') + H)**2), '>=', R('.99')); ck('.51/.99 <= .52', R('.51') / R('.99'), '<=', R('.52'))
ck('h coth h <= 1 + h^2/3 -> coth h <= 1.01/h', 1 + h**2 / 3, '<=', R('1.01')); ck('2|1-h coth h| <= (2/3) h^2 <= h^2', F(2, 3), '<=', 1)
ck('1.01^2 <= 1.03', R('1.01')**2, '<=', R('1.03'))
ck('change of theta / delta0: .52(1.03/2 + 1.01 h0/s\' + h/s\') <= .3', R('.52') * (R('1.03') / 2 + R('1.01') * H / sp + h / sp), '<=', R('.3'))
ck('1.59 + .3 < 2', R('1.59') + R('.3'), '<', 2)
ck('|1-(h+iota/2)coth h|/h^2 <= 1/3 + 1.01/2 <= 1', F(1, 3) + R('1.01') / 2, '<=', 1)
ck('Phi\' lower: 2 sqrt(1-.07^2) >= 1.99', 2 * sqrt(1 - R('.07')**2), '>=', R('1.99'))
ck('Phi\' upper: 2(1+h^2) + 2h^2/(s\'^2 .99) <= 2.01', 2 * (1 + h**2) + 2 * h**2 / (sp**2 * R('.99')), '<=', R('2.01'))
ck('1.99*3/2 >= 2.9', R('1.99') * 3 / 2, '>=', R('2.9')); ck('2.01*8/2 <= 8.1', R('2.01') * 4, '<=', R('8.1')); ck('10.1 s\' h0^2 < 2 pi', R('10.1') * R('1.01') * 15 * H**2, '<', 2 * pi)
ck('2.9 > 2 (same sign impossible)', R('2.9'), '>', 2)
print('--- Lemma bessel')
# zeta(3/2) by sum to N plus integral bounds
N = 4000; Z = R(0)
for k in range(1, N + 1): Z += 1 / (R(k) * sqrt(R(k)))
Z += R([(2 / sqrt(R(N + 1))).a, (2 / sqrt(R(N))).b])
ck('zeta(3/2) < 2.6124', Z, '<=', R('2.6124')); print('     enclosure of zeta(3/2) from 4000 terms:', mp.nstr(mp.mpf(Z.a), 8), mp.nstr(mp.mpf(Z.b), 8), ' mpmath value', mp.nstr(mp.zeta(1.5), 12))
ck('2.6124/sqrt(pi) (1-14.9^-2)^{-1/2} <= 1.48', R('2.6124') / sqrt(pi) / sqrt(1 - 1 / R('14.9')**2), '<=', R('1.48'))
ck('sinh 1 <= 1.2', sinh(R(1)), '<=', R('1.2')); ck('1 + iota/2 + log 2 <= 2', 1 + H**3 / 2 + log(R(2)), '<=', 2)
print('--- Lemma growth')
ck('|Im zeta| <= s\' sinh h <= 3.03*1.17e-5 <= .01', R('1.01') * 3 * 15 * H * R('1.01'), '<=', R('.01')); ck('||e_K|| <= sqrt(1+e^{2h}) <= 1.5', sqrt(1 + exp(2 * h)), '<=', R('1.5'))
ck('2h - iota >= h', 1 - H**2, '>=', 0); ck('s\'/2 >= 7', sp / 2, '>=', 7)
ck('g/delta0 <= .15 h0^2', R('1.01') / 7, '<=', R('.15')); ck('omega/h <= .3 h0', 2 * R('.15'), '<=', R('.3') + R('1e-40'))
om = R('.3') * H * h                    # omega <= .3 h0 h
ck('|v2| <= e^h + omega <= 1.02', exp(h) + om, '<=', R('1.02')); ck('|rho1|/g <= e^{.01}*1.02 <= 1.1', exp(R('.01')) * R('1.02'), '<=', R('1.1'))
ck('|eta|/h0 <= 1.5*.3 + 1.1*.15 <= 1', R('1.5') * R('.3') + R('1.1') * R('.15'), '<=', 1); ck('1-h0 >= .99', 1 - H, '>=', R('.99'))
ck('rho2: e^{.01} <= 1.02', exp(R('.01')), '<=', R('1.02')); ck('rho2: 1.02*1.5 omega <= 1.6 omega', R('1.02') * R('1.5'), '<=', R('1.6')); ck('(1.5+omega) <= 1.6', R('1.5') + om, '<=', R('1.6'))
ck('1.6 varpi/h <= .016 <= .02', R('1.6') / 100, '<=', R('.02')); ck('(1.6 omega + 1.1 g)/h <= h0', R('1.6') * R('.3') + R('1.1') * R('1.01') * H**2, '<=', 1)
ck('(1.02+.02+h0)/.99 <= 2', (R('1.04') + H) / R('.99'), '<=', 2)
ck('|mu| >= .99*7/1.01/h0 >= 1/h0', R('.99') * 7 / R('1.01'), '>=', 1)
ck('|log|1+eta|| <= 1.1 h0', 1 / (1 - H), '<=', R('1.1')); ck('.01 + 6 + h0^2 + 1.1 <= 9', R('.01') + 6 + H**2 + R('1.1'), '<=', 9)
print('--- Proof of the theorem')
ck('2 log(e+1/e) + 2 varpi <= 3', 2 * log(exp(R(1)) + exp(-R(1))) + 2 * vp, '<=', 3)
ck('1.48 (1-varpi/15)^{-1/2} <= 1.481', R('1.48') / sqrt(1 - vp / 15), '<=', R('1.481')); ck('1.481/sqrt(15) < .4', R('1.481') / sqrt(s0), '<', R('.4'))
ck('upper: 3(1.2 s\'+2)+9 = 3.6 s\'+15', 3 * 2 + 9, '<=', 15); ck('lower: 3 + h0^2/2 + 9 <= 13', 3 + H**2 / 2 + 9, '<=', 13)
# (K + 13 h0 + h(1.2 s'+3))/(1-h) <= K + h0(4 s+26): need [K h + (13 h0 + 3 h0(1.2 s' + 3))]/(1-h) <= h0(4s+26) for s >= 15
q = 1 / (1 - h)
ck('lower: coefficient of s: 3.6(1+varpi)/(1-h) <= 4', R('3.6') * (1 + vp) * q, '<=', 4); ck('lower: constant (.4*3 + 22)/(1-h) <= 26', (R('1.2') + 22) * q, '<=', 26)
# e^{-s^2/16}(4s+26) sqrt(s) decreasing for s>=15: derivative of log: -s/8 + 4/(4s+26) + 1/(2s) < 0
ck('monotone: s/8 > 4/(4s+26)+1/(2s) at 15', s0 / 8, '>', F(4, 86) + F(1, 30)); ck('e^{-225/16}*86*sqrt(15) <= .01', exp(-R(225) / 16) * 86 * sqrt(s0), '<=', R('.01'))
ck('1.481 + .01 <= 3/2', R('1.481') + R('.01'), '<=', F(3, 2)); ck('6*2^{5/2} < 34', 6 * 4 * sqrt(R(2)), '<', 34)
ck('34*30^{-5/2} <= .007', 34 / (900 * sqrt(R(30))), '<=', R('.007'))
print('--- corollaries'); ck('.99/16 >= 1/17', R('.99') / 16, '>=', F(1, 17)); ck('34*2^{5/2} <= 193', 34 * 4 * sqrt(R(2)), '<=', 193); ck('34*30^{-5/2} <= .01', 34 / (900 * sqrt(R(30))), '<=', R('.01'))
print('%d inequalities, %d false' % (n, bad))
