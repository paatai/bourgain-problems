"""print title, authors, date, journal ref and abstract for a list of arXiv ids"""
import sys, time, urllib.parse, urllib.request, re, xml.etree.ElementTree as ET
NS={'a':'http://www.w3.org/2005/Atom','x':'http://arxiv.org/schemas/atom'}
ids=','.join(sys.argv[1:])
url="http://export.arxiv.org/api/query?"+urllib.parse.urlencode({'id_list':ids,'max_results':len(sys.argv)})
with urllib.request.urlopen(url,timeout=60) as r: t=ET.fromstring(r.read())
c=lambda s: re.sub(r'\s+',' ',s) if s else ''
for e in t.findall('a:entry',NS):
    j=e.find('x:journal_ref',NS); d=e.find('x:doi',NS)
    print(e.find('a:id',NS).text.split('/abs/')[-1],'|',e.find('a:published',NS).text[:10],'|',c(e.find('a:title',NS).text),'|',', '.join(a.find('a:name',NS).text for a in e.findall('a:author',NS)),'|',c(j.text) if j is not None else '-', '|', d.text if d is not None else '-')
    print('   ',c(e.find('a:summary',NS).text)); print()
