# Section 11 (Theorem I): the conditions (S1)-(S5) with the constants of the paper, everything in logarithms.
import math
def const(p):
    b1=(p+1)*(p+2); b2=b1+4; b3=100*p*p*b1; J=5*b3; A0=10**4*p*(2*J*b2+2); return b1,b2,b3,J,A0
print('p  beta1 beta2 beta3   J       A0          A0>=1e6*beta3   c0/3 for nu=1, eta=1/20')
for p in (1,2,3,4,10,100):
    b1,b2,b3,J,A0=const(p); print(p,b1,b2,b3,J,'%.5e'%A0,A0>=10**6*b3,'%.2e'%(1/20/A0**2/3))
def Nstar(A1,J): 
    N=math.ceil(math.log(10*A1)/math.log(1.2)); return N,N+2*J+1
# term(q): log of the bound  |S^(q)| * sup_j [p(p+2) log(1+j^2 R^(d+1)) - sigma j]  (0 if the sup is <=0), with logR given
def supterm(logR,sigma,p,d):
    c=p*(p+2)
    f=lambda j: c*(math.log(2)+2*math.log(j)+(d+1)*logR)-sigma*j      # >= the exact value
    j=max(1.0,2*c/sigma); return max(f(1.0),f(j))
print('\ncase (ii): R_m=A0^m L, Theta_m=c0 R_m, eta=1/20, nu=1/4. Smallest log10 L (step 1) with log cL_m <= Theta_m/C for all m<=400, C=1e6')
for p in (1,2):
    for d in (1,2,3):
        b1,b2,b3,J,A0=const(p); N,Ns=Nstar(A0,J); c0=0.25*0.05/A0**2
        for l10 in range(5,90):
            ok=True
            for m in range(1,401):
                if m*math.log10(A0)+l10>300: break
                tot=0.0
                for q in range(1,m+1):
                    lR=(q*math.log10(A0)+l10)*math.log(10); Th=c0*math.exp(lR); sg=Th/10/(8*Ns*(m-q+1)**2)
                    if sg<1/(16*Ns*(m+1)**2): ok=False;break
                    s=supterm(lR,sg,p,d)
                    if s>0: tot+=2*3**d*math.exp(d*lR)*s
                if not ok or tot>c0*math.exp((m*math.log10(A0)+l10)*math.log(10))/1e6: ok=False;break
            if ok: print(' p=%d d=%d  A0=%.3e N_*=%d  log10 L >= %d'%(p,d,A0,Ns,l10)); break
print('\ncase (i): p=1, d=1: kappa\', delta, a, N_*, sum b_j*4N_* (<=1), theta (<1), smallest log10(log L) (step 0.1) with (S5), C=1e6')
def zeta(s): return sum(j**-s for j in range(1,20000))+20000**(1-s)/(s-1)
for kp in (2.05,2.2,2.5,3.0,4.0,6.0):
    b1,b2,b3,J,A0=const(1); dl=min(1,(kp-2)/2); a=math.ceil(A0**(1/kp)); A1=a**kp; N,Ns=Nstar(A1,J); th=(1+dl)/(kp-1); d=1; c1=3*(d+2)
    best=None
    for i in range(0,6000):
        lll=i/10*math.log(10); ok=True          # lll = log(log L)
        for q in range(1,6):
            llR=q*math.log(a)+lll                 # log(log R_q)
            if kp*llR<math.log(5/dl): ok=False;break
            # first m with sigma < 2 c1 log R_q, that is j=m-q+1 with dl*(log R_q)^(kp-1)/(160 Ns c1) < 2... j^(1+dl)
            lj=(math.log(dl)+(kp-1)*llR-math.log(160*Ns*c1))/(1+dl)
            lm=math.log(q)+math.log(1+math.exp(min(lj,600)-math.log(q))) if lj<600 else lj
            lR=math.exp(llR) if llR<600 else float('inf')
            # log of the left side: d*log R_q + log(count*term*m);   log of the right side: kp*(m log a+log log L)-log 1e6
            left=d*lR+math.log(2*3**d)+math.log(c1)+math.log(math.exp(min(llR,600))+math.log(c1*16*Ns)+2*lm+1)+lm
            right=kp*(math.exp(min(lm,600))*math.log(a)+lll)-math.log(1e6)
            if llR>500 or lm>500:                 # compare the logarithms of both sides; the terms left out are < 1e-6 of the main ones
                if math.log(d)+llR+1e-3>math.log(kp*math.log(a))+lm: ok=False;break
            elif left>right: ok=False;break
        if ok: best=i/10;break
    print(' %.2f %.3f a=%d N_*=%d  %.4f  %.4f  %s'%(kp,dl,a,Ns,zeta(1+dl)*dl/2,th,best))
