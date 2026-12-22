#!/usr/bin/env python3
"""Audit of Lemma 1, check 2: characteristic 0, exact, Groebner bases.

Equations (2.2) of CONSTRUCTOR.md for given K, e, P (P is NOT assumed to satisfy (K-1)P = 2e):

    c2 q^(-eK) V1(q^(K^2)) + (1/c1) q^e V1(q) = a(q) V2(q^K),
    c1 q^(-eK) V2(q^(K^2)) + (1/c2) q^e V2(q) = a(q) V1(q^K),

V1, V2 monic of degree P with V_i(0) != 0, c1 c2 != 0, a an arbitrary Laurent polynomial.
The coefficients of a are eliminated by exact division: V2(q^K) must divide the left side of the first
line, V1(q^K) that of the second, with the same quotient.  The ideal of all remaining coefficient
equations plus the non-vanishing condition must be (1).

usage: lemma1_groebner.py K e P [control]
  "control": the condition V_i(0) != 0 is dropped; then the monomial solutions V_i = q^P must appear.
"""
import sys, time
import sympy as sp

K, e, P = map(int, sys.argv[1:4])
t0 = time.time()
q = sp.symbols('q')
c1, c2, d1, d2, z = sp.symbols('c1 c2 d1 d2 z')          # d_i = 1/c_i
u = sp.symbols(f'u0:{P}')
w = sp.symbols(f'w0:{P}')
V1 = sum(u[i] * q**i for i in range(P)) + q**P
V2 = sum(w[i] * q**i for i in range(P)) + q**P


def lhs(c, d, V):
    # multiplied by q^(eK)
    return sp.Poly(sp.expand(c * V.subs(q, q**(K * K)) + d * q**(e + e * K) * V), q)


def exact_div(F, G):
    """division of F by the monic polynomial G in q: (quotient, remainder)"""
    return sp.div(F, G, q)


F1, F2 = lhs(c2, d1, V1), lhs(c1, d2, V2)
Q1, r1 = exact_div(F1, sp.Poly(sp.expand(V2.subs(q, q**K)), q))
Q2, r2 = exact_div(F2, sp.Poly(sp.expand(V1.subs(q, q**K)), q))
eqs = list(r1.all_coeffs()) + list(r2.all_coeffs()) + list((Q1 - Q2).all_coeffs())
control = len(sys.argv) > 4
eqs += [c1 * d1 - 1, c2 * d2 - 1, (z - 1) if control else (z * u[0] * w[0] - 1)]
eqs = [sp.expand(x) for x in eqs if sp.expand(x) != 0]
gens = [z] + list(u[::-1]) + list(w[::-1]) + [c1, c2, d1, d2]
print(f"K={K} e={e} P={P}  (K-1)P-2e = {(K-1)*P-2*e};  {len(eqs)} equations, {len(gens)} unknowns" + ("  CONTROL: V_i(0) = 0 allowed" if control else ""), flush=True)
G = sp.groebner(eqs, *gens, order='grevlex', domain=sp.QQ)
print("  Groebner basis:", G.exprs if len(G.exprs) < 6 else f"{len(G.exprs)} elements", f"  time {time.time()-t0:.1f} s")
print("  no solution over C" if G.exprs == [1] else "  SOLUTIONS EXIST")
