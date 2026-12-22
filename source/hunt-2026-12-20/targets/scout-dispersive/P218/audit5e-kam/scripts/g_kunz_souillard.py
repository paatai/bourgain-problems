"""Place 10 (Remark 2, d = 1, every eps != 0), independent but not identically distributed V_x.
Damanik-Gorodetski (arXiv:1510.07349), Lemma 2.4 (e): ||T_j T_{j-1}|| <= (15/16+(1/16) sup_{|k|>=K0}|rhat_j(k)|^2)^{1/2}.
(1) The extremal density with 0 <= r <= D0, supp in [-V,V], for |rhat(k)|: put the mass D0 where cos(kx-phi) is largest.
    So sup_r |rhat(k)| = max_phi int over the best set of measure 1/D0. We compute 1-sup over |k| >= K0.
(2) Direct test of the finite volume bound: E sum_n |psi_n(x)||psi_n(y)| on intervals, d = 1, large hopping,
    laws that depend on x (uniform on [-a_x,a_x] shifted, two-block densities), fit of the decay rate for several lengths.
Seed fixed. One core."""
import numpy as np
np.random.seed(20261222)
def sup_rhat(k,D0,V,nphi=400,nx=20001):
    x=np.linspace(-V,V,nx); dx=x[1]-x[0]; best=0
    m=int(round((1/D0)/dx))
    for phi in np.linspace(0,2*np.pi,nphi,endpoint=False):
        c=np.sort(np.cos(k*x-phi))[::-1][:m]
        best=max(best,c.sum()*dx*D0)
    return best
print("(1) 1-sup|rhat(k)| over all densities r <= D0 on [-V,V] (V=1)")
for D0 in (0.55,1.0,2.0,5.0):
    row=[1-sup_rhat(k,D0,1.0) for k in (0.25,0.5,1,2,4,8,16,40)]
    print("  D0=%4.2f, k=.25,.5,1,2,4,8,16,40: "%D0+" ".join("%.4f"%v for v in row)+"   min over k>=0.5: %.4f"%min(row[1:]))
print("(2) E sum_n|psi_n(x)||psi_n(y)|, d = 1, H = eps*Delta+V, laws depend on x")
def sample(N,kind):
    j=np.arange(N)
    if kind=="iid": return np.random.uniform(-1,1,N)
    if kind=="alternating": # width 1 and 0.5 shifted by +-0.5: densities 0.5 and 1
        u=np.random.uniform(-1,1,N); s=np.where(j%2==0,1.0,0.5); return u*s+np.where(j%3==0,0.5,-0.5)*(1-s)
    if kind=="two-block": # density 1 on [-1,-0.75] u [0.75,1] for odd sites, uniform for even
        u=np.random.uniform(0,0.25,N)+0.75; sg=np.where(np.random.rand(N)<.5,1,-1); return np.where(j%2==1,u*sg,np.random.uniform(-1,1,N))
for eps in (0.5,1.0,2.0):
    for kind in ("iid","alternating","two-block"):
        out=[]
        for N in (60,120,240):
            S=np.zeros(N); cnt=0; reps=int(12000/N)
            for _ in range(reps):
                V=sample(N,kind); H=np.diag(V)+eps*(np.eye(N,k=1)+np.eye(N,k=-1))
                w,U=np.linalg.eigh(H); A=np.abs(U)@np.abs(U).T
                for r in range(0,N//2,1): S[r]+=np.mean(np.diagonal(A,r)); 
                cnt+=1
            S/=cnt; r=np.arange(N//2); lo,hi=N//12,N//3
            p=np.polyfit(r[lo:hi],np.log(S[lo:hi]),1); out.append((N,-p[0],S[hi]))
        print("  eps=%.1f %-12s"%(eps,kind)+"  ".join("N=%d: rate %.4f, value at N/3 %.1e"%o for o in out))
