# Exact check (sympy) of the algebra used in CONSTRUCTOR3.md, for 2 modes and quartic/sextic real polynomials with random rational coefficients.
# Conventions: X_F(q)_k = -i dF/d(conj q_k);  {G,F} = -i sum_k ( dG/dq_k dF/dqb_k - dG/dqb_k dF/dq_k ) = dG.X_F ;
# (a) [X_F,X_G] := DX_G.X_F - DX_F.X_G = X_{ {G,F} } ;   (b) {H_0,F}+P = Z for F_{n,m} = i P_{n,m}/Omega_{n,m}, Omega = sum E_n - sum E_m ;
# (c) Z is a real function of |q_k|^2.
import sympy as sp, random, itertools
random.seed(7)
q=sp.symbols('q1 q2'); b=sp.symbols('b1 b2')     # b_k stands for conj(q_k)
I=sp.I
def mono(n,m):
    r=sp.Integer(1)
    for k in n: r*=q[k]
    for k in m: r*=b[k]
    return r
def randpoly(r):
    F=0; idx=list(itertools.combinations_with_replacement(range(2),r)); C={}
    for i,n in enumerate(idx):
        for j,m in enumerate(idx):
            if j<i: C[(n,m)]=sp.conjugate(C[(m,n)])
            elif i==j: C[(n,m)]=sp.Rational(random.randint(-9,9),7)
            else: C[(n,m)]=sp.Rational(random.randint(-9,9),7)+I*sp.Rational(random.randint(-9,9),5)
            F+=C[(n,m)]*mono(n,m)
    return sp.expand(F),C
def conjp(F): # complex conjugate as polynomial in q,b
    F=sp.expand(F); res=0
    P=sp.Poly(F,*q,*b)
    for (a1,a2,c1,c2),co in P.terms(): res+=sp.conjugate(co)*b[0]**a1*b[1]**a2*q[0]**c1*q[1]**c2
    return sp.expand(res)
def X(F): return [sp.expand(-I*sp.diff(F,b[k])) for k in range(2)]
def pb(G,F): return sp.expand(-I*sum(sp.diff(G,q[k])*sp.diff(F,b[k])-sp.diff(G,b[k])*sp.diff(F,q[k]) for k in range(2)))
def D(K,V): # derivative of polynomial K(q,b) along the real vector field V: qdot=V, bdot=conj(V)
    return sp.expand(sum(sp.diff(K,q[k])*V[k]+sp.diff(K,b[k])*conjp(V[k]) for k in range(2)))
F,_=randpoly(2); G,_=randpoly(3)
print('F, G real:',sp.expand(conjp(F)-F)==0,sp.expand(conjp(G)-G)==0)
XF,XG=X(F),X(G)
print('dG.X_F = {G,F}:',sp.expand(D(G,XF)-pb(G,F))==0)
lhs=[sp.expand(D(XG[k],XF)-D(XF[k],XG)) for k in range(2)]; rhs=X(pb(G,F))
print('[X_F,X_G] = X_{{G,F}}:',all(sp.expand(l-r)==0 for l,r in zip(lhs,rhs)))
print('{G,F} real:',sp.expand(conjp(pb(G,F))-pb(G,F))==0)
E=[sp.Rational(3,7),sp.sqrt(2)]
H0=sum(E[k]*q[k]*b[k] for k in range(2))
P,C=randpoly(2); FF=0; Z=0
for (n,m),c in C.items():
    Om=sum(E[k] for k in n)-sum(E[k] for k in m)
    if sorted(n)==sorted(m): Z+=c*mono(n,m)
    else: FF+=I*c/Om*mono(n,m)
FF=sp.expand(FF); Z=sp.expand(Z)
print('F real:',sp.simplify(sp.expand(conjp(FF)-FF))==0,'; {H_0,F}+P-Z = 0:',sp.simplify(sp.expand(pb(H0,FF)+P-Z))==0)
print('Z =',Z)
