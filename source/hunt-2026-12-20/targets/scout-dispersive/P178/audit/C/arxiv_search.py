# Audit C: short own literature search (arXiv API), 22 December 2026
import urllib.request, urllib.parse, re, time
Q=['all:"Ginzburg-Landau" AND all:Jacobian',
   'abs:"Ginzburg-Landau" AND abs:"vortex lines"',
   'abs:"Ginzburg-Landau" AND abs:"interior estimates"',
   'abs:"Ginzburg-Landau" AND abs:vorticity AND abs:bounded AND abs:three',
   'abs:"Ginzburg-Landau" AND abs:"minimal connection"',
   'abs:"Ginzburg-Landau" AND abs:minimizers AND abs:"H^{1/2}"',
   'abs:"Ginzburg-Landau" AND abs:"Bourgain"',
   'abs:"Ginzburg-Landau" AND abs:minimizers AND abs:"codimension two"',
   'abs:"Ginzburg-Landau" AND abs:"a priori" AND abs:minimizers AND abs:independent AND abs:boundary',
   'abs:"harmonic maps" AND abs:singularities AND abs:minimizing AND abs:"boundary data" AND abs:"linear law"',
   'abs:"Ginzburg-Landau" AND abs:"clearing-out"',
   'abs:"Ginzburg-Landau" AND abs:potential AND abs:minimizers AND abs:"up to the boundary"']
for q in Q:
    u="https://export.arxiv.org/api/query?search_query="+urllib.parse.quote(q)+"&max_results=60&sortBy=submittedDate"
    try:
        t=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read().decode()
    except Exception as e:
        print("==",q,"ERROR",e); continue
    n=re.search(r'totalResults>(\d+)<',t); print("==",q,"| total",n.group(1) if n else "?")
    for e in re.findall(r'<entry>(.*?)</entry>',t,re.S):
        i=re.search(r'<id>(.*?)</id>',e).group(1).split('/abs/')[-1]; ti=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1)); p=re.search(r'<published>(.*?)</published>',e).group(1)[:4]
        print("  ",p,i,ti[:130])
    time.sleep(3)
