from slp import *
# start: comb A=5, width w, degree D ; first without q>=2
D=int(sys.argv[1]);A=float(sys.argv[2]);w=float(sys.argv[3]);useq=int(sys.argv[4]);Hm=float(sys.argv[5]);tm=float(sys.argv[6]);tag=sys.argv[7]
n=np.arange(1,D+1);c=np.zeros(2*D);c[0::2]=-2*A*np.exp(-2*(np.pi*n*w)**2)
if len(sys.argv)>8:
    c0=np.load(sys.argv[8]);c=np.zeros(2*D);m=min(2*D,len(c0));c[:m]=c0[:m]
P=S(D,Ny=120,Nq=12,useq=bool(useq));F=S(D,Ny=400,Nq=32,useq=bool(useq))
v,i=F.value(c,Hm);print('start',v,i,'n',P.n)
c,v,i=slp(P,F,c,0.3,iters=200,Hmax=Hm,tmax=tm)
np.save(f'slp_{tag}.npy',c);print('end',v,i,'norm',np.sqrt((c**2).sum()));print(np.round(c,3).tolist())
