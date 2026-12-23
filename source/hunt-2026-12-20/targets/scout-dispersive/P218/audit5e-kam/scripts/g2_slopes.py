"""Place 10, part 2: local decay rates of S(r) = E avg_x sum_n |psi_n(x)||psi_n(x+r)| on intervals of N sites, d = 1.
If S(r) <= C e^{-mu r} uniformly in N, then the local rate -d/dr log S at fixed r must not go to 0 when N grows, and it must
stay bounded below when r grows. Independent, not identically distributed laws ("alternating", "two-block") as in g_kunz_souillard.py."""
import numpy as np, time
np.random.seed(5)
def sample(N,kind):
    j=np.arange(N)
    if kind=="iid": return np.random.uniform(-1,1,N)
    if kind=="alternating":
        u=np.random.uniform(-1,1,N); s=np.where(j%2==0,1.0,0.5); return u*s+np.where(j%3==0,0.5,-0.5)*(1-s)
    u=np.random.uniform(0,0.25,N)+0.75; sg=np.where(np.random.rand(N)<.5,1,-1); return np.where(j%2==1,u*sg,np.random.uniform(-1,1,N))
t0=time.time()
for eps in (0.5,1.0):
    for kind in ("iid","alternating","two-block"):
        for N,reps in ((200,150),(400,60),(800,20)):
            S=np.zeros(N)
            for _ in range(reps):
                H=np.diag(sample(N,kind))+eps*(np.eye(N,k=1)+np.eye(N,k=-1)); w,U=np.linalg.eigh(H); A=np.abs(U)@np.abs(U).T
                for r in range(0,N//2): S[r]+=np.mean(np.diagonal(A,r))
            S/=reps; L=np.log(S[:N//2]); pts=[20,40,80,160,320]
            print("eps=%.1f %-12s N=%d: "%(eps,kind,N)+" ".join("r=%d: %.4f"%(r,-(L[r+r//4]-L[r-r//4])/(2*(r//4))) for r in pts if r+r//4<N//2)+"   S(N/2-1)=%.1e"%S[N//2-1])
print("time %.0f s"%(time.time()-t0))
