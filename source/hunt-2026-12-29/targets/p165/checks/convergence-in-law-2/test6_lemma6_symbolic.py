"""
Lemma 6: check of the two averaging identities on plane waves with arbitrary time-dependent amplitudes.
a = A(t) e^{ikx}, b = B(t) e^{ik'x}, G = g(t) e^{i eta x};  alpha = i a_t + a_xx, beta = i b_t + b_xx.
(a)  G a conj(b), eta = k'-k, k,k' of the same sign s:   int G a bar b = s*( d/dt M(G,a,b) - M(G_t,a,b) + i M(G,alpha,b) - i M(G,a,beta) )
     with M multiplier 1/(i eta (|k|+|k'|)).
(b)  G a b, eta = -k-k':  d/dt M'(G,a,b) = M'(G_t,a,b) - i int G a b - i M'(G,alpha,b) - i M'(G,a,beta),  multiplier 1/(k^2+k'^2).
"""
import sympy as sp
t = sp.symbols('t', real=True); k, kp = sp.symbols('k kp', positive=True)
A, B, g = [sp.Function(n)(t) for n in ('A', 'B', 'g')]
Bc = sp.Function('Bc')(t)                       # the complex conjugate of B, treated as an independent function
for s in (1, -1):
    K, KP = s*k, s*kp; eta = KP-K; mult = 1/(sp.I*eta*(k+kp))
    alpha = sp.I*sp.diff(A, t)-K**2*A; betac = -sp.I*sp.diff(Bc, t)-KP**2*Bc          # conj(beta) for real frequencies
    lhs = g*A*Bc
    rhs = s*mult*(sp.diff(g*A*Bc, t)-sp.diff(g, t)*A*Bc+sp.I*g*alpha*Bc-sp.I*g*A*betac)
    print("(a) sign", s, ":", sp.simplify(lhs-rhs))
mult = 1/(k**2+kp**2)
alpha = sp.I*sp.diff(A, t)-k**2*A; beta = sp.I*sp.diff(B, t)-kp**2*B
print("(b):", sp.simplify(mult*(sp.diff(g*A*B, t)-sp.diff(g, t)*A*B)-(-sp.I*g*A*B-sp.I*mult*g*alpha*B-sp.I*mult*g*A*beta)))
