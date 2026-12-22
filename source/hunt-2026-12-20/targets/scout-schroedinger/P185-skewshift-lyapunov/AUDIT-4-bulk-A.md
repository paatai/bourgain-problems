# P185, Theorem D and Corollary E (energies inside \((-2,2)\)): hostile audit A

Auditor A, 22 December 2026. This report was written by an AI agent. I had no part in finding the proof. No human has checked the object or this report.

- **Object:** `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md`, sha256 `799255cb68085375335ff09be7ed2bb4f21d3ffa1facf3f43a954406521e21b9` (the same as `CONSTRUCTOR-4-bulk.md`, checked at the start and at the end).
- **Protocol:** `AUDIT_PROTOCOL.md`. My programs, outputs and log: `audit-bulk/A/`. My own verdict was written before I opened `bulk/` (`own-verdict-before-comparison.md`, 17:55 UTC).
- **Independence:** there is a second hostile audit (B). I have not opened any file of B. Directory listings showed me the names of two literature files in his folder and that his report file exists.
- Times are system clock (UTC).

## 0. Verdict

| Part | Verdict |
|---|---|
| Theorem D | **VALID** |
| Corollary E (a) | **VALID** |
| Corollary E (b) | **VALID** |
| Corollary E (c) | **VALID** |
| Text around it (Sections 1, 7, 8) | fixes F1 to F8 needed (Section 6) |

On the scale of the protocol: **VALID WITH MINOR FIXES**. I found no gap and no error in the proof. All fixes concern statements about the result, not the proof.

**The three most serious issues** (none of them touches the validity):

1. Section 1 says that at \(E=0\) "the exponent does tend to 0 in this regime". In the regime of Theorem D this is wrong or empty (F1).
2. The physics papers that predicted exactly this value and this mechanism in 1988 are not cited: Griniasty–Fishman and Thouless (F2).
3. \(A_0\) is not computed. The proof as written gives about \(10^9\). The numerics of its Section 7 are at \(A=4\) to \(12\), so they do not illustrate the proved range (F3). This can be cured: Section 7 of this report contains a direct replacement of Lemma 3 with \(A_0=70\) and an error of at most \(63/A^2\). That section is my own work and **has not been checked by anybody else**.

## 1. Claim as stated

