"""Shared tools for the abghv-interp target (ABGHV, GAFA 5 (1995), b_0(E) vs por(E)).

Conventions (as in ABGHV / Vymenets): T = R / 2piZ parametrised by theta in (-pi, pi];
conjugate function  f~(x) = (1/2pi) p.v. int f(t) cot((x-t)/2) dt;
all L^1 norms below are with respect to d(theta) (not normalised).
"""
import numpy as np


def porosity(theta):
    """Exact porosity por(E) = inf_I max{|J| : J subarc of I free of E} / |I|
    for a finite set E = {e^{i theta_k}} (theta in any order, radians).

    For fixed covered points theta_i..theta_j (cyclically consecutive) with interior
    max gap G, the optimal arc extends min(G, adjacent gap) into each neighbouring gap,
    giving ratio G / (theta_j - theta_i + min(G, g_left) + min(G, g_right)).
    Arcs covering <= 1 point have ratio >= 1/2.
    """
    th = np.sort(np.mod(np.asarray(theta, dtype=float), 2 * np.pi))
    n = len(th)
    gaps = np.diff(np.concatenate([th, [th[0] + 2 * np.pi]]))  # gaps[i] = th[i+1]-th[i]
    best = 0.5
    arg = None
    ext = np.concatenate([gaps, gaps])
    pos = np.concatenate([th, th + 2 * np.pi])
    for i in range(n):
        # covered points i..j, j = i+1 .. i+n-1 ; interior gaps ext[i..j-1]
        inner = ext[i:i + n - 1]
        G = np.maximum.accumulate(inner)
        L = pos[i + 1:i + n] - pos[i]
        gl = gaps[i - 1]
        gr = ext[i + 1:i + n]
        tot = L + np.minimum(G, gl) + np.minimum(G, gr)
        tot = np.minimum(tot, 2 * np.pi)
        r = G / tot
        k = int(np.argmin(r))
        if r[k] < best:
            best = float(r[k])
            arg = (i, i + 1 + k)
    return best, arg


def conj_truncated_cot(x, gam, bet):
    """Conjugate of g(t) = cot(t/2) 1_{gam<|t|<bet}(t), minus its mean (the constant (bet-gam)/pi):
    returns (1/pi) cot(x/2) [L_gam(x) - L_bet(x)],  L_a(x) = log|sin((x-a)/2) / sin((x+a)/2)|."""
    x = np.asarray(x, dtype=float)

    def L(a):
        return np.log(np.abs(np.sin((x - a) / 2) / np.sin((x + a) / 2)))

    return (1 / np.pi) / np.tan(x / 2) * (L(gam) - L(bet))
