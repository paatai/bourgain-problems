# AUDIT check 10 (the number 0.1743): formulas and value of the integral for phi_2, by my own derivation.
#
#   phi_2 = 2 (5 (ab + cd) - c sqrt(Q))/Q,  Q = 3 (g+2d)^2 + 3 d^2 + 36 a^2 + 4 b^2 + 48 c^2,
#   g = |grad f|, a = f_tt, b = f_tn, c = f_ttt, d = f_ttn, e = f_tttt, h = f_tttn   (t = tau, n = nu, at a point of {f = 0}).
#
# Chain rule along the level line (kappa = k = -a/g; Delta f = -f and its derivatives are used):
#   g' = b,  a' = c + 2kb,  b' = d - 2ka,  c' = e + 3kd,  d' = h - 3kc,  so with kg = -a
#   G := g (k + phi') = -a + b g phi_g + (gc - 2ab) phi_a + (gd + 2a^2) phi_b + (ge - 3ad) phi_c + (gh + 3ac) phi_d .
# Law on {f = 0}: g has density 2 g exp(-g^2) (before the Palm weight g); x2 = 2a, y2 = 2b, x3 = 4c, y3 = 4d + g, x4 = 8(e + a), y4 = 8h + 4b
# are independent N(0,1/2).  Bound:  N/n <= 2 (2 pi)^(-1/2) E|G| .
#
# Usage: python3 a10_phi2_value.py
import sys, time
import numpy as np
import sympy as sp

# ---------------------------------------------------------------- (1) symbolic check of the chain rule and of the relations for x_n, y_n
def symbolic():
    x, y = sp.symbols('x y', real=True); g = sp.symbols('g', positive=True)
    a, b, c, d, e, h = sp.symbols('a b c d e h', real=True)
    # 4-jet at 0 of a solution of Delta f = -f with f(0) = 0, grad f(0) = (0,g): D[i,j] = d_x^i d_y^j f(0)
    D = {(0, 0): 0, (1, 0): 0, (0, 1): g, (2, 0): a, (1, 1): b, (3, 0): c, (2, 1): d, (4, 0): e, (3, 1): h}
    for n in range(2, 5):
        for j in range(2, n + 1):
            i = n - j; D[(i, j)] = -D[(i + 2, j - 2)] - D[(i, j - 2)]
    f = sum(v*x**i*y**j/(sp.factorial(i)*sp.factorial(j)) for (i, j), v in D.items())
    fx, fy = sp.diff(f, x), sp.diff(f, y); G = sp.sqrt(fx**2 + fy**2); n1, n2 = fx/G, fy/G; t1, t2 = n2, -n1
    def comp(p, q):                                       # D^{p+q} f (tau^p, nu^q) as a function of (x,y)
        s = 0
        for i in range(p + 1):
            for j in range(q + 1):
                r = i + j
                s += sp.binomial(p, i)*sp.binomial(q, j)*t1**i*t2**(p - i)*n1**j*n2**(q - j)*sp.diff(f, x, r, y, p + q - r)
        return s
    at0 = {x: 0, y: 0}
    along = lambda F: sp.simplify(sp.diff(F, x).subs(at0)*t1.subs(at0) + sp.diff(F, y).subs(at0)*t2.subs(at0))
    k = -a/g
    want = {'g': (G, b), 'a': (comp(2, 0), c + 2*k*b), 'b': (comp(1, 1), d - 2*k*a), 'c': (comp(3, 0), e + 3*k*d), 'd': (comp(2, 1), h - 3*k*c)}
    for nm, (F, w) in want.items():
        print("  %s' : difference to the formula %s" % (nm, sp.simplify(along(F) - w)))
    ang = along(t2.subs({}))                              # tau = (1,0) at 0, so (angle of tau)' = (second component of tau)'
    print("  k  : difference to -a/g         %s" % sp.simplify(ang - k))
    X = lambda n: sp.expand(sum(sp.binomial(n, j)*sp.I**j*D[(n - j, j)] for j in range(n + 1)))    # (d_x + i d_y)^n f(0)
    print("  A_2 = %s,  A_3 = %s,  A_4 = %s" % tuple(X(n) for n in (2, 3, 4)))

# ---------------------------------------------------------------- (2) G = M0 + P0 x4 + R0 y4 with phi_2 differentiated by hand
def MPR(g, a, b, c, d):
    Q = 3*(g + 2*d)**2 + 3*d*d + 36*a*a + 4*b*b + 48*c*c; S = np.sqrt(Q); B = a*b + c*d
    Qg, Qa, Qb, Qc, Qd = 6*(g + 2*d), 72*a, 8*b, 96*c, 12*(g + 2*d) + 6*d
    F = -10*B/Q**2 + c/Q**1.5                             # phi = 10 B/Q - 2 c/S, so phi_j = 10 B_j/Q - 2 delta_{jc}/S + F Q_j
    pg, pa, pb, pc, pd = F*Qg, 10*b/Q + F*Qa, 10*a/Q + F*Qb, 10*d/Q - 2/S + F*Qc, 10*c/Q + F*Qd
    M0 = -a + b*g*pg + (g*c - 2*a*b)*pa + (g*d + 2*a*a)*pb + (-g*a - 3*a*d)*pc + (-g*b/2 + 3*a*c)*pd      # e = x4/8 - a, h = y4/8 - b/2
    return M0, g*pc/8, g*pd/8

