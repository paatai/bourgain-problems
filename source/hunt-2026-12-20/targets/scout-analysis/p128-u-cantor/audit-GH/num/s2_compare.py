"""GH-2 against GH-1 and against the exact one-cell value.
(1) one arc, eta=0: exact value V = m*nd(e*K'/2; k'), k=m^2 (from g1_cell_lp.py, there compared with an LP) <= bound of GH-2, Lemma 1; and bound of GH-1, Main Lemma (eta=0, kappa->1).
(2) GH-2 bound <= GH-1 bound for V=m<=1/3, all omega in (0,1].
(3) criteria: s_i<=exp(-2i/R_i) (GH-1) => sum s_i^{1/8} exp(A/R_i)<oo; cubes eps_{i^3}=beta/i: GH-1 (A2) fails, GH-2 (A3) holds.
(4) n_i=2+ceil(8i/(R_i log 2)) is the least n>=2 with 2^{1-n}<=(1/2)exp(-8i/R_i).
(5) recursions with equality at beta=1: Y=Y'+log cosh(eY) (GH-2) and s=s'+log cosh(es)+(9/4)e tanh(es) (GH-1)."""
import numpy as np, math
from mpmath import mp, mpf, ellipfun, ellipk, asinh, acosh, cosh, log, sqrt, sinh
mp.dps = 100   # 1-m^4 with m=1e-16 needs more than 64 digits
print('(1) e, m: true value/m, GH-2 bound/m, GH-1 bound/m, lower value cosh(e*arccosh(1/m))'); w1 = w2 = 0
for e in (.02, .1, .3, .5, .75):
    for m in (.3, .1, 1e-2, 1e-4, 1e-8, 1e-16):
        m_ = mpf(m); k = m_**2; Kp = ellipk(1-k**2); v = ellipfun('nd', e*Kp/2, m=1-k**2)
        b2 = cosh(e*log((1+sqrt(2))/m_)); s = log(1/m_); b1 = cosh(s*e)+2*e/(1-m_**2)*sinh(s*e); lo = cosh(e*acosh(1/m_))
        w1 = max(w1, v/b2); w2 = max(w2, v/b1); assert lo <= v*(1+mpf(10)**-20) and v <= b2
        if m in (.1, 1e-8): print('  ', e, m, *(mp.nstr(x, 7) for x in (v, b2, b1, lo)))
print('  max true/GH-2:', mp.nstr(w1, 8), ' max true/GH-1:', mp.nstr(w2, 8))
om = np.linspace(1e-4, 1, 2000)[:, None]; m = np.exp(-np.linspace(np.log(3), 60, 3000))[None]; s = np.log(1/m)
r = (np.cosh(om*(s+np.log(1+2**.5)))/(np.cosh(om*s)+2*om/(1-m*m)*np.sinh(om*s))).max(); print('(2) max GH-2/GH-1 for m<=1/3:', r)
beta = 1.; i = np.arange(1, 4001.); e = beta/(i+1); R = np.cumprod(1-e)        # j_i=(i+1)^3
ls = np.logaddexp((1-(3*i*i+3*i+1))*np.log(2), -(i**3+1)*np.log(2)+np.log(2)); print('(3) cubes: GH-1 condition log s_i<=-2i/R_i holds for i=10,100,1000:', [bool(ls[k-1] <= -2*k/R[k-1]) for k in (10, 100, 1000)], ' log of terms of (A3), A=50, at i=100,1000,4000:', [round(ls[k-1]/8+50/R[k-1]) for k in (100, 1000, 4000)])
bad = 0
for b in (.3, 1, 2):
    e = np.minimum(.5, b/i); R = np.cumprod(1-e)
    for k in range(1, 60):
        x = mpf(8*k)/mpf(R[k-1]); n = 2+math.ceil(float(x/log(2))); f = mp.exp(-x)/2; bad += not (mpf(2)**(1-n) <= f and (n == 2 or mpf(2)**(2-n) > f))
print('(4) violations of the formula for n_i:', bad)
def run(kind, Y, N=3*10**6, i0=100):
    out = []
    for i in range(i0, N):
        e = 1/(i+1); lo, hi = Y, 2*Y+3
        Z = Y+e*Y
        for _ in range(6):                                # Newton for Z-Y-f(eZ)=0, convex problem
            t = math.tanh(e*Z); f = e*Z+math.log1p(math.exp(-2*e*Z))-math.log(2)
            g = Z-Y-f-(2.25*e*t if kind else 0); dg = 1-e*t-(2.25*e*e*(1-t*t) if kind else 0); Z -= g/dg
        Y = Z
        if i+1 in (10**3, 10**4, 10**5, 10**6, N): out.append(round(Y, 1))
    return out
print('(5) beta=1, start 100 at i=100, values at 10^3,10^4,10^5,10^6,3*10^6: GH-2', run(0, 100.), ' GH-1', run(1, 100.))
