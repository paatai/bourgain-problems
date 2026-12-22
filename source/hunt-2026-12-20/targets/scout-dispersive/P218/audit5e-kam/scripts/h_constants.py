"""Place 1 and Section 0: size of kap_2 and of L_0 when the constants of Theorem 3(iv) of the eigenvalue paper are kept.
Its proof (Proposition 'linear') gives, for M eigenvalues, a finite L_0-regular set with n points, 0<nu<=1/2 and |c|>=1:
   P(|c.E|<=eta for some M-tuple) <= 2 exp(C' M^{d+1} log(M+1)) (n^b eta)^s,  1/s = 4+9nu, b = 2M+5+4nu(M+5),  L_0(M,d) <= C' M^{d+1}.
The constant C' is not computed in the paper. Here C' = 1 and C' = 10 as examples, and C' = 0 (constant ignored).
(G2) for all integer c in Z^M, |c|_1 <= M = 2J, with failure probability <= R_m^{-1} for every m >= 1 needs
   kap_2 >= d b (1+log 3/log R_1) + (1/s)(1 + (log #c + log 2 + C' M^{d+1} log(M+1))/log R_1).
Then the comparison of the text R_{m+1}^C <= rho_{m-1}^{-1/1000} (index 0 = 1) with C = 10 kap_2 gives a lower bound for L_0 (R_1 = 2L, R_2 = 4L)."""
from math import lgamma,log,exp,ceil
def logN(j,k):
    lb=lambda n,i: lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1)
    t=[i*log(2)+lb(j,i)+lb(k,i) for i in range(min(j,k)+1)]; m=max(t); return m+log(sum(exp(x-m) for x in t))
def J(beta):
    N=1
    while (5/4)**N<2**(1+beta): N+=1
    v=max(2,4/(1-2**-beta)); return ceil((600*v+302)/0.79)
nu=1/90; sinv=4+9*nu
print("beta d  J      M=2J   log10(#c)   log(#c)   M^{d+1}log(M+1) | C'    kap_2      log2(L_0)")
for beta in (0.25,0.5,0.75,0.9):
    for d in (1,2,3):
        j=J(beta); M=2*j; lc=logN(M,M); big=M**(d+1)*log(M+1); b=2*M+5+4*nu*(M+5)
        for Cp in (0,1,10):
            def kap2(l2): lr=(l2+1)*log(2); return d*b*(1+log(3)/lr)+sinv*(1+(lc+log(2)+Cp*big)/lr)
            ok=lambda l2: log(10*kap2(l2)*(l2+2)*log(2)*3e5)<=beta*(l2+1)*log(2)
            lo,hi=1.,5000.
            while hi-lo>1e-3:
                mid=(lo+hi)/2
                if ok(mid): hi=mid
                else: lo=mid
            print("%.2f %d %7d %7d %8.0f %10.3g %12.3g       | %3d %10.3g %8.1f"%(beta,d,j,M,lc/log(10),lc,big,Cp,kap2(hi),hi))
