# Numerical illustration (not a proof): finite boxes, random V uniform on [0,1]*W; smallest singular value of the matrix (|psi_j(x)|^2)_{j,x}
# for all eigenfunctions, and smallest |psi_j(x)|; for comparison V = 0 on a path (squares of E and -E agree: singular matrix).
import numpy as np
rng=np.random.default_rng(1)
def H(dims,V):
    N=int(np.prod(dims)); idx=np.arange(N).reshape(dims); A=np.zeros((N,N))
    for ax in range(len(dims)):
        a=np.take(idx,range(dims[ax]-1),axis=ax).ravel(); b=np.take(idx,range(1,dims[ax]),axis=ax).ravel()
        A[a,b]=1; A[b,a]=1
    return A+np.diag(V)
for dims,W in [((12,),1.0),((12,),6.0),((5,5),1.0),((5,5),10.0),((3,3,3),4.0)]:
    N=int(np.prod(dims)); V=W*rng.random(N); E,U=np.linalg.eigh(H(dims,V)); M=(U**2).T
    print(dims,"W=%g"%W,"min singular value of (|psi_j(x)|^2): %.2e"%np.linalg.svd(M,compute_uv=False)[-1],"min |psi_j(x)|: %.2e"%np.abs(U).min())
E,U=np.linalg.eigh(H((12,),np.zeros(12))); print("(12,) V=0: min singular value %.2e"%np.linalg.svd((U**2).T,compute_uv=False)[-1])
