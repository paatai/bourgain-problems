"""Exact (symbolic) checks of the identities in Sections 2, 5 and 6 of CONSTRUCTOR.md for a GENERAL metric e^{2 psi}|dz|^2.
AI-generated (Grok Build).

A. Lemma 7.  phi, psi are general 4-jets at the point 0 with phi_xx+phi_yy = -E e^{2psi} phi (and its first and second derivatives).
   Claim:  Delta_g log Lam = 2|B|^2 (Lam-|grad phi|^2)/Lam^2 - (E-2K)|grad phi|^2/Lam,   Lam = |grad phi|_g^2 + E phi^2/2,
   |B|^2 = |Hess phi|^2 - E^2 phi^2/2, K = -e^{-2psi} Delta psi.
B. (2.2)-(2.4): w = u/p, g = w_x - i w_y, A = -dbar log p :  Delta w + 2 grad log p . grad w = 0 and dbar g = A g + conj(A) conj(g).
C. (5.2), (5.3) as identities between complex numbers: from g'/g = W tau + s', W'/W = -Y' W tau, g tau = i|g|.
D. Lemma 12: dbar f = (dbar log p) conj f  for f = p w + (i/p) w~.
E. Conformal change: |k_g| ds_g = |k_0 - d_n psi| dl, sign checked on the nodal line of a jet.
"""
import sympy as sp
x, y, E = sp.symbols('x y E', real=True)
def jet(name, order):
    s = 0; v = {}
    for i in range(order+1):
        for j in range(order+1-i):
            v[(i, j)] = sp.Symbol(f'{name}{i}{j}', real=True); s += v[(i, j)]*x**i*y**j/sp.factorial(i)/sp.factorial(j)
    return s, v
at0 = lambda e: e.subs({x: 0, y: 0})

# ---- A
psi, pv = jet('a', 3); psi = psi.subs(pv[(0, 0)], 0)            # psi(0)=0 by scaling of the coordinates
phi, fv = jet('f', 4)
eq = sp.diff(phi, x, 2) + sp.diff(phi, y, 2) + E*sp.exp(2*psi)*phi
sol = {}
for (i, j) in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)):
    r = at0(sp.diff(eq, x, i, y, j) if (i, j) != (0, 0) else eq); r = r.subs(sol); s = fv[(i, j+2)]; sol[s] = sp.expand(sp.solve(sp.expand(r), s)[0])
e2 = sp.exp(-2*psi)
Lam = e2*(sp.diff(phi, x)**2 + sp.diff(phi, y)**2) + E*phi**2/2
lhs = e2*(sp.diff(sp.log(Lam), x, 2) + sp.diff(sp.log(Lam), y, 2))
# covariant Hessian in the conformal metric
px, py = sp.diff(psi, x), sp.diff(psi, y); fx, fy = sp.diff(phi, x), sp.diff(phi, y)
Hxx = sp.diff(phi, x, 2) - (px*fx - py*fy); Hyy = sp.diff(phi, y, 2) - (py*fy - px*fx); Hxy = sp.diff(phi, x, y) - (py*fx + px*fy)
H2 = e2**2*(Hxx**2 + 2*Hxy**2 + Hyy**2); B2 = H2 - E**2*phi**2/2; G2 = e2*(fx**2 + fy**2); K = -e2*(sp.diff(psi, x, 2) + sp.diff(psi, y, 2))
rhs = 2*B2*(Lam - G2)/Lam**2 - (E - 2*K)*G2/Lam
d = sp.together(sp.expand(at0(lhs)).subs(sol).subs(sol) - at0(rhs).subs(sol).subs(sol))
print("A. Lemma 7, difference of the two sides (general jet, general metric):", sp.simplify(sp.expand(sp.numer(d))))
tr = sp.simplify((at0(Hxx + Hyy) + E*at0(phi)).subs(sol)); print("   trace of the Hessian + E phi =", tr)

