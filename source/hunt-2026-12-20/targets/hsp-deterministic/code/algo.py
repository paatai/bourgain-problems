import sympy, random, math, time
from sympy import isprime, primitive_root, factorint

class Oracle:
    def __init__(self,p,e,s):
        self.p=p; self.e=e; self.s=s; self.q=0
    def __call__(self,x):
        self.q+=1
        return pow((x+self.s)%self.p,self.e,self.p)

def eth_root(A,e,p,g):
    # deterministic-ish e-th root of A (A assumed an e-th power), using primitive root g.
    # We avoid using s. Use discrete log via Pohlig-Hellman? For validation we use sympy nthroot_mod.
    if A%p==0: return 0
    r=sympy.ntheory.residue_ntheory.nthroot_mod(A,e,p,all_roots=False)
    return int(r)

def solve(p,e,g,oracle, consts=(1,2)):
    # returns s, stats
    stats={'baby':0,'giant':0,'cand':0}
    A0=oracle(0)
    if A0==0: return 0,stats
    d=(p-1)//e
    zeta=pow(g,d,p)                      # generator of G_e
    z=eth_root(A0,e,p,g)                 # some e-th root of A0
    invA0=pow(A0,p-2,p)
    # reduced oracle tildeO(x) = O(z x)*invA0 = (x+zeta^a)^e ; and g_i via query at b_i*z*...
    # signature at exponent c: G(c)=((b_i+zeta^c)^e)_i
    def sig_compute(c):                  # baby: compute directly from zeta
        zc=pow(zeta,c%e,p)
        return tuple(pow((b+zc)%p,e,p) for b in consts)
    def sig_query(kM):                   # giant: get G(a-kM) via oracle at b_i*z*zeta^{kM}
        base=(z*pow(zeta,kM%e,p))%p
        out=[]
        for b in consts:
            out.append((oracle((b*base)%p)*invA0)%p)
        return tuple(out)
    M=max(1,int(math.isqrt(e)))
    # baby table: value-> list of j
    baby={}
    for j in range(M):
        stats['baby']+=1
        v=sig_compute(j)
        baby.setdefault(v,[]).append(j)
    # giant steps
    import math as _m
    K=(e+M-1)//M
    cands=set()
    for k in range(K+1):
        kM=(k*M)%e
        stats['giant']+=1
        V=sig_query(kM)
        if V in baby:
            for j in baby[V]:
                a=(k*M+j)%e
                cands.add(a)
    # verify candidates via oracle: s = z*zeta^a ; query x=-cand -> 0 iff correct
    for a in cands:
        cand_s=(z*pow(zeta,a,p))%p
        stats['cand']+=1
        if oracle((-cand_s)%p)==0:
            return cand_s,stats
    return None,stats

if __name__=="__main__":
    random.seed(2)
    rows=[]
    for p in [1000003,10000019,100000007]:
        assert isprime(p)
        g=int(primitive_root(p))
        divs=sorted([x for x in range(2,p-1) if (p-1)%x==0])
        # choose e values spread from small to ~p^{0.9}
        import numpy as np
        targets=[p**t for t in [0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9]]
        chosen=[]
        for t in targets:
            # nearest divisor to t
            best=min(divs,key=lambda x:abs(x-t))
            if best not in chosen and best<=(p-1):
                chosen.append(best)
        for e in chosen:
            s=random.randrange(1,p)
            orac=Oracle(p,e,s)
            t0=time.time()
            try:
                ans,st=solve(p,e,g,orac,consts=(1,2))
            except Exception as ex:
                print(f"p={p} e={e} ERROR {ex}"); continue
            ok = (ans==s)
            dt=time.time()-t0
            expo = math.log(max(st['baby']+st['giant']+st['cand'],1))/math.log(e) if e>1 else 0
            print(f"p={p} e={e} (~p^{math.log(e)/math.log(p):.2f}) ok={ok} baby={st['baby']} giant={st['giant']} cand={st['cand']} queries={orac.q} coreops_exp(e)={expo:.3f} t={dt:.2f}s")
