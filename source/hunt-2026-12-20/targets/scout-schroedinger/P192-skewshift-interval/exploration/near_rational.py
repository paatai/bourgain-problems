"""alpha=p/q+eps, eps=1/(q*M): lattice operator Delta+lam*cos(2pi(y+nx+n(n-1)alpha/2)), lam=mu0*sqrt(q)*eps.
Number of states below the gap: 2 per resonance; resonances per unit length q*eps."""
import numpy as np, sys
from fractions import Fraction as Fr
p,q,M,mu0,Ny=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
eps=Fr(1,q*M);al=Fr(p,q)+eps;P,Q=al.numerator,al.denominator
# choose x with period N=Q: N x + N(N-1)/2 al integer
N=Q;t=(Fr(N*(N-1),2)*al)%1;x=(-t/N)%1
assert (N*x+Fr(N*(N-1),2)*al).denominator==1
k=2*q*eps*N;assert k.denominator==1;k=int(k)
den=(x.denominator*2*Q)
n=np.arange(N);ph=np.array([float((i*x+Fr(i*(i-1),2)*al)%1) for i in range(N)])
lam=mu0*np.sqrt(q)*float(eps);e=float(eps);top=[];bot=[]
for y in np.arange(Ny)/Ny:
    V=lam*np.cos(2*np.pi*(y+ph));H=np.diag(V)+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1);E=[]
    for s in (1,-1):
        G=H.copy();G[0,-1]+=s;G[-1,0]+=s;E.append(np.linalg.eigvalsh(G)[k-1:k+1])
    top.append(max(E[0][0],E[1][0]));bot.append(min(E[0][1],E[1][1]))
top=np.array(top);bot=np.array(bot)
print(f"alpha={P}/{Q}={p}/{q}+1/{q*M}  q^2 eps={q*q*e:.5f} x={x} N={N} k={k} lam={lam:.6f}: (max top+2)/eps={(top.max()+2)/e:.4f} y={top.argmax()/Ny:.3f}  (min bottom+2)/eps={(bot.min()+2)/e:.4f} y={bot.argmin()/Ny:.3f}  gap/eps={(bot.min()-top.max())/e:.4f}",flush=True)
