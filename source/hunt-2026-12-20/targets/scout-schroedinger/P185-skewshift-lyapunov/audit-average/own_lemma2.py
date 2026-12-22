# Audit of Theorem C: own test of the identities of Section 2 and of the three bounds of Lemma 2.
# All windows of a given length are obtained from prefix products, with (2.3) solved for the window.
import numpy as np, math, sys
rng=np.random.default_rng(7)
al={'golden':(math.sqrt(5)-1)/2,'sqrt2':math.sqrt(2)-1,'e':math.e-2,'pi':math.pi-3}
def theta_of(z):
    # z=2cos(theta), theta=theta0-i*sigma, theta0 in (0,pi), sigma>=0
    w=(z+np.sqrt(complex(z*z-4)))/2
    if abs(w)<1-1e-15: w=1/w
    th=-1j*np.log(w)              # e^{i theta}=w, |w|=e^{sigma}
    if th.real<0: w2=np.conj(w); th=-1j*np.log(w) if z.imag!=0 else -1j*np.log(w2)
    return th
def potential(a,lam,x,y,n):
    n=n.astype(np.int64); q=(n*(n-1)//2)
    # exact reduction with integers modulo 2^64
    A=int(round(a*2**64)) % 2**64
    ph=np.array([(A*int(k))%2**64 for k in q],dtype=object)
    ph=np.array([float(p)/2**64 for p in ph])
    return lam*np.cos(2*np.pi*(y+n*x+ph))
def quad(a,n):
    A=int(round(a*2**64)) % 2**64
    return np.array([float((A*(int(k)*(int(k)-1)//2))%2**64)/2**64 for k in n])

def one(qp,lam,E,t,x,y,N,Ms,chk=False):
    n=np.arange(N); z=complex(E,t); th=theta_of(z)
    assert abs(2*np.cos(th)-z)<1e-12 and th.real>0 and th.imag<=1e-15
    V=lam*np.cos(2*np.pi*(y+n*x+qp)); v=V/(2*np.sin(th))
    e=np.exp(2j*th*n)
    U=np.empty((N,2,2),complex); U[:,0,0]=1j*v; U[:,0,1]=1j*v/e; U[:,1,0]=-1j*v*e; U[:,1,1]=-1j*v
    I=np.eye(2)
    P=np.empty((N+1,2,2),complex); S=np.zeros((N+1,2,2),complex); SS=np.zeros((N+1,2,2),complex); P[0]=I
    for k in range(N):
        P[k+1]=(I+U[k])@P[k]; S[k+1]=S[k]+U[k]; SS[k+1]=SS[k]+U[k]@S[k]
    if chk:
        # transfer matrix product in the (psi(n),psi(n-1)) basis against diag(e^{i theta n})Pi
        M=I.astype(complex)
        for k in range(N): M=np.array([[z-V[k],-1],[1,0]])@M
        C=np.array([[1,1],[np.exp(-1j*th),np.exp(1j*th)]])
        lhs=np.linalg.inv(C)@M@C; rhs=np.diag([np.exp(1j*th*N),np.exp(-1j*th*N)])@P[N]
        return np.abs(lhs-rhs).max()/np.abs(rhs).max(), abs(np.linalg.det(P[N])-1)
    out=[]
    Pinv=np.linalg.inv(P)
    nm=lambda X: np.linalg.norm(X,2,axis=(1,2))
    for M in Ms:
        m=np.arange(0,N-M+1,max(1,M//16))
        s=S[m+M]-S[m]; ss=SS[m+M]-SS[m]-s@S[m]; p=P[m+M]@Pinv[m]; d=p-I-s-ss
        out.append((nm(s).max()/(lam*M**.5),nm(ss).max()/(lam**2*M),nm(d).max()/(lam**3*M**1.5) if M>1 else 0))
    return np.array(out)

print('identities: relative error of  C^-1 M_N C = diag Pi, and |det Pi - 1|')
for a in al:
    N=700; qp=quad(al[a],np.arange(N))
    for (E,t) in ((0.3,0.0),(-1.6,0.002),(1.2,0.0005)):
        print(' ',a,E,t,'%.1e %.1e'%one(qp,0.2,E,t,rng.random(),rng.random(),N,[],True))
lam=0.0271; N=4085; Ms=[4,16,64,256,1024,4085]
print('Lemma 2, lambda=%g, N=%d (=3/lambda^2), windows M=%s'%(lam,N,Ms))
print('largest values over (x,y) and windows of |S|/(lambda M^1/2), |SS|/(lambda^2 M), |D|/(lambda^3 M^3/2)')
for a in al:
    qp=quad(al[a],np.arange(N))
    for (E,t) in ((0.0,0.0),(1.75,0.0),(0.5,2.0/(N-1)),(1.75,1.0/N)):
        best=np.zeros((len(Ms),3))
        for r in range(60):
            best=np.maximum(best,one(qp,lam,E,t,rng.random(),rng.random(),N,Ms))
        print(' ',a,'E=%g t=%.2g'%(E,t),' '.join('(%.2f %.2f %.2f)'%tuple(b) for b in best)); sys.stdout.flush()
