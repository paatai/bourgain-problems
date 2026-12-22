# Audit script 7.  EXACT arithmetic (Fractions / sympy).
# (A) identities (3) and J^*J=2 for random rational D, R;   (B) the commutator form (2) from the original gauge (1);
# (C) formula (16) (and Lemma 3 as the case zeta=zeta', N=N') for solutions of the non-local system (6) with random rational
#     symmetric kernels N, N' of range 2: the solutions are produced by exact recursion, no cocycle and no smallness is used;
# (D) 2x2 algebra: the conjugation by U and K_zeta in Section 6 (sympy).
from fractions import Fraction as Fr
import random
random.seed(5)
rq=lambda: Fr(random.randint(-9,9),random.randint(1,9))
Z=lambda: Fr(0)
# (A)
L=9; D=[rq() for _ in range(L)]; R=[[rq() if i!=j else Fr(0) for j in range(L)] for i in range(L)]
lap=lambda X:[[ (X[i+1][j] if i+1<L else 0)+(X[i-1][j] if i>0 else 0)-(X[i][j+1] if j+1<L else 0)-(X[i][j-1] if j>0 else 0) for j in range(L)] for i in range(L)]
Dm=[[D[i] if i==j else Fr(0) for j in range(L)] for i in range(L)]; C=lap(Dm); ok=True
for i in range(1,L-1):
    for j in range(1,L-1):
        want=(D[i+1]-D[i]) if j==i+1 else (-(D[i]-D[i-1]) if j==i-1 else 0); ok&=(C[i][j]==want)
JsR=[R[n][n+1]-R[n+1][n] for n in range(L-1)]; C=lap(R)
ok&=all(C[n][n]==JsR[n-1]-JsR[n] for n in range(1,L-1))
f=[rq() for _ in range(L-1)]; Jf=[[Fr(0)]*L for _ in range(L)]
for n in range(L-1): Jf[n][n+1]=f[n]; Jf[n+1][n]=-f[n]
ok&=all(Jf[n][n+1]-Jf[n+1][n]==2*f[n] for n in range(L-1)); print('(A) identities (3), J^*J=2:',ok)
# (B)
psi=[[rq() for j in range(L)] for i in range(L)]; A=[[(-1)**j*psi[i][j] for j in range(L)] for i in range(L)]; C=lap(A); ok=True
for i in range(1,L-1):
    for j in range(1,L-1):
        ok&=((-1)**j*(psi[i+1][j]+psi[i-1][j]+psi[i][j+1]+psi[i][j-1])==C[i][j])
print('(B) commutator form (2):',ok)
# (C)
def kernel(n0,n1,rg=2):
    N={}
    for n in range(n0,n1):
        for m in range(n,min(n+rg+1,n1)):
            x=rq()
            while m==n+rg and x==0: x=rq()
            N[(n,m)]=N[(m,n)]=x
    return N
def solution(N,w,zeta,n0,n1,rg=2):
    # D_n=(f_n-f_{n-1})/(w_n-zeta); D_{n+1}-D_n=sum_k N_{n,n+k} f_{n+k}  =>  f_{n+2}
    f={n:rq() for n in range(n0,n0+2*rg)}; g=lambda n:(f[n]-f[n-1])/(w[n]-zeta)
    for n in range(n0+rg,n1-rg):
        if n+rg in f: continue
        s=g(n+1)-g(n)-sum(N[(n,n+k)]*f[n+k] for k in range(-rg,rg)); f[n+rg]=s/N[(n,n+rg)]
    return {n:g(n) for n in f if n-1 in f},f
n0,n1=0,26; w={n:rq()/7 for n in range(n0,n1)}
for (same) in (True,False):
    N=kernel(n0,n1); Np=N if same else kernel(n0,n1); z1=Fr(5,3); z2=z1 if same else Fr(-7,4)
    D1,f1=solution(N,w,z1,n0,n1); D2,f2=solution(Np,w,z2,n0,n1)
    top=max(f1)-3; lo=n0+4
    r1=all(D1[n+1]-D1[n]==sum(N[(n,n+k)]*f1[n+k] for k in range(-2,3)) and D2[n+1]-D2[n]==sum(Np[(n,n+k)]*f2[n+k] for k in range(-2,3)) for n in range(lo,top-1))
    J=lambda n: D1[n]*f2[n]-D2[n]*f1[n]+sum(N[(k,m)]*(f1[m]*f2[k]-f2[m]*f1[k]) for k in range(n,n+2) for m in range(n-2,n) if (k,m) in N)
    r2=all(J(n+1)-J(n)==(z1-z2)*D1[n+1]*D2[n+1]-f1[n]*sum((Np[(n,n+k)]-N[(n,n+k)])*f2[n+k] for k in range(-2,3)) for n in range(lo,top-2))
    print('(C) %s: (6) holds: %s; formula (16) exact: %s; J_n non-zero: %s, number of n: %d'%('zeta=zeta\', N=N\' (Lemma 3)' if same else 'zeta!=zeta\', N!=N\'',r1,r2,J(lo)!=0,top-2-lo))
# (D)
import sympy as sp
b,bp,z,p0,P,e11,e12,e21,e22,x=sp.symbols('b b_+ zeta p_0 P e11 e12 e21 e22 x',positive=True)
# cal A = [[1+x^2 e11, P+x e12],[-zeta+x^4 e21, 1+x^2 e22]], zeta=x^2, x^2 ~ zeta_1;  b_+ - b = p_0-P
M=sp.Matrix([[1+x**2*e11,P+x*e12],[-x**2+x**4*e21,1+x**2*e22]]); U1=sp.Matrix([[1,b+p0-P],[0,1]]); U0i=sp.Matrix([[1,-b],[0,1]])
k=sp.sqrt(x)/p0**sp.Rational(1,4); K=sp.diag(k,1/k); H=(K*U1*M*U0i*K.inv()).applyfunc(sp.expand)
tgt=sp.Matrix([[1,x*sp.sqrt(p0)],[-x*sp.sqrt(p0),1]])
print('(D) Ahat-(I+(zeta p0)^{1/2}[[0,1],[-1,0]]) divided by zeta, limit x->0:',[sp.simplify(sp.limit(sp.expand((H-tgt)[i]/x**2),x,0)) for i in range(4)])
