# Audit script 5.  Floating point.  The setting of the numerical FIKS papers: EQUAL phases theta1=theta2.
# Flach-Ivanchenko-Khomeriki (EPL 98 (2012) 66002): eps_j = lam_F cos(beta+2 pi alpha j), Hubbard U, bosons; in the units of
# Bourgain-Kachkovskiy lam = lam_F/2, u = U.  Their reference value lam_F=2.5 is lam=1.25, so 4+4 lam = 9.
# Start: symmetrized pair on adjacent sites (j0,j0+1), several j0; printed: second moment of the centre of mass at T for the
# fastest j0 and the median, and the energy <H> of that start.  Compare u=4.5 (their metallic case), u=2 (their insulating case),
# and u > 4+4 lam.  This is the regime about which the theorem of CONSTRUCTOR-2-ac.md says nothing.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, sys
from scipy.special import jv
w=(np.sqrt(5)-1)/2

def evolve(lam,u,th1,th2,start,L,W,T):
    n=np.arange(-L,L+1); r=np.arange(-W,W+1); N,Rr=np.meshgrid(n,r,indexing='ij'); M=N-Rr
    V=lam*(2*np.cos(2*np.pi*(N*w+th1))+2*np.cos(2*np.pi*(M*w+th2)))+u*(Rr==0)
    e0,e1=-4-4*lam,max(4+4*lam,u+4+4*lam); c,h=(e0+e1)/2,(e1-e0)/2*1.01
    def Hs(x):
        y=(V-c)*x
        y[:-1,:-1]+=x[1:,1:]; y[1:,1:]+=x[:-1,:-1]; y[:,1:]+=x[:,:-1]; y[:,:-1]+=x[:,1:]
        return y/h
    K=int(h*T+12*(h*T)**(1/3)+12); cf=jv(np.arange(K+1),h*T)*np.where(np.arange(K+1)==0,1,2)*(-1j)**(np.arange(K+1)%4)
    psi=np.zeros(N.shape)
    for (a,b,x) in start: psi[a+L,a-b+W]=x
    t0=psi; t1=Hs(psi); re=cf[0].real*t0+cf[1].real*t1; im=cf[0].imag*t0+cf[1].imag*t1
    for j in range(2,K+1):          # real recursion
        t2=2*Hs(t1)-t0
        if j%2==0: re+=cf[j].real*t2
        else: im+=cf[j].imag*t2
        t0,t1=t1,t2
    p=re**2+im**2; s0=sum((a+b)/2*x*x for a,b,x in start)
    return (p*((N+M)/2.-s0)**2).sum(),(p*Rr**2).sum(),p.sum(),p[abs(N)>L-15].sum()+p[:,[0,-1]].sum()

if __name__=="__main__":
    th=0.1234; q2=1/np.sqrt(2)
    print('equal phases, golden mean, theta1=theta2=%g; start (|j,j+1>+|j+1,j>)/sqrt2, j=0..11'%th)
    for (lam,u,L,Ts) in ((1.25,2.0,300,(150.,300.)),(1.25,4.5,300,(150.,300.)),(1.25,12.0,300,(150.,300.)),(1.1,15.0,300,(150.,300.)),(1.25,0.0,300,(150.,300.))):
        res={T:[] for T in Ts}
        for j in range(12):
            for T in Ts:
                # the lattice is recentred at j: phases shifted by j w
                m2,r2,nrm,edge=evolve(lam,u,th+j*w,th+j*w,((0,1,q2),(1,0,q2)),L,24,T); res[T].append((m2,r2,edge,abs(nrm-1)))
        A=np.array(res[Ts[0]]); B=np.array(res[Ts[1]]); j=B[:,0].argmax()
        print('lam=%.2f (4+4lam=%.1f) u=%4.1f: fastest j=%d: M2(%g)=%.2f M2(%g)=%.2f exponent %.2f <r^2>=%.1f | median M2(%g)=%.2f | max edge %.0e, norm err %.0e'
              %(lam,4+4*lam,u,j,Ts[0],A[j,0],Ts[1],B[j,0],np.log2(B[j,0]/A[j,0])/np.log2(Ts[1]/Ts[0]),B[j,1],Ts[1],np.median(B[:,0]),max(A[:,2].max(),B[:,2].max()),max(A[:,3].max(),B[:,3].max())),flush=True)
