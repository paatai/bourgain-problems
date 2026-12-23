# Certificate for Theorem 3b (random plane wave, phi = phi_2 depends on the 3-jet):  upper bound for N/n = 4 pi c_LS.
# Usage: python3 cert4d.py n1 n2 n3 n4  b1 b2 b3 b4 [kappa]      phi = kappa*phi_2 (default 1; kappa = 0 is a test: exact value 1/(sqrt2 pi) = 0.2250791)
# n_i: numbers of steps of the trapezoidal sum in theta, chi, psi1 (over [0,pi/2]) and psi2 (over [0,2pi]); b_i | n_i: numbers of boxes for the second derivatives.
import sys, math, time
import numpy as np
from flint import arb, ctx
ctx.prec = 80
dn = lambda x: np.nextafter(x, -np.inf)
up = lambda x: np.nextafter(x, np.inf)

class I:                                  # intervals [lo,hi] (float64 arrays), every operation is rounded outwards
    def __init__(s, lo, hi): s.lo, s.hi = lo, hi
    def __add__(s, o): return I(dn(s.lo+o.lo), up(s.hi+o.hi))
    def __neg__(s): return I(-s.hi, -s.lo)
    def __mul__(s, o):
        p = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]
        return I(dn(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))), up(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    def sq(s):
        a = np.maximum(np.maximum(s.lo, -s.hi), 0.); b = s.mag(); return I(np.maximum(dn(a*a), 0.), up(b*b))
    def inv(s):
        assert np.all(s.lo > 0); return I(dn(1/s.hi), up(1/s.lo))
    def sqrt(s):
        assert np.all(s.lo > 0); return I(dn(np.sqrt(s.lo)), up(np.sqrt(s.hi)))
    def mag(s): return np.maximum(np.abs(s.lo), np.abs(s.hi))
num = lambda x: I(np.float64(x), np.float64(x))
add = lambda a, b: b if a is None else a if b is None else a+b            # None stands for the constant 0
mul = lambda a, b: None if a is None or b is None else a*b
neg = lambda a: None if a is None else -a

class D:                                  # value, first and second derivative with respect to one of the four angles
    def __init__(s, a, b=None, c=None): s.a, s.b, s.c = a, b, c
    def __add__(s, o): return D(s.a+o.a, add(s.b, o.b), add(s.c, o.c))
    def __neg__(s): return D(-s.a, neg(s.b), neg(s.c))
    def __sub__(s, o): return s+(-o)
    def __mul__(s, o): return D(s.a*o.a, add(mul(s.a, o.b), mul(s.b, o.a)), add(add(mul(s.a, o.c), mul(s.c, o.a)), mul(num(2), mul(s.b, o.b))))
    def __rmul__(s, k): n = num(k); return D(n*s.a, mul(n, s.b), mul(n, s.c))                      # number * jet
    def sq(s): return D(s.a.sq(), mul(num(2), mul(s.a, s.b)), mul(num(2), add(mul(s.a, s.c), None if s.b is None else s.b.sq())))
    def __truediv__(s, o):
        r = o.a.inv(); q0 = s.a*r; q1 = mul(add(s.b, neg(mul(q0, o.b))), r)
        return D(q0, q1, mul(add(s.c, neg(add(mul(num(2), mul(q1, o.b)), mul(q0, o.c)))), r))
    def sqrt(s):
        r = s.a.sqrt(); h = (num(2)*r).inv(); q1 = mul(s.b, h)
        return D(r, q1, mul(add(s.c, None if q1 is None else -(num(2)*q1.sq())), h))

def W(ct, st, cx, sx, c1, s1, c2, s2, kappa):                             # w*(M,P,R), formulas (S.6)-(S.8)
    g = ct; r2 = st*cx; r3 = st*sx; x2 = r2*c1; y2 = r2*s1; x3 = r3*c2; y3 = r3*s2
    vg = g*y2; vx2 = g*x3-2*(x2*y2); vy2 = g*(y3-g)+2*x2.sq(); vx3 = -(x2*(g+3*y3)); vy3 = 3*(x2*x3)-g*y2
    Q = 12*(g+y3).sq()+3*(g-y3).sq()+144*x2.sq()+16*y2.sq()+48*x3.sq(); S = Q.sqrt()
    F = (40*(x2*y2)+10*(x3*(y3-g)))/Q-x3/S
    dB = 40*(vx2*y2+x2*vy2)+10*(vx3*(y3-g)+x3*(vy3-vg))
    dQ = 24*((g+y3)*(vg+vy3))+6*((g-y3)*(vg-vy3))+288*(x2*vx2)+32*(y2*vy2)+96*(x3*vx3)
    M = kappa*((dB-2*(S*vx3)-F*dQ)/Q)-x2
    P = kappa*(g*(10*(y3-g)-2*S-96*(F*x3))/Q)
    R = kappa*(g*(10*x3-F*(18*g+30*y3))/Q)
    w = g*st*r2*r3
    return w*M, w*P, w*R

K = 4096                                  # N4(u,1-u) at u = j/K, rounded up; N4 is convex, so linear interpolation gives an upper bound
def N4(m, t):
    x = arb.atan2(m, t); I6 = 5*x/16+15*(2*x).sin()/64+3*(4*x).sin()/64+(6*x).sin()/192
    return 2*m*I6+t*x.cos()**6/3
TAB = np.array([up(float(N4(arb(j)/K, arb(K-j)/K).upper())) for j in range(K+1)]); NODES = np.arange(K+1)/K
def norm(m, p, q):                        # upper bound of N4(|m|, sqrt(p^2+q^2)) for arrays of upper bounds m, p, q >= 0
    t = up(np.sqrt(up(up(p*p)+up(q*q)))); s = up(m+t)+1e-300
    return s*np.interp(m/s, NODES, TAB)*(1+1e-12)

def trig(n, quarters, box, last):         # cos and sin at the points i*h (box = 0) or on the boxes [i*h,(i+1)*h] (box = 1), h = quarters*(pi/2)/n
    t = [(arb(i)+(arb(0.5, 0.5) if box else 0))*arb.pi()*quarters/(2*n) for i in range(n+last)]
    f = lambda v: I(np.array([dn(float(z.lower())) for z in v]), np.array([up(float(z.upper())) for z in v]))
    return f([z.cos() for z in t]), f([z.sin() for z in t])
el = lambda a, i: I(a.lo[i], a.hi[i])
col = lambda a: I(a.lo[:, None], a.hi[:, None])
row = lambda a: I(a.lo[None, :], a.hi[None, :])
def jet(cs, on):                          # jets of (cos, sin) of an angle; differentiate with respect to this angle if on
    c, s = cs; return [D(c, -s, -c), D(s, c, -s)] if on else [D(c), D(s)]

if __name__ == '__main__':
    n = [int(a) for a in sys.argv[1:5]]; b = [int(a) for a in sys.argv[5:9]]; kappa = float(sys.argv[9]) if len(sys.argv) > 9 else 1.0
    assert all(x % y == 0 for x, y in zip(n, b)); quart = [1, 1, 1, 4]; t0 = time.time()
    T = [trig(n[i], quart[i], 0, 1 if i < 3 else 0) for i in range(4)]
    wt = np.ones((n[2]+1, 1)); wt[0] = wt[-1] = 0.5; S = 0.0
    a3 = jet([col(z) for z in T[2]], 0); a4 = jet([row(z) for z in T[3]], 0)
    for i in range(1, n[0]):              # W = 0 for theta, chi in {0, pi/2}
        for j in range(1, n[1]):
            m, p, r = W(*jet([el(z, i) for z in T[0]], 0), *jet([el(z, j) for z in T[1]], 0), *a3, *a4, kappa)
            S += float((wt*norm(m.a.mag(), p.a.mag(), r.a.mag())).sum())
    t1 = time.time(); B = [trig(b[i], quart[i], 1, 0) for i in range(4)]; E = [0.0]*4
    for k in range(4):
        a3 = jet([col(z) for z in B[2]], k == 2); a4 = jet([row(z) for z in B[3]], k == 3)
        for i in range(b[0]):
            for j in range(b[1]):
                m, p, r = W(*jet([el(z, i) for z in B[0]], k == 0), *jet([el(z, j) for z in B[1]], k == 1), *a3, *a4, kappa)
                E[k] += float(norm(*[z.c.mag() if z.c is not None else np.float64(0) for z in (m, p, r)]).sum()) if (m.c or p.c or r.c) else 0.0
    vol = 4*(math.pi/2)**4; C = 24/(math.sqrt(2)*math.pi**3); h = [quart[i]*math.pi/2/n[i] for i in range(4)]
    trap = C*vol*S/np.prod(n); err = [C*vol*E[k]/np.prod(b)*h[k]**2/12 for k in range(4)]
    tot = (trap+sum(err))*(1+1e-9)        # 1e-9 covers the rounding errors of the sums of nonnegative terms and of the constants
    print('n', n, 'boxes', b, 'kappa', kappa, ' trapezoidal part %.6f' % trap, ' second derivatives', ['%.6f' % e for e in err])
    print('   N/n <= %.7f    c_LS <= %.8f    (time %.0f + %.0f s)' % (tot+1e-7, (tot+1e-7)/(4*math.pi)+1e-8, t1-t0, time.time()-t1), flush=True)
