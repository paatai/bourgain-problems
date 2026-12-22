"""One step of Lemma 1 of BLIND-F-1.md again (code of s3_f1.py), now with Phi_0 without symmetry and delta so small that condition (b), |Phi_0|<=2rho on F_{3delta}, holds.
Run A: eps_j=1e-5/n (as in the limit).  Run B: eps_j=0.02 (small gaps visible on the grid; only the exact identities are expected)."""
src = open(__file__.replace('s5_f1_unsym', 's3_f1')).read(); src = src[:src.index("f = lambda x: np.logaddexp")]
old_b = "b = np.where((g > 0) & (g < 1), np.sin(2*np.pi*g)*step(g, 0, .3)*step(1-g, 0, .3), 0.); b -= 0"
assert old_b in src and "de = 3., .5, .8, 3., .15" in src and "eps = [1e-5/n]*n" in src
new_b = "w = np.where((g > 0) & (g < 1), step(g, 0, .3)*step(1-g, 0, .3), 0.); b = w*(np.sin(2*np.pi*g)+.8*np.cos(5*g)+.5*g*g); b -= w*b.sum()/w.sum()"
src = src.replace(old_b, new_b).replace("de = 3., .5, .8, 3., .15", "de = 3., .5, .8, 3., .05")
small = "    sg = Fp & (np.abs(th-c[j]) > L/2+2*dth); print('       points in small gaps:', int(sg.sum()), ' max |Im Phi+| there: %.0e' % (np.abs(Pp.imag[sg]).max() if sg.any() else 0), ' max |int over new gaps|: %.0e' % np.abs(np.bincount(j[new], Pp.imag[new], N)*dth).max(), ' int over old gap: %.0e' % abs(Pp.imag[~inF].sum()*dth))\n"
print('RUN A'); exec(src+small)
print('RUN B'); exec(src.replace("eps = [1e-5/n]*n", "eps = [.02]*n")+small)
