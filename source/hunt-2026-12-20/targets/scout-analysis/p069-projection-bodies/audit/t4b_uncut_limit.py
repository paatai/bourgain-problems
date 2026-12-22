# Audit of P069: limit A -> 0 of the second one-step ratio of F = int sqrt(rz) dS_K for the cylinder with shallow cones
# (cone normals with tilt delta = A h_0).  Uses only S_{Pi K} = push-forward of S_K x S_K under the cross product.
#  K   : mass 2 pi on the two circles z ~ 1, r = delta;  mass 2 pi^{3/2} on the equator.   F(K) = 2 pi sqrt(delta)
#  K_1 : equator x cones = mass 2 pi^{3/2} at tilt z = delta a, a = |cos|;  poles.          F(K_1) = 2 pi^{3/2} m sqrt(delta)
#  K_2 : near-equator x near-equator: r z = |sin g| sqrt(a^2+b^2-2ab cos g) delta (both signs of the heights);
#        poles x near-equator = exact equator: no contribution.
#        F(K_2) = (4 pi)^{-1} (2 pi^{3/2})^2 sqrt(delta) E sqrt(|sin g| |a - b e^{ig}|)
# So ratio_1 = sqrt(pi) m and ratio_2 = sqrt(pi) E[...]/(2 m).
import numpy as np
n = 700
x, w = np.polynomial.legendre.leggauss(n)
def nodes(a, b): return (b-a)/2*x+(a+b)/2, (b-a)/2*w
# substitution u = pi/2 (1-(1-y)^2)... handles the square-root zeros of sin g at 0, pi
y, wy = nodes(0, 1)
g = np.pi*y**2*(3-2*y); wg = 6*y*(1-y)*wy                       # g in (0,pi), density of the uniform law in y
xa, wa = np.polynomial.legendre.leggauss(160); th = np.pi/4*(xa+1); wa = wa/2; a = np.cos(th)
m = 0.762759763501813188
E = 0.0
for ai, wi in zip(a, wa):
    d = np.sqrt(np.maximum(ai**2+a[:, None]**2-2*ai*a[:, None]*np.cos(g)[None, :], 0))
    E += wi*np.sum(wa[:, None]*wg[None, :]*np.sqrt(np.sin(g)[None, :]*d))
print("E = %.6f   ratio_1 = %.6f   ratio_2 = %.6f" % (E, np.sqrt(np.pi)*m, np.sqrt(np.pi)*E/(2*m)))
rng = np.random.default_rng(1); N = 4_000_000
A_, B_, G_ = np.abs(np.cos(rng.uniform(0, np.pi, N))), np.abs(np.cos(rng.uniform(0, np.pi, N))), rng.uniform(0, np.pi, N)
v = np.sqrt(np.sin(G_)*np.sqrt(np.maximum(A_**2+B_**2-2*A_*B_*np.cos(G_), 0)))
print("Monte Carlo E = %.5f +- %.5f" % (v.mean(), v.std()/np.sqrt(N)))
