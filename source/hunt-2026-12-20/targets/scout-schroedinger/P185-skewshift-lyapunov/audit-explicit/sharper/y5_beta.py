# (1) closed form (eq:drift) of d_n against the direct double sum over paired terms; (2) sum of d_n between the windows against -> (s^2/4pi) log(sin 2 pi rho/(pi T q sqrt eps));
# (3) arg b_T + 2 nu log T (nu = s^2/8pi) for T -> infinity against pi - pi/4 + arg Gamma(i nu) - nu log 2 pi, and |a_T| e^{-s^2/8};
# (4) resulting closed form of beta = -pi/2 + 2 arg b - chi', used in y6.
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
from scipy.special import loggamma
rng = np.random.default_rng(5); mx = 0
for _ in range(300):
    q = int(rng.integers(1, 9)); k = int(rng.integers(0, q)); rho = rng.uniform(.03, .47); s = rng.uniform(.5, 20); eps = 10**rng.uniform(-9, -5) / q; ell = 1 / (q * eps)
    J = [j for j in range(-q, q + 1) if -q / 2 < j <= q / 2]; u = rng.uniform(-.5, .5); om = u / q; vt = (k + rho) / q; G = lambda f: 1 / (1 - np.exp(-2j * np.pi * f))
    if min(abs(u - rho), abs(u + rho), abs(u)) < .01: continue
    # direct: paired part of (Q W)_{11}: diagonal terms i*a e(sig psi): coefficient i s/2; entry 12: i s/2 e(-theta n); entry 21: -i s/2 e(theta n)
    d11 = sum((1j * s / 2)**2 * eps * G(sg * (om + j / q)) for j in J for sg in (1, -1))
    d12 = sum((1j * s / 2) * (-1j * s / 2) * eps * G(sg * (om + j / q) - vt) for j in J for sg in (1, -1))
    d22 = sum((1j * s / 2)**2 * eps * G(sg * (om + j / q)) for j in J for sg in (1, -1)) + sum((1j * s / 2) * (-1j * s / 2) * eps * G(sg * (om + j / q) + vt) for j in J for sg in (1, -1))
    d = s * s / (8 * ell) * (1 / np.tan(np.pi * (rho - u)) + 1 / np.tan(np.pi * (rho + u))); sc = s * s / ell; mx = max(mx, abs(d11 + d12 - 1j * d) / sc, abs(d22 + 1j * d) / sc)
print('(1) drift: max |direct - closed form| / (s^2/l) = %.1e' % mx)
mx = 0
for _ in range(20):
    rho = rng.uniform(.1, .4); dl = 10**rng.uniform(-5, -3); n = 400001; u = np.linspace(-rho + dl, rho - dl, n); from scipy.integrate import quad
    v = quad(lambda x: 1 / np.tan(np.pi * (rho - x)) + 1 / np.tan(np.pi * (rho + x)), -rho + dl, rho - dl, points=[-rho + 3 * dl, 0, rho - 3 * dl], limit=2000)[0] / 8; mx = max(mx, abs(v - np.log(np.sin(2 * np.pi * rho) / np.sin(np.pi * dl)) / (4 * np.pi)))
print('(2) integral of the drift: max error %.1e' % mx)
print('(3)   s     T   |a_T|e^{-s^2/8}   arg b_T + 2 nu log T - closed form (mod 2pi)')
def LZ(s, T):
    f = lambda t, w: [.5j * s * np.exp(-1j * np.pi * t * t) * w[1], -.5j * s * np.exp(1j * np.pi * t * t) * w[0]]
    r = solve_ivp(f, (-T, T), np.array([0, 1], complex), method='DOP853', rtol=1e-12, atol=1e-12); return r.y[1, -1].conjugate(), r.y[0, -1]
for s in (1.0, 3.0, 5.0, 8.0):
    for T in (10., 20., 40.):
        a, b = LZ(s, T); nu = s * s / (8 * np.pi); cf = np.pi - np.pi / 4 + np.imag(loggamma(1j * nu)) - nu * np.log(2 * np.pi); e = (np.angle(b) + 2 * nu * np.log(T) - cf + np.pi) % (2 * np.pi) - np.pi
        print('    %4.1f %5.0f  %.5f  %+.5f   (times T: %+.3f)' % (s, T, abs(a) * np.exp(-s * s / 8), e, e * T))
