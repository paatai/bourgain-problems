# Audit of P069: the constants of Section 4 (closed forms, 30 digits) and the Claim inside Lemma 3 for eps = 1/200.
from mpmath import mp, mpf, gamma, psi, sqrt, pi, quad, log, cos, acos, exp, findroot
mp.dps = 30
# E|cos th|^s = Gamma((s+1)/2) / (sqrt(pi) Gamma(s/2+1))
Ea = lambda s: gamma((mpf(s)+1)/2)/(sqrt(pi)*gamma(mpf(s)/2+1))
m = Ea(mpf(1)/2)
d = (psi(0, mpf(5)/4) - psi(0, mpf(3)/4))/2          # -(d/ds) log E a^s at s=1/2
tau2 = (psi(1, mpf(3)/4) - psi(1, mpf(5)/4))/4       # (d/ds)^2 log E a^s at s=1/2
print("E a = 2/pi:", Ea(1), 2/pi)
print("m = E sqrt(a) =", m, "   m >= 2/pi:", m >= 2/pi)
print("sqrt(pi)*m = Gamma(3/4)/Gamma(5/4) =", sqrt(pi)*m, "  (file, Section 9: 1.35209)")
print("d =", d, "  tau^2 =", tau2)
# cross-check by quadrature
q = lambda f: 2/pi*quad(f, [0, pi/4, pi/2])
mm = q(lambda t: sqrt(cos(t))); dd = q(lambda t: sqrt(cos(t))*log(1/cos(t)))/mm
tt = q(lambda t: sqrt(cos(t))*(log(1/cos(t))-dd)**2)/mm
print("quadrature:", mm, dd, tt)
eps = mpf(1)/200
print("final factor: (2/sqrt(pi))(1-eps)^3 =", 2/sqrt(pi)*(1-eps)**3, "> 11/10:", 2/sqrt(pi)*(1-eps)**3 > mpf(11)/10)
print("with the true m: sqrt(pi) m (1-eps)^3 =", sqrt(pi)*m*(1-eps)**3)
h0 = sqrt(pi)/2
print("S_C(equator) = 2 pi * 2 h0 =", 4*pi*h0, "= 2 pi^{3/2} =", 2*pi**1.5, ";  pi/(4 h0) = h0:", pi/(4*h0), h0, ";  4 h0 = 2 sqrt(pi):", 4*h0, 2*sqrt(pi))
print("P(C) = |2 sqrt(pi) C|/|C|^2 =", (2*sqrt(pi))**3/(pi*2*h0), ";  P(ball) = 3 pi^2/4 =", 3*pi**2/4)

# Claim in Lemma 3: E_Q (M^2-(s-Y)^2)_+ >= max{(1-eps)(M^2-s^2), (1-eps) tau^2/eps} for |s| <= M
import numpy as np
N = 400000
# substitution cos th = a, th uniform on (0, pi/2); midpoint rule in th, refined near pi/2 by th = pi/2*(1-(1-x)^3)
x = (np.arange(N)+0.5)/N; th = np.pi/2*(1-(1-x)**3); w = 3*(1-x)**2/N
a = np.sin(np.pi/2*(1-x)**3); wQ = w*np.sqrt(a); wQ /= wQ.sum()
Y = -np.log(a) - float(d)
print("discrete Q: E Y = %.2e, E Y^2 = %.8f" % ((wQ*Y).sum(), (wQ*Y*Y).sum()))
def worst(M, e, ns=401):
    s = np.linspace(-M, M, ns); t2 = float(tau2)
    E = np.array([(wQ*np.maximum(M*M-(si-Y)**2, 0)).sum() for si in s])
    return min((E/np.maximum((1-e)*(M*M-s*s), (1-e)*t2/e))), s[np.argmin(E/np.maximum((1-e)*(M*M-s*s), (1-e)*t2/e))]
for e in (0.05, 0.02, 1/200):
    lo, hi = 1.0, 2000.0
    for _ in range(22):
        mid = (lo+hi)/2
        if worst(mid, e, 121)[0] >= 1: hi = mid
        else: lo = mid
    print("eps = %-6g: Claim of Lemma 3 holds numerically from M = %.1f on;  at 1.05*M the worst ratio is %.4f at s = %.1f;  at 3*M: %.4f" % (e, hi, *worst(1.05*hi, e), worst(3*hi, e)[0]))
