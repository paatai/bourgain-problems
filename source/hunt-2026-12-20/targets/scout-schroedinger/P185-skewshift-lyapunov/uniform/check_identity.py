# Exact identity used for the block drift (CONSTRUCTOR-5-uniform.md, Lemma C.4):
# for a(r)=e(sig*(r*beta+p*r*(r-q)/(2q)) + vs*r), 0<=r<q, F=sig*beta+vs (block frequency q*F mod 1):
#   I := sum_{0<=r'<r<q} a(r) conj(a(r'))  equals  (|G|^2 - q) * g(qF),  G = sum_r a(r),  g(f)=1/(1-e(-f)).
import numpy as np, math, random
def e(t): return np.exp(2j*np.pi*t)
random.seed(1); worst=0
for trial in range(400):
    q=random.choice([1,2,3,4,5,7,8,12,13,21,34,55,89,100,233])
    p=random.randrange(1,max(2,q)) if q>1 else 0
    while q>1 and math.gcd(p,q)!=1: p=random.randrange(1,q)
    sig=random.choice([1,-1]); beta=random.random(); vs=random.random()
    r=np.arange(q)
    a=e(sig*(r*beta+p*r*(r-q)/(2*q))+vs*r)
    G=a.sum()
    cs=np.concatenate([[0],np.cumsum(np.conj(a))[:-1]])   # sum_{r'<r} conj a(r')
    I=(a*cs).sum()
    F=sig*beta+vs
    g=1/(1-e(-q*F))
    rhs=(abs(G)**2-q)*g
    worst=max(worst,abs(I-rhs)/max(1,abs(rhs)))
print("max relative deviation over 400 random cases:",worst)
