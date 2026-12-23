# AUDIT check 4: rigorous TWO-SIDED enclosure of A, written from scratch, by another method than the certificate of the claim.
#
#   A = (2/pi^2) int_0^{pi/2} int_0^{pi/2} H(u,v) du dv,   H = cos(u)^2 cos(v) Psi(m^,t^),
#   X = sin u, G = cos u cos v, Y = cos u sin v  (geographic coordinates on the half-sphere; dX dY = cos(u)^2 cos(v) du dv).
#
# Method.  Interval automatic differentiation of second order (value, gradient, Hessian) on every cell of an n x n grid.
# On a cell with centre c and half side r Taylor's formula with Lagrange remainder gives
#   int_cell H  in  4 r^2 H(c) + (2 r^4/3) ([H_uu] + [H_vv]) + r^4 [-1,1] sup|H_uv| ,
# where [.] is an interval that contains the values on the cell (the linear terms integrate to zero).
# This is intersected with the plain enclosure 4 r^2 [H]; near the corner u = 0, v = pi/2, where t^ -> 0, only the plain one is used.
#
# Arithmetic: numpy float64.  + - * / sqrt are correctly rounded (IEEE 754); every result is moved outwards by one ulp (nextafter).
# sin, cos at the nodes and at the centres come from mpmath with 50 digits, rounded outwards; arctan from numpy, widened by 1e-14
# (the error of the library function is below 1e-15; it is compared with mpmath on random arguments below).
#
# Usage: python3 a4_cert.py n
import sys, time
import numpy as np
import mpmath as mp

INF = np.inf
dn = lambda x: np.nextafter(x, -INF)
up = lambda x: np.nextafter(x, INF)

class I:                                              # array of intervals
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi=None):
        s.lo = lo; s.hi = lo if hi is None else hi
    def __add__(s, o):
        if isinstance(o, J): return NotImplemented
        o = o if isinstance(o, I) else I(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o):
        if isinstance(o, J): return NotImplemented
        o = o if isinstance(o, I) else I(o); return I(dn(s.lo - o.hi), up(s.hi - o.lo))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if isinstance(o, J): return NotImplemented
        o = o if isinstance(o, I) else I(o)
        a, b, c, d = s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi
        return I(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def sq(s):
        a, b = np.abs(s.lo), np.abs(s.hi)
        lo = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.minimum(a, b)); hi = np.maximum(a, b)
        return I(np.maximum(dn(lo*lo), 0.0), up(hi*hi))
    def inv(s):                                       # only for positive intervals; otherwise [-inf, inf]
        good = s.lo > 0
        with np.errstate(divide='ignore', invalid='ignore'):
            return I(np.where(good, dn(1.0/s.hi), -INF), np.where(good, up(1.0/s.lo), INF))
    def sqrt(s):
        return I(np.maximum(dn(np.sqrt(np.maximum(s.lo, 0.0))), 0.0), up(np.sqrt(np.maximum(s.hi, 0.0))))
    def atan(s): return I(np.arctan(s.lo) - 1e-14, np.arctan(s.hi) + 1e-14)
    def mag(s): return np.maximum(np.abs(s.lo), np.abs(s.hi))

class J:                                              # second order jet in (u,v)
    __slots__ = ("c",)
    def __init__(s, c): s.c = c                       # [value, u, v, uu, uv, vv]
    def __add__(s, o):
        if isinstance(o, J): return J([a + b for a, b in zip(s.c, o.c)])
        return J([s.c[0] + o] + s.c[1:])
    __radd__ = __add__
    def __neg__(s): return J([-a for a in s.c])
    def __sub__(s, o): return s + (-o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, J): return J([a*o for a in s.c])
        a, b = s.c, o.c
        return J([a[0]*b[0], a[1]*b[0] + a[0]*b[1], a[2]*b[0] + a[0]*b[2],
                  a[3]*b[0] + 2.0*(a[1]*b[1]) + a[0]*b[3], a[4]*b[0] + a[1]*b[2] + a[2]*b[1] + a[0]*b[4],
                  a[5]*b[0] + 2.0*(a[2]*b[2]) + a[0]*b[5]])
    __rmul__ = __mul__
    def chain(s, f0, f1, f2):                         # composition with a function with value f0, derivatives f1, f2 (intervals)
        a = s.c
        return J([f0, f1*a[1], f1*a[2], f2*a[1].sq() + f1*a[3], f2*(a[1]*a[2]) + f1*a[4], f2*a[2].sq() + f1*a[5]])
    def sq(s):
        a = s.c; return s.chain(a[0].sq(), 2.0*a[0], I(2.0*np.ones_like(a[0].lo)))
    def inv(s):
        r = s.c[0].inv(); r2 = r*r; return s.chain(r, -r2, 2.0*(r2*r))
    def sqrt(s):
        q = s.c[0].sqrt(); r = q.inv(); return s.chain(q, 0.5*r, (-0.25)*(r*r*r))
    def atan(s):
        d = (1.0 + s.c[0].sq()).inv(); return s.chain(s.c[0].atan(), d, (-2.0)*(s.c[0]*(d*d)))

