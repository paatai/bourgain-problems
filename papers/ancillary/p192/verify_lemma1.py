"""Rigorous verification (ball arithmetic, python-flint / Arb) of Proposition 3 of the paper
"Spectral gaps of the skew-shift Schroedinger operator at small coupling":

  h_phi = -d^2/ds^2 + mu*cos(s^2+phi) on L^2(R), mu = 9/2.
  Claim: for every real phi the operator h_phi has exactly two eigenvalues below E_MINUS = -0.077
         and no spectrum in [E_MINUS, E_PLUS] = [-0.077, -0.073].

Method (Section 2 of the paper).
 * number(phi,e) = number of eigenvalues of h_phi below e<0 = 2*Z + [u'(0)/u(0) > 0], where u is the solution of
   -u''+mu cos(s^2+phi)u = e u on [0,infinity) that decays at +infinity, Z = number of its zeros in (0,infinity).
 * tail: with k=sqrt(-e), sg=mu/(2S)+mu/(2S^3)<k, u has no zero on [S,infinity) and
   u'(S)/u(S) lies in [-k-2 sg, -k+2 sg].
 * the solutions with the two extreme data at s=S are propagated to s=0 with Taylor steps of order K and a rigorous
   remainder; the decaying solution is a convex combination of the two.
 * for |phi-phi_i|<=d the eigenvalues move by at most mu*d. So number(phi_i, E_MINUS-mu d)=2 and
   number(phi_i, E_PLUS+mu d)=2 prove the claim for all phi in [phi_i-d, phi_i+d].
phi_i, d, e are exact rationals; every other quantity is an Arb ball that contains the true value.

Requirements: Python 3 and python-flint (used: Python 3.12.3, python-flint 0.9.0 with FLINT 3.6.0; pip install python-flint==0.9.0).
Usage: python3 verify_lemma1.py                      covers [0, 6.283186], which contains [0, 2 pi]; about 17 minutes on one core
       python3 verify_lemma1.py phi_start phi_end    covers a part of the circle, for example: python3 verify_lemma1.py 3.5 3.6
The last line of the output must start with VERIFIED.
"""
import sys, time
from fractions import Fraction as Fr
from flint import arb, arb_series, fmpq, ctx
ctx.prec = 192
MU = Fr(9, 2); E_MINUS = Fr(-77, 1000); E_PLUS = Fr(-73, 1000)
K = 32            # Taylor order
RATIO = 10        # majorant radius r = RATIO*h
S = Fr(18)
def A(x): return arb(fmpq(x.numerator, x.denominator))
def grid():
    pts = [S]
    while pts[-1] > 0:
        s = pts[-1]; pts.append(s - (Fr(1, 64) if s > 8 else Fr(1, 32) if s > 4 else Fr(1, 16)))
    assert pts[-1] == 0
    return pts
GRID = grid()
ctx.cap = K + 1
INV = [arb(1) / ((n + 1) * (n + 2)) for n in range(K)]
def count(phi, e):
    """(Z, sign u(0), sign u'(0)) or None if some sign is undecided"""
    mu, ee, ph = A(MU), A(e), A(phi)
    k = (-ee).sqrt(); sg = mu / (2 * A(S)) + mu / (2 * A(S) ** 3)
    if not (sg < k): raise ValueError('tail condition')
    sol = [[arb(1), -k - 2 * sg], [arb(1), -k + 2 * sg]]       # (u, du/ds) at s=S for the two extreme solutions
    signs = [(S, 1)]
    for j in range(len(GRID) - 1):
        s, t = GRID[j], GRID[j + 1]; h = s - t; r = RATIO * h
        sa, ha, ra = A(s), A(h), A(r)
        # U(x)=u(s-x) solves U''=w U, w(x)=mu cos(s^2+phi-2 s x+x^2)-e
        w = mu * arb_series([sa * sa + ph, -2 * sa, 1]).cos() - ee
        wc = [w[i] for i in range(K + 1)]
        # sum_i |w_i| r^i <= mu exp(2 s r + r^2) + |e| =: W ; if W r^2 <= K(K+1) then |U_n| <= Am r^-n for all n,
        # where Am = max_{n<=K} |U_n| r^n
        W = mu * (2 * sa * ra + ra * ra).exp() - ee
        assert W * ra * ra <= K * (K + 1)
        new = []
        for (u, du) in sol:
            U = [u, -du]
            for n in range(K - 1):
                c = wc[0] * U[n]
                for i in range(1, n + 1): c += wc[i] * U[n - i]
                U.append(c * INV[n])
            Am = arb(0); p = arb(1)
            for n in range(K + 1):
                q = (abs(U[n]) * p).upper()
                if not (q <= Am): Am = q
                p *= ra
            v = U[K]; d = K * U[K]
            for n in range(K - 1, -1, -1):
                v = v * ha + U[n]
                if n: d = d * ha + n * U[n]
            # tails: sum_{n>K} R^-n <= 2 R^-(K+1),  sum_{n>K} n R^-n <= 2(K+1) R^-(K+1)  for R=10, K=32
            tail = 2 * Am * arb(RATIO) ** (-(K + 1)); taild = 2 * (K + 1) * Am * arb(RATIO) ** (-(K + 1)) / ha
            new.append([v + arb(0, tail.upper()), -(d + arb(0, taild.upper()))])
        sol = new
        a, b = sol[0][0], sol[1][0]
        if a > 0 and b > 0: signs.append((t, 1))
        elif a < 0 and b < 0: signs.append((t, -1))
        elif t == 0: return None
    Z = 0
    for (s1, x1), (s2, x2) in zip(signs, signs[1:]):
        if s1 - s2 > Fr(7, 5): return None                   # must be < pi/sqrt(mu) = 1.4809...
        if x1 != x2: Z += 1
    d1, d2 = sol[0][1], sol[1][1]
    if d1 > 0 and d2 > 0: sd = 1
    elif d1 < 0 and d2 < 0: sd = -1
    else: return None
    return Z, signs[-1][1], sd
def number(phi, e):
    c = count(phi, e)
    return None if c is None else 2 * c[0] + (1 if c[1] * c[2] > 0 else 0)
def good(phi, d):
    return number(phi, E_MINUS - MU * d) == 2 and number(phi, E_PLUS + MU * d) == 2
if __name__ == '__main__':
    lo, hi = (Fr(sys.argv[1]), Fr(sys.argv[2])) if len(sys.argv) > 2 else (Fr(0), Fr(6283186, 10**6))
    if len(sys.argv) <= 2: assert A(hi) > 2 * arb.pi()
    assert arb.pi() / A(MU).sqrt() > A(Fr(7, 5))
    Q = 10**6; a = lo; di = 1000; n = tries = 0; dmin = Q; t0 = time.time()   # half-lengths di/Q
    while a < hi:
        d = Fr(di, Q); tries += 1
        if E_PLUS + MU * d < Fr(-2, 100) and good(a + d, d):
            n += 1; a += 2 * d; dmin = min(dmin, di); di = di * 3 // 2
            if n % 40 == 0: print(f"covered [{float(lo)}, {float(a):.6f}]: {n} intervals, {tries} tries, smallest half-length {dmin/Q}, {time.time()-t0:.0f} s", flush=True)
        else:
            di //= 2
            if di == 0: print('FAILED at', float(a)); sys.exit(1)
    print(f"VERIFIED: [{float(lo)}, {float(a):.6f}] covered by {n} intervals ({tries} tries), smallest half-length {dmin/Q}, {time.time()-t0:.0f} s")
