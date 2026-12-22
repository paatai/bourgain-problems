# (S5) for case (i) in the range where Q_m is not empty (m huge). Only logarithms are used.
# log R_q = a^q log L, Theta_q = (log R_q)^kappa, b_j = de/(8 N* j^(1+de)).
# Lemma "bad": log cal L_m <= sum_{q in Q_m} (number of modes) * (worst term). We compare log of this with log Theta_m.
import math
def consts(p):
    b1=(p+1)*(p+2); b2=b1+4; b3=100*p*p*b1; J=5*b3
    return J,10**4*p*(2*J*b2+2)
def test(p,d,kap,logL,ms):
    J,A0=consts(p); a=max(2,math.ceil(A0**(1/kap))); A1=a**kap
    Nst=math.ceil(math.log(10*A1)/math.log(1.2))+2*J+1
    de=min(1,.5*(kap-2)) if kap>2 else .5
    c1=p*(p+2)*(d+2); C1=20*c1
    worst=-1e300; first=None
    for m in ms:
        best=None
        for q in range(1,60):
            if q>m: break
            lR=math.log(logL)+q*math.log(a)            # log log R_q
            # b*Theta_q < C1 log R_q
            if math.log(de/(8*Nst))-(1+de)*math.log(m-q+1)+(kap-1)*lR<math.log(C1):
                v=d*(math.exp(lR)+math.log(3)) if lR<700 else float('inf')
                v+=math.log(2*c1*math.exp(lR)+c1*math.log(16*Nst*c1)+2*c1*math.log(m+1))
                best=v if best is None else max(best,v)+math.log(2)
        if best is not None:
            if first is None: first=m
            worst=max(worst,best-kap*(m*math.log(a)+math.log(logL)))
    return a,first,worst
grid=[int(10**(x/4)) for x in range(0,4*90)]
for p in (1,2):
    for kap in (2.2,2.5,3.0,4.0,6.0,2.0,1.9):
        res=[]
        for e in (3,6,9,12,15,20,30,50,70,80):
            a,first,w=test(p,2,kap,10.0**e,grid)
            res.append((e,'ok' if w<0 else 'FAILS'))
        print(f"p={p} kappa'={kap} a={a}: log L=10^e ->",' '.join(f"{e}:{r}" for e,r in res))
