# P185, Theorem U and Corollary V (uniformity in q, almost every frequency): second hostile audit

Text audited: `CONSTRUCTOR-5-uniform.md`, sha256 `6255fc04d7759a2a283855d0be147ed85afc706ae62d42f393a2c724690f4e39` (527 lines; frozen copy in `audit-uniform-2/`).
Basis: [D] = `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md`, sha256 `799255cb68085375335ff09be7ed2bb4f21d3ffa1facf3f43a954406521e21b9` (audited twice before; its statements are taken as given here).
Auditor: an AI agent that did not write the text or [D] and did not see the report of the first auditor (folder `audit-uniform/`). No human has checked this report.
Scripts and outputs: `audit-uniform-2/`. Working log with times: `audit-uniform-2/worklog.md`.

STATUS: in work (Parts A, B final; Parts C, D and Corollary V written, computations being completed).

## 1. Verdict per part

| Part | Verdict |
|---|---|
| Section 1 (class \(\mathcal C_M\), counting) | VALID WITH MINOR FIXES (F1, a constant; F2, a convention) |
| Part A (Lemma A.1 to Lemma A.5) | VALID WITH MINOR FIXES (F3, a constant) |
| Part B (sewing lemma) | VALID |
| Part C (block cocycle, Lemmas C.1 to C.6) | VALID (F7 is optional) |
| Theorem U (Section 5.1) | VALID WITH MINOR FIXES (F4, the list of what is used from [D]) |
| Lemma 5.1 (convergents) | VALID |
| Lemmas 5.2 and 5.3 (density of states) | VALID WITH MINOR FIXES (F6, a condition on \(c_0\)) |
| Corollary V | VALID WITH MINOR FIXES (F5, order of quantifiers in the last statement) |

All verdicts are relative to [D]. I found no error and no gap. No fix changes a statement in the main results, and no fix needs a new idea.

## 2. Claim as stated

**Theorem U.** \(A_0,C_0\) absolute; \(M\ge1\), \(0<\rho\le\frac14\), \(A_1\ge A_0\), \(0<c_0<1\). There is \(\eta_0(M,\rho,A_1,c_0)>0\), independent of \(q\), such that for \(p/q\in\mathcal C_M\) (that is \(a_{k-j}\le M(1+j)^2\) for the partial quotients of \(p/q\)), \(0<q^2|\alpha-\frac pq|\le\eta_0\), \(\lambda=A\sqrt{q|\alpha-\frac pq|}\), \(A_0\le A\le A_1\), and all \(E=2\cos\kappa\) with \(\sin\kappa\ge c_0\), \(\|2q\kappa/\pi\|\ge\rho\):
\[
|L(E)/L_*(E)-1|\le C_0\log A/A,\qquad L_*(E)=\frac{\lambda^2}{4(4-E^2)}.
\]

**Corollary V.** For almost every \(\alpha\) and every \(\mu\in(0,\frac12)\) there are \(J_k=[\lambda_k,\lambda_k/\mu]\), \(\lambda_k\to0\), and finite unions of intervals \(\mathcal X^{(k)}\subset[-2,2]\) of total length \(\le\mu\), such that for all \(\lambda\in J_k\): \((1-\mu)L_*\le L\le(1+\mu)L_*\) on \([-2,2]\setminus\mathcal X^{(k)}\); these energies carry at least the part \(1-\mu\) of the density of states; no absolutely continuous spectrum there for almost every \((x,y)\). The union of the \(J_k\) has positive lower logarithmic density at 0.

## 3. Does it answer the question on the sheet?

No. It is partial progress. The sheet P185 asks: "Skew-shift Schrödinger operators: positive Lyapunov exponent and Anderson localization at small (all) coupling", and quotes the conjecture "Let \(\omega\) be irrational. For every \(\lambda>0\) and every \(E\in\mathbb R\), it holds that \(L(\lambda,E)>0\)".

