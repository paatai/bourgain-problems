import sys,time,urllib.parse,urllib.request,xml.etree.ElementTree as E
Q=[
 'all:"affine connected" AND all:idempotent',
 'all:"affine connectivity" AND all:coset',
 'abs:"idempotent theorem"',
 'abs:"coset ring"',
 'abs:"approximate spectral norm"',
 'abs:"approximate algebra norm"',
 'abs:"approximate Fourier" AND abs:cosets',
 'abs:"spectral norm" AND abs:cosets',
 'abs:"algebra norm" AND abs:cosets',
 'abs:"almost idempotent" AND cat:math.CA',
 'abs:"almost idempotent" AND cat:math.FA',
 'abs:"quasi-idempotent" AND abs:measures',
 'abs:"idempotent measures" AND abs:abelian',
 'abs:"Fourier-Stieltjes algebra" AND abs:idempotent',
 'abs:"Fourier-Stieltjes" AND abs:"stable sets"',
 'abs:"Cohen\'s idempotent"',
 'abs:"idempotent Schur multipliers"',
 'abs:"approximate gamma_2"',
 'abs:"arithmetic connectivity"',
 'abs:"arithmetically connected"',
]
ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
seen={}
for q in Q:
    u='http://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'max_results':60,'sortBy':'submittedDate','sortOrder':'descending'})
    for t in range(4):
        try:
            r=urllib.request.urlopen(u,timeout=40).read(); break
        except Exception as e:
            r=None; time.sleep(6)
    if r is None: print('##',q,'FAILED'); continue
    x=E.fromstring(r)
    print('##',q,'total',x.find('o:totalResults',ns).text)
    for e in x.findall('a:entry',ns):
        i=e.find('a:id',ns).text.split('/abs/')[-1]; ti=' '.join(e.find('a:title',ns).text.split()); d=e.find('a:published',ns).text[:10]
        au=', '.join(a.find('a:name',ns).text for a in e.findall('a:author',ns)[:4])
        mark='' if i not in seen else ' (seen)'
        seen[i]=1
        print('  ',d,i,'|',ti,'|',au,mark)
    time.sleep(3.2)
