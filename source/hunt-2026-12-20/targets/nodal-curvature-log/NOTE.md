# P257, second constructor: what is attacked

**Question (Bourgain and Rudnick, arXiv:1012.3843, section 1.2 and Remark (3) of section 1.3).** They prove \(K_\varphi\ll E\) for the total curvature of the nodal lines of an eigenfunction \(\Delta\varphi+E\varphi=0\) on the flat torus, and say that for general real-analytic surfaces it is not clear to them whether there is an estimate of this type, or even any explicit bound.

**State before this folder.** The project had \(K_\varphi\le C_M\,E^{3/2}\) (`../nodal-curvature/`), from the local bound \(C(1+N)^2\) per disc of radius \(\approx E^{-1/2}\).

**Target given to me.** \(K_\varphi\le C_M\,E\log(2+E)\), from a local bound \(C(1+N)\log(2+N)\), or the exact reason why the local bound is false.

**Why this is not constant-chasing.** The exponent of \(E\) changes from \(\frac32\) to \(1\), which is the exponent of the torus and cannot be improved.

**Result.** See `CONSTRUCTOR.md`: the local bound is true, its logarithm is necessary, and the logarithm disappears after summation, so \(K_\varphi\le C_M\,E\).

**State after the checks (22 December 2026, 16:42 UTC).** `AUDIT.md` and `AUDIT-SECOND.md`: no gap; the second auditor gave his verdict before he had read the first report, and he compared the changed places of the present version (Section 10). `BLIND.md`: a different proof of the bound, of the theorem for smooth metrics and of the local theorem for harmonic functions. The polygons, the local theorem with \(V\ne0\), the necessity of the logarithm and the example on the torus passed the two audits only. No human has checked the proof. Paper: `papers/p257-total-curvature-nodal-lines-linear-bound.pdf`.

**Obstacles that were known at the start.** (1) Critical points can cluster at many scales, and then a count scale by scale loses a second logarithm. (2) Outside the region where \(|f''/f'|\) is large there was no control of U-turns. (3) For a single disc the logarithm is really there, so it can be removed only by a global argument.
