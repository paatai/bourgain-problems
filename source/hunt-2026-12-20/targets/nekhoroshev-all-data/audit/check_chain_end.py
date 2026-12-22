#!/usr/bin/env python3
"""
Audit of Theorem 4 (paper, Section 8.4, "End of the proof"): numerical walk through the choice of the constants.

For a grid of (theta, s, B):
  J    = least number with theta * M_J(2^{1/s})^s > 1     (chain xi_j = 1 + r M_{j-1});
  r    > 2^{1/s} with gamma = 1 - 2 r^{-s} > 0, G = theta M_J(r)^s - 1 > (B+2) gamma, alpha_j = 1/r < 1/2;
  then, in the logarithmic variables L = log(1/eps), all the inequalities of the paper for rho, eta, k, T, for several q and L.
Also the inequality M_J^2 >= 1 + 2J/(r(1+r)) of the paper is compared with the true M_J.
"""
import math

def MJ(r,J):
    M=1.0
    for _ in range(J): M+=1/(r*(1+r*M))
    return M

def least_J(th,s,cap=4*10**6):
    r=2**(1/s); M=1.0; J=0; goal=th**(-1/s)
    while M<=goal:
        J+=1; M+=1/(r*(1+r*M))
        if J>cap: return None
    return J

bad=0; n=0
print(" theta    s      B |      J       r/2^(1/s)-1   gamma      G        1/r   exponent of 1/eps in the time")
for s in (1,.75,.5,.4,.3,.25):
    for th in (.99,.9,.7,.5,.3,.1):
        J=least_J(th,s)
        if J is None: print("%5.2f %5.2f        | J > 4e6"%(th,s)); continue
        for B in (1,10,1000):
            r0=2**(1/s); d=.5
            while True:                                  # r decreases to 2^{1/s}
                r=r0*(1+d); ga=1-2*r**(-s); G=th*MJ(r,J)**s-1
                if ga>0 and G>(B+2)*ga*1.0001: break
                d*=.7
                if d<1e-13: raise SystemExit("no r found: th=%g s=%g B=%g"%(th,s,B))
            M=MJ(r,J); L0=1/r; kap=4*J+4
            assert M*M>=1+2*J/(r*(1+r))-1e-9 and L0<.5
            C=4+4*L0**s/ga
            if B==1 or (s==1 and B==10): print("%5.2f %5.2f %6g | %8d   %.3e   %.3e  %.3e  %.4f   %.4g"%(th,s,B,J,d,ga,G,L0,C))
            for a in (.1,1,5):
                for q in (1,60,10**6,10**12):
                    for L in (50,1e3,1e6,1e12):          # eps = e^{-L}
                        n+=1
                        k=max(1,math.ceil((L/(a*ga))**(1/s)/q)); K=k*q; x=a*K**s         # least k with a K^s gamma >= L
                        if k<10**6:                                                    # correct rounding (k large: tolerance)
                            while k>1 and a*((k-1)*q)**s*ga>=L: k-=1
                            while a*(k*q)**s*ga<L: k+=1
                        K=k*q; x=a*K**s
                        C1=a*q**s*ga; tol=1e-9*(1+x+L)
                        lE=x*L0**s; lw=x; lrho=-L-math.log(kap)-lE; leta=-L-math.log(kap)-lw
                        ok=(L-tol<=x*ga<=L+C1+tol and lrho<=-L+tol and leta-lrho<=-L+tol and 3*lrho-leta<=C1-L+tol
                            and leta-2*lrho<=math.log(kap)+tol
                            and x*G>=(G/ga)*L-tol*(1+G/ga)                                 # growth factor
                            and -L+x*G>=(B+1)*L-tol*(1+G/ga)                               # norm >= (c1/kappa) eps^{-B-1}
                            and 4*lE<=(4*L0**s/ga)*(L+C1)+tol*(1+4*L0**s/ga))              # time
                        if not ok: bad+=1; print("   VIOLATION",th,s,B,a,q,L)
print("parameter sets checked: %d, violations: %d"%(n,bad))