| | conjecture | Corollary V |
|---|---|---|
| frequencies | every irrational | almost every |
| couplings | all \(\lambda>0\) | \(\lambda\in\bigcup J_k\), which contains arbitrarily small \(\lambda\), but not all small \(\lambda\) |
| energies | all | \([-2,2]\) outside of \(\mathcal X^{(k)}\); \(E=0\) and the neighbourhoods of \(\pm2\) are always excluded |
| localization | asked | nothing |

Compared with the sheet it is new for this project: up to now the sheet has a statement for almost every frequency only at energies \(|E|\ge2+\omega\), and names "all of \([-2,2]\)" as open. Compared with Theorem D and Corollary E of [D], the dense \(G_\delta\) set of frequencies (perhaps of measure 0) is replaced by a set of full measure.

## 4. Step-by-step check

### 4.1 Section 1 and Part A

1. **Fact 1.1.** OK. The signs of \(\Delta_i\) and \(\Delta_{i+1}\) are opposite (or \(\Delta_{i+1}=0\)), \(a\) and \(b\) have opposite signs, so \(a\Delta_i\) and \(b\Delta_{i+1}\) do not cancel. It holds for both expansions of \(p/q\). Brute force: all \(p/q\) with \(q<260\), all \(i\), both expansions (193972 cases), no violation.
2. **Lemma 1.2.** OK after F1. The text says \(\frac1{16q}\le\frac\Delta2\). It knows only \(\Delta\ge\frac1{8q+1}\), so for \(L=8q+1\) this can fail by a small factor. With \(\Delta\ge\frac1{9q}\): \(|h\varepsilon|\le\frac9{16}\Delta\), and one counts \(\|hp/q+\gamma\|\le2\Delta\) instead of \(\frac32\Delta\). The total becomes \(2L\Delta(8+\frac L{q_i})\). Only the constant changes. The three cases \(i=0\), \(1\le i<k\), \(i=k\) are all covered, also \(q=1\).
3. **Lemma 1.3.** OK. \(q\ge\phi^{j-1}q_{i+1}\) holds also if \(a_1=1\). Largest value of \(\mathsf a(L)/(M\Lambda(L)^2)\) in 4000 random cases: 3.9 (claimed: at most 6).
4. **Lemma A.1.** OK. The mixed derivatives of order 4 in each variable are among the ones that are assumed.
5. **Products of bumps.** \(16B^2\) is right in one variable. In two variables the Leibniz rule gives \(256B^2\) (F3, a constant).
6. **Proposition A.2.** OK. Only \(D\le q\) is used, so all \(h\) are in \([-4q,4q]\).
7. **Proposition A.3.** OK. \(d_L+d_R=1\) on \(I\); the partition of 1 is right in all three cases; the leftover near each end is one point.
8. **Proposition A.4.** OK. All cases were recomputed:
   - *Partition.* One of \(a',b',c'\) is at least \(N/3\), so the denominator is at least 1. For the bumps that are kept, all integer points of the support are in \(\Delta\).
   - *(c1).* The frequencies are \(g_1=h_1+h_2\), \(g_2=h_1+2h_2\) (determinant 1). \(|g_1|<N\), \(|g_2|<2N\le2q\), so Lemma 1.2 applies. For fixed \(g_1\) the inner variable runs through an interval that need not contain 0; Lemma 1.2 allows this.
   - *(c2).* The frequencies are \(h_1+h_2\) and \(h_1\). OK.
   - *(c3), the critical case.* \(F=f(a)+\gamma_ab\) with \(\gamma_a=\sigma a\alpha+\beta+\beta'\) is right. The sum over \(b\) costs \(D_2(1+D_2\|\gamma_a\|)^{-4}\). The \(a\)-supports of all bumps with the same \(D_2\) and \(D_1<D_2\) cover \(1\le a\le D_2\) at most twice, so there is one inhomogeneous count at scale \(D_2\) and the sum over \(D_1\) gives no logarithm. The sum over \(D_2\) is geometric.
   - *Region b.* The reflection \((m,n)\mapsto(A+B-n,A+B-m)\) keeps \(a\), exchanges \(b\) and \(c\), and exchanges \((\sigma,\beta)\) with \((\sigma',\beta')\) up to new \(x,y\) and signs of \(\beta,\beta'\). Since (A.4) is claimed for all \(x,y,\beta,\beta',\sigma,\sigma'\), region b follows from region c.
   - *Region a.* No mixed term. OK.
   - *Summation.* \(\bigl(\sum_D\sqrt D\Lambda(D)\bigr)^2\le CN\Lambda(N)^2\). OK.
9. **Lemma A.5.** OK. The two Abel summations are right; the total variation of \(\phi_1(n)\phi_2(n-1)\) is at most \(2\Phi_1\Phi_2\).
10. **Dependence of the constants.** \(C_A\) is absolute; \(M\) is written explicitly; \(p,q,x,y,\beta,\beta',\eta\) do not enter. No constant hides \(q\).

### 4.2 Part B

11. **(B.1)** OK (Chen's relation; all three terms of the difference).
12. **Lemma B.1.** OK. The induction is on \(\#J\), over all partitions; the left and right products live on proper subsets of \(J\). \(4\cdot3\cdot4=48\). \(C_p\omega_0^{3/p}\le1\), so the partial products are at most 4. The order is \(p\), then \(C_p\), then \(\omega_0\), and none of them depends on \(N\) or \(q\). For \(p=\frac52\): \(\zeta(\frac65)\approx5.59\), \(C_p\approx616\).

### 4.3 Part C

13. **(C.1).** OK. \(\frac\lambda{4\sin\kappa}=\frac s2\sqrt{q\varepsilon}=\frac\delta{2\sqrt q}\), and the signs of the three matrices agree with (2.1) of [D].
14. **Lemma C.1.** OK. \(|c_\sigma|\le\frac{e\delta}{2\sqrt q}\); \(t^{1/10}(1+\log\frac1t)\) is bounded on \((0,1]\); \(\omega(J)\) is additive; the exponents are \(\frac25,\frac45,\frac65\). (A.3) and (A.4) hold for \(J\) in any position, not only for full blocks. To have one constant \(C_3\) for both bounds, take \(C_3\ge1\) and \(C_3^2\) at least the constant of \(|\mathbb X_J|\) (F7, optional). \(\delta_0\) depends only on \(\omega_0\) and \(C_3\), so it is absolute.
15. **(C.3) and Lemma C.2.** OK. \(q\vartheta\equiv\varrho\), \(qm\alpha\equiv qm\varepsilon\) mod 1. The weight \(\phi-1\) has modulus and total variation at most \(2\pi q^2\varepsilon|m-m'|\). For the double sum one needs the variation of \(\phi'\) to be bounded; this is the condition \(|m-m'|\le\frac1\eta\), and it holds inside of a cell.
16. **Lemma C.3.** OK. Recomputed: \(\Theta_m-\Theta_{m-1}\equiv x'+\eta(m-1)\equiv\eta(m-\frac12-c'_K)\); \(c'_K=c_K/q\); at \(m=c'_K\) the exponent of \(G_{(1,0)}\) is \(\frac{pr(r-q)}{2q}-\frac{Kr}q+\frac{r^2\varepsilon}2\); at \(m_\pm\), \(K\) is replaced by \(K\mp h\). **The phase identity (2.6) of [D] is uniform:** it is exact, \(\chi'=-\frac{2\pi rh}q-\frac{2\pi\varrho^2}\eta\) with \(pr\equiv h\) mod \(q\), and it does not depend on \(K,x,y,\tau\). For \(p\) with \(\gcd(p,q)=1\) this uses only (2.3) of [D].
17. **Cells and (C.5).** OK. The set of all resonance points is invariant under the reflections at both ends of a cell (\(c'_{K'}\to c'_{2K-K'\mp1}\), \(+\varrho\leftrightarrow-\varrho\)), so a resonance point outside is never closer than the nearest one inside. The lower bound in (C.5) has no factor \(\rho\) and no \(q\).
18. **Lemma C.4.** OK, exact. \(\gamma(f)(1-e(-fr))=\sum_{r'<r}e(-fr')\); \(\overline{D(f_{j'})}\gamma(qF)=\gamma(f_{j'})\) because \(e(-qf_{j'})=e(-qF)\); \(\sum_j\gamma(F+\frac jq)=q\gamma(qF)\). \(|b_j|^2=\frac1q\) is (2.4) of [D].
19. **Lemma C.5.** OK. \(qF\equiv\dot\Phi_\nu(m)+\sigma\eta'\) with \(\eta'=\eta\frac{q+1}{2q}\in(\frac\eta2,\eta]\). The terms \(|g_\nu|^2\gamma\) cancel between \(\mathbb X_m\) and \(Q_mX_m\); the six remaining terms give \(1-e_{22}(1-\frac i2\mathsf c)-e_{11}(1+\frac i2\mathsf c)=-\frac i2\mathsf c\sigma_3\), so the real parts cancel and \(d_m\) is real. This cancellation is needed for uniformity (without it \(|g_\nu|^2\), which is not 1 inside of a cell for \(q>1\), would make the drift depend on \(p/q\) and \(m\)).
20. **Lemma C.6.** OK.
    - *Step 1.* In a window the amplitudes differ from their values at \(m_\bullet\) by \(C\sqrt M\,T\sqrt\eta\); times \(\delta\) this is \(C_{*,T}\eta\) per block, and there are \(\frac{2T}{\sqrt\eta}+1\) blocks. The non-resonant terms are removed by \(1-S_m\), \(|S_m|\le C_*\sqrt\eta\).
    - *Step 2.* (F2) is an identity. \(\sum_{\mathcal H}|E_m|\le C_*(\frac1T+\sqrt\eta\log\frac1\eta)\). The product \(|Q||Q_mX_m|\) sums to \(\frac{C_*}T\), \(|Q||\mathbb X_m|\) to \(C_*\sqrt\eta\log\frac1\eta\), \(|R_m|\) to \(C_*\sqrt\eta\) (there are at most \(\frac1\eta+1\) blocks). The last one is the place where the third-order bound of Lemma C.1 without \(\log q\) is needed.
    - *Step 3.* The partial sums of the unpaired phases are at most \(\frac1\rho\) (constant frequency) or \(C\eta^{-1/2}\) (difference \(\pm2\eta\), at most 4 integers passed). \(V_m\) decays like \(\frac1{\sqrt\eta\,r(m)}+\sqrt\eta\) in both cases of the far end, \(V_m-V_{m-1}=-U_m\), and \(\sum(|V_m|+|V_{m-1}|)(|d_m|+|U_m|)\le C_*(\frac1T+\sqrt\eta\log\frac1\eta)\). The decay is needed, as the author says.
    - *Step 4.* \(d_m\) depends only on \(m-c'_K\), \(\varrho\), \(s\), \(\eta\). The sums over the intervals \(\mathcal H\) are independent of \(K\) up to \(C_*\sqrt\eta/T\).
21. **Order of the constants.** \(C_*(M,\rho,s_1,s_2)\), then \(T\), then \(C_{*,T}\), then \(\eta_1(T)\). There is no circle, and \(q\) does not enter. The comparison is with the *same* three model matrices \(\mathcal U_\bullet^T\) as for \(q=1\).

### 4.4 Theorem U

22. **Reductions.** OK. \(1-\frac pq\in\mathcal C_{M+1}\) (both cases of the expansion checked, also \(k=1\)). The conditions on \(E\) are symmetric under \(\kappa\to\pi-\kappa\).
23. **Constants.** OK. \(s\in[\frac{A_0}2,\frac{A_1}{2c_0}]\) for all \(q\). In [D] the upper bound for \(s\) was \(A_1/(2\sin\frac{\pi\rho}{2q})\), which grows with \(q\); here the condition \(\sin\kappa\ge c_0\) replaces it. This is the reason for the condition.
24. **Sections 3 to 5 of [D].** I read them again line by line only for \(q\) and \(\varepsilon\). After Lemma 1 (now Lemma C.6) they enter only through the list in 5.1. The constants of Lemmas 3 and 4 and of Section 5 are absolute: Lemma 3 uses \(s\ge2\), \(\frac12\le|F_T|\le2\) and \(|\kappa_1|<1\); Lemma 4 uses the form of \(T_K\), \(|a|,|b|\), \(\operatorname{Im}z=\tau\), the error \(\frac1{100}\) and the order of the cells. Three things are used and are missing in the list. All three are true for every \(q\) and \(\varepsilon\): the convexity of \(\mathcal L(\tau)\) with \(\mathcal L(0)=L(E)\) (2.2 of [D]), \(|a_T|^2-|b_T|^2=1\) (Lemma 2 of [D]), and the bounded change of variables \((\psi(n+1),\psi(n))\leftrightarrow u_n\) (2.3 of [D]) (F4).
25. **Rational \(\alpha\).** The theorem is stated for every real \(\alpha\), and the proof does not use irrationality. OK.

### 4.5 Lemma 5.1 (almost every frequency; is \(M=14\) enough?)

26. **(D.2)** OK. \(\mathsf P(\mathcal B_k^c)\le\frac{4\pi^2}{6\cdot14}\approx0.47<\frac12\), so \(\mathsf P(\mathcal E_k)\ge\frac12\cdot\frac1{4K_0}\).
27. **Infinitely many \(k\).** OK. \(\limsup\mathcal E_k\) has positive measure and \(\mathsf G^{-1}\mathcal E=\mathcal E\) (the only difference between the conditions for \(\alpha\) and \(\mathsf G\alpha\) is \(a_1\le Mk^2\), which holds for large \(k\)). Ergodicity gives full measure. So \(M=14\) is enough for almost every \(\alpha\). The reason is the 0-1 law, not a bound for all convergents: a positive proportion of the \(k\) is good, not all of them.
28. **Order of the choices.** \(M\) is fixed first, then \(\eta_0(M+1,\rho,A_1,c_0)\), then \(K_0\ge1/\eta_0\). No circle.
29. **Positive density.** OK. The bad pairs are counted by \(\sum_{i\le n}\sqrt{a_i}\,\mathbf 1_{a_i>MJ^2}\), which is integrable, with mean at most \(C/J\); \(J\) is chosen after \(K_0\). The lower density of the good \(k\) is at least \(\frac1{32K_0}\), so it depends only on \(\mu\), not on \(\alpha\).

### 4.6 Lemmas 5.2 and 5.3 (density of states)

30. **(D.3)** OK, also the sign: more eigenvalues above \(E\) for increasing \(\varphi\). The sign changes of \(\psi\) are counted correctly by the zeros of the cosine because two consecutive phases of the same number \(\psi(n+1)\) differ by less than \(\pi\).
31. **No hidden winding.** OK. \(|P_J-1|\le C_*\sqrt\eta\) for *all* initial pieces \(J\) (Lemma C.1), so the argument of the first component stays within \(C_*\sqrt\eta\) inside of a block. In a window the total change is at most \(C_*T\).
32. **Between the windows.** OK. The argument changes by \(-\sum d_m+O(C_*)\); \(|(w_m)_1|\ge\frac13|w_m|\) makes the argument well defined. The logarithms \(\log\frac1\eta\) of the single intervals cancel in the sum over the six intervals, because the principal value of \(\cot\) over a period is 0. So \(|N_\lambda-N_0|\le C'\frac\eta q\), with \(C'\) independent of \(q\). It is enough to do this for one \((x,y)\).
33. **Lemma 5.3.** OK after F6. Recount: the two edges give \(c_0+\frac{2\rho}q+\frac{2C'\eta}q\), the \(2q-1\) inner intervals \(2\rho+4C'\eta\); so the total is at most \(4\rho+c_0+6C'\eta\). Lemma 5.2 is used at \(\kappa_1\), and for this one needs \(\sin\kappa_1\ge c_0\), which is true if \(c_0\) is not close to 1. In Corollary V \(c_0=\frac\mu4\le\frac18\).
34. **Size of \(\mathcal X\) when \(q\) grows.** OK. There are \(2q+1\) intervals, but each has \(\kappa\)-length \(\frac{\pi\rho}q\) (half of it at the two ends), so the total length in \(E\) is at most \(4\pi\rho\) for every \(q\).

### 4.7 Corollary V

35. **"For all \(\lambda\in J_k\)".** OK. \(p_k/q_k\) and \(\mathcal X^{(k)}\) do not depend on \(\lambda\in J_k\); \(A=\lambda/\sqrt{q_k\varepsilon_k}\) runs through \([A_\mu,A_\mu/\mu]=[A_\mu,A_1]\), where Theorem U holds with one \(\eta_0\).
36. **Sizes.** \(|\mathcal X^{(k)}|\le\frac{4\pi\mu}{40}+\frac{\mu^2}4\le0.32\mu+0.13\mu<\mu\). Density of states of the complement of \([-2,2]\setminus\mathcal X^{(k)}\): at most \(\frac\mu{10}+\frac\mu4+\frac\mu4=0.6\mu\).
37. **The full measure set** does not depend on \(\mu\): Lemma 5.1 is intersected over \(K_0\in\mathbb N\), and \(\eta_0\) enters only through \(K_0\).
38. **Absolutely continuous spectrum.** OK after F5. For fixed \(\lambda\) the theorem of Ishii and Pastur gives a set of \((x,y)\) of full measure *that depends on \(\lambda\)*. So the statement is "for every \(\lambda\in J_k\) and almost every \((x,y)\)", not "for almost every \((x,y)\) and all \(\lambda\in J_k\)". The end points of the intervals make no problem (use the theorem with \(\frac\rho2,\frac{c_0}2\)).
39. **Logarithmic density.** OK. \(\frac1{2q_{k+1}}<q_k\varepsilon_k<\frac1{q_{k+1}}\), so \(\log\frac1\lambda=\frac12\log q_{k+1}+O(C_\mu)\) on \(J_k\); a point is in at most \(C_\mu\) of the \(J_k\); Lévy's theorem gives \(n\ge c\log\frac1t\); the number of good \(k\le n\) is at least \(c_\mu n\).
40. **Periodicity.** \(\theta_n\) changes by the integer \(\frac{n(n-1)}2\) under \(\alpha\to\alpha+1\). OK.

### 4.8 The points named in the order, in one line each

| Point | Result |
|---|---|
| Fact 1.1, Lemma 1.2 (counting) | right; F1 changes a constant |
| (c3), iterated sums without \(\log q\) | right; one count for all scales \(D_1\); confirmed by global suprema |
| Sewing lemma, order of constants | right; no constant depends on \(N\) or \(q\) |
| Lemma C.4 (exact identity) | right; exact |
| Lemma C.5 | right; \(|g_\nu|^2\) and the real parts cancel |
| Lemma C.6 Step 3; "block cocycle = case \(q=1\) with \(\eta\)" | right up to the stated errors, which are uniform in \(q\) |
| (2.6) of [D] uniform? | yes, exact for every \(q\) |
| Lemma 5.2, Sturm and winding | right |
| \(M=14\) for almost every \(\alpha\) | yes (0-1 law) |
| "for all \(\lambda\in J_k\)" | yes |
| Size of the excluded set for large \(q\) | at most \(4\pi\rho+4c_0^2\) for every \(q\) |
| Absolutely continuous spectrum | right for each \(\lambda\) (F5) |

