import sys,time,urllib.parse,urllib.request,xml.etree.ElementTree as E
Q=[
 'abs:"small spectral norm" AND abs:abelian',
 'abs:"spectral norm" AND abs:"abelian groups" AND abs:Boolean',
 'abs:"Wiener algebra" AND abs:"indicator function" AND abs:cosets',
 'abs:"Fourier algebra" AND abs:"close to" AND abs:"indicator functions"',
 'abs:"Fourier-Stieltjes" AND abs:"almost" AND abs:"integer-valued"',
 'abs:"integer-valued functions" AND abs:"Fourier algebra"',
 'abs:"1-based" AND abs:"stable" AND abs:"Fourier"',
 'abs:"stable subsets" AND abs:"abelian groups" AND abs:"cosets"',
 'abs:"Boolean combination of cosets"',
 'abs:"boolean combinations of cosets"',
 'abs:"stable" AND abs:"Boolean combination" AND abs:"cosets"',
 'abs:"weakly normal" AND abs:group AND abs:stable',
 'abs:"randomized communication" AND abs:"abelian group" AND abs:"cosets"',
 'abs:"constant-cost" AND abs:"communication" AND abs:"coset"',
 'abs:"weakly almost periodic" AND abs:"coset" AND abs:"idempotent"',
 'abs:"Littlewood conjecture" AND abs:"idempotent"',
 'all:"Cheung" AND all:"Hatami" AND abs:"locally compact"',
 'abs:"quantitative" AND abs:"idempotent" AND abs:"locally compact"',
 'abs:"Schur multipliers" AND abs:"approximate" AND abs:"blocky"',
 'abs:"parity decision tree" AND abs:"abelian"',
 'abs:"ultraproduct" AND abs:"Fourier-Stieltjes"',
 'abs:"compactness" AND abs:"idempotent theorem"',
 'abs:"Riesz products" AND abs:"idempotent"',
 'abs:"affine embeddings" AND abs:"spectral norm"',
]
ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
seen={}
for q in Q:
    u='http://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'max_results':40,'sortBy':'submittedDate','sortOrder':'descending'})
    r=None
    for t in range(4):
        try:
            r=urllib.request.urlopen(u,timeout=40).read(); break
        except Exception as e:
            time.sleep(6)
    if r is None: print('##',q,'FAILED'); continue
    x=E.fromstring(r)
    print('##',q,'total',x.find('o:totalResults',ns).text)
    for e in x.findall('a:entry',ns)[:22]:
        i=e.find('a:id',ns).text.split('/abs/')[-1]; ti=' '.join(e.find('a:title',ns).text.split()); d=e.find('a:published',ns).text[:10]
        au=', '.join(a.find('a:name',ns).text for a in e.findall('a:author',ns)[:3])
        mark='' if i not in seen else ' (seen)'
        seen[i]=1
        print('  ',d,i,'|',ti,'|',au,mark)
    time.sleep(3.2)
