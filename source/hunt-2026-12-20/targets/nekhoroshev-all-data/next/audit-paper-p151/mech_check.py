# Mechanical checks of a version of the paper: citations, order of the bibliography, labels, forbidden phrases, repeated words.
import re,sys
f=sys.argv[1]; s=open(f).read()
keys=re.findall(r'\\bibitem\[[^\]]*\]\{([^}]*)\}',s)
cited=set(k.strip() for m in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}',s) for k in m.split(','))
print('entries',len(keys),'cited',len(cited),'uncited',sorted(set(keys)-cited),'missing',sorted(cited-set(keys)))
body=s[s.find('\\begin{thebibliography}'):]
items=re.findall(r'\\bibitem\[[^\]]*\]\{([^}]*)\}\s*(.*)',body)
def sur(t):
    a=re.split(r',\s*\\emph',t)[0]; a=re.sub(r'\\[`\'"^H]\{?([A-Za-z])\}?',r'\1',a)
    names=re.split(r'\s+and\s+|,\s*',a); return [n.replace('~',' ').split()[-1].lower() for n in names if n.strip()]
order=[sur(t) for k,t in items]
for i in range(len(order)-1):
    if order[i]>order[i+1]: print('order?',items[i][0],order[i],'>',items[i+1][0],order[i+1])
labels=re.findall(r'\\label\{([^}]*)\}',s); refs=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',s))
print('labels',len(labels),'duplicate',[l for l in set(labels) if labels.count(l)>1],'unused',sorted(set(labels)-refs),'undefined',sorted(refs-set(labels)))
t=re.sub(r'\s+',' ',s)
for p in [r'\b(\w+) \1\b',r'\bsolves (the|Bourgain)',r'settle',r'\bfirst (growth|result|example)',r'power-like',r'powerlike',r'infinite cascade',r'tends to infinity',r'typical',r'generic data',r'wave turbulence',r'verified',r'refereed',r'experts',r'is necessary',r'every nonlinearity',r'full analogue',r'unbounded',r'cascade',r'disprove',r'translation invariant']:
    for m in re.finditer(p,t,re.I): print('%-22s'%p,'|',t[max(0,m.start()-70):m.end()+60])
