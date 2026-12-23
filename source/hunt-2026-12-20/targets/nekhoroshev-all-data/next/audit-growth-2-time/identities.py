#!/usr/bin/env python3
"""Audit of GROWTH-2 (Theorem 2): every algebraic identity of sections 1 and 2, own code (sympy, exact)."""
import sympy as sp, itertools
ok = lambda name, e: print(('ok    ' if e else 'FAIL  ') + name)
z0 = lambda e: sp.expand(sp.together(e)) == 0 or sp.simplify(e) == 0

# (1.1), (1.2): one step, m = M_{r-1}
m, u, t, M0 = sp.symbols('m u t M0')
Mr, al, be, g = m + u**2, m + u**2 - t**2, m - t**2 - 2*u*t, m - t**2 - u*t
ok('(1.2) sums', z0(Mr + 2*g - m - al - be)); ok('(1.2) squares', z0(Mr**2 + 2*g**2 - m**2 - al**2 - be**2))
# (1.4): the functions of [G, (1.1)] at xi = 1 + t/u, g/M0, scaled by M0
xi = 1 + t/u; P = m - g; a, b = P/(xi - 1), -P/xi
ok('(1.4) M_r', z0(m + a + b - Mr)); ok('(1.4) alpha_r', z0(g + a - al)); ok('(1.4) beta_r', z0(g + b - be)); ok('(1.4) P_r = t(t+u)', z0(P - t*(t + u)))
Jac = sp.Matrix([[sp.diff(xi, u), sp.diff(xi, t)], [sp.diff(g/M0, u), sp.diff(g/M0, t)]])
ok('Jacobian 2t(t+u)/(M0 u^2)', z0(Jac.det() - 2*t*(t + u)/(M0*u**2)))
# E_0..E_3
E = [u**2, u**2 - t**2, -t**2 - 2*u*t, -t**2 - u*t]
ok('E_0 = E_1+E_2-2E_3', z0(E[0] - E[1] - E[2] + 2*E[3])); ok('E_1E_2 = 2E_1E_3+2E_2E_3-3E_3^2', z0(E[1]*E[2] - 2*E[1]*E[3] - 2*E[2]*E[3] + 3*E[3]**2))
mon2 = [u**2, u*t, t**2]; mon4 = [u**4, u**3*t, u**2*t**2, u*t**3, t**4]
co = lambda e, mon: [sp.Poly(sp.expand(e), u, t).coeff_monomial(x) for x in mon]
ok('E_1,E_2,E_3 basis', sp.Matrix([co(e, mon2) for e in E[1:]]).rank() == 3)
ok('E_1^2,E_2^2,E_3^2,E_1E_3,E_2E_3 independent', sp.Matrix([co(e, mon4) for e in (E[1]**2, E[2]**2, E[3]**2, E[1]*E[3], E[2]*E[3])]).rank() == 5)
ok('two different E_j are independent', all(sp.Matrix([co(E[i], mon2), co(E[j], mon2)]).rank() == 2 for i, j in itertools.combinations(range(4), 2)))
# table of (iv): solve the system of polynomial equations completely, for all integers p, p', p''
p1, p2, p3, q1, q2, q3 = sp.symbols('p1 p2 p3 q1 q2 q3')
n2, n2s = p1*E[1] + p2*E[2] + p3*E[3], q1*E[1] + q2*E[2] + q3*E[3]
target = lambda P_: P_[0]*E[1]**2 + P_[1]*E[2]**2 + P_[2]*E[3]**2
eqs = [c for c in co(n2**2 + n2s**2 - (p1 + q1)*E[1]**2 - (p2 + q2)*E[2]**2 - (p3 + q3)*E[3]**2, mon4)]
sols = set()
for (x1, y1) in ((0, 0), (0, 1), (1, 0), (1, 1)):
    for (x2, y2) in ((0, 0), (0, 1), (1, 0), (1, 1)):
        e = [sp.expand(c.subs({p1: x1, q1: y1, p2: x2, q2: y2})) for c in eqs]
        e = [c for c in e if c != 0]
        s = sp.solve(e, [p3, q3], dict=True) if e else [{}]
        for d in s:
            P3, Q3 = d.get(p3, p3), d.get(q3, q3)
            sols.add((x1, x2, P3, y1, y2, Q3))
print('      solutions of (1.8) with pi, pi_1, pi\', pi_1\' in {0,1} (pi, pi\', pi\'\'; pi_1, pi_1\', pi_1\'\'):')
names = {(0, 0, 0): '0', (1, 0, 0): 'E1', (0, 1, 0): 'E2', (0, 0, 1): 'E3', (1, 1, -2): 'E0'}
good = True
fam = set()
for s in sorted(sols, key=str):
    free = [x for x in s if getattr(x, 'free_symbols', None)]
    if free: # one-parameter family: here integrality of p'' has to be used
        fam.add(s); continue
    n_, ns_ = names.get(tuple(s[:3])), names.get(tuple(s[3:]))
    good &= n_ is not None and ns_ is not None
    print('       ', s, n_, ns_)
print('        families that need the integrality of p\'\':', [str(x) for x in fam])
for s in fam:
    # sum = P3+Q3 = p'' integer and P3^2+Q3^2 = p'' + 6*pi*pi' + 6*pi_1*pi_1': (P3-Q3)^2 = 2(p''+6..)-p''^2 >= 0
    c = 6*(s[0]*s[1] + s[3]*s[4]); vals = set()
    for k in range(-60, 61):
        disc = 2*(k + c) - k*k
        if disc >= 0:
            r = sp.sqrt(disc); vals.add((k, sp.nsimplify((k + r)/2), sp.nsimplify((k - r)/2)))
    print('        family', s, 'integer p\'\':', sorted(vals, key=str))
