# AUDIT-2 (AI-generated referee code).  Independent geometry of bodies of revolution in R^n, n = 3, 4.
# Nothing here uses the formulas (1.3)-(1.8) of CONSTRUCTOR-2-revolution.md.
#
# A body = closed polygon profile of the upper half: vertices (r_i, z_i), i = 0..N, r_0 = 0, r nondecreasing,
# z nonincreasing, z_N = 0 (so a belt is a vertical last edge).  The body is the solid of revolution, reflected in z = 0.
# Surface area measure: every edge sweeps a frustum with one normal angle beta (from the axis) and mass = its (n-1)-area.
# h_{Pi K}(u) = 1/2 int |u.nu| dS_K(nu), with the average over the latitude sphere done in closed form.
import numpy as np
from math import gamma as Gam, pi

def kap(d):
    return pi ** (d / 2) / Gam(d / 2 + 1)

class Rev:
    def __init__(s, r, z, n):
        r = np.asarray(r, float); z = np.asarray(z, float)
        assert abs(r[0]) < 1e-14 and abs(z[-1]) < 1e-14
        s.r, s.z, s.n, s.m = r, z, n, n - 1

    # --- surface area measure of the upper half (edges) : normal angle beta, mass
    def edges(s):
        r0, r1, z0, z1 = s.r[:-1], s.r[1:], s.z[:-1], s.z[1:]
        dr, dz = r1 - r0, z0 - z1
        L = np.hypot(dr, dz); ok = L > 0
        r0, r1, dr, dz, L = r0[ok], r1[ok], dr[ok], dz[ok], L[ok]
        beta = np.arctan2(dz, dr)
        if s.m == 2:   mean = (r0 + r1) / 2                      # mean of r^{m-1} along the edge
        elif s.m == 3: mean = (r0 ** 2 + r0 * r1 + r1 ** 2) / 3
        mass = s.m * kap(s.m) * L * mean
        return beta, mass

    def volume(s):    # horizontal slices
        r0, r1, dz = s.r[:-1], s.r[1:], s.z[:-1] - s.z[1:]
        if s.m == 2:   q = (r0 ** 2 + r0 * r1 + r1 ** 2) / 3
        elif s.m == 3: q = (r0 ** 3 + r0 ** 2 * r1 + r0 * r1 ** 2 + r1 ** 3) / 4
        return 2 * kap(s.m) * np.sum(dz * q)

    def h(s, a):      # support function at the angle a from the axis
        a = np.atleast_1d(a)
        return np.max(np.outer(np.sin(a), s.r) + np.outer(np.cos(a), s.z), axis=1)

    def hPi(s, a):
        """h_{Pi K}(a) and its derivative in a (one sided limits inside (0, pi/2) at the ends)."""
        a = np.atleast_1d(np.asarray(a, float))
        beta, mass = s.edges()
        sa, ca = np.sin(a)[:, None], np.cos(a)[:, None]
        sb, cb = np.sin(beta)[None, :], np.cos(beta)[None, :]
        cb = np.where(np.abs(cb) < 1e-15, 0.0, cb)
        p, q = sa * sb, ca * cb
        dp, dq = ca * sb, -sa * cb
        inn = p > q                                          # the equator u^perp meets the latitude sphere
        P = np.where(inn, p, 1.0); x = np.where(inn, q / P, 0.0)
        if s.m == 2:
            w = np.sqrt(np.maximum(1 - x * x, 0))
            Ain = (2 / pi) * (P * w + q * np.arcsin(x))
            Ap, Aq = (2 / pi) * w, (2 / pi) * np.arcsin(x)
        elif s.m == 3:
            Ain = (P * P + q * q) / (2 * P)
            Ap, Aq = 0.5 - x * x / 2, x
        A = np.where(inn, Ain, q)
        dA = np.where(inn, Ap * dp + Aq * dq, dq)
        return A @ mass, dA @ mass

    def Pi(s, a):
        """Polygon with vertices = boundary points of Pi K with normal angles a (increasing, inside (0,pi/2))."""
        h, dh = s.hPi(a)
        r = h * np.sin(a) + dh * np.cos(a)
        z = h * np.cos(a) - dh * np.sin(a)
        r = np.maximum.accumulate(np.maximum(r, 0)); z = np.minimum.accumulate(z)
        r = np.concatenate([[0], r, [r[-1]]]); z = np.concatenate([[z[0]], z, [0]])
        return Rev(r, z, s.n)

    def normalised(s):
        return Rev(s.r / s.r[-1], s.z / s.z[0], s.n)

    def P(s, a):
        return s.Pi(a).volume() / s.volume() ** (s.n - 1)

def grid(M=1500, lo=1e-7, hi=1e7):
    """normal angles: tan a on a logarithmic grid (dense near the pole and near the equator)"""
    s = np.exp(np.linspace(np.log(lo), np.log(hi), M))
    return np.arctan(s)

def ball(n, M=4000):
    a = grid(M, 1e-6, 1e6)
    r = np.concatenate([[0], np.sin(a), [1]]); z = np.concatenate([[1], np.cos(a), [0]])
    return Rev(r, z, n)

def PB(n):  return kap(n - 1) ** n / kap(n) ** (n - 2)

def cylinder(n): return Rev([0, 1, 1], [1, 1, 0], n)
def double_cone(n): return Rev([0, 1], [1, 0], n)
def trunc_cone(n, r0=0.5, b=0.0):
    return Rev([0, r0, 1, 1] if b > 0 else [0, r0, 1], [1, 1, b, 0] if b > 0 else [1, 1, 0], n)
