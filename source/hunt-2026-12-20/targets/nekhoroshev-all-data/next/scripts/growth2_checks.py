"""Sanity checks for GROWTH-2.md (not used in the proofs): symbolic identities, the case table in Lemma 9, the box in
Proposition 12 (exact integers), the numerical constants (exact fractions), and Lemma 10 on some families of polynomials."""
import itertools, math, random
from fractions import Fraction as Fr
import sympy as sp

def zero(e): return sp.simplify(sp.expand(e)) == 0
res = []
def ok(name, cond):
    res.append(bool(cond)); print(("ok    " if cond else "FAIL  ") + name, flush=True)

# --- identities
m, u, t = sp.symbols('m u t')
E0, E1, E2, E3 = u**2, u**2 - t**2, -t**2 - 2*u*t, -t**2 - u*t
M, al, be, g = m + E0, m + E1, m + E2, m + E3
ok("(1.2) sums", zero(M + 2*g - m - al - be)); ok("(1.2) squares", zero(M**2 + 2*g**2 - m**2 - al**2 - be**2))
ok("E0 = E1+E2-2E3", zero(E0 - E1 - E2 + 2*E3)); ok("E1E2 = 2E1E3+2E2E3-3E3^2", zero(E1*E2 - 2*E1*E3 - 2*E2*E3 + 3*E3**2))
quart = [E1**2, E2**2, E3**2, E1*E3, E2*E3]
mat = sp.Matrix([[sp.Poly(sp.expand(q), u, t).coeff_monomial(u**(4-j)*t**j) for j in range(5)] for q in quart])
ok("five products independent (det = %s)" % mat.det(), mat.det() != 0)

# --- case table of Lemma 9 (iv)
P, P1 = sp.symbols('P P1', real=True)
allowed = [sp.Integer(0), E0, E1, E2, E3]; good = True; rows = 0
for a, b, a1, b1 in itertools.product((0, 1), repeat=4):
    eqs = [P + P1 - (P**2 - 6*a*b + P1**2 - 6*a1*b1), a*(P + 2*b) + a1*(P1 + 2*b1), b*(P + 2*a) + b1*(P1 + 2*a1)]
    eqs = [e for e in map(sp.expand, eqs) if e != 0]
    if (a, b, a1, b1) == (0, 0, 0, 0):   # here p'' = P+P1 = P^2+P1^2 is an integer: 0 <= 2p''-p''^2
        sols = [(x, y) for x in (0, 1) for y in (0, 1)]
    else:
        sols = [(s[P], s[P1]) for s in sp.solve(eqs, [P, P1], dict=True)]
    good &= len(sols) > 0
    for x, y in sols:
        rows += 1
        n2, n2p = a*E1 + b*E2 + x*E3, a1*E1 + b1*E2 + y*E3
        good &= any(zero(n2 - q) for q in allowed) and any(zero(n2p - q) for q in allowed)
ok("case table: all %d solutions have n2, n2' in {0,E0,E1,E2,E3}" % rows, good)

# --- Lemma 9 (vii) and (b)
x, y, X0, p0, p1, p2, p3 = sp.symbols('x y X0 p0 p1 p2 p3')
ok("(vii) F = (y-x)(y+3x-4M)", zero(2*(2*M**2 + y**2 - x**2) - (2*M + y - x)**2 - (y - x)*(y + 3*x - 4*M)))
f0, f1, f2, f3 = (X0 + q for q in (p0, p1, p2, p3))
def Fc(th, th0): return sp.expand(2*(f1**2 + f2**2 + f3**2 - f0**2) - (th[0]*f1 + th[1]*f2 + th[2]*f3 - th0*f0)**2)
F4 = sp.Poly(Fc((1, 1, 1), -1), X0); F2 = sp.Poly(Fc((1, 1, -1), -1), X0)
ok("(b) kappa=4: coefficient of M0^2 is -12", F4.coeff_monomial(X0**2) == -12)
ok("(b) kappa=2: degree 1 in M0, coefficient 8(p3-p0)", F2.degree() == 1 and zero(F2.coeff_monomial(X0) - 8*(p3 - p0)))
ok("(b) kappa=0: F = (n-n')^2 - 4(f0-f1)(f0-f2)", zero(Fc((1, 1, -1), 1) - ((f1 + f2 - f0 + f3)**2 - 4*(f0 - f1)*(f0 - f2))))

