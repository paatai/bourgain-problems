"""How small must lambda be before the statements say anything?  Only the visible exponents are used, no hidden constants.
L = ln(1/lambda).  Window of Theorem A non-empty (for small lambda): m L <= exp(a L), m = ceil(8/tau)+3, a = tau/16."""
from math import log, exp, ceil
from scipy.optimize import brentq
def edge(m, a):                       # largest root of a L = ln(m L)
    f = lambda L: a*L - log(m*L)
    lo = 1/a                          # minimum of f
    return brentq(f, lo, 1e9)
print("Theorem A: tau, m, a, log10 of the largest small lambda with a non-empty window")
for tau in (0.999, 0.89, 0.75, 0.5, 0.25, 0.1, 0.01):
    m, a = ceil(8/tau)+3, tau/16
    print(f"  tau={tau}: m={m}, a={a:.5f}, 10^{-edge(m,a)/log(10):.1f}")
best = min(edge(ceil(8/(j/2000))+3, j/32000) for j in range(20,2000))
print("  smallest over all tau < 1: 10^%.1f" % (-best/log(10)))
m = ceil(8*44)+3+1
print(f"Theorem E: m={m}, a=1/11: N_1 <= N_2 needs lambda <= 10^{-edge(m,1/11)/log(10):.1f}")
for k in (1,2,3):
    print(f"  k={k}: N_2^(-1/(7(k+2))) <= exp(-lambda^(-1/12)) needs lambda <= 10^{-132*log(7*(k+2))/log(10):.1f}")
print("Theorem D(b): R >= 1 needs lambda <= 15^(-48k):", ", ".join(f"k={k}: 10^{-48*k*log(15)/log(10):.0f}" for k in (2,3)))
# The paper: window (1.6), m = ceil(16/tau)+3 >= 20, upper end exp(lambda^(-tau/10)); Theorem 4 with h = eps_1^(1/(k+2)), eps_1 = exp(-lambda^(-1/11)/6).
best = min(edge(ceil(16/(j/2000))+3, j/20000) for j in range(20,2000))
print("Paper, (1.6): smallest over all tau < 1: 10^%.1f" % (-best/log(10)))
f = lambda L: exp(L/10) - 20*L
print("  exp(L/10) < 20 L for L = ln(1/lambda) between %.3f and %.2f, so the window is empty for exp(-%.2f) < lambda <= 1/2" % (brentq(f, 1e-6, 1), edge(20, 0.1), edge(20, 0.1)))
for k in (1,2,3):
    print(f"Paper, Theorem 4, k={k}: h <= exp(-lambda^(-1/12)) needs lambda <= 10^{-132*log(6*(k+2))/log(10):.1f};"
          f" h <= exp(-(k+2) lambda^(-1/12)) (fix P4) needs lambda <= 10^{-132*log(6*(k+2)**2)/log(10):.1f}")