\((H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos(2\pi\theta_n)\psi(n)\), \(\theta_n=y+nx+\frac{n(n-1)}2\alpha\), \(L_*(E)=\frac{\lambda^2}{4(4-E^2)}\).

**Theorem D.** There are absolute constants \(A_0,C_0\) such that for \(q\ge1\), \(0<\rho\le\frac14\), \(A_1\ge A_0\) there is an \(\varepsilon_0(q,\rho,A_1)>0\) with: for every reduced \(p/q\), every real \(\alpha\) with \(0<\varepsilon=|\alpha-\frac pq|\le\varepsilon_0\), every \(\lambda=A\sqrt{q\varepsilon}\), \(A_0\le A\le A_1\), and every \(E=2\cos\kappa\) with \(\|2q\kappa/\pi\|\ge\rho\): \(|L(E)/L_*(E)-1|\le C_0\frac{\log A}A\).

**Corollary E.** (a) \(q=1\): for small \(\lambda\) and every \(\alpha\in[\lambda^2/A_1^2,\lambda^2/A_0^2]\) one has \(L\ge\frac12L_*\ge\lambda^2/32\) for \(2\sin\frac{\pi\rho}2\le|E|\le2\cos\frac{\pi\rho}2\), and these energies carry at least \(1-3\rho\) of the density of states. (b) For irrational \(\alpha\) there is no absolutely continuous spectrum in \([-2,2]\setminus\mathcal X_\rho(q)\), for almost every \((x,y)\). (c) A dense \(G_\delta\) set of frequencies with arbitrarily small couplings for which \(L\ge(1-\delta)L_*\) outside a finite union of intervals of total length at most \(\delta\).

## 2. Does it answer the question of the sheet?

| Sheet P185 | Object |
|---|---|
| "Skew-shift Schrödinger operators: positive Lyapunov exponent and Anderson localization at small (all) coupling" | positive exponent for couplings \(\lambda=A\sqrt{q\lvert\alpha-p/q\rvert}\) with bounded \(A\), at all energies of \([-2,2]\) outside \(2q+1\) explicit intervals |
| "Let \(\omega\) be irrational. For every \(\lambda>0\) and every \(E\in\mathbb R\), it holds that \(L(\lambda,E)>0\)" (Kielstra–Lemm, quoted on the sheet) | for a given \(\alpha\) only special \(\lambda\); for a given small \(\lambda\) only \(\alpha\in[\lambda^2/A_1^2,\lambda^2/A_0^2]\) (and similar sets near other fractions); not \(E\) near \(2\cos\frac{\pi m}{2q}\), in particular not \(E=0,\pm2\) |
| localization | nothing |

So this is **partial progress**. The question stays open. The object says this correctly in its Section 9.

It is a different and in one respect stronger result than the one that is on the sheet now (energies \(|E|\ge2+\omega\), a small part of the spectrum): here most of the spectrum is reached, in the sense of the density of states. On the other hand the statement for almost every \(\alpha\) is missing here.

## 3. Step-by-step check

I derived every formula again by hand. "OK" means: right as written, with the reason. The numbers (1) to (9) are the places to attack named by the coordinator.

**Section 2 of the object**

1. *Reductions (2.1).* **OK.** \(\theta_n(-x,-y;-\alpha)=-\theta_n(x,y;\alpha)\); \(E\to-E\) by \((-1)^n\psi\) and \(y\to y+\frac12\). \(\|2q\kappa/\pi\|\ge\rho\) is the same as \(\frac\rho2\le|\varrho|\le\frac12-\frac\rho2\). \(\ell L_*=\frac{A^2}{16\sin^2\kappa}=\frac{s^2}4\). \(\mathcal X_\rho(q)\) has measure at most \(4\pi\rho\), free density of states \(2\rho\), and \(2q+1\) intervals.
2. *Convexity (2.2), interaction picture (2.3).* **OK.** The mean over \(y\) of a subharmonic 1-periodic function of \(y+\frac{i\tau}{2\pi}\) is convex in \(\tau\). The matrix in (2.1) has trace and determinant 0, so \(\det(1+W_n)=1\). Signs right.
3. *Gauss sums (2.4), place (1).* **OK** for \(q\) even and odd. The summand of \(\beta_j\) is \(q\)-periodic, \(e(nx+\frac{n(n-1)p}{2q})=\sum\beta_je(\frac{n(\xi+j)}q)\), and the square in (2.2) is right. From \(\beta_{j-pr}=\beta_je(\frac{rj}q-\frac{pr(r-q)}{2q})\) one gets \(b_{j-h}-b_j\equiv2\pi(\frac{rj}q-\text{const})\), hence (2.3).
4. *(2.6), the main point, place (1).* **OK.** \(z_K^++z_K^-=2z_K+(b_{K+h}+b_{K-h}-2b_K)-\frac{2\pi\varrho^2\ell}q\). The terms \(\pm\frac{2\pi\varrho}qc_K\) cancel. So \(\chi'=-\frac{2\pi rh}q-\frac{2\pi\varrho^2\ell}q\), the same number for all cells, all \(x,y,\tau\).
5. *Orientation, place (1).* **OK.** \(c_{K-1}=c_K+\ell\), so the cells from left to right have decreasing \(K\). In a cell \(n_+<n_0<n_-\) (here \(\varrho>0\) is used), so \(T_K=(-)(0)(+)\), and the next factor on the left is \(T_{K-1}\).
6. *List of the resonances (2.5), place (2).* **OK.** With \(f=\varepsilon(n-\frac12-c_K)\): at \(f=-\frac\varrho q\) only \(j\equiv-h\) with \((\sigma,\varsigma)=(1,1),(-1,-1)\); at \(f=\frac\varrho q\) only \(j\equiv h\) with \((1,-1),(-1,1)\); at \(f=0\) only \(j=0\), \(\varsigma=0\). For the other sign combinations one meets \(\pm2\varrho\), and \(0<2\varrho<1\) excludes an integer. The special cases are harmless: \(h=0\) (then \(j_+=j_-=0\)), \(q\) even and \(h=\frac q2\) (then \(j_+=j_-=\frac q2\)); \(h\) runs only through \(0,\dots,q-1\), because \(\varrho>0\). Near \(\kappa=0\): \(\sin\kappa\ge\sin\frac{\pi\rho}{2q}\) for \(h=0\); near \(\kappa=\pi\): \(\pi-\kappa\ge\frac\pi{2q}\). All distances are at least \(\frac{\rho\ell}2-1\), and (2.5) follows because \(\|\dot\varphi_\nu(n)\|\) is \(\varepsilon\) times the distance of \(n-\frac12\) to the resonance points of \(\nu\).

**Lemma 1, place (3)**

7. *Two facts on sums.* **OK.** (3.1) is an identity up to \(|\Delta g|\), \(|\Delta g|\le C\varepsilon/\|\dot\varphi\|^2\). (3.2) is the discrete van der Corput bound; between two removed neighbourhoods the frequency does not pass an integer.
8. *Step 1.* **OK.** In a window all non-resonant terms have distance \(\ge\frac\rho{5q}\) from \(\mathbb Z\), so \(|S_n|\le C_1\sqrt\varepsilon\). The error \(O(\varepsilon)\) per step is summed over \(2T/\sqrt\varepsilon\) steps.
9. *Step 2.* **OK.** \((1-Q_n)(1+W_n)=(1-Q_{n-1})-E_n-Q_nW_n\) is right, and \(|W||Q|^2\le\frac{C_1}{\sqrt\varepsilon r^2}\). The sum over \(r\ge T/\sqrt\varepsilon\) gives \(C_1/T\).
10. *Step 3, paired terms.* **OK.** I obtained the same \(d_n\): entry 11 is \(\frac{s^2\varepsilon}4\sum_j[-1+1+\frac i2(\cot\pi(\vartheta-f_j)+\cot\pi(\vartheta+f_j))]\), entry 22 is its negative, the off-diagonal entries have no paired terms. \(d_n\) is real and depends only on \(n-c_K\). The factors \(e^{\pm iz_K}\) cancel, also at complex height.
11. *Step 3, unpaired terms.* **OK.** The constant frequencies are \(\sigma\frac{j-j'}q\) with \(j\ne j'\), and \(\sigma\frac{j-j'}q\mp\frac{h+\varrho}q\), at distance \(\ge\frac\rho{2q}\) from \(\mathbb Z\). For \(\sigma'=\sigma\) the second difference is \(\pm2\varepsilon\). Partial summation from the far end gives \(|R_n|\le\frac{C_1}{\sqrt\varepsilon r(n)}\); this is why the two inner intervals have to be divided.
12. *Order of the choices.* **OK.** \(C_1\) does not depend on \(T\) (needed here: \(\|\mathcal U^T_\bullet\|\le C_1\) uniformly in \(T\), which is part of Lemma 2). So one can fix \(T\) first and then \(\varepsilon_0\). Everything is uniform for \(|\tau|\le1\) and in \(E\), because only \(s\le s_1\) and \(\varrho\in[\frac\rho2,\frac12-\frac\rho2]\) enter.

**Lemma 2, place (4)**

13. **OK.** The contour integral solves the equation (I repeated the integration by parts). At \(\xi_0<0\) the argument is \(-\pi\), which gives \(e^{\pi\nu}\), \(\nu=\frac{s^2}{8\pi}\). This agrees with the standard formula \(|a|^2=e^{2\pi V^2/v}\) with \(V=\frac s2\), sweep rate \(v=2\pi\). The forms of \(\mathcal U_\pm^T\) are right. \(|a_T|\) is bounded in \(T\), because \(|b_T|\le|a_T|\) and \(w_1(-T)\to0\).

**Section 4, places (5) and (6)**

14. *Lemma 3.* **OK**, but with enormous constants. \(|h(z_b)|\ge1-e^{-3/4}>\frac12\); the disc of radius \(3.2\) contains the rectangle; the exceptional set of heights has measure \(<\frac14\). In \(|z-z_b|\le13\) one has \(|\operatorname{Im}\zeta|\le s'\sinh13.4\approx3\cdot10^5s'\), so \(N\approx10^6s\) and \(C_2s\log s\approx10^6s\log(10^8s)\). This forces \(s_0\) of order \(5\cdot10^8\) (F3).
15. *Lemma 4.* **OK.** The second term of \(\ell_+(z_{K-1}^+)\cdot\mathbf e\) has modulus \(\frac{|b|^2}{|a|^2}e^{2\tau}\ge(1-4e^{-s^2/4})e^{1/2}>1.6\). So between two cells there is no tangency for \(\tau\ge\frac14\); inside the cell the only possible tangency is a zero of \(f_1\). The ratio is at least \(0.31\) after the errors of size \(e^{-s^2/8}\), and at least \(0.26>\frac1{10}\) after the error \(\frac1{100}\). The error \(\frac1{100}\|v\|\) is compared with \(\|T_Kv\|\ge\|v\|\); this is legitimate for \(s\ge s_0\), although \(|f_1|\) may be as small as \(e^{-C_2s\log s}\), because \(|a|^2\ge\frac14e^{s^2/4}\).

**Section 5, place (7)**

16. **OK.** Both signs: (5.1) at \(\tau=0\) gives the upper bound, convexity between \(0,\tau,1\) the lower one. The bound at \(\tau=1\) is \(\frac{s^2}4+C(1+s)\). Fatou is allowed, because \(\log\|M_n\|\ge0\). The result is uniform in \(E\). It also holds for rational \(\alpha\).

**Section 6, place (8)**

17. *(a)* **OK.** \(\alpha\le\lambda^2/A_0^2\le\varepsilon_0\). The Hölder estimate of the density of states is right. \(\lambda_0\) has to be small depending on \(\rho\) too (F7).
18. *(b)* **OK.** For irrational \(\alpha\) the skew-shift is ergodic, so the theorem of Ishii and Pastur applies: the absolutely continuous part gives no mass to the set where \(L>0\).
19. *(c)* **OK.** \(\mathcal O_n\) is open and dense, \(\mathcal G\) is a dense \(G_\delta\) set without rational points. \(\varepsilon_0\) does not depend on \(p\), so \(\varepsilon_n(q)\) is well defined. The intervals of \(\lambda\) have the form \([\frac{A_0+n}2,A_0+n]\cdot\sqrt{q|\alpha-p/q|}\), with a fraction that depends on \(n\). \(\mathcal X\) depends on \(\alpha,\delta,\lambda\). Nothing is said about the measure of \(\mathcal G\).

## 4. Computations

All programs of my own are independent of `bulk/`. The orbits use exact phases modulo \(2^{-64}\).

**4.1 Exact identities** (`sec2_identities.py`, 60 digits; 182 cases, all reduced \(p/q\) with \(q\le9\), all \(h\)). (2.1) to (2.6), the phases at \(n_\pm\) and the paired part of Step 3 hold up to \(1.6\cdot10^{-58}\). A brute force search finds exactly 6 resonant terms at 3 points in each cell.

**4.2 Lemma 1** (`lemma1*.py`). Exact cell matrices at complex height \(\tau=0.4\) against the three-factor formula. The phase \(2\cdot\)(second order) \(\propto T\sqrt\varepsilon\) inside the windows is removed. Relative error:

| \(p/q\), \(\varepsilon\) | \(T=4\) | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|
| 2/5, \(10^{-10}\) | .140 | .117 | .082 | .051 | .030 | .017 | .009 |
| 3/7, \(10^{-10}\) | .349 | .251 | .140 | .067 | .026 | .007 | .007 |
| 1/2, \(10^{-8}\) | .250 | .145 | .086 | .045 | .020 | .006 | .009 |

This is the claimed behaviour \(C_1/T+C_{1,T}\sqrt\varepsilon\). For 1/3 and 2/5 the error is still large at \(\varepsilon=10^{-6}\).

**4.3 Lemma 2** (`predict2.py`). \(|a_T|e^{-s^2/8}=1.000000\pm2\cdot10^{-6}\) for \(s=3,5,8\) and \(T\ge60\), after removing the boundary terms of first order.

**4.4 (2.6) directly** (`lemma4.py`, `lemma4b.py`). \(|f_1|\) from exact cell matrices was compared with the prediction with *one* constant \(\kappa_1\) for all residues of \(K\) mod \(q\) (\(q=3,5\)), no fitted constant. The ratio is between \(0.91\) and \(1.10\) at \(\varepsilon=10^{-7}\) and tends to 1.

**4.5 Lemmas 3 and 4** (`lemma3.py`, `lemma4_small_eps.py`). On the best line in \([\frac14,\frac12]\) the minimum of \(|f_1|\) is at least \(0.16\) for \(s=2\) to \(10\) and at least \(0.85\) for \(s\ge20\). So Lemma 3 is far from sharp. The cone condition with exact cell matrices holds with constant \(\ge0.39\) (needed \(0.1\)). The growth constant is \(\ge0.10\) for \(\varepsilon\le10^{-8}\) (needed \(0.025\)); at \(\varepsilon=10^{-6}\) it is only \(0.006\) for 1/3 and 2/5, which is the slow error of Lemma 1.

**4.6 Section 5** (`convexity.py`). \(\ell\mathcal L(\tau)\) for \(17\) values \(\tau\in[0,1]\), \(q=1,2,3\): it agrees with \(\frac{s^2}4+\operatorname{mean}_\Gamma\log|f_1(\Gamma+i\tau)|+2\tau+\log|\kappa_1|\) within \(0.07,0.14,0.07\), without a fitted constant. The slopes are \(3,4,5,6\) as predicted.

**4.7 The exponent itself, place (9).**

*Own sharper prediction (not in the object, not proved):* \(\ell L(E)\approx\frac{s^2}4+\operatorname{mean}_\Gamma\log|f_1(\Gamma)|\), a quantity of size \(O(s^{-1/2})\) besides \(\frac{s^2}4\). It tests (2.6), Lemma 1 and Lemma 2 at the same time, because the phase of \(\kappa_1\) enters.

| data | energies | \(L/L_*\) | rms of \(L/L_*-1\) | rms of (\(L-\)prediction)\(/L_*\) |
|---|---|---|---|---|
| `place9b.py`, \(\varepsilon=10^{-4}\) | 90 | .147 to 1.233 | .159 | .156 |
| same, \(\lvert E\rvert\le1.95\) | 80 | .837 to 1.233 | .069 | .062 |
| `place9b.py`, \(\varepsilon=10^{-5}\) | 90 | .829 to 1.226 | .044 | .034 |
| same, \(\lvert E\rvert\le1.95\) | 81 | .829 to 1.078 | .032 | .011 |
| `place9c.py`, \(\varepsilon=10^{-6}\) | 90 | .949 to 1.084 | .023 | .006 |

(\(q=1,2,3\) and \(A=6,8,12\), ten random energies each. At \(\varepsilon=10^{-6}\) the rms of \(L/L_*-1\) is \(.035,.019,.009\) for \(A=6,8,12\).) The large deviations occur near \(E=\pm2\). They disappear when \(\varepsilon\to0\) (`place9_limit.py`): for \(q=1\), \(\varrho=0.05\), \(A=12\), \(s=38\) the ratio is \(.553,1.225,1.024(18),1.024(62)\) at \(\varepsilon=10^{-4},\dots,10^{-7}\).

*What controls \(\varepsilon_0\)* (`scaling.py`, all 291 energies). The deviation of \(\ell L\) from the prediction is governed by the number \(X=s^2\sqrt{q\varepsilon}=\frac{A\lambda}{4-E^2}\). This is the size of the resonances of second order, that is of the terms \(\sigma'=\sigma\) in Step 3 of Lemma 1.

| \(X\) | below .03 | .03–.06 | .06–.12 | .12–.25 | .25–.5 | .5–1 | 1–2 | 2–4 | above 4 |
|---|---|---|---|---|---|---|---|---|---|
| rms of \(\ell(L-\)prediction) | .03 | .05 | .06 | .08 | .22 | .48 | 1.9 | 9.1 | 176 |

(`bigA.py` is included. Where my program for the prediction overflows, I used \(\frac{s^2}4\).) So the theorem is confirmed, the error of Lemma 1 has the right form, and \(\varepsilon_0\) must be small compared with \((4-E^2)^2/(qA^4)\). For the energies next to \(\pm2\) this is of order \(\rho^4/(q^5A_1^4)\) (numerical evidence, not a proof). In the regime \(X\ge1\) the conclusion can fail badly (ratio \(.147\)).

*Near an excluded energy* (`place9_excluded.py`, \(A=8\), \(\varepsilon=10^{-5}\)). The ratio is not near 1 there, in a zone whose width is some multiples of \(\sqrt{q\varepsilon}\). So the exclusion is necessary.

| \(q\), energy | \(\lVert2q\kappa/\pi\rVert=0\) | \(10^{-3}\) | \(3\cdot10^{-3}\) | \(5\cdot10^{-3}\) | \(2\cdot10^{-2}\) | \(5\cdot10^{-2}\) |
|---|---|---|---|---|---|---|
| 1, \(E=0\) | .51 | .57 | .87 | 1.17 | 1.00 | 1.02 |
| 2, \(E=0\) | 6.80 | 3.65 | 2.14 | 1.35 | .92 | .97 |
| 2, \(E=\sqrt2\) | .36 | .41 | .52 | .66 | 1.18 | .85 |
| 3, \(E=1\) | 5.31 | 3.32 | 2.15 | 1.72 | .50 | 1.01 |

*\(E=0\), \(q\) odd* (`e0.py`). \(L/L_*\) depends on \(A\) only: about \(.66,.51,.27,.15\) for \(A=4,8,16,32\), the same at \(\varepsilon=10^{-5}\) and \(10^{-6}\). For \(q=2\) the ratio is 5 to 9 and grows when \(\varepsilon\) decreases.

*Inside the range of Section 7* (`bigA.py`): \(A=70\) and \(A=110\), see 7.8.

*Other checks.* \(E\to-E\) (\(q=1,3,5\)) and \(\alpha\to-\alpha\) (\(q=1\)) leave the numerical value unchanged within the error bars, as 2.1 says. Rational \(\alpha=10^{-5}\) with fixed \(x\) (three \(x\), three energies): agreement with the prediction within \(0.5\) percent, so the remark on rational \(\alpha\) in Section 7, item 4 is right.

**4.8 Programs of the author.** `ltau` (\(A=4,6\)), `cell.py`, `special` (\(q=1\), \(A=5\)) were run again: identical output (`audit-bulk/A/rerun/`). The numbers in Section 7 of the object agree with the output files, except for F5.

## 5. Literature and novelty

**Read by me.**

- R. Han, W. Schlag, arXiv:2309.03423 (Adv. Math. 490 (2026)), Theorem 1.7 with its remark and part of the proof: for \(p/q\) with \(q\ge3\) there is \(\lambda_0(p/q)>0\) such that the exponent of \(2\lambda\cos2\pi(x+ny+n(n-1)\frac pq)\), averaged over \(x\) for fixed Diophantine \(y\), vanishes on the spectrum for \(0<|\lambda|<\lambda_0\). **Consistent** with Theorem D: in the notation of the object \(\alpha=\frac{2p}q\) and the coupling is \(2\lambda\). Theorem D at \(\alpha=\frac1Q\) gives \(L>0\) at spectral energies for couplings \(A_0Q^{-1/2}\le\lambda\le A_1Q^{-1/2}\), \(Q\) large. So it only bounds \(\lambda_0(\frac1Q)\) from above. The remark of Han and Schlag names Bourgain's suggestion of positivity at small \(\lambda\) for the average over both phases.
- H. Krüger, *On positive Lyapunov exponent for the skew-shift potential* (preprint 2010, unpublished), Introduction and Section 3: \(L\ge\gamma_0\lambda^2\) for \(0<\alpha<\alpha_0(\lambda)\), outside a set of energies of measure \(\le\tau\). From his Section 3, \(\alpha_0(\lambda)\) is of order \(\lambda^4\) (\(\lambda^2/\log^2\lambda\) with his remark; the inverse is printed there, an obvious slip). So his range and \(\alpha\asymp\lambda^2\) are essentially disjoint.
- H. Krüger, *Asymptotic of gaps at small coupling and applications to the skew-shift Schrödinger operator*, DCDS Suppl. 2011, 874–880: energies near \(2\cos\frac{\pi l}p\), small \(\lambda\) depending on \(p\). These are excluded energies of Theorem D. No overlap.
- H. Krüger, arXiv:0905.1791, Theorem 2.6 (quotation of Bourgain's LNM result) and the result for skew-shifts on \(\mathbb T^K\) with large \(K\).
- R. Han, M. Lemm, W. Schlag, arXiv:1807.00233 (J. Spectr. Theory 10 (2020)): perturbative upper bound at \(E=0\), consistent with Figotin–Pastur; and arXiv:1803.02034 (conditional).
- M. Griniasty, S. Fishman, PRL 60 (1988) 1334–1337 (machine text of the full letter): for \(V_n=\lambda\cos(\pi\alpha|n|^\nu)\) second order perturbation theory gives \(\gamma=\frac{\lambda^2}{16\sin^2\theta}\) for \(\nu>1\), \(E=2\cos\theta\) (their equations (4) and (10)). For \(\nu=2\) this is exactly \(L_*(E)\). No theorem; perturbation theory and numerics.
- D. J. Thouless, PRL 61 (1988) 2141 (abstract): "Away from the band center, localization is produced by local regions in which the Bragg condition allows backward scattering, and the result agrees with that obtained from perturbation theory", with a different behaviour at the band centre. This is the mechanism of the proof.
- C. Wang, Commun. Math. Res. (2026), doi 10.4208/cmr.2026-0041, abstract: positivity and localization for all \(\lambda>0\), but only for energies in an interval at the upper edge, \([\lambda\|f\|_\infty+2-\frac{\delta_f}2,\lambda\|f\|_\infty+2]\), outside a small set. No overlap with Theorem D.
- J. Bourgain, LNM 1745 (2000), first two pages: positivity for small \(\lambda\) at most energies.

**Not read:** the full texts of Bourgain, LNM 1745, and J. Anal. Math. 87 (2002), of Wang and of Thouless.

**Searches:** arXiv (skew-shift, small coupling, Lyapunov exponent; June 2024 to 15 December 2026) and OpenAlex. Nothing overlaps with Theorem D.

**Assessment.** The value \(L_*\) and the mechanism are not new (1988). New as far as I know: a *proof* of positivity with this asymptotic value at *every* energy of a non-empty part of the spectrum inside \((-2,2)\) at small coupling; the scale \(\alpha\asymp\lambda^2\); neighbourhoods of every fraction \(p/q\). The formulation "New, as far as I know" in Section 8 is acceptable after F2.

## 6. Required fixes (text only)

- **F1 (Section 1, "What is not claimed").** "in particular at \(E=0\), where the exponent does tend to 0 in this regime" is wrong for the regime of Theorem D. There \(A\) is bounded and \(\varepsilon\to0\), and numerically \(L(0)/L_*(0)\) tends to a positive number that depends on \(A\) (\(q\) odd). `CONSTRUCTOR.md` is about fixed \(\lambda\) and \(\alpha\to p/q\), that is \(A\to\infty\). Suggested: "in particular at \(E=0\). The behaviour there is different: for fixed small \(\lambda\) and \(\alpha\to p/q\), \(q\) odd, the exponent tends to 0 (`CONSTRUCTOR.md`), while \(L_*(0)=\frac{\lambda^2}{16}\)." Section 7, item 3 is right.
- **F2 (Section 8).** Add Griniasty–Fishman 1988 and Thouless 1988 (prediction of the value and of the mechanism), Han–Lemm–Schlag (arXiv:1807.00233 and 1803.02034), Krüger 2011 (energies near \(2\cos\frac{\pi l}p\)). Say clearly that the value \(L_*\) was predicted in 1988 and that the theorem is a proof in a special range of parameters. On the sheet Bourgain himself refers to the work of Fishman and coauthors.
- **F3 (Theorem D and Section 7).** Say that \(A_0\) is not computed, that the proof as written gives a very large number (about \(10^9\)), and that the numerics at \(A=4\) to \(12\) test the mechanism, not the range of the theorem. Mention also the runs with \(A=3\) in `special.out` (\(L/L_*\) from \(.47\) to \(1.49\)) and the runs with \(q=3,5\). This fix changes if Section 7 of this report is confirmed and used.
- **F4 (Section 7, item 4).** Give the normalization of Han and Schlag (\(\alpha=2p/q\), coupling \(2\lambda\), average over one phase only, the other one fixed and Diophantine). The comparison is right, because Theorem D holds for every fixed \(x\) when \(\alpha\) is rational.
- **F5 (Section 7, item 1(i)).** `cell.out` uses \(\varepsilon=2\cdot10^{-4}\) for \(q=1\) (text: \(10^{-5}\) to \(10^{-4}\)), and the largest spread is \(9.5\) percent (text: 9).
- **F6 (Section 8, optional).** Krüger's \(\alpha_0(\lambda)\) is of order \(\lambda^4\), or \(\lambda^2/\log^2\lambda\) with his remark. So the range \(\alpha\asymp\lambda^2\) is new also for most energies.
- **F7 (Corollary E).** (a) \(\lambda_0\) depends on \(\rho,A_1\), also through the density of states. (b) Say: the absolutely continuous part of the spectral measures gives no mass to the set. (c) Say that \(\mathcal X\) depends on \(\alpha,\delta,\lambda\), and that nothing is claimed about the measure of \(\mathcal G\).
- **F8 (header).** Replace "Not audited yet" by the true status when both audits are complete.

## 7. A direct proof of Lemma 3 and explicit constants

> **Status.** This section is my own work (auditor A, an AI agent). It is not part of the audited object, and the verdict in Section 0 does not use it. **Nobody else has checked it**, and I cannot be the referee of my own proof. The numerical constants were verified with interval arithmetic (`explicit_iv.py`), the statements were tested numerically (7.8). This does not replace a check of the proof.

### 7.1 Result

**Theorem D′.** Theorem D holds with \(A_0=70\) and with (1.1) replaced by
\[
-\frac{63}{A^2}\le\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\le\frac{23}{A^2}. \tag{7.1}
\]
That is: for \(q\ge1\), \(0<\rho\le\frac14\), \(A_1\ge70\) there is \(\varepsilon_0(q,\rho,A_1)>0\) such that (7.1) holds for every reduced \(p/q\), \(0<\varepsilon=|\alpha-\frac pq|\le\varepsilon_0\), \(\lambda=A\sqrt{q\varepsilon}\), \(70\le A\le A_1\), and every \(E=2\cos\kappa\) with \(\|2q\kappa/\pi\|\ge\rho\). In particular \(L(E)\ge0.98\,L_*(E)>0\).

**First version** (weaker, but with the smallest change of the author's text): for \(A\ge70\)
\[
\Bigl|\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\Bigr|\le\frac{10.5}A. \tag{7.2}
\]
This contains the values that I announced in my first message (\(A_0=160\), bound \(12/A\)).

Lemma 1 and Lemma 2 of the object are used without change. Lemma 3 is replaced by Lemma 3′ in 7.4. The first version is in 7.5, the second in 7.6. \(\varepsilon_0\) is still not computed.

### 7.2 Notation, choice of \(T\) and \(\varepsilon_0\)

As in the object: \(a=a_T\), \(b=b_T\), \(|a|^2-|b|^2=1\), \(s'=s|F_T|\), \(\phi_0=\arg F_T\), \(\zeta(z)=s'\cos(z+\phi_0)\), \(f_1(z)=e^{i\zeta(z)}+\kappa_1e^{2iz}e^{-i\zeta(z)}\), \(|\kappa_1|=\frac{|b|^2}{|a|^2}=1-|a|^{-2}\). New: \(\iota=-\log|\kappa_1|>0\) and \(\beta=2\phi_0-\arg\kappa_1\).

\(A\ge70\) gives \(s\ge35\). By Lemma 2 (uniform for \(s\in[35,s_1]\)), by \(F_T\to e^{i\pi/4}\), and because \(C_1\) in Lemma 1 does not depend on \(T\), we can fix \(T=T(q,\rho,A_1)\) such that
\[
\bigl|2\log|a|-\tfrac{s^2}4\bigr|\le\tfrac1{100},\qquad\bigl||F_T|-1\bigr|\le\tfrac1{100},\qquad\tfrac{C_1}T\le\tfrac1{200}, \tag{7.3}
\]
and then \(\varepsilon_0\) such that \(\|T_K^{\rm ex}-T_K\|\le\frac1{100}\) for \(\varepsilon\le\varepsilon_0\), \(|\tau|\le1\) and all \(K,x,y\). It follows that
\[
s'\ge34.65>33,\qquad s'\le1.01\,s,\qquad 0<\iota\le2|a|^{-2}\le10^{-132}. \tag{7.4}
\]

### 7.3 The modulus of \(f_1\)

For \(z=\Gamma+i\tau\) with real \(\Gamma\) put \(w=\Gamma+\phi_0\), \(B=s'\sinh\tau\) and
\[
D=2B\sin w+2\tau+\iota,\qquad\theta=2s'\cosh\tau\cos w-2w+\beta .
\]
Then
\[
|f_1(\Gamma+i\tau)|^2=|\kappa_1|\,e^{-2\tau}\,(2\cosh D+2\cos\theta)=e^{-2\tau-\iota}\,(2\cosh D+2\cos\theta). \tag{7.5}
\]

*Proof.* \(i\zeta(z)=is'(\cos w\cosh\tau-i\sin w\sinh\tau)=B\sin w+is'\cosh\tau\cos w\). So \(f_1=P+Q\) with \(|P|=e^{B\sin w}\), \(|Q|=e^{-\iota-2\tau-B\sin w}\) and \(\arg P-\arg Q\equiv2s'\cosh\tau\cos w-\arg\kappa_1-2\Gamma=\theta\), because \(2\Gamma=2w-2\phi_0\). Hence \(|P||Q|=e^{-2\tau-\iota}\), \(|P|/|Q|=e^D\), and \(|P+Q|^2=|P||Q|(e^D+e^{-D}+2\cos\theta)\). \(\square\)

*Idea.* \(f_1\) is small only if \(D\approx0\) and \(\theta\approx\pi\). \(D\approx0\) forces \(\sin w\approx0\), so \(w\) is near \(0\) or near \(\pi\). There \(\theta\approx\pm2s'\cosh\tau+\beta\). Choose \(\tau\) such that \(2s'\cosh\tau\) is \(0\) or \(\pi\) modulo \(2\pi\). Then both signs give the same number, and one of the two choices puts it at distance at least \(\frac\pi2\) from \(\pi\).

### 7.4 The replacement of Lemma 3

**Lemma 3′.** Let \(s'\ge33\) and \(0<\iota\le10^{-6}\).

(a) There is a \(\tau\in[\frac14,\frac12]\) with \(|f_1(\Gamma+i\tau)|\ge\frac35\) for all real \(\Gamma\).

(b) There is a \(\tau\in[s'^{-1/2},\,2.7\,s'^{-1/2}]\subset(0,0.4701]\) with \(|f_1(\Gamma+i\tau)|\ge\frac12\) for all real \(\Gamma\), and with
\[
\tfrac12\log(2\cosh D+2\cos\theta)\ \ge\ \tfrac12|D|-\tfrac54e^{-|D|}\qquad\text{for all real }\Gamma. \tag{7.6}
\]

*Proof. Choice of \(\tau\).* Let \(P^*=0\) if \(\cos\beta\ge0\) and \(P^*=\pi\) if \(\cos\beta<0\). So \(\cos(\beta+P^*)=|\cos\beta|\ge0\). On \([\frac14,\frac12]\) the function \(2s'\cosh\tau\) increases by \(2s'(\cosh\frac12-\cosh\frac14)\ge66\cdot0.0962>6.34>2\pi\). On the interval in (b) it increases by at least \(s'\cdot\frac{2.7^2-1}{s'}=6.29>2\pi\), because \(\cosh\tau-\frac{\tau^2}2\) is increasing for \(\tau\ge0\). So in both cases the interval contains a \(\tau\) with
\[
2s'\cosh\tau\equiv P^*\pmod{2\pi}. \tag{7.7}
\]
We take this \(\tau\).

*Points with \(|D|\ge1\).* By (7.5), \(|f_1|^2\ge e^{-2\tau-\iota}(2\cosh1-2)\). This is at least \(0.399>\frac9{25}\) in (a) and at least \(0.424>\frac14\) in (b). Moreover \(\frac12\log(2\cosh D+2\cos\theta)\ge\frac12\log(2\cosh D-2)=\frac{|D|}2+\log(1-e^{-|D|})\ge\frac{|D|}2-\frac54e^{-|D|}\), because \(-\log(1-x)\le\frac54x\) for \(0\le x\le e^{-1}\) (the quotient \(-\log(1-x)/x\) is increasing, and at \(x=e^{-1}\) it is \(1.2469\)).

*Points with \(|D|<1\).* Then \(2B|\sin w|\le1+2\tau+\iota\), so \(|\sin w|\le t_\tau:=\frac{1+2\tau+\iota}{2s'\sinh\tau}\). Write \(w=m\pi+\delta\) with \(m\in\mathbb Z\), \(|\delta|\le\frac\pi2\). Then \(|\delta|\le\delta_\tau:=\arcsin t_\tau\) and \(\cos w=(-1)^m\cos\delta\). By (7.7), \((-1)^m2s'\cosh\tau\equiv P^*\), because \(P^*\in\{0,\pi\}\). So
\[
\theta\equiv P^*+\beta+r\pmod{2\pi},\qquad r=-(-1)^m2s'\cosh\tau\,(1-\cos\delta)-2\delta,\qquad|r|\le r_\tau:=s'\cosh\tau\;\delta_\tau^2+2\delta_\tau .
\]
If \(r_\tau\le\frac\pi2\), then
\[
\cos\theta=\cos(P^*+\beta)\cos r-\sin(P^*+\beta)\sin r\ge-\sin r_\tau. \tag{7.8}
\]
The number \(t_\tau\) decreases when \(\tau\) increases: the derivative of \(\frac{1+2\tau+\iota}{\sinh\tau}\) has the sign of \(2\sinh\tau-(1+2\tau+\iota)\cosh\tau\), which is negative because \(\tanh\tau\le\tau\).

(a) \(t_\tau\le t_{1/4}\le\frac{2.97}{s'}\le0.09\). So \(\delta_\tau\le\frac{2.975}{s'}\) and \(r_\tau\le\frac{\cosh\frac12\cdot2.975^2+2\cdot2.975}{s'}\le\frac{15.94}{s'}\le0.4831\). By (7.8), \(2\cosh D+2\cos\theta\ge2-2\sin0.4831\ge1.07\), and \(|f_1|^2\ge1.07\,e^{-1-\iota}\ge0.393>\frac9{25}\).

(b) Let \(u=s'^{-1/2}\le33^{-1/2}\). Since \(\sinh u\ge u\), \(t_\tau\le t_u\le(\frac12+u+\frac\iota2)u\). Put \(\delta^*=\arcsin((\frac12+u+\frac\iota2)u)\). Then \(\delta_\tau\le\delta^*\) and \(r_\tau\le\cosh(2.7u)\bigl(\frac{\delta^*}u\bigr)^2+2\delta^*\). This is increasing in \(u\), and at \(u=33^{-1/2}\) one has \(\delta^*\le0.1177\), \(r_\tau\le0.7432\). By (7.8), \(2\cos\theta\ge-2\sin0.7432\ge-1.3535\). So \(|f_1|^2\ge e^{-0.9402-\iota}(2-1.3535)\ge0.252>\frac14\). For (7.6) it remains to see that \(g(D)=\frac12\log(2\cosh D-1.3535)-\frac D2+\frac54e^{-D}\ge0\) for \(0\le D\le1\). For \(D\in[d_1,d_2]\) we have \(g(D)\ge\frac12\log(2\cosh d_1-1.3535)-\frac{d_2}2+\frac54e^{-d_2}\). This is at least \(0.29\), \(0.16\), \(0.06\) for the intervals \([0,\frac12]\), \([\frac12,\frac34]\), \([\frac34,1]\). \(\square\)

### 7.5 First version: error \(10.5/A\)

**Norms.** On the line \(\operatorname{Im}z=\tau\), \(0\le\tau\le1\), the moduli of the entries of \(M_+(z_K^+)\) are at most those of \(|a|\begin{pmatrix}1&e^\tau\\e^{-\tau}&1\end{pmatrix}\), and those of \(M_-(z_K^-)\) at most those of the transposed matrix. This matrix has rank one and norm \(|a|(e^\tau+e^{-\tau})\). And \(\|e^{i\zeta\sigma_3}\|=e^{|\operatorname{Im}\zeta|}\) with \(|\operatorname{Im}\zeta|=s'\sinh\tau\,|\sin(\Gamma_K+\phi_0)|\). So
\[
\|T_K\|\le U_K:=|a|^2(2\cosh\tau)^2\exp\bigl(s'\sinh\tau\,|\sin(\Gamma_K+\phi_0)|\bigr),\qquad\log\|T_K^{\rm ex}\|\le\log U_K+10^{-100}, \tag{7.9}
\]
because \(\log(U+\frac1{100})\le\log U+\frac1{100U}\). With \(1.01\sinh1\le1.187\) this gives
\[
\ell\mathcal L(1)\le\tfrac{s^2}4+2.27+1.187\,s,\qquad\ell\mathcal L(0)\le\tfrac{s^2}4+0.01+2\log2+10^{-100}\le\tfrac{s^2}4+1.397. \tag{7.10}
\]

**Lemma 4 with constants.** Let \(s\ge35\), \(\varepsilon\le\varepsilon_0\), \(\tau\) as in Lemma 3′(a). For all \(x,y\): \(\liminf\frac1n\log\|M_n(x,y;\tau)\|\ge\frac1\ell(\frac{s^2}4-0.98)\).

*Proof.* As in the object, with the cone \(\mathcal K_K=\{v:|\ell_+(z_K^+)\cdot v|\ge0.39\|v\|\}\). Let \(v\in\mathcal K_K\), \(\|v\|=1\), \(G=a_1\ell_+(z_K^+)\cdot v\). Then \(|G|\ge0.39|a|\). On the line \(|e^{\pm i\zeta}|\le e^{s'\sinh\frac12}\le e^{0.53s}\). There are three errors: the second term in (4.1), the second term in (4.2), and \(\|T_K^{\rm ex}-T_K\|\le\frac1{100}\). Divided by \(|a_3Gf_1(z_K)|\ge0.39\cdot0.6\,|a|^2\) they are together at most \(12\,e^{0.53s}|a|^{-2}\le10^{-120}\) (their contributions are \(8.3\), \(1.7\) and \(0.1\) in place of 12). So
\[
T_K^{\rm ex}v=a_3Gf_1(z_K)(\mathbf e+\mathbf r),\quad\|\mathbf r\|\le10^{-120},\quad\mathbf e=\Bigl(1,\tfrac{b_4}{a_3}e^{-iz_K^-}\Bigr)^T,\quad\|\mathbf e\|^2=1+X,\quad X=e^{2\tau-\iota}\ge e^{\frac12-\iota}.
\]
First, \(\|T_K^{\rm ex}v\|\ge0.39\cdot0.6\cdot1.627\,|a|^2\ge e^{s^2/4-0.98}\). Second, \(|\ell_+(z_{K-1}^+)\cdot\mathbf e|\ge X-1\), and \(\frac{X-1}{\sqrt{1+X}}\) is increasing in \(X\) and at least \(0.398\) for \(X\ge e^{\frac12-\iota}\). Since \(\|\ell_+\|\le2\), it follows that \(T_K^{\rm ex}v\in\mathcal K_{K-1}\). The rest is as in the object. \(\square\)

**Proof of (7.2).** Let \(c=\frac{s^2}4=\ell L_*(E)\). By convexity, for \(\tau\le\frac12\),
\[
\ell L(E)\ge\frac{(c-0.98)-\tau(c+2.27+1.187s)}{1-\tau}=c-\frac{0.98+\tau(2.27+1.187s)}{1-\tau}\ge c-4.23-1.187\,s,
\]
because the last quotient increases with \(\tau\). With \(s\ge\frac A2\ge35\):
\[
\frac L{L_*}-1\ge-\frac{4\cdot4.23}{s^2}-\frac{4\cdot1.187}s\ge-\frac1s\Bigl(\frac{16.92}{35}+4.748\Bigr)\ge-\frac{5.24}s\ge-\frac{10.5}A,\qquad\frac L{L_*}-1\le\frac{4\cdot1.397}{s^2}\le\frac{23}{A^2}\le\frac{0.33}A .\qquad\square
\]

### 7.6 Second version: error \(63/A^2\)

Now let \(\tau\) be as in Lemma 3′(b), \(u=s'^{-1/2}\). So \(u\le\tau\le2.7u\le0.4701\) and \(2\tau\le0.9402<1\) (Lemma 1 is needed at the heights \(0,\tau,2\tau\)). Put
\[
m(\tau)=\frac1{2\pi}\int_0^{2\pi}\log|f_1(\Gamma+i\tau)|\,d\Gamma .
\]
The gain compared with the first version comes from two things: the heights are small, and the growth is not estimated by its minimum but averaged over \(y\).

**Step 1 (growth).** \(\ell\mathcal L(\tau)\ge2\log|a|+m(\tau)+2\tau-\iota-10^{-50}\).

*Proof.* Fix \(x\) and \(y\). Let \(\mathbf e_K=(1,\frac{b_4}{a_3}e^{-iz_K^-})^T\), \(\ell_K=\ell_+(z_K^+)\), and
\[
p_K=\ell_K\cdot\mathbf e_{K+1}=1+\frac{b_1b_4}{a_1a_3}e^{-i(z_K^++z_{K+1}^-)} .
\]
(\(\mathcal C_{K+1}\) is the left neighbour of \(\mathcal C_K\).) The second term has modulus \(|\kappa_1|e^{2\tau}=e^{2\tau-\iota}\). So \(|p_K|\ge e^{2\tau-\iota}-1\ge2\tau-\iota\ge\tau\). Let \(\omega=e^{-s^2/8}\). For \(s\ge35\) one has \(\frac{100}\tau e^{0.53s}|a|^{-2}\le\omega\) and \(\frac{100\,\omega}\tau\le10^{-60}\).

*Claim.* If \(v=\mu(\mathbf e_{K+1}+\mathbf r)\) with \(\mu\ne0\), \(\|\mathbf r\|\le\omega\), then
\[
T_K^{\rm ex}v=\mu'(\mathbf e_K+\mathbf r'),\qquad\|\mathbf r'\|\le\omega,\qquad\mu'=a_1a_3\,f_1(z_K)\,p_K(1+\eta_K)\,\mu,\qquad|\eta_K|\le10^{-55}. \tag{7.11}
\]
Indeed \(\ell_K\cdot v=\mu p_K(1+O(\frac{2\omega}\tau))\) and \(\|v\|\le2|\mu|\). Put \(G=a_1\ell_K\cdot v\). By (4.1), \(M_+v=G\bigl[(1,\frac{b_2}{a_1}e^{iz_K^+})^T+(0,\eta')^T\bigr]\) with \(|\eta'|=\frac{|v_2|}{|a||G|}\le\frac{2.1}{\tau|a|^2}\). So \(\ell_-(z_K^-)\cdot e^{i\zeta\sigma_3}M_+v=Gf_1(z_K)(1+\eta'')\) with \(|\eta''|\le2e^{0.53s}|\eta'|\le\omega\), where \(|f_1|\ge\frac12\) was used. The second component of \(e^{i\zeta\sigma_3}M_+v\) is at most \(1.01\,|G|e^{0.53s}\). So by (4.2) the second term there, divided by \(|a_3Gf_1|\), is at most \(2.1\,e^{0.53s}|a|^{-2}\). The error \(\frac1{100}\|v\|\), divided by \(|a_3Gf_1|\ge0.49\,|a|^2\tau|\mu|\), is at most \(\frac{0.05}{\tau|a|^2}\). This proves (7.11).

Start with \(v=\mathbf e_{K_0+1}\) at the first full cell \(\mathcal C_{K_0}\) to the right of 0 and use (7.11) in all following cells. Since \(\|\mathbf e_K+\mathbf r\|\ge\frac12\), the product of the exact cell matrices over \(N\) cells satisfies
\[
\log\|T^{\rm ex}\cdots T^{\rm ex}\|\ge\sum_K\bigl(2\log|a|+\log|f_1(z_K)|+\log|p_K|-10^{-54}\bigr)-2 .
\]
Integrate over \(y\in[0,1]\) for fixed \(x\). The cells depend on \(x\), but not on \(y\). We have \(z_K=2\pi y+i\tau+\text{const}\), so \(\int_0^1\log|f_1(z_K)|dy=m(\tau)\). And \(z_K^++z_{K+1}^-=z_K+z_{K+1}+\text{const}=4\pi y+2i\tau+\text{const}\), all constants real. So by Jensen's formula \(\int_0^1\log|p_K|dy=\max(0,2\tau-\iota)=2\tau-\iota\). The two incomplete cells and the change of variables in 2.3 contribute \(O(1)\), for fixed \(\varepsilon\) uniformly in \(x,y\). Divide by \(n\) and let \(n\to\infty\); \(N/n\to\frac1\ell\). \(\square\)

**Step 2 (lower bound for \(m\)).** \(m(\tau)\ge\frac{2B}\pi-\tau-\frac\iota2-\frac{0.50125}B\), where \(B=s'\sinh\tau\ge s'\tau\ge\frac1u\ge\sqrt{33}\).

*Proof.* By (7.5) and (7.6), \(\log|f_1|\ge-\tau-\frac\iota2+\frac{|D|}2-\frac54e^{-|D|}\). The mean of \(\frac{|D|}2=|B\sin w+\tau+\frac\iota2|\) over \(w\) is at least the mean of \(|B\sin w|\), which is \(\frac{2B}\pi\) (use \(w\to-w\) and \(|X+c|+|-X+c|\ge2|X|\)). For the mean of \(e^{-|D|}\) use that \(t=\sin w\) has the density \(\frac1{\pi\sqrt{1-t^2}}\) on \((-1,1)\). On \(|t|\le\frac12\) the density is at most \(\frac2{\sqrt3\,\pi}\), and \(\int_{\mathbb R}e^{-|2Bt+2\tau+\iota|}dt=\frac1B\). The set \(|t|>\frac12\) has measure \(\frac23\), and there \(|D|\ge B-2\tau-\iota\ge B-1\). Since \(Be^{-B}\) decreases for \(B\ge1\), the mean of \(e^{-|D|}\) is at most
\[
\frac1B\Bigl(\frac2{\sqrt3\,\pi}+\frac23\,e\,\sqrt{33}\,e^{-\sqrt{33}}\Bigr)\le\frac{0.401}B .\qquad\square
\]

**Step 3 (upper bound at height \(2\tau\)).** The mean of \(|\sin|\) is \(\frac2\pi\). Integrating (7.9) over \(y\) for fixed \(x\) gives
\[
\ell\mathcal L(2\tau)\le2\log|a|+2\log(2\cosh2\tau)+\tfrac2\pi s'\sinh2\tau+10^{-100}. \tag{7.12}
\]

**Step 4 (convexity at \(0,\tau,2\tau\)).** \(2\mathcal L(\tau)\le\mathcal L(0)+\mathcal L(2\tau)\). Hence by Steps 1 to 3
\[
\ell L(E)\ge2\log|a|-\tfrac4\pi s'\sinh\tau(\cosh\tau-1)+\bigl[2\tau-2\log\cosh2\tau\bigr]-2\log2-\tfrac{1.0025}B-10^{-49}. \tag{7.13}
\]
Here \(\frac{4B}\pi-\frac2\pi s'\sinh2\tau=-\frac4\pi s'\sinh\tau(\cosh\tau-1)\) was used. Now:

- \(\frac4\pi s'\sinh\tau(\cosh\tau-1)\le\frac4\pi\frac{\sinh(2.7u)(\cosh(2.7u)-1)}{u^2}\le2.305\), because this increases with \(u\) and \(u\le33^{-1/2}\).
- \(\tau-\log\cosh2\tau\ge0\) for \(0\le\tau\le0.4701\): this function vanishes at 0, first increases and then decreases, and is \(\ge0.08\) at \(0.4701\).
- \(\frac{1.0025}B\le1.0025\,u\le0.1746\), and \(2\log|a|\ge\frac{s^2}4-0.01\).

The sum is
\[
\ell L(E)\ge\tfrac{s^2}4-0.01-2.305-1.3863-0.1746-10^{-49}\ge\tfrac{s^2}4-3.88 .
\]
Together with \(\ell L(E)\le\frac{s^2}4+1.397\) from (7.10), \(\ell L_*=\frac{s^2}4\) and \(s\ge\frac A2\): \(-\frac{62.1}{A^2}\le\frac L{L_*}-1\le\frac{22.4}{A^2}\). This is (7.1). \(\square\)

### 7.7 What changes in the text if the author uses it

- Theorem D: "one can take \(A_0=70\)", error \(63/A^2\) in place of \(C_0\frac{\log A}A\). In the introduction "rate \(\frac1\ell(\frac{s^2}4-O(s\log s))\)" becomes "rate \(\frac1\ell(\frac{s^2}4-O(1))\)". In the second version the heights are of order \(s^{-1/2}\), and the average over \(y\) replaces the uniform rate.
- Corollary E (a): \(L\ge0.98\,L_*\ge\frac{\lambda^2}{17}\) for \(\alpha\in[\frac{\lambda^2}{A_1^2},\frac{\lambda^2}{4900}]\). (c): the error is at most \(\frac{252}{n^2}\).
- F3 becomes: "\(\varepsilon_0\) is not computed".
- With the second version Lemma 4 of the object is not needed any more (Step 1 replaces it).

### 7.8 Numerical tests of this section

- `explicit_iv.py`: the constants above in interval arithmetic, 53 inequalities, all true.
- `explicit_mc.py`: (7.5) at 6000 random points, relative error \(2\cdot10^{-14}\). Lemma 3′ with \(\tau\) from the rule (7.7), 6300 random \((s',\phi_0,\kappa_1)\) with \(33\le s'\le3000\): \(\tau\) always exists; \(\min|f_1|\ge0.857\) in (a) (proved \(0.6\)) and \(\ge0.899\) in (b) (proved \(0.5\)); (7.6) (up to rounding for large \(|D|\)) and Step 2 hold in all cases. Step 1: products of 400 matrices \(T_K\) with random phases, \(s=5\) to \(36.5\): the logarithm of the norm agrees with \(\sum(2\log|a|+\log|f_1|+\log|p_K|)\) per cell up to \(2\cdot10^{-3}\) (\(s=5\)), \(10^{-7}\) (\(s=8\)), \(10^{-13}\) (\(s\ge12\)).
- `bigA.py`, `bigA_dev.py`, `bigA_dev2.py`: the exponent of the original operator for \(A=70\) and \(A=110\), inside the range of Theorem D′. Allowed for \(\varepsilon\to0\): \(\ell L-\frac{s^2}4\in[-3.88,1.40]\).

  Table: \(\ell L-\frac{s^2}4\) (standard error).

| \(p/q\), \(h\), \(\varrho\) | \(E\) | \(A=70\), \(\varepsilon=10^{-7}\) | \(A=70\), \(\varepsilon=10^{-8}\) | \(A=110\), \(\varepsilon=10^{-8}\) |
|---|---|---|---|---|
| 0/1, 0, .25 | 1.414 | +.09 (.05) | +.04 (.07) | −.18 (.13) |
| 0/1, 0, .35 | .908 | +.25 (.05) | +.02 (.13) | −.06 (.11) |
| 0/1, 0, .45 | .313 | +.14 (.04) | +.05 (.11) | +.11 (.10) |
| 1/2, 1, .20 | −.618 | +.00 (.06) | −.00 (.11) | −.23 (.11) |
| 1/2, 0, .40 | 1.618 | +.40 (.06) | +.35 (.07) | +.86 (.09) |
| 1/3, 1, .20 | .618 | +.04 (.06) | +.02 (.09) | +.06 (.14) |
| 2/3, 1, .33 | .354 | −.19 (.06) | +.08 (.08) | +.22 (.12) |

  All 21 values lie in the allowed interval. \(L/L_*\) is between \(.9994\) and \(1.0007\); (7.1) allows \([.9871,1.0047]\) for \(A=70\) and \([.9948,1.0019]\) for \(A=110\). The sharper prediction of 4.7 is at most \(.08\) in modulus here (my program for it overflows for \(s>75\)). The line \(1/2,0,.40\) deviates from it significantly, because \(X=s^2\sqrt{q\varepsilon}\) is not small there. The deviation disappears with \(X\): for \(A=70\) it is \(+8.5\), \(+.3\), \(+.6\), \(+.35\), \(-.03\,(.11)\) at \(\varepsilon=10^{-6},10^{-7},3\cdot10^{-8},10^{-8},10^{-9}\), that is \(X=5.0,1.6,.87,.50,.16\). (The first value is outside the allowed interval. This is no contradiction: \(\varepsilon\) is not small enough.)
- `bigA_tau.py`, `bigA_tau2.py`: Steps 1 and 3 for the original operator at complex phase, \(A=70\), \(q=1,2,3,5\), heights \(0,\tau,2\tau\) with \(\tau\) from (7.7). (Average over 16 equidistant \(y\) at fixed \(x\), 8 to 20 cells.) \(\ell\mathcal L\) is always below the upper bound (7.12). It differs from the right side of Step 1, \(2\log|a|+m(\tau)+2\tau\), by at most \(.24\) at \(X=.27\) to \(.41\), with both signs. (So for such \(\varepsilon\) it can be a little below the lower bound of Step 1, which is a limit statement.) For \(q=1\) the difference is \(-.06,+.22,-.09,+.007\,(.014),-.012\,(.007)\) at \(\varepsilon=3\cdot10^{-7},10^{-7},3\cdot10^{-8},10^{-8},3\cdot10^{-9}\). So Step 1 is sharp.
- *Labels in my programs:* the comments in `explicit_iv.py` and `explicit_mc.py` use an older numbering. Their (7.2), (7.3), (7.6) are (7.5), (7.6), (7.9)/(7.12) here.

### 7.9 Points for the check by auditor B

1. (7.5), and that \(\theta\) contains \(-2w\), not \(-2\Gamma\) (the constant \(\beta\)).
2. (7.7) and the step "\((-1)^m2s'\cosh\tau\equiv P^*\)"; the bound for \(r\).
3. Step 1: the averages over \(y\) are taken for fixed \(x\), where the cells do not depend on \(y\); the slopes of \(\Gamma_K\) and of \(z_K^++z_{K+1}^-\) in \(y\) are \(2\pi\) and \(4\pi\).
4. That \(T\) and \(\varepsilon_0\) are chosen after \(q,\rho,A_1\) only, and that \(C_1\) in Lemma 1 does not depend on \(T\).
5. \(2\tau\le1\), so Lemma 1 is available at height \(2\tau\).
6. The constants (`explicit_iv.py`).

### 7.10 Remark (not proved)

If the upper bound (7.12) and the bound at \(\tau=0\) are replaced by the exact growth as in Step 1, one should get \(\ell L(E)=\frac{s^2}4+\frac1{2\pi}\int_0^{2\pi}\log|f_1(\Gamma)|d\Gamma+o(1)\), where the integral is \(O(s^{-1/2})\) and oscillates. Then the true size of the error is \(A^{-5/2}\). This is the prediction that agrees with the numerics in 4.7. I have not written a proof.

\(A_0=70\) is not optimal. It comes from \(s'\ge33\), which makes the interval of heights long enough for (7.7). With larger heights the same method should give a smaller \(A_0\). I have not carried this out.

## 8. Label and public sentences

**Label.** "Partial progress (audited, not independently reconstructed)." If audit B is also positive, one may add "two hostile audits by AI agents". It must be said that no human has checked it. Not "solved", not "verified".

**Accepted public sentence** (with the present proof):

> There is an absolute constant \(A_0\) (not computed) with the following property. Let \(p/q\) be a reduced fraction, \(0<\rho\le\frac14\) and \(A_1\ge A_0\). If \(\alpha\) is close enough to \(p/q\) (depending on \(q,\rho,A_1\)) and \(\lambda=A\sqrt{q|\alpha-p/q|}\) with \(A_0\le A\le A_1\), then \(L(E)=\bigl(1+O(\frac{\log A}A)\bigr)\frac{\lambda^2}{4(4-E^2)}>0\) at every energy \(E=2\cos\kappa\) with \(\|2q\kappa/\pi\|\ge\rho\). For \(q=1\) this means: for every \(0<\lambda\le\lambda_0(\rho,A_1)\) and every \(\alpha\in[\lambda^2/A_1^2,\lambda^2/A_0^2]\) the exponent is positive on all of \([-2,2]\) except three explicit intervals at \(-2\), \(0\) and \(2\) of total length at most \(4\pi\rho\). The pairs \((\alpha,\lambda)\) are special. Nothing is claimed for a typical fixed frequency at arbitrarily small couplings, for the excluded energies, or for localization. The question stays open.

With the credit: the value was predicted by Griniasty and Fishman and by Thouless (1988); Bourgain (2000) and Krüger (2010, unpublished) proved positivity for most energies when \(\alpha\) is much smaller.

If Section 7 is confirmed by somebody else: "\(A_0=70\)" and "\(1+O(A^{-2})\), error at most \(63/A^2\)" in place of "absolute constant (not computed)" and "\(1+O(\frac{\log A}A)\)".

**Forbidden sentences.**

- "P185 is solved", "positivity at all energies", "positivity for all small couplings".
- "for almost every \(\alpha\) at arbitrarily small couplings" (inside \((-2,2)\)); "for typical \(\alpha\)". The set \(\mathcal G\) in Corollary E(c) is a dense \(G_\delta\) set. Its measure may be zero.
- An explicit \(A_0\) from the present text; an explicit \(\varepsilon_0\) from any text; "proved for \(A=4\) to \(12\)".
- "a new formula for the Lyapunov exponent". The value is from 1988 (and is the Figotin–Pastur value).
- Anything on localization or on pure point spectrum. (b) only excludes absolutely continuous spectrum.
- Anything on \(E=0\) and \(E=\pm2\), in particular "\(L(0)\to0\) in this regime".
- Any claim that a human has checked the proof.

## 9. Files

`audit-bulk/A/`: `LOG.md`, `own-verdict-before-comparison.md`, programs (`*.py`, `*.c`), outputs (`out_*.txt`), `rerun/` (programs of the author), `refs/` (downloads, not to be committed), `SHA256SUMS.txt` (hashes of all programs and outputs).
