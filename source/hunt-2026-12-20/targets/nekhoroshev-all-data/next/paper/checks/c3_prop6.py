# Proposition 6: constants in exact fractions, identities and the bounds along numerical solutions.
from fractions import Fraction as F
import numpy as np
from math import e
# ---------- constants, exact upper bounds; eta^2 <= 1/40000 at J=5, eta<=1/(40J) in general ----------
E=F(27182818285,10**10)     # > e
worst=[]
for J in list(range(5,400))+[10**3,10**4,10**6]:
    eta=F(1,40*J); e2=eta**2
    p1max=6*J+2*e2
    assert (36*p1max+6)*(1+e2)<=218*J                              # (2.7)
    assert 12*(1+e2)<=F(1201,100)                                  # ||K||,||V||
    assert F(1201,100)**2<=F(14425,100)
    assert 12*218==2616
    assert 6*p1max<=F(3601,100)*J                                  # ||E|| <= 36.01 J eta^2
    assert 2*F(3601,100)*F(14425,100)+2*F(1201,100)*2616<=73300    # d/dt ||Kz||^2
    assert F(73300,80)<=917
    assert 2*(1+e2)<=F(201,100)
    assert 144*F(201,100)<=290 and 290<=58*J
    assert 144*(1+e2)**2<=145
    q=F(1201,100)/80*E
    assert q<=F(4081,10000)
    qq=F(4081,10000)
    assert 145*J*qq**(2*min(J,60))/(1-qq)**2<=F(3,10) if J<=60 else True
    assert 2*F(3601,100)*F(1201,100)+2616<=3481                    # ||N||
    tot=72-F(1834+58+6962,1600)-F(3,10)
    assert tot>=64
    worst.append(tot)
print('constants of Proposition 6: ok; lower bound for X''/eta^2 is',float(min(worst)))
print('32*(1/80)^2 = ',F(32,6400),' -> J^2 eta^2/200')
print('value 145*2.855*5*0.1666^5 =',145*2.855*5*0.1666**5)

# ---------- numerical solution ----------
def setup(J,nu):
    n=J+1
    def unpack(y): return y[:n],y[n:n+J],y[n+J:n+2*J],y[n+2*J:]
    def rhs(y):
        z,B,C,D=unpack(y)
        I=np.abs(y)**2
        p1=nu*I.sum(); p2=nu*(I**2).sum()
        om=6*p1-4-6*p1*I+4*I**2   # common phase removed (gauge)
        G=B*C*np.conj(D)**2
        F_=om*y
        F_[1:n]+=6*G*z[:-1]
        F_[:n-1]+=6*np.conj(G)*z[1:]
        w=z[1:]*np.conj(z[:-1])
        F_[n:n+J]+=6*w*D**2*np.conj(C)
        F_[n+J:n+2*J]+=6*w*D**2*np.conj(B)
        F_[n+2*J:]+=12*np.conj(w)*B*C*np.conj(D)
        return -1j*F_
    return unpack,rhs
def rk4(rhs,y,h):
    k1=rhs(y);k2=rhs(y+h/2*k1);k3=rhs(y+h/2*k2);k4=rhs(y+h*k3)
    return y+h/6*(k1+2*k2+2*k3+k4)
def ops(y,J,nu):
    n=J+1; z=y[:n];B=y[n:n+J];C=y[n+J:n+2*J];D=y[n+2*J:]
    G=B*C*np.conj(D)**2
    S=np.diag(np.conj(G),1); Ss=S.conj().T
    p1=nu*(np.abs(y)**2).sum(); I=np.abs(z)**2
    Em=np.diag(4*I**2-6*p1*I)
    X=np.diag(np.arange(n)).astype(complex)
    return z,G,S,Ss,6*(S+Ss),6j*(S-Ss),Em,X,p1
for nu in (1,2):
  for J in (5,8,12,20,40):
    eta=1/(40*J); ts=J/80
    unpack,rhs=setup(J,nu)
    y=np.concatenate([np.array([eta]+[0]*J),np.ones(3*J)]).astype(complex)
    # remove the common phase 6p1^2: harmless for the quantities below, but step size must resolve om differences
    Omax=6*nu*(3*J+eta**2)+24
    N=int(max(4000,ts*Omax*40)); h=ts/N
    minX2=1e9; maxdG=0; idn=0; mnG=1e9; mxG=0; cons=0; bad=0
    every=max(1,N//40)
    for k in range(N+1):
        if k%every==0:
            z,G,S,Ss,K,V,Em,X,p1=ops(y,J,nu)
            ddt=1e-5
            yp=rk4(rhs,y,ddt); ym=rk4(rhs,y,-ddt)
            Gd=(ops(yp,J,nu)[1]-ops(ym,J,nu)[1])/(2*ddt)
            maxdG=max(maxdG,np.abs(Gd).max()/(218*J*eta**2)); mnG=min(mnG,np.abs(G).min()); mxG=max(mxG,np.abs(G).max())
            c=lambda A,B_: A@B_-B_@A
            Sd=np.diag(np.conj(Gd),1); Vd=6j*(Sd-Sd.conj().T)
            assert np.allclose(1j*c(K,X),V); 
            dg=np.concatenate([[0],np.abs(G)**2,[0]])
            assert np.allclose(1j*c(K,V),72*np.diag(dg[1:]-dg[:-1]),atol=1e-10)
            assert np.allclose(V@V+K@K,72*np.diag(dg[1:]+dg[:-1]))
            Nn=1j*c(Em,V)+Vd
            W=2*V@V+X@(1j*c(K,V))+(1j*c(K,V))@X+X@Nn+Nn@X
            X2=np.vdot(z,W@z).real/eta**2
            minX2=min(minX2,X2)
            # identity (2.11): second derivative of <z,X^2 z> from first derivative formula
            def X1(yy):
                z_,G_,S_,Ss_,K_,V_,E_,X_,p_=ops(yy,J,nu); return np.vdot(z_,(X_@V_+V_@X_)@z_).real/eta**2
            fd=(X1(yp)-X1(ym))/(2*ddt); idn=max(idn,abs(fd-X2)/72)
            T=np.array([ (np.abs(z[r:])**2).sum() for r in range(1,J+1)])
            _,B,C,D=unpack(y)
            cons=max(cons,np.abs(np.abs(B)**2-(1-T)).max(),np.abs(np.abs(C)**2-(1-T)).max(),np.abs(np.abs(D)**2-(1+2*T)).max(),abs((np.abs(z)**2).sum()-eta**2))
        if k<N: y=rk4(rhs,y,h)
    z=y[:J+1]; m=(np.arange(J+1)*np.abs(z)**2).sum()/eta**2; m2=(np.arange(J+1)**2*np.abs(z)**2).sum()/eta**2
    print(f'nu={nu} J={J:3d} steps={N} min X2/eta^2={minX2:7.3f} (>=64)  |Gdot|/bound={maxdG:.3f}  |Gamma| in [{mnG:.8f},{mxG:.8f}]  identity err={idn:.1e}  conservation err={cons:.1e}  sum j|z|^2/eta^2={m:.3f} (>= {J/200:.3f})  X/eta^2={m2:.3f} (>= {J*J/200:.3f})')
