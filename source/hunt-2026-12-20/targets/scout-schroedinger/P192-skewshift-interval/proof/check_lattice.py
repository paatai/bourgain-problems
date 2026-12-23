"""Sanity check (floating point, not part of the proof): alpha=P/Q close to p/q, lam=(9 pi/2) sqrt(q) |alpha-p/q|.
For one x with period N and all y on a grid: bands of the N-periodic operator Delta+lam cos(2pi(y+nx+n(n-1)alpha/2)).
k = 2 q |alpha-p/q| N = number of bands below the predicted gap.  Prints (top of band k +2)/(pi eps), (bottom of band k+1 +2)/(pi eps).
Prediction for eps -> 0: max over y -> -0.07969, min over y -> -0.07098; the theorem excludes [-0.077,-0.073]."""
import numpy as np, sys
from fractions import Fraction as Fr
def run(P,Q,p,q,Ny):
    al=Fr(P,Q);eps=al-Fr(p,q);N=Q
    t=(Fr(N*(N-1),2)*al)%1;x=(-t/N)%1                      # N x + N(N-1)/2 alpha integer and N alpha integer: period N
    k=2*q*abs(eps)*N;assert k.denominator==1;k=int(k)
    ph=np.array([float((i*x+Fr(i*(i-1),2)*al)%1) for i in range(N)]);e=abs(float(eps));lam=4.5*np.pi*np.sqrt(q)*e
    top=[];bot=[]
    for y in np.arange(Ny)/Ny:
        H=np.diag(lam*np.cos(2*np.pi*(y+ph)))+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1);E=[]
        for s in (1,-1):
            G=H.copy();G[0,-1]+=s;G[-1,0]+=s;E.append(np.linalg.eigvalsh(G)[k-1:k+1])
        top.append(max(E[0][0],E[1][0]));bot.append(min(E[0][1],E[1][1]))
    f=lambda z:(z+2)/(np.pi*e)
    print(f"alpha={P}/{Q}, p/q={p}/{q}, q^2|alpha-p/q|={q*q*e:.5f}, x={x}, lam={lam:.6f}, k={k}, {Ny} values of y: max top band k: {f(max(top)):.5f}, min bottom band k+1: {f(min(bot)):.5f}",flush=True)
if __name__=='__main__':
    run(1,401,0,1,60);run(1,601,0,1,60);run(401,801,1,2,50);run(267,800,1,3,50);run(134,401,1,3,50);run(1,1601,0,1,40);run(1201,2401,1,2,24)
