# Audit of P128 (Theorem E and Theorem D): every numerical inequality that the two proofs use, recomputed with interval arithmetic (mpmath.iv).
# The names follow THEOREM-E-frozen-1735.md and CONSTRUCTOR-D-frozen-1735.md.  A line "OK" means: proved by interval arithmetic.
from mpmath import iv, mp
iv.dps = 30
two = iv.mpf(2)
def p2(x): return two**iv.mpf(x)                       # 2^x
def q(a, b): return iv.mpf(a) / iv.mpf(b)
bad = []
def ok(name, cond, val=None):
    s = 'OK ' if cond else 'BAD'
    if not cond: bad.append(name)
    print(s, name, '' if val is None else '   value in [%s, %s]' % (mp.nstr(mp.mpf(val.a), 8), mp.nstr(mp.mpf(val.b), 8)))
def geo(x): return x / (1 - x)                         # sum_{n>=1} x^n
lam = q(1, 32)
print('--- Section 1')
ok('1 - 0.02 >= 2^-lambda', (1 - q(2, 100)).a >= p2(-lam).b, p2(-lam))
v = p2(2 * lam) - p2(lam); ok('(b): h_j <= 2^{2 lambda} h_{j+1} if a_{j+1} <= 0.02', q(2, 100).b <= v.a, v)
ok('(b): 2 lambda = 1/16', (2 * lam).a == q(1, 16).a)
v = p2(-q(1, 16)); ok('(d): M_{j-1} >= M_j/2', v.a >= 0.5, v)
v = 4 * iv.exp(-2); ok('(e): max t^2 e^-t <= 1', v.b <= 1, v)
print('--- Lemma 1')
v = 1 + q(51, 49); ok('(a): r/L + 0.51 <= 3 r/L if r/L >= 0.49', v.b <= 3, v)
v = q(101, 100) / (1 - p2(-q(15, 16))); ok('(b): 1.01 sum_{n>=0} 2^{-15n/16} <= 3', v.b <= 3, v)
S316 = geo(p2(-q(3, 16))); ok('(b): 6 sum_{n>=1} 2^{-3n/16} <= 50', (6 * S316).b <= 50, 6 * S316)
print('--- Lemma 2')
v = geo(p2(-(q(1, 2) - lam))); ok('(T0) central: sum 2^{-(1/2-lambda)n} <= 3', v.b <= 3, v)
z2 = iv.pi**2 / 6
v = 2 * z2 / q(45, 100)**2; ok('(T0) other: 2 zeta(2)/0.45^2 <= 17', v.b <= 17, v)
w = 17 * geo(p2(-(1 - 3 * lam))); ok('(T0) other: 17 sum 2^{-(1-3 lambda)n} <= 20', w.b <= 20, w)
v = 4 * z2 / q(9, 10)**2; ok('(T1): 4 zeta(2)/0.81 <= 9', v.b <= 9, v)
v = p2(-q(3, 16)); ok('(T2): 2^{-3/16} <= 0.88', v.b <= 0.88, v)
ok('(T2): 1 - 0.88 - 0.01 >= 0.1, 0.1*0.49 >= 0.04', (1 - q(89, 100)).a >= 0.1 and (q(1, 10) * q(49, 100)).a >= 0.04)
v = 12 * S316; ok('(T2): 12 sum 2^{-3n/16} <= 90', v.b <= 90, v)
v = q(1, 4) - 2 * lam; ok('(T2) other: exponent 1/4 - 2 lambda > 0', v.a > 0, v)
print('--- Lemma 3')
v = 4 * q(3, 4) * 0 + q(3, 100) / 4 * 400; ok('Claim: 0.0075*400 > 1', v.a > 1, v)
v = q(16, 9); ok('Claim: 16/9 <= 2', v.b <= 2, v)
v = iv.mpf(2) * 801; ok('(X1): 2(1 + 2*400) <= 1700', v.b <= 1700, v)
S1516 = 1 / (1 - p2(-q(15, 16))); v = 2 * S1516; ok('(X2),(X4): 2 sum_{n>=0} 2^{-15n/16} <= 4.4', v.b <= 4.4, v)
ok('(X3): 0.49 - 1/800 - 0.02 >= 0.4', (q(49, 100) - q(1, 800) - q(2, 100)).a >= 0.4)
v = q(1, 100) - q(1, 800); ok('not near: 0.01 - 1/800 >= 0.008', v.a >= 0.008, v)
v = q(7, 16)**2 / 2; ok('(3.5) = (eq:twelve): (7/16)^2/2 >= 1/12', v.a >= q(1, 12).b, v)
v = (1 - q(1, 8)) / 13; ok('|b-theta| >= |x\'-theta|/26', v.a >= q(1, 26).b, v)
ok('26^2 = 676 <= 700', 26**2 == 676)
v = q(49, 100) / 12; ok('(3.7): 0.49/12 >= 1/25', v.a >= q(1, 25).b, v)
v = q(1, 8) + q(1, 40); ok('(3.7): r/2 + kappa r <= 0.3 d (kappa <= 0.1, r <= d/4)', v.b <= 0.3, v)
print('--- Section 7')
v = 12 * geo(p2(-q(1, 4))); ok('12 sum 2^{-n/4} <= 72', v.b <= 72, v)
v = q(1, 4) - 2 * lam; ok('exponent 1/4 - 2 lambda > 0', v.a > 0, v)
print('--- Theorem D')
v = 1 / q(49, 100); ok('1/0.49 <= 2.1', v.b <= 2.1, v)
v = q(21, 1000); ok('2.1/100 <= 1/40', v.b <= q(1, 40).a, v)
v = q(49, 400); ok('0.49/4 >= 1/9', v.a >= q(1, 9).b, v)
v = q(49, 100) - q(125, 1000); ok('0.49 - 0.125 >= 1/3', v.a >= q(1, 3).b, v)
mp.dps = 30
s = 2 * mp.psi(1, mp.mpf(7) / 16); ok('2 sum (n-9/16)^-2 <= 16', s <= 16); print('     value', mp.nstr(s, 10))
ok('e <= 3', iv.exp(1).b <= 3)
v = iv.mpf(1) / 10**4; ok('R >= 100/c_0 implies eps_bar <= 10^-4, so 100 eps_bar <= 1/4 (needed for tau = 1/4)', (100 * v).b <= 0.25)
print('\nBAD items:', bad)
