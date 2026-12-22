import sys,re,time,urllib.parse,urllib.request
def q(s,n=60):
    u="https://export.arxiv.org/api/query?"+urllib.parse.urlencode({"search_query":s,"max_results":n,"sortBy":"submittedDate","sortOrder":"descending"})
    for k in range(4):
        try:
            t=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read().decode()
            break
        except Exception as e:
            t=""; time.sleep(5*(k+1))
    tot=re.search(r'totalResults[^>]*>(\d+)<',t)
    print("===",s,"| total",tot.group(1) if tot else "?")
    for e in re.findall(r'<entry>(.*?)</entry>',t,re.S):
        i=re.search(r'<id>(.*?)</id>',e).group(1).split('/abs/')[-1]
        ti=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1))
        au=re.findall(r'<name>(.*?)</name>',e)
        print("  ",i,"|",ti,"|",", ".join(au[:4]))
    time.sleep(3)
for s in sys.argv[1:]: q(s)
