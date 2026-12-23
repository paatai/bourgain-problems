# AUDIT check 12 (the number 0.1743): rigorous TWO-SIDED enclosure of the integral for phi_2.  Own coordinates, own formulas, own interval arithmetic.
#
#   N/n <= C int_{[0,pi/2]^3 x [0,2 pi]} N4( |V_0|, |(V_1,V_2)| ) du dv dp dq,   C = 48/(sqrt2 pi^3),   V = w (M0, P0, R0),
#   (|A_1|, |A_2|, |A_3|) = (sin u cos v, sin u sin v, cos u) =: (g, r2, r3),  w = sin u g r2 r3,
#   a = r2 cos p/2, b = r2 sin p/2, c = r3 cos q/4, d = (r3 sin q - g)/4,  Q = 3 (g+2d)^2 + 3 d^2 + 36 a^2 + 4 b^2 + 48 c^2, S = sqrt Q,
#   F = 10 (ab+cd)/Q - c/S,   X = 6ac (2g - 33d) + b (5gd - 128 a^2),
#   M0 = [ 5gbc + 10a (2a^2 - 2b^2 - 3d^2 + 3c^2) + 2Sa (g+3d) - F X ]/Q - a,   P0 = g (10d - 2S - 96Fc)/(8Q),   R0 = g (10c - F (12(g+2d) + 6d))/(8Q),
#   N4(m,t) = int_{-pi/2}^{pi/2} cos^5 |m cos + t sin|  (a norm; increasing in |m| and |t|).
#   Q >= 3/8 on the sphere, so V is smooth on the closed box.
#
# Method.  For a norm |.| and a C^2 function V on an interval of length h with |V''| <= K:
#   h |V(midpoint)| - K h^3/24  <=  int |V|  <=  h (|V(0)| + |V(h)|)/2 + K h^3/12 .
# Used in the four variables one after the other (trapezoidal and midpoint sums have nonnegative weights).  K is bounded on boxes by interval jets.
# V = 0 for u or v in {0, pi/2}.
#
# Arithmetic: float64; a result x of + - * / sqrt is moved outwards by 2.3e-16 |x| + 1e-300, more than its rounding error 2^-53 |x| plus the
# rounding error of the shift itself.  sin, cos at nodes and midpoints: mpmath, 40 digits, moved outwards.  atan2: C library, relative margin 1e-13.
#
# Usage: python3 a12_phi2_cert.py nu nv np nq  bu bv bp bq  [phi: 1 or 0]        (b_i divides n_i, 4 divides bq)
import sys, time, math
import numpy as np
import mpmath as mp
from numba import njit

@njit
def dn(x): return x - (abs(x)*2.3e-16 + 1e-300)
@njit
def up(x): return x + (abs(x)*2.3e-16 + 1e-300)
@njit
def ia(x, y): return (dn(x[0] + y[0]), up(x[1] + y[1]))
@njit
def isub(x, y): return (dn(x[0] - y[1]), up(x[1] - y[0]))
@njit
def im(x, y):
    p = x[0]*y[0]; q = x[0]*y[1]; r = x[1]*y[0]; s = x[1]*y[1]
    return (dn(min(min(p, q), min(r, s))), up(max(max(p, q), max(r, s))))
@njit
def isq(x):
    l = abs(x[0]); h = abs(x[1]); lo = 0.0 if (x[0] <= 0.0 and x[1] >= 0.0) else min(l, h); hi = max(l, h)
    return (max(dn(lo*lo), 0.0), up(hi*hi))
@njit
def ik(k, x): return (dn(k*x[0]), up(k*x[1]))              # k > 0, exactly representable
@njit
def iinv(x):                                              # x > 0, otherwise nan (is noticed at the end)
    if x[0] <= 0.0: return (np.nan, np.nan)
    return (dn(1.0/x[1]), up(1.0/x[0]))
@njit
def isqrt(x):
    if x[0] <= 0.0: return (np.nan, np.nan)
    return (dn(math.sqrt(x[0])), up(math.sqrt(x[1])))
@njit
def mag(x): return max(abs(x[0]), abs(x[1]))
@njit
def mig(x): return 0.0 if (x[0] <= 0.0 and x[1] >= 0.0) else min(abs(x[0]), abs(x[1]))

# jets of order 2 in one variable: (value, first, second derivative), each an interval
@njit
def ja(x, y): return (ia(x[0], y[0]), ia(x[1], y[1]), ia(x[2], y[2]))
@njit
def jsub(x, y): return (isub(x[0], y[0]), isub(x[1], y[1]), isub(x[2], y[2]))
@njit
def jm(x, y): return (im(x[0], y[0]), ia(im(x[1], y[0]), im(x[0], y[1])), ia(ia(im(x[2], y[0]), im(x[0], y[2])), ik(2.0, im(x[1], y[1]))))
@njit
def jsq(x): return (isq(x[0]), ik(2.0, im(x[0], x[1])), ik(2.0, ia(isq(x[1]), im(x[0], x[2]))))
@njit
def jk(k, x): return (ik(k, x[0]), ik(k, x[1]), ik(k, x[2]))
@njit
def jinv(x):                                              # (1/x)' = -x'/x^2,  (1/x)'' = (2 x'^2/x - x'')/x^2
    r = iinv(x[0]); r2 = isq(r); m = im(x[1], r2)
    return (r, (-m[1], -m[0]), im(isub(ik(2.0, im(isq(x[1]), r)), x[2]), r2))
