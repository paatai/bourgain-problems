# Do not run again: Section 10 and the changes in the head of AUDIT-PAPER-BULK.md were made by hand after the last run.
# builds ../AUDIT-PAPER-BULK.md from report_src.md, fixes_e64c.md and r10_test.txt
import re, numpy as np, datetime
from r10_theory import *
s=open('report_src.md',encoding='utf8').read(); fx=open('fixes_e64c.md',encoding='utf8').read()
rows=[]; cur=None
for l in open('r10_test.txt').readlines()+open('r10_test_b.txt').readlines():
    if l.startswith('#'):
        m=re.search(r'p/q=(\d+)/(\d+) eps=(\S+) s=(\S+) A=(\S+) t=(\S+) rho=(\S+)',l); cur=dict(p=int(m[1]),q=int(m[2]),eps=float(m[3]),s=float(m[4]),A=float(m[5]),t=float(m[6]),rho=float(m[7]),d=[]); rows.append(cur)
    elif l[0].isdigit(): w=l.split(); cur['d'].append((float(w[1]),float(w[2]),float(w[3])))
rows=[c for c in rows if len(c['d'])==8]; rows.sort(key=lambda c:(c['q'],-c['s'],-c['eps']))
o=['| \\(p/q\\), \\(E\\), \\(s\\), \\(\\varepsilon\\) | | '+' | '.join('\\(j=%d\\)'%j for j in range(8))+' | common shift | \\(\\chi^2\\) (8 points); without oscillation |','|---|---|'+'---|'*10]
worst=0; bounds=[]
for c in rows:
    q,ss,rho=c['q'],c['s'],c['rho']; z=cb(ss)[0]; rk={1:0,2:1}[q]; d=np.array(c['d'])
    b=np.array([beta(q,rho,rk,ss,e,z) for e in d[:,0]])%(2*np.pi); f=F(ss,b); w=1/np.maximum(d[:,2],0.01)**2
    dd=d[:,1]-f; c['shift']=(np.sum(w*dd)/np.sum(w),1/np.sqrt(np.sum(w))); print(c['q'],ss,c['eps'],'common shift %+.4f (%.4f)'%c['shift'])
    worst=max(worst,np.abs(d[:,1]-f).max()); bounds.append((ss,1.5/np.sqrt(ss),np.abs(F(ss,np.linspace(0,2*np.pi,721))).max()))
    o.append('| %d/%d, %.3f, %.2f, %.0e | predicted | '%(c['p'],q,2*np.cos(np.pi*c['t']),ss,c['eps'])+' | '.join('%+.3f'%x for x in f)+' | | |')
    o.append('| | measured (s.e.) | '+' | '.join('%+.3f (%.3f)'%(x[1],x[2]) for x in d)+' | %+.3f (%.3f) | %.0f; %.0f |'%(c['shift'][0],c['shift'][1],np.sum(w*(d[:,1]-f)**2),np.sum(w*d[:,1]**2)))
o.append(''); o.append('(\\(\\chi^2\\) with a standard error of at least 0.01.) Largest difference: %.3f. Bound \\(\\frac3{2\\sqrt s}\\) and maximum of \\(\\lvert F(s,\\cdot)\\rvert\\): '%worst+'; '.join('%.2f and %.2f for \\(s=%.2f\\)'%(x[1],x[2],x[0]) for x in dict((x[0],x) for x in bounds).values())+'.')
s=s.replace('@@R10TEXT@@',open('r10_text.md',encoding='utf8').read().strip()).replace('@@FIXES@@',fx).replace('@@R10@@','\n'.join(o)).replace('@@NOW@@',datetime.datetime.now(datetime.UTC).strftime('%H:%M'))
assert '@@' not in s
open('../AUDIT-PAPER-BULK.md','w',encoding='utf8').write(s); print(len(rows),'configurations; worst difference %.4f'%worst); print('\n'.join(o))
