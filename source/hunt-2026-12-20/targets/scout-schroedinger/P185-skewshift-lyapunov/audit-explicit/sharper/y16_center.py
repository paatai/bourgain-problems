# Line 66 of version 2: "At E = 0 the leading term of the random model is about 0.914 L_*", from Sadel--Schulz-Baldes (arXiv math-ph/0702052).
# Source (local copy audit-average/refs/src_math-ph_0702052.tex):
#   Section 2, Theorem 1(i):  gamma = lambda^2 D(pi)/8 * int_0^pi rho(theta) (1 + cos 4 theta) dtheta + error
#   Section 8:  p = D(0)/2 + D(pi)/2 cos^2(2 theta),  q = -D(pi)/2 sin(4 theta) - epsilon;   Section 7: L = (p d + q) d, rho is the ground state of L^*.
# Independent values: D(0) = D(pi) = D.  epsilon = 0: L^* rho = (p rho)'' - (q rho)' = 0 with zero current gives rho ~ p^(-1/2), because q = p'/2.
from mpmath import mp, quad, cos, sin, sqrt, pi, gamma, diff
mp.dps = 25
p = lambda t: (1 + cos(2 * t)**2) / 2; q = lambda t: -sin(4 * t) / 2
print('q - p\'/2 at three points:', [mp.nstr(q(t) - diff(p, t) / 2, 3) for t in (.3, 1.1, 2.7)])
r = lambda t: 1 / sqrt(p(t)); P = [0, pi / 4, pi / 2, 3 * pi / 4, pi]
c = quad(lambda t: r(t) * (1 + cos(4 * t)), P) / quad(r, P)
print('int rho (1 + cos 4 theta) =', mp.nstr(c, 15), '  8 Gamma(3/4)^2/Gamma(1/4)^2 =', mp.nstr(8 * gamma(mp.mpf(3) / 4)**2 / gamma(mp.mpf(1) / 4)**2, 15))
print('variance lambda^2/2 means D = 1/2; lambda^2 D/8 = lambda^2/16 = L_*(0).  Ratio to L_*(0):', mp.nstr(c, 6))
