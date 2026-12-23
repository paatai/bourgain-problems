import sys, json, time, urllib.parse, urllib.request
for t in sys.argv[1:]:
    u='https://api.crossref.org/works?rows=3&query.bibliographic='+urllib.parse.quote(t)
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'audit-script (mailto:none@example.org)'}),timeout=60) as r: j=json.load(r); break
        except Exception as e: time.sleep(3*(k+1)); j=None
    print('###',t)
    if j:
        for x in j['message']['items']:
            print('  ',x.get('DOI'),'|',(x.get('title') or [''])[0],'|',', '.join(a.get('family','') for a in x.get('author',[])),'|',(x.get('container-title') or [''])[0],x.get('volume'),x.get('issue'),x.get('page'),(x.get('published') or x.get('issued') or {}).get('date-parts'))
    time.sleep(1)
