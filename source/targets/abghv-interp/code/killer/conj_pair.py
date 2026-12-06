"""KILLER check (c): the conjugate pair g = cot(t/2) 1_{gamma<|t|<beta} = h~.

Convention (ABGHV 0.4 (5)): f~(x) = p.v. (1/2pi) int_{-pi}^{pi} f(t) cot((x-t)/2) dt
                                  = (1/2pi) int_0^pi (f(x-u) - f(x+u)) cot(u/2) du.
Claim: h(x) = -(1/pi) cot(x/2) [L_g(x) - L_b(x)], L_a(x) = log|sin((x-a)/2)/sin((x+a)/2)|.

1. Symbolic: the cot product identity and the antiderivative used to evaluate g~ in closed form.
2. Numeric: g~ by direct p.v. quadrature vs. closed form (beta-gamma)/pi - h.
3. Numeric: h~ by direct p.v. quadrature vs. g (pointwise), independent of step 2.
4. FFT: conjugate of sampled h vs g in L^1.
"""
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 30

# ---------------- 1. symbolic ----------------
A, B, x, t, a = sp.symbols('A B x t a', real=True)
ident = sp.cot(A) * sp.cot(B) - (1 + sp.cot(A + B) * (sp.cot(A) + sp.cot(B)))
print("cot identity residual (should be 0):", sp.simplify(sp.expand_trig(ident.rewrite(sp.sin))))
F = -2 * sp.log(sp.sin((x - t) / 2))
print("d/dt[-2 log sin((x-t)/2)] - cot((x-t)/2) =", sp.simplify(sp.diff(F, t) - sp.cot((x - t) / 2)))
# integral over gamma<|t|<beta of cot(t/2)cot((x-t)/2) = 2(beta-gamma) + cot(x/2)*[int cot((x-t)/2) dt]
# int_gamma^beta + int_{-beta}^{-gamma} cot((x-t)/2) dt = 2[L_gamma(x) - L_beta(x)]  (checked numerically below)


def L(aa, xx):
    return mp.log(abs(mp.sin((xx - aa) / 2) / mp.sin((xx + aa) / 2)))


def h(xx, gam, bet):
    xx = mp.mpf(xx)
    if xx == 0:
        return (2 / mp.pi) * (mp.cot(gam / 2) - mp.cot(bet / 2))
    return -(1 / mp.pi) * mp.cot(xx / 2) * (L(gam, xx) - L(bet, xx))


def g(tt, gam, bet):
    tt = mp.mpf(tt)
    tt = (tt + mp.pi) % (2 * mp.pi) - mp.pi
    return mp.cot(tt / 2) if gam < abs(tt) < bet else mp.mpf(0)


def conj_pv(f, xx, breaks):
    """(1/2pi) int_0^pi (f(x-u)-f(x+u)) cot(u/2) du with breakpoints where x+-u hits a break."""
    pts = {mp.mpf(0), mp.pi}
    for b in breaks:
        for s in (+1, -1):
            for kk in (-1, 0, 1):
                u = s * (b - xx) + 2 * kk * mp.pi
                if 0 < u < mp.pi:
                    pts.add(mp.mpf(u))
    pts = sorted(pts)
    integrand = lambda u: (f(xx - u) - f(xx + u)) * mp.cot(u / 2)
    return mp.quad(integrand, pts) / (2 * mp.pi)


gam, bet = mp.mpf(1) / 64, mp.mpf(1)
breaks = [gam, -gam, bet, -bet]
print("\n2. g~ (direct p.v.) vs (beta-gamma)/pi - h(x):")
maxerr2 = 0
for xx in [0.003, 0.01, 0.0156, 0.02, 0.05, 0.3, 0.9, 1.0001, 1.2, 2.0, 3.0]:
    xx = mp.mpf(xx)
    lhs = conj_pv(lambda s_: g(s_, gam, bet), xx, breaks)
    rhs = (bet - gam) / mp.pi - h(xx, gam, bet)
    maxerr2 = max(maxerr2, abs(lhs - rhs))
    print(f"  x={float(xx):8.4f}  g~={float(lhs): .12f}  formula={float(rhs): .12f}")
print("  max |difference| =", mp.nstr(maxerr2, 5))

print("\n3. h~ (direct p.v.) vs g(x):")
maxerr3 = 0
hf = lambda s_: h(((s_ + mp.pi) % (2 * mp.pi)) - mp.pi, gam, bet)
for xx in [0.003, 0.01, 0.02, 0.05, 0.3, 0.9, 1.2, 2.0, 3.0, -0.3, -0.05]:
    xx = mp.mpf(xx)
    lhs = conj_pv(hf, xx, breaks)
    rhs = g(xx, gam, bet)
    maxerr3 = max(maxerr3, abs(lhs - rhs))
    print(f"  x={float(xx):8.4f}  h~={float(lhs): .12f}  g={float(rhs): .12f}")
print("  max |difference| =", mp.nstr(maxerr3, 5))

# ---------------- 4. FFT ----------------
print("\n4. FFT check (2^22 samples):")
M = 2 ** 22
tt = -np.pi + 2 * np.pi * (np.arange(M) + 0.5) / M
gm, bt = float(gam), float(bet)
with np.errstate(divide='ignore', invalid='ignore'):
    Lg = np.log(np.abs(np.sin((tt - gm) / 2) / np.sin((tt + gm) / 2)))
    Lb = np.log(np.abs(np.sin((tt - bt) / 2) / np.sin((tt + bt) / 2)))
    hv = -(1 / np.pi) / np.tan(tt / 2) * (Lg - Lb)
gv = np.where((np.abs(tt) > gm) & (np.abs(tt) < bt), 1 / np.tan(tt / 2), 0.0)
k = np.fft.fftfreq(M, d=1.0 / M)
hc = np.real(np.fft.ifft(-1j * np.sign(k) * np.fft.fft(hv)))
dt = 2 * np.pi / M
print("  ||h~_FFT - g||_1 =", np.sum(np.abs(hc - gv)) * dt, "  (||g||_1 =", np.sum(np.abs(gv)) * dt, ")")
print("  closed form ||g||_1 = 4 log(sin(b/2)/sin(g/2)) =", 4 * np.log(np.sin(bt / 2) / np.sin(gm / 2)))
print("  ||h||_1 (Riemann sum) =", np.sum(np.abs(hv)) * dt, "  mean of h =", np.mean(hv))
