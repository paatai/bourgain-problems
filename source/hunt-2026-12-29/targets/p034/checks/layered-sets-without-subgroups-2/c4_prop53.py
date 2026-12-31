import math
# Prop 5.3(b): for k=4 r log y, y=3lr>=3: k log2 > r log(kl+1)
bad=0
for r in range(1,400):
    for l in (1,1.5,2,3,5,10,50,1000):
        y=3*l*r; k=4*r*math.log(y)
        if not k*math.log(2)>r*math.log(k*l+1): bad+=1
        if not abs(k*l-(4/3)*y*math.log(y))<1e-6*max(1,k*l): bad+=1
print('5.3(b) violations',bad)
# brute force q(B) for all of {-1,0,1}^2, {0,1}^3 etc
import itertools
def q(B):
    B=[b for b in B if any(b)]; best=0
    def rec(i,sums,size):
        nonlocal best
        best=max(best,size)
        for j in range(i,len(B)):
            if size+len(B)-j<=best: return
            t=B[j]; new={tuple(x+y for x,y in zip(s,t)) for s in sums}
            if new.isdisjoint(sums): rec(j+1,sums|new,size+1)
    rec(0,{tuple([0]*len(B[0]))},0); return best
for n in (1,2,3):
    B=list(itertools.product((0,1),repeat=n)); print('q({0,1}^%d)='%n,q(B),'bound',4*n*math.log(3*n))
B=list(itertools.product((-1,0,1),repeat=2)); print('q({-1,0,1}^2)=',q(B),'bound',4*2*math.log(6))
for N in (3,5,8,12,16): print('q([1,%d])='%N,q([(i,) for i in range(1,N+1)]),'bound',4*math.log(3*N))
