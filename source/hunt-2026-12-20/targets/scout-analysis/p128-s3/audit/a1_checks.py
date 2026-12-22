"""Independent checks for PART1.md (Theorem A, Corollary B). One core.
 A  Lemma 1: identity, constant 1/(2 pi), sharpness, against a direct computation of Re Phi by quadrature.
 B  closed form of the integral over one gap against quadrature.
 C  Corollary B: inequality (1), M_E(x) and tails for random x in X; D_E(x,y) -> 0 for close pairs in X.
 D  consistency: inf D_E > 0 for Example 18 (a set in S_3), D_E -> 0 for Example 19 (a set outside S_3).
"""
import math, random
import numpy as np
random.seed(5); np.random.seed(5)
sin, log, pi = math.sin, math.log, math.pi

def kp(x, t):            # d/dtheta cot((x-theta)/2)
    return 0.5/np.sin((x-t)/2)**2

def gap_int(x, a, b):    # int_a^b dist(t,{a,b}) kappa_x'(t) dt, x outside [a,b]
    c = (a+b)/2
    return 2*log(sin((x-c)/2)**2/abs(sin((x-a)/2)*sin((x-b)/2)))

def gap_int_diff(x, y, a, b):   # int_a^b dist |kappa_x'-kappa_y'|, exact if there is no sign change in the gap
    m1 = ((x+y)/2) % (2*pi); m2 = (m1+pi) % (2*pi)
    pts = [m for m in (m1, m1-2*pi, m1+2*pi, m2, m2-2*pi, m2+2*pi) if a < m < b]
    if not pts:
        return abs(gap_int(x, a, b)-gap_int(y, a, b))
    n = 20001
    t = np.linspace(a, b, n); d = np.minimum(t-a, b-t)
    f = d*np.abs(kp(x, t)-kp(y, t))
    h = (b-a)/(n-1)
    return float(h*(f.sum()-0.5*(f[0]+f[-1])))

# ---------- A
print("A  Lemma 1 with g supported on gaps away from x, y (so Re Phi(x) is given by a regular integral)")
worst = 0; best = 0
for trial in range(300):
    # gaps: random disjoint arcs away from x, y
    x, y = sorted(np.random.uniform(0, 2*pi, 2))
    cuts = np.sort(np.random.uniform(0, 2*pi, 2*random.randint(1, 6)))
    gaps = [(cuts[2*i], cuts[2*i+1]) for i in range(len(cuts)//2)]
    gaps = [(a, b) for a, b in gaps if not (a-0.02 < x < b+0.02 or a-0.02 < y < b+0.02) and b-a > 1e-3]
    if not gaps: continue
    lhs = 0; D = 0
    for a, b in gaps:
        n = 4000
        t = a+(np.arange(n)+0.5)*(b-a)/n
        k = 1/np.tan((x-t)/2)-1/np.tan((y-t)/2)
        if trial % 2:                       # random balanced g with |g| <= 1
            s = np.random.uniform(-1, 1, 8)
            g = sum(s[j]*np.sin(2*pi*(j+1)*(t-a)/(b-a)) for j in range(8))
            g -= g.mean(); g /= np.abs(g).max()
        else:                               # extremal g: sign of k minus its median
            g = np.where(k > np.median(k), 1.0, -1.0); g -= g.mean()
            g /= np.abs(g).max()
        lhs += (g*k).sum()*(b-a)/n
        D += gap_int_diff(x, y, a, b)
    r = abs(lhs)/(2*pi)/(D/(2*pi))
    worst = max(worst, r)
    if trial % 2 == 0: best = max(best, r)
print(f"   max |Re Phi(x)-Re Phi(y)| / (D_E max|Im Phi|/2pi) = {worst:.5f} (must be <= 1; extremal g reach {best:.5f})")

# direct check of the formula Re Phi = -(1/2pi) int g kappa and of the sign, through the Taylor series of iH[g]
N = 1 << 16
th = 2*pi*np.arange(N)/N
g = np.zeros(N)
for a, b, s in [(1.0, 1.5, 1.0), (2.2, 2.9, -0.7), (4.0, 5.0, 0.4)]:
    m = (th > a) & (th < b); u = (th[m]-a)/(b-a)
    g[m] = s*np.sin(2*pi*u)*np.sin(pi*u)**2
F = np.fft.fft(g)/N
coef = np.zeros(N, complex); coef[0] = F[0]; coef[1:N//2] = 2*F[1:N//2]      # H[g] = c0 + 2 sum_{n>0} c_n z^n
Phi = 1j*np.fft.ifft(coef)*N
print(f"   max |Im Phi - g| = {np.abs(Phi.imag-g).max():.1e}, |Phi(0)| = {abs(coef[0]):.1e}")
for i, j in [(3000, 20000), (36000, 60000), (17000, 19000)]:
    x, y = th[i], th[j]
    mask = g != 0
    k = np.zeros(N); k[mask] = 1/np.tan((x-th[mask])/2)-1/np.tan((y-th[mask])/2)
    I = (g*k).sum()*2*pi/N
    print(f"   x={x:.3f} y={y:.3f}: Re Phi(x)-Re Phi(y) = {Phi.real[i]-Phi.real[j]:+.10f},  -(1/2pi) int g(kappa_x-kappa_y) = {-I/(2*pi):+.10f}")

# ---------- B
print("B  closed form of the gap integral")
err = 0
for _ in range(200):
    a = random.uniform(0, 5); b = a+random.uniform(0.01, 1.2)
    x = b+random.uniform(0.02, 2*pi-(b-a)-0.04)
    n = 20000; t = a+(np.arange(n)+0.5)*(b-a)/n
    q = (np.minimum(t-a, b-t)*kp(x, t)).sum()*(b-a)/n
    err = max(err, abs(q-gap_int(x, a, b))/q)
print(f"   max relative error {err:.1e}")
