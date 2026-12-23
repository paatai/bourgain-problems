"""alpha->0 problem with all resonances: gap k=2 of W_y=-d^2+g(y+t^2/2) with W^{(q)} >= E_3 for q=2..D.
objective: min(min_y E_3, min_{q,y} E_1(W^(q)_y), 0) - max_y E_2 , divided by norm."""
import numpy as np, sys, time
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize
class C3:
    def __init__(s,D,T=4.0,Ny=80,k=2,Nq=24):
        s.D=D;s.k=k;s.T=T
        s.dt=min(0.02,0.45/(T*D));s.n=int(T/s.dt);s.t=(np.arange(s.n)+0.5)*s.dt
        cut=np.clip((T-s.t)/(0.25*T),0,1);s.cut=cut*cut*(3-2*cut)
        s.y=np.arange(Ny)/Ny
        s.off=-np.ones(s.n-1)/s.dt**2
        s.set_y(s.y)
        # q>=2: scaled operator q(-d^2+(1/q) sum_m g(qm) e(m(y+t^2/2)))
        s.yq=np.arange(Nq)/Nq
        ph=s.yq[:,None]+s.t[None,:]**2/2
        s.Cq=[np.cos(2*np.pi*m*ph)*s.cut for m in range(1,D//2+1)];s.Sq=[np.sin(2*np.pi*m*ph)*s.cut for m in range(1,D//2+1)]
        s.qs=list(range(2,D+1))
    def set_y(s,y):
        s.y=np.array(y)%1;ph=s.y[:,None]+s.t[None,:]**2/2;B=[]
        for d in range(1,s.D+1):
            B.append(np.cos(2*np.pi*d*ph)*s.cut);B.append(np.sin(2*np.pi*d*ph)*s.cut)
        s.B=np.array(B)
    def one(s,V,par,j,vec):
        d=2/s.dt**2+V;d[0]+=(-1 if par==0 else 1)/s.dt**2
        if vec:
            w,v=eigh_tridiagonal(d,s.off,select='i',select_range=(j,j));return w[0],v[:,0]
        return eigh_tridiagonal(d,s.off,select='i',select_range=(j,j),eigvals_only=True)[0],None
    def eigs(s,c,vec=False):
        V=np.tensordot(c,s.B,axes=(0,0));lo=[];hi=[];gl=[];gh=[]
        for iy in range(len(s.y)):
            for kk,L,G in ((s.k,lo,gl),(s.k+1,hi,gh)):
                e,v=s.one(V[iy].copy(),(kk-1)%2,(kk-1)//2,vec);L.append(e)
                if vec: G.append(s.B[:,iy,:]@(v**2))
        eq=[];gq=[]
        for q in s.qs:
            M=s.D//q
            for iy in range(len(s.yq)):
                V=sum((c[2*q*m-2]*s.Cq[m-1][iy]+c[2*q*m-1]*s.Sq[m-1][iy]) for m in range(1,M+1))/q
                e,v=s.one(V.copy(),0,0,vec);eq.append(q*e)
                if vec:
                    g=np.zeros(2*s.D)
                    for m in range(1,M+1):
                        g[2*q*m-2]=s.Cq[m-1][iy]@(v**2);g[2*q*m-1]=s.Sq[m-1][iy]@(v**2)
                    gq.append(g)
        return map(np.array,(lo,hi,eq,gl,gh,gq))
    def obj(s,c,beta,wq=1.0):
        lo,hi,eq,gl,gh,gq=s.eigs(c,True)
        m=lo.max();wl=np.exp(beta*(lo-m));L=m+np.log(wl.sum())/beta;wl/=wl.sum();gL=wl@gl
        eqq=eq if wq==1.0 else eq*wq
        al=np.concatenate([hi,eqq,[0.0]]);mm=al.min();wh=np.exp(-beta*(al-mm));H=mm-np.log(wh.sum())/beta;wh/=wh.sum()
        gH=wh[:len(hi)]@gh+wq*(wh[len(hi):-1]@gq)
        nn=np.sqrt((c**2).sum());g=H-L
        return -g/nn,-(gH-gL)/nn+g*c/nn**3
    def report(s,c):
        lo,hi,eq,_,_,_=s.eigs(c);i=lo.argmax();j=hi.argmin();e=eq.reshape(len(s.qs),-1).min(1) if len(s.qs) else np.array([0.])
        return dict(maxE2=lo[i],y2=s.y[i],minE3=hi[j],y3=s.y[j],eq=dict(zip(s.qs,np.round(e,3))),gap=hi[j]-lo[i],gapall=min(hi[j],e.min(),0)-lo[i])
def optimise(P,c,F,rounds=3,Rhi=300,it=40,wq=1.0,verbose=False):
    base=np.arange(80)/80;extra=[]
    for r_ in range(rounds):
        P.set_y(np.concatenate([base,extra]))
        nn=np.sqrt((c**2).sum())
        def ob(c,b):
            v,g=P.obj(c,b,wq);n2=np.sqrt((c**2).sum())
            if n2>Rhi: v+=0.1*(n2/Rhi-1)**2;g=g+0.2*(n2/Rhi-1)*c/n2/Rhi
            return v,g
        for b in ((8/nn,40/nn) if r_==0 else (60/nn,250/nn)):
            r=minimize(ob,c,args=(b,),jac=True,method='L-BFGS-B',options=dict(maxiter=it));c=r.x
        R=F.report(c)
        if verbose: print(r_,R)
        for y in (R['y2'],R['y3']): extra+= [y,y+.004,y-.004,y+.0015,y-.0015]
    return c,R
if __name__=='__main__':
    D=int(sys.argv[1]);k=int(sys.argv[2]);tmax=float(sys.argv[3]);seed=int(sys.argv[4]);Rlo=float(sys.argv[5]);Rhi=float(sys.argv[6])
    P=C3(D,k=k);F=C3(D,k=k,Ny=500,Nq=60);rng=np.random.default_rng(seed);t0=time.time();best=-9
    while time.time()-t0<tmax:
        # start: comb-like
        w=rng.uniform(0.02,0.2);A=rng.uniform(2,12);n=np.arange(1,D+1)
        am=-2*A*np.exp(-2*(np.pi*n*w)**2)
        c=np.zeros(2*D);c[0::2]=am;c+=rng.normal(size=2*D)*rng.uniform(0,1)*np.sqrt((c**2).mean())
        c,R=optimise(P,c,F,Rhi=Rhi)
        nn=np.sqrt((c**2).sum());v=R['gapall']/nn
        if v>best:
            best=v;np.save(f'c3_D{D}_k{k}_s{seed}.npy',c)
            print(f"t={time.time()-t0:.0f} D={D} k={k} rel {v:.5f} gapall {R['gapall']:.4f} gap {R['gap']:.4f} maxE2 {R['maxE2']:.3f}@{R['y2']:.3f} minE3 {R['minE3']:.3f}@{R['y3']:.3f} eq {[float(x) for x in R['eq'].values()]} norm {nn:.1f} c {np.round(c,2).tolist()}",flush=True)
