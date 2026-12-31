import numpy as np,sys
for fn in sys.argv[1:]:
    M,W,C,seed=[int(x) for x in fn.split('/')[-1][3:-4].split('_')]
    f=open(fn,'rb'); nk,nl=np.fromfile(f,np.int32,2); b=np.fromfile(f,np.complex128).reshape(nk,nl)
    s=np.linalg.svd(b,compute_uv=False)
    h2=(s**2).sum(); H=M**-0.5*np.sqrt(2*np.pi*C*M*0.5*1.75/1.0); # |A|~1 on a box of length 2 pi C M: ||A||_{L2(tx)} = (2 pi C M T mean|A|^2)^{1/2}, mean|A|^2=1+0.34+0.41=1.75
    s0=H/np.sqrt(M*W)
    print(f"M={M} W={W} C={C} dim={nk}x{nl}  h/H={np.sqrt(h2)/H:.3f}  smax/s0={s[0]/s0:.2f} median/s0={np.median(s)/s0:.3f}  #(s>=0.2 s0)/(MW)={np.sum(s>=0.2*s0)/(M*W):.2f}  #(s>=0.5 s0)/(MW)={np.sum(s>=0.5*s0)/(M*W):.2f}  S1/((MW)^.5 H)={s.sum()/(np.sqrt(M*W)*H):.2f} S4^4/(2 kB h2) scale={(s**4).sum()/(s0**2*h2):.2f}")