F25 = I(dn(np.array(0.4)), up(np.array(0.4)))          # encloses 2/5
F425 = I(dn(np.array(0.16)), up(np.array(0.16)))       # encloses 4/25

def H(su, cu, sv, cv):                                # su, cu, sv, cv: intervals; returns the jet of H
    Z = I(np.zeros(np.broadcast(su.lo, sv.lo).shape))
    ex = lambda q: I(np.broadcast_to(q.lo, Z.lo.shape).copy(), np.broadcast_to(q.hi, Z.lo.shape).copy())
    su, cu, sv, cv = map(ex, (su, cu, sv, cv))
    X = J([su, cu, Z, -su, Z, Z]); C = J([cu, -su, Z, -cu, Z, Z])
    S = J([sv, Z, cv, Z, Z, -sv]); K = J([cv, Z, -sv, Z, Z, -cv])
    G, Y = C*K, C*S
    X2, G2, Y2 = X.sq(), G.sq(), Y.sq()
    Pi = (1.0 + 5.0*X2).inv(); Ph = Pi.sqrt(); P32 = Pi*Ph          # P^(-1), P^(-1/2), P^(-3/2)
    m = X*(1.0 - F25*(G*(6.0 - 5.0*G2)*P32))
    t2 = F425*((Pi.sq()*Pi)*(Y2*(12.0*X2 - G2).sq() + (9.0*X2 + G2)*(G2 + 6.0*X2).sq()))
    t = t2.sqrt()
    W = C.sq()*K
    # plain enclosure of Psi: Lemma 6 (monotone in |m| and t); own proof in AUDIT.md
    def psi_at(mm, tt, sign):                          # float evaluation of Psi, moved outwards by 1e-13 (relative+absolute)
        r2 = tt*tt + mm*mm
        with np.errstate(divide='ignore', invalid='ignore'):
            q = np.where(r2 > 0, tt*(2*tt*tt + 3*mm*mm)/r2, 0.0)
        p = q + 3*mm*np.arctan2(mm, tt)
        return np.maximum(p*(1 + sign*1e-13) + sign*1e-13, 0.0)
    mv, tv = m.c[0], t.c[0]
    mlo = np.where((mv.lo <= 0) & (mv.hi >= 0), 0.0, np.minimum(np.abs(mv.lo), np.abs(mv.hi)))
    plain = I(psi_at(mlo, tv.lo, -1), psi_at(mv.mag(), tv.hi, +1))*W.c[0]
    # Taylor enclosure: Psi = t (2 t^2 + 3 m^2)/(t^2 + m^2) + 3 m arctan(m/t) = 2 t + m^2 t/(t^2+m^2) + 3 m arctan(m/t), smooth for t > 0
    m2 = m.sq()
    Psi = 2.0*t + m2*t*(t2 + m2).inv() + 3.0*(m*(m*t.inv()).atan())
    return plain, W*Psi

def outward(values, fn):                              # rigorous one-dimensional tables of sin/cos from mpmath (50 digits)
    mp.mp.dps = 50
    r = [fn(q) for q in values]
    lo = np.array([float(z) for z in r]); hi = lo.copy()
    return np.nextafter(np.nextafter(lo, -INF), -INF), np.nextafter(np.nextafter(hi, INF), INF)

