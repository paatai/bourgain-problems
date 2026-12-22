# AUDIT check 3: high-precision value of A by two different quadratures (not rigorous; the rigorous enclosure is a4_cert.py).
#
# Route 1 (three-dimensional, straight from the Gaussian law, no J and no Psi):
#   A = E_P |N(mu, sigma^2)|, mu = -m/2, sigma = s/(2g), with the folded normal formula
#   E|N(mu,sigma^2)| = sigma sqrt(2/pi) exp(-mu^2/(2 sigma^2)) + mu erf(mu/(sigma sqrt2)),
#   (g,2a,4c) = R (cos u cos v, sin u, cos u sin v), density (4/pi^{3/2}) g^2 exp(-R^2) R^2 cos u dR du dv.
# Route 2 (two-dimensional): formula (6.9) with J integrated numerically from its definition (6.8), split at the sign change.
# Route 3 (two-dimensional): formula (6.12) with the closed form Psi.
import numpy as np
from scipy.special import erf

def gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return (b - a)/2*x + (a + b)/2, (b - a)/2*w

def phi_derivs(x, y):                       # phi = -(2/5) y (1+6x^2+y^2)^(-1/2): derivatives by the chain rule
    D = 1 + 6*x*x + y*y
    px = -(2/5)*y*(-0.5)*D**-1.5*(12*x)
    py = -(2/5)*D**-0.5 - (2/5)*y*(-0.5)*D**-1.5*(2*y)
    return px, py

def ms(x, y):
    px, py = phi_derivs(x, y)
    return x + x*py - y*px, np.sqrt(0.5*((3*x*px + y*py)**2 + (9*x*x + 1)*py*py))

def corner_nodes(n):                        # nodes in (u,v) in [0,pi/2]^2, graded towards v = pi/2, u = 0 (the only non-smooth corner)
    p, wp = gl(n, 0, 1); r, wr = gl(n, 0, 1)
    U = np.pi/2*p**2; WU = wp*np.pi*p
    V = np.pi/2*(1 - (1 - r)**2); WV = wr*np.pi*(1 - r)
    return U[:, None], V[None, :], WU[:, None]*WV[None, :]

def route1(n, nR):
    u, v, W = corner_nodes(n)
    G, X, Y = np.cos(u)*np.cos(v), np.sin(u)*np.ones_like(v), np.cos(u)*np.sin(v)
    m, s = ms(X/G, Y/G); mu = m/2
    R, wR = gl(nR, 0, 7.5); tot = 0.0
    for Ri, wi in zip(R, wR):
        g = Ri*G; sg = s/(2*g)
        e = sg*np.sqrt(2/np.pi)*np.exp(-mu**2/(2*sg**2)) + mu*erf(mu/(sg*np.sqrt(2)))
        tot += wi*Ri**2*np.exp(-Ri**2)*np.sum(W*np.cos(u)*g**2*e)
    return 4*4/np.pi**1.5*tot                # 4: symmetry in the signs of a and c

def mt(u, v):
    G, X, Y = np.cos(u)*np.cos(v), np.sin(u)*np.ones_like(v), np.cos(u)*np.sin(v)
    m, s = ms(X/G, Y/G)
    return abs(G*m), np.sqrt(2)*s

def route2(n, nw):
    u, v, W = corner_nodes(n); m, t = mt(u, v); chi = np.arctan2(m, t); tot = 0.0
    z, wz = gl(nw, 0, 1); J = 0.0
    for zi, wi in zip(z, wz):
        L = np.pi/2 - chi; w = -np.pi/2 + zi*L; J = J + wi*L*np.cos(w)**3*abs(m*np.cos(w) + t*np.sin(w))
        L = np.pi/2 + chi; w = -chi + zi*L;     J = J + wi*L*np.cos(w)**3*abs(m*np.cos(w) + t*np.sin(w))
    return 4*2/np.pi**2*np.sum(W*np.cos(u)**2*np.cos(v)*J)

def route3(n):
    u, v, W = corner_nodes(n); m, t = mt(u, v)
    Psi = t*(2*t*t + 3*m*m)/(t*t + m*m) + 3*m*np.arctan2(m, t)
    return 2/np.pi**2*np.sum(W*np.cos(u)**2*np.cos(v)*Psi)

for n, nR in ((60, 80), (120, 160), (200, 240)):
    print("route 1  n = %3d x %3d x %3d   A = %.12f" % (n, n, nR, route1(n, nR)))
for n, nw in ((60, 20), (120, 30), (200, 40)):
    print("route 2  n = %3d x %3d x %3d   A = %.12f" % (n, n, nw, route2(n, nw)))
for n in (60, 120, 240, 480):
    A = route3(n)
    print("route 3  n = %3d x %3d         A = %.12f   A/sqrt2 = %.12f   c_LS bound A/(4 sqrt2 pi) = %.10f" % (n, n, A, A/np.sqrt(2), A/(4*np.sqrt(2)*np.pi)))
