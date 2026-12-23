# Audit of Lemma 2, Step 2: even and odd solution of f''=(v+k^2)f, v=mu sin(s^2+i tau), along the curve of the text.
import numpy as np
from scipy.integrate import solve_ivp, quad
def run(mu,k,tau,par,Tmax=40):
    s1=np.sqrt(tau)
    g0=[1,0] if par=='even' else [0,1]
    f1=lambda s,y:[y[1],(mu*np.sinh(tau-s*s)-1j*k*k)*y[0],abs(y[1])**2,abs(y[0])**2]
    so=solve_ivp(f1,(0,s1),np.array(g0+[0,0],complex),rtol=1e-11,atol=1e-14*0+1e-13,method='DOP853')
    g,gp,I1,I0=so.y[:,-1]; B=gp*np.conj(g)
    f=g; fp=np.exp(1j*np.pi/4)*gp      # f'(e^{-i pi/4} sigma) = e^{i pi/4} g'(sigma)
    sc=abs(f)+abs(fp); 
    ck=min(1,k*k/2)/np.sqrt(2)
    r1=(B.real-I1.real)/sc**2, (-B.imag-k*k*I0.real)/sc**2, ((fp*np.conj(f)).real-ck*abs(f)**2)/sc**2
    # second part: s(t)=sqrt(t-i tau); w(t)=-int_t^inf mu sin r /(2 s(r)) dr ; w'=mu sin t/(2 s)
    S=lambda t: np.sqrt(t-1j*tau)
    X=t0=4000.0
    # w at large X by the asymptotic series: int_X^inf sin r r^(-1/2)-type; integrate by parts 6 times
    def tail(X):
        # int_X^inf e^{ir}(r-i tau)^(-1/2) dr = e^{iX} sum_m i^{m+1} (d/dX)^m (X-i tau)^(-1/2)
        out=[]
        for sg in (1,-1):
            tot=0; c=1; a=-0.5; p=(X-1j*tau)**(-0.5)
            for m in range(8):
                tot+=(1j*sg)**(m+1)*p; p=p*(a-m)/(X-1j*tau)
            out.append(np.exp(1j*sg*X)*tot)
        return (out[0]-out[1])/(2j)
    wX=-mu/2*tail(X)
    so=solve_ivp(lambda t,y:[mu*np.sin(t)/(2*S(t))],(X,0),[wX],rtol=1e-10,atol=1e-12,method='DOP853',max_step=0.5)
    w0=so.y[0,-1]
    f2=lambda t,y:[y[1]/(2*S(t)),(mu*np.sin(t)+k*k)*y[0]/(2*S(t)),mu*np.sin(t)/(2*S(t))]
    te=np.linspace(0,Tmax,4000)
    so=solve_ivp(f2,(0,Tmax),np.array([f/sc,fp/sc,w0],complex),t_eval=te,rtol=1e-11,atol=1e-13,method='DOP853')
    F=((so.y[1]-so.y[2]*so.y[0])*np.conj(so.y[0])).real
    wm=np.max(np.abs(so.y[2])); dF=np.diff(F)
    return r1,abs(w0),wm,F[0],F[-1],dF.min()
for mu in (0.5,2,4.5):
    for k in (0.1,0.5,1.6):
        for tau in (4,25,100):
            for par in ('even','odd'):
                (a,b,c),w0,wm,F0,FT,dm=run(mu,k,tau,par,20 if k>1 else 40)
                ck=min(1,k*k/2)/np.sqrt(2)
                cond=(np.sqrt(2)*wm<=k) and (w0<=ck/2)
                print(f"mu={mu} k={k} tau={tau:3d} {par:4s}: Re B - int|g'|^2 >=0: {a:+.2e}; -Im B - k^2 int|g|^2 = {b:+.1e}; (5.2) margin {c:+.2e}; |w(0)|={w0:.3f} max|w|={wm:.3f}; tau large enough: {cond}; F(0)={F0:.3e} F(T)={FT:.3e} min dF={dm:+.1e}")
