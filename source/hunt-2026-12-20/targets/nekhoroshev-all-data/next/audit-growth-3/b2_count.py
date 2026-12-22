# Independent count of the relations that (C2) predicts, to compare with the brute force counts of b1_relations.out:
# for v in V (one copy of the lattice per sign), |v| = sum|v_l| <= 2q+2, the pairs (left multiset, right multiset) with
# difference v; b1 counts them with the weight (number of different right entries), because the last entry is singled out.
import itertools, re, sys
from collections import Counter
def lattice(J, maxl1):
    n=4*J+1; out=[]
    rng=range(-(maxl1//4), maxl1//4+1)
    for m in itertools.product(rng, repeat=J):
        v=[0]*n
        for r in range(1,J+1):
            b=J+1+3*(r-1); v[r]+=m[r-1]; v[r-1]-=m[r-1]; v[b]-=m[r-1]; v[b+1]-=m[r-1]; v[b+2]+=2*m[r-1]
        if sum(map(abs,v))<=maxl1: out.append(tuple(v))
    return out
def count(q,J,sym):
    V=lattice(J,2*q+2); n=4*J+1
    vs=[v+w for v in V for w in V if sum(map(abs,v+w))<=2*q+2] if sym else V
    m=2*n if sym else n; tot=Counter()
    for v in vs:
        l1=sum(map(abs,v)); h=l1//2; k=q+1-h
        supp=frozenset(i for i in range(m) if v[i]<0)          # entries that occur on the right already
        # sum over common multisets c of size k of |supp u set(c)|
        s=len(supp)
        # number of multisets of size k on m letters that contain a given letter: C(m+k-2,k-1)
        from math import comb
        total=comb(m+k-1,k)*s+(m-s)*(comb(m+k-2,k-1) if k>=1 else 0)
        tot[l1]+=total
    return tot
bad=0; seen=set()
for line in open('b1_relations.out'):
    g=re.match(r'q=(\d+) J=(\d+) (L u -L|L     ) point \d+: .*relations (\d+) ',line)
    if not g: continue
    q,J,sym,N=int(g[1]),int(g[2]),g[3].startswith('L u'),int(g[4])
    bys={int(a):int(b) for a,b in re.findall(r' (\d+):(\d+)', line.split('|v|:count')[1])}
    pred={k:v for k,v in count(q,J,sym).items() if v}
    ok = pred==bys and sum(pred.values())==N
    bad+=not ok
    if (q,J,sym) not in seen or not ok:
        print(f"q={q} J={J} {'L u -L' if sym else 'L'}: predicted {pred}, brute force {bys}  {'OK' if ok else 'DIFFERENT'}"); seen.add((q,J,sym))
print("lines that differ:",bad)
