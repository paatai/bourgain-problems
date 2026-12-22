"""Soft version of the average law, valid for every alpha (also alpha=0 and rational alpha).
For a smooth G:  <G(H)(0,0)> = G(H_0)(0,0) + 0 + (second order) + O(||V||^3).
With G = g*log|.|, g smooth with support in (-2,2), this is  int g L dE = int g L_* dE + O_g(lambda^3).
Test: moments.  tr-per-site of polynomials in H, averaged over (x,y), exactly:
G(u)=u^m; second-order coefficient for the skew-shift (alpha=0, 1/3, golden) against i.i.d. with variance lambda^2/2.
The average over (x,y) is exact: V(n)=lam/2 (e(phi_n)+e(-phi_n)), a product of k factors has mean = sum over signs with
sum s_i=0 and sum s_i n_i = 0 of e(alpha sum s_i n_i(n_i-1)/2) (lam/2)^k."""
import itertools, cmath, math
from collections import defaultdict
def mean(ns,alpha):
    k=len(ns); s=0
    if k==0: return 1.0
    for sg in itertools.product((1,-1),repeat=k):
        if sum(sg)==0 and sum(a*b for a,b in zip(sg,ns))==0:
            s+=cmath.exp(2j*math.pi*alpha*sum(a*b*(b-1)//2 for a,b in zip(sg,ns)))
    return (s/2**k).real
def moment(m,alpha):
    """coefficients c_k of lam^k in <(Delta+V)^m (0,0)>"""
    c=defaultdict(float)
    # closed walks of length m with steps +1,-1 or 0 (0 = factor V at the present site)
    def rec(j,pos,vs):
        if abs(pos)>m-j: return
        if j==m:
            if pos==0: c[len(vs)]+=mean(vs,alpha)
            return
        rec(j+1,pos+1,vs); rec(j+1,pos-1,vs)
        rec(j+1,pos,vs+[pos])
    rec(0,0,[])
    return c
def iid2(m):
    # second order: variance 1/2 at equal sites
    c=0.0
    def rec(j,pos,vs):
        nonlocal c
        if abs(pos)>m-j or len(vs)>2: return
        if j==m:
            if pos==0 and len(vs)==2 and vs[0]==vs[1]: c+=0.5
            return
        rec(j+1,pos+1,vs); rec(j+1,pos-1,vs); rec(j+1,pos,vs+[pos])
    rec(0,0,[]); return c
def predicted(m):
    # second-order coefficient of the density of states from L_2(z)=Re 1/(4(4-z^2)):  int u^m dN_2 = -(residue at infinity) :
    # log-potential int log(z-u)dN_2 = 1/(4(4-z^2)) = -(1/4) sum_{j>=1} 4^{j-1} z^{-2j};  and  = - sum_m (moment_m/m) z^{-m}
    return 0.0 if m%2 or m==0 else m*4.0**(m//2-1)/4
g=(math.sqrt(5)-1)/2
for m in range(2,11):
    row=[moment(m,a) for a in (0.0,1/3,g)]
    print('m=%2d  first order %s  second order: alpha=0 %.6f, 1/3 %.6f, golden %.6f | iid %.6f | from L_* %.6f   third order %s'%(m,[round(r[1],12) for r in row],row[0][2],row[1][2],row[2][2],iid2(m),predicted(m),[round(r[3],12) for r in row]))
