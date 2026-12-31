# literal reading of "the same holds for the translates of any finite H ... at most C (log N)^2 such": false for overlapping translates
# Lambda={2^i} (Sidon, hence (S)), H={0..N-1}, N=2^n : number of y with |Lambda cap (y+H)|>=K
for n in (8,12,16,20):
    N=2**n
    L=[2**i for i in range(0,n+3)]
    for K in (3,5):
        import bisect
        c=0
        for y in range(-N,2*N):
            if bisect.bisect_left(L,y+N)-bisect.bisect_left(L,y)>=K: c+=1
        print('N=2^%d K=%d rich translates %d, (log N)^2=%.0f'%(n,K,c,(n*0.693)**2))
