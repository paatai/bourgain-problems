"""List all works that cite a given DOI, via OpenAlex (free tier)."""
import sys, json, time, urllib.parse, urllib.request
def get(u):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'audit-script'}),timeout=60) as r: return json.load(r)
        except Exception as e:
            err=e; time.sleep(4*(k+1))
    print('ERR',u,err); return None
for doi in sys.argv[1:]:
    w=get('https://api.openalex.org/works/https://doi.org/'+doi+'?select=id,title,publication_year,cited_by_count')
    if not w: continue
    print('###',doi,w['id'],w['title'],w['publication_year'],'cited by',w['cited_by_count'])
    cur='*'; wid=w['id'].split('/')[-1]
    while cur:
        r=get('https://api.openalex.org/works?filter=cites:%s&per-page=200&cursor=%s&select=id,title,publication_year,doi,authorships'%(wid,urllib.parse.quote(cur)))
        if not r: break
        for x in r['results']:
            au=', '.join(a['author']['display_name'] for a in x['authorships'][:4])
            print(x['publication_year'],'|',x['title'],'|',au,'|',x['doi'])
        cur=r['meta'].get('next_cursor')
        if not r['results']: break
    time.sleep(1)
