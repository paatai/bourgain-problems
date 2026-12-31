# Exponent check of the weight inequalities of Lemma 2.3 (W_+, W_-) and of Lemma 5.1 (X_h), my own scan
import numpy as np
cpp=1e-5; c5=2e-3; b=2e-2; B=1/cpp
lo=b; hi=2.0
x=np.concatenate([np.linspace(lo,hi,1500),1+np.linspace(-20*cpp,20*cpp,801)]); x=np.unique(x)
w=np.where(x<=1,np.minimum(B*(1-x),0.5-c5+0.5*x),np.minimum(B*(x-1),(x+1)*(0.5-c5)))
cost=-(x[:,None]+x[None,:])/2                           # (k k')^{-1/2}
far=np.abs(x[:,None]-x[None,:])>1e-12
up=w[None,:]-w[:,None]+cost                             # k -> k' in W_+
print('W_+ : max exponent of w(k\')/w(k)(kk\')^{-1/2} :',up[far].max(),'  (needed <= about -c5 =',-c5,')')
print('W_- : max exponent of w(k)/w(k\')(kk\')^{-1/2} :',(-w[None,:]+w[:,None]+cost)[far].max())
# low modes in W_+: ||F_L|| weight M^{1/2-c5} n1^2 ; L->k: k^{-1/2} (k>=16 n1); k->L: n1^{-3}k^{-1/2}; L->L n1^{-3}
print('W_+ L->k', (w-x/2-(0.5-c5+2*b)).max(), ' k->L',(0.5-c5+2*b-3*b-x/2-w).max(),' L->k~n1',w[0]-(0.5-c5+2*b),' k~n1->L',0.5-c5+2*b-3*b-w[0])
print('W_- L->k', (-w-x/2+0.5-c5-b).max(), ' k->L',(-0.5+c5+b-3*b-x/2+w).max(),' L->k~n1',-w[0]+0.5-c5-b,' k~n1->L',-0.5+c5+b-3*b+w[0])
h=np.maximum(0,(x-1)/2)
print('X_h: max exponent h(k\')/h(k)(kk\')^{-1/2}:',(h[None,:]-h[:,None]+cost)[far].max(),' L->k',(h-x/2-b).max(),' k->L',(b-3*b-x/2-h).max())
# (6.6): after the last visit to mu, sum over paths to lambda: exponent of best path relative to (lambda mu)^{-1/2}
g=np.linspace(b,2,300); n=len(g)
c=np.where(np.abs(g[:,None]-g[None,:])<0.004,-(g[:,None]+0*g[None,:])/4,-(g[:,None]+g[None,:])/2)
D=c.copy()
for it in range(8):                                      # longest (max) path exponents, intermediate frequencies <= mu
    D2=D.copy()
    for m in range(n):
        pass
    # max-plus product restricted to intermediate <= start
    for i in range(n):
        D2[i]=np.maximum(D[i],(D[i,:i+1,None]+c[:i+1,:]).max(axis=0))
    if np.allclose(D2,D): break
    D=D2
mask=(g[:,None]-g[None,:])>0.01
rel=D+(g[:,None]+g[None,:])/2
print('(6.6) paths mu->lambda<mu : max of [path exponent + (mu+lambda)/2] =',rel[mask].max())
