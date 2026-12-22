# Audit B, script 7: constants and elementary facts used in Section 5 of the paper (v1857).
import numpy as np
from math import log, sqrt, pi, exp, floor
print("Lemma 5.1 (1): 2*1024/49 = %.4f (<= 42)" % (2048/49))
print("Prop. 5.4 (b): (4+sqrt(17))^2 = %.4f (<= 66); 2*(16 pi/3)*(6/pi) = %.4f (= 64)" % ((4+sqrt(17))**2, 2*(16*pi/3)*(6/pi)))
def J1(k):                       # number of scales t_j = 2^{-j}/32 >= 2 eps^{1/8}, j = 0..J
    return floor((k/8-log(64))/log(2))+1
def Jp(k):                       # largest j with 4^{-j} rho_b >= rho_a
    return floor(k/8/log(4))
ks = np.arange(1, 2000, 0.001)
bad = [k for k in ks if J1(k) < k/8]; print("J+1 >= k/8 for all k > %.2f" % max(bad))
bad = [k for k in ks if Jp(k) < k/12]; print("J' >= k/12 for all k > %.2f" % max(bad))
# Lemma 5.2: cap area = pi v for |w-w'|^2 < v; kernel has integral one; derivatives <= C/s^3
rng = np.random.default_rng(0); x = rng.normal(size=(2000000, 3)); x /= np.linalg.norm(x, axis=1)[:, None]; d2 = 2-2*x[:, 2]
for v in (0.01, 0.25, 1.0, 3.0): print("area of the cap |w-w'|^2 < %.2f: %.4f  pi v = %.4f" % (v, 4*pi*np.mean(d2 < v), pi*v))
# Lemma 5.2: ratio  A(f)/||grad f||_{3/2}  for zonal maps f(w) = F(w_3) (A = sum l |f_l|^2 by Legendre expansion)
t, w = np.polynomial.legendre.leggauss(6000)
def ratio(F, dF, L=1500):
    f = F(t); g = np.abs(dF(t))*np.sqrt(1-t*t); I = 2*pi*np.sum(w*g**1.5); A = 0; P0 = np.ones_like(t); P1 = t.copy()
    for l in range(1, L):
        c = (2*l+1)/2*np.sum(w*f*P1); A += l*abs(c)**2*4*pi/(2*l+1); P0, P1 = P1, ((2*l+1)*t*P1-l*P0)/(l+1)
    return A, I**(2/3), A/I**(2/3)
for M in (0.1, 1, 10, 100, 300): print("f = exp(i M w_3), M = %5.1f: A = %.4f, I^(2/3) = %.4f, ratio %.4f" % ((M,)+ratio(lambda s: np.exp(1j*M*s), lambda s: 1j*M*np.exp(1j*M*s))))
for dl in (0.3, 0.1, 0.03, 0.01): print("f = tanh(w_3/delta), delta = %.2f: A = %.4f, I^(2/3) = %.4f, ratio %.4f" % ((dl,)+ratio(lambda s: np.tanh(s/dl), lambda s: 1/np.cosh(np.clip(s/dl, -300, 300))**2/dl)))
