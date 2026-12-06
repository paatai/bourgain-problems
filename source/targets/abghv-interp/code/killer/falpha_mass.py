"""KILLER check (c): exact mass of ABGHV's f_alpha = -pi cot(t/2) L_alpha(t) >= 0.
f_alpha = Re H on T with H in H^1, H(0) = pi (pi - alpha)  =>  int_{-pi}^{pi} f_alpha dt = 2 pi^2 (pi - alpha).
Since h = (f_gamma - f_beta)/pi^2 with f >= 0:  ||h||_{L^1(dt)} <= 2(2pi - gamma - beta) < 4pi - 2 (beta = 1).
"""
import mpmath as mp
mp.mp.dps = 25
def f(t, a):
    s = mp.sin((t - a) / 2)
    if s == 0:
        return mp.mpf(0)
    return -mp.pi * mp.cot(t / 2) * mp.log(abs(s / mp.sin((t + a) / 2)))
for a in [mp.mpf(1), mp.mpf(1) / 3, mp.mpf(1) / 64, mp.mpf(2) ** -20]:
    pts = sorted(p for p in ({mp.mpf(0), a / 4, a / 2, a, 2 * a, 4 * a, mp.mpf(1) / 2, mp.mpf(1), mp.pi} | {a * mp.mpf(2) ** k for k in range(3, 80)}) if p <= mp.pi)
    val = 2 * mp.quad(lambda t: f(t, a), pts)
    neg = min(f(t, a) for t in mp.linspace(a / 1000, mp.pi - mp.mpf(1)/1000, 2000))
    print(f"alpha={mp.nstr(a, 6):>12s}  int f = {mp.nstr(val, 15)}   2pi^2(pi-alpha) = {mp.nstr(2 * mp.pi**2 * (mp.pi - a), 15)}   min f on grid = {mp.nstr(neg, 5)}")
