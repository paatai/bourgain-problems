"""Numerical check of the kernel identities used in PART2.md (audit)."""
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(0)
bump = lambda s: np.where(np.abs(s) < 1, np.exp(-1 / np.maximum(1 - s ** 2, 1e-300)), 0.0)
# (0.1): R_v = -(v')~ against (1/4 pi) int v sin^-2 ; v = bump of width .4 at 1
N = 2 ** 14; th = 2 * np.pi * np.arange(N) / N
v = bump((th - 1) / .4); k = np.fft.fftfreq(N, 1 / N); vh = np.fft.fft(v)
R = np.fft.ifft(-(-1j * np.sign(k)) * (1j * k) * vh).real
xs = np.array([2.0, 3.0, 5.5, 6.2]); i = np.round(xs / (2 * np.pi) * N).astype(int); xs = th[i]
f = np.array([quad(lambda t: bump((t - 1) / .4) / np.sin((x - t) / 2) ** 2, .6, 1.4)[0] / (4 * np.pi) for x in xs])
print("(0.1): max rel. error", np.max(np.abs(R[i] / f - 1)))
# sin^-2 identity
x, t = rng.uniform(-3, 3, 100), rng.uniform(-3, 3, 100)
print("sin^-2((x-t)/2) = -4 e^{it} e^{ix} (e^{ix}-e^{it})^-2: max rel. error",
      np.max(np.abs(-4 * np.exp(1j * (t + x)) / (np.exp(1j * x) - np.exp(1j * t)) ** 2 * np.sin((x - t) / 2) ** 2 - 1)))
# line kernel: G(t) = -(1/pi) pv int eta''(s)/(t-s) ds = -(2/pi) int eta(s)(t-s)^-3 ds outside supp eta
eta = lambda s: (0.16 - s ** 2) ** 4 * (1 + s) * (np.abs(s) < .4)
P = np.polynomial.Polynomial([.16, 0, -1]) ** 4 * np.polynomial.Polynomial([1, 1]); P2 = P.deriv(2)
for tt in (.5, .9, -2.0):
    a = -quad(lambda s: P2(s) / (tt - s), -.4, .4)[0] / np.pi; b = -2 / np.pi * quad(lambda s: P(s) / (tt - s) ** 3, -.4, .4)[0]
    print("G(%.1f): %.10f %.10f" % (tt, a, b))
# (p_y * F'')(t) = -(1/(pi i)) int F(s) [ (t-(s-iy))^-3 - (t-(s+iy))^-3 ] ds ,  F = P on (-.4,.4)
for tt, y in ((.1, .3), (1.0, .05), (-.3, .1)):
    a = quad(lambda s: P2(s) * y / (np.pi * ((tt - s) ** 2 + y * y)), -.4, .4, limit=200)[0]
    g = lambda s: P(s) * ((tt - s + 1j * y) ** -3 - (tt - s - 1j * y) ** -3)
    I = quad(lambda s: g(s).real, -.4, .4, limit=200)[0] + 1j * quad(lambda s: g(s).imag, -.4, .4, limit=200)[0]
    print("p_y*F'' (t=%.1f, y=%.2f): %.10f  %.10f" % (tt, y, a, (-I / (np.pi * 1j)).real))
# geometric form: kernel identity
m = (x + t) / 2; z = rng.uniform(-3, 3, 100)
l = 1 / (2 * np.sin((x - z) / 2) ** 2) - 1 / (2 * np.sin((t - z) / 2) ** 2)
r = 1 / (2 * np.sin((x - z) / 2) ** 2) * np.sin((t - x) / 2) * np.sin(m - z) / np.sin((t - z) / 2) ** 2
print("GEOMETRIC-FORM identity: max rel. error", np.max(np.abs(l / r - 1)))
