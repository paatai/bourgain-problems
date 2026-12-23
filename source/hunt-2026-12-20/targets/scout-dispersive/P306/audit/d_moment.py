# Referee's independent check for P306, d = 2: fourth moment of the explicit functions of Corollary 3, by exact quadrature
# (psi^4 is a polynomial of degree 4l on the sphere).  psi_l is expanded in the basis Y_lm by the addition theorem and synthesised
# by recurrence + FFT; the same code is used for isotropic Gaussian spherical harmonics.  Evidence, not proof.
import sys, time
import numpy as np
from math import pi, sqrt, log, floor
T0 = time.time(); rng = np.random.default_rng(306306)

def pbar(l, x):
    """array (l+1, len(x)): normalised associated Legendre functions, (1/2) int P^2 dx = 1, degree l, order m = 0..l"""
    x = np.asarray(x, float); s = np.sqrt(1-x*x)
    P2 = np.zeros((l+1, len(x))); P1 = np.zeros((l+1, len(x))); P1[0] = 1.0; mm = np.arange(l+1.0)[:, None]
    dg = np.ones(len(x))
    for n in range(1, l+1):
        m = mm[:n]
        a = np.sqrt((4.0*n*n-1)/(n*n-m*m)); b = np.sqrt(np.maximum(0, (n-1.0)**2-m*m)/(4*(n-1.0)**2-1)) if n > 1 else np.zeros_like(m)
        new = np.zeros_like(P1); new[:n] = a*(x*P1[:n]-b*P2[:n]); dg = dg*s*sqrt((2*n+1)/(2.0*n)); new[n] = dg
        P2, P1 = P1, new
    return P1

def poles(N):
    j = np.arange(1, N+1.0); t = 2*((j*sqrt(3)) % 1)-1; ph = 2*pi*((j*sqrt(2)) % 1); return t, ph
def coef_explicit(l, N):
    t, ph = poles(N); P = pbar(l, t); m = np.arange(l+1)[:, None]; r2 = np.where(m[:, 0] > 0, sqrt(2), 1.0)
    f = 1/sqrt(N*(2*l+1.0)); return f*r2*(P*np.cos(m*ph)).sum(1), f*r2*(P*np.sin(m*ph)).sum(1)
def coef_gauss(l):
    a = rng.normal(size=l+1)/sqrt(2*l+1); b = rng.normal(size=l+1)/sqrt(2*l+1); b[0] = 0; return a, b
def synth(l, P, co, nph):
    a, b = co; r = np.where(np.arange(l+1) > 0, sqrt(2)/2, 1.0)
    C = ((a-1j*b)*r)[:, None]*P
    full = np.zeros((nph//2+1, P.shape[1]), complex); full[:l+1] = C
    return np.fft.irfft(full*nph, n=nph, axis=0).T            # shape (theta, phi)
print("fourth moment, exact quadrature (psi^4 has degree 4l).  I4 = int Z^4, Z = (2l+1)^{1/2} P_l")
for l in (100, 400, 1000):
    x, w = np.polynomial.legendre.leggauss(2*l+2); P = pbar(l, x); nph = 4*l+4
    I4 = np.sum(w*P[0]**4)/2
    row = []
    for N in (floor(log(l)), 4*floor(log(l)), floor(log(l))**2):
        f = synth(l, P, coef_explicit(l, N), nph); m2 = np.sum(w*np.mean(f**2, 1))/2; m4 = np.sum(w*np.mean(f**4, 1))/2
        row.append("N=%d: ||psi||^2 %.4f, E psi^4/(E psi^2)^2 = %.3f, I4/N = %.3f" % (N, m2, m4/m2**2, I4/N))
    g = [synth(l, P, coef_gauss(l), nph) for _ in range(2)]
    gm = [np.sum(w*np.mean(h**4, 1))/2/(np.sum(w*np.mean(h**2, 1))/2)**2 for h in g]
    print("  l=%d  I4 = %.3f, I4/log l = %.3f (6/pi^2 = %.3f) | %s | Gaussian harmonic %.3f %.3f" % (l, I4, I4/log(l), 6/pi**2, ' | '.join(row), *gm)); sys.stdout.flush()
for l in (4000, 40000):
    x, w = np.polynomial.legendre.leggauss(2*l+2) if l < 5000 else (None, None)
    if x is None: break
    p0, p1 = np.ones_like(x), x.copy()
    for n in range(2, l+1): p0, p1 = p1, ((2*n-1)*x*p1-(n-1)*p0)/n
    I4 = (2*l+1)**2*np.sum(w*p1**4)/2; print("  l=%d  I4 = %.3f, slope (I4(4000)-I4(1000))/log 4 see next line" % (l, I4))
    x, w = np.polynomial.legendre.leggauss(2002); p0, p1 = np.ones_like(x), x.copy()
    for n in range(2, 1001): p0, p1 = p1, ((2*n-1)*x*p1-(n-1)*p0)/n
    I1 = 2001**2*np.sum(w*p1**4)/2; print("  slope in log l between l=1000 and l=4000: %.4f, predicted 6/pi^2 = %.4f" % ((I4-I1)/log(4), 6/pi**2))

print("total %.0f s" % (time.time()-T0))
