# Audit script 2 (independent). Floating point.
# (i)   normal form (10), (11) on the complex strip |Im th| <= 0.03: size of the errors against zeta_1 and zeta_1^{1/2};
# (ii)  Bloch waves (12): eigenvalue e^{2 pi i phi} of the transfer operator, decay of Fourier coefficients, phi against rotation number;
# (iii) Lemma 1 for the Bloch wave: H A = E A for the full two-particle matrix A^phi (diagonal equation is the non-trivial one),
#       and the quasi-periodicity A_{n,n+l} = e^{2 pi i n phi} rho_l(th_n);
# (iv)  formulas (16), (17): J_{n+1}-J_n = (zeta-zeta')D_{n+1}D'_{n+1} - ((N'-N)f')_n f_n, and q_0 != 0.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
from a1_lemmas_complex import *

def calA(sol,t):
    """SL(2) cocycle cal A(t) = g(t+om) T(t) g(t)^{-1}, sigma as Fourier series"""
    q,p=sol['q'],sol['p']; T=Tmat(q(t),p(t),wfun(np.asarray(t)+om,sol['s'])-sol['zeta'])
    g0=np.sqrt(1+sol['sig'](t)); g1=np.sqrt(1+sol['sig'](np.asarray(t)+om))
    return T*(g1/g0)[:,None,None]

def addsigma(sol,Ng=40):
    grid=np.arange(Ng)/Ng; sol['sig']=Four(sigma(sol,grid)); return sol

def P0b(u,Ng=40):
    """P_0 (w=0), p_0 and the solution b of b(th+om)-b(th)=p_0-P_0(th)"""
    grid=np.arange(Ng)/Ng; P=Four(np.array([MN(t,u,0.)[1][26,10:43].sum() for t in grid]))
    p0=P.c[0].real; b=Four(np.zeros(Ng,complex)); k=P.k; nz=k!=0
    b.c[nz]=-P.c[nz]/(np.exp(2j*np.pi*k[nz]*om)-1); return P,p0,b

def R(x):
    x=np.asarray(x); c,s=np.cos(2*np.pi*x),np.sin(2*np.pi*x); return np.moveaxis(np.array([[c,-s],[s,c]]),(0,1),(-2,-1))

def Ahat(sol,p0,b,t):
    t=np.asarray(t,complex); z=sol['zeta']; k=(z/p0)**0.25
    A=calA(sol,t); U1=np.zeros((len(t),2,2),complex); U0=U1.copy()
    for U,sg,tt in ((U1,1,t+om),(U0,-1,t)):
        U[:,0,0]=U[:,1,1]=1; U[:,0,1]=sg*b(tt)
    K=np.diag([k,1/k]); Ki=np.diag([1/k,k]); return K@U1@A@U0@Ki

def rotnum(sol,p0,b,n0=40000):
    # tabulated cocycle, evaluated by Fourier series
    ts=(np.arange(n0)*om)%1.0; A=np.real(Ahat(sol,p0,b,ts)); v=np.array([1.,0.]); ang=0.
    for n in range(n0):
        x=A[n]@v; ang+=np.arctan2(v[0]*x[1]-v[1]*x[0],v@x); v=x/np.hypot(*x)
    return ang/(2*np.pi*n0)

def bloch(sol,phi0,KF=28):
    """T(th) y(th) = e^{2 pi i phi} y(th+om): Fourier coefficients of y, eigenvalue nearest to e^{2 pi i phi0}"""
    Ng=128; grid=np.arange(Ng)/Ng
    T=Tmat(sol['q'](grid),sol['p'](grid),wfun(grid+om,sol['s'])-sol['zeta']); Tc=np.fft.fft(T,axis=0)/Ng
    ks=np.arange(-KF,KF+1); L=len(ks); Mx=np.zeros((2*L,2*L),complex)
    for i,k in enumerate(ks):
        for j,m in enumerate(ks):
            Mx[2*i:2*i+2,2*j:2*j+2]=Tc[(k-m)%Ng]*np.exp(-2j*np.pi*k*om)
    ev,V=np.linalg.eig(Mx); j=np.argmin(abs(ev-np.exp(2j*np.pi*phi0))); y=V[:,j].reshape(L,2)
    y=y/np.sqrt((abs(y)**2).sum()); return ev[j],ks,y

