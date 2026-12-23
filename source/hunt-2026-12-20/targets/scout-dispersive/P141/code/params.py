# Consistency check of the parameter choices in the KAM iteration (P141), in logarithms.
# It evaluates the exact definitions of Section 3 and tests (C2), (C3), (C4), (C5) for nu = 0..NU.
# This is not part of the proof; the proof shows the inequalities for all nu when L0 is large.
import math
q=1.25
def logadd(a,b):
    m=max(a,b); return m+math.log1p(math.exp(-abs(a-b)))
def run(d,kappa,cV,eta,case,L0,NU=120,logC=5.0,Sd=None):
    R0=(5*L0/cV)**(1/kappa)
    if Sd is None: Sd=2*sum((2*(2*r+1)**(d-1)*d if r else 1)*(1+r)**(-d-1) for r in range(0,20000))
    # logC = log(C_F C_7^3) in case (a)
    ldelta=-(2/3)*(L0+logC)
    lr=math.log(0.5); lrho_prev=None
    sumC3=0.; sumtau=0.; sumNk=0.; ok=True; bad=None; margins=[]
    for nu in range(NU):
        L=q**nu*L0
        R=R0*q**(nu/kappa)
        N=(2*math.floor(R)+1)**d
        Lam=(1+d*R*R)+1+2                     # a_n = 1+|n|_2^2 <= 1+d R^2
        sig=2.0**(-nu-4)
        K=2/sig*L
        lgam=math.log(eta)-(nu+3)*math.log(2)-N*math.log(2*K+1)
        lrho=min(lr-math.log(4),lgam-math.log(4*K))
        lcn=math.log(eta)-(d+1)*math.log(1+math.floor(R))-math.log(Sd)
        lc=min(lcn,ldelta) if case=='a' else lcn
        lQ=math.log(17*N*Lam)+2*N*math.log(8/sig)-lgam-lrho-math.log(sig)-lc
        C2=-2*L+lQ-(-q*L-math.log(2))         # must be <= 0
        lell=math.log(32*Lam)-L-2*lr-lc
        lkap=math.log(4*Lam)-L+N*math.log(4/sig)-lgam-lrho-math.log(sig)-lc
        ltau=math.log(16)+lkap-lrho-math.log(sig)
        sumC3+=math.exp(min(50,math.log(N)+lell)); sumtau+=math.exp(min(50,ltau)); sumNk+=math.exp(min(50,math.log(N)+lkap))
        margins.append((C2/L,lell/L,ltau/L,(lell-lgam)/L))
        if C2>0: ok=False; bad=bad or nu
        lr=lrho-math.log(4)
    ok = ok and sumC3<=0.5 and sumtau<=math.log(2)
    return ok,bad,R0,sumC3,sumtau,sumNk,margins
for (d,kappa,cV,eta) in [(1,2.0,1.0,0.1),(1,1.5,1.0,0.1),(1,3.0,1.0,0.01),(2,4.0,1.0,0.1),(3,6.0,1.0,0.1)]:
    for case in 'ab':
        L0=10.0
        while True:
            r=run(d,kappa,cV,eta,case,L0)
            if r[0]: break
            L0*=1.2
            if L0>1e14: break
        ok,bad,R0,s3,st,sN,m=r
        worst=max(range(len(m)),key=lambda j:m[j][0])
        # the inequalities should stay true for all larger L0
        stable=all(run(d,kappa,cV,eta,case,L0*1.3**j)[0] for j in range(12))
        print(f"d={d} kappa={kappa} cV={cV} eta={eta} case({case}): L0={L0:.3g} R0={R0:.3g} ok={ok} stays ok for larger L0: {stable}; sum N ell={s3:.2e} sum tau={st:.2e} sum N kappa={sN:.2e}; worst (C2)/L={m[worst][0]:.4f} at nu={worst}; last (C2)/L={m[-1][0]:.4f}, (ell/gamma)/L last={m[-1][3]:.3f}")
