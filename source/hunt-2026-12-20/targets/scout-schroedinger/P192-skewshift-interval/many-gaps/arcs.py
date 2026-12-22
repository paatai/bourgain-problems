"""floating point: phases psi(S) - nu log S (mod pi) of the even/odd zero energy solutions, with the exact transformation of the text"""
import numpy as np, sys
def sol(mu,P,S):
    n=len(P); u=np.vstack([np.ones(n),np.zeros(n)]); du=np.vstack([np.zeros(n),np.ones(n)]); s=0.0
    f=lambda s,u: mu*np.cos(s*s+P)*u
    while s<S-1e-12:
        h=min(0.02/(1+0.3*s),S-s)
        k1u=du; k1v=f(s,u)
        k2u=du+h/2*k1v; k2v=f(s+h/2,u+h/2*k1u)
        k3u=du+h/2*k2v; k3v=f(s+h/2,u+h/2*k2u)
        k4u=du+h*k3v; k4v=f(s+h,u+h*k3u)
        u=u+h/6*(k1u+2*k2u+2*k3u+k4u); du=du+h/6*(k1v+2*k2v+2*k3v+k4v); s+=h
    return u,du
def psi(mu,P,S):
    nu=np.sqrt(mu*mu/8-0.25); u,du=sol(mu,P,S); th=S*S+P
    w=mu*np.sin(th)/(2*S)-mu*np.cos(th)/(4*S**3)+mu**2*np.sin(2*th)/(32*S**3)
    Phi=-mu*np.cos(th)/(4*S*S)
    g=np.exp(-Phi)*u; Pp=np.exp(Phi)*(du-w*u)
    x1=g/np.sqrt(S); x2=(S*Pp-g/2)/np.sqrt(S)
    return (np.arctan2(nu*x1,x2)-nu*np.log(S))%np.pi, nu
def ES(mu,S):
    nu=np.sqrt(mu*mu/8-0.25)
    s=np.exp(np.linspace(np.log(S),np.log(S)+12,200001))
    Cr=0.75*mu+7*mu**2/32+4/(3*np.sqrt(3))*mu**3/32
    Ph=mu/(4*s**2)+(0.75*mu+mu**2/64)/s**4
    A=np.exp(2*Ph)-1
    e=(A*mu**2/8+np.exp(2*Ph)*(Cr/s**2+(mu/4+mu**2/32)**2/s**4))/nu
    t=np.log(s); return np.trapezoid(e,t)
if __name__=='__main__':
    ph=np.linspace(0,2*np.pi,1441)
    for mu in [2.0,2.1,2.2,2.25,2.3,2.4,2.5,2.6,2.75,3.0,3.5,4.0]:
        out=[]
        for S in [6.,8.,10.,20.]:
            d,nu=psi(mu,ph,S)
            a=np.sort(d.ravel()); g=np.diff(np.r_[a,a[0]+np.pi]); i=np.argmax(g)
            out.append((S,round(g[i]/2,4),round(((a[i]+g[i]/2)%np.pi),4),round(ES(mu,S),4)))
        print(mu,round(nu,4),out,flush=True)
