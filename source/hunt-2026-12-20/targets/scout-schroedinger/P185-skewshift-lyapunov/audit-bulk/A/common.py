"""Auditor A: common functions. Everything that enters a phase is an exact fraction."""
import ctypes, os, math, cmath, random
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
so = os.path.join(HERE, "lib.so")
if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(os.path.join(HERE, "lib.c")):
    assert os.system("gcc -O3 -march=native -ffast-math -shared -fPIC -o %s %s -lm" % (so, os.path.join(HERE, "lib.c"))) == 0
lib = ctypes.CDLL(so); U = ctypes.c_uint64; D = ctypes.c_double; LG = ctypes.c_long
lib.cell.argtypes = [U, U, U, LG, D, D, D, ctypes.POINTER(D)]; lib.cell.restype = None
lib.lz.argtypes = [D, D, LG, ctypes.POINTER(D)]; lib.lz.restype = None
lib.lyap.argtypes = [U, U, U, LG, D, D, D, ctypes.c_int, ctypes.POINTER(D)]; lib.lyap.restype = D
M64 = 1 << 64
def fl(x): return x.numerator // x.denominator
def e(x):
    """e(x) for an exact fraction"""
    x = x - fl(x); return cmath.exp(2j * math.pi * float(x))
def frac(x): return float(x - fl(x))
def lz(s, T, acc=0.02):
    N = int(2 * T * max(2 * math.pi * T, s) / acc) + 2000; o = (D * 4)(); lib.lz(s, T, N, o); return complex(o[0], o[1]), complex(o[2], o[3])

class Case:
    """alpha = a/2^64 with alpha = p/q + eps (eps > 0), energy 2 cos(pi theta), theta = (h + varrho)/q, lambda = A sqrt(q eps)"""
    def __init__(self, p, q, eps, h, vr, A, x, y, K=0):
        self.p, self.q, self.h, self.A = p, q, h, A
        self.a = round((Fr(p, q) + Fr(eps)) * M64); self.al = Fr(self.a, M64); self.eps = self.al - Fr(p, q); assert self.eps > 0
        self.ell = 1 / (q * self.eps); self.vr = Fr(vr); self.th = (h + self.vr) / q
        self.kap = math.pi * float(self.th); self.E = 2 * math.cos(self.kap); self.lam = A * math.sqrt(q * float(self.eps)); self.s = A / (2 * math.sin(self.kap))
        self.X = round(Fr(x) * M64) % M64; self.x = Fr(self.X, M64); self.setK(K); self.sety(y)
        self.B = [sum(e(Fr(p * n * (n - q), 2 * q) - Fr(n * j, q)) for n in range(q)) / q for j in range(q)]
        self.r = next(r for r in range(q) if (p * r - h) % q == 0)
        self.chi = -2 * math.pi * frac(Fr(self.r * h, q) + self.vr**2 * self.ell / q)
    def setK(self, K):
        self.K = K; self.xi = self.q * self.x + Fr((self.q - 1) * self.p, 2); self.c = Fr(1, 2) - (self.xi + K) / (self.q * self.eps)
        self.lo = fl(self.c - self.ell / 2) + 1; self.hi = fl(self.c + self.ell / 2)         # integers in (c - ell/2, c + ell/2]
    def sety(self, y): self.Y = round(Fr(y) * M64) % M64; self.y = Fr(self.Y, M64)
    def setGamma(self, G):
        """choose y such that Gamma_K = G"""
        w = (Fr(G / (2 * math.pi)) - Fr(cmath.phase(self.B[self.K % self.q]) / (2 * math.pi)) + self.eps / 2 * self.c**2); self.sety(w - fl(w))
    def Gamma(self): return 2 * math.pi * frac(self.y - self.eps / 2 * self.c**2) + cmath.phase(self.B[self.K % self.q])
    def start(self, n): return (self.Y + n * self.X + (n * (n - 1) // 2) * self.a) % M64, (self.X + n * self.a) % M64
    def transfer(self, lo, hi, tau):
        th, d = self.start(lo); o = (D * 8)(); lib.cell(self.a, th, d, hi - lo + 1, self.E, self.lam, tau, o)
        return np.array([[complex(o[0], o[1]), complex(o[2], o[3])], [complex(o[4], o[5]), complex(o[6], o[7])]])
    def P(self, n):
        w = lambda m: e(self.th * m / 2); return np.array([[w(n + 1), w(-n - 1)], [w(n), w(-n)]])
    def exact(self, tau, lo=None, hi=None):
        """product of (1+W_n) over n = lo..hi (default: the cell)"""
        lo = self.lo if lo is None else lo; hi = self.hi if hi is None else hi
        return np.linalg.solve(self.P(hi), self.transfer(lo, hi, tau) @ self.P(lo - 1))
    def dsum(self, u0, u1):
        """integral of d(u) du, u = n - 1/2 - c_K, over [u0,u1] (closed form: log sin)"""
        q, th = self.q, float(self.th); J = [j for j in range(-q, q + 1) if -q < 2 * j <= q]; ep = float(self.eps); t = 0.0
        for j in J:
            for f in (lambda u: -math.log(abs(math.sin(math.pi * (th - ep * u - j / q)))), lambda u: math.log(abs(math.sin(math.pi * (th + ep * u + j / q))))): t += f(u1) - f(u0)
        return self.s**2 / (8 * math.pi) * t
    def factors(self, T, ab=None):
        """constants of the model T_K for the cut-off T: chi_1..chi_4, a_T, b_T, F_T"""
        a, b = ab or lz(self.s, T); w = T / math.sqrt(float(self.eps)); v = float(self.vr * self.ell); l = float(self.ell)
        ch = [-self.dsum(-l / 2, -v - w), -self.dsum(-v + w, -w), -self.dsum(w, v - w), -self.dsum(v + w, l / 2)]
        from scipy.special import fresnel
        S, C = fresnel(math.sqrt(2) * T); F = 2 / math.sqrt(2) * complex(C, S)
        return ch, a, b, F
    def model(self, tau, T, fac=None, G=None):
        ch, a, b, F = fac or self.factors(T); z = (self.Gamma() if G is None else G) + 1j * tau; q = self.q
        ph = lambda j: cmath.phase(self.B[j % q]); t1 = 2 * math.pi * frac(self.vr / q * self.c); t2 = 2 * math.pi * frac(self.vr**2 * self.ell / (2 * q))
        zp = z + ph(self.K - self.h) - ph(self.K) + t1 - t2; zm = z + ph(self.K + self.h) - ph(self.K) - t1 - t2
        R = lambda c: np.diag([cmath.exp(1j * c), cmath.exp(-1j * c)])
        Up = np.array([[a, b * cmath.exp(-1j * zp)], [b.conjugate() * cmath.exp(1j * zp), a.conjugate()]])
        Um = np.array([[a.conjugate(), -b.conjugate() * cmath.exp(1j * zm)], [-b * cmath.exp(-1j * zm), a]])
        ze = self.s / 2 * (cmath.exp(1j * z) * F + cmath.exp(-1j * z) * F.conjugate())
        return R(ch[3]) @ Um @ R(ch[2]) @ R(ze) @ R(ch[1]) @ Up @ R(ch[0])