ok('all quadratic parts are in {0,E0,E1,E2,E3} (isolated solutions)', good)
# (v)-(vii)
x, y, m1 = sp.symbols('x y m1')
F = 2*(2*(m + u**2)**2 + y**2 - x**2) - (2*(m + u**2) + y - x)**2
ok('(vii) F = -4(y-x)u^2 + (y-x)(y+3x-4m)', z0(F + 4*(y - x)*u**2 - (y - x)*(y + 3*x - 4*m)))
ok('(vi) E_1, E_2, E_3 are products of two non-proportional linear forms', all(len(sp.factor_list(e)[1]) == 2 and all(k == 1 for _, k in sp.factor_list(e)[1]) for e in E[1:]))
# (b)
f0, f1, f2, f3, ph0, ph1, ph2, ph3 = sp.symbols('f0 f1 f2 f3 ph0 ph1 ph2 ph3')
def Fs(th):
    f = [M0 + ph0, M0 + ph1, M0 + ph2, M0 + ph3]
    S = th[1]*f[1] + th[2]*f[2] + th[3]*f[3] - th[0]*f[0]; Q = f[1]**2 + f[2]**2 + f[3]**2 - f[0]**2
    return sp.Poly(sp.expand(2*Q - S**2), M0)
good = True
for th in itertools.product((1, -1), repeat=4):
    k = th[1] + th[2] + th[3] - th[0]; good &= Fs(th).coeff_monomial(M0**2) == 4 - k*k
ok('(b) coefficient of M0^2 is 4 - kappa^2 for all 16 sign patterns', good)
c = Fs((-1, 1, 1, -1)); ok('(b) kappa=2: coefficient of M0 is 8(ph3-ph0), degree 1', c.degree() == 1 and z0(c.coeff_monomial(M0) - 8*(ph3 - ph0)))
S = f1 + f2 - f3 - f0; Q = f1**2 + f2**2 + f3**2 - f0**2; n, ns = f1 + f2 - f0, -f3
ok('(b) kappa=0: F-(n-n\')^2 = -4(f0-f1)(f0-f2)', z0(2*Q - S**2 - (n - ns)**2 + 4*(f0 - f1)*(f0 - f2)) and z0(S - n - ns))
# Lemma 10
Y = sp.symbols('Y'); G = sp.Function('G')(Y); h = sp.sqrt(G)
N = 4*G**2*G.diff(Y, 3) - 6*G*G.diff(Y)*G.diff(Y, 2) + 3*G.diff(Y)**3
ok("h''' = N/(8F^(5/2))", sp.simplify(h.diff(Y, 3) - N/(8*G**sp.Rational(5, 2))) == 0)
for l in range(1, 5):
    c_ = sp.symbols('c0:%d' % (l + 1)); F_ = sum(c_[i]*Y**i for i in range(l + 1))
    N_ = sp.Poly(sp.expand(4*F_**2*F_.diff(Y, 3) - 6*F_*F_.diff(Y)*F_.diff(Y, 2) + 3*F_.diff(Y)**3), Y)
    print('      degree of F = %d: degree of N = %d (bound 3l-3 = %d), leading coefficient %s' % (l, N_.degree(), 3*l - 3, sp.factor(N_.LC())))
# Lemma 11
c0, c1, c2, c3, c4, v = sp.symbols('c0:5 v'.replace('c0:5', 'c0 c1 c2 c3 c4'))
F_ = c4*v**4 + c3*v**3 + c2*v**2 + c1*v + c0; W = 8*c4**2*v**2 + 4*c3*c4*v + 4*c2*c4 - c3**2
N1 = 8*c1*c4**2 - 4*c2*c3*c4 + c3**3; N0 = 64*c0*c4**3 - (4*c2*c4 - c3**2)**2
ok('64c4^3 F = W^2 + 8c4 N1 v + N0', z0(64*c4**3*F_ - W**2 - 8*c4*N1*v - N0))
ok('l=2: F = c2(v+c1/2c2)^2-(c1^2-4c0c2)/4c2', z0(c2*v**2 + c1*v + c0 - c2*(v + c1/(2*c2))**2 + (c1**2 - 4*c0*c2)/(4*c2)))
# (2.17): derivative of Gamma, from [G,(2.3)], with errors omitted
z, w = sp.symbols('z w'); B, C, D, Bb, Cb, Db, zb, wb = sp.symbols('B C D Bb Cb Db zb wb'); oB, oC, oD = sp.symbols('oB oC oD')  # z = z_r, w = z_{r-1}
RB = oB*B + 6*z*wb*D**2*Cb; RC = oC*C + 6*z*wb*D**2*Bb; RDb = oD*Db + 12*z*wb*Bb*Cb*D
dG = (-sp.I*RB)*C*Db**2 + B*(-sp.I*RC)*Db**2 + 2*B*C*Db*(sp.I*RDb)
want = sp.I*(2*oD - oB - oC)*B*C*Db**2 + sp.I*z*wb*(24*B*Bb*C*Cb*D*Db - 6*(D*Db)**2*(B*Bb + C*Cb))
ok('formula for dGamma_r/dtau', z0(dG - want))
