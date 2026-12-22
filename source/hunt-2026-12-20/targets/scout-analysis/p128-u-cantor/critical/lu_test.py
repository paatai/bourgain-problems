"""NO CLAIM. Model of the critical case (scaling limit, gaps negligible): v=sum_I u_I h_I (Haar functions, sup norm 1),
conditions: conjugate Poisson extension at w_I=c_I+i*tau*|I| (periodic, circle of length 1). A[I',I]=tilde h_I(w_I').
Greedy rounding (conditions only mod pi, order: generation by generation from the top) works if A=L*U', L block lower
triangular with bounded inverse of the diagonal blocks, and ||U'^{-1}||_infty bounded uniformly in the number of generations."""
import numpy as np, sys
def arcs(n):
    return [(j,k) for j in range(n) for k in range(2**j)]
def mat(n,tau,periodic=True):
    A=arcs(n); N=len(A)
    j=np.array([a[0] for a in A]); k=np.array([a[1] for a in A])
    L=2.0**(-j); c=(k+.5)*L
    w=c+1j*tau*L
    f=(lambda z:np.log(np.abs(np.sin(np.pi*z)))) if periodic else (lambda z:np.log(np.abs(z)))
    M=(f(w[:,None]-c[None,:]+L[None,:]/2)+f(w[:,None]-c[None,:]-L[None,:]/2)-2*f(w[:,None]-c[None,:]))/np.pi
    if periodic:
        # generation 0: h_I = +1 on left half, -1 on the right half of the whole circle; formula is still right
        pass
    return M,j
def blocklu(M,j):
    n=j.max()+1
    idx=[np.where(j==g)[0] for g in range(n)]
    A=M.copy(); N=len(j)
    U=np.eye(N); dinv=[]
    for g in range(n):
        D=A[np.ix_(idx[g],idx[g])]
        Di=np.linalg.inv(D); dinv.append(np.abs(Di).sum(1).max())
        rest=np.where(j>g)[0]
        if len(rest)==0: break
        U[np.ix_(idx[g],rest)]=Di@A[np.ix_(idx[g],rest)]
        A[np.ix_(rest,rest)]-=A[np.ix_(rest,idx[g])]@U[np.ix_(idx[g],rest)]
    Ui=np.linalg.inv(U)
    return np.abs(Ui).sum(1).max(),dinv,np.abs(U).sum(1).max()
if __name__=='__main__':
    for tau in [0.1,0.2,0.3,0.5,0.8,1.2]:
        r=[]
        for n in range(2,10):
            M,j=mat(n,tau)
            a,d,b=blocklu(M,j)
            r.append((a,d[-1],np.abs(np.linalg.inv(M)).sum(1).max()))
        print('tau',tau,'|U^-1|:',' '.join('%.3g'%x[0] for x in r)); print('      last |D^-1|:',' '.join('%.3g'%x[1] for x in r)); print('      |A^-1|:',' '.join('%.3g'%x[2] for x in r))