@njit
def jsqrt(x):                                             # s' = x'/(2s),  s'' = (x''/2 - s'^2)/s
    s = isqrt(x[0]); r = iinv(s); s1 = ik(0.5, im(x[1], r))
    return (s, s1, im(isub(ik(0.5, x[2]), isq(s1)), r))

def make_V(add, sub, mul, sq, k, inv, sqrt):
    @njit
    def V(cu, su, cv, sv, cp, sp, cq, sinq, phi):
        g = mul(su, cv); r2 = mul(su, sv); r3 = cu; y3 = mul(r3, sinq); w = mul(mul(su, g), mul(r2, r3))
        a = k(0.5, mul(r2, cp)); b = k(0.5, mul(r2, sp)); c = k(0.25, mul(r3, cq)); d = k(0.25, sub(y3, g)); e = k(0.5, add(g, y3))     # e = g + 2d
        if not phi: z = sub(a, a); return mul(w, a), z, z
        a2 = sq(a); b2 = sq(b); c2 = sq(c); d2 = sq(d); ac = mul(a, c); gb = mul(g, b)
        Q = add(add(k(3.0, sq(e)), k(3.0, d2)), add(add(k(36.0, a2), k(4.0, b2)), k(48.0, c2)))
        S = sqrt(Q); iQ = inv(Q)
        F = sub(k(10.0, mul(add(mul(a, b), mul(c, d)), iQ)), mul(c, inv(S)))
        X = add(k(6.0, mul(ac, sub(k(2.0, g), k(33.0, d)))), sub(k(5.0, mul(gb, d)), k(128.0, mul(a2, b))))
        N = add(k(5.0, mul(gb, c)), k(10.0, mul(a, add(k(2.0, sub(a2, b2)), k(3.0, sub(c2, d2))))))
        N = add(N, k(2.0, mul(S, mul(a, add(g, k(3.0, d))))))
        wQ = mul(w, iQ); wg = k(0.125, mul(wQ, g))
        v0 = sub(mul(wQ, sub(N, mul(F, X))), mul(w, a))
        v1 = mul(wg, sub(sub(k(10.0, d), k(2.0, S)), k(96.0, mul(F, c))))
        v2 = mul(wg, sub(k(10.0, c), mul(F, add(k(12.0, e), k(6.0, d)))))
        return v0, v1, v2
    return V
Vi = make_V(ia, isub, im, isq, ik, iinv, isqrt)
Vj = make_V(ja, jsub, jm, jsq, jk, jinv, jsqrt)

@njit
def N4(m, t, sgn):                                        # upper (sgn = 1) or lower (sgn = -1) bound of N4 for m, t >= 0; all terms are >= 0
    r = math.sqrt(m*m + t*t)
    if r == 0.0: return 0.0
    s = m/r; c = t/r; c2 = c*c
    I6 = 0.3125*math.atan2(m, t) + s*c*(c2*c2/6 + c2*5/24 + 0.3125)
    return (2*m*I6 + t*c2*c2*c2/3)*(1 + sgn*1e-13)

@njit
def norm_up(v0, v1, v2): return N4(v0, up(math.sqrt(up(up(v1*v1) + up(v2*v2)))), 1)
@njit
def norm_lo(v0, v1, v2): return N4(v0, max(0.0, dn(math.sqrt(max(0.0, dn(dn(v1*v1) + dn(v2*v2)))))), -1)

@njit
def iv(T, i): return (T[i, 0], T[i, 1])

@njit
def grid_sum(CU, SU, CV, SV, CP, SP, CQ, SQ, trap, phi):   # trapezoidal sum (upper bound) or midpoint sum (lower bound)
    tot = 0.0; nP = len(CP)
    for i in range(len(CU)):
        s1 = 0.0
        for j in range(len(CV)):
            s2 = 0.0
            for l in range(nP):
                s3 = 0.0
                for m in range(len(CQ)):
                    x, y, z = Vi(iv(CU, i), iv(SU, i), iv(CV, j), iv(SV, j), iv(CP, l), iv(SP, l), iv(CQ, m), iv(SQ, m), phi)
                    s3 += norm_up(mag(x), mag(y), mag(z)) if trap else norm_lo(mig(x), mig(y), mig(z))
                s2 += 0.5*s3 if (trap and (l == 0 or l == nP - 1)) else s3
            s1 += s2
        tot += s1
    return tot