# ---- B
p, pp = jet('p', 3); w, ww = jet('w', 3); V = -(sp.diff(p, x, 2) + sp.diff(p, y, 2))/p; u = p*w
L = lambda f: sp.diff(f, x, 2) + sp.diff(f, y, 2)
e1 = sp.simplify(at0(L(u) + V*u - p*(L(w) + 2*(sp.diff(sp.log(p), x)*sp.diff(w, x) + sp.diff(sp.log(p), y)*sp.diff(w, y)))))
g = sp.diff(w, x) - sp.I*sp.diff(w, y); db = lambda f: (sp.diff(f, x) + sp.I*sp.diff(f, y))/2; dz = lambda f: (sp.diff(f, x) - sp.I*sp.diff(f, y))/2
A = -db(sp.log(p)); gb = sp.diff(w, x) + sp.I*sp.diff(w, y); Ab = -dz(sp.log(p))
wyy = -sp.diff(w, x, 2) - 2*(sp.diff(sp.log(p), x)*sp.diff(w, x) + sp.diff(sp.log(p), y)*sp.diff(w, y))
e2_ = sp.simplify(at0(sp.diff(w, x, 2) + sp.diff(w, y, 2))/2 - at0(db(g)))
e3 = sp.simplify((at0(db(g) - A*g - Ab*gb)).subs(ww[(0, 2)], sp.solve(at0(L(w) + 2*(sp.diff(sp.log(p), x)*sp.diff(w, x) + sp.diff(sp.log(p), y)*sp.diff(w, y))), ww[(0, 2)])[0]))
print("B. Delta(pw)+Vpw - p(Delta w+2 grad log p.grad w) =", e1, ";  dbar g - Delta w/2 =", e2_, ";  dbar g - A g - conj(A g) =", e3)

# ---- C
gr, gi, Wr, Wi, Yr, Yi, sr, si = sp.symbols('g_r g_i W_r W_i Y_r Y_i s_r s_i', real=True)
g_ = gr + sp.I*gi; W_ = Wr + sp.I*Wi; Yp = Yr + sp.I*Yi; sd = sr + sp.I*si; ag = sp.sqrt(gr**2 + gi**2); tau = sp.I*ag/g_
P = g_/W_; dargF = sp.im(sp.expand_complex(W_*tau)); r1 = sp.simplify(dargF - ag*sp.re(sp.expand_complex(1/P)))
Pdot = W_*tau + sd + Yp*W_*tau
r2 = sp.simplify(sp.im(sp.expand_complex(Pdot)) - (ag*(1 + Yr)*sp.re(sp.expand_complex(1/P)) - ag*Yi*sp.im(sp.expand_complex(1/P)) + si))
print("C. (5.2):", r1, "  (5.3):", r2)

# ---- D
wt = sp.Function('t')(x, y); W1 = sp.Function('w')(x, y); P1 = sp.Function('p')(x, y)
f = P1*W1 + sp.I/P1*wt; fb = P1*W1 - sp.I/P1*wt
r = db(f) - db(sp.log(P1))*fb; r = r.subs({sp.diff(wt, x): -P1**2*sp.diff(W1, y), sp.diff(wt, y): P1**2*sp.diff(W1, x)})
print("D. dbar f - (dbar log p) conj f =", sp.simplify(sp.expand(r)))

# ---- E
nu = sp.symbols('nu'); fy0 = fv[(0, 1)]                          # nodal line through 0 with tangent e_x: phi=0, phi_x=0 at 0
S0 = {fv[(0, 0)]: 0, fv[(1, 0)]: 0}
k0 = (-(sp.diff(phi, x, 2)/sp.diff(phi, y)))                      # curvature of the graph y(x), normal e_y
kg = -(at0(Hxx)/at0(fy))                                          # -Hess(T,T)/<grad phi, n>, metric = Euclidean at 0 (psi(0)=0)
print("E. k_g - (k_0 - d_n psi) at a nodal point, n = e_y:", sp.simplify((kg - (at0(k0) - at0(py))).subs(S0)))