class F64:                                                # numbers with the methods that the author's function W needs
    def __init__(s, v): s.v = v
    def __add__(s, o): return F64(s.v + o.v)
    def __sub__(s, o): return F64(s.v - o.v)
    def __neg__(s): return F64(-s.v)
    def __mul__(s, o): return F64(s.v*o.v)
    def __rmul__(s, k): return F64(k*s.v)
    def __truediv__(s, o): return F64(s.v/o.v)
    def sq(s): return F64(s.v**2)
    def sqrt(s): return F64(np.sqrt(s.v))

def compare_with_author():
    sys.path.insert(0, 'frozen-cert4d')
    import cert4d as C
    r = np.random.default_rng(1); n = 200000
    th, ch, p1 = (r.uniform(0, np.pi/2, n) for _ in range(3)); p2 = r.uniform(0, 2*np.pi, n)
    m, p, q = C.W(*[F64(z) for t in (th, ch, p1, p2) for z in (np.cos(t), np.sin(t))], 1.0)
    g, r2, r3 = np.cos(th), np.sin(th)*np.cos(ch), np.sin(th)*np.sin(ch); w = g*np.sin(th)*r2*r3
    M0, P0, R0 = MPR(g, r2*np.cos(p1)/2, r2*np.sin(p1)/2, r3*np.cos(p2)/4, (r3*np.sin(p2) - g)/4)
    print("  author's W against 2w(M0,P0,R0) at %d random points: max differences %.1e %.1e %.1e  (max of |entries| %.2f %.2f %.2f)" % (
        n, *(np.abs(u.v - 2*w*v).max() for u, v in ((m, M0), (p, P0), (q, R0))), *(np.abs(u.v).max() for u in (m, p, q))))
    # the author's norm N4 (table with interpolation) against its definition int_{-pi/2}^{pi/2} cos^5 |m cos + t sin|
    be, wb = np.polynomial.legendre.leggauss(400); mm, tt = r.uniform(0, 1, 400), r.uniform(0, 1, 400); x0 = -np.arctan2(mm, tt); I = np.zeros(400)
    for lo, hi in ((-np.pi/2 + 0*x0, x0), (x0, np.pi/2 + 0*x0)):
        z = (lo + hi)[:, None]/2 + (hi - lo)[:, None]/2*be[None, :]
        I += np.sum((hi - lo)[:, None]/2*wb*np.cos(z)**5*np.abs(mm[:, None]*np.cos(z) + tt[:, None]*np.sin(z)), axis=1)
    N = C.norm(mm, tt*0.6, tt*0.8)
    print("  author's norm N4 / integral - 1: min %.1e, max %.1e   (must be >= 0 up to rounding, and small)" % ((N/I - 1).min(), (N/I - 1).max()))

# ---------------------------------------------------------------- (3) quadrature in other coordinates than the author's
def N4(m, t):
    x = np.arctan2(m, t); return 2*m*(5*x/16 + 15*np.sin(2*x)/64 + 3*np.sin(4*x)/64 + np.sin(6*x)/192) + t*np.cos(x)**6/3

def quad(n, n1, n2, phi=1.0):
    # (|A_1|,|A_2|,|A_3|) = (sin u cos v, sin u sin v, cos u): the pole is the THIRD derivative, not g.  Gauss-Legendre in u, v and in the phase of
    # A_2 (over [0,pi/2]), equidistant nodes in the phase of A_3.  E|G| = 3 pi^(-7/2) 2 pi 4 int |A_1||A_2||A_3| sin u N4(|M0|, |(P0,R0)|).
    z, wz = np.polynomial.legendre.leggauss(n); u = np.pi/4*(z + 1); wu = np.pi/4*wz
    z1, w1 = np.polynomial.legendre.leggauss(n1); p1 = np.pi/4*(z1 + 1); w1 = np.pi/4*w1
    p2 = 2*np.pi*(np.arange(n2) + 0.5)/n2; tot = 0.0; c1, s1 = np.cos(p1)[None, :, None], np.sin(p1)[None, :, None]; c2, s2 = np.cos(p2), np.sin(p2)
    for ui, wi in zip(u, wu):
        g, r2, r3 = (np.sin(ui)*np.cos(u))[:, None, None], (np.sin(ui)*np.sin(u))[:, None, None], np.cos(ui)
        M0, P0, R0 = MPR(g, r2*c1/2, r2*s1/2, r3*c2/4, (r3*s2 - g)/4)
        if phi == 0: M0, P0, R0 = -r2*c1/2 + 0*M0, 0*P0, 0*R0
        tot += wi*np.sin(ui)*r3*np.sum(wu[:, None, None]*g*r2*w1[None, :, None]*N4(np.abs(M0), np.hypot(P0, R0)))*2*np.pi/n2
    return 2/np.sqrt(2*np.pi)*3*np.pi**-3.5*2*np.pi*4*tot

if __name__ == "__main__":
    print("(1) chain rule along the level line, symbolic"); symbolic()
    print("(2) comparison with the author's program"); compare_with_author()
    print("(3) quadrature (not rigorous)")
    print("  phi = 0:  %.9f   exact 1/(sqrt2 pi) = %.9f" % (quad(32, 32, 32, 0.0), 1/(np.sqrt(2)*np.pi)))
    for n, n1, n2 in ((24, 16, 48), (36, 24, 72), (52, 36, 104), (72, 48, 144)):
        t0 = time.time(); v = quad(n, n1, n2); print("  nodes %3d x %3d x %3d x %3d:  N/n <= %.9f   c_LS <= %.10f   [%.0f s]" % (n, n, n1, n2, v, v/(4*np.pi), time.time() - t0), flush=True)
