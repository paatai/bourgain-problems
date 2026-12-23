# Sanity check for Section 8 (not part of a proof): exact recursion for the state
# distribution of the killed walk; checks (w4), p_K >= 1/2, sum q_m >= L^2 n0/3, sampled sum >= n0/3.
import numpy as np, math
def run(L,n0):
    K=16*L*L*n0
    N=1
    while N<64*K: N*=2
    th=1-8.0/N
    # leb[beta,i] = Lebesgue measure of alive intervals in state (beta,i)
    leb=np.zeros((n0,2*L+1)); leb[0,L]=1.0
    top=0.0; q=[]; alive=[]; wb=0.0
    beta=np.arange(n0)[:,None]; i=np.arange(2*L+1)[None,:]
    val=2.0**beta*i/L
    for m in range(K):
        q.append((leb*val).sum()); alive.append(leb.sum()); wb+=(leb*2.0**beta).sum()
        new=np.zeros_like(leb)
        new[:,2:2*L]+=0.5*th*leb[:,1:2*L-1]          # up, staying in the block
        new[:,1:2*L-1]+=0.5*th*leb[:,2:2*L]          # down, not to 0
        up=0.5*th*leb[:,2*L-1]                       # reach 2L
        if n0>1: new[1:,L]+=up[:-1]
        top+=up[-1]*2.0**n0
        leb=new
    q=np.array(q); alive=np.array(alive)
    m=np.arange(K)
    ok4=np.all(alive<=3*np.exp(-m/(4*L*L))+1e-300)
    samp=q[::L*L].sum()
    print("L=%d n0=%d K=%d log2N=%d | (w4) %s | p_K=%.4f (>=.5) | sum q/(L^2 n0)=%.3f (>=1/3) | sampled/n0=%.3f (>=1/3) | sum 2^b|I|/(L^2 n0)=%.3f"
          %(L,n0,K,int(math.log2(N)),ok4,top,q.sum()/(L*L*n0),samp/n0,wb/(L*L*n0)))
for L in (2,4,8,16):
    for n0 in (1,2,4,8,16):
        run(L,n0)
