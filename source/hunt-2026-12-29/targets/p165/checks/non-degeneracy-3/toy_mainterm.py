# Toy test of the coefficient A = D_z S(p) + i(al_6+al_3+al_{-2}-al_7) S(p) of the main term (7.5)-(7.8), 7.7.
# NLS i u_t + u_xx = |u|^{P-1} u on R/2piZ, P=5 or 7, V_0=0.  u = p + e6 u6 + e3 u3 + e2 u_{-2} + ... in the algebra e_i^2=0
# (exact trilinear derivative at 0), Z solves i Z_t + Z_xx = A_u Z + r backward, Z(T)=0, r a low-frequency source.
# Compare the trilinear part of Z(0) near the frequency 7M with R(0), where
#   i R_t + R_xx = V(p) R + A u6 u3 u_{-2},  R(T)=0.
import numpy as np, sys, time
import scipy.fft as sf
P=int(sys.argv[1]); M=int(sys.argv[2]); T=float(sys.argv[3]); cfl=float(sys.argv[4])
q=(P-1)//2
N=2*(11*M+48)
N=sf.next_fast_len(N)
k=np.fft.fftfreq(N,1.0/N); x=2*np.pi*np.arange(N)/N
k2=k**2
subs=[(S,[A for A in range(8) if (A&S)==A]) for S in range(8)]
pairs=[(S,A,S^A) for S,l in subs for A in l]
def mul(a,b):
    out=np.zeros((8,N),complex)
    for S,A,B in pairs: out[S]+=a[A]*b[B]
    return out
F=lambda y: sf.fft(y,axis=-1); iF=lambda y: sf.ifft(y,axis=-1)
KI=np.array([6,3,-2,7])*M
lin_u=-1j*k2
lin_al=-2j*KI[:,None]*k[None,:]
low=np.abs(k)<=40
def nonlin_u(uh):
    u=iF(uh); w=mul(u,np.conj(u)); w2=mul(w,w)
    f=mul(w2,u) if P==5 else mul(mul(w2,w),u)
    return -1j*F(f)
r0=1.0+0.5*np.exp(1j*x)-0.3j*np.exp(-1j*x)
def nonlin_all(st):
    uh,zh,rh,ah=st
    u=iF(uh); z=iF(zh); R=iF(rh); al=iF(ah).real
    w=mul(u,np.conj(u)); w2=mul(w,w); u2=mul(u,u)
    if P==5:
        f=mul(w2,u); V=3*w2; U=2*mul(w,u2)
    else:
        w3=mul(w2,w); f=mul(w3,u); V=4*w3; U=3*mul(w2,u2)
    az=mul(V,z)+mul(U,np.conj(z)); az[0]+=r0
    p=u[0]; zz=z[0]; ap2=np.abs(p)**2
    if P==5:
        S=6*np.conj(p)**2; DS=12*np.conj(p)*np.conj(zz); vp=12*ap2*np.real(np.conj(p)*zz)
    else:
        S=24*p*np.conj(p)**3; DS=24*(zz*np.conj(p)**3+3*p*np.conj(p)**2*np.conj(zz)); vp=24*ap2**2*np.real(np.conj(p)*zz)
    tri=u[1]*u[2]*u[4]
    # three candidates for the coefficient: correct one; without phases; with + al_7
    src=np.stack([(DS+1j*(al[0]+al[1]+al[2]-al[3])*S)*tri, DS*tri, (DS+1j*(al[0]+al[1]+al[2]+al[3])*S)*tri])
    fr=V[0].real[None,:]*R+src
    avh=np.repeat(F(vp.astype(complex))[None,:],4,0)*low[None,:]
    return [-1j*F(f),-1j*F(az),-1j*F(fr),-avh]
def step(st,h,E2,E1,nl):
    a=nl(st)
    b=nl([e*(y+0.5*h*g) for e,y,g in zip(E2,st,a)])
    c=nl([e*y+0.5*h*g for e,y,g in zip(E2,st,b)])
    d=nl([e1*y+h*e2*g for e1,e2,y,g in zip(E1,E2,st,c)])
    return [e1*y+h/6*(e1*g1+2*e2*(g2+g3)+g4) for e1,e2,y,g1,g2,g3,g4 in zip(E1,E2,st,a,b,c,d)]
nst=int(np.ceil(T*100*M*M/cfl)); h=T/nst
u0=np.zeros((8,N),complex)
u0[0]=0.7+0.25*np.exp(1j*x)+0.2j*np.exp(-1j*x)
u0[1]=np.exp(1j*KI[0]*x); u0[2]=np.exp(1j*KI[1]*x); u0[4]=np.exp(1j*KI[2]*x)
uh=F(u0); t0=time.time()
E2=[np.exp(lin_u*h/2)]; E1=[np.exp(lin_u*h)]
s=[uh]
for n in range(nst): s=step(s,h,E2,E1,lambda st:[nonlin_u(st[0])])
print("P",P,"M",M,"N",N,"steps",nst,"forward done",round(time.time()-t0,1),"s",flush=True)
h=-h
E2=[np.exp(lin_u*h/2)]*2+[np.exp(lin_u*h/2)]+[np.exp(lin_al*h/2)]
E1=[np.exp(lin_u*h)]*2+[np.exp(lin_u*h)]+[np.exp(lin_al*h)]
st=[s[0],np.zeros((8,N),complex),np.zeros((3,N),complex),np.zeros((4,N),complex)]
for n in range(nst): st=step(st,h,E2,E1,nonlin_all)
err_u=np.max(np.abs(iF(st[0])-u0))
win=np.where(np.abs(k-7*M)<=6)[0]
Z7=st[1][7][win]/N; R=st[2][:,win]/N
al0=iF(st[3]).real
print("reversibility error of u:",err_u,"  max|alpha_i(0)|:",[round(float(v),4) for v in np.max(np.abs(al0),axis=1)])
nz=np.linalg.norm(Z7)
print("|Z_{632}(0)| near 7M:",nz,"  rel. error  correct A: %.4f   without phases: %.4f   with +alpha_7: %.4f"%tuple(np.linalg.norm(Z7-R[i])/nz for i in range(3)),"  total",round(time.time()-t0,1),"s",flush=True)
