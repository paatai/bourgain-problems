# Proposition 16 of the printed paper with synthetic cells: a,b with |a|^2-|b|^2=1, |a|=u e^{s^2/8} (1/2<=u<=2), 1/2<=|F|<=2, arbitrary chi's,
# ARBITRARY phases z_K, z_K^+ (also chosen adversarially), z_K^- = 2 z_K + chi' - z_K^+, and an arbitrary error matrix of norm 1/100 in every cell.
# All large numbers are handled with a common factor, no overflow: |a|<=2e^{s^2/8}, s<=24 gives e^{144}.
import numpy as np, math
rng=np.random.default_rng(5)
def setup(s):
    u=math.exp(rng.uniform(-math.log(2),math.log(2))); aa=max(1.0000001,u*math.exp(s*s/8)); bb=math.sqrt(aa*aa-1)
    F=math.exp(rng.uniform(-math.log(2),math.log(2)))*np.exp(2j*np.pi*rng.random())
    a=aa*np.exp(2j*np.pi*rng.random()); b=bb*np.exp(2j*np.pi*rng.random()); chi=2*np.pi*rng.random(5)
    return a,b,F,chi
D=lambda c: np.diag([np.exp(1j*c),np.exp(-1j*c)])
def cell(par,s,z,zp):
    a,b,F,chi=par; zm=2*z+chi[0]-zp
    Up=np.array([[a,b*np.exp(-1j*zp)],[np.conj(b)*np.exp(1j*zp),np.conj(a)]])
    Um=np.array([[np.conj(a),-np.conj(b)*np.exp(1j*zm)],[-b*np.exp(-1j*zm),a]])
    ze=s/2*(np.exp(1j*z)*F+np.exp(-1j*z)*np.conj(F))
    return D(chi[4])@Um@D(chi[3])@np.diag([np.exp(1j*ze),np.exp(-1j*ze)])@D(chi[2])@Up@D(chi[1]), zm
def entries(par):
    # phases chi_1..chi_4 included in the entries: M_+ = D(chi2) U_+ D(chi1), M_- = D(chi4) U_- D(chi3); chi_4,chi_3,chi_2 split as in the proof
    a,b,F,chi=par
    a1=a*np.exp(1j*(chi[2]+chi[1])); b1=b*np.exp(1j*(chi[2]-chi[1])); b2=np.conj(b)*np.exp(1j*(-chi[2]+chi[1])); a2=np.conj(a)*np.exp(-1j*(chi[2]+chi[1]))
    a3=np.conj(a)*np.exp(1j*(chi[4]+chi[3])); b3=-np.conj(b)*np.exp(1j*(chi[4]-chi[3])); b4=-b*np.exp(1j*(-chi[4]+chi[3])); a4=a*np.exp(-1j*(chi[4]+chi[3]))
    assert abs(a1*a2-b1*b2-1)<1e-6*abs(a)**2 and abs(a3*a4-b3*b4-1)<1e-6*abs(a)**2
    return a1,b1,b2,a2,a3,b3,b4,a4
def logf(par,s,z):
    a1,b1,b2,a2,a3,b3,b4,a4=entries(par); F=par[2]; k1=b2*b3/(a1*a3)*np.exp(1j*par[3][0])
    ze=s/2*(np.exp(1j*z)*F+np.exp(-1j*z)*np.conj(F)); return np.log(np.abs(np.exp(1j*ze)+k1*np.exp(2j*z)*np.exp(-1j*ze))), k1
G=np.linspace(0,2*np.pi,20001)
# 1. identities (7.2),(7.3) and |kappa_1| = 1-|a|^{-2}
m=0
for tr in range(2000):
    s=rng.uniform(.5,5); par=setup(s); a1,b1,b2,a2,a3,b3,b4,a4=entries(par); tau=rng.uniform(0,1); z=rng.uniform(0,7)+1j*tau; zp=rng.uniform(0,7)+1j*tau; zm=2*z+par[3][0]-zp
    ze=s/2*(np.exp(1j*z)*par[2]+np.exp(-1j*z)*np.conj(par[2])); f=np.exp(1j*ze)+b2*b3/(a1*a3)*np.exp(1j*par[3][0])*np.exp(2j*z)*np.exp(-1j*ze)
    v=np.array([1,b3/a3*np.exp(1j*zm)])@np.diag([np.exp(1j*ze),np.exp(-1j*ze)])@np.array([1,b2/a1*np.exp(1j*zp)])
    T,_=cell(par,s,z,zp); Mp=np.array([[a1,b1*np.exp(-1j*zp)],[b2*np.exp(1j*zp),a2]]); Mm=np.array([[a3,b3*np.exp(1j*zm)],[b4*np.exp(-1j*zm),a4]])
    m=max(m,abs(v-f)/abs(np.exp(abs(ze.imag))),np.linalg.norm(T-Mm@np.diag([np.exp(1j*ze),np.exp(-1j*ze)])@Mp)/np.linalg.norm(T),abs(abs(b2*b3/(a1*a3))-(1-1/abs(par[0])**2)))
    w=rng.normal(size=2)+1j*rng.normal(size=2); lp=np.array([1,b1/a1*np.exp(-1j*zp)]); r=a1*(lp@w)*np.array([1,b2/a1*np.exp(1j*zp)])+np.array([0,w[1]/a1]); m=max(m,np.linalg.norm(r-Mp@w)/np.linalg.norm(Mp)/np.linalg.norm(w))
