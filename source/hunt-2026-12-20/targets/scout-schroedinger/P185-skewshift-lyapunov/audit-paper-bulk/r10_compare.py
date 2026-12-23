# compares r10_test.txt with the prediction of Remark 10 (no fitted parameter); 0/1: k=0; 1/2 with t=0.30: q kappa/pi = 0.6 = 1-0.4
import numpy as np, re, sys
from r10_theory import *
rows=[]; cur=None
for l in open(sys.argv[1] if len(sys.argv)>1 else 'r10_test.txt'):
    if l.startswith('#'):
        m=re.search(r'p/q=(\d+)/(\d+) eps=(\S+) s=(\S+) A=(\S+) t=(\S+) rho=(\S+)',l); cur=dict(p=int(m[1]),q=int(m[2]),s=float(m[4]),t=float(m[6]),rho=float(m[7]),d=[]); rows.append(cur); cur['h']=l.strip()
    elif l[0].isdigit(): w=l.split(); cur['d'].append((float(w[1]),float(w[2]),float(w[3])))
for c in rows:
    q,s,rho=c['q'],c['s'],c['rho']; z=cb(s)[0]
    # q=2, t=0.3: q t = 0.6 = 1 + (-0.4): reflect kappa -> -kappa gives k=-1, rho=0.4; p r = k mod q with p=1: r=-1: r k = 1
    rk={1:0,2:1}[q]
    d=np.array(c['d']); 
    if len(d)==0: continue
    b=np.array([beta(q,rho,rk,s,e,z) for e in d[:,0]])%(2*np.pi); f=F(s,b); 
    print(c['h']); print('  bound 3/(2 sqrt s) = %.3f, max|F| = %.3f, J_2(2s) = %.3f'%(1.5/np.sqrt(s),np.abs(F(s,np.linspace(0,2*np.pi,721))).max(),jv(2,2*s)))
    print('  j  beta    measured (s.e.)     predicted  difference/s.e.')
    for j in range(len(d)): print('  %d  %.3f  %+.4f (%.4f)  %+.4f    %+.1f'%(j,b[j],d[j,1],d[j,2],f[j],(d[j,1]-f[j])/d[j,2]))
    dd=d[:,1]-f; ww=1/np.maximum(d[:,2],0.01)**2; print('  common shift (weighted mean of measured - predicted) %+.4f (%.4f)'%(np.sum(ww*dd)/np.sum(ww),1/np.sqrt(np.sum(ww))))
    # fit of a phase shift as a consistency check
    sh=np.linspace(-np.pi,np.pi,721); w=1/np.maximum(d[:,2],0.01)**2; g=[np.sum(w*(d[:,1]-F(s,b+x))**2) for x in sh]; i=int(np.argmin(g)); print('  chi^2 (s.e. at least 0.01) without fit %.1f for %d points; best phase shift %.2f with chi^2 %.1f; zero hypothesis (no oscillation) %.1f'%(np.sum(w*(d[:,1]-f)**2),len(d),sh[i],g[i],np.sum(w*d[:,1]**2)))
