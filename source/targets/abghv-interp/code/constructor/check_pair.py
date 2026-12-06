"""Sanity checks (NUMERICAL, not part of any proof) for the explicit conjugate pair of CONSTRUCTOR.md Sec. 3.

H_a(z) = pi*i*(1+z)/(1-z) * log((z - e^{ia})/(1 - e^{ia} z)),  branch with Im log in (-pi, 0) on D.
Claimed boundary values (t != 0, +-a):
   Re H_a = -pi cot(t/2) L_a(t),   L_a(t) = log|sin((t-a)/2)/sin((t+a)/2)|,
   Im H_a =  pi^2 cot(t/2) 1_{a<|t|<=pi}.
h_a = Re H_a / pi^2 >= 0 and  int_T h_a dt = 2*pi*Re H_a(0)/pi^2 = 2*(pi - a).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def H(z, a):
    w = np.exp(1j * a)
    kap = (z - w) / (1 - w * z)
    lg = np.log(np.abs(kap)) + 1j * np.angle(kap)   # principal arg in (-pi, pi]
    # on D, kap lies in the open lower half plane, so angle in (-pi, 0): principal branch is the right one
    return np.pi * 1j * (1 + z) / (1 - z) * lg


def h_formula(t, a):
    L = np.log(np.abs(np.sin((t - a) / 2) / np.sin((t + a) / 2)))
    return -(1 / np.pi) / np.tan(t / 2) * L


def k_formula(t, a):
    return np.where(np.abs(t) > a, 1 / np.tan(t / 2), 0.0)


print("1. Boundary values of H_a at r = 1 - 1e-9 versus the closed forms")
for a in [0.05, 0.3, 1.0, 2.5]:
    t = np.array([-3.0, -2.0, -0.7, -0.02, 0.013, 0.4, 1.3, 2.9])
    t = t[np.abs(np.abs(t) - a) > 1e-3]
    z = (1 - 1e-9) * np.exp(1j * t)
    Hv = H(z, a)
    e1 = np.max(np.abs(Hv.real / np.pi ** 2 - h_formula(t, a)))
    e2 = np.max(np.abs(Hv.imag / np.pi ** 2 - k_formula(t, a)))
    print(f"   a={a}: max|Re H/pi^2 - h| = {e1:.2e},  max|Im H/pi^2 - k| = {e2:.2e}")
    print(f"          H_a(0) = {H(np.array(0j), a)}   (claimed pi*(pi-a) = {np.pi*(np.pi-a):.12f})")

print("\n2. int_T h_a dt (mpmath quad, singularities split) versus 2(pi - a); h_a >= 0 checked on a grid")
for a in [0.001, 0.05, 0.3, 1.0, 2.5]:
    f = lambda t: -(1 / mp.pi) * mp.cot(t / 2) * mp.log(abs(mp.sin((t - a) / 2) / mp.sin((t + a) / 2)))
    val = 2 * mp.quad(f, [0, a / 2, a, 2 * a if 2 * a < mp.pi else (a + mp.pi) / 2, mp.pi])
    tt = np.linspace(-np.pi, np.pi, 200001)[1:-1]
    tt = tt[(np.abs(tt) > 1e-12) & (np.abs(np.abs(tt) - a) > 1e-12)]
    mn = np.min(h_formula(tt, a))
    print(f"   a={a}: int h_a = {mp.nstr(val, 15)},  2(pi-a) = {mp.nstr(2*(mp.pi-a), 15)},  min_grid h_a = {mn:.3e}")

print("\n3. Fourier check  k^(n) = -i sgn(n) h^(n)  (FFT, 2^22 midpoint grid; log/jump singularities limit accuracy)")
M = 2 ** 22
x = -np.pi + 2 * np.pi * (np.arange(M) + 0.5) / M
for a in [0.3, 1.0]:
    hv = h_formula(x, a)
    kv = k_formula(x, a)
    hc = np.fft.fft(hv) / M
    kc = np.fft.fft(kv) / M
    n = np.fft.fftfreq(M, d=1.0 / M)
    sel = (np.abs(n) >= 1) & (np.abs(n) <= 50)
    err = np.max(np.abs(kc[sel] - (-1j * np.sign(n[sel]) * hc[sel])))
    print(f"   a={a}: max_{{1<=|n|<=50}} |k^(n) + i sgn(n) h^(n)| = {err:.2e};  mean(h)*2pi = {hv.mean()*2*np.pi:.6f}, 2(pi-a) = {2*(np.pi-a):.6f}")

print("\n4. ||h_g - h_1||_1 for small g (two-sided truncation), compared with ||h_g||_1 + ||h_1||_1 = 4pi - 2 - 2g")
for g in [0.1, 0.01, 0.001]:
    f = lambda t: abs(mp.cot(t / 2) * (mp.log(abs(mp.sin((t - g) / 2) / mp.sin((t + g) / 2)))
                                       - mp.log(abs(mp.sin((t - 1) / 2) / mp.sin((t + 1) / 2))))) / mp.pi
    pts = [0, g / 2, g, 2 * g, 0.5, 1, 1.5, mp.pi]
    val = 2 * mp.quad(f, sorted(set(pts)))
    print(f"   g={g}: ||h_g - h_1||_1 = {mp.nstr(val, 10)},   4pi-2-2g = {mp.nstr(4*mp.pi-2-2*g, 10)}")
