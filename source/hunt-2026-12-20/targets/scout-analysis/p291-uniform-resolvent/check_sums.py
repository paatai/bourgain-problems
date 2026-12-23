"""Sanity checks for CONSTRUCTOR.md (not part of the proof).
1. Exact check in F_s^n of N_s = s^{n-1}+chi(s-1)s^{n/2-1} and T_s(l) = chi(s-1)s^{n/2-1} for isotropic l != 0 (n even),
   and of N_s(k0) = s^2 + (-k0/s)s for n = 3.
2. Averages over k = 0 (mod s), k <= X, of K_k(l/s) divided by the same average of r_n(k), from exact theta coefficients (n = 6),
   compared with T_s(l)/N_s."""
import itertools, numpy as np
def leg(a,s):
    a%=s
    return 0 if a==0 else (1 if pow(a,(s-1)//2,s)==1 else -1)
def part1(n,s):
    B=np.array(list(itertools.product(range(s),repeat=n)))
    Q=(B**2).sum(1)%s
    if n==3:
        return all(int((Q==k0).sum())==s*s+leg(-k0,s)*s for k0 in range(1,s))
    Z=B[Q==0]; chi=leg(-1,s)**(n//2); v=chi*(s-1)*s**(n//2-1)
    ok=len(Z)==s**(n-1)+v
    iso=Z[(Z!=0).any(1)]
    for l in iso[:500]:
        c=np.bincount((Z@l)%s,minlength=s)
        ok&=len(set(c[1:].tolist()))==1 and int(c[0]-c[1])==v
    return bool(ok)
def part2(s,X,n=6):
    M=int(X**0.5)+1
    def theta(a):
        t=np.zeros(X+1)
        for m in range(-M,M+1):
            if m*m<=X: t[m*m]+=np.cos(2*np.pi*a*m/s)
        return t
    def mul(f,g):
        L=1
        while L<2*(X+1): L*=2
        return np.fft.irfft(np.fft.rfft(f,L)*np.fft.rfft(g,L),L)[:X+1]
    th=[theta(a) for a in range(s)]
    def K(l):
        p=th[l[0]]
        for a in l[1:]: p=mul(p,th[a])
        return p
    r=K([0]*n); idx=np.arange(s,X+1,s)
    chi=leg(-1,s)**(n//2); N=s**(n-1)+chi*(s-1)*s**(n//2-1); T=chi*(s-1)*s**(n//2-1)
    tested=0
    for l in itertools.product(range(s),repeat=n):
        if any(l) and sum(a*a for a in l)%s==0 and list(l)==sorted(l):
            print("  n=6 s=%d l=%s average ratio %.6f predicted %.6f"%(s,l,K(list(l))[idx].sum()/r[idx].sum(),T/N)); tested+=1
            if tested==3: break
if __name__=="__main__":
    for n,s in [(3,3),(3,5),(3,7),(3,11),(4,3),(4,5),(4,7),(4,11),(6,3),(6,5),(6,7),(8,3)]:
        print("n=%d s=%d exact identities hold: %s"%(n,s,part1(n,s)))
    for s in (3,5,7): part2(s,20000)
