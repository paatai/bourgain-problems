# AI-generated helper of the referee: arXiv API title/abstract searches (22 December 2026)
import urllib.request, urllib.parse, re, time, html
Q = [
 'abs:"toral eigenfunctions"',
 'abs:"eigenfunctions" AND abs:"torus" AND abs:"uniform L^p"',
 'abs:"Bourgain\'s conjecture" AND abs:"eigenfunctions"',
 'abs:"discrete restriction" AND abs:"sphere"',
 'abs:"discrete restriction conjecture"',
 'abs:"lattice points on spheres" AND abs:"L^p"',
 'abs:"Schrodinger" AND abs:"torus" AND abs:"rough potentials"',
 'abs:"propagator" AND abs:"potential" AND abs:"torus" AND abs:"Lipschitz"',
 'abs:"spectral projectors" AND abs:"tori"',
 'abs:"Lambda(p)" AND abs:"sphere" AND abs:"lattice"',
]
for q in Q:
    u = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q, 'sortBy': 'submittedDate', 'sortOrder': 'descending', 'max_results': 14})
    try:
        t = urllib.request.urlopen(u, timeout=60).read().decode()
    except Exception as e:
        print('==', q, 'ERR', e); time.sleep(5); continue
    tot = re.search(r'<opensearch:totalResults[^>]*>(\d+)', t)
    print('==', q, 'total', tot.group(1) if tot else '?')
    for e in re.findall(r'<entry>(.*?)</entry>', t, re.S):
        g = lambda tag: re.sub(r'\s+', ' ', html.unescape(re.search(rf'<{tag}[^>]*>(.*?)</{tag}>', e, re.S).group(1))).strip()
        au = re.findall(r'<name>(.*?)</name>', e)
        print('  ', g('published')[:10], g('id').split('/')[-1], '|', g('title')[:115], '|', ', '.join(a.split()[-1] for a in au[:4]))
    time.sleep(4)
