# Audit script 1 (independent of cocycle_check.py). Floating point.
# Tests Section 4 and Lemmas 1-3 of CONSTRUCTOR-2-ac.md for COMPLEX phases, by another method:
# the resolvent (z-G_Q)^{-1} is computed layer by layer (layers l = m-n; removing the diagonal cuts Q into two
# half planes), i.e. by a continued fraction of covariant operators on l^2(Z):
#   layer l>=1, x_n = A_{n,n+l} : (G A)_l = V_l x_l + (S-1) x_{l-1} + (S^{-1}-1) x_{l+1},  (Sx)_n = x_{n+1}
#   layer -l,   x_n = A_{n+l,n} : (G A)_{-l} = V_{-l} x + (1-S) x_{-(l-1)} + (1-S^{-1}) x_{-(l+1)}
# M = J^*(z-G_Q)^{-1}J = g_1 + g_{-1},  N = M^{-1}.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
om=(np.sqrt(5)-1)/2
lam=1.5
def a(t): return 2*lam*np.cos(2*np.pi*t)
def wfun(t,s): return a(t)-a(t+s)

def MN(th,z,s,B=26,W=12):
    """matrices M_theta(z), N_theta(z) on the box |n|<=B (theta, z may be complex)"""
    n=np.arange(-B,B+1); L=len(n); t=th+n*om
    S=np.diag(np.ones(L-1),1); Si=S.T; I=np.eye(L)
    gp=np.zeros((L,L),complex); gm=np.zeros((L,L),complex)
    for l in range(W,0,-1):
        Vp=a(t)-a(t+l*om)+wfun(t+l*om,s)
        Vm=a(t+l*om)-a(t)+wfun(t,s)
        gp=np.linalg.inv(np.diag(z-Vp)-(Si-I)@gp@(S-I))
        gm=np.linalg.inv(np.diag(z-Vm)-(I-Si)@gm@(I-S))
    M=gp+gm
    return M,np.linalg.inv(M)

class Four:
    """1-periodic holomorphic function through its Fourier coefficients (from a real grid)"""
    def __init__(self,vals):
        self.N=len(vals); self.c=np.fft.fft(vals,axis=0)/self.N; self.k=np.fft.fftfreq(self.N,1/self.N)
    def __call__(self,t):
        t=np.atleast_1d(np.asarray(t,complex))
        return np.tensordot(np.exp(2j*np.pi*np.outer(t,self.k)),self.c,axes=(1,0))

def Tmat(q,p,c):
    T=np.empty(q.shape+(2,2),complex)
    T[...,0,0]=1+q; T[...,0,1]=p; T[...,1,0]=c*(1+q); T[...,1,1]=1+c*p
    return T

def solve(u,s,zeta,Ng=40,K=16,verbose=True):
    z=u+zeta; grid=np.arange(Ng)/Ng; B=26
    NK=np.array([MN(t,z,s,B)[1][B,B-K:B+K+1] for t in grid])
    FN=Four(NK); q=np.zeros(Ng,complex); p=NK.sum(1).astype(complex)
    def rows(fq,fp,t):
        """second rows l_k(t) of the k-step products"""
        t=np.asarray(t,complex); l={}; I=np.tile(np.eye(2,dtype=complex),(len(t),1,1)); l[0]=I[:,1,:]
        P=I.copy()
        for k in range(1,K+1):
            tt=t+(k-1)*om; P=Tmat(fq(tt),fp(tt),wfun(tt+om,s)-zeta)@P; l[k]=P[:,1,:]
        P=I.copy()
        for k in range(1,K+1):
            tt=t-k*om; P=np.linalg.inv(Tmat(fq(tt),fp(tt),wfun(tt+om,s)-zeta))@P; l[-k]=P[:,1,:]
        return l
    for it in range(60):
        l=rows(Four(q),Four(p),grid)
        qn=sum(NK[:,k+K]*l[k][:,0] for k in range(-K,K+1)); pn=sum(NK[:,k+K]*l[k][:,1] for k in range(-K,K+1))
        d=max(abs(qn-q).max(),abs(pn-p).max()); q,p=qn,pn
        if d<1e-13: break
    return dict(u=u,s=s,zeta=zeta,z=z,q=Four(q),p=Four(p),FN=FN,rows=rows,K=K,it=it+1,d=d,Ng=Ng)

