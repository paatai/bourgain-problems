"""Paper on Theorem D (223a17c6 and cd97b694), Lemma 5 (splitting off the modes of a set S'):
exact algebra of X, W, M, M1, M2 and the decay / Lipschitz constants, d = 1 and d = 2.
Good sites are found as eigenvectors of H_Lambda (finite Lambda), xi_j = eigenvalue."""
import numpy as np, itertools
rng=np.random.default_rng(5)

def sites(d,R): return [x for x in itertools.product(range(-R,R+1),repeat=d) if sum(map(abs,x))<=R]
def ham(S,V,eps):
    n=len(S); idx={s:i for i,s in enumerate(S)}; H=np.diag(V.astype(float))
    for s in S:
        for a in range(len(s)):
            t=list(s); t[a]+=1; t=tuple(t)
            if t in idx: H[idx[s],idx[t]]=H[idx[t],idx[s]]=eps
    return H
def dist(x,y): return sum(abs(a-b) for a,b in zip(x,y))
def sqrtm(A,p):
    w,U=np.linalg.eigh(A); return (U*w**p)@U.T

def build(Lam,B,Sp,V,eps):
    """returns X,W,M,M1,M2,xi,phi for S'=Sp (list of sites), Lambda=Lam, B subset of Lam"""
    H=ham(Lam,V,eps); w,U=np.linalg.eigh(H); idx={s:i for i,s in enumerate(Lam)}
    cols=[];xi=[]
    for j in Sp:
        n=np.argmax(abs(U[idx[j],:])); v=U[:,n]/U[idx[j],n]; cols.append(v); xi.append(w[n])
    Psi=np.array(cols).T; xi=np.array(xi)
    b=[idx[s] for s in B]; X0=Psi[b,:]; HB=H[np.ix_(b,b)]
    G=X0.T@X0; X=X0@sqrtm(G,-.5)
    ib={s:i for i,s in enumerate(B)}; s=[ib[j] for j in Sp]; r=[i for i in range(len(B)) if i not in s]
    A=X[s,:]; F1=X[r,:]; T=sqrtm(A@A.T,.5); O=np.linalg.solve(T,A); F=F1@O.T
    Q=np.linalg.inv(np.eye(len(s))+T); E=np.eye(len(r))-F@Q@F.T
    W=np.zeros((len(B),len(r))); W[s,:]=-F.T; W[r,:]=E
    M=W.T@HB@W-HB[np.ix_(r,r)]; M1=X.T@HB@X-np.diag(xi); M2=W.T@HB@X
    N=np.linalg.norm(Psi,axis=0); phi=Psi/N
    # formula for M in the proof
    K=np.zeros((len(r),len(s)))
    for a,i in enumerate(r):
        for c,j in enumerate(s):
            if dist(B[i],B[j])==1: K[a,c]=1
    HS=HB[np.ix_(s,s)]; HBp=HB[np.ix_(r,r)]
    Mf=F@HS@F.T-eps*F@(E@K).T-eps*(E@K)@F.T-F@Q@(HBp@F).T-(HBp@F)@Q@F.T+F@Q@(F.T@HBp@F)@Q@F.T
    return X,W,M,M1,M2,xi,phi[b,:],Mf,s,r,HB

for d,R,RB,eps in [(1,40,25,1e-2),(2,8,6,3e-3),(1,40,40,1e-4),(1,40,25,1e-4),(2,8,8,1e-5),(2,8,6,1e-5)]:
    Lam=sites(d,R); B=[x for x in Lam if sum(map(abs,x))<=RB]
    inner=[x for x in B if sum(map(abs,x))<=RB-4]
    V=rng.uniform(0,1,len(Lam)); idx={s:i for i,s in enumerate(Lam)}
    # sites that are well separated in energy from their neighbours (distance <= 2)
    good=[j for j in inner if min(abs(V[idx[j]]-V[idx[y]]) for y in Lam if 0<dist(j,y)<=2)>0.05]
    Sp=good
    X,W,M,M1,M2,xi,phi,Mf,s,r,HB=build(Lam,B,Sp,V,eps)
    U=np.hstack([X,W]); n=len(B)
    e1=abs(U.T@U-np.eye(n)).max(); e2=abs(M-Mf).max()
    D=np.array([[dist(B[i],B[j]) for j in range(n)] for i in range(n)])
    ds=D[:,s].min(axis=1)
    wt=np.exp(D[np.ix_(r,r)]+2*ds[r][:,None]+2*ds[r][None,:])
    cM=(abs(M)*wt)[abs(M)>1e-14].max()/eps
    cW=(abs(W[r,:]-np.eye(len(r)))*wt)[abs(W[r,:]-np.eye(len(r)))>1e-14].max()/eps
    cWj=(abs(W[s,:])*np.exp(4*D[np.ix_(s,r)]))[abs(W[s,:])>1e-14].max()/eps**.5
    De=np.zeros((n,len(s))); De[s,range(len(s))]=1
    m=abs(X-De)>1e-14
    cX=(abs(X-De)*np.exp(4*D[:,s]))[m].max()/eps**.5
    th=0. if RB==R else np.exp(-min(dist(x,j) for x in Lam if sum(map(abs,x))>RB for j in Sp))
    # Lipschitz constants: change one V_i, i in S', by h
    h=1e-4; lipM=lipop=lipxi=0
    for i in range(0,len(Sp),max(1,len(Sp)//6)):
        V2=V.copy(); V2[idx[Sp[i]]]+=h
        Y=build(Lam,B,Sp,V2,eps)
        dM=(Y[2]-M)/h; q=abs(dM)>1e-11
        if q.any(): lipM=max(lipM,(abs(dM)*wt)[q].max()/eps)
        lipop=max(lipop,np.linalg.norm(dM,2)/eps)
        dx=(Y[5]-xi)/h; dx[i]-=1; lipxi=max(lipxi,abs(dx).sum()/eps**1.5)
    print(f"d={d} |Lam|={len(Lam)} |B|={n} |S'|={len(s)} eps={eps}: unitary {e1:.1e}  formula M {e2:.1e}  "
          f"M1 {abs(M1).max():.1e} M2 {abs(M2).max():.1e} (theta {th:.1e})")
    print(f"    constants: M/eps {cM:.2g}  W-1 {cW:.2g}  W_j {cWj:.2g}  X-1 {cX:.2g}  Lip M (entries) {lipM:.2g}  Lip M (op) {lipop:.2g}  sum Lip(xi-V)/eps^1.5 {lipxi:.2g}")
