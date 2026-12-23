# Direct test of the new bound in Theorem 1(g): |<phi_n,u(t)> - rho_n^{1/2} e^{-i(theta_n+omega_n t)}| <= rho_n for modes
# that are not near the boundary of the rings. d=1, two rings, |x|<=15 (actions r1) and 15<|x|<=45 (actions r2 << r1), cubic, lambda=1.
# The data are the unperturbed torus; so the distance to the invariant torus is of the same order as the oscillation itself.
import numpy as np
def run(seed,eps,r1,r2,T,dt,N=70,R=15):
    rng=np.random.default_rng(seed); x=np.arange(-N,N+1); V=rng.uniform(-1,1,2*N+1)
    H=np.diag(V)+eps*(np.eye(2*N+1,k=1)+np.eye(2*N+1,k=-1)); E,P=np.linalg.eigh(H)
    c=np.abs(x[np.argmax(np.abs(P),axis=0)])
    rho=np.where(c<=R,r1,r2)*rng.uniform(1,2,2*N+1); th=rng.uniform(0,2*np.pi,2*N+1)
    u=P@(np.sqrt(rho)*np.exp(-1j*th))
    w=1/(2-2**(1/3)); w0=1-2*w
    U=[(P*np.exp(-1j*E*a*dt))@P.T for a in (w,w0,w)]
    half=[w/2,(w+w0)/2,(w0+w)/2,w/2]
    n=int(T/dt); lo=np.full(2*N+1,9.); hi=np.zeros(2*N+1)
    for k in range(n):
        for j in range(3):
            u=u*np.exp(-1j*np.abs(u)**2*half[j]*dt); u=U[j]@u
        u=u*np.exp(-1j*np.abs(u)**2*half[3]*dt)
        if k%20==0:
            q=np.abs(P.T@u); lo=np.minimum(lo,q); hi=np.maximum(hi,q)
    osc=(hi-lo)/2
    out=[(osc/rho)[(c>R+D)&(c<=N-3)].max() for D in (8,16,24,32)]
    near=(c>R)&(c<=R+2)
    return out+[(osc/np.sqrt(rho))[near].max()]
print(' osc = half of the oscillation of |<phi_n,u(t)>| for 0<=t<=600; maximum over 5 samples of V')
print(' eps   r1     r2     osc/rho_n for modes of ring 2 at a distance > 8, 16, 24, 32 from ring 1    osc/rho_n^{1/2} at distance 1, 2')
for eps in (0.1,0.2):
    for r1,r2 in ((1e-2,1e-4),(1e-2,1e-5),(1e-2,1e-6),(1e-2,1e-7)):
        M=np.max([run(s,eps,r1,r2,600,0.05) for s in range(5)],axis=0)
        print(f' {eps:.1f}  {r1:.0e} {r2:.0e}   '+'  '.join('%9.3f'%v for v in M[:4])+'          %9.3f'%M[4],flush=True)
a1=run(1,0.2,1e-2,1e-6,600,0.05); a2=run(1,0.2,1e-2,1e-6,600,0.025); print('time step 0.05 and 0.025:',['%.4f'%v for v in a1],['%.4f'%v for v in a2])
