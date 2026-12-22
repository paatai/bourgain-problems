# Auditor A, test 3.  (i) exact constant of Step (4e) with explicit parameters: is q < 1 really reachable with
# all correction factors (eta, th, dl, C_*, h_2)?  (ii) discrete check of step (b) of Proposition 9 (ADDENDA A1):
# Q = sum_j int A_j^2 <= C int (max_j A_j)^2 for measures in R^3; explicit constant from the proof, and random tests.
import numpy as np, sympy as sp
from numpy import pi
# (i) symbolic
phi, al, eta = sp.symbols('phi alpha eta', positive=True)
mass = sp.integrate(2*al**2*(phi-eta)**2, (phi, eta, sp.pi))
al2 = sp.solve(sp.Eq(mass, sp.pi), al)[-1]**2
print("alpha^2 =", sp.simplify(al2), "; at eta=0:", sp.simplify(al2.subs(eta, 0)))
c0 = sp.simplify(4*al2.subs(eta, 0)+al2.subs(eta, 0)*sp.pi**2/4)
print("4 sup F'^2 + sup F^2/(4 sin^2(phi/2)) at eta=0:", c0, "=", sp.N(c0, 15))
def q(eta, th, dl, Cs, h2, small):
    a2 = 3*pi/(2*(pi-eta)**3)
    p = np.linspace(1e-9, pi, 2000001)
    F1 = np.sqrt(a2)*np.maximum(np.minimum(p+8*th, pi)-eta, 0)            # F_1 = max of F over |phi'-phi| <= 8 th
    s1 = 4*a2                                                              # sup |F_1'|^2 <= alpha^2
    # (3.1): I_1 <= (1-2th)^{-1} (2/pi) F_1^2 ; I_2 <= (1-2th)^{-3} F_1^2/(pi (1-cos phi')), phi' in [phi-8th, phi+8th], phi' >= eta
    pm = np.maximum(p-8*th, eta)                                           # worst case of 1-cos phi'
    s2 = np.max(np.where(F1 > 0, F1**2/(4*np.sin(pm/2)**2), 0))
    m1 = s1/(1-2*th)/(1-1/Cs)*(1-4*th)**-2*(1+dl)**2*(1+10*h2)
    m2 = s2/(1-2*th)**3*(1+dl)**2*(1+10*h2)
    return m1, m2, m1+m2+small
for par in [(0.005, 1e-5, 1e-3, 1e4, 1e-5, 1e-4), (0.002, 1e-6, 1e-3, 1e4, 1e-5, 1e-4), (0.02, 1e-5, 1e-3, 1e4, 1e-5, 1e-4)]:
    print("eta, th, dl, C_*, h_2, rest =", par, " -> normal part, tangential part, q =", q(*par))
# (ii) explicit constant: (b1) |B_{t/2}| = pi t^3/6, (b2) |B_t| = 4 pi t^3/3
#   int A_j^2 >= (pi/6) q_j/t_j ;  sum_{j>=i} int A_i A_j <= (4pi/3)*2 q_{i-1}/t_i = (16 pi/3) q_{i-1}/t_{i-1} <= 32 int A_{i-1}^2
#   (sum_{j>=0} A_j)^2 integral <= 64 Q ;  Q <= a + sqrt(64 a Q)  =>  sqrt(Q/a) <= (8+sqrt(68))/2
print("explicit constant in Q <= C int A*^2: ", ((8+np.sqrt(68))/2)**2)
rng = np.random.default_rng(5)
n = 96
g = np.arange(n)
def ball_kernel(t):
    r = np.minimum(g, n-g)
    R2 = r[:, None, None]**2+r[None, :, None]**2+r[None, None, :]**2
    return (R2 < t*t).astype(float)
ts = [16, 8, 4, 2, 1.01]
K = [np.fft.rfftn(ball_kernel(t)) for t in ts]
def test(mu, name):
    f = np.fft.rfftn(mu)
    A = np.array([np.fft.irfftn(f*k, s=(n, n, n))/t**2 for k, t in zip(K, ts)])
    Q = (A**2).sum(); a = (A.max(0)**2).sum()
    print(f"  {name:36s} Q/int A*^2 = {Q/a:7.3f}")
c = slice(24, 72)
mu = np.zeros((n, n, n)); mu[c, c, c] = 1; test(mu, "uniform on a cube")
mu = np.zeros((n, n, n)); mu[48, 48, c] = 1; test(mu, "one straight line")
mu = np.zeros((n, n, n)); mu[46:50, 46:50, c] = 1; test(mu, "bundle of 16 lines")
mu = np.zeros((n, n, n)); mu[48, 48, 48] = 1; test(mu, "point mass")
for k in range(4):
    mu = np.zeros((n, n, n)); p = rng.integers(24, 72, size=(20*4**k, 3)); np.add.at(mu, tuple(p.T), rng.exponential(size=len(p))); test(mu, f"random points {20*4**k}")
