# Referee's check for P306: moments of order p > 2d/(d-1) of the functions of Theorem 1 tend to infinity.
# (1) d = 2: 4th and 6th moment of the explicit functions of Corollary 3, exact quadrature (psi^6 has degree 6l); Gauss: 3 and 15.
# (2) d = 3: int (M_l^{1/2} p_l)^4 dsigma = l+1 exactly (Fejer kernel); checked in exact arithmetic with the Fourier coefficients.
import numpy as np
from math import log, floor, sqrt, pi
from fractions import Fraction
def pbar(l, x):
    s = np.sqrt(1-x*x); P2 = np.zeros((l+1, len(x))); P1 = np.zeros((l+1, len(x))); P1[0] = 1.0; mm = np.arange(l+1.0)[:, None]; dg = np.ones(len(x))
    for n in range(1, l+1):
        m = mm[:n]; a = np.sqrt((4.0*n*n-1)/(n*n-m*m)); b = np.sqrt(np.maximum(0, (n-1.0)**2-m*m)/(4*(n-1.0)**2-1)) if n > 1 else np.zeros_like(m)
        new = np.zeros_like(P1); new[:n] = a*(x*P1[:n]-b*P2[:n]); dg = dg*s*sqrt((2*n+1)/(2.0*n)); new[n] = dg; P2, P1 = P1, new
    return P1
def psi(l, N, x, nph):
    j = np.arange(1, N+1.0); t = 2*((j*sqrt(3)) % 1)-1; ph = 2*pi*((j*sqrt(2)) % 1); Q = pbar(l, t); m = np.arange(l+1)[:, None]
    r = np.where(m[:, 0] > 0, 1.0, 1.0); f = 1/sqrt(N*(2*l+1.0)); C = (f*r*(Q*np.exp(-1j*m*ph)).sum(1))[:, None]*pbar(l, x)
    full = np.zeros((nph//2+1, len(x)), complex); full[:l+1] = C; return np.fft.irfft(full*nph, n=nph, axis=0).T
for l in (100, 200, 400, 800):
    N = floor(log(l)); x, w = np.polynomial.legendre.leggauss(3*l+2); f = psi(l, N, x, 6*l+4)
    m2, m4, m6 = (np.sum(w*np.mean(f**k, 1))/2 for k in (2, 4, 6)); print("d=2 l=%d N=%d: ||psi||^2 %.4f  4th %.2f (Gauss 3)  6th %.1f (Gauss 15)  max|psi| %.1f" % (l, N, m2, m4/m2**2, m6/m2**3, abs(f).max()), flush=True)
for l in (3, 10, 40):
    n = l+1; F = np.zeros(8*n+1, dtype=object); F[:] = Fraction(0); c = 4*n          # sin(n t)^2/sin(t)^2 = sum_{|j|<n} (n-|j|) e^{2 i j t}
    fe = {2*j: Fraction(n-abs(j)) for j in range(-n+1, n)}; s2 = {0: Fraction(1, 2), 2*n: Fraction(-1, 4), -2*n: Fraction(-1, 4)}
    prod = {}                                                                         # sin^4(n t)/sin^2(t) = fe * sin^2(n t)
    for a, u in fe.items():
        for b, v in s2.items(): prod[a+b] = prod.get(a+b, 0)+u*v
    print("d=3 l=%d: (2/pi) int_0^pi sin^4((l+1)t)/sin^2 t dt = %s, l+1 = %d" % (l, 2*prod[0], n))
