# Prop 5.2: Poisson lower bound, covol(N)=covol(Z^m cap V), Hadamard; exact integer kernel bases via fraction-free HNF
import random, math, itertools
from fractions import Fraction
random.seed(7)
def kernel_basis(M):  # M r x m integer rows; returns basis of ker in Z^m by unimodular column ops
    r=len(M); m=len(M[0]); A=[row[:] for row in M]; U=[[int(i==j) for j in range(m)] for i in range(m)]
    col=0
    for i in range(r):
        while True:
            nz=[j for j in range(col,m) if A[i][j]!=0]
            if len(nz)<=1: break
            jm=min(nz,key=lambda j:abs(A[i][j]))
            for j in nz:
                if j!=jm:
                    q=A[i][j]//A[i][jm]
                    for k in range(r): A[k][j]-=q*A[k][jm]
                    for k in range(m): U[k][j]-=q*U[k][jm]
        nz=[j for j in range(col,m) if A[i][j]!=0]
        if nz:
            j=nz[0]
            for k in range(r): A[k][j],A[k][col]=A[k][col],A[k][j]
            for k in range(m): U[k][j],U[k][col]=U[k][col],U[k][j]
            col+=1
    return [[U[k][j] for k in range(m)] for j in range(col,m)], col
def det(G):
    n=len(G); G=[[Fraction(x) for x in row] for row in G]; d=Fraction(1)
    for i in range(n):
        p=next((k for k in range(i,n) if G[k][i]!=0),None)
        if p is None: return Fraction(0)
        if p!=i: G[i],G[p]=G[p],G[i]; d=-d
        d*=G[i][i]
        for k in range(i+1,n):
            f=G[k][i]/G[i][i]
            for l in range(i,n): G[k][l]-=f*G[i][l]
    return d
def gram(B): return [[sum(a*b for a,b in zip(u,v)) for v in B] for u in B]
cnt=0
for t in range(300):
    m=random.randint(2,6); n=random.randint(1,3); H=random.randint(1,4)
    M=[[random.randint(-H,H) for _ in range(m)] for _ in range(n)]
    B,r=kernel_basis(M)
    if r==0 or m<2*r: continue
    for b in B: assert all(sum(x*y for x,y in zip(row,b))==0 for row in M)
    cov2=det(gram(B))
    # r independent rows
    rows=[]
    for row in M:
        if det(gram(rows+[row]))!=0: rows.append(row)
    assert len(rows)==r
    had=(H*H*m)**r
    assert cov2<=det(gram(rows))<=had
    # theta sum over kernel: enumerate small vectors of Z^m in kernel
    for beta in (0.3,0.8,1.5):
        R=4 if beta<1 else 3
        if (2*R+1)**m>200000: continue
        s=0.0
        for k in itertools.product(range(-R,R+1),repeat=m):
            if all(sum(x*y for x,y in zip(row,k))==0 for row in M): s+=math.exp(-beta*sum(x*x for x in k))
        lower=(math.pi/beta)**((m-r)/2)/math.sqrt(cov2)
        tail=1e-2 if beta>=0.8 else 6e-2
        assert s*(1+tail)>=lower,(s,lower,M,beta)
        C0=s*(1+tail)
        # conclusion of the proposition with the best c1
        c1=m/(r*math.log(H*H*m)) if H*H*m>1 else 1
        beta0=math.pi*math.exp(-4*math.log(C0)-2/c1)
        assert beta>=beta0*0.999
        cnt+=1
print('Prop 5.2 checks',cnt)
# counting vectors with |x|^2<=l : <= (2m+1)^l
for m in (1,2,3,4,5):
    for l in (1,2,3,4):
        c=sum(1 for x in itertools.product(range(-2,3),repeat=m) if sum(a*a for a in x)<=l)
        assert c<=(2*m+1)**l
print('count ok')