if __name__=="__main__":
    u=12.; P,p0,b=P0b(u); print('p_0=%.6f'%p0)
    print('--- (i) normal form; errors on Im th in {0,+-0.03}')
    for z1 in (0.04,0.01,0.0025,0.000625):
        s=z1**2/20.; row=[]
        for zeta in (z1/4,z1):
            sol=addsigma(solve(u,s,zeta)); t=np.concatenate([np.arange(24)/24+1j*y for y in (0.,0.03,-0.03)])
            Ah=Ahat(sol,p0,b,t); th=np.sqrt(zeta*p0)/(2*np.pi); e1=np.linalg.norm(Ah-R(-th),2,axis=(1,2)).max(); dt=abs(np.linalg.det(Ah)-1).max()
            m=int(np.ceil(z1**-0.5)); Pm=np.tile(np.eye(2,dtype=complex),(len(t),1,1))
            for j in range(m): Pm=Ahat(sol,p0,b,t+j*om)@Pm
            em=np.linalg.norm(Pm-R(-m*th),2,axis=(1,2)).max(); r=rotnum(sol,p0,b,20000)
            row.append('zeta=%.6f: |A^-R|/z1=%.3f |A^(m)-R|/sqrt(z1)=%.3f det-1 %.0e, varrho=%.6f (-vartheta=%.6f), m*varrho=%.4f'%(zeta,e1/z1,em/z1**.5,dt,r,-th,m*r))
        print('z1=%g m=%d |w|~%.1e\n    '%(z1,m,4*np.pi*lam*np.pi*s*2)+'\n    '.join(row),flush=True)
    print('--- (ii),(iii) Bloch waves and the two-particle generalized eigenfunction')
    waves=[]
    for (s,zeta) in ((0.,0.01),(0.001,0.01),(0.001,0.0103),(0.002,0.03)):
        sol=addsigma(solve(u,s,zeta)); r=rotnum(sol,p0,b,40000); ev,ks,y=bloch(sol,-r)
        phi=np.angle(ev)/(2*np.pi); a_=np.sqrt((abs(y)**2).sum(1)); mid=len(ks)//2
        dec=' '.join('%.0e'%max(a_[mid+k],a_[mid-k]) for k in (0,2,4,6,8,10,12))
        th=0.2718; B=26; n=np.arange(-B,B+1); dfun=lambda t: np.exp(2j*np.pi*np.outer(t,ks))@y[:,0]; efun=lambda t: np.exp(2j*np.pi*np.outer(t,ks))@y[:,1]
        D=np.exp(2j*np.pi*n*phi)*dfun(th+n*om); f=np.exp(2j*np.pi*n*phi)*efun(th+n*om)
        # R from the full 2D linear system on the box, sites |n|,|m|<=B, |n-m|<=W, n != m
        import scipy.sparse as sp, scipy.sparse.linalg as spl
        W=10; S=[(i,j) for i in n for j in n if i!=j and abs(i-j)<=W]; ix={x:c for c,x in enumerate(S)}
        rr,cc,vv=[],[],[]; rhs=np.zeros(len(S),complex); E=u+zeta
        for c,(i,j) in enumerate(S):
            rr.append(c);cc.append(c);vv.append(E-(a(th+i*om)-a(th+j*om)+wfun(th+j*om,s)))
            for di,dj,h in ((1,0,1),(-1,0,1),(0,1,-1),(0,-1,-1)):
                x=(i+di,j+dj)
                if x in ix: rr.append(c);cc.append(ix[x]);vv.append(-h)
                elif x[0]==x[1] and abs(x[0])<=B: rhs[c]+=h*D[x[0]+B]
        Rv=spl.spsolve(sp.csc_matrix((vv,(rr,cc)),shape=(len(S),len(S)),dtype=complex),rhs)
        A=lambda i,j: D[i+B] if i==j else (Rv[ix[(i,j)]] if (i,j) in ix else 0)
        res=max(abs(A(i+1,j)+A(i-1,j)-A(i,j+1)-A(i,j-1)+(a(th+i*om)-a(th+j*om)+wfun(th+j*om,s)+(u if i==j else 0)-E)*A(i,j)) for i in range(-8,9) for j in range(i-8,i+9))
        off=' '.join('%.0e'%max(abs(A(i,i+l)) for i in range(-6,7)) for l in range(0,8))
        print('s=%g zeta=%g: |ev|-1=%.0e phi=%.6f, -varrho=%.6f | |y^(k)|, |k|=0,2,..,12: %s | |HA-EA|=%.1e | max_n|A_{n,n+l}|, l=0..7: %s'%(s,zeta,abs(ev)-1,phi,-r,dec,res,off),flush=True)
        waves.append((s,zeta,phi,D,f,sol))
    print('--- (iv) J_n for two energies (s=0.001, zeta=0.01 and 0.0103)')
    (s,z1,ph1,D1,f1,so1),(s2,z2,ph2,D2,f2,so2)=waves[1],waves[2]; B=26; th=0.2718
    N1=MN(th,u+z1,s,40)[1][14:67,14:67]; N2=MN(th,u+z2,s,40)[1][14:67,14:67]; Dc,fc=D2.conj(),f2.conj()
    def Jn(n):
        i=n+B; j=D1[i]*fc[i]-Dc[i]*f1[i]
        return j+sum(N1[k,m]*(f1[m]*fc[k]-fc[m]*f1[k]) for k in range(i,min(i+14,2*B+1)) for m in range(max(0,i-14),i))
    J=[Jn(n) for n in range(-11,12)]; err=0
    for c,n in enumerate(range(-11,11)):
        i=n+B; rhs=(z1-z2)*D1[i+1]*Dc[i+1]-((N2-N1)@fc)[i]*f1[i]; err=max(err,abs(J[c+1]-J[c]-rhs))
    print('residual of (16): %.1e, |J_n| in [%.4f,%.4f], |zeta-zeta\'|/|phi-phi\'|=%.4f, (d vartheta/d zeta)^{-1}=%.4f'%(err,min(abs(np.array(J))),max(abs(np.array(J))),abs(z1-z2)/abs(ph1-ph2),4*np.pi*np.sqrt(z1/p0)))
