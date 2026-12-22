import cmath, math, random
A = ((-2,-1),(-1,-1))
def mul(A,x): return tuple(A[i][0]*x[0]+A[i][1]*x[1] for i in (0,1))
def inv(A):
    d = A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return ((A[1][1]*d,-A[0][1]*d),(-A[1][0]*d,A[0][0]*d))
al = (-2/5,1/5)
v = lambda x: 2*sum(math.cos(2*math.pi*(k[0]*x[0]+k[1]*x[1])) for k in [(1,0),(0,1),(2,1),(3,2)])
f = lambda x: v((x[0]+al[0],x[1]+al[1]))-1
U0 = lambda x: math.cos(2*math.pi*x[0])-math.cos(2*math.pi*mul(A,x)[0])
U = lambda x: U0((x[0]+al[0],x[1]+al[1]))
Ai = inv(A)
m = 0
for _ in range(1000):
    x = (random.random(),random.random())
    m = max(m, abs(U(mul(A,x))+U(mul(Ai,x)) + (0-f(x))*U(x)))
print('A-I alpha', mul(((-3,-1),(-1,-2)),al), 'max residual of (1.2) with eps=-1, E=0, lambda=1:', m)
print('coefficient at (3,2):', cmath.exp(2j*math.pi*(3*al[0]+2*al[1])), cmath.exp(-2j*math.pi*4/5))
