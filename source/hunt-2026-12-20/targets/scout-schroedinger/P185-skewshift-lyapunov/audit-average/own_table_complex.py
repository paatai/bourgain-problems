import re,collections
cur=None; tab=collections.OrderedDict()
for l in open('complex.txt'):
    m=re.match(r'# alpha=(\S+) lambda=(\S+) E=(\S+) n=(\S+) runs=(\d+)',l)
    if m: cur=m.groups(); tab.setdefault(cur,[]); continue
    m=re.search(r'=\s*([\d.]+) lambda\^2: \(L-L0\)/lambda\^2=(\S+) \+- (\S+)\s+formula (\S+)\s+difference (\S+)',l)
    if m and cur: tab[cur].append(tuple(float(v) for v in m.groups()))
print(len(tab),'cases; entries: (L(E+it)-L0)/formula at t = B*lambda^2')
for c in sorted(tab):
    print('%-7s lam=%-5s E=%-4s | '%c[:3]+' '.join('B=%g: %.3f(%.3f)'%(r[0],r[1]/r[3],r[2]/r[3]) for r in tab[c]))
mx=collections.defaultdict(float); mz=collections.defaultdict(float)
for c in tab:
    for r in tab[c]:
        mx[r[0]]=max(mx[r[0]],abs(r[1]/r[3]-1))
        lam=float(c[1]); t=r[0]*lam*lam
        mz[r[0]]=max(mz[r[0]],abs(r[1]-r[3])*lam**2/(lam**3/t**.5+lam**2*t))
for k in sorted(mx): print('B=%g: max |ratio-1| = %.4f, max |difference|/(lam^3 t^{-1/2}+lam^2 t) = %.4f'%(k,mx[k],mz[k]))
