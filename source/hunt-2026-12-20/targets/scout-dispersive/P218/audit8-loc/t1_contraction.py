"""Audit of Lemma 42, Step 1: the number || T_{r1} T_{r2} || by a method that is
independent of the author's (he used a Fourier basis on the circle u = tan(phi/2)).

T_r = C_r J, (Jg)(t) = g(1/t)/|t|, (C_r g)(u) = int r(u+t) g(t) dt.
On the Fourier side (C_r g)^(xi) = r^(xi) g^(-xi), and J has the kernel
   j(xi,eta) = (1/2pi) int e^{-i xi t + i eta/t} dt/|t|
             = (2/pi) K_0(2 sqrt(xi eta))      (xi eta > 0)
             = - Y_0(2 sqrt|xi eta|)           (xi eta < 0).
Hence || T_{r1} T_{r2} || is the largest singular value of
   r1^(xi) j(xi,eta) conj(r2^(eta)),
a Hilbert-Schmidt kernel.  Quadrature: xi = +- s^2, composite Gauss-Legendre in s.
Also printed: the constant of the proof, kappa^2 = 1 - eta_0/100.
"""
import numpy as np
from math import pi, sqrt, acos
from scipy.special import k0, y0
from scipy.sparse.linalg import svds

def nodes(smax, npan, nq=12):
    x, w = np.polynomial.legendre.leggauss(nq)
    # panels graded towards 0 (log singularity), then equidistant
    e = np.concatenate(([0.0, 1e-3, 1e-2, 0.05, 0.15], np.linspace(0.3, smax, npan)))
    s = np.concatenate([(a+b)/2 + (b-a)/2*x for a, b in zip(e[:-1], e[1:])])
    ww = np.concatenate([(b-a)/2*w for a, b in zip(e[:-1], e[1:])])
    return s, ww

def box(c, h):                       # uniform density on [c-h, c+h]
    return lambda xi: np.exp(-1j*xi*c)*np.sinc(xi*h/pi)

def mix(ps, fs):
    return lambda xi: sum(p*f(xi) for p, f in zip(ps, fs))

def norm(r1, r2, smax=9.0, npan=60):
    s, w = nodes(smax, npan)
    xi = s**2
    W = np.sqrt(2*s*w)
    A = 2*np.sqrt(np.outer(xi, xi))
    same = 2/pi*k0(A)*np.outer(W, W)
    opp = -y0(A)*np.outer(W, W)
    a1p, a1m = r1(xi), r1(-xi)
    a2p, a2m = np.conj(r2(xi)), np.conj(r2(-xi))
    M = np.block([[a1p[:, None]*same*a2p, a1p[:, None]*opp*a2m],
                  [a1m[:, None]*opp*a2p, a1m[:, None]*same*a2m]])
    return svds(M, k=1, tol=1e-9, return_singular_vectors=False)[0]

def kappa_of_the_proof(D, M0):
    # smallest eta0 allowed by (i): 2(M0/pi+20) arccos(1-2 eta0) = 1/(2D)
    eta0 = (1-np.cos(min(pi, 1/(4*D*(M0/pi+20)))))/2
    return sqrt(1-eta0/100), eta0

if __name__ == "__main__":
    # potential densities on [-1,1]; the density of v = (V-E)/eps is the image; E = 0
    def fam(eps):
        s = 1/eps
        return {
          "uniform[-1,1]": (box(0, s), 0.5),
          "uniform[0,1]": (box(.5*s, .5*s), 1.0),
          "two bumps": (mix([.5, .5], [box(-.8*s, .2*s), box(.8*s, .2*s)]), 1.25),
          "asymmetric": (mix([.7, .3], [box(-.7*s, .3*s), box(.5*s, .5*s)]), 0.7/0.6),
          "comb of 4": (mix([.25]*4, [box(c*s, .05*s) for c in (-.9, -.3, .3, .9)]), 2.5),
        }
    print("check of the quadrature: J itself, r^ = Gaussian exp(-xi^2/200) (norm must be close to 1)")
    g = lambda xi: np.exp(-xi**2/200)
    print("   %.6f" % norm(g, g, 6.0, 40))
    for eps in (0.2, 1.0, 5.0):
        F = fam(eps)
        names = list(F)
        print("eps = %g, D = eps*D0, M0 = (2+2eps)/eps = %.3g" % (eps, (2+2*eps)/eps))
        smax = {0.2: 5.0, 1.0: 9.0, 5.0: 18.0}[eps]
        npan = {0.2: 60, 1.0: 60, 5.0: 80}[eps]
        for n in names:
            v = [norm(F[n][0], F[n][0], f*smax, int(f*npan)) for f in (0.6, 1.0)]
            k, eta0 = kappa_of_the_proof(eps*F[n][1], (2+2*eps)/eps)
            print("   %-14s ||T_r T_r|| = %.4f (cut-off 0.6) %.4f   proof: eta0 = %.2e, mu = (1/4)log(1/kappa) = %.1e, with the numerical norm mu = %.2e"
                  % (n, v[0], v[1], eta0, -0.25*np.log(k), -0.25*np.log(v[1])), flush=True)
        a = norm(F["uniform[-1,1]"][0], F["comb of 4"][0], smax, npan)
        b = norm(F["two bumps"][0], F["asymmetric"][0], smax, npan)
        # different energies: a translation of r1 or r2 is a unimodular factor
        t = 0.37/eps
        tr = lambda f: (lambda xi: np.exp(-1j*xi*t)*f(xi))
        c = norm(tr(F["two bumps"][0]), F["asymmetric"][0], smax, npan)
        print("   mixed: uniform/comb %.4f, two bumps/asymmetric %.4f, the same with r1 translated %.4f" % (a, b, c), flush=True)