# --- Lemma 10, 11
yy = sp.symbols('yy'); FF = sp.Function('F')(yy)
N = 4*FF**2*FF.diff(yy, 3) - 6*FF*FF.diff(yy)*FF.diff(yy, 2) + 3*FF.diff(yy)**3
ok("h''' = N/(8 F^(5/2))", sp.simplify(sp.sqrt(FF).diff(yy, 3) - N/(8*FF**sp.Rational(5, 2))) == 0)
c0, c1, c2, c3, c4, v = sp.symbols('c0:5 v')
Wp = 8*c4**2*v**2 + 4*c3*c4*v + 4*c2*c4 - c3**2; N1 = 8*c1*c4**2 - 4*c2*c3*c4 + c3**3; N0 = 64*c0*c4**3 - (4*c2*c4 - c3**2)**2
ok("64 c4^3 F = W^2 + 8 c4 N1 v + N0", zero(64*c4**3*(c0 + c1*v + c2*v**2 + c3*v**3 + c4*v**4) - Wp**2 - 8*c4*N1*v - N0))

# --- box of Proposition 12: step 1 holds for every L >= 1
rnd = random.Random(3); bad = 0; pts = 0; worst = [0.0, 0.0, 0.0]
for J, R, L in ((1, 3, 1), (1, 3, 10**6), (2, 3, 7), (5, 3, 1000), (12, 4, 10**9), (60, 3, 10**5), (300, 17, 10**12), (6000, 3, 10**8)):
    us = 10*J*L; Ms = (R*us)**2; Th = 1 + Fr(J, R*R)
    for rep in range(6):
        pick = (lambda: 0) if rep == 0 else (lambda: L - 1) if rep == 1 else (lambda: rnd.randrange(L))
        Mj = Ms + pick(); f = [Mj]; good = Ms <= Mj and 100*Mj <= 101*Ms; low = 0
        for r in range(1, J + 1):
            mr = Ms + (r - 1)*us**2; s = math.isqrt(mr); s += s*s < mr
            uu, tt = us + pick(), s + pick(); mm = f[0] if r == 1 else Mj
            a_, b_, g_ = mm + uu*uu - tt*tt, mm - tt*tt - 2*uu*tt, mm - tt*tt - uu*tt
            Mj = mm + uu*uu; good &= R*R*Mj >= Ms*(R*R + r); low = max(low, abs(a_), abs(b_), abs(g_)); f += [a_, b_, g_, Mj]
        good &= low*low*R*R <= 9*Th*Ms*Ms and 10*max(map(abs, f)) <= 12*Th*Ms
        H = 3*Th*Ms; good &= H == 300*J*J*(R*R + J)*L*L
        for _ in range(200):
            q = [rnd.choice(f)*rnd.choice((1, -1)) for _ in range(4)]
            good &= 2*(q[0]**2 + q[1]**2 + q[2]**2 - q[3]**2) - (q[0] + q[1] + q[2] - q[3])**2 <= H*H
        pts += 1; bad += not good
        worst[0] = max(worst[0], float(low*R/Ms)/float(Th)**0.5); worst[1] = max(worst[1], float(Fr(max(map(abs, f)), Ms)/Th))
ok("box: (1.10) and F <= H^2 at %d points; max |low| R/(sqrt(Theta) M_*) = %.3f (<= 3), max |f|/(Theta M_*) = %.3f (<= 1.2)" % (pts, worst[0], worst[1]), bad == 0)

