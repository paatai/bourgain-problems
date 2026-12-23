# Audit script 4 (independent of dyn_check.py). Floating point.
# e^{-itH} delta_(0,0) for H = Delta + lam(2cos2pi(n w+th1)+2cos2pi(m w+th2)) + u delta_{nm}, golden mean, lam=1.5,
# original gauge, sites (n, r=n-m), |r|<=W, |n|<=L (Dirichlet), Chebyshev expansion.
# th2 = th1+1/2+s.  s=0, 0.002: regime of the theorem; s=0.5: equal phases (setting of the FIKS numerics); u=0: free case.
# Printed: second moment <(n+m)^2>/4 at times t, local exponents, and Theorem 3(b):
# time average over [T/2,T] of the mass in |n|+|m| >= c T, c=0.1.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, sys
from scipy.special import jv
lam=1.5; w=(np.sqrt(5)-1)/2

def run(u,s,th,L,W,dt,nt):
    n=np.arange(-L,L+1); r=np.arange(-W,W+1); N,Rr=np.meshgrid(n,r,indexing='ij'); M=N-Rr
    V=lam*(2*np.cos(2*np.pi*(N*w+th))+2*np.cos(2*np.pi*(M*w+th+0.5+s)))+u*(Rr==0)
    e0,e1=min(-4-4*lam,-4-4*lam+u),max(4+4*lam,4+4*lam+(u if u>0 else 0)); e1=max(e1,u+1.5); c,h=(e0+e1)/2,(e1-e0)/2*1.01
    def Hs(x):
        y=(V-c)*x
        y[:-1,:-1]+=x[1:,1:]; y[1:,1:]+=x[:-1,:-1]     # n -> n+-1 : r -> r+-1
        y[:,1:]+=x[:,:-1]; y[:,:-1]+=x[:,1:]           # m -> m-+1 : r -> r+-1
        return y/h
    K=int(h*dt+12*(h*dt)**(1/3)+12); cf=jv(np.arange(K+1),h*dt)*np.where(np.arange(K+1)==0,1,2)*(-1j)**(np.arange(K+1)%4)
    psi=np.zeros(N.shape,complex); psi[L,W]=1.; X2=((N+M)/2.)**2; far=abs(N)+abs(M); rec=[]
    for k in range(1,nt+1):
        t0=psi; t1=Hs(psi); out=cf[0]*t0+cf[1]*t1
        for j in range(2,K+1):
            t2=2*Hs(t1)-t0; out=out+cf[j]*t2; t0,t1=t1,t2
        psi=out; p=abs(psi)**2
        rec.append((k*dt,p.sum(),(p*X2).sum(),(p*Rr**2).sum(),p,))
        rec[-1]=rec[-1][:4]+(np.array([p[far>=cc].sum() for cc in CUTS]),p[abs(N)>L-20].sum()+p[:,[0,-1]].sum())
    return rec
if __name__=="__main__":
    dt,nt=25.,int(sys.argv[1]) if len(sys.argv)>1 else 40; T=dt*nt; CUTS=[0.05*T,0.1*T,0.2*T,0.4*T]
    th=0.1234
    print('lam=%g golden mean theta1=%g T=%g; columns: time: second moment of the centre of mass (local exponent)'%(lam,th,T))
    for (u,s,L) in ((12.,0.,520),(12.,0.002,520),(12.,0.005,520),(-12.,0.002,520),(10.2,0.002,520),(12.,0.02,400),(12.,0.05,250),(12.,0.5,250),(4.0,0.0,520),(0.,0.,250)):
        rec=run(u,s,th,L,26,dt,nt); ks=[nt//8-1,nt//4-1,nt//2-1,nt-1]
        mom=[rec[k][2] for k in ks]; ex=[np.log(mom[i+1]/mom[i])/np.log(rec[ks[i+1]][0]/rec[ks[i]][0]) for i in range(3)]
        avg=np.mean([rec[k][4] for k in range(nt//2,nt)],axis=0)
        print('u=%5g s=%5g: '%(u,s)+' '.join('t=%g: %.3f'%(rec[k][0],rec[k][2]) for k in ks)+' | exponents '+' '.join('%.2f'%x for x in ex)
              +' | <r^2>(T)=%.2f | mean mass in |n|+|m|>=cT over [T/2,T], c=.05,.1,.2,.4: %s | norm-1 %.0e, edge %.0e'%(rec[-1][3],' '.join('%.3f'%x for x in avg),rec[-1][1]-1,max(x[5] for x in rec)),flush=True)
