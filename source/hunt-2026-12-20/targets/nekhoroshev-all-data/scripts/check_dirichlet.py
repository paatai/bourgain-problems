# Exact rational check of Lemma 4 of CONSTRUCTOR.md at given points (zeta, xi). Illustration only.
from itertools import product
from fractions import Fraction as F
import sys

def check(z, xi):
    x0, x1, x2 = z, xi+z, 1-xi+z
    m = xi*xi-xi+z; N = m+1
    X = [x0,-x0,x1,-x1,x2,-x2]
    assert len(set(X)) == 6 and m not in X and N not in X
    badA = 0
    for p in product(X, repeat=5):
        n = p[0]-p[1]+p[2]-p[3]+p[4]
        if n*n == p[0]**2-p[1]**2+p[2]**2-p[3]**2+p[4]**2:
            if sorted(map(abs,(p[0],p[2],p[4]))) != sorted(map(abs,(p[1],p[3],n))):
                badA += 1
    tuples = []
    for pos in range(5):
        for y in (m,-m):
            for q in product(X, repeat=4):
                p = list(q); p.insert(pos, y)
                if p[0]-p[1]+p[2]-p[3]+p[4] == N and p[0]**2-p[1]**2+p[2]**2-p[3]**2+p[4]**2 == N*N:
                    tuples.append(tuple(p))
    good = all(p[1]==x0 and p[3]==x0 and sorted((p[0],p[2],p[4]))==sorted((m,x1,x2)) for p in tuples)
    return badA, len(tuples), good

pts = [(F(1,2),F(7,2)),(F(1,3),F(10,3)),(F(1,5),F(16,5)),(F(1,10),F(31,10)),(F(1,7),F(22,7)),(F(1,2),F(9,2)),(F(1,2),F(20)),(F(1,3),F(50)),(F(2,7),F(41,3)),(F(3,11),F(17,5))]
nbad = 0
for z,xi in pts:
    r = check(z,xi)
    print('zeta',z,'xi',xi,'violations of (a):',r[0],'tuples in (b):',r[1],'as claimed:',r[2])
# density of bad points on a grid
tot = bad = 0; badlist=[]
for a in range(1,8):
    for b in range(24, 24+17):
        z, xi = F(a,8), F(b,8)
        r = check(z,xi); tot += 1
        if r[0] or r[1]!=6 or not r[2]:
            bad += 1; badlist.append((str(z),str(xi),r))
print('grid points', tot, 'bad', bad, badlist)
