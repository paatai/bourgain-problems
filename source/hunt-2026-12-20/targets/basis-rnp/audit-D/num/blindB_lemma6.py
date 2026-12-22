# Own test of Step 5 of Lemma 6 in BLIND-B.md (span of the perturbed averages y_l has a basis with constant <= 300).
# Model: X = (span of the v's with a bad norm) + l_1^Lambda, tree part a block sequence with constant 1+theta (here: l_inf- or l_1-sum of the H_j,
# or a skew norm), H_j = span of vectors v(t_j s) with weighted mean exactly zero, chosen linearly dependent or nearly equal on purpose.
import numpy as np, itertools, sys
from scipy.optimize import linprog
rng=np.random.default_rng(7)
def tree(N,width):
    levels=[[()]]
    ch={}
    for i in range(N):
        nxt=[]
        for t in levels[-1]:
            w=rng.integers(1,width+1)
            ch[t]=[t+(s,) for s in range(w)]
            nxt+=ch[t]
        levels.append(nxt)
    return levels,ch
def run(N,width,dim,kind):
    levels,ch=tree(N,width)
    leaves=levels[-1]; L=len(leaves); idx={l:i for i,l in enumerate(leaves)}
    inner=[t for lev in levels[:-1] for t in lev]; q=len(inner)
    p={}; v={}
    for t in inner:
        w=rng.random(len(ch[t]))**4
        if len(w)>1 and rng.random()<.4: w[rng.integers(len(w))]=0
        if w.sum()==0: w[:]=1
        w/=w.sum()
        V=rng.normal(size=(len(ch[t]),dim))
        if kind=='dep': V=np.outer(rng.normal(size=len(ch[t])),rng.normal(size=dim))
        V=V-w@V
        m=np.abs(V).max()
        if m>0: V=2*V/m*rng.random()
        for r,wt,vec in zip(ch[t],w,V): p[r]=wt; v[r]=vec
    # coordinates: q blocks of size dim, then L coordinates
    Y=np.zeros((L,q*dim+L))
    for l in leaves:
        for i in range(1,N+1):
            r=l[:i]; j=inner.index(l[:i-1]); Y[idx[l],j*dim:(j+1)*dim]+=v[r]/N
        Y[idx[l],q*dim+idx[l]]=1/N
    def norm(c):
        x=c@Y; tr=x[:q*dim].reshape(q,dim); e=np.abs(x[q*dim:]).sum()
        b=np.abs(tr).max(axis=1)
        return max(b.max(),e) if kind!='sum' else b.sum()+e   # both have monotone block sums; l_1-part exact
    # weights p(l|i -> l)
    def pw(l,i): 
        z=1.
        for k in range(i+1,N+1): z*=p[l[:k]]
        return z
    R=[]
    for i in range(N+1):
        M=np.zeros((L,L))
        for l in leaves:
            for l2 in leaves:
                if l2[:i]==l[:i]: M[idx[l],idx[l2]]=pw(l,i)
        R.append(M)
    err=max(np.abs(R[i]@R[j]-R[min(i,j)]).max() for i in range(N+1) for j in range(N+1))
    # basis: d(root), then differences of neighbours
    d={}
    for i in range(N+1):
        for t in levels[i]:
            a=np.zeros(L)
            for l in leaves:
                if l[:i]==t: a[idx[l]]=pw(l,i)
            d[t]=a
    B=[d[()]]
    for i in range(N):
        for t in levels[i]:
            for r,r2 in zip(ch[t],ch[t][1:]): B.append(d[r]-d[r2])
    B=np.array(B); rank=np.linalg.matrix_rank(B); assert B.shape==(L,L) and rank==L,(B.shape,rank,L)
    Binv=np.linalg.inv(B)
    best=0
    for m in range(1,L):
        P=Binv[:,:m]@B[:m,:]     # a (row) -> a P
        # adversarial: random + local search
        cand=[rng.normal(size=L) for _ in range(20)]+[np.eye(L)[k] for k in range(L)]+[np.eye(L)[a]-np.eye(L)[b] for a,b in itertools.combinations(range(L),2)][:200]
        vals=[(norm(c@P)/norm(c),k) for k,c in enumerate(cand)]
        val,k=max(vals); c=cand[k]
        step=.5
        for _ in range(150):
            c2=c+step*rng.normal(size=L)*(rng.random(L)<.3)*np.abs(c).max(); n2=norm(c2)
            if n2>0:
                v2=norm(c2@P)/n2
                if v2>val: val,c=v2,c2
                else: step=max(step*.97,.02)
        best=max(best,val)
    pi=max(norm(R[i]@c)/norm(c) for i in range(N+1) for c in [rng.normal(size=L) for _ in range(50)]+list(np.eye(L)))
    return L,err,pi,best
worst=wpi=werr=0
for kind in ('max','sum','dep'):
    for N,w in ((1,6),(2,4),(3,3),(4,2),(5,2)):
        for rep in range(4):
            L,err,pi,b=run(N,w,2,kind)
            worst=max(worst,b); wpi=max(wpi,pi); werr=max(werr,err)
            if not(err<1e-12 and pi<=8+1e-9 and b<=300): print('VIOLATION',kind,N,w,rep,L,err,pi,b)
print('largest values found: |R_iR_j-R_min|',werr,' ||pi_i||',round(wpi,3),'(bound 8)  partial sums',round(worst,3),'(bound 300)')
