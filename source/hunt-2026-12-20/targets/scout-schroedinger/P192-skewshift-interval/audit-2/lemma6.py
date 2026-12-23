import numpy as np, subprocess
from mpmath import mp,besselk,mpf,mpc,diff,loggamma
from check_angles import Phi
mp.dps=20
def lim(nu,z): K=besselk(1j*nu,z).real; dK=(-(besselk(1j*nu-1,z)+besselk(1j*nu+1,z))/2).real; return float(mp.atan2(nu*K,z*dK))
for mu,S,be in ((2,8,1.177),(3,8,2.174),(4,10,.189),(4.5,16,1.342)):
    nu=np.sqrt(mu**2/8-.25); g0=float(loggamma(1+1j*nu).imag)
    ks=[np.exp((be+g0-m*np.pi)/nu)*2/S for m in range(0,5)]
    print('mu=%g nu=%.6f e^(2 pi/nu)=%.4f  centres -k_j^2 from the Bessel formula: %s'%(mu,nu,np.exp(2*np.pi/nu),' '.join('%.3e'%(-k*k) for k in ks)))
    for k in (0.1,0.05,0.025,0.0125,0.00625):
        D=[]
        for l in subprocess.run(['./dec',str(mu),str(S),str(k),'8'],capture_output=True,text=True).stdout.split('\n')[:-1]:
            ph,y,p=map(float,l.split()); th=S*S+ph; F=Phi(mu,S,th)
            w=mu*np.sin(th)/(2*S)-mu*np.cos(th)/(4*S**3)+mu**2*np.sin(2*th)/(32*S**3)
            x=(np.arctan2(nu*np.exp(-F)*y,S*np.exp(F)*(p-w*y)-.5*np.exp(-F)*y)-lim(nu,k*S))/np.pi; D.append((x-np.rint(x))*np.pi)
        print('   k=%.5f  psi_dec minus Bessel angle: min %.6f max %.6f'%(k,min(D),max(D)),flush=True)
