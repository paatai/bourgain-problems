"""zbMATH Open search: prints id, year, authors, title, source and (optionally) review text."""
import sys, json, time, urllib.parse, urllib.request, urllib.error
full=False; a=sys.argv[1:]
if a[0]=='-a': full=True; a=a[1:]
for q in a:
    u='https://api.zbmath.org/v1/document/_search?page=0&results_per_page=60&search_string='+urllib.parse.quote(q)
    j=None
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'audit-script'}),timeout=60) as r: j=json.load(r); break
        except urllib.error.HTTPError as e:
            err=e
            if e.code==404: j={'status':{'nr_total_results':0},'result':[]}; break
            time.sleep(3*(k+1))
        except Exception as e:
            err=e; time.sleep(3*(k+1))
    print('###',q,'| total',(j or {}).get('status',{}).get('nr_total_results') if j else ('ERR '+str(err)))
    if not j: continue
    for x in j['result'] or []:
        t=(x.get('title') or {}).get('title'); au='; '.join(c['name'] for c in (x.get('contributors') or {}).get('authors',[]))
        s=(x.get('source') or {}).get('source'); y=x.get('year')
        print(x.get('identifier') or x.get('id'),'|',y,'|',au,'|',t,'|',s)
        if full:
            for e in x.get('editorial_contributions') or []:
                if e.get('text'): print('      ',e['text'][:1500].replace('\n',' '))
    time.sleep(1)
