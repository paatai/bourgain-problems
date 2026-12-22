from slp import *
for k in (1,2,3,4):
    F=S(1,T=6.0,Ny=400,k=k,useq=False,dtmax=0.01)
    for lam in (5,8,10,12,13,14,15,16,17,18,20,25,30,40,60,100):
        c=np.array([lam,0.0]);lo,hi,_,_=F.main(c,False)
        print(k,lam,'maxE_k %.4f@%.4f  minE_k+1 %.4f@%.4f gap %.4f'%(lo.max(),F.y[lo.argmax()],hi.min(),F.y[hi.argmin()],hi.min()-lo.max()))
