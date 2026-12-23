"""Check of the explicit cell function of THEOREM-F.md (numerical test of the formulas, not a proof).
p(w)=P(s(w)), s=-(u-sqrt(u^2-1)), u=tan(pi w)/tan(pi e/2), P(s)=cos(T*L(r s))/cosh(2T*atan(r*sigma)), T=2D/pi, L(s)=log((1+s)/(1-s))."""
import numpy as np
def make(e,D):
    tau=np.tan(np.pi*e/2); sigma=np.tan(np.pi*e/4); T=2*D/np.pi
    r=1.0
    for q in range(1,60):
        r=1-2.0**(-q)
        if np.cosh(2*T*np.arctan(r*sigma))>=0.25*np.exp(e*D): break
    def s(w):
        u=np.tan(np.pi*w)/tau
        # branch with |s|<1; on the slit take the limit from Im w>0
        rt=np.sqrt(u-1+0j)*np.sqrt(u+1+0j)
        a=-(u-rt); b=-(u+rt)
        return np.where(np.abs(a)<=np.abs(b),a,b)
    def P(z): return np.cos(T*np.log((1+r*z)/(1-r*z)))/np.cosh(2*T*np.arctan(r*sigma))
    return (lambda w:P(s(w))),r
for e,D in [(0.5,3),(0.3,6),(0.2,10),(0.1,20),(0.05,40)]:
    p,r=make(e,D)
    y=1e-9
    x=np.linspace(-.5,.5,400001)
    v=p(x+1j*y)
    R=np.abs(x)>=e/2+1e-6; G=~R
    print('e=%g D=%g r=%.6f'%(e,D,r),'p(i inf)=%.6f%+.1ei'%(p(np.array([6j]))[0].real,p(np.array([6j]))[0].imag),
      'sup_R|p|/(4e^{-eD})=%.3f'%(np.abs(v[R]).max()/(4*np.exp(-e*D))),'sup|p|/(4e^{(1-e)D})=%.3f'%(np.abs(v).max()/(4*np.exp((1-e)*D))),
      'max|Im p| on R=%.1e'%np.abs(v[R].imag).max(),'int Im p=%.1e'%(np.trapezoid(v.imag,x)),'odd: %.1e'%np.abs(v.imag+v.imag[::-1]).max())
    # mean value: int_0^1 p(x+iy)dx = p(i inf)=1 on a line Im w=0.05
    xx=np.linspace(0,1,20001)[:-1]; print('    mean of p on Im w=0.05: ',np.mean(p(xx+0.05j)))
