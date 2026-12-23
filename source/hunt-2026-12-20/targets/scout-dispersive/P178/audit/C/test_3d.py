# functional test of num3d.py: gradient, preconditioner, straight line energy
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, num3d as N, time
rng=np.random.default_rng(0); A=N.Cube(15,.3); u=.3*(rng.normal(size=(17,)*3)+1j*rng.normal(size=(17,)*3)); d=np.zeros_like(u); d[N.I]=.1*(rng.normal(size=(15,)*3)+1j*rng.normal(size=(15,)*3)); t=1e-5
g=A.lap(u)-u[N.I]*(1-abs(u[N.I])**2)/A.eps**2
print("dE num",(A.energy(u+t*d)-A.energy(u-t*d))/(2*t),"dE grad",A.h**3*np.sum((g.conj()*d[N.I]).real))
r=rng.normal(size=(15,)*3)+0j; v=np.zeros_like(u); v[N.I]=A.prec(r,2.); print("prec residual",abs(A.lap(v)+2*v[N.I]-r).max())
A=N.Cube(47,.13); X,Y,Z=np.meshgrid(A.x,A.x,A.x,indexing='ij'); w=X+.01+1j*(Y+.007); g=w/abs(w); t0=time.time(); u,E,it=A.solve(g,g.copy(),500,1e-6,60); print("line: E/length",E/2,"it",it,"time per it",(time.time()-t0)/it)
