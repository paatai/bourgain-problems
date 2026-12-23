#!/usr/bin/env python3
"""Section 7: the choices (7.1), (7.2), (7.3) and all inequalities that follow from them, in the log domain.
For (q,s,theta,B,delta,a) we choose r (least number of a grid with (7.1)), J (least with (7.2)), then L = log(1/eps),
D = 1 or 1000 (any common denominator), k = least integer with a (kD)^s gamma >= (q-1/2) L, and compute the exact logs of
  eta/rho^q, rho^(2q+1)/eta, ||Z0||_W, T, and the weighted size of the last mode.
The constants tau0, c1 of Proposition 10 are set to 1 here (they do not depend on eps)."""
import math, itertools
def chain(r, target):
    M, J = 1.0, 0
    while M < target:
        M += 1 / (r * (1 + r * M)); J += 1
        if J > 5_000_000: return None
    return M, J
bad = 0; n = 0; worst = [1e9] * 5
for q, s, th, B, de, a, D in itertools.product((2, 3, 4, 7), (0.25, 0.5, 1.0), (0.3, 0.9), (0.5, 3.0), (0.3, 2.0), (0.1, 5.0), (1, 1000)):
    r = 1.0
    while True:
        Ls = r ** (-s); gam = 1 - q * Ls
        if (q + 1) / r ** 2 < 1 and gam > 0.5 and q * (2 * q - 1) * Ls / gam < de: break
        r *= 1.05
    t = ((B + 3) / th) ** (1 / s)
    # number of links: exact recursion if it is short, otherwise the lower bound M_J^2 >= 1 + 2J/(r(1+r))
    if t * t * r * (1 + r) / 2 < 2e5:
        c = chain(r, t * 1.0000001)
        M, J = c
    else:
        J = math.ceil((t * t * 1.000001 - 1) * r * (1 + r) / 2); M = math.sqrt(1 + 2 * J / (r * (1 + r)))
    lC3 = math.log(8 * J + 6)
    assert th * M ** s > B + 3
    for L in (1e4, 1e5, 1e6, 1e8):
        x0 = (q - 0.5) * L
        k = max(1, math.ceil((x0 / (a * gam)) ** (1 / s) / D))
        if k < 10 ** 9:                            # for larger k the rounding of k does not matter
            while k > 1 and a * ((k - 1) * D) ** s * gam >= x0: k -= 1
            while a * (k * D) ** s * gam < x0: k += 1
        A = a * (k * D) ** s                      # a kappa^s
        Cp = a * D ** s * gam                     # log C'
        lrho = -L - lC3 - A * Ls; leta = -L - lC3 - A
        n += 1
        tol = 1e-6 * L
        t1 = ((q - 1) * lC3 - L / 2) - (leta - q * lrho)                  # eta/rho^q <= C3^(q-1) eps^(1/2)
        t2 = (Cp / gam - L) - ((2 * q + 1) * lrho - leta)                  # rho^(2q+1)/eta <= C'^(1/gam) eps
        z = (2 * J + 1) * 2 / (8 * J + 6) + 1 / (8 * J + 6)               # ||Z0||_W/eps
        t3 = 0.5 - z
        t4 = (2 * q * lC3 + 2 * q * Ls * Cp / gam + (2 * q + q * (2 * q - 1) * Ls / gam) * L) - (-2 * q * lrho)   # T <= C eps^(-2q-...)
        grow = leta + th * A * M ** s                                      # log of the weighted size of the last mode
        t5 = grow - (-lC3 + (B + 1) * L)
        ok = t1 >= -tol and t2 >= -tol and t3 >= -1e-12 and t4 >= -tol and t5 >= -tol and a * (k * D) ** s * gam <= x0 + Cp + tol
        for i, v in enumerate((t1 / L, t2 / L, t3, t4 / L, t5 / L)): worst[i] = min(worst[i], v)
        if not ok:
            bad += 1; print('VIOLATION', q, s, th, B, de, a, D, L, t1, t2, t3, t4, t5)
print(f'{n} cases, {bad} violations; least margins (divided by L): eta/rho^q {worst[0]:.2e}, rho^(2q+1)/eta {worst[1]:.2e}, ||Z0|| {worst[2]:.2e}, time {worst[3]:.2e}, growth {worst[4]:.2e}')
# 7.5 (B3): r = 2q, theta M_J^s > 1, k fixed
for q in range(2, 12):
    r = 2 * q
    assert (q + 1) / r ** 2 < 1
print('7.5: (q+1)L_0^2 < 1 for r = 2q, q = 2..11: ok (it is (q+1)/(4q^2))')
# concavity of the exponent of the example weight in the remark of 7.5: f(x) = (log(e^sg + x))^sg
for sg in (1.01, 1.5, 2, 3, 6):
    f = lambda x: math.log(math.exp(sg) + x) ** sg
    xs = [10 ** (i / 7) - 1 for i in range(0, 90)]
    sub = min(f(x) + f(y) - f(x + y) for x in xs for y in xs)
    ratio = [f(2 * 10 ** e) - f(10 ** e) for e in (1, 3, 9, 27, 81, 243)]
    print(f'sigma={sg}: min f(x)+f(y)-f(x+y) = {sub:.4g} (must be >= 0); f(2n)-f(n) at n=10^1..10^243: ' + ' '.join(f'{v:.3g}' for v in ratio))
