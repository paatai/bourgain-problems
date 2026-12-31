# (6.6): most expensive path from block mu to block lambda; factor k^{-1/4} for neighbours (ratio <= 8), (k k')^{-1/2} otherwise; the block mu is not visited again.
# Blocks are powers of 2; a, b, ... are log2 of the frequencies. Arithmetic only.
import heapq
def dist(mu, low):
    cost=lambda a,b: (max(a,b)/4.0 if abs(a-b)<=3 else (a+b)/2.0)
    d={mu:0.0}; pq=[(0.0,mu)]
    while pq:
        x,a=heapq.heappop(pq)
        if x>d[a]: continue
        for b in range(low,mu):
            nd=x+cost(a,b)
            if nd<d.get(b,1e9): d[b]=nd; heapq.heappush(pq,(nd,b))
    return d
for mu in (60,200,600):
    low=mu//50
    d=dist(mu,low)
    print('log2 mu =',mu)
    for m in range(1,7):
        l=mu-3*m
        print('  lambda = 8^-%d mu: path ~ 2^-%.2f, (lambda mu)^{-1/2} = 2^-%.2f'%(m,d[l],(l+mu)/2))
    ex=max((l+mu)/2-d[l] for l in range(low,mu-12+1))
    print('  max over lambda <= 8^-4 mu of log2[path/(lambda mu)^{-1/2}] = %.2f'%ex)
    print('  max over 8^-4 mu < lambda <= mu/2 of the same = %.2f (= %.3f log2 mu)'%(max((l+mu)/2-d[l] for l in range(mu-11,mu)),max((l+mu)/2-d[l] for l in range(mu-11,mu))/mu))
