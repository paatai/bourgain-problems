# key inequality of the second derivation of (1.1): for Q quasi-independent in Z, theta<=1/(2R):
#   sum_{|n_x|<=R, sigma(n)=w} theta^{s(n)} <= sum_{sigma(n)=0} theta^{s(n)} <= exp(2 theta^2 R^2 r)   for all w
import itertools, math, random
random.seed(11)
def is_qi(Q):
    s={0}
    for a in Q:
        n={x+a for x in s}
        if n&s: return False
        s|=n
    return True
cnt=0; mx=0
for t in range(400):
    r=random.randint(1,5); R=random.randint(1,4)
    if (2*R+1)**r>20000: continue
    Q=random.sample(range(1,40),r)
    if not is_qi(Q): continue
    for th in (1/(2*R),1/(4*R),1/(10*R*R)):
        d={}
        for n in itertools.product(range(-R,R+1),repeat=r):
            w=sum(a*b for a,b in zip(n,Q)); d[w]=d.get(w,0)+th**sum(1 for x in n if x)
        z=d[0]; b=math.exp(2*th*th*R*R*r)
        assert max(d.values())<=z+1e-12 and z<=b+1e-12,(Q,R,th,z,b)
        mx=max(mx,math.log(z)/(2*th*th*R*R*r)); cnt+=1
print('weighted count ok',cnt,'max ratio of logs',mx)
# constants of the one-step selection
for R in (2,3,10,1000):
    th=1/(240*R**3);
    assert th<=1/(2*R)
    # exponent per r: 2 th^2 R^2 - p/(8R), p=th/e^2
    e=2*th*th*R*R-th/(8*math.e**2*R)
    print(R,'exponent/(theta/R)=',e/(th/R))
# (M): F_{C6 q}(s)=F_q(C6 s); constants of 6.2