@njit
def jet_of(C, S, i, on):                                  # jets of cos and sin of one variable on box i; on: differentiate with respect to it
    c = iv(C, i); s = iv(S, i); z = (0.0, 0.0)
    if on: return (c, (-s[1], -s[0]), (-c[1], -c[0])), (s, c, (-s[1], -s[0]))
    return (c, z, z), (s, z, z)

@njit
def box_sum(CU, SU, CV, SV, CP, SP, CQ, SQ, dirn, phi):
    tot = 0.0
    for i in range(len(CU)):
        s1 = 0.0; cu, su = jet_of(CU, SU, i, dirn == 0)
        for j in range(len(CV)):
            s2 = 0.0; cv, sv = jet_of(CV, SV, j, dirn == 1)
            for l in range(len(CP)):
                s3 = 0.0; cp, sp = jet_of(CP, SP, l, dirn == 2)
                for m in range(len(CQ)):
                    cq, sq = jet_of(CQ, SQ, m, dirn == 3)
                    x, y, z = Vj(cu, su, cv, sv, cp, sp, cq, sq, phi)
                    s3 += norm_up(mag(x[2]), mag(y[2]), mag(z[2]))
                s2 += s3
            s1 += s2
        tot += s1
    return tot

mp.mp.dps = 40
def table(fn, pts):                                       # enclosures of fn at the points, moved outwards by two ulps
    v = np.array([float(fn(t)) for t in pts]); return np.stack([np.nextafter(np.nextafter(v, -np.inf), -np.inf), np.nextafter(np.nextafter(v, np.inf), np.inf)], axis=1)
def nodes(n, quart): return [mp.pi/2*quart*i/n for i in range(n + 1)]
def mids(n, quart): return [mp.pi/2*quart*(2*i + 1)/(2*n) for i in range(n)]
def hull(T): return np.stack([np.minimum(T[:-1, 0], T[1:, 0]), np.maximum(T[:-1, 1], T[1:, 1])], axis=1)      # sin, cos are monotone on every box

if __name__ == "__main__":
    n = [int(z) for z in sys.argv[1:5]]; bx = [int(z) for z in sys.argv[5:9]]; phi = len(sys.argv) < 10 or sys.argv[9] != "0"
    qu = [1, 1, 1, 4]; assert all(x % y == 0 for x, y in zip(n, bx)) and bx[3] % 4 == 0
    r = np.random.default_rng(0); at = njit(lambda x, y: math.atan2(x, y)); e = 0
    for x, y in zip(10**r.uniform(-9, 0, 3000), 10**r.uniform(-9, 0, 3000)): e = max(e, abs(mp.mpf(at(x, y))/mp.atan2(mp.mpf(x), mp.mpf(y)) - 1))
    print("relative error of atan2 on 3000 random arguments: %.1e (margin used: 1e-13)" % float(e))
    t0 = time.time(); nd = [nodes(n[k], qu[k]) for k in range(4)]
    nd = [nd[0][1:-1], nd[1][1:-1], nd[2], nd[3][:-1]]     # V = 0 for u, v in {0, pi/2}; q is periodic
    trap = grid_sum(*[table(fn, nd[k]) for k in range(4) for fn in (mp.cos, mp.sin)], True, phi); t1 = time.time()
    md = [mids(n[k], qu[k]) for k in range(4)]; mid = grid_sum(*[table(fn, md[k]) for k in range(4) for fn in (mp.cos, mp.sin)], False, phi); t2 = time.time()
    BT = [hull(table(fn, nodes(bx[k], qu[k]))) for k in range(4) for fn in (mp.cos, mp.sin)]
    E = [box_sum(*BT, k, phi) for k in range(4)]; t3 = time.time()
    vol = (mp.pi/2)**3*2*mp.pi; C = 48/(mp.sqrt(2)*mp.pi**3); h = [mp.pi/2*qu[k]/n[k] for k in range(4)]
    err = [C*vol*mp.mpf(E[k])/math.prod(bx)*h[k]**2 for k in range(4)]; T = C*vol*mp.mpf(trap)/math.prod(n); M = C*vol*mp.mpf(mid)/math.prod(n)
    hi = (T + sum(err)/12)*(1 + mp.mpf(10)**-11); lo = (M - sum(err)/24)*(1 - mp.mpf(10)**-11)      # 1e-11: rounding errors of the nested sums
    print("nodes %s, boxes %s, phi = %s:  trapezoidal %.7f, midpoint %.7f, second derivatives (/12) %s" % (n, bx, "phi_2" if phi else "0", T, M, ["%.6f" % (z/12) for z in err]))
    print("   bound for N/n in [%s, %s],   c_LS <= %s     [%.0f + %.0f + %.0f s]" % (mp.nstr(mp.floor(lo*10**7)/10**7, 8), mp.nstr(mp.ceil(hi*10**7)/10**7, 8), mp.nstr(mp.ceil(hi/(4*mp.pi)*10**8)/10**8, 8), t1 - t0, t2 - t1, t3 - t2), flush=True)
    assert mp.isfinite(hi) and mp.isfinite(lo)
