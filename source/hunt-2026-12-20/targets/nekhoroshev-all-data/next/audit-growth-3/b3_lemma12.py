# Lemma 1: ranks of {f_l} and {f_l^2} (= 3J+1), J <= 12, at random points mod 2^61-1.
# Lemma 2, exhaustively over finite fields F_p, p = 5, 7, 11, 13 (all coefficients e in F_p, up to a factor and modulo the
# kernel): P = sum e_l f_l runs over ALL polynomials x0 + Q_1(s_1,t_1) + ... + Q_J(s_J,t_J); which P have P^2 in span{f_l^2}?
# The proof of Lemma 2 uses only division by 2, so the answer must be: exactly the 4J+1 points f_l (up to factors).
import random, itertools, numpy as np, sys, time
P61=(1<<61)-1
def fl(J,s,t,p):
    M=[1]; low=[]
    for r in range(J):
        a=M[-1]; low+= [(a+s[r]*s[r]-2*s[r]*t[r])%p,(a+t[r]*t[r]-2*s[r]*t[r])%p,(a-s[r]*t[r])%p]; M.append((a+(s[r]-t[r])**2)%p)
    return M+low
def rank(rows,p):
    rows=[r[:] for r in rows]; rk=0; nc=len(rows[0])
    for c in range(nc):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]; inv=pow(rows[rk][c],-1,p); rows[rk]=[x*inv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%p:
                k=rows[i][c]; rows[i]=[(x-k*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
random.seed(5)
for J in range(0,13):
    n=4*J+1; pts=[fl(J,[random.randrange(P61) for _ in range(J)],[random.randrange(P61) for _ in range(J)],P61) for _ in range(n+3)]
    r1=rank(pts,P61); r2=rank([[x*x%P61 for x in r] for r in pts],P61)
    print(f"J={J}: rank f = {r1}, rank f^2 = {r2}, expected {3*J+1}", "OK" if r1==r2==3*J+1 else "BAD")
# --- Lemma 2 over F_p
def nullspace(rows,p):
    # vectors y with rows*y=0
    rows=[r[:] for r in rows]; nc=len(rows[0]); piv=[]; rk=0
    for c in range(nc):
        i=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if i is None: continue
        rows[rk],rows[i]=rows[i],rows[rk]; inv=pow(rows[rk][c],-1,p); rows[rk]=[x*inv%p for x in rows[rk]]
        for k in range(len(rows)):
            if k!=rk and rows[k][c]%p:
                z=rows[k][c]; rows[k]=[(x-z*y)%p for x,y in zip(rows[k],rows[rk])]
        piv.append(c); rk+=1
    free=[c for c in range(nc) if c not in piv]; out=[]
    for fr in free:
        y=[0]*nc; y[fr]=1
        for i,c in enumerate(piv): y[c]=(-rows[i][fr])%p
        out.append(y)
    return out
def basis_vec(J):
    # f_l as coordinate vectors in the basis 1, (s_r^2, s_r t_r, t_r^2)_r
    D=3*J+1; F=[]; M=[0]*D; M[0]=1; Ms=[M[:]]; low=[]
    for r in range(J):
        b=1+3*r
        def plus(v,q): w=v[:]; w[b]+=q[0]; w[b+1]+=q[1]; w[b+2]+=q[2]; return w
        low+=[plus(M,(1,-2,0)),plus(M,(0,-2,1)),plus(M,(0,-1,0))]; M=plus(M,(1,-2,1)); Ms.append(M[:])
    return Ms+low
def lemma2(J,p):
    D=3*J+1; F=basis_vec(J)
    # monomials of degree <=4: exponents; basis element i -> exponent vector in Z^{2J}
    ex=[(0,)*(2*J)]
    for r in range(J):
        for a,b in ((2,0),(1,1),(0,2)):
            v=[0]*(2*J); v[2*r]=a; v[2*r+1]=b; ex.append(tuple(v))
    mono={}; 
    for i in range(D):
        for j in range(i,D):
            mono.setdefault(tuple(x+y for x,y in zip(ex[i],ex[j])),[]).append((i,j))
    mk=list(mono)
    def sq(v): # coefficients of P^2 in the monomials
        return [sum((1 if i==j else 2)*v[i]*v[j] for i,j in mono[k])%p for k in mk]
    ann=nullspace([sq([x%p for x in v]) for v in F],p)
    forms=[]
    for y in ann:
        A=np.zeros((D,D),dtype=np.int64)
        for c,k in zip(y,mk):
            for i,j in mono[k]: A[i,j]+=c*(1 if i==j else 2)
        forms.append(A%p)
    known=set()
    for v in F:
        v=[x%p for x in v]; lead=next(x for x in v if x); inv=pow(lead,-1,p); known.add(tuple(x*inv%p for x in v))
    sols=set(); total=0
    for lead in range(D):
        k=D-lead-1; N=p**k; total+=N; step=2000000
        for st in range(0,N,step):
            idx=np.arange(st,min(N,st+step)); X=np.zeros((len(idx),D),dtype=np.int64); X[:,lead]=1; z=idx.copy()
            for c in range(D-1,lead,-1): X[:,c]=z%p; z//=p
            ok=np.arange(len(idx))
            for A in forms:
                Y=X[ok]; nz=np.argwhere(A); val=np.zeros(len(ok),dtype=np.int64)
                for i,j in nz: val+=A[i,j]*Y[:,i]*Y[:,j]
                ok=ok[val%p==0]
                if len(ok)==0: break
            for i in ok: sols.add(tuple(int(x) for x in X[i]))
    return total,len(sols),len(known),sols==known
for J,p in ((1,5),(1,7),(1,11),(1,13),(1,31),(2,5),(2,7),(2,11),(3,5),(3,7)):
    t=time.time(); tot,a,b,ok=lemma2(J,p)
    print(f"Lemma 2, J={J}, F_{p}: {tot} polynomials up to factors, P^2 in span f^2 for {a}, number of labels {b}, the same set: {ok}   ({time.time()-t:.0f} s)",flush=True)
