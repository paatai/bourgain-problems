# Lists works citing a given DOI (OpenAlex); stores json in refs/cites. usage: python3 openalex_cites.py name doi
import json,sys,urllib.request,urllib.parse,time
name,doi=sys.argv[1:3]
def get(u):
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'litcheck/1.0'}),timeout=60))
        except Exception as e: err=e; time.sleep(3*(i+1))
    raise err
w=get('https://api.openalex.org/works/https://doi.org/'+doi); wid=w['id'].split('/')[-1]
print(name,wid,w['title'],w['cited_by_count'])
cur='*'; out=[]
while cur:
    d=get(f'https://api.openalex.org/works?filter=cites:{wid}&per-page=200&cursor={urllib.parse.quote(cur)}&select=id,doi,title,publication_date,authorships,primary_location')
    out+=d['results']; cur=d['meta'].get('next_cursor')
    if not d['results']: break
json.dump(out,open(f'oa_{name}.json','w'))
for x in sorted(out,key=lambda x:x['publication_date'] or ''):
    print(x['publication_date'],'|',(x['title'] or '')[:130],'|',', '.join(a['author']['display_name'] for a in x['authorships'][:3]),'|',x['doi'])
