import random
from c1c2lib import *
rng=random.Random(7)
def polyvalue(fail,rng,J):
    # value of the polynomial of the failing relation at another random point
    kind,q,J,nu,f,L,R,y=fail
    g=point(J,rng,5000)
    if kind=='C1 fails':
        S=sum(s*g[l] for l,s in L)-sum(s*g[l] for l,s in R); Q=sum(g[l]**2 for l,s in L)-sum(g[l]**2 for l,s in R)
        return S*S-Q
    return None
tot=0;bad=0;expl=0
for q,J,nu,B,rep in ((2,1,1,1500,40),(2,1,2,1500,40),(2,2,1,1500,40),(2,2,2,1500,8),(2,3,1,1500,8),(2,3,2,1200,2),(3,1,1,1500,40),(3,1,2,1200,10),(3,2,1,1000,6),(4,1,1,1500,20),(4,1,2,900,2),(4,2,1,900,2)):
    cnt={}
    for _ in range(rep):
        r=run(q,J,nu,rng,B); tot+=1
        if r is None: cnt['coll']=cnt.get('coll',0)+1; continue
        if r[0]=='ok': cnt[(r[5],r[7])]=cnt.get((r[5],r[7]),0)+1
        else:
            bad+=1; cnt[r[0]]=cnt.get(r[0],0)+1
            pv=[polyvalue(r,rng,J) for _ in range(3)]
            print('   ',r[0],'polynomial at three other points:',pv)
    print(q,J,nu,cnt,flush=True)
print('points',tot,'failures',bad)