def run(n):
    mp.mp.dps = 50
    nodes = [mp.pi/2*mp.mpf(i)/n for i in range(n + 1)]; mids = [mp.pi/2*(mp.mpf(2*i + 1))/(2*n) for i in range(n)]
    slo, shi = outward(nodes, mp.sin); clo, chi = outward(nodes, mp.cos)
    slo = np.maximum(slo, 0.0); clo = np.maximum(clo, 0.0); shi = np.minimum(shi, 1.0); chi = np.minimum(chi, 1.0)
    sc = I(slo[:-1], shi[1:]); cc = I(clo[1:], chi[:-1])   # sin increasing, cos decreasing on [0, pi/2]
    sm = I(*outward(mids, mp.sin)); cm = I(*outward(mids, mp.cos))
    r = up(up(float(mp.pi/4/n))); rl = dn(dn(float(mp.pi/4/n)))
    R2 = I(np.array(dn(rl*rl)), np.array(up(r*r))); R4 = R2*R2
    lo_tot, hi_tot = [], []; used = 0
    B = max(1, min(n, 250000//n))                     # rows per block
    for i0 in range(0, n, B):
        sl = slice(i0, min(n, i0 + B))
        su, cu = I(sc.lo[sl][:, None], sc.hi[sl][:, None]), I(cc.lo[sl][:, None], cc.hi[sl][:, None])
        sv, cv = I(sc.lo[None, :], sc.hi[None, :]), I(cc.lo[None, :], cc.hi[None, :])
        with np.errstate(all='ignore'):
            plain, j = H(su, cu, sv, cv)
            mplain, mj = H(I(sm.lo[sl][:, None], sm.hi[sl][:, None]), I(cm.lo[sl][:, None], cm.hi[sl][:, None]),
                           I(sm.lo[None, :], sm.hi[None, :]), I(cm.lo[None, :], cm.hi[None, :]))
            pl = 4.0*(R2*plain)
            mid = mplain                               # H(c), enclosed by the monotone evaluation at a (thin) point
            cross = j.c[4].mag()
            ty = 4.0*(R2*mid) + (R4*(j.c[3] + j.c[5]))*I(dn(np.array(2/3)), up(np.array(2/3))) + R4*I(-cross, cross)
        good = np.isfinite(ty.lo) & np.isfinite(ty.hi)
        lo = np.where(good, np.maximum(pl.lo, np.where(good, ty.lo, 0)), pl.lo)
        hi = np.where(good, np.minimum(pl.hi, np.where(good, ty.hi, 0)), pl.hi)
        assert np.all(np.isfinite(lo)) and np.all(np.isfinite(hi)) and np.all(lo <= hi)
        used += int(np.sum(good & (ty.hi < pl.hi)))
        lo_tot.append(lo.ravel()); hi_tot.append(hi.ravel())
    lo = np.concatenate(lo_tot); hi = np.concatenate(hi_tot)
    import math
    SL, SH = math.fsum(lo), math.fsum(hi)             # fsum: correctly rounded sum
    f = 2/mp.pi**2
    A_lo, A_hi = f*mp.mpf(SL)*(1 - mp.mpf(10)**-15), f*mp.mpf(SH)*(1 + mp.mpf(10)**-15)
    return A_lo, A_hi, used/n**2

if __name__ == "__main__":
    rng = np.random.default_rng(0); z = np.concatenate([rng.uniform(-3, 3, 3000), 10**rng.uniform(-12, 12, 3000)])
    mp.mp.dps = 50
    print("max error of numpy arctan on 6000 random arguments: %.2e" % max(abs(mp.mpf(float(np.arctan(q))) - mp.atan(mp.mpf(float(q)))) for q in z))
    for n in map(int, sys.argv[1:] or ["200"]):
        t0 = time.time(); a, b, frac = run(n)
        print("n = %5d: A in [%s, %s]   A/sqrt2 in [%s, %s]   4 pi c_LS <= %s   (Taylor bound used on %.2f%% of the cells, %.0f s)" % (
            n, mp.nstr(a, 9), mp.nstr(b, 9), mp.nstr(a/mp.sqrt(2), 9), mp.nstr(b/mp.sqrt(2), 9), mp.nstr(b/mp.sqrt(2), 9), 100*frac, time.time() - t0))
