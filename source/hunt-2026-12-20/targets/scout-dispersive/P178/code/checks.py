# Sanity checks for P178/CONSTRUCTOR.md (no proof depends on them).
import numpy as np
from scipy.integrate import solve_bvp, quad
rng = np.random.default_rng(1)

# (6.2): ab <= (1/2) z^{1/2}(a^2+b^2) + (1/8) z^{-1/2} * 4(1-z)a^2
a, b = rng.exponential(size=(2, 10**6)); z = rng.uniform(1e-6, 1, 10**6)
rhs = .5*np.sqrt(z)*(a*a+b*b) + .5/np.sqrt(z)*(1-z)*a*a
print("(6.2) min of (right - left)/right:", np.min((rhs-a*b)/rhs))

# Lemma 1 (a): (l/t)/(l(l+1)/t^2) <= t/2, and the constant (1/2)(10/9)^2
print("max_l 1/(l+1) =", max(1/(l+1) for l in range(1, 1000)), "  (1/2)(10/9)^2 =", .5*(10/9)**2)

# Radial vortex u = f(r)e^{i th}, eps = 1: f'' + f'/r - f/r^2 + f(1-f^2) = 0
R = 400.0
def ode(r, y): return np.vstack([y[1], -y[1]/r + y[0]/r**2 - y[0]*(1-y[0]**2)])
r0 = 1e-3
def bc(ya, yb): return np.array([ya[0]-r0*ya[1], yb[0]-np.sqrt(1-1/R**2)])
r = np.concatenate([np.linspace(r0, 10, 2000), np.geomspace(10, R, 1500)[1:]])
y0 = np.vstack([r/np.sqrt(r*r+2), 2/(r*r+2)**1.5])
s = solve_bvp(ode, bc, r, y0, tol=1e-8, max_nodes=200000)
f = lambda x: s.sol(x)[0]; fp = lambda x: s.sol(x)[1]
def I(g): return sum(quad(g, A, B, limit=400)[0] for A, B in [(r0, 1), (1, 5), (5, 30), (30, R)])
Z = lambda x: max(1-f(x)**2, 0)
A = I(lambda x: Z(x)**.5*(fp(x)**2+f(x)**2/x**2)*x)
B = I(lambda x: Z(x)**-.5*(2*f(x)*fp(x))**2*x)
D = I(lambda x: f(x)**2*Z(x)**1.5*x)
J = I(lambda x: f(x)*abs(fp(x)))
V = I(lambda x: Z(x)**2/4*x)
print("solve_bvp:", s.message)
print("per unit length: int zeta^{1/2}|grad u|^2 =", 2*np.pi*A, "  int |Ju| =", 2*np.pi*J, "(exact pi)  int V =", 2*np.pi*V, "(limit pi/2)")
print("identity (1/2)B + 2D = 2A:", .5*B+2*D, 2*A, "   (6.3) B <= 4A:", B, 4*A)
# decay (3.1): zeta^{1/2} r -> 1
print("zeta^{1/2} * r at r = 10, 50, 200:", [Z(x)**.5*x for x in (10., 50., 200.)])
# growth used in Lemma 1: sum_i i^3 2^{-i/4}
print("sum i^3 2^{-i/4} =", sum(i**3*2**(-i/4) for i in range(1, 400)))
