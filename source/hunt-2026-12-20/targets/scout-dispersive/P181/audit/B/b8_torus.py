"""Solid torus G (tube radius a=1 around a circle of radius b=3), g = exp(i theta), theta = angle in the cross-section.
g is smooth with values in S^1, so T(g)=0 and L_G(g)=0. By rotational symmetry the energy of u(r,theta) (independent of
the long angle) is 2*pi * int_D (b + r cos theta) e_eps(u). Upper bound: one vortex at p=(x0,0) in each cross-section
(profile f(rho/eps) times the canonical harmonic map of the disc). Lower bound: 2 pi (b-a) * (2D minimal energy of the disc).
Prints E/log(1/eps) and int V, to be compared with pi*(length of the vortex circle) and pi/2*(length)."""
import numpy as np
b=3.0
def energies(eps,x0,nr=1400,nt=1440):
    # polar grid around p, logarithmic in rho
    t=np.linspace(0,2*np.pi,nt,endpoint=False)
    s=np.linspace(np.log(eps/200),np.log(2.0),nr); rho=np.exp(s); ds=s[1]-s[0]
    R,T=np.meshgrid(rho,t,indexing='ij')
    x=x0+R*np.cos(T); y=R*np.sin(T); inside=(x*x+y*y<1)
    f=np.tanh(R/(1.7*eps)); fp=(1-f*f)/(1.7*eps)
    z=x+1j*y; p=x0
    # canonical harmonic map with g=e^{i theta} on |z|=1
    # phase = arg(z-p)+arg(1-pz); on |z|=1 it is theta, because (z-p)/(1-pz)=z conj(1-pz)/(1-pz) there
    dphi=1/(z-p)-p/(1-p*z)
    e=0.5*(fp**2+f**2*np.abs(dphi)**2); V=(1-f*f)**2/(4*eps**2)
    w=2*np.pi*(b+x)*R*R*ds*(2*np.pi/nt)*inside
    return (w*(e+V)).sum(),(w*V).sum()
for eps in [1e-1,1e-2,1e-3,1e-4,1e-5,1e-6]:
    best=min((energies(eps,x0,900,720)+(x0,)) for x0 in np.linspace(-0.98,0.5,38))
    L=np.log(1/eps); E,V,x0=best
    print(f"eps={eps:.0e}  x0={x0:+.2f}  E/log(1/eps)={E/L:7.3f}  pi*length={np.pi*2*np.pi*(b+x0):7.3f}  int V={V:6.3f}  pi/2*length={np.pi/2*2*np.pi*(b+x0):6.3f}  lower bound for lim E/log = 2 pi^2 (b-a) = {2*np.pi**2*(b-1):.3f}  L_G(g)=0")
