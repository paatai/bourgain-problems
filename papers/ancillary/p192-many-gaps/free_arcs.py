"""Floating point illustration for Section 7 (not a part of the proof): for each mu half of the length of the largest arc of R/(pi Z)
that contains none of the numbers psi_+-^(0)(S) - nu log S (2881 phases phi), for several S, and the bound E_S of Lemma 4."""
import numpy as np

def zero_energy(mu, P, S):
    """(y, y') at S for the even and the odd solution of y'' = mu cos(s^2+phi) y, Runge-Kutta of order 4"""
    n = len(P); u = np.vstack([np.ones(n), np.zeros(n)]); du = np.vstack([np.zeros(n), np.ones(n)]); s = 0.0
    f = lambda s, u: mu * np.cos(s * s + P) * u
    while s < S - 1e-12:
        h = min(0.02 / (1 + 0.3 * s), S - s)
        k1u = du; k1v = f(s, u)
        k2u = du + h / 2 * k1v; k2v = f(s + h / 2, u + h / 2 * k1u)
        k3u = du + h / 2 * k2v; k3v = f(s + h / 2, u + h / 2 * k2u)
        k4u = du + h * k3v; k4v = f(s + h, u + h * k3u)
        u = u + h / 6 * (k1u + 2 * k2u + 2 * k3u + k4u); du = du + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v); s += h
    return u, du

def angle(mu, P, S):
    nu = np.sqrt(mu * mu / 8 - 0.25); u, du = zero_energy(mu, P, S); th = S * S + P
    w = mu * np.sin(th) / (2 * S) - mu * np.cos(th) / (4 * S**3) + mu**2 * np.sin(2 * th) / (32 * S**3)
    Phi = -mu * np.cos(th) / (4 * S * S)                    # up to c_2/S^4
    return np.arctan2(nu * np.exp(-Phi) * u, S * np.exp(Phi) * (du - w * u) - np.exp(-Phi) * u / 2), nu

def bound(mu, S):
    c1 = 3 * mu / 4 + 7 * mu**2 / 32 + mu**3 / (24 * 3**.5); c2 = 3 * mu / 4 + mu**2 / 64; c3 = (mu / 4 + mu**2 / 32)**2
    F = mu / (4 * S * S) + c2 / S**4
    return np.exp(2 * F) / np.sqrt(mu * mu / 8 - 0.25) * ((mu**3 / 16 + c1) / (2 * S**2) + (c2 * mu**2 / 4 + c3) / (4 * S**4))

P = np.linspace(0, 2 * np.pi, 2881)
for mu in (2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0):
    for S in (6.0, 8.0, 10.0, 16.0, 20.0):
        d, nu = angle(mu, P, S)
        a = np.sort(((d - nu * np.log(S)) % np.pi).ravel()); g = np.diff(np.r_[a, a[0] + np.pi]); i = np.argmax(g)
        print('mu %.1f  S %2d  half of the largest free arc %.4f  its centre at S (mod pi) %.4f  E_S %.4f'
              % (mu, S, g[i] / 2, (a[i] + g[i] / 2 + nu * np.log(S)) % np.pi, bound(mu, S)), flush=True)
