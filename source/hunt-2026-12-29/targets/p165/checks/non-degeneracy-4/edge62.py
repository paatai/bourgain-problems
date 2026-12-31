# the edge part of s (|k| in [Lam-1/2,Lam+1]) for the smooth P^flat, with s'
import numpy as np, scipy.fft as sf, sys, time
exec(open('nls62.py').read().split("systems=[]")[0])
systems=[]
for Lam in Lams:
    S=Sys(); S.Lam=Lam; S.g=Grid(Lam+1); kk=S.g.k; S.P=flat(np.abs(kk),Lam); fl=flat(np.abs(k),Lam)
    S.s=0.25*np.sum((1-fl)**2*var); S.off=G.K-S.g.K; S.a=u[S.off:S.off+2*S.g.K+1].copy()
    S.rhs=(lambda S: (lambda a: S.P*(S.g.spec(heatf(S.g.phys(S.P*a),S.s))-V0*S.P*a)))(S); S.k=kk; systems.append(S)
full=Sys(); full.a=u.copy(); full.k=k; full.rhs=lambda a: G.spec(f(G.phys(a)))-V0*a
allsys=[full]+systems; dt=0.8/theta**2; n=int(np.ceil(T/dt)); dt=T/n
for S in allsys: S.E=np.exp(-1j*(S.k**2+V0)*dt/2)
def step(S):
    a=S.a;E=S.E;r=S.rhs
    k1=-1j*r(a); a2=E*(a+dt/2*k1); k2=-1j*r(a2); a3=E*a+dt/2*k2; k3=-1j*r(a3); a4=E*E*a+dt*E*k3; k4=-1j*r(a4)
    S.a=E*E*a+dt/6*(E*E*k1+2*E*(k2+k3)+k4)
acc={S.Lam:[] for S in systems}
for i in range(1,n+1):
    for S in allsys: step(S)
    if i>=n//2 and i%(n//16)==0:
        for S in systems:
            d=S.P*(full.a[S.off:S.off+2*S.g.K+1]-S.a); q=np.abs(S.k)
            acc[S.Lam].append([np.sum(np.abs(d[(q>=S.Lam-.5)])**2),np.sum(np.abs(d[(q>=S.Lam/2)&(q<S.Lam-.5)])**2),np.sum(np.abs(d[q<S.Lam/2])**2)])
R=np.sqrt(np.array([np.mean(acc[l],axis=0) for l in Lams])); x=np.log(Lams)
for l,r in zip(Lams,R): print('  Lam %3d  rms s: edge %.3e   rest of top half %.3e   lower half %.3e'%(l,*r))
print('  slopes (edge, top, low): '+' '.join('%.2f'%np.polyfit(x,np.log(R[:,j]),1)[0] for j in range(3)),flush=True)
