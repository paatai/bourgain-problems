import sympy, random, math, time
from sympy import isprime, primitive_root
from sympy.ntheory.residue_ntheory import nthroot_mod

class Oracle:
    def __init__(self,p,e,s): self.p=p;self.e=e;self.s=s;self.q=0
    def __call__(self,x):
        self.q+=1; return pow((x+self.s)%self.p,self.e,self.p)

def solve(p,e,g,oracle,consts):
    stats={'baby':0,'giant':0,'cand':0}
    A0=oracle(0)
    if A0==0: return 0,stats
    d=(p-1)//e; zeta=pow(g,d,p)
    z=int(nthroot_mod(A0,e,p,all_roots=False)); invA0=pow(A0,p-2,p)
    def sig_compute(c):
        zc=pow(zeta,c%e,p); return tuple(pow((b+zc)%p,e,p) for b in consts)
    def sig_query(kM):
        base=(z*pow(zeta,kM%e,p))%p
        return tuple((oracle((b*base)%p)*invA0)%p for b in consts)
    M=max(1,int(math.isqrt(e)))
    baby={}
    for j in range(M):
        stats['baby']+=1; baby.setdefault(sig_compute(j),[]).append(j)
    K=(e+M-1)//M; cands=set()
    for k in range(K+1):
        kM=(k*M)%e; stats['giant']+=1; V=sig_query(kM)
        if V in baby:
            for j in baby[V]: cands.add((k*M+j)%e)
    for a in cands:
        cand_s=(z*pow(zeta,a,p))%p; stats['cand']+=1
        if oracle((-cand_s)%p)==0: return cand_s,stats
    return None,stats

if __name__=="__main__":
    random.seed(5)
    p=10000019; g=int(primitive_root(p))
    divs=sorted([x for x in range(2,p-1) if (p-1)%x==0])
    for texp in [0.6,0.7,0.8,0.88,0.93]:
        e=min(divs,key=lambda x:abs(x-p**texp))
        for m in [2,4,6,8]:
            consts=tuple(range(1,m+1))
            s=random.randrange(1,p); orac=Oracle(p,e,s)
            ans,st=solve(p,e,g,orac,consts)
            tot=st['baby']+st['giant']+st['cand']
            print(f"e={e} (~p^{math.log(e)/math.log(p):.2f}) m={m} ok={ans==s} baby={st['baby']} giant={st['giant']} cand={st['cand']} q={orac.q} coreexp={math.log(max(tot,1))/math.log(e):.3f}")
        print()
