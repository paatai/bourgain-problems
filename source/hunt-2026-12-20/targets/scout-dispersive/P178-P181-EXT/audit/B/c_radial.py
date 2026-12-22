"""Radial degree-one profile f'' + f'/r - f/r^2 + f(1-f^2) = 0 (eps = 1), f(0)=0, f(oo)=1.
Constants of one vortex: int V, int|Ju|, int|grad|u||^2, int zeta^al|grad u|^2, int|grad u|^p; identities (3.2),(6.2),(6.3)."""
import numpy as np
from scipy.integrate import solve_bvp
R = 4000.0
r = np.concatenate([np.linspace(1e-4, 12, 6000), np.geomspace(12.001, R, 6000)])
def rhs(r, y):
    f, g = y
    return np.vstack([g, -g/r + f/r**2 - f*(1-f**2)])
def bc(a, b): return np.array([a[0]-a[1]*1e-4, b[0]-(1-1/(2*R**2))])
y0 = np.vstack([r/np.sqrt(r**2+2), 2/(r**2+2)**1.5])
s = solve_bvp(rhs, bc, r, y0, tol=1e-9, max_nodes=400000)
x = np.concatenate([np.linspace(1e-6, 12, 400001), np.geomspace(12.0001, R, 400001)]); x[0] = 1e-4
f, g = s.sol(x)
I = lambda h: 2*np.pi*np.trapezoid(h*x, x)
z = 1-f**2; G2 = g**2 + f**2/x**2
print("status", s.status, " f'(0) =", s.sol(1e-4)[1])
V = I(z**2/4); J = I(np.abs(f*g/x)); M = I(g**2)
print(f"int V = {V:.6f} (pi/2 = {np.pi/2:.6f});  int|Ju| = {J:.6f} (pi = {np.pi:.6f});  int|grad|u||^2 = {M:.6f}")
print(f"ratios: V/M = {V/M:.4f}, J/V = {J/V:.4f}")
gz2 = 4*f**2*g**2
print(f"(3.2) identity int z|Du|^2 - (1/2) int|Dz|^2 - int f^2 z^2 = {I(z*G2)-0.5*I(gz2)-I(f**2*z**2):.2e};  int|D|u||^2 / int z|Du|^2 = {M/I(z*G2):.4f} (<= 3/2)")
A = I(np.sqrt(z)*G2); B = I(gz2/np.sqrt(np.maximum(z,1e-300)))
print(f"(6.3): int z^(-1/2)|Dz|^2 = {B:.4f} <= 4A = {4*A:.4f};  (6.2): |J| <= A: {J:.4f} <= {A:.4f}")
for al in (0.1, 0.25, 0.375, 0.5, 1, 2):
    h = z**al*G2; tail = 2*np.pi*R**(-2*al)/(2*al)
    print(f"al = {al}: int z^al|Du|^2 = {I(h)+tail:.4f}   (tail beyond R: {tail:.2e});  al * integral = {al*(I(h)+tail):.4f}  (pi expected as al -> 0)")
for p in (2.1, 2.5, 3, 4, 6):
    h = G2**(p/2); tail = 2*np.pi*R**(2-p)/(p-2)
    print(f"p = {p}: int|Du|^p = {I(h)+tail:.4f};  (p-2)*integral = {(p-2)*(I(h)+tail):.4f}  (2 pi expected as p -> 2)")