# --- constants
ok("(1.02e7)^9 <= 1.2e63 and 1.2e63*300 <= 1e66", (102*10**5)**9 <= 12*10**62 and 12*10**62*300 <= 10**66)
ok("32e6*J^6 <= L/4 at J=1, R=3", 32*10**6*4 <= 10**66*10)
J = 400; c7 = Fr(1, 10**10); eta = Fr(1, 40*J); e2 = eta**2; Je = Fr(1, 1600)  # Je = J^2 eta^2
EE = 4800*c7                                      # calE / eta^2
ok("calE <= 1e-6 eta^2", EE <= Fr(1, 10**6))
ok("p1 <= 6.001 J", 6 + 2*e2/J + 7*EE*e2 <= Fr(6001, 1000))
gam = 1 + e2 + 4*EE*e2
ok("(2.17) first term <= 216.1", 12*Fr(6001, 1000)*(3 + 5*EE)*gam <= Fr(2161, 10))
ok("(2.17) sum <= 218", Fr(2161, 10) + Fr(61, 10)/J + 3*1600*c7/J**2 <= 218)
ok("norms: ||K|| <= 12.01, ||E|| <= 36.01", 12*gam <= Fr(1201, 100) and 6*Fr(6001, 1000)*(1 + EE) <= Fr(3601, 100))
K2 = Fr(14425, 100); ok("12.01^2 <= 144.25", Fr(1201, 100)**2 <= K2)
d1 = (2*Fr(3601, 100)*K2 + 2*Fr(1201, 100)*2616)*(1 + Fr(1, 10**6)); ok("(a) derivative %.1f <= 73300" % float(d1), d1 <= 73300)
ok("(a) 73300/80 <= 917", Fr(73300, 80) <= 917)
eps0 = 1600*c7*e2; Jeps1 = 1600*c7*e2             # bounds for eps_0 and J eps_1 (absolute)
Kz0 = (6*eta*(1 + 5*EE*e2) + Fr(1201, 100)*eps0)**2; ok("(a) ||Kz(0)||^2 <= 36.001 eta^2", Kz0 <= Fr(36001, 1000)*e2)
ok("(a) 300 eta eps_1 tau_1 <= 1e-3 eta^2", 300*eta*Jeps1/80 <= e2/1000)
ok("(a) total defect <= 0.01", 144*5*EE*e2 + 144*Fr(1, 10**6) + 2*Fr(2, 1000) + 144*5*EE <= Fr(1, 100))
ok("(b) 2.01 and 290/J <= 1", 2*(1 + e2 + EE*e2)*(1 + EE) + 10*EE <= Fr(201, 100) and Fr(14400, 100)*Fr(201, 100)*(1 + Fr(1, 10**6)) <= 290 and 290 <= J)
ok("(c) z_J", 290*J*(Fr(286, 100)*Fr(1666, 10000)**J*e2 + (eps0 + Jeps1)**2) <= e2/1000 and Fr(4081, 10000)**2 <= Fr(1666, 10000) and 1/Fr(5919, 10000)**2 <= Fr(286, 100))
nn = 2*Fr(3601, 100)*Fr(1201, 100) + 2616; ok("(d) ||N|| <= 3481, 6963", nn <= 3481 and 2*3481*(1 + Fr(1, 10**6)) <= 6963)
ok("(2.19) 49 J eta eps_1 <= 1e-3 eta^2 and 4*12.01*||z||/eta <= 49", 49*eta*Jeps1 <= e2/1000 and 4*Fr(1201, 100)*Fr(1001, 1000) <= 49)
low = 72 - (1834 + 1 + 6963)*Je - Fr(2, 100); ok("X_1' >= %.3f eta^2 >= 66 eta^2" % float(low), low >= 66)
ok("virial end: 33/6400 J^2eta^2 - c7 eta >= J^2eta^2/200", Fr(33, 6400)*Je - c7*eta >= Je/200 and Fr(25, 80) <= 1 and Fr(3, 80) <= 1)
ok("2.6: J/200 -> J/210", (1 - Fr(1, 1000)*Fr(1415, 100))**2/200 >= Fr(1, 210) and Fr(1415, 100)**2 >= 200)
ok("2.6: 0.99, 1.01", (1 - Fr(11, 10000))**2 >= Fr(99, 100) and (1 + Fr(11, 10000))**2 <= Fr(101, 100))
ok("2.1: constants 3.7 and 13", Fr(1202, 100)*Fr(11, 10) <= Fr(37, 10)**2 and 16*Fr(37, 10)*Fr(2452, 1000) <= 13**2 and Fr(2452, 1000)**2 >= Fr(601, 100))
ok("2.3: 8J+2 <= 8.01J, 8.01*6.01 <= 49", 8*J + 2 <= Fr(801, 100)*J and Fr(801, 100)*Fr(601, 100) <= 49)
ok("3.2: 220/(210*1.01) >= 1, 0.99*2 >= 1", Fr(220) >= 210*Fr(101, 100) and Fr(99, 100)*2 >= 1)