print("identities (decomposition of T_K, (7.2), (7.3), |kappa_1|): max relative deviation %.1e"%m)
# 2. step 1: best height in [1/4,1/2]
print("Step 1: for random parameters, max over tau in [1/4,1/2] of min_Gamma log|f|, divided by -s log s (worst case over 60 parameter sets); same at tau=0")
for s in (2,3,4,6,8,12,16,24):
    w=0;w0=0
    for tr in range(60):
        par=setup(s); best=-1e9
        for tau in np.linspace(.25,.5,26): best=max(best,logf(par,s,G+1j*tau)[0].min())
        w=max(w,-best/(s*math.log(s))); w0=max(w0,-logf(par,s,G)[0].min()/(s*math.log(s)))
    print("  s=%4.1f   needed C_2 = %.3f    (tau=0: %.3f on the grid)"%(s,w,w0))
# 3. step 2: cone and growth with adversarial phases and errors; 4. lower bound for the product
print("Step 2: 300 parameter sets, 40 cells each; phases of the next cell chosen to minimize |l_+ T v|/|T v| over 24 candidates, error matrix of norm 1/100 opposite to T v")
for s in (4.5,6,8,12,16,24):
    mincone=9;mingr=1e9;nv=0;mt=0
    for tr in range(300):
        par=setup(s); a1,b1,b2,a2,a3,b3,b4,a4=entries(par)
        taus=np.linspace(.25,.5,26); lf=[logf(par,s,G+1j*t)[0].min() for t in taus]; i=int(np.argmax(lf)); tau=taus[i]; lmin=lf[i]
        zp=rng.uniform(0,2*np.pi)+1j*tau; v=np.array([1.0+0j,0]); 
        if tr%2: # start on the boundary of the cone |l_+ v| = |v|/10
            be=b1/a1*np.exp(-1j*zp); th=np.linspace(0,np.pi/2,4001); q_=np.abs(np.cos(th)-np.abs(be)*np.sin(th)); j=int(np.argmin(np.where(q_>=.1,q_,9))); v=np.array([np.cos(th[j]),-np.sin(th[j])*np.exp(-1j*np.angle(be))])
        for K in range(40):
            z=G[int(np.argmin(logf(par,s,G+1j*tau)[0]))]+1j*tau if K%2==0 else rng.uniform(0,2*np.pi)+1j*tau
            T,zm=cell(par,s,z,zp); v=v/np.linalg.norm(v); w=T@v; wn=w/np.linalg.norm(w)
            cand=[rng.uniform(0,2*np.pi)+1j*tau for _ in range(24)]
            c=[abs(1*wn[0]+b1/a1*np.exp(-1j*x)*wn[1]) for x in cand]; zn=cand[int(np.argmin(c))]
            E=-0.01*np.outer(wn,np.conj(v)); w=w+E@v if K%3 else w+0.01*np.array([-np.conj(b1/a1*np.exp(-1j*zn)),1])/2
            gr=math.log(np.linalg.norm(w))-(2*math.log(abs(par[0]))+lmin)
            co=abs(w[0]+b1/a1*np.exp(-1j*zn)*w[1])/np.linalg.norm(w); mincone=min(mincone,co); mingr=min(mingr,gr); v=w; zp=zn
    print("  s=%4.1f   min |l_+ T v|/|T v| = %.3f (needed 0.1; proof 0.27)   min |T v|/(|a|^2 min|f| |v|) = %.4f (needed 1/40 = 0.025)"%(s,mincone,math.exp(mingr)))
