import json, urllib.request, urllib.parse, time
def get(u):
    for k in range(4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent':'Mozilla/5.0'}), timeout=40))
        except Exception as e:
            err=e; time.sleep(3*(k+1))
    return {'error':str(err)}
dois={'Bourgain 1980':'10.4064/sm-67-2-135-148','Hare 1990':'10.1016/0022-247x(90)90373-n','Girardi-Johnson 1995':'10.4153/cmb-1995-029-6','Lopez-Mena 1997':'10.1216/rmjm/1181071867','Lopez 1999':'10.1006/jmaa.1999.6553','LP-SA 2011':'10.1016/j.jmaa.2011.01.052','GM JFA78':'10.1016/0022-1236(88)90121-8','Memoir 378':'10.1090/memo/0378','Rosenthal JFA76':'10.1016/0022-1236(88)90039-0','Rosenthal Adv70':'10.1016/0001-8708(88)90050-3','GMS 1990':'10.1090/s0002-9947-1990-0962281-3','GMS 1987':'10.1090/s0002-9939-1987-0870785-2','GM 1985':'10.1016/0022-1236(85)90039-4','Argyros-Deliyanni 1992':'10.2140/pjm.1992.155.29','Rosenthal-Wessel 1989':'10.2140/pjm.1989.136.159','Girardi 1991':'10.2140/pjm.1991.148.59','LP-SA 2012 IJM':'10.1007/s11856-011-0209-z','LP-SA 2012 PAMS':'10.1090/s0002-9939-2012-11281-x','LP-SA 2013':'10.4064/sm219-3-3','LP 2010':'10.1016/j.jfa.2010.06.015','Schachermayer 1987 LNM':'10.1007/bfb0078139','Schachermayer 1987 TAMS':'10.1090/s0002-9947-1987-0902791-8','LNM1166':'10.1007/bfb0074693'}
seen={}
for n,d in dois.items():
    w=get('https://api.openalex.org/works/doi:'+urllib.parse.quote(d,safe='/():.'))
    if 'id' not in w: print('##',n,d,'NOT FOUND',w.get('error')); continue
    wid=w['id'].split('/')[-1]; print('##',n,'|',w.get('title'),'| cited',w.get('cited_by_count'))
    cur='*'
    while cur:
        r=get(f'https://api.openalex.org/works?filter=cites:{wid}&per-page=200&cursor={cur}&select=id,title,publication_year,doi')
        for x in r.get('results',[]):
            seen.setdefault(x['id'],(x.get('publication_year'),x.get('title'),x.get('doi'),[]))[3].append(n)
        cur=r.get('meta',{}).get('next_cursor') if r.get('results') else None
        time.sleep(0.3)
print(len(seen),'citing works')
for k,(y,t,d,l) in sorted(seen.items(), key=lambda z:(z[1][0] or 0)):
    print(y,'|',t,'|',d,'|',', '.join(l))
