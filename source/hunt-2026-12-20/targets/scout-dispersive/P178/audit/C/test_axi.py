# functional test of numaxi.py: gradient against finite differences, preconditioner, known energy of a straight line
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, numaxi as N
rng=np.random.default_rng(0)
for nw in (0,1):
    A=N.Axi(24,48,.1,nw); R,Z=np.meshgrid(A.r,A.z,indexing='ij'); u=(rng.normal(size=R.shape)+1j*rng.normal(size=R.shape))*.3; d=np.zeros_like(u); d[:-1,1:-1]=(rng.normal(size=(24,47))+1j*rng.normal(size=(24,47)))*.1
    W=A.r[:-1,None]*A.h*A.hz; g=A.grad(u); t=1e-5
    print("n=",nw,"dE num",(A.energy(u+t*d)-A.energy(u-t*d))/(2*t),"dE grad",np.sum(W*(g.conj()*d[:-1,1:-1]).real))
    lin=lambda f: A.grad(f)+f[:-1,1:-1]*(1-abs(f[:-1,1:-1])**2)/A.eps**2
    v=np.zeros_like(u); rhs=rng.normal(size=(24,47))+0j; v[:-1,1:-1]=A.prec(rhs,3.0); print("prec residual",abs(lin(v)+3*v[:-1,1:-1]-rhs).max())
    # ball integral of 1: volume
A=N.Axi(80,160,.04,1); RR,ZZ=np.meshgrid(A.r[:-1],A.z[1:-1],indexing='ij'); vol=2*A.h*A.hz*RR
for a,b,t in ((0,0,.5),(.3,.1,.25),(.5,-.2,.4)):
    s2=RR**2+a*a+(ZZ-b)**2; den=np.maximum(2*RR*a,1e-14); print("ball volume quotient",np.sum(vol*np.arccos(np.clip((s2-t*t)/den,-1,1)))/(4*np.pi/3*t**3))
R,Z=np.meshgrid(A.r,A.z,indexing='ij'); cut=R/np.sqrt(R*R+2*A.eps**2); g=cut.astype(complex); u,E,it=A.solve(g,g.copy()); print("straight line: E/length =",2*np.pi*E/2,"  pi log(1/eps)+const: ",np.pi*np.log(1/A.eps),"it",it)