def sigma(sol,t):
    """sigma(t)= sum_{i>=0>l} N_t(z)_{i,l} det[l_l; l_i], N_t computed directly at the (complex) phase t"""
    K=sol['K']; out=[]
    for tt in np.atleast_1d(t):
        B=26; N=MN(tt,sol['z'],sol['s'],B)[1]; l=sol['rows'](sol['q'],sol['p'],np.array([tt])); x=0
        for i in range(0,K+1):
            for j in range(-K,0):
                x+=N[B+i,B+j]*(l[j][0,0]*l[i][0,1]-l[j][0,1]*l[i][0,0])
        out.append(x)
    return np.array(out)

if __name__=="__main__":
    print('--- Section 4: symmetry, decay and positivity of N_theta(z), complex phases (lam=1.5,u=12)')
    for y in (0.,0.03,0.06):
        M,N=MN(0.37+1j*y,12.01,0.0005); B=26
        dec=[abs(np.diag(N,k)[abs(B-k//2-3):B-k//2+4]).max() for k in range(0,9)]
        ev=np.linalg.eigvalsh((M+M.conj().T)/2)
        print('Im th=%.2f |N-N^T|=%.1e  max|N_{n,n+k}|, k=0..8: %s   min eig Re M=%.4f max=%.4f'%(y,abs(N-N.T).max(),' '.join('%.1e'%x for x in dec),ev[0],ev[-1]))
    # covariance
    N0=MN(0.37+0.05j,12.01,0.0005)[1]; N1=MN(0.37+0.05j+om,12.01,0.0005)[1]
    print('covariance N_th(n+1,m+1)=N_{th+om}(n,m): %.1e'%abs(N0[12:42,12:42]-N1[11:41,11:41]).max())
    for (u,s,zeta) in ((12.,0.,0.01),(12.,0.001,0.02),(12.,0.0005,0.005+0.004j),(-12.,0.0005,-0.01),(10.5,0.0005,0.01)):
        sol=solve(u,s,zeta)
        # Lemma 2 at complex phases: q = sum N_k l_{k,1}, p = sum N_k l_{k,2}, N_k evaluated directly at the complex phase
        ts=np.array([0.11+0.05j,0.52-0.04j,0.83+0.02j]); K=sol['K']; l=sol['rows'](sol['q'],sol['p'],ts)
        r1=r2=0
        for g,t in enumerate(ts):
            Nk=MN(t,sol['z'],s)[1][26,26-K:26+K+1]
            r1=max(r1,abs(sum(Nk[k+K]*l[k][g,0] for k in range(-K,K+1))-sol['q'](t)[0]))
            r2=max(r2,abs(sum(Nk[k+K]*l[k][g,1] for k in range(-K,K+1))-sol['p'](t)[0]))
        sg=sigma(sol,ts); sg1=sigma(sol,ts+om); lem3=abs((1+sg1)*(1+sol['q'](ts))-(1+sg)).max()
        qs=abs(sol['q'](ts)).max(); ps=max(abs(sol['p'](t)[0]-MN(t,u,s)[1][26,26-K:26+K+1].sum()) for t in ts)
        print('u=%g s=%g zeta=%s: iterations %d (change %.0e) | complex phases: (8) residual q %.1e p %.1e | sup|q|=%.2e sup|p-P|=%.2e sup|sigma|=%.2e | Lemma 3 residual %.1e'
              %(u,s,zeta,sol['it'],sol['d'],r1,r2,qs,ps,abs(sg).max(),lem3),flush=True)
