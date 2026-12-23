# algebraic checks: formula (3.1)-(3.2), Q, coercivity, shell estimates, in dimension n and degree l
import numpy as np, itertools
rng=np.random.default_rng(3)
def ops(n,l):
    B=list(itertools.combinations(range(n),l)); idx={b:i for i,b in enumerate(B)}
    Bm=list(itertools.combinations(range(n),l-1)); im={b:i for i,b in enumerate(Bm)}
    iota=np.zeros((n,len(Bm),len(B)))
    for b in B:
        for pos,j in enumerate(b):
            c=tuple(x for x in b if x!=j)
            iota[j,im[c],idx[b]]=(-1)**pos
    eps=np.transpose(iota,(0,2,1))      # e_i wedge : Lambda^{l-1}->Lambda^l is the adjoint of iota_i
    return np.einsum('iab,jbc->ijac',eps,iota)   # E_ij = e_i wedge iota_j on Lambda^l
for n,l in ((2,1),(4,1),(4,2),(5,2),(6,3)):
    E=ops(n,l); N=E.shape[-1]
    tr=np.einsum('iiac->ac',E)
    ok1=np.allclose(tr,l*np.eye(N))
    for s in (0.7,1.5,2.0,n-0.4):
        if s>=n: continue
        ga=s+2-n
        # finite-difference check of Q for k=-|x|^ga/(ga s) or -log|x|/s
        k=(lambda x:-np.linalg.norm(x)**ga/(ga*s)) if abs(ga)>1e-12 else (lambda x:-np.log(np.linalg.norm(x))/s)
        th=rng.normal(size=n); th/=np.linalg.norm(th); h=1e-4
        H=np.zeros((n,n))
        for i in range(n):
            for j in range(n):
                ei=np.eye(n)[i]*h; ej=np.eye(n)[j]*h
                H[i,j]=(k(th+ei+ej)-k(th+ei-ej)-k(th-ei+ej)+k(th-ei-ej))/(4*h*h)
        lap=-np.trace(H)
        M=-np.einsum('ij,ijac->ac',H,E)
        P=np.einsum('i,j,ijac->ac',th,th,E)
        Q=(l*np.eye(N)-(n-s)*P)/s
        # spherical mean of Q
        T=rng.normal(size=(200000,n)); T/=np.linalg.norm(T,axis=1)[:,None]
        mP=np.einsum('i,ijac->ac',np.array([0]),np.zeros((1,1,1,1))) if False else np.einsum('ij,ijac->ac',T.T@T/len(T),E)
        mQ=(l*np.eye(N)-(n-s)*mP)/s
        r=n/(n-s)
        a=rng.normal(size=N); a/=np.linalg.norm(a)
        Qa=(l*a-(n-s)*np.einsum('ti,tj,ijac,c->ta',T[:20000],T[:20000],E,a,optimize=True))/s
        A=np.mean(np.linalg.norm(Qa,axis=1)**r)
        print(n,l,'s',round(s,2),'r',round(r,2),'tr ok',ok1,'-Lap k(theta)=1:',abs(lap-1)<1e-4,'dd*k=Q:',np.abs(M-Q).max()<1e-4,'mean Q=(l/n)Id err',round(np.abs(mQ-l/n*np.eye(N)).max(),4),'A(a)',round(A,4),'>=',round((l/n)**r,4))