# --- Lemma 10, core inequality: if h = sqrt(F) is an integer at y0<y1<y2<y3 and h''' has no zero in [y0,y3], then
#     (y3-y0)^6 * max|h'''| / 6 >= 1.  Tested for consecutive integers y in [1, 3*10^5] with F(y) a perfect square.
#     (The final bound of Lemma 10 has large constants and says nothing for intervals of this size.)
Y = sp.symbols('Y')
fam = [Y, 2*Y**2 + 1, 2*Y**2 - 7, 3*Y**2 + 1, 5*Y**2 + 4, Y**2 + 720720, Y**2 + 3603600, Y**3, Y**2*(Y + 1), Y**2*(2*Y**2 - 1), Y**2*(Y**2 + 720720), 7*Y + 2, Y**3 - 2]
mn = None; quads = 0
for F in fam:
    Fi = sp.lambdify(Y, F, 'math'); d = [sp.lambdify(Y, sp.diff(F, Y, k), 'math') for k in range(4)]
    def h3(q):
        f, f1, f2, f3 = (float(g(q)) for g in d); return (4*f*f*f3 - 6*f*f1*f2 + 3*f1**3)/(8*f**2.5)
    sq = [q for q in range(1, 300001) if Fi(q) > 0 and math.isqrt(Fi(q))**2 == Fi(q)]
    for k in range(len(sq) - 3):
        a, b = sq[k], sq[k + 3]; smp = [h3(a + (b - a)*i/200) for i in range(201)]
        if min(smp) < 0 < max(smp): continue
        val = (b - a)**6*max(map(abs, smp))/6; quads += 1; mn = val if mn is None else min(mn, val)
ok("Lemma 10, spacing of square values: %d quadruples, min (y3-y0)^6 max|h3|/6 = %.4g (>= 1)" % (quads, mn), mn >= 1)

# --- (C1), (C2), (C3) at random points of the box of Proposition 12 with a smaller L (exact integers)
def rt(q):
    if q < 0: return None
    r = math.isqrt(q); return r if r*r == q else None
rnd = random.Random(8)
for J, R, L, reps in ((1, 3, 10**5, 40), (2, 3, 10**5, 40), (3, 3, 10**5, 20), (4, 3, 10**5, 10)):
    for sym in (False, True):
        tot = [0, 0, 0, 0]
        for rep in range(reps if not sym else max(4, reps//4)):
            us = 10*J*L; Mj = (R*us)**2 + rnd.randrange(L); f = [Mj]; rel = {}
            for r in range(1, J + 1):
                mr = (R*us)**2 + (r - 1)*us**2; s = math.isqrt(mr); s += s*s < mr
                uu, tt = us + rnd.randrange(L), s + rnd.randrange(L)
                lowm = [Mj + uu*uu - tt*tt, Mj - tt*tt - 2*uu*tt, Mj - tt*tt - uu*tt]; new = Mj + uu*uu; f += lowm + [new]; Mj = new
            Xs = sorted(f + ([-q for q in f] if sym else [])); LS = set(Xs); tot[3] += len(LS) != len(Xs); pairs = 0
            for x_ in Xs:
                for ys in itertools.combinations_with_replacement(Xs, 3):
                    if x_ in ys: continue
                    S = sum(ys) - x_; Q = sum(q*q for q in ys) - x_*x_; h_ = rt(2*Q - S*S)
                    if h_ is None or (S + h_) % 2: continue
                    k_ = ((S + h_)//2 in LS) + ((S - h_)//2 in LS)
                    if k_ == 2: pairs += 1
                    elif k_ == 1: tot[0] += 1      # (C1) fails
                    else: tot[2] += 1               # (C3) fails
            tot[1] += pairs != (10*J if sym else 5*J)   # (C2): only the chain relations
        ok("random points J=%d L=%d %s: failures (C1),(C2),(C3),coincidences = %s" % (J, L, 'with signs' if sym else 'without signs', tot), sum(tot) == 0)
print("ALL OK" if all(res) else "SOME CHECK FAILED", len(res), "checks")
