# check of "the phases of all 60 cells lie on an arc of about 15 percent of the circle" (0/1, A=70, eps=1e-8, kappa/pi=.25, seed 41, second energy of a30.c)
# q=1: with n_K=(K+c-x)/eps' the phase at the resonance K is P_K = y - (K+c-x)^2/(2 eps') - (K+c-x)/2 mod 1 (c = position of the resonance in frequency; its value only adds a common phase and a constant step)
import ctypes; from fractions import Fraction as Q
libc=ctypes.CDLL('libc.so.6'); import numpy as np
def R64():
    r=0
    for _ in range(5): r=((r<<15)&(2**64-1))^(libc.rand()&0x7fff)
    return r
libc.srand(41); D=[(R64(),R64()) for _ in range(4)]
a64=int(np.longdouble(1e-8)*np.longdouble(2)**64); e=Q(a64,2**64); print('1/eps of the program =',float(1/e))
for i,t in enumerate((.15,.25,.35,.42)):
    X,Y=D[i]; x,y=Q(X,2**64),Q(Y,2**64); k0=Q(int(round(t*1000)),1000)/2   # Bragg frequency: x+n eps = +-kappa/pi = +-t (mod 1), so c=+-t; use both
    for sg in (1,-1):
        c=sg*Q(int(round(t*1000)),1000); P=[]
        for K in range(1,61):
            u=K+c-x; P.append(float((y-u*u/(2*e)-u/2)%1))
        P=np.array(P); st=np.diff(P); st=(st+.5)%1-.5; ang=np.sort(P); gap=np.diff(np.concatenate([ang,[ang[0]+1]])).max()
        print('t=%.2f c=%+.2f x=%.12f x/eps mod 1=%.5f: steps per cell %.5f ... %.5f; shortest arc with all 60 phases: %.3f of the circle; |mean e(P)|=%.2f'%(t,float(c),float(x),float((x/e)%1),st[0],st[-1],1-gap,abs(np.mean(np.exp(2j*np.pi*P)))))
