# Eigenvalues of h_{mu,phi} = -d^2/ds^2 + mu cos(s^2+phi) from zeros of u_+(0) (odd) and u_+'(0) (even), by calling own_model (list mode).
# Extremal values of the branches over phi, and k = sqrt(-E) there.
import subprocess,numpy as np,sys
mu=float(sys.argv[1])
def T(k,nphi):
    o=subprocess.run(['./own_model',str(mu),'0',repr(float(k)),str(nphi),'20','0.002','list'],capture_output=True,text=True).stdout.splitlines()
    a=np.array([[float(x) for x in l.split()] for l in o[:-1]]); return a[:,0],a[:,1],a[:,3]
nphi=64
ks=np.exp(np.linspace(np.log(0.05),np.log(2.2),160))
U=[];UP=[]
for k in ks:
    ph,u,up=T(k,nphi); U.append(u); UP.append(up)
U=np.array(U);UP=np.array(UP)
def zeros(A,j):
    z=[]
    for i in range(len(ks)-1):
        if A[i,j]*A[i+1,j]<0:
            t=A[i,j]/(A[i,j]-A[i+1,j]); k=ks[i]*(ks[i+1]/ks[i])**t; z.append(-k*k)
    return sorted(z)
ev=[zeros(UP,j) for j in range(nphi)]; od=[zeros(U,j) for j in range(nphi)]
for name,L in (('even',ev),('odd',od)):
    for m in range(3):
        v=[(l[m],ph[j]) for j,l in enumerate(L) if len(l)>m]
        if len(v)>nphi*0.9:
            lo=min(v);hi=max(v); print(f"mu={mu} {name} branch {m}: min {lo[0]:.5f} (k={np.sqrt(-lo[0]):.5f}) at phi={lo[1]:.3f}; max {hi[0]:.5f} (k={np.sqrt(-hi[0]):.5f}) at phi={hi[1]:.3f}  [{len(v)} of {nphi} phases]")
