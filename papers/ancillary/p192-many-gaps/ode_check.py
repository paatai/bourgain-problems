"""Floating point cross-check of Proposition 5, not a proof: the angles psi_+-^(0)(S) for 210 phases phi, computed with another
integrator (scipy, DOP853), and their smallest distance to BETA modulo pi.  It must be larger than GAMMA."""
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1)
for mu,S,beta,gamma in [(2.,8.,1.177,1/16),(3.,8.,2.174,.07),(4.,10.,.189,.05),(4.5,16.,1.342,.025)]:
    nu=np.sqrt(mu*mu/8-.25); m=9.; 
    for phi in np.r_[rng.uniform(0,2*np.pi,150),np.linspace(3.9,4.9,60)]:
        sol=solve_ivp(lambda s,Y:[Y[1],mu*np.cos(s*s+phi)*Y[0],Y[3],mu*np.cos(s*s+phi)*Y[2]],(0,S),[1,0,0,1],method='DOP853',rtol=1e-11,atol=1e-12)
        a,b,c,d=sol.y[:,-1]; th=S*S+phi
        w=mu*np.sin(th)/(2*S)-mu*np.cos(th)/(4*S**3)+mu**2*np.sin(2*th)/(32*S**3); Phi=-mu*np.cos(th)/(4*S*S)
        for y,dy in ((a,b),(c,d)):
            psi=np.arctan2(nu*np.exp(-Phi)*y,S*np.exp(Phi)*(dy-w*y)-np.exp(-Phi)*y/2)
            m=min(m,abs((psi-beta+np.pi/2)%np.pi-np.pi/2))
    print(mu,'smallest distance of an angle to BETA mod pi:',round(m,4),' GAMMA =',gamma)
