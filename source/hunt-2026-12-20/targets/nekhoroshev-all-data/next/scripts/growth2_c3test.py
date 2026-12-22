import random, math, sys
from itertools import combinations_with_replacement as cwr
def chain(D, us, ts):
    M=[D]; lab={('M',0):D}
    for r,(u,t) in enumerate(zip(us,ts),1):
        m=M[-1]
        lab[('a',r)]=m+u*u-t*t; lab[('b',r)]=m-t*t-2*u*t; lab[('g',r)]=m-t*t-u*t
        M.append(m+u*u); lab[('M',r)]=M[-1]
    return lab,M
def sq(n):
    if n<0: return None
    h=math.isqrt(n); return h if h*h==n else None
def point(D,R,J,N1,rnd):
    us=[];ts=[];M=D
    for r in range(J):
        u=int(math.isqrt(D)//R)+rnd.randrange(N1)
        t=int((-u+math.isqrt(u*u+4*M))//2)+rnd.randrange(N1)
        us.append(u);ts.append(t);M+=u*u
    return us,ts
def check(lab,sym):
    vals=list(lab.values()); L=set(vals)
    if sym: L|={-v for v in vals}
    X=sorted(L); b1=0; b3=[]; npair=0
    for x in X:
        for ys in cwr(X,3):
            if x in ys: continue
            S=sum(ys)-x; Q=sum(y*y for y in ys)-x*x; h=sq(2*Q-S*S)
            if h is None or (S+h)%2: continue
            n,n2=(S+h)//2,(S-h)//2; k=(n in L)+(n2 in L)
            if k==2: npair+=1; continue
            if k==1: b1+=1; continue
            b3.append((x,ys,n,n2))
    return len(X)==len(vals)*(2 if sym else 1), b1, b3, npair
rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
for D,R,J,N1 in ((10**8,4,1,1000),(10**8,4,2,1000),(10**8,4,3,1000),(10**10,6,4,3000),(10**6,3,3,50),(10**5,3,3,20)):
    for sym in (False,True):
        tot=[0,0,0]; ex=[]
        for rep in range(5):
            us,ts=point(D,R,J,N1,rnd); lab,M=chain(D,us,ts)
            ok,b1,b3,npair=check(lab,sym); tot[0]+=(not ok); tot[1]+=b1; tot[2]+=len(b3)
            if b3 and len(ex)<2: ex.append((us,ts,b3[:2]))
        print(D,R,J,N1,'sym' if sym else 'gen','coincid',tot[0],'C1viol',tot[1],'C3viol',tot[2],'trivial pairs(last)',npair,flush=True)
        for e in ex: print('   ',e)
