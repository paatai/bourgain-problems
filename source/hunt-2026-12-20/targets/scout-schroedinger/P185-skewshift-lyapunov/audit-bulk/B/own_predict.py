"""Own prediction for ell*LL(tau) from the product structure of Lemma 1 (limit T -> infinity), P185, Theorem D. Referee B.
   per cell:  2 log a + mean_Gamma log|f_1(Gamma+i tau)| + [2 tau + 2 log|b/a|]_+ ,
   f_1(z) = e^{i zeta} - (conj(b)/a)^2 e^{i(2z+chi')} e^{-i zeta},  zeta = s cos(z+pi/4),  chi' = -2 pi (r h/q + varrho^2 ell/q),  p r = h mod q,
   a = e^{s^2/8},  b as in own_cell.py (Case.limit).
 The neglected terms are of relative size a^{-2} = e^{-s^2/4}; the program also multiplies the limit matrices themselves
 with independent uniform phases ("model product"), which has no such error.
usage: python3 own_predict.py < output of own_lyap"""
import sys
from math import gcd, pi

import numba as nb
import numpy as np
from scipy.special import loggamma


def ingredients(p, q, eps, A, kap):
    s = A / (2 * np.sin(kap)); t = q * kap / pi; h = int(np.floor(t)); r = t - h
    refl = r > 0.5
    if refl:                       # E -> -E: kappa -> pi-kappa, y -> y+1/2
        t = q * (pi - kap) / pi; h = int(np.floor(t)); r = t - h
    nu = s * s / (8 * pi); a = np.exp(pi * nu)
    lb = np.log(s / (2 * pi)) + pi * nu / 2 + np.log(np.sinh(pi * nu)) + loggamma(1j * nu)
    b = -np.exp(lb) * np.exp(-1j * pi / 4) * np.exp(1j * nu * np.log(pi * q * q * eps / (2 * np.sin(2 * pi * r) ** 2)))
    n = np.arange(q)
    beta = np.fft.fft(np.exp(2j * pi * np.array([(p * int(k) * (int(k) - q) % (2 * q)) / (2 * q) for k in n]))) / q
    bb = np.angle(beta)
    chi = np.angle(np.exp(1j * (bb[(0 + (-h)) % q] + bb[h % q] - 2 * bb[0]))) - 2 * pi * r * r / (q * q * eps)
    return s, r, h, a, b, chi


@nb.njit(cache=True)
def model_product(s, a, b, chi, tau, ncell, seed):
    """product of T_K = U_- D U_+ with z_K uniform, z+ and z- with z+ + z- = 2z+chi and an independent uniform difference"""
    np.random.seed(seed)
    u, v = 1 + 0j, 0.3 + 0j
    S = 0.0; S2 = 0.0; B = 0.0; m = 0
    for k in range(ncell + 100):
        z = 2 * np.pi * np.random.random() + 1j * tau
        d = 2 * np.pi * np.random.random()
        zp = z + d; zm = z - d + chi
        e = np.exp(-1j * zp)
        u, v = a * u + b * e * v, np.conj(b) / e * u + a * v
        zeta = s * np.cos(z + np.pi / 4)
        f = np.exp(1j * zeta)
        u, v = u * f, v / f
        e = np.exp(1j * zm)
        u, v = a * u - np.conj(b) * e * v, -b / e * u + a * v
        r = abs(u) + abs(v)
        u /= r; v /= r
        if k >= 100:
            S += np.log(r)
    return S / ncell


def main():
    print("  p/q      eps      A   s     varrho  E       tau   exact(+-stderr)    formula   model product  exact/(s^2/4)")
    for ln in sys.stdin:
        w = ln.split()
        p, q = int(w[0]), int(w[1]); eps, A, kap, tau = map(float, w[2:6]); ex, se = float(w[8]), float(w[9])
        s, r, h, a, b, chi = ingredients(p, q, eps, A, kap)
        g = 2 * pi * (np.arange(200000) + 0.5) / 200000 + 1j * tau
        ze = s * np.cos(g + pi / 4)
        k2 = (np.conj(b) / a) ** 2
        lf = np.real(1j * ze)                                 # log|e^{i zeta}|
        lg = np.real(2j * g + 1j * chi - 1j * ze) + np.log(abs(k2))
        ph = np.exp(1j * np.imag(1j * ze)); pg = np.exp(1j * np.imag(2j * g + 1j * chi - 1j * ze)) * k2 / abs(k2)
        M = np.maximum(lf, lg)
        f1 = np.mean(M + np.log(abs(ph * np.exp(lf - M) - pg * np.exp(lg - M))))
        form = 2 * np.log(a) + f1 + max(0.0, 2 * tau + 2 * np.log(abs(b) / a))
        mp = model_product(s, a, b, chi, tau, 2000000, 1)
        print("  %d/%-4d %8.2e %4.3g %6.3f  %.3f  %7.4f %5.2f  %9.4f(%.4f)  %9.4f  %9.4f     %.4f" % (p, q, eps, A, s, r, 2 * np.cos(kap), tau, ex, se, form, mp, ex / (s * s / 4)), flush=True)


main()
