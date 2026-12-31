# check of Lemma 2.3 (weights (2.7),(2.8)) with exponents; symbols replaced by a concrete admissible hierarchy
import numpy as np
cpp=1e-6; c5=60*cpp; c=2e-3; b=2e-2; B=1/cpp   # c''<<c5<<c<<b
def w(k): 
    return min(B*(1-k),0.5-c5+k/2) if k<=1 else min(B*(k-1),(k+1)*(0.5-c5))
grid=np.unique(np.concatenate([np.linspace(b,2,1601),1+np.linspace(-3e-6,3e-6,601),[1.0]]))
W=np.array([w(k) for k in grid])
worst_up=-9;worst_dn=-9
for i,k in enumerate(grid):
    kp=grid[i+1:]; wp=W[i+1:]
    if len(kp)==0: break
    up=wp-W[i]-(k+kp)/2; dn=W[i]-wp-(k+kp)/2
    j=np.argmax(up); 
    if up[j]>worst_up: worst_up=up[j]; au=(k,kp[j])
    j=np.argmax(dn)
    if dn[j]>worst_dn: worst_dn=dn[j]; ad=(k,kp[j])
print('W+ : max exponent of w(k\')/w(k)(kk\')^{-1/2} (up)  =',worst_up,'at',au,' need <= -c5 =',-c5)
print('W+ : max exponent of w(k)/w(k\')(kk\')^{-1/2} (down)=',worst_dn,'at',ad)
# low modes, W+: F_L weight (1/2-c5+2b); W-: weight -1/2+c5+b for L, -w(k) for k
near=b  # k<=16 n_1
def cost_L_to_k(k): return 0 if k<=near+1e-9 else -k/2
def cost_k_to_L(k): return -3*b+(0 if k<=near+1e-9 else -k/2)
lp=max(w(k)+cost_L_to_k(k)-(0.5-c5+2*b) for k in grid); lq=max((0.5-c5+2*b)+cost_k_to_L(k)-w(k) for k in grid)
mp=max(-w(k)+cost_L_to_k(k)-(-0.5+c5+b) for k in grid); mq=max((-0.5+c5+b)+cost_k_to_L(k)+w(k) for k in grid)
print('W+: L->k',lp,' k->L',lq,'  W-: L->k',mp,' k->L',mq,'  (b=',b,') all must be < -c5')
