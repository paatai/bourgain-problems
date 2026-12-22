# Shell modes in case (ii) of Theorem 3: direct count with eigenfunctions of random matrices, d=1.
# Rings: Lam_m = {|x|<=R_m}, B_m = Lam_m \ Lam_{m-1}.  Labels: eigenvectors of H on B_m, x_n = first maximum point.
# O_m = {dist(x_n, complement of Lam_m) <= l_m},  I_m = {dist(x_n, Lam_{m-1}) <= l_m},  shell modes of stage m: O_{m-1} u I_m.
# The paper: A_0 > 6*10^8.  Here a toy ratio A0 (not allowed in the theorem) shows the effect: l_m = eta*A0*R_{m-1}.
# Reported: proportion of modes in S^flat (a) in S_m, (b) among the modes with |x_n| <= R_{m-1}+l_m.
import numpy as np
rng=np.random.default_rng(5)
def eigcentres(lo,hi,eps,V):
    n=hi-lo+1; H=np.diag(V)+eps*(np.eye(n,k=1)+np.eye(n,k=-1))
    w,U=np.linalg.eigh(H); return lo+np.argmax(abs(U),axis=0)
def run(A0,eta,R0,M,eps):
    R=[R0*A0**m for m in range(M+1)]; l=[eta*r for r in R]
    cent={}
    for m in range(1,M+1):
        if m==1:
            c=eigcentres(-R[1],R[1],eps,rng.random(2*R[1]+1)*2-1)
        else:
            n=R[m]-R[m-1]
            c=np.concatenate([eigcentres(R[m-1]+1,R[m],eps,rng.random(n)*2-1),-eigcentres(R[m-1]+1,R[m],eps,rng.random(n)*2-1)])
        a=abs(c); dp=R[m]+1-a; dm=a-R[m-1]
        O=dp<=l[m]; I=(dm<=l[m]) if m>1 else np.zeros(len(a),bool)
        assert not (O&I).any()
        cent[m]=(a,O,I)
    m=M
    # S_m: old modes: all modes of rings <= m except O_m (they wait)
    tot=sum(len(cent[q][0]) for q in range(1,m+1))-cent[m][1].sum()
    flat=sum((~cent[q][1]&~cent[q][2]).sum() for q in range(1,m+1))
    r=R[m-1]+l[m]
    tot2=sum((cent[q][0]<=r).sum() for q in range(1,m+1))
    flat2=sum(((cent[q][0]<=r)&~cent[q][1]&~cent[q][2]).sum() for q in range(1,m+1))
    return flat/tot,flat2/tot2,eta*A0
def run2(A0,eta,R1,eps):
    R2=A0*R1; l1=eta*R1; l2=eta*R2
    a1=abs(eigcentres(-R1,R1,eps,rng.random(2*R1+1)*2-1)); n=R2-R1
    a2=np.concatenate([abs(eigcentres(R1+1,R2,eps,rng.random(n)*2-1)) for _ in (0,1)])
    O1=(R1+1-a1)<=l1; O2=(R2+1-a2)<=l2; I2=(a2-R1)<=l2
    assert not (O2&I2).any()
    S=len(a1)+len(a2)-O2.sum(); flat=(~O1).sum()+(~O2&~I2).sum()
    r=R1+l2; t=(a1<=r).sum()+(a2<=r).sum(); f=((a1<=r)&~O1).sum()+((a2<=r)&~O2&~I2).sum()
    return flat/S,f/t
for A0,eta,R1 in ((100,0.05,30),(100,0.02,30),(100,0.002,30),(300,0.05,10),(300,0.01,10),(300,0.001,10)):
    a,b=run2(A0,eta,R1,0.05); print(f"ratio A0={A0}, eta={eta}, eta*A0={eta*A0:g}: proportion of S^flat in S_2 {a:.4f}; among |x_n|<=R_1+l_2 {b:.4f}; 1/(1+eta*A0)={1/(1+eta*A0):.4f}",flush=True)
