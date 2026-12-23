# Sanity check 2 of CONSTRUCTOR.md: far field phi = 2 arccot(x/z) of a line close to a flat wall with trace 1.
# Main terms of (3.2) per unit length and per unit k_h, by direct quadrature in x (h = 1), against the energy
# growth 2 pi per unit of s = log(h/eps); and the threshold s/s_0 at which (4.1) without data terms fails.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
al2 = 3/(2*np.pi**2)
F2 = lambda p: al2*min(p, 2*np.pi-p)**2
phi = lambda x: 2*np.arctan2(1.0, x)
dphi = lambda x: -2/(1+x*x)
f1 = lambda x: F2(phi(x))
f2 = lambda x: F2(phi(x))/(4*np.sin(phi(x)/2)**2)*dphi(x)**2
I1 = 2*quad(f1, 0, np.inf, epsabs=1e-12)[0]
I2 = 2*quad(f2, 0, np.inf, epsabs=1e-12)[0]
print("mass of F^2 / pi          ", quad(lambda p: F2(p), 0, 2*np.pi, points=[np.pi])[0]/np.pi)
print("first main term           ", I1, " closed form 8 al^2 pi log 2 =", 8*al2*np.pi*np.log(2))
print("second main term          ", I2, " closed form pi/2 =", np.pi/2)
print("(I1+I2)/(2 pi)            ", (I1+I2)/(2*np.pi), " general bound 6/pi^2+3/8 =", 6/np.pi**2+3/8)
# X = pi l (2s - s_0), Z = pi l (2(s-s_0) - s_0 log(s/s_0)), t = s/s_0
for q in (0.983, 0.99):
    g = lambda t: 2*(t-1)-np.log(t)-q*(2*t-1)
    print("q =", q, " (4.1) without data terms fails for s/s_0 >", brentq(g, 5, 5000))
# direct consequence of (3.2) alone: 2 pi s - pi s_0 <= (I1+I2) s
print("(3.2) alone fails for s/s_0 >", np.pi/(2*np.pi-I1-I2))
