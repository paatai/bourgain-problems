# Recent arXiv entries on observability for Schroedinger equations on tori (metadata only, read only).
import urllib.request, urllib.parse, re, html, time
qs=['abs:observability AND abs:Schrodinger AND abs:torus','abs:observability AND abs:Schrodinger AND abs:tori','abs:observability AND abs:Schrodinger AND abs:potential',
    'ti:observability AND abs:Schrodinger','abs:controllability AND abs:Schrodinger AND abs:torus','abs:"semiclassical measures" AND abs:torus']
seen={}
for q in qs:
    u="https://export.arxiv.org/api/query?"+urllib.parse.urlencode({"search_query":q,"sortBy":"submittedDate","sortOrder":"descending","max_results":30})
    d=""
    for a in range(3):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"reference-check/1.0"}),timeout=40).read().decode(); break
        except Exception as e:
            err=str(e); time.sleep(8)
    en=re.findall(r"<entry>(.*?)</entry>",d,re.S); print(f"{len(en):3d} hits: {q}" + ("" if d else "  FAILED "+err))
    for e in en:
        i=re.search(r"<id>.*?abs/(.*?)</id>",e).group(1); t=" ".join(html.unescape(re.search(r"<title>(.*?)</title>",e,re.S).group(1)).split())
        p=re.search(r"<published>(.*?)T",e).group(1); up=re.search(r"<updated>(.*?)T",e).group(1); au=", ".join(re.findall(r"<name>(.*?)</name>",e))
        seen[i]=(p,up,t,au)
    time.sleep(4)
for i,(p,up,t,au) in sorted(seen.items(),key=lambda x:x[1][0],reverse=True):
    if p>="2025-10": print(p,up,i,"|",t[:130],"|",au[:80])
print(len(seen),"entries in all")
