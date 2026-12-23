import sys, numpy as np
sys.path.insert(0,'.')
import growth3_checks as g
def free(J,eta,m):
    A=np.zeros((J+1,J+1)); 
    for j in range(J): A[j,j+1]=A[j+1,j]=1
    w,V=np.linalg.eigh(A); z=V@(np.exp(-1j*w*m*J/40)*V[0])
    return (np.arange(J+1)*abs(z)**2).sum()
for J in (20,40): print("free chain J=%d"%J,[round(free(J,0,m),6) for m in range(1,6)])
def run(q,J,eta,steps):
    S=g.Resonant(q,J); a=np.zeros(S.n,complex); a[0]=eta; a[J+1:]=1; gam=g.gamma(q,J); r0=S.rhs(a)
    om=np.full(S.n,(r0[J+1]/a[J+1]).real); om[:J+1]=(r0[0]/a[0]).real
    F=lambda x:-1j*(S.rhs(x)-om*x); T=J/(8*gam); h=T/steps; L=[]
    for i in range(steps):
        k1=F(a);k2=F(a+h/2*k1);k3=F(a+h/2*k2);k4=F(a+h*k3); a=a+h/6*(k1+2*k2+2*k3+k4)
        if (i+1)%(steps//5)==0: L.append(round(float((np.arange(J+1)*abs(a[:J+1])**2).sum()/eta**2),6))
    return L
for q,J,c,st in [(2,20,0.1,400),(3,20,0.1,400),(2,20,0.5,400),(3,20,0.5,400),(2,20,2.0,600),(3,20,2.0,600)]:
    print("q=%d J=%d eta=%g/J"%(q,J,c),run(q,J,c/J,st))
