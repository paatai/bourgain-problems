import sys, numpy as np
from math import floor, log
from asymptotic import fl, O, kappa_min, eta_neg
def parts(rho, nt=6000, tmin=2e-4):
    m = (1-rho)/2
    ts = np.linspace(tmin, 2.0, nt); dt = ts[1]-ts[0]
    I1s=I1l=A0=VK=ET=0.0
    for t in ts:
        kap = kappa_min(rho, t)
        vaM = fl((1+rho)/t) - fl(m/t) - fl((1+rho)/2/t)
        if t <= m:
            I1s += (vaM-kap)*dt
            va0 = fl(2/t) - fl(1/t) - fl((1-rho)/t)
            vK = fl(m/t) + O(2*m, t) + fl((rho+m)/t) - fl(rho/t) + O(2*rho+2*m, t) - O(2*rho, t) - 2*(O(2*rho+4*m, t) - O(2*rho, t))
            A0 += 2*(va0-kap)*dt; VK += vK*dt; ET += eta_neg(rho,t)*dt
        else:
            I1l += (vaM-kap)*dt
    return I1s, I1l, A0, VK, ET
for rho in [float(z) for z in sys.argv[1].split(',')]:
    I1s,I1l,A0,VK,ET = parts(rho, nt=int(sys.argv[2]))
    print(f"rho={rho:.3f} I1(t<=m)={I1s:.4f} I1(t>m)={I1l:.4f} | 2(a0/kap)={A0:.4f} K={VK:.4f} -eta={ET:.4f} | I1-I2={I1s+I1l-A0-VK-ET:+.4f}", flush=True)
