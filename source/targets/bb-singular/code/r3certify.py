import numpy as np, sympy as sp
from fractions import Fraction
L=np.load('r3_example_3.npy')
y,z=sp.symbols('y z')
den=20
facs=[]
for s in range(4):
    U,S,Vt=np.linalg.svd(L[s]); a=U[:,:2]*S[:2]; b=Vt[:2].T
    aQ=[[sp.Rational(round(a[i,j]*den),den) for j in range(2)] for i in range(3)]
    bQ=[[sp.Rational(round(b[i,j]*den),den) for j in range(2)] for i in range(3)]
    facs.append((sp.Matrix(aQ),sp.Matrix(bQ)))
LQ=[A*B.T for A,B in facs]
for M in LQ: print(M.tolist(), 'det=',M.det(), 'rank=',M.rank())
# span dimension
print('dim span =', sp.Matrix([list(M) for M in LQ]).rank())
def minors(eta):
    C=sp.Matrix.hstack(*[M*eta for M in LQ])  # 3x4
    return [sp.expand(C[:, [j for j in range(4) if j!=k]].det()) for k in range(4)]
# affine chart eta=(1,y,z)
ms=minors(sp.Matrix([1,y,z]))
G=sp.groebner(ms, z, y, order='lex', domain='QQ')
uni=[g for g in G.exprs if g.free_symbols<= {y}]
print('GB size',len(G.exprs),'univariate in y:', [sp.degree(g,y) for g in uni])
for g in uni:
    rr=sp.Poly(g,y).count_roots()  # real roots count
    print('real roots of univariate:', rr)
# chart at infinity eta=(0,1,z)
mi=minors(sp.Matrix([0,1,z]))
g=sp.Poly(sp.gcd_list(mi),z)
print('infinity chart minors:', mi); print('infinity chart gcd degree', g.degree(), 'real roots', g.count_roots() if g.degree()>0 else 0)
print('eta=(0,0,1) minors', minors(sp.Matrix([0,0,1])))
# numeric double-check min singular value for rational matrices
Ln=np.array([np.array(M.tolist(),dtype=float) for M in LQ])
def smin(E):
    C=np.einsum('sij,gj->gis',Ln,E); return np.linalg.svd(C,compute_uv=False)[:,-1]
i=np.arange(200000)+0.5; phi=np.arccos(1-2*i/len(i)); th=np.pi*(1+5**0.5)*i
E=np.stack([np.cos(th)*np.sin(phi),np.sin(th)*np.sin(phi),np.cos(phi)],1)
print('grid min sigma (rational example):', smin(E).min())
