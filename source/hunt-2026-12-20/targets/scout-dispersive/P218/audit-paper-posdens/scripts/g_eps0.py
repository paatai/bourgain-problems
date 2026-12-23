"""Referee check G: how small is eps_0 in the proof?  (Sections 1.2 and 1.5(1) of the paper.)

Theorem 2(i): |phi_j(x) - delta_xj| <= |eps|^(1/2) e^(-6|x-j|).  The proof (Section 7.1) takes phi_j = (e_j+f_j)/norm,
f_j(x) = -eps sum_{|y-j|=1} G(x,y), and uses only the bound (2.7) with A = 1:
    |G(x,y)| <= |eps|^(-1/4) (1+|x-j|+|y-j|)^(4d+4) e^(-8|x-y|).
For x at the distance r from j on a coordinate axis the largest term has |x-y| = r-1.  So the proof needs
    |eps|^(3/4) (r+2)^(4d+4) e^(-8(r-1)) <= |eps|^(1/2) e^(-6r)      for every r >= 1,
that is |eps| <= min_r ( e^(2r-8) / (r+2)^(4d+4) )^4.  This is a necessary condition for the argument, for every density.
"""
from mpmath import mp, mpf, exp

mp.dps = 30
for d in (1, 2, 3):
    val = [(exp(2*r-8)/mpf(r+2)**(4*d+4), r) for r in range(1, 60)]
    m, r = min(val)
    print(f"d = {d}: the bound (i) of Theorem 2 needs |eps| <= {mp.nstr(m**4, 4)}  (worst distance r = {r})")
r1 = (exp(-6)/mpf(3)**8)**4
print("d = 1, only r = 1:", mp.nstr(r1, 4))
q = exp(-10)/36
print("d = 1, V uniform on [-1,1], only the condition q = 6|eps|^(1/2) <= e^(-5):", mp.nstr(q, 4))
assert (exp(-4)/mpf(4)**8)**4 < mpf(10)**-26
print("OK: eps_0 < 10^(-26) for d = 1")
