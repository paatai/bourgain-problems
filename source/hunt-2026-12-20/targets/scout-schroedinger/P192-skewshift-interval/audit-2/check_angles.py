# cross check of the angle psi with an ordinary integrator (DOP853, tolerance 1e-12) and free arcs
import numpy as np, sys
from scipy.integrate import solve_ivp
def psi(mu,S,phi):
    f=lambda s,y:[y[1],mu*np.cos(s*s+phi)*y[0],y[3],mu*np.cos(s*s+phi)*y[2]]
    r=solve_ivp(f,(0,S),[1,0,0,1],method='DOP853',rtol=1e-12,atol=1e-13).y[:,-1]
    th=S*S+phi; nu=np.sqrt(mu**2/8-.25)
    w=mu*np.sin(th)/(2*S)-mu*np.cos(th)/(4*S**3)+mu**2*np.sin(2*th)/(32*S**3)
    # Phi = - int_S^oo w: integrate exactly by asymptotic formula to O(S^-6) via further integration by parts, or numerically
    F=Phi(mu,S,th)
    out=[]
    for y,yp in ((r[0],r[1]),(r[2],r[3])):
        out.append(np.arctan2(nu*np.exp(-F)*y,S*np.exp(F)*(yp-w*y)-.5*np.exp(-F)*y)%np.pi)
    return out
from mpmath import mp,quadosc,mpf,sin,cos,inf,pi,sqrt,quad,exp,gammainc,mpc
def Phi(mu,S,th):
    # int_S^oo w ds with u=s^2: ds=du/(2 sqrt u); w = mu sin/(2 s) - mu cos/(4 s^3)+mu^2 sin2/(32 s^3); use incomplete gamma: int_{S^2}^oo e^{i(u+c)} u^{-a} du = e^{ic} i^{1-a} Gamma(1-a,-i S^2)
    c=th-S*S
    def J(a,m):  # int_{S^2}^oo e^{i m u} u^{-a} du
        return (mpc(0,1)/m)**(1-a)*gammainc(1-a,mpc(0,-m*S*S))
    I1=exp(mpc(0,c))*J(1,1); I2=exp(mpc(0,c))*J(2,1); I3=exp(mpc(0,2*c))*J(2,2)
    return -float(mu*I1.imag/4-mu*I2.real/8+mu**2*I3.imag/64)
if __name__=='__main__':
    for mu,S,be,ga in ((2,8,1.177,.0625),(3,8,2.174,.07),(4,10,.189,.05),(4.5,16,1.342,.025)):
        th=S*S+1.0; nu=np.sqrt(mu**2/8-.25)
        print('mu',mu,' Phi',Phi(mu,S,th),' leading term',-mu*np.cos(th)/(4*S*S),' c2/S^4',(0.75*mu+mu*mu/64)/S**4)
        n=int(sys.argv[1]) if len(sys.argv)>1 else 120
        D=[]
        for ph in np.arange(n)*2*np.pi/n:
            for x in psi(mu,S,ph):
                y=(x-be)/np.pi; y-=np.rint(y); D.append(y*np.pi)
        D=np.array(D); print('   dist to beta: nearest from above %.5f, nearest from below %.5f; claimed gamma %.4f'%(D[D>0].min(),-D[D<0].max(),ga))
