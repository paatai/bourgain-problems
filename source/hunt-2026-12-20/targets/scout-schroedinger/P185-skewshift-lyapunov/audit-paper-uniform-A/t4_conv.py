# Lemma 17 of the printed paper: (8.1) also for k=0, the event E_J and the shift of the digits, the density for several K_0 with one alpha (own implementation).
import random, math, numpy as np
random.seed(17); from fractions import Fraction as Fr
def digits(nbits):
    a=random.getrandbits(nbits)|1; b=1<<nbits; d=[]; x,y=b,a          # alpha=a/b, x/y=1/alpha
    while y and len(d)<int(nbits/3.7): q,r=divmod(x,y); d.append(q); x,y=y,r
    return d
M=14
# (8.1): exact conditional probabilities for random given digits: P(a_{k+1}>=n | a_1..a_k) = length ratio, from alpha=(p_k+t p_{k-1})/(q_k+t q_{k-1}), t<=1/n
lo=9;hi=0
for tr in range(20000):
    k=random.randrange(0,7); q0,q1=0,1
    for i in range(k): q0,q1=q1,random.choice([1,1,2,3,random.randrange(1,200)])*q1+q0
    n=random.choice([1,2,3,random.randrange(1,1000)]); t=Fr(1,n)
    # length of {t in (0,1/n]} is |f(1/n)-f(0)|, f'=+-(q_k+t q_{k-1})^-2, so length = t/(q_k(q_k+t q_{k-1}))
    P=(t/(q1*(q1+t*q0)))/(Fr(1)/(q1*(q1+q0))); lo=min(lo,P*n); hi=max(hi,P*n)
print("(8.1): n P(a_{k+1}>=n | digits) lies in [%.4f, %.4f]; printed: [1/4, 4]"%(lo,hi))
n=0; tot={}; J=6
for rep in range(4):
    d=digits(90000); N=len(d); a=[None]+d
    good=[]; ident=0
    for k in range(1,N):
        j=0; ok=True
        lim=int(math.isqrt(max(1,10**9)))
        while j<=k-1:
            if a[k-j]>M*(1+j)**2: ok=False; break
            j+=1
            if j>4000: break        # a digit > 14*4000^2 = 2.2e8 does not occur here (checked below)
        good.append(ok)
        if k>J:                     # E_J at G^{k-J-1} alpha: digits a'_i=a_{i+k-J-1}
            ap=lambda i: a[i+k-J-1]
            EJ=all(ap(J+1-j)<=M*(1+j)**2 for j in range(J+1)) and ap(J+2)>=10
            late=any(a[k-j]>M*(1+j)**2 for j in range(J+1,min(k,4000)))
            assert (EJ and not late)==(ok and a[k+1]>=10)
    assert max(d)<2.2e8
    row=[]
    for K0 in (1,2,10,100): row.append(np.mean([good[k-1] and a[k+1]>=K0 for k in range(1,N)]))
    print("alpha %d, %d digits: density of k with p_k/q_k in C_14: %.4f; with a_{k+1}>=K_0 for K_0=2,10,100: %.4f %.4f %.4f   (printed lower bound 1/(32K_0): %.4f %.4f %.4f)"%(rep,N,row[0],row[1],row[2],row[3],1/64,1/320,1/3200),flush=True)
    s=[sum(math.sqrt(x) for x in d if x>M*J*J)/N for J in (1,2,4,8)]; print("   mean of sqrt(a_i) 1{a_i>14J^2} times J for J=1,2,4,8:",["%.3f"%(x*J) for x,J in zip(s,(1,2,4,8))])
print("the digit shift identity (E_J and no late exception <=> p_k/q_k in C_14 and a_{k+1}>=K_0) was asserted for all k>J=%d"%J)
