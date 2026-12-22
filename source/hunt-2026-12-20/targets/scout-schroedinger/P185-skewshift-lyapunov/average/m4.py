# fourth moment over x of S_N(x)=sum_{n<N} e(n x + n(n-1)/2 alpha):
# exact formula N^2 + sum_{0<|a|<N} (sin(pi M a alpha)/sin(pi a alpha))^2, M=N-|a|
import numpy as np, math
def direct(N,al):
    n=np.arange(N); G=4*N
    xs=np.arange(G)/G
    S=np.exp(2j*np.pi*(np.outer(xs,n)+(n*(n-1)/2*al)[None,:])).sum(1)
    return np.mean(np.abs(S)**4)
def formula(N,al):
    a=np.arange(1,N); M=N-a
    s=np.sin(np.pi*((M*a*al)%1.0)); d=np.sin(np.pi*((a*al)%1.0))
    return N*N+2*np.sum((s/d)**2)
g=(math.sqrt(5)-1)/2; s2=math.sqrt(2)-1
for N in (5,17,40): print(N,direct(N,g),formula(N,g))
F=[1,1]
while F[-1]<3e5: F.append(F[-1]+F[-2])
print('golden mean, N=F_k:',[round(formula(N,g)/N/N,3) for N in F[8:26]])
print('golden mean, N=round(1.27*F_k):',[round(formula(int(1.27*N),g)/int(1.27*N)**2,3) for N in F[8:25]])
Ns=[int(1000*1.02**k) for k in range(300)]
v=[formula(N,g)/N/N for N in Ns]
print('golden mean over 300 N in [1000,3.8e5]: min %.3f max %.3f mean %.3f'%(min(v),max(v),np.mean(v)))
v=[formula(N,s2)/N/N for N in Ns]
print('sqrt2-1: min %.3f max %.3f mean %.3f'%(min(v),max(v),np.mean(v)))
