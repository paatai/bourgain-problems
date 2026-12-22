"""Grid model (numerical experiment, not a proof).
Three groups of letters u_0..u_{M-1}, v_0..v_{M-1}, w_0..w_{M-1} (independent, uniform on T); a monomial is "analytic" (in P^3)
if in each group the highest letter with nonzero exponent has positive exponent (or the group is absent).  This is the tridisc
restricted to frequencies (R^a, R^b, R^c), R -> infinity.  Points p = (a,b,c) <-> monomial u_a v_b w_c.
Lambda(E) = sup { ||(E_nu[chi_p conj chi_q])_{p,q in E}|| : nu prob., hat nu = 0 on P^3\\0 and on -(P^3\\0) }  (Proposition D).
Finite model: exponents in Z_m, degree-zero reduction in each group.  usage: python3 gridgram.py M m layer s | latin"""
import numpy as np, scipy.fft as sf, sys, os, time, itertools
W=int(os.environ.get('WORK','2'))
def rep(x,m):
    return (x+(m-1)//2)%m-(m-1)//2 if m%2 else (x+m//2-1)%m-(m//2-1)
def setup(M,m):
    D=3*(M-1); r=rep(np.arange(m),m)
    K=np.meshgrid(*([r]*D),indexing='ij')
    sg=[]
    for g in range(3):
        ex=[K[g*(M-1)+i] for i in range(M-1)]
        last=rep(-sum(ex),m); ex=ex+[last]
        sign=np.zeros(K[0].shape,int); done=np.zeros(K[0].shape,bool)
        for i in range(M-1,-1,-1):
            new=(~done)&(ex[i]!=0); sign[new]=np.sign(ex[i][new]); done|=new
        sg.append(sign)
    pos=(sg[0]>=0)&(sg[1]>=0)&(sg[2]>=0); neg=(sg[0]<=0)&(sg[1]<=0)&(sg[2]<=0)
    zero=(sg[0]==0)&(sg[1]==0)&(sg[2]==0)
    return (pos|neg)&~zero, D
def chars(M,m,E,D):
    y=np.meshgrid(*([np.arange(m)]*D),indexing='ij')
    out=[]
    for (a,b,c) in E:
        ph=np.zeros(y[0].shape)
        for g,i in enumerate((a,b,c)):
            if i<M-1: ph=ph+y[g*(M-1)+i]
        out.append(np.exp(2j*np.pi*ph/m))
    return out
def lam(M,m,E,rounds=8,iters=600):
    mask,D=setup(M,m); ch=chars(M,m,E,D); n=len(E); size=mask.size
    rho=np.ones(n)/np.sqrt(n); z=None; best=0; bG=None
    for r in range(rounds):
        Z=sum(rho[i]*ch[i] for i in range(n)); w=np.abs(Z)**2
        if z is None: z=np.ones(w.shape)
        for it in range(iters):
            x=np.maximum(z+w,0)
            F=sf.fftn(2*x-z,workers=W)/size; F[mask]=0; F[(0,)*D]=1
            y=np.real(sf.ifftn(F*size,workers=W)); z=z+y-x
        mn=y.min(); t=max(0,-mn)/(1+max(0,-mn)); q=(1-t)*y+t
        G=np.array([[np.mean(q*ch[i]*np.conj(ch[j])) for j in range(n)] for i in range(n)])
        ev,V=np.linalg.eigh((G+G.conj().T)/2)
        if ev[-1]>best*(1+1e-4): best=ev[-1]; rho=V[:,-1]; bG=G
        else: break
    return best,bG,rho
if __name__=='__main__':
    M=int(sys.argv[1]); m=int(sys.argv[2]); kind=sys.argv[3]
    if kind=='layer':
        s=int(sys.argv[4]); E=[p for p in itertools.product(range(M),repeat=3) if sum(p)==s]
    else:
        E=[p for p in itertools.product(range(M),repeat=3) if sum(p)%M==0]
    t=time.time(); b,G,rho=lam(M,m,E)
    print('M',M,'m',m,kind,sys.argv[4:],'|E|',len(E),'Lambda %.4f'%b,'t=%.0f'%(time.time()-t),flush=True)
    print('  E',E,flush=True)
    print('  |rho|',np.round(np.abs(rho),3).tolist(),flush=True)
