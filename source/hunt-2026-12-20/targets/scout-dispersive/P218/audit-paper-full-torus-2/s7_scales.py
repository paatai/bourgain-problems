# Section 11 of v03 (other rates): conditions (S1)-(S5) for the two families of scales, and Lemma "bad".
# Everything is done with logarithms: lR = log R_m, Th = Theta_m, el = log(ell_m).
import math
from fractions import Fraction
def consts(p):
    b1=(p+1)*(p+2); b2=b1+4; b3=100*p*p*b1; J=5*b3
    return b1,b2,b3,J,10**4*p*(2*J*b2+2)
print("A0 >= 10^6 beta3 for p<=1000:",all(consts(p)[4]>=10**6*consts(p)[2] for p in range(1,1001)),"  A0(p=1..3):",[consts(p)[4] for p in (1,2,3)])

def supterm(p,d,lR,sig):
    # exact sup over integers j>=0 of p(p+2) log(1+j^2 R^{d+1}) - sig*j   (upper bound for one mode, as in the lemma)
    c=p*(p+2)
    g=lambda j:0.0 if j==0 else c*(math.log1p(math.exp(-(2*math.log(j)+(d+1)*lR)))+2*math.log(j)+(d+1)*lR)-sig*j
    js={0,1}
    x=2*c/sig
    for k in (-2,-1,0,1,2):
        if x+k>=1: js.add(int(x+k))
    return max(g(j) for j in js)

def run(name,p,d,nu,logL,lR,Th,lell,a,A1,b,N,Nst,cd,M):
    b1,b2,b3,J,A0=consts(p)
    worst=0; bad=[]
    for m in range(0,M):
        ok1=(math.log(100)+lR(m)<=lR(m+1)*(1+1e-12)) and lR(m+1)<=a*lR(m)*(1+1e-12) and math.log(2)+lell(m)<=lell(m+1) and lell(m)<=math.log(cd)+lR(m)+1e-9
        ok2=A0*Th(m)<=Th(m+1)*(1+1e-12) and Th(m+1)<=A1*Th(m)*(1+1e-12)
        ok4=math.log(Th(m+2))<=math.log(nu)+lell(m)+1e-9
        if not(ok1 and ok2 and ok4): bad.append((m,ok1,ok2,ok4))
    S=sum(b(j) for j in range(1,200000))
    ok5a=S<=1/(4*Nst)
    r5=0; r3=0; low=1e99
    for m in range(1,M):
        tot=0
        for q in range(1,m+1):
            sig=b(m-q+1)*Th(q)/10
            low=min(low,sig*16*Nst*(m+1)**2)
            if sig>2*p*(p+2)*(d+2)*lR(q): continue     # term negative
            t=supterm(p,d,lR(q),sig)
            if t>0: tot=max(tot,math.log(t)+d*(lR(q)+math.log(3))) if tot else math.log(t)+d*(lR(q)+math.log(3))
        if tot: r5=max(r5,tot-math.log(Th(m)))          # log of (log L_m / Theta_m)
        r3=max(r3,lR(m+2)/Th(m))
    print(f"{name}: p={p} d={d} log L={logL:.3g}: S1,S2,S4 bad at {bad[:3]}; sum b_j*4N*={S*4*Nst:.3f}; min sigma_n/sigma_m={low:.3g}; max log R_(m+2)/Theta_m={r3:.2e}; max log( log(cal L_m)/Theta_m )={'none positive' if r5==0 else round(r5,1)}")

for p in (1,2):
    b1,b2,b3,J,A0=consts(p)
    for kap in (2.2,2.5,3.0,5.0):
        a=max(2,math.ceil(A0**(1/kap)))
        A1=a**kap; N=math.ceil(math.log(10*A1)/math.log(1.2)); Nst=N+2*J+1
        de=min(1,0.5*(kap-2)); b=lambda j:de/(8*Nst*j**(1+de))
        for logL in (1e3,1e12,1e40):
            lR=lambda m:a**m*logL if m<40 else float('inf')
            Th=lambda m:lR(m)**kap; lell=lambda m:2*kap*math.log(lR(m))
            M=min(30,int(200/(kap*math.log10(a)))) ; M=max(3,M)
            try: run(f"(i) kappa'={kap} a={a}",p,2,1.0,logL,lR,Th,lell,a,A1,b,N,Nst,1/20,M)
            except OverflowError: print("(i) overflow",kap,logL)
    N=math.ceil(math.log(10*A0)/math.log(1.2)); Nst=N+2*J+1; b=lambda j:1/(8*Nst*j*j)
    eta=1/20; nu=1.0; c0=nu*eta/A0**2
    for logL in (60.,80.,200.):
        lR=lambda m:m*math.log(A0)+logL
        Th=lambda m:c0*math.exp(lR(m)); lell=lambda m:math.log(eta)+lR(m)
        run("(ii)",p,2,nu,logL,lR,Th,lell,2,A0,b,N,Nst,1/20,20)
    print(f"(ii) p={p}: rate c = nu*eta/(3 A0^2) <= {c0/3:.2e}")
