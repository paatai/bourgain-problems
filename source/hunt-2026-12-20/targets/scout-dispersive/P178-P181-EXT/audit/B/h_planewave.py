"""[BOS, Remark 3.2, (3.11)]: int_{B_{3/4}} |grad u|^p <= C_p ( eps^{2-p} int_{B_{4/5}} V + 1 ), proved there for p >= 4 and conjectured for every p > 2 (all solutions).
Plane wave u = (1-eps^2 M^2)^{1/2} exp(i M x_1): is it a solution, and what are the two sides?  Comparison with (D2) of the object."""
import sympy as sp, math
x, M, e = sp.symbols('x M epsilon', positive=True)
A = sp.sqrt(1-e**2*M**2); u = A*sp.exp(sp.I*M*x)
print("residual of -u'' - eps^-2 u(1-|u|^2):", sp.simplify(-sp.diff(u, x, 2)-u*(1-A**2)/e**2), "  V =", sp.simplify((1-A**2)**2/(4*e**2)), "  |grad u|^2 =", sp.simplify(A**2*M**2))
vol = lambda N, r: math.pi**(N/2)/math.gamma(N/2+1)*r**N
print("N=3. Columns: p, eps, M | left side of (3.11), eps^{2-p} int V + 1, quotient | right side of (D2) without constant: eps^{2-p} int_{B_5/8} V + k^{p-2} E, quotient (left side over B_1/2)")
for p in (2.5, 3.0, 3.5, 4.0, 5.0):
    for eps in (1e-2, 1e-4, 1e-8):
        k = math.log(1/eps); m = k; a2 = 1-eps**2*m**2; g = math.sqrt(a2)*m; V = eps**2*m**4/4
        L = g**p*vol(3, .75); R = eps**(2-p)*V*vol(3, .8)+1; E = (g*g/2+V)*vol(3, 1); L2 = g**p*vol(3, .5); R2 = eps**(2-p)*V*vol(3, .625)+k**(p-2)*E
        print(f"p={p:3.1f} eps={eps:7.0e} M=k={m:6.2f} | {L:12.4g} {R:12.4g} {L/R:10.3g} | {R2:12.4g} {L2/R2:8.3g}")
print("For 2 < p < 4 the quotient of (3.11) grows like k^p; so (3.11) cannot hold for 2 < p < 4 without a term that contains the energy. (D2) is consistent.")
