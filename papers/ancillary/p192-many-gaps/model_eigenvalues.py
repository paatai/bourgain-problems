"""Floating point illustration for Section 7 and Figure 1 (not a part of the proof): the first negative eigenvalues
e_1 < e_2 < ... of h_{mu,phi} = -d^2/ds^2 + mu cos(s^2+phi) for many phases phi.
-k^2 is an eigenvalue if and only if the angle at S of the decaying solution is equal, modulo pi, to the angle of the even or of
the odd solution (equation (2.10) of the note).
Usage: python3 model_eigenvalues.py mu number_of_phases k_min      (used: 4 96 0.0008, about 4 minutes on one core)"""
import sys
import numpy as np
mu, nph, kmin = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
S = 8.0; S1 = 40.0; nu = np.sqrt(mu * mu / 8 - 0.25)
P = np.linspace(0, 2 * np.pi, nph + 1)[:-1]

def w_Phi(s):
    th = s * s + P
    return (mu * np.sin(th) / (2 * s) - mu * np.cos(th) / (4 * s**3) + mu**2 * np.sin(2 * th) / (32 * s**3), -mu * np.cos(th) / (4 * s * s))

def angle(s, y, dy):
    w, Phi = w_Phi(s)
    return np.arctan2(nu * np.exp(-Phi) * y, s * np.exp(Phi) * (dy - w * y) - np.exp(-Phi) * y / 2)

def integrate(k, s, send, y, dy):
    """y'' = (mu cos(s^2+phi) + k^2) y, Runge-Kutta of order 4, from s to send"""
    f = lambda s, u: (mu * np.cos(s * s + P) + k * k) * u
    sg = 1 if send > s else -1
    while sg * (send - s) > 1e-12:
        h = sg * min(0.02 / (1 + 0.3 * s), abs(send - s))
        k1u = dy; k1v = f(s, y); k2u = dy + h / 2 * k1v; k2v = f(s + h / 2, y + h / 2 * k1u)
        k3u = dy + h / 2 * k2v; k3v = f(s + h / 2, y + h / 2 * k2u); k4u = dy + h * k3v; k4v = f(s + h, y + h * k3u)
        y = y + h / 6 * (k1u + 2 * k2u + 2 * k3u + k4u); dy = dy + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v); s += h
        m = np.abs(y).max(axis=0) + np.abs(dy).max(axis=0) if y.ndim > 1 else np.abs(y) + np.abs(dy)
        if m.max() > 1e8: y, dy = y / m, dy / m
    return y, dy

def decaying(k):
    """angle at S of the decaying solution.  For s > S1 the averaged equation psi' = nu - (k s)^2/nu sin(psi)^2 (t = log s) is used"""
    n = len(P)
    if 18 / k <= S1: return angle(S, *integrate(k, S1, S, np.ones(n), -k * np.ones(n)))
    t, t0 = np.log(18 / k), np.log(S1); psi = np.pi - np.arctan(nu / 18)
    f = lambda t, p: nu - np.exp(2 * t) * k * k / nu * np.sin(p)**2
    m = int(np.ceil((t - t0) / 1e-3)); h = (t - t0) / m
    for i in range(m):
        a = f(t, psi); b = f(t - h / 2, psi - h / 2 * a); c = f(t - h / 2, psi - h / 2 * b); d = f(t - h, psi - h * c)
        psi -= h / 6 * (a + 2 * b + 2 * c + d); t -= h
    w, Phi = w_Phi(S1); y = np.sin(psi) * np.exp(Phi) / nu
    dy = np.exp(-Phi) * (np.cos(psi) + np.exp(-Phi) * y / 2) / S1 + w * y
    return angle(S, *integrate(k, S1, S, y, dy))

ks = np.r_[np.exp(np.linspace(np.log(2.1), np.log(0.2), 420))[:-1], np.exp(np.linspace(np.log(0.2), np.log(kmin), 160))]
D = []
for k in ks:
    y, dy = integrate(k, 0.0, S, np.vstack([np.ones(nph), np.zeros(nph)]), np.vstack([np.zeros(nph), np.ones(nph)]))
    D.append(np.sin(decaying(k) - angle(S, y, dy)))
D = np.array(D); E = []
for i in range(nph):
    z = []
    for m in (0, 1):
        for j in range(len(ks) - 1):
            a, b = D[j, m, i], D[j + 1, m, i]
            if a * b < 0: z.append((-(ks[j] * (ks[j + 1] / ks[j])**(a / (a - b)))**2, 'even' if m == 0 else 'odd'))
    E.append(sorted(z))
print('mu = %g, %d phases; range of the eigenvalues e_r over the phases' % (mu, nph))
for r in range(min(len(z) for z in E)):
    v = [z[r][0] for z in E]
    print('e_%d: min %.5g  max %.5g  eigenfunctions %s' % (r + 1, min(v), max(v), '/'.join(sorted(set(z[r][1] for z in E)))))
