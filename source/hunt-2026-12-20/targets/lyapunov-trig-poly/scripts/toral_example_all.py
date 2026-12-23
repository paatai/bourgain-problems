# identity u_{n+1}+u_{n-1} = a(A^n x) u_n with u_n = cos th_n - cos th_{n+1}, for every hyperbolic A in SL_2(Z);
# a = sin((t-1)s) sin((t+1)d)/(sin s sin d) - 1, s=(th_0+th_1)/2, d=(th_0-th_1)/2.  Exact check with Laurent polynomials.
import itertools, random, math
from collections import defaultdict
def mul(P,Q):
    R=defaultdict(int)
    for a,c in P.items():
        for b,d in Q.items(): R[(a[0]+b[0],a[1]+b[1])]+=c*d
    return {k:v for k,v in R.items() if v}
def add(P,Q,s=1):
    R=defaultdict(int)
    for k,v in P.items(): R[k]+=v
    for k,v in Q.items(): R[k]+=s*v
    return {k:v for k,v in R.items() if v}
def twocos(l): 
    R=defaultdict(int); R[l]+=1; R[(-l[0],-l[1])]+=1; return dict(R)
def U_half(m,l):
    # sin(m*s)/sin(s), 2s = l.x : sum_{j} e^{i(m-1-2j)s}, j=0..m-1 ; exponents in half units (returned doubled lattice: units l/2)
    sg=1
    if m<0: m,sg=-m,-1
    return {(m-1-2*j):sg for j in range(m)}
def a_poly(l0,l1,t):
    S=U_half(t-1,None); D=U_half(t+1,None)
    R=defaultdict(int)
    for i,c in S.items():
        for j,d in D.items():
            # i*(l0+l1)/2 + j*(l0-l1)/2
            v=(i*(l0[0]+l1[0])+j*(l0[0]-l1[0]), i*(l0[1]+l1[1])+j*(l0[1]-l1[1]))
            assert v[0]%2==0 and v[1]%2==0,(v,i,j)
            R[(v[0]//2,v[1]//2)]+=c*d
    R[(0,0)]-=1
    return {k:v for k,v in R.items() if v}
def act(l,M): return (l[0]*M[0][0]+l[1]*M[1][0], l[0]*M[0][1]+l[1]*M[1][1])
def inv(M): return [[M[1][1],-M[0][1]],[-M[1][0],M[0][0]]]
random.seed(1); cnt=0; traces=set()
mats=[]
for a,b,c,d in itertools.product(range(-6,7),repeat=4):
    if a*d-b*c==1 and abs(a+d)>2: mats.append([[a,b],[c,d]])
print(len(mats),'hyperbolic matrices with entries up to 6')
for M in mats:
    t=M[0][0]+M[1][1]
    if abs(t)>9: continue
    l0=(random.randint(-3,3),random.randint(-3,3))
    if l0==(0,0): l0=(1,0)
    l1=act(l0,M); l2=act(l1,M); lm=act(l0,inv(M))
    u0=add(twocos(l0),twocos(l1),-1); u1=add(twocos(l1),twocos(l2),-1); um=add(twocos(lm),twocos(l0),-1)
    ap=a_poly(l0,l1,t)
    assert add(add(u1,um),mul(ap,u0),-1)=={}, (M,l0)
    assert any(k!=(0,0) for k in ap)
    cnt+=1; traces.add(t)
print('identity exact for',cnt,'matrices, traces',sorted(traces))
print('cat map [[2,1],[1,1]], w=(1,0): a =',a_poly((1,0),(2,1),3))
# numerics for the cat map
P=2**127-1
def lyap(E,lam,N=400000,seed=5):
    random.seed(seed); x,y=random.randrange(P),random.randrange(P)
    v0,v1=1.0,0.3; s=0.0
    c=lambda k: math.cos(2*math.pi*((k%P)/P))
    for n in range(N):
        f=c(x)+c(y)+c(2*x+y)+c(3*x+2*y)
        v0,v1=(E-lam*f)*v0-v1,v0
        r=math.hypot(v0,v1); s+=math.log(r); v0/=r; v1/=r
        x,y=(2*x+y)%P,(x+y)%P
    return s/N
for E,l in ((1,2),(0.98,2),(1.02,2),(1.1,2),(0.9,2),(0,2),(2,2),(-1,2),(1,1.9),(1,2.1),(1,1),(1,3)):
    print('cat map, V=lam*f, f=cos x1+cos x2+cos(2x1+x2)+cos(3x1+2x2): lam',l,'E',E,'L=%.5f'%lyap(E,l))
