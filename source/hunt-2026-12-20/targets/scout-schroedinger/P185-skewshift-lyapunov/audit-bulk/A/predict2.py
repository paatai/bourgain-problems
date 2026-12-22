"""Auditor A: as predict.py, but with the limit T -> infinity, eps -> 0 of the phase of kappa_1 in closed form:
   phase of b_T = theta_inf(s) + c(s) log T (first order boundary terms at +-T removed, so the error is O(T^-2)); the log T cancels against chi_2+chi_3."""
from predict import *
_th = {}
def theta(s, T):
    a, b = ab(s, T); U = np.array([[a, b], [b.conjugate(), a.conjugate()]])
    def Q(t): x = 1j * s / 2 * cmath.exp(-1j * math.pi * t * t) / (-2j * math.pi * t); return np.array([[0, x], [x.conjugate(), 0]])   # Q' = B + O(t^-2), B_12 = (is/2)e^{-i pi t^2}
    V = (np.eye(2) - Q(T)) @ U @ np.linalg.inv(np.eye(2) - Q(-T)); return V[0, 0], V[0, 1]
def theta_inf(s):
    k = round(s, 12)
    if k not in _th:
        T = 25 + 2 * s; c = s * s / (4 * math.pi); out = []
        for t in (T, 1.13 * T):
            a, b = theta(s, t); out.append(b / abs(b) * cmath.exp(-1j * SIGN * c * math.log(t)))
        _th[k] = (sum(out) / abs(sum(out)), abs(out[0] - out[1]))
    return _th[k]
SIGN = -1        # found numerically: phase of b_T = theta_inf - c log T
def kappa1_inf(C):
    v = float(C.vr * C.ell); w = 1e-7 * v; Tp = w * math.sqrt(float(C.eps)); c = C.s**2 / (4 * math.pi); u, d = theta_inf(C.s); b = u * cmath.exp(1j * SIGN * c * math.log(Tp))
    chi = -C.dsum(-v + w, v - w); q = C.q; ph = lambda j: cmath.phase(C.B[j % q]); cp = ph(C.K - C.h) + ph(C.K + C.h) - 2 * ph(C.K) - 4 * math.pi * frac(C.vr**2 * C.ell / (2 * q))
    k = -(b.conjugate()**2) * cmath.exp(-2j * chi + 1j * cp); return k / abs(k) * (1 - math.exp(-C.s**2 / 4)), d
def predict2(C): k1, d = kappa1_inf(C); return C.s**2 / 4 + series(k1, C.s), k1, d
if __name__ == "__main__":
    for s in (3.0, 5.0, 8.0):
        for T in (20, 30, 45, 60, 80): a, b = theta(s, T); print("s=%.0f T=%d |a|e^{-s^2/8}=%.6f  phase of b minus +-c log T: %+.5f %+.5f" % (s, T, abs(a) * math.exp(-s * s / 8), cmath.phase(b * cmath.exp(-1j * s * s / (4 * math.pi) * math.log(T))), cmath.phase(b * cmath.exp(1j * s * s / (4 * math.pi) * math.log(T)))))
