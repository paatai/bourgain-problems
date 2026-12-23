
## 10. Numerical tests (not used in the proof)

All programs are in `scripts/`. They test the statements and also the intermediate inequalities.

**10.1 The local bound, harmonic model.** `trace.c` follows every nodal line of \(u=\operatorname{Re}f\) in \(D_1\) for \(f'=e^{i\theta}e^{\lambda z}\prod_{j\le n}(z-\zeta_j)\), measures the total curvature \(K\), the length and \(N\), and compares both sides of (5.5) at every step. The last column says that the left side of (5.5) never exceeded the right side. `run_families.py` runs it on random and on hierarchical configurations. In 212 runs no arc was lost. The 16 tree configurations with \(n\le32\) were repeated in quadruple precision: the same arcs, and \(K\) agrees with relative error \(1.3\cdot10^{-5}\).

| family | \(n\) | max of \(K/(1+N+n\log(2+n))\), one value for each \(n\) | max \(K/(\pi n)\) | (5.5) violated |
|---|---|---|---|---|
| uniform in \(D_1\) | 3, 5, 10, 20, 40, 80, 160 | 0.51, 0.75, 0.57, 0.61, 0.61, 0.61, 0.52 | 1.25 | never |
| level very close to a critical value | 5, 10, 20, 40 | 0.73, 0.72, 0.69, 0.66 | 1.22 | never |
| lacunary polynomials | 7, 8, 15, 26, 31 | 0.69, 0.73, 0.69, 0.63, 0.71 | 1.28 | never |
| one critical point per scale | 6, 10, 15, 20, 30, 40 | 0.95, 0.92, 0.90, 0.82, 0.78, 0.75 | 1.46 | never |
| multiple critical points at several scales | 8, 9, 15, 24, 40 | 0.88, 0.92, 0.75, 0.72, 0.55 | 1.34 | never |
| trees (clusters of clusters) | 9, 16, 27, 32, 64, 81 | 0.61, 0.55, 0.65, 0.72, 0.64, 0.60 | 1.28 | never |

In a strong field, \(\lambda=n,3n,8n\le32\) with a grid of \(n\) critical points (21 runs, quadruple precision), the first quotient was at most \(0.31\). There \(K/(\pi n)\) reaches \(3.4\), because \(\lambda\) produces curvature too; it is part of \(N\).

For the pure powers \(f=z^m-a\), \(m=2,3,5,9\), the tracer gives \(3.139630\), \(6.283181\), \(12.566371\), \(25.132741\). The exact values are \(\pi(m-1)\) (9.1).

**10.2 Lemmas 4 and 5.** `check_pointwise.py`, 1 600 188 random points in 6 families of configurations with a random \(h\). The quotient \(|W|^2|\operatorname{Im}Y'|/\mathcal Q\) was at most \(2.49\) (Lemma 5(b) allows 101). At the 790 344 points with \(\mathcal Q<\delta S_0\) the least values were \(|W|^2/S\ge0.98\), \(|W|/A_1\ge0.98\) and \(\operatorname{Re}Y'\ge0.0043>0\). The quotient of the two sides of Lemma 4, \(\int\mathcal Q/(H+n\log(n+4H))\), was at most \(10.6\).

**10.3 Lemmas 7, 8, 9, 12.** `check_global.py`, 400 exact solutions of \(\Delta u+k^2u=0\), \(k=0.05\) (sums of Bessel functions, five families). The formula for \(\Delta v\) in the proof of Lemma 7 agrees with finite differences (median error \(2\cdot10^{-7}\)), and its least value is \(-0.0025=-k^2\), the bound of Lemma 7. The largest quotients were \(n/(1+\nu)=0.08\) (Lemma 8), \(\int_{D_1}|\nabla v|/(1+N)=5.3\) (Lemma 9), \(N/(1+|Z\cap D_{11}|)=0.10\) (Lemma 12).

**10.4 Proposition 13.** `check_prop13.py`, output in `check_prop13_out.txt`. Part A compares the mean of \(K_\theta\) over 24 values of \(\theta\), found by the tracer, with \(\frac1\pi\) times the area integral: 39.533 and 39.497, 44.368 and 44.346, 60.125 and 60.136, 94.282 and 94.253 for \((n,\lambda)=(12,6),(12,10),(16,12),(24,16)\). Part B computes the area integral for the grid with \(n\) points in \(D_{1/4}\) and \(\lambda=n\):

| \(n\) | 12 | 52 | 216 | 872 | 3480 |
|---|---|---|---|---|---|
| mean of \(K_\theta/(1+N)\) | 0.509 | 0.620 | 0.730 | 0.819 | 0.913 |
| mean of \(K_\theta/(n\log n)\) | 1.876 | 1.428 | 1.234 | 1.099 | 1.017 |

The first quotient grows by about 0.1 when \(n\) is multiplied by 4, so it grows like \(\log n\). The logarithm is visible, with a small coefficient. With \(\lambda=3n\) the picture is the same (0.229, 0.269, 0.306, 0.352, 0.390).

**10.5 Extremal search.** `search.py`, output in `search_out.txt`: a random search over the critical points, \(\lambda\), the phase and the level. The largest values found, traced again with a finer step:

| \(n\) | 5 | 10 | 20 | 40 |
|---|---|---|---|---|
| \(K/(1+N+n\log(2+n))\) | 0.988 | 1.047 | 0.805 | 0.661 |
| \(K/(1+N)\) | 1.872 | 2.164 | 2.266 | 2.125 |
| evaluations (first row, second row) | 8318, 8416 | 3615, 1422 | 552, 535 | 72, 240 |

For \(n=20\) and \(n=40\) the search was too short to be near the maximum. (5.5) was never violated, and no arc was lost.

**10.6 The versions of Lemmas 4 and 5 in the paper.** The paper uses \(A=\sum|a_j|+H\), \(S=\sum|a_j|^2+H\), \(\mathcal Q=(T+HS)/A+H\) and one function \(L_j\) in place of a sum over dyadic scales. `check_paper_sec3.py`, 22 154 random points: \(\mathcal Q\) divided by the right side of (3.6) of the paper was at most \(0.983\). At the 3783 points with \(\mathcal Q<\frac1{100}S\) the least values were \(|W|/A\ge0.987\), \(|W|^2/S\ge0.991\) and \(\operatorname{Re}Y'\ge0.247\). The largest value of \(|W|^2|\operatorname{Im}Y'|/\mathcal Q\) was \(1.79\) (the paper allows 100).

`check_paper_sec4.py` tests the inequality (4.8) of the paper, which replaces (5.5), at 335 322 random points with a random direction of the nodal line (harmonic model). 102 617 of these points are in the bad set. The difference of the two sides, multiplied by \(\rho\), was at most \(-4\cdot10^{-6}\), so (4.8) was never violated. \(|\nabla\chi|/\sqrt S\) was at most \(8.63\) (the paper allows 10). The two statements (3.8) of the paper held at every point.

