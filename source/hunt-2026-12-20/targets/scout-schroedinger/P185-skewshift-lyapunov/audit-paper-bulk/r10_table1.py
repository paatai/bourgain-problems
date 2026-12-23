# Table 1 of the paper against the prediction (5.4) of Remark 10 for the eps of the table (no fitted parameter)
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import jv
from r10_theory import F, beta
def cbT(s,Ts=(12.03,12.11,12.17,12.24,12.31,12.38)):
    # 2 arg b_T + (s^2/2pi) log T for a few T; the O(1/T) oscillation is averaged
    v=[]
    for T in Ts:
        f=lambda t,w:[0.5j*s*np.exp(-1j*np.pi*t*t)*w[1],-0.5j*s*np.exp(1j*np.pi*t*t)*w[0]]
        r=solve_ivp(f,(-T,T),np.array([0,1],dtype=complex),method='DOP853',rtol=1e-10,atol=1e-10); v.append(np.exp(1j*(2*np.angle(r.y[0,-1])+(s*s/(2*np.pi))*np.log(T))))
    z=np.mean(v); return np.angle(z),abs(z)
rows=[(0,1,.15),(0,1,.25),(0,1,.35),(0,1,.42),(1,2,.17),(1,2,.30),(1,2,.41),(1,3,.21),(1,3,.27),(1,3,.38),(2,5,.22),(2,5,.34)]
tab={30:[273.13,112.57,70.84,59.92,217.01,85.87,61.05,149.86,100.01,65.15,138.34,73.06],70:[1485.93,613.06,385.73,326.36,1182.24,467.63,332.16,815.66,544.17,354.30,752.91,398.81]}
se={30:[.06,.06,.10,.08,.04,.07,.14,.07,.05,.04,.03,.02],70:[.13,.17,.12,.15,.12,.13,.06,.07,.09,.11,.23,.07]}
for A,eps in ((30,1e-7),(70,1e-8)):
    print('A=%d eps=%g'%(A,eps)); print(' p/q  E      s      l L - s^2/4 (s.e.)  predicted  bound 3/(2 sqrt s)  coherence of the T-average')
    for i,(p,q,t) in enumerate(rows):
        s=A/(2*np.sin(np.pi*t)); m=int(round(q*t)); d=q*t-m; k,rho=(m,d) if d>0 else (-m,-d); r=[x for x in range(q) if (p*x-k)%q==0][0]
        z,co=cbT(s); b=beta(q,rho,r*k,s,eps,z)%(2*np.pi); f=F(s,b)[0]; dev=tab[A][i]-s*s/4
        print(' %d/%d %.3f %6.2f  %+.2f (%.2f)      %+.3f     %.3f   %.2f'%(p,q,2*np.cos(np.pi*t),s,dev,se[A][i],f,1.5/np.sqrt(s),co))
