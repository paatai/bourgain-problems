"""Entries of version B that bib_check.py did not cover (Crossref; arXiv for the preprints)."""
import json, re, time, urllib.parse, urllib.request
Q = {
 'GG10': 'Gerard Grellier The cubic Szego equation Annales scientifiques de l Ecole normale superieure 2010',
 'GG17': 'Gerard Grellier The cubic Szego equation and Hankel operators Asterisque',
 'Xu14': 'Xu Large-time blowup for a perturbation of the cubic Szego equation',
 'Thi19': 'Thirouin Optimal bounds for the growth of Sobolev norms of solutions of a quadratic Szego equation',
 'CG25': 'Carles Gassot Pathological set with loss of regularity for nonlinear Schrodinger equations',
 'Tak17': 'Takaoka Energy transfer model for the derivative nonlinear Schrodinger equations on the torus',
 'Tak20': 'Takaoka Energy transfer model and large periodic boundary value problem for the quintic nonlinear Schrodinger equations',
}
for key, q in Q.items():
    url = ('https://api.crossref.org/works?query.bibliographic=' + urllib.parse.quote(q)
           + '&rows=2&select=DOI,title,page,article-number,volume,issue,container-title,issued,author')
    try:
        with urllib.request.urlopen(url, timeout=40) as r:
            items = json.load(r)['message']['items']
    except Exception as e:
        print(key, 'ERROR', e); continue
    print('==', key)
    for it in items:
        au = ', '.join(a.get('family', '?') for a in it.get('author', []))
        print('  ', (it.get('title') or ['?'])[0][:110].replace('\n', ' '), '|', au, '|', (it.get('container-title') or ['?'])[0],
              '| vol', it.get('volume'), 'no', it.get('issue'), 'pp', it.get('page'), 'art', it.get('article-number'),
              '|', it.get('issued', {}).get('date-parts'), '|', it.get('DOI'))
    time.sleep(1)
for a in ('2612.24938', '2609.24930', '2604.08343', '2304.10958', '1307.5284', '1710.01512', '1508.06814', '0906.4540'):
    try:
        with urllib.request.urlopen('https://export.arxiv.org/api/query?id_list=' + a, timeout=40) as r:
            s = r.read().decode()
        e = s[s.index('<entry>'):]
        print(a, '|', re.sub(r'\s+', ' ', re.search(r'<title>(.*?)</title>', e, re.S).group(1)), '|',
              re.findall(r'<name>(.*?)</name>', e), '|', re.search(r'<updated>(.*?)</updated>', e).group(1),
              '|', re.findall(r'<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>', e, re.S))
    except Exception as ex:
        print(a, 'ERROR', ex)
    time.sleep(3)
