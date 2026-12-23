"""arXiv API search helper for the audit (title / date / first lines of the abstract)."""
import sys, time, urllib.parse, urllib.request, re, xml.etree.ElementTree as ET
NS={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
def q(query,start=0,n=100):
    url="http://export.arxiv.org/api/query?"+urllib.parse.urlencode({'search_query':query,'start':start,'max_results':n,'sortBy':'submittedDate','sortOrder':'descending'})
    for k in range(5):
        try:
            with urllib.request.urlopen(url,timeout=60) as r: x=r.read()
            t=ET.fromstring(x); break
        except Exception as e:
            time.sleep(5*(k+1)); t=None
    if t is None: return -1,[]
    tot=int(t.find('o:totalResults',NS).text)
    out=[]
    for e in t.findall('a:entry',NS):
        out.append((e.find('a:id',NS).text.split('/abs/')[-1],e.find('a:published',NS).text[:10],re.sub(r'\s+',' ',e.find('a:title',NS).text),', '.join(a.find('a:name',NS).text for a in e.findall('a:author',NS)),re.sub(r'\s+',' ',e.find('a:summary',NS).text)))
    return tot,out
if __name__=='__main__':
    full=False; args=sys.argv[1:]
    if args[0]=='-a': full=True; args=args[1:]
    for query in args:
        tot,out=q(query)
        print(f"### {query}   total={tot}")
        for i,d,t,a,s in out:
            print(f"{i} | {d} | {t} | {a}")
            if full: print("     "+s)
        time.sleep(3)
