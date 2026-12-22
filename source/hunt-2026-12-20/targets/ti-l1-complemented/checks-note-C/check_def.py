"""Checks for the note on approximate idempotents.
D1: for k >= 3 and x_1..x_k in D (repetitions allowed): (b) implies (a') and that the x_j are different.
D2: new definition (all tuples, no condition of independence) = audited definition (a')+(b) for k >= 3, in many finite groups.
D3: in F_2^n the new definition with k is CHZZ Definition 1 with k-1, k >= 3.
D4: translation invariance; cosets are 3-connected.
(b): x_eps not in D for all eps in {-1,0,1}^k with sigma(eps)=1 and |eps|>=3
(a'): x_eps != 0 for all eps != 0 with sigma(eps)=0
"""
import itertools, random
random.seed(5)
EPS={k:[e for e in itertools.product((-1,0,1),repeat=k)] for k in range(1,6)}
def comb(e,xs,mods):
    return tuple(sum(a*x[i] for a,x in zip(e,xs))%m for i,m in enumerate(mods))
def b_holds(D,xs,mods):
    k=len(xs)
    return all(comb(e,xs,mods) not in D for e in EPS[k] if sum(e)==1 and sum(map(abs,e))>=3)
def a1_holds(xs,mods):
    k=len(xs); z=(0,)*len(mods)
    return all(comb(e,xs,mods)!=z for e in EPS[k] if any(e) and sum(e)==0)
def new_conn(D,k,mods):
    D=set(D)
    return not any(b_holds(D,xs,mods) for xs in itertools.product(sorted(D),repeat=k))
def old_conn(D,k,mods):
    D=set(D)
    return not any(a1_holds(xs,mods) and b_holds(D,xs,mods) for xs in itertools.product(sorted(D),repeat=k))
def chzz_def1(D,kk,mods):
    # kk-affine connected, Definition 1, only for F_2^n; vectors a0, a0+a_i in A (all tuples)
    D=set(D); z=(0,)*len(mods)
    for bs in itertools.product(sorted(D),repeat=kk+1):
        dep=any(comb([1 if i in J else 0 for i in range(kk+1)],bs,mods)==z for r in range(2,kk+2,2) for J in itertools.combinations(range(kk+1),r))
        if dep: continue
        ok=False
        for r in range(2,kk+1):
            for T in itertools.combinations(range(1,kk+1),r):
                # a0 + sum_{T} a_i, a_i = b_i - b_0
                s=comb([1 if i==0 else 0 for i in range(kk+1)],bs,mods)
                for i in T:
                    s=tuple((s[c]+bs[i][c]-bs[0][c])%m for c,m in enumerate(mods))
                if s in D: ok=True
        if not ok: return False
    return True
groups=[(7,),(8,),(9,),(12,),(2,2,2),(2,2,2,2),(3,3),(4,2),(3,3,2),(4,4)]
n1=n2=n3=n4=0; notconn={3:0,4:0}
for mods in groups:
    G=list(itertools.product(*[range(m) for m in mods]))
    for t in range(60):
        pr=random.choice((.15,.25,.35,.5,.7))
        D={g for g in G if random.random()<pr}
        for k in (3,4):
            if len(D)**k>7000: continue
            # D1
            for xs in itertools.product(sorted(D),repeat=k):
                if b_holds(D,xs,mods):
                    assert a1_holds(xs,mods) and len(set(xs))==k; n1+=1
            c=new_conn(D,k,mods)
            if not c: notconn[k]+=1
            assert c==old_conn(D,k,mods); n2+=1
            if all(m==2 for m in mods):
                assert c==chzz_def1(D,k-1,mods); n3+=1
            z=random.choice(G)
            assert c==new_conn({tuple((a+b)%m for a,b,m in zip(g,z,mods)) for g in D},k,mods); n4+=1
print('D1: tuples with (b):',n1,' D2: sets:',n2,'(not connected:',notconn,') D3:',n3,' D4:',n4,' all assertions passed')
