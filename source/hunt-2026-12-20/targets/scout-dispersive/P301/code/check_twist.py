# Sanity check of Lemma 4 (twist), rank 2 in Z^3. Lambda = Z(1,1,0)+Z(0,1,1), index [Lambda*:Lambda] = 3.
# Compare e^{-it(-Delta+G)} on frequencies k_kappa+Lambda in Z^3 with e^{-it(-Delta_{T_Lambda}+G)} on the class kappa in Lambda*.
import numpy as np, itertools
B=np.array([[1,1,0],[0,1,1]]); Gram=B@B.T; P=B.T@np.linalg.inv(Gram)@B
R=5; coef=[c for c in itertools.product(range(-R,R+1),repeat=2)]
lam=np.array([np.array(c)@B for c in coef])
Ghat={(1,0):0.7+0.2j,(0,1):-0.4+0.5j,(1,1):0.3j,(1,-1):0.25}
Ghat.update({(-a,-b):np.conj(v) for (a,b),v in list(Ghat.items())})
idx={c:i for i,c in enumerate(coef)}
V=np.zeros((len(coef),)*2,complex)
for c in coef:
    for (a,b),v in Ghat.items():
        c2=(c[0]+a,c[1]+b)
        if c2 in idx: V[idx[c2],idx[c]]=v
def expi(H,t):
    w,U=np.linalg.eigh(H); return (U*np.exp(-1j*t*w))@U.conj().T
classes={}
for k in itertools.product(range(-1,2),repeat=3):
    e=P@np.array(k); f=np.round((np.linalg.solve(Gram,B@np.array(k)))%1,9)%1
    classes.setdefault(tuple(f),np.array(k))
print("index det(Gram) =",round(np.linalg.det(Gram)),"; classes found:",len(classes))
rng=np.random.default_rng(1)
for f,k in classes.items():
    eta=np.array([P@(k+l) for l in lam]); q=k-P@k
    H3=np.diag([float((k+l)@(k+l)) for l in lam])+V
    H2=np.diag((eta**2).sum(1))+V
    a=rng.normal(size=len(coef))+1j*rng.normal(size=len(coef))
    t=0.37
    d=np.abs(expi(H3,t)@a-np.exp(-1j*t*(q@q))*(expi(H2,t)@a)).max()
    print("class",f,"k =",k,"|q|^2 = %.4f"%(q@q),"P k in Lambda:",f==(0.0,0.0),"max difference %.1e"%d)
