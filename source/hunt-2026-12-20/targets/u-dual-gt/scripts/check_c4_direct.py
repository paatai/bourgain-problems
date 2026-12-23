"""Direct test (not a proof) of Lemma 8, (4.6) and Steps 1, 2 of the paper in its present form (periodic C^1 phase), n = 2.
Simplification: only the two vectors (1,1), (1,-1) are used instead of all 16 (enough for Lemma 3 when n = 2), so B = 2, and N is small.
The partial sums are taken from the sorted list of all frequencies of Phi_j, not from the formulas in the proofs.
L is the largest integer <= 60 with X_L <= 1/max|Phi_j^(k)|."""
import numpy as np
rng=np.random.default_rng(3)
e=lambda x:np.exp(2j*np.pi*x)
Q=2**20                                   # test points t = a/Q, so that all phases can be reduced mod 1 exactly

def sigma(y):
    y=(np.asarray(y)+0.25)%1.0-0.25
    return np.where(y<=0.25,0.5*y*y,1/16-0.5*(y-0.5)**2)

def hhat(lam,R):
    m=2**int(np.ceil(np.log2(64*(abs(lam)+R))))
    return (np.fft.fft(e(lam*sigma(np.arange(m)/m)))/m)[np.arange(-(R-1),R)%m]

def anorm(c1,c2): return np.abs(np.convolve(c1,c2)).sum()
conj=lambda c:np.conj(c[::-1])            # coefficients of the complex conjugate function

def kernel(L):
    m=2**14; t=np.arange(m)/m
    D=1+2*np.cos(2*np.pi*np.outer(t,np.arange(1,L+1))).sum(1); X=np.abs(D).mean()
    kk=np.arange(-2*L+1,2*L); sg=(np.fft.fft(np.sign(D))/m)[kk%m]
    V=2*np.maximum(1-np.abs(kk)/(2*L),0)-np.maximum(1-np.abs(kk)/L,0)
    chi=V*sg/3
    return X,kk,chi,(chi*(np.abs(kk)<=L)/X).sum().real

V=[(1,1),(1,-1)]; n=2; B=2
for N in (64,100,144):
    R=6*N; W=2*n*R; w=[W**(B-1-i) for i in range(B)]; S=n*R*W**B; m=[S,3*S]
    k=np.arange(-(R-1),R); fejer=1-np.abs(k)/R
    eta={s:hhat(s*N,R)*fejer for s in (1,-1)}
    Phi=[]
    for j in range(n):
        c=np.outer(eta[V[0][j]],eta[V[1][j]]).ravel()
        fr=(m[j]+k[:,None]*w[0]+k[None,:]*w[1]).ravel()
        assert np.all(np.diff(fr)>0)      # lexicographic order = order of the frequencies, no repetition
        Phi.append((fr,c))
    cmax=max(np.abs(c).max() for _,c in Phi); l2=min((np.abs(c)**2).sum() for _,c in Phi)
    L=1
    while L<60 and kernel(L+1)[0]<=1/cmax: L+=1
    X,kk,chi,chiH=kernel(L); M=4*L
    pPhi=pchi=pf=0.0
    for a in np.concatenate([[0],rng.integers(0,Q//50,3),rng.integers(0,Q,6)]):
        a=int(a); chit=np.cumsum(chi*e(kk*a/Q)); pchi=max(pchi,np.abs(chit).max())
        for fr,c in Phi:
            z=c*e(((fr%Q)*((M*a)%Q)%Q)/Q)
            cs=np.concatenate([[0],np.cumsum(z)]); pPhi=max(pPhi,np.abs(cs).max())
            for q in range(0,len(kk),7): pf=max(pf,np.abs(chit[-1]*cs[:-1]+z*chit[q]).max())
    A2=max(anorm(eta[V[0][0]],x(eta[V[0][1]]))*anorm(eta[V[1][0]],x(eta[V[1][1]])) for x in (lambda c:c,conj))
    print(f"N={N} R={R} L={L} X={X:.3f}: X*max|Phi^|={X*cmax:.3f} (<=1), int|Phi|^2={l2:.4f} (>=0.9), partial sums of Phi_j {pPhi:.3f} (<=11), "
          f"of chi {pchi:.3f} (<=5X={5*X:.1f}), of f_j {pf:.3f} (<=16), int chi H={chiH:.6f} (1/3), ||Phi^b||_A/N^(1/2)={A2/N**.5:.3f}",flush=True)
