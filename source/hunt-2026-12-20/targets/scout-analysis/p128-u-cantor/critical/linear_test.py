"""Linearised system for the critical case (heuristic, not part of any proof).
Unknown: mass redistribution u_l between the two halves of the arc I_l (one per gap); data: conjugate function at the saddle w_l = x_l + i*tau*2^-j.
Periodic model on R/Z, generations 1..J, gaps infinitesimal. Prints the norm of the inverse on l^infty and the smallest singular value."""
import numpy as np
def conj_part(w,a,b):   # conjugate function (up to a real constant) of 1_(a,b), normalised to mean 0 over the period at Im w = infinity
    return -(1/np.pi)*np.log(np.abs(np.sin(np.pi*(w-b))/np.sin(np.pi*(w-a))))
def system(J,tau):
    xs=[];gen=[]
    for j in range(1,J+1):
        for m in range(2**(j-1)):
            xs.append((2*m+1)/2**j);gen.append(j)
    xs=np.array(xs);gen=np.array(gen);h=2.0**(-gen)
    w=xs+1j*tau*h
    W=w[:,None];X=xs[None,:];H=h[None,:]
    return conj_part(W,X-H,X)-conj_part(W,X,X+H),gen
if __name__=='__main__':
    for tau in (0.2,0.35,0.5,0.7,1.0,1.4):
        out=[]
        for J in range(2,10):
            A,g=system(J,tau)
            B=np.linalg.inv(A)
            out.append('%8.2f'%np.abs(B).sum(1).max())
        print('tau=%.2f  ||A^-1||_inf for J=2..9:'%tau,' '.join(out))
