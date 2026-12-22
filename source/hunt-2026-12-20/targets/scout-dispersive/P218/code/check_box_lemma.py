# Exact (symbolic) check of the coefficient extraction in the box lemma (Step 3 of Lemma 3), d = 1, 2, 3, l = 1..3.
# Recursion: psi(x+e1) = (e - V_x/eps) psi(x) - psi(x-e1) - sum_{i>=2,+-} psi(x +- e_i),  e = E/eps.
# With v1 = -V_z/eps, v2 = -V_{z+e1}/eps and all other V = 0 in the cone:
#   coefficient of v1 in psi(z+l e1) is q_l(e) u, coefficient of v1 v2 is q_{l-1}(e) u,  u = psi(z),
# where q_l(e) = <delta_0, U_{l-1}(e - Delta_perp) delta_0>, U_0 = 1, U_1 = X, U_l = X U_{l-1} - U_{l-2}; q_l is monic of degree l-1.
import sympy as sp, itertools
e,v1,v2=sp.symbols('e v1 v2')
def run(d,lmax):
    D=d-1; zero=(0,)*D
    def nb(w):
        for i in range(D):
            for s in (1,-1):
                yield tuple(w[k]+(s if k==i else 0) for k in range(D))
    sites=[w for w in itertools.product(range(-lmax,lmax+1),repeat=D) if sum(map(abs,w))<=lmax]
    sym=lambda pre,w: sp.Symbol(pre+'_'+'_'.join(str(c).replace('-','m') for c in w)) if D else sp.Symbol(pre)
    prev={w:sym('a',w) for w in sites}; cur={w:sym('b',w) for w in sites}
    u=cur[zero]
    # q_l by the same recursion with source
    def q(l):
        Y0={}; Y1={zero:sp.Integer(1)}
        if l==0: return sp.Integer(0)
        for i in range(1,l):
            keys=set(Y1)|set(n for w in Y1 for n in nb(w))|set(Y0)
            Y2={w:sp.expand(e*Y1.get(w,0)-sum(Y1.get(n,0) for n in nb(w))-Y0.get(w,0)) for w in keys}
            Y0,Y1=Y1,Y2
        return sp.expand(Y1.get(zero,0))
    layers=[cur]
    for i in range(lmax):
        W={zero:v1} if i==0 else ({zero:v2} if i==1 else {})
        new={}
        for w in sites:
            if sum(map(abs,w))<=lmax-1-i:
                new[w]=sp.expand((e+W.get(w,0))*cur[w]-prev[w]-sum(cur[n] for n in nb(w)))
        prev,cur=cur,new
        l=i+1
        P=sp.Poly(sp.expand(new[zero]),v1,v2)
        c1=sp.expand(P.coeff_monomial(v1)-q(l)*u); c12=sp.expand(P.coeff_monomial(v1*v2)-q(l-1)*u)
        S=sp.Poly(sp.expand(new[zero]**2),v1,v2)
        s1=sp.expand(S.coeff_monomial(v1**2)-q(l)**2*u**2); s2=sp.expand(S.coeff_monomial(v1**2*v2)-2*q(l)*q(l-1)*u**2)
        qq=sp.Poly(q(l),e)
        print("d=%d l=%d: q_l=%s, monic of degree %d: %s; differences: %s %s %s %s"%(d,l,qq.as_expr(),qq.degree(),qq.LC()==1 and qq.degree()==l-1,c1,c12,s1,s2))
run(1,4); run(2,3); run(3,3)
