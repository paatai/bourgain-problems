"""Rigorous verification (ball arithmetic, python-flint / Arb) of Proposition 5 ("free arc")
of the note "Many spectral gaps of the skew-shift Schroedinger operator at small coupling".

Let mu > sqrt(2), nu = sqrt(mu^2/8 - 1/4), and for real phi let y_+, y_- be the solutions of
    y'' = mu cos(s^2+phi) y,       y_+(0)=1, y_+'(0)=0;       y_-(0)=0, y_-'(0)=1.
At s = S put th = S^2+phi and
    w   = mu sin(th)/(2S) - mu cos(th)/(4S^3) + mu^2 sin(2 th)/(32 S^3),
    Phi = some number with |Phi + mu cos(th)/(4S^2)| <= (3mu/4 + mu^2/64)/S^4,
    X1  = nu e^{-Phi} y,      X2 = S e^{Phi} (y' - w y) - e^{-Phi} y/2,
and let psi be the angle (mod pi) with tan(psi) = X1/X2.
Claim: E_S < GAMMA < pi/2 and dist(psi - BETA, pi Z) > GAMMA for every phi, for both solutions and for all admissible Phi.
Here E_S = e^{2F}/nu * ( (mu^3/16 + c1)/(2S^2) + (c2 mu^2/4 + c3)/(4S^4) ),  F = mu/(4S^2) + c2/S^4,
    c1 = 3mu/4 + 7mu^2/32 + mu^3/(24 sqrt 3),  c2 = 3mu/4 + mu^2/64,  c3 = (mu/4 + mu^2/32)^2.

Method.  Let |phi-phi0| <= d.  Then |mu cos(s^2+phi) - mu cos(s^2+phi0)| <= mu d.
Let y_a, y_b be the solutions (same initial data) for the potentials mu cos(s^2+phi0) + mu d and mu cos(s^2+phi0) - mu d.
For the Pruefer angle t (y = R sin t, y' = R cos t, t' = cos^2 t - V sin^2 t) the comparison theorem gives t_a(S) <= t(S) <= t_b(S).
The program counts the zeros Za, Zb of y_a, y_b in (0,S) and shows t_b(S)-t_a(S) < pi:
  Za = Zb, or Zb = Za+1 and y_b y_a' - y_b' y_a > 0 at S.
Then (y,y')(S) is a non-negative combination of (y_a,y_a')(S) and (y_b,y_b')(S).  The claim is equivalent to: the linear forms
    L(+-) = X1 cos(BETA +- GAMMA) - X2 sin(BETA +- GAMMA)      ( = const * sin(psi - BETA -+ GAMMA) )
are both positive or both negative.  They are linear in (y,y'), so it is enough to check this for (y_a,y_a') and (y_b,y_b'),
with one common sign for the four numbers, for all phi in the interval (ball of radius d) and all admissible Phi.
phi0, d, mu, S, BETA, GAMMA are exact rationals; every other quantity is an Arb ball that contains the true value.

Requirements: Python 3, python-flint (used: Python 3.12.3, python-flint 0.9.0).
Usage: python3 verify_free_arc.py mu           the case mu = 2, 3, 4 or 9/2, all phi in [0, 6.283186], which contains [0, 2 pi]
       python3 verify_free_arc.py mu a b       only phi in [a,b]
The last line of the output must start with VERIFIED.
"""
import sys, time
from fractions import Fraction as Fr
from flint import arb, arb_series, fmpq, ctx
ctx.prec = 128
CASES = {'2': (Fr(2), Fr(8), Fr(1177, 1000), Fr(1, 16)),       # mu, S, BETA, GAMMA
         '3': (Fr(3), Fr(8), Fr(2174, 1000), Fr(7, 100)),
         '4': (Fr(4), Fr(10), Fr(189, 1000), Fr(1, 20)),
         '9/2': (Fr(9, 2), Fr(16), Fr(1342, 1000), Fr(1, 40))}
MU, S, BETA, GAMMA = CASES[sys.argv[1] if len(sys.argv) > 1 else '2']
K = 24            # Taylor order
RATIO = 6         # majorant radius r = RATIO*h
ctx.cap = K + 1
def A(x): return arb(fmpq(x.numerator, x.denominator))
def ball(m, r): return A(m) + arb(0, A(r).upper())
mu, SS = A(MU), A(S); nu = (mu * mu / 8 - arb(1) / 4).sqrt()
c1 = 3 * mu / 4 + 7 * mu ** 2 / 32 + mu ** 3 / (24 * arb(3).sqrt()); c2 = 3 * mu / 4 + mu ** 2 / 64; c3 = (mu / 4 + mu ** 2 / 32) ** 2
FB = mu / (4 * SS ** 2) + c2 / SS ** 4
ES = (2 * FB).exp() / nu * ((mu ** 3 / 16 + c1) / (2 * SS ** 2) + (c2 * mu ** 2 / 4 + c3) / (4 * SS ** 4))
assert ES < A(GAMMA) and GAMMA < Fr(3, 2)
GRID = [Fr(0)]
while GRID[-1] < S: GRID.append(GRID[-1] + (Fr(1, 16) if GRID[-1] < 8 else Fr(1, 32)))
assert GRID[-1] == S
INV = [arb(1) / ((n + 1) * (n + 2)) for n in range(K)]
# for each step: length h, Taylor coefficients of cos((s0+x)^2) and sin((s0+x)^2) at the grid point s0, majorant radius r
STEPS = []
for s0, s1 in zip(GRID, GRID[1:]):
    a, h = A(s0), A(s1 - s0); p = arb_series([a * a, 2 * a, 1]); c, q = p.cos(), p.sin(); r = RATIO * h
    # sum_i |v_i| r^i <= mu exp(2 s0 r + r^2) + |shift| =: G ; if G r^2 <= K(K+1), then |U_n| <= Am r^-n for all n. Here |shift| <= 1.
    assert (mu * (2 * a * r + r * r).exp() + 1) * r * r <= K * (K + 1)
    STEPS.append((s1, h, r, [c[i] for i in range(K + 1)], [q[i] for i in range(K + 1)]))
