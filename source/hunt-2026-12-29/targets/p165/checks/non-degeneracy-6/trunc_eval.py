# geometric means over the samples and slopes for the outputs of trunc_test.cpp
import sys,math,re
for fn in sys.argv[1:]:
    A={};B={};n=0;head=None
    for l in open(fn):
        if not l.startswith('q='): continue
        parts=l.split('|'); n+=1; head=re.sub(r'seed=\d+ ','',l.split('rms')[0])
        for x in l.split(' | ')[1:]:
            a=x.split(); L=int(a[0]); A.setdefault(L,[]).append(math.log(float(a[1]))); B.setdefault(L,[]).append(math.log(float(a[2])))
    if not n: continue
    print(head,'samples',n)
    Ls=sorted(A)
    for nm,D in (('with v   ',A),('without v',B)):
        m=[sum(D[L])/len(D[L]) for L in Ls]
        sl=[(m[i+1]-m[i])/math.log(2) for i in range(len(m)-1)]
        k=[i for i,L in enumerate(Ls) if L>=16]
        xs=[math.log(Ls[i]) for i in k]; ys=[m[i] for i in k]; xm=sum(xs)/len(xs); ym=sum(ys)/len(ys)
        fit=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/sum((x-xm)**2 for x in xs)
        print('  ',nm,' '.join('%d: %.2e'%(L,math.exp(v)) for L,v in zip(Ls,m)),' local slopes',' '.join('%.2f'%s for s in sl),' fit for Lam >= 16: %.2f'%fit)
