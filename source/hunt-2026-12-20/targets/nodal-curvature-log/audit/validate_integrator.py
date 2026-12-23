import subprocess, numpy as np, math
def run(txt,tol=0.12):
    r=subprocess.run(["timeout","60","/tmp/aud257/nodal",str(tol)],input=txt,capture_output=True,text=True); return [list(map(float,l.split())) for l in r.stdout.splitlines()]
# planar tests: f = z^m - a  : total curvature pi(m-1) in the whole plane; in a disc of radius R less
for m,a in ((2,.01),(3,.001),(5,1e-4),(8,1e-6)):
    xi=np.roots([1]+[0]*(m-1)+[-a]); t=f"E {m} 0 0 1 24\n"+"".join(f"{z.real} {z.imag}\n" for z in xi)
    print("z^%d-a"%m, run(t)[0], "pi(m-1)=",math.pi*(m-1))
# sphere tests
def sph(l,c,G,tol=.12): return run(f"S {l} {G}\n"+"".join(f"{z.real} {z.imag}\n" for z in c),tol)[0]
from numpy.polynomial import legendre as L
for l in (4,8,16,30):
    c=np.zeros(l+1,complex); c[0]=1; x=L.legroots([0]*l+[1]); print("zonal",l,sph(l,c,max(4,l//2)),"exact K",2*np.pi*np.abs(x).sum(),"L",2*np.pi*np.sqrt(1-x**2).sum())
    c=np.zeros(l+1,complex); c[l]=1; print("sectorial",l,sph(l,c,max(4,l//2)),"exact K 0, L",2*np.pi*l)
rng=np.random.default_rng(3)
for l in (6,10,16):
    E=l*(l+1); ks=[];ls=[]
    for rep in range(60):
        c=np.sqrt(2)*(rng.normal(size=l+1)+1j*rng.normal(size=l+1)); c[0]=rng.normal(); r=sph(l,c,max(4,l//2)); ks.append(r[0]); ls.append(r[1])
    print("random",l,np.mean(ks),np.std(ks)/np.sqrt(len(ks)),"Kac-Rice",np.sqrt(2*E*(E-2)),"L",np.mean(ls),"exact",np.sqrt(2)*np.pi*np.sqrt(E))
# mode J (Bessel series), exact cases: plane wave cos(kx + a) (straight lines, K = 0) and J_0(k|z - z0|) (circles, K = 2 pi each); c_0 has an arbitrary imaginary part
from scipy.special import jn_zeros, jv
def bes(c,k,R,G=24,tol=.12): return run(f"J {len(c)-1} {k!r} {R!r} {G}\n"+"".join(f"{float(z.real)!r} {float(z.imag)!r}\n" for z in c),tol)[0]
for k,a in ((3.,.4),(8.,1.1),(15.,2.)):
    M=int(40+2*k); fac=np.array([(k/2)**m/math.gamma(m+1) for m in range(M+1)]); c=np.array([2*np.real(1j**m*np.exp(1j*a)) for m in range(M+1)],complex)*fac; c[0]=np.cos(a)+.7j
    xs=(np.pi/2+np.pi*np.arange(-40,40)-a)/k; xs=xs[np.abs(xs)<1]; print("plane wave k=%g"%k, bes(c,k,1.), "exact K 0, L", (2*np.sqrt(1-xs**2)).sum())
for k,z0 in ((8.,.2+.1j),(20.,-.1+.15j)):
    M=int(40+2*k); fac=np.array([(k/2)**m/math.gamma(m+1) for m in range(M+1)]); c=np.array([(1 if m==0 else 2)*jv(m,k*abs(z0))*np.exp(-1j*m*np.angle(z0)) for m in range(M+1)],complex)*fac; c[0]+=.3j
    r=jn_zeros(0,20)/k; d=abs(z0); r=r[r<1+d]; ang=2*np.arccos(np.clip((r*r+d*d-1)/(2*r*d),-1,1)); print("J_0(k|z-z0|) k=%g"%k, bes(c,k,1.), "exact K", ang.sum(), "L", (ang*r).sum())
