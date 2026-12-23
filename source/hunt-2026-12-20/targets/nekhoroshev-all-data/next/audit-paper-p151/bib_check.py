"""Compare the bibliography of P151 with Crossref (journal, volume, issue, pages or article number, year).
One request at a time; prints the best match for every entry, for reading by eye."""
import json, sys, time, urllib.parse, urllib.request

Q = {
 'BFG20': 'Bernier Faou Grebert Rational normal forms and stability of small solutions to nonlinear Schrodinger equations',
 'Bou95': 'Bourgain Aspects of long time behaviour of solutions of nonlinear Hamiltonian evolution equations',
 'Bou96': 'Bourgain On the growth in time of higher Sobolev norms of smooth solutions of Hamiltonian PDE',
 'Bou00': 'Bourgain On diffusion in high-dimensional Hamiltonian systems and PDE',
 'Bou02': 'Bourgain On the global Cauchy problem for the nonlinear Schrodinger equation PNAS 2002',
 'Bou04': 'Bourgain Remarks on stability and diffusion in high-dimensional Hamiltonian systems and partial differential equations',
 'BPTV25': 'Berti Planchon Tzvetkov Visciglia New bounds on the high Sobolev norms of the 1D NLS solutions',
 'CK17': 'Carles Kappeler Norm-inflation with infinite loss of regularity for periodic NLS equations in negative Sobolev spaces',
 'CKO12': 'Colliander Kwon Oh A remark on normal forms and the upside-down I-method for periodic NLS growth of higher Sobolev norms',
 'CKSTT10': 'Colliander Keel Staffilani Takaoka Tao Transfer of energy to high frequencies in the cubic defocusing nonlinear Schrodinger equation',
 'GG12': 'Gerard Grellier Effective integrable dynamics for a certain nonlinear wave equation',
 'GHHMP23': 'Guardia Hani Haus Maspero Procesi Strong nonlinear instability and growth of Sobolev norms near quasiperiodic finite gap tori for the 2D cubic NLS equation',
 'GHP16': 'Guardia Haus Procesi Growth of Sobolev norms for the analytic NLS on T2',
 'Giu21': 'Giuliani Transfers of energy through fast diffusion channels in some resonant PDEs on the circle',
 'GK15': 'Guardia Kaloshin Growth of Sobolev norms in the cubic defocusing nonlinear Schrodinger equation',
 'GK17': 'Guardia Kaloshin Erratum to Growth of Sobolev norms in the cubic defocusing nonlinear Schrodinger equation',
 'GT12': 'Grebert Thomann Resonant dynamics for the quintic nonlinear Schrodinger equation',
 'HP15': 'Haus Procesi Growth of Sobolev norms for the quintic NLS on T2',
 'HP17': 'Haus Procesi KAM for beating solutions of the quintic NLS',
 'HPTV15': 'Hani Pausader Tzvetkov Visciglia Modified scattering for the cubic Schrodinger equation on product spaces and applications',
 'HT13': 'Haus Thomann Dynamics on resonant clusters for the quintic non linear Schrodinger equation',
 'Kis19': 'Kishimoto A remark on norm inflation for nonlinear Schrodinger equations',
 'KST17': 'Kappeler Schaad Topalov Scattering-like phenomena of the periodic defocusing NLS equation',
 'Kuk97': 'Kuksin Oscillations in space-periodic nonlinear Schrodinger equations',
 'Kuk06': 'Kuksin Hamiltonian PDEs Handbook of dynamical systems',
 'Mas22': 'Maspero Growth of Sobolev norms in linear Schrodinger equations as a dispersive phenomenon',
 'MM26': 'Maspero Murgante One dimensional energy cascades in a fractional quasilinear NLS',
 'Soh11': 'Sohinger Bounds on the growth of high Sobolev norms of solutions to nonlinear Schrodinger equations on S1',
 'Sta97': 'Staffilani On the growth of high Sobolev norms of solutions for KdV and Schrodinger equations',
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
    sys.stdout.flush()
    time.sleep(1)
