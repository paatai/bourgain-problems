# Prediction of Remark 10: l*L - s^2/4 = - sum_k (1/k) J_{2k}(2ks) cos(k beta) with
# beta = 2 phi_0 - pi + 2 arg b_T + 2(chi_2+chi_3) - chi',  chi' = -2 pi r k/q - 2 pi rho^2/(q^2 eps),
# 2(chi_2+chi_3) = -(s^2/2pi) log( sin(2 pi rho)/(pi T q sqrt(eps)) )   (from (3.3), windows |t| <= T)
import sys, numpy as np
from scipy.special import jv
from scipy.integrate import solve_ivp
def argb(s,T):
    # w1' = (is/2) e^{-i pi t^2} w2, w2' = -(is/2) e^{i pi t^2} w1, w(-T) = (0,1): b_T = w1(T); a_T-bar = w2(T)
    f=lambda t,w:[0.5j*s*np.exp(-1j*np.pi*t*t)*w[1],-0.5j*s*np.exp(1j*np.pi*t*t)*w[0]]
    r=solve_ivp(f,(-T,T),np.array([0,1],dtype=complex),method='DOP853',rtol=1e-11,atol=1e-11)
    b,a=r.y[0,-1],r.y[1,-1]; return np.angle(b),2*np.log(abs(a))
def phase(s,T): b,la=argb(s,T); return b,la
def F(s,b): k=np.arange(1,4001); return -np.sum(jv(2*k,2*k*s)*np.cos(np.outer(np.atleast_1d(b),k))/k,axis=1)
def beta(q,rho,rk,s,eps,cb): return 2*np.angle(1+1j)-np.pi+cb-(s*s/(2*np.pi))*np.log(np.sin(2*np.pi*rho)/(np.pi*q*np.sqrt(eps)))+2*np.pi*rk/q+2*np.pi*rho**2/(q*q*eps)
_c={}
def cb(s):
    # limit T -> infinity of 2 arg b_T + (s^2/2 pi) log T, averaged over a few T to suppress the O(1/T) oscillation
    if s in _c: return _c[s]
    vals=[]; las=[]
    for T in np.linspace(20,21,9)[:-1]+0.0:
        b,la=argb(s,T); vals.append(np.exp(1j*(2*b+(s*s/(2*np.pi))*np.log(T)))); las.append(la)
    z=np.mean(vals); _c[s]=(np.angle(z),abs(z),np.mean(las)); return _c[s]
if __name__=='__main__':
    for s in (12.96,12.17,20.81,21.6): print(s,'2 arg b_T + (s^2/2pi) log T ->',cb(s),' s^2/4 =',s*s/4,' J_2(2s) =',jv(2,2*s))
