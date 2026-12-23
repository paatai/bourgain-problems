"""N = 2, unit disc, data of degree 0 (Lam(g) = 0), eps -> 0. g_fixed.py starts from the harmonic extension and may stay in a local minimum with a dipole.
Here the start is exp(i Phi), Phi = harmonic extension of the lifting phi. The minimizer is the better one of the two (energies of the dipole branch: g_fixed.txt).
Prediction of Theorem 2 (d): int V -> 0, int |grad|u||^2 -> 0, int |Ju| -> 0 for the minimizer."""
import numpy as np, time, re
from gl2d import Disc
from g_fixed_data import data
T0 = time.time(); eps_list = (0.1, 0.05, 0.025, 0.0125, 0.00625)
txt = open('g_fixed.txt').read().splitlines(); vort = {}; name = None
for l in txt:
    if 'Lam =' in l: name = l.split('   Lam')[0]
    m = re.search(r'eps=([\d.]+) .*E/k=\s*([\d.]+) \|.* V\s+([\d.]+) M\s+([\d.]+) J\s+([\d.]+)', l)
    if m: vort[(name, float(m.group(1)))] = [float(x) for x in m.groups()[1:]]
for name, (deg, f) in data.items():
    if deg: continue
    print(name, flush=True)
    for e in eps_list:
        if time.time()-T0 > 700 and e < 0.01: print('  time'); continue
        d = Disc(e); g = f(d.th); ph = np.unwrap(np.angle(g)); assert abs(ph[0]-ph[-1]) < np.pi
        Phi = d.harmonic(ph.astype(complex)).real; u, it, res = d.minimize(g, np.exp(1j*Phi), 1e-5); q = d.quantities(u, g); E = d.energy(u, g); k = np.log(1/e)
        v = vort.get((name, e)); Ev = v[0]*k if v else float('nan'); lift = (not v) or E < Ev
        print(f"  eps={e:7.5f} E without zeros {E:7.3f} (|u|>={np.abs(u).min():5.3f}), E of the dipole branch {Ev:7.3f} -> minimizer {'WITHOUT zeros' if lift else 'with a dipole'} | branch without zeros: V {q['V']:7.4f} M {q['M']:7.4f} J {q['J']:7.4f} z.25 {q['z0.25']:7.4f} z.5 {q['z0.5']:7.4f} p4 {q['p4']:7.4f} B {q['B']:7.3f} L1 {q['L1']:6.3f} L4 {q['L4']:6.3f} it {it}", flush=True)
print('time', round(time.time()-T0))
