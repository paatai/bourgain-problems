# Illustration only (floating point, one core): i u_t = H u + lam |u|^2 u on a chain with 41 sites, hopping 1 (fixed), V uniform in [-2.5,2.5].
# u(0) = delta at the middle site. q_n = <u,psi_n>. We print  max_{t<=T} sum_n w(x_n) | |q_n(t)| - |q_n(0)| | / lam   with w = exp(a|x_n - middle|), a = 0.05,
# for lam = 0.4 ... 0.025 and T = 10 lam^{-1}, lam^{-2}, 10 lam^{-2}. Theorem C predicts a bounded ratio on each time scale lam^{-M}, for small lam.
import os
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
N=41; mid=N//2; a=0.05; dt=0.05
for seed in (1,2,3):
    rng=np.random.default_rng(seed); V=rng.uniform(-2.5,2.5,N)
    H=np.diag(V)+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1); E,U=np.linalg.eigh(H)
    xn=np.argmax(np.abs(U),axis=0); w=np.exp(a*np.abs(xn-mid))
    S=(U*np.exp(-1j*E*dt/2))@U.T; S2=S@S
    for lam in (0.4,0.2,0.1,0.05,0.025):
        marks=[10/lam,lam**-2,10*lam**-2]; T=max(marks); steps=int(T/dt)
        u=np.zeros(N,complex); u[mid]=1; q0=np.abs(U.T@u); mx=0; res=[]; every=20
        u=S@u
        for k in range(1,steps+1):
            u=u*np.exp(-1j*lam*np.abs(u)**2*dt)
            if k%every==0:
                v=S@u; mx=max(mx,float(np.sum(w*np.abs(np.abs(U.T@v)-q0))))
                while len(res)<3 and k*dt>=marks[len(res)]-every*dt: res.append(mx/lam)
            u=S2@u
        print('seed %d lam %.3f : ratios at T = 10/lam, lam^-2, 10 lam^-2 : %s ; norm error %.1e'%(seed,lam,' '.join('%.3f'%r for r in res),abs(np.linalg.norm(u)-1)))
