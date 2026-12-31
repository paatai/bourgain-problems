import numpy as np, itertools, sympy as sp
rng=np.random.default_rng(1)
# ---- (7.3): exact identity with random real matrices (real inner product) ---------------------------
n,d3,d7=40,5,6
def sym():
    X=rng.normal(size=(n,n)); return (X+X.T)/2
A0,A1,B0,B1=[0.05*sym() for _ in range(4)]
G=rng.normal(size=(n,n))*0.05            # not symmetric (Volterra operator)
S3=rng.normal(size=(n,d3)); S7=rng.normal(size=(n,d7)); I=np.eye(n)
R=lambda A:np.linalg.inv(I-G@A); Rs=lambda A:np.linalg.inv(I-G.T@A)
xi0,xi1=R(A0)@S3,R(A1)@S3; ze0,ze1=R(A0)@S7,R(A1)@S7
q0=ze0.T@B0@xi0; q1=ze1.T@B1@xi1
om=Rs(A1)@G.T@B0@ze1; omp=Rs(A1)@G.T@B0@xi0
I1=ze1.T@(B1-B0)@xi1; I2=om.T@(A1-A0)@xi0; I3=(omp.T@(A1-A0)@ze0).T
print("(7.3) residual:",np.abs(q1-q0-(I1+I2+I3)).max(),"  size",np.abs(q1-q0).max())
# ---- Lemma 5.2(b)/7.3: d/dA of -<Sz, A(1-GA)^{-1}S psi> -------------------------------------------------
z=rng.normal(size=n); dA=sym(); h=1e-6
P=lambda A:-(z@A@R(A)@S7)
num=(P(A0+h*dA)-P(A0-h*dA))/(2*h)
print("derivative residual:",np.abs(num+ (Rs(A0)@z)@dA@(R(A0)@S7)).max())
# ---- phases of all sign patterns ------------------------------------------------------------------------
print("pattern  (s3,s6,sx), k_x/M, phase/M^2 = 49-9 s3-36 s6-k_x^2 sx")
for s3,s6,sx in itertools.product([1,-1],repeat=3):
    kx=sx*(7-3*s3-6*s6); print((s3,s6,sx),kx,49-9*s3-36*s6-sx*kx**2, "RESONANT" if 49-9*s3-36*s6-sx*kx**2==0 else "")
print("transitions 3M -> k' by et_{6M} and low waves (7.5.2):")
for s3,s6 in itertools.product([1,-1],repeat=2):
    k=3*s3+6*s6; print("  ",(s3,s6),"k'=",k,"phase",k*k-9*s3-36*s6)
print("transitions 7M -> k' by et_{6M} and low waves (III, 7.5.2):")
for s3,s6 in itertools.product([1,-1],repeat=2):
    k=7*s3+6*s6; print("  ",(s3,s6),"k'=",k,"phase",k*k-49*s3-36*s6)
print("7M <-> 3M by one big wave u_b (7.6.2, 7.6.4):")
for (k,kp) in [(7,3),(3,7)]:
    for s,sb in itertools.product([1,-1],repeat=2):
        b=sb*(kp-s*k); print("   %d->%d"%(k,kp),(s,sb),"b=",b,"phase",kp*kp-s*k*k-sb*b*b)
print("6M -> k' in N by one more wave b (Delta Z, N minus U6): phase k'^2-s36-sb b^2 = ", end="")
k,b=sp.symbols('k b')
print([sp.factor(sp.expand((s*k+sb*b)**2-s*k**2-sb*b**2)) for s in (1,-1) for sb in (1,-1)])
# ---- main coefficient, symmetries -------------------------------------------------------------------------
z,zb,a,ab=sp.symbols('z zb a ab')
for q in (2,3,4):
    f=z**(q+1)*zb**q; S=sp.diff(f,z,3)
    D=lambda F,a,ab: sp.diff(F,z)*a+sp.diff(F,zb)*ab
    print("q=",q,"S=",S," D_{iz}S+2iS =",sp.simplify(D(S,sp.I*z,-sp.I*zb)+2*sp.I*S),
      " D_{iz}V=",sp.simplify(D(sp.diff(f,z),sp.I*z,-sp.I*zb)))