R1 = arb(1) / RATIO
TAIL0 = R1 ** (K + 1) / (1 - R1)                                    # sum_{n>K} R^-n
TAIL1 = R1 ** (K + 1) * ((K + 1) / (1 - R1) + R1 / (1 - R1) ** 2)   # sum_{n>K} n R^-n
def step(vc, h, r, u, du):
    """one Taylor step of length h for U''=vU; vc = Taylor coefficients of v"""
    U = [u, du]
    for n in range(K - 1):
        c = vc[0] * U[n]
        for i in range(1, n + 1): c += vc[i] * U[n - i]
        U.append(c * INV[n])
    Am = arb(0); p = arb(1)
    for n in range(K + 1):
        q = (abs(U[n]) * p).upper()
        if not (q <= Am): Am = q
        p *= r
    v = U[K]; d = K * U[K]
    for n in range(K - 1, -1, -1):
        v = v * h + U[n]
        if n: d = d * h + n * U[n]
    return v + arb(0, (Am * TAIL0).upper()), d + arb(0, (Am * TAIL1 / h).upper())
def solve(phi0, shift):
    """(y,y',zeros in (0,S)) at s=S for the even and the odd solution, potential mu cos(s^2+phi0)+shift"""
    assert abs(shift) <= 1
    cp, sp = A(phi0).cos(), A(phi0).sin(); sh = A(shift)
    sol = [(arb(1), arb(0)), (arb(0), arb(1))]
    last = [(Fr(0), 1), (Fr(0), 1)]; Z = [0, 0]                    # the odd solution is positive on (0, small)
    for s1, h, r, C, Q in STEPS:
        vc = [mu * (cp * C[i] - sp * Q[i]) for i in range(K + 1)]; vc[0] = vc[0] + sh
        for m in (0, 1):
            sol[m] = step(vc, h, r, *sol[m])
            y = sol[m][0]; sg = 1 if y > 0 else -1 if y < 0 else 0
            if sg:
                if s1 - last[m][0] > Fr(7, 5): return None          # must be < pi/sqrt(mu(1+d))
                if sg != last[m][1]: Z[m] += 1
                last[m] = (s1, sg)
            elif s1 == S: return None
    return [(sol[m][0], sol[m][1], Z[m]) for m in (0, 1)]
FORMS = [(A(BETA + e * GAMMA).cos(), A(BETA + e * GAMMA).sin()) for e in (1, -1)]
def check(phi0, d):
    a = solve(phi0, MU * d); b = solve(phi0, -MU * d)
    if a is None or b is None: return False
    th = SS * SS + ball(phi0, d)
    w = mu * th.sin() / (2 * SS) - mu * th.cos() / (4 * SS ** 3) + mu ** 2 * (2 * th).sin() / (32 * SS ** 3)
    Phi = -mu * th.cos() / (4 * SS ** 2) + arb(0, (c2 / SS ** 4).upper())
    ep, em = Phi.exp(), (-Phi).exp()
    for m in (0, 1):
        (ya, da, Za), (yb, db, Zb) = a[m], b[m]
        if not (Za == Zb or (Zb == Za + 1 and yb * da - db * ya > 0)): return False
        vals = []
        for (y, dy) in ((ya, da), (yb, db)):
            X1 = nu * em * y; X2 = SS * (ep * (dy - w * y)) - em * y / 2
            for (c, q) in FORMS: vals.append(X1 * c - X2 * q)
        if not (all(v > 0 for v in vals) or all(v < 0 for v in vals)): return False
    return True
if __name__ == '__main__':
    lo, hi = (Fr(sys.argv[2]), Fr(sys.argv[3])) if len(sys.argv) > 3 else (Fr(0), Fr(6283186, 10**6))
    if len(sys.argv) <= 3: assert A(hi) > 2 * arb.pi()
    print(f"mu = {MU}, S = {S}, BETA = {BETA}, GAMMA = {GAMMA}, E_S = {ES.str(8)}", flush=True)
    Q = 10**6; a = lo; di = 1000; n = tries = 0; dmin = Q; t0 = time.time()
    while a < hi:
        d = Fr(di, Q); tries += 1
        assert d < Fr(1, 100) and arb.pi() / (mu * (1 + A(d))).sqrt() > A(Fr(7, 5))
        if check(a + d, d):
            n += 1; a += 2 * d; dmin = min(dmin, di); di = min(di * 5 // 4, 9000)
            if n % 40 == 0: print(f"covered [{float(lo)}, {float(a):.6f}]: {n} intervals, {tries} tries, smallest half-length {dmin/Q}, {time.time()-t0:.0f} s", flush=True)
        else:
            di = di * 2 // 3
            if di == 0: print('FAILED at', float(a)); sys.exit(1)
    print(f"VERIFIED: mu = {MU}: [{float(lo)}, {float(a):.6f}] covered by {n} intervals ({tries} tries), smallest half-length {dmin/Q}, {time.time()-t0:.0f} s")
