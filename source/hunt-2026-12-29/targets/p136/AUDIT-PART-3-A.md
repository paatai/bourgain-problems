*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. All findings are carried out in `NOTE-PART-3.md`. sha256 of the original report: 1b39b2ebbf75a043fa6fa5917b9e013c30763a1695dc59c08137123de93b90c9.*

# Audit A of `NOTE-PART-3.md`: Sections 14, 15.1–15.6, 15.11, 16, 17

30 December 2026. Object: the first version of `NOTE-PART-3.md`, 68020 bytes, sha256 `d6c18251a426b93ce8cd5b77414d1a01e9c9fdd086be165f5dd96e7d4d8b5a99` (checked). I read no other report on this text.

## 1. Result

**My part as a whole: VALID WITH MINOR FIXES.** I found no mathematical error and no gap. The fixes are credits in Section 17 (F1 to F3) and two small wordings in Section 14 (F4, F5). No statement, constant or proof has to change.

| Item | Verdict |
|---|---|
| Theorem 7 | VALID (see the note below) |
| Corollary 7.1 | VALID |
| Corollary 7.2 | VALID |
| Section 14: weights, examples, comparison with Theorem 4 | VALID (optional wording F4, F5) |
| 15.2: facts (C1) to (C6) | VALID |
| 15.3: $`F\in𝒫(C_0)`$ | VALID |
| 15.4: parameters, active harmonics, slow system, sizes | VALID |
| 15.5: Lemma 15.1 and (15.14) to (15.22) | VALID |
| 15.6: directions, (D1) to (D4), polygon | VALID |
| 15.11: conclusion | VALID |
| Section 16 | VALID |
| Section 17 | VALID WITH MINOR FIXES (F1, F2, F3) |
| **Part as a whole** | **VALID WITH MINOR FIXES** |

*Note on Theorem 7.* Its proof uses 15.7 to 15.10, which is the part of the other auditor. Because the theorem depends on it, I also re-derived every formula there (Section 5 below) and found no error. The formal verdict on 15.7 to 15.10 is in `AUDIT-PART-3-B.md`.

## 2. Findings

**F1. Section 17, credit to Bourgain and Kaloshin: incomplete. Minor for the mathematics, but it should be fixed before publication.**
The text quotes only the first half of the abstract of J. Funct. Anal. 229 (2005), 1–61 (no long-time stability once the dimension is about $`\log\frac1\varepsilon`$). The second half of the same abstract says that for $`|\varepsilon|>\exp(-d)`$, $`d`$ the number of degrees of freedom, there are "linearly diffusing trajectories" for a class of analytic time-periodic perturbations. A. Bounemoura (arXiv:1006.2296v2, 8 November 2010, Section 1; Int. Math. Res. Not. 2012, 685–716) describes the results in detail: $`\varepsilon_n\sim e^{-n}`$, drift of order one in the time $`\tau_n\sim\varepsilon_n^{-1}`$ (Gevrey example of Part I; Gevrey and analytic, wider class, in Part II) and $`\tau_n\sim\varepsilon_n^{-1-c}`$, every $`c>0`$, for the analytic example of Part I. So in finite dimension it was known that with about $`\log\frac1\varepsilon`$ degrees of freedom the trivial time is optimal, or almost optimal. Bounemoura adds that the motivation came from Hamiltonian PDEs and that the result indicates that "fast diffusion" should prevail in infinite dimension. This is the closest known analogue of Theorem 7, and the text should say so. Two papers of Bourgain with directly related titles, which Correction S-13 of Part 1 names, are missing here.
*Corrected text:* "J. Bourgain and V. Kaloshin (J. Funct. Anal. 229 (2005), 1–61; known to us through its abstract and through Section 1 of A. Bounemoura, arXiv:1006.2296) gave examples of perturbations of size $`\varepsilon`$ of quasi-convex integrable systems without long-time stability as soon as the dimension is as large as $`\log\frac1\varepsilon`$. In these examples the time of drift is even linear in $`\frac1\varepsilon`$, or $`\varepsilon^{-1-c}`$ for every $`c>0`$ in the analytic example of their Part I. So in finite dimension it was known that the trivial time is optimal up to such factors when there are about $`\log\frac1\varepsilon`$ degrees of freedom. Theorem 7 is a statement of this kind for one fixed perturbation of the cubic NLS in the class $`𝒫`$, with about $`\log\frac1\varepsilon`$ excited modes and the trivial time $`\varepsilon^{-4}`$. See also J. Bourgain, *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35, and *Remarks on stability and diffusion in high-dimensional Hamiltonian systems and partial differential equations*, Ergodic Theory Dynam. Systems 24 (2004), 1331–1357, and, for smaller perturbations and polynomial times, Bounemoura, loc. cit."

**F2. Section 17, credit for the geometric picture. Minor.**
Point (i) of "New" (geodesics of a Jacobi metric that follow a network of cheap straight lines and change from one line to the next near lattice points) has classical forerunners. The new part is the way the network is produced: sextic resonances of bounded order, and the tent map computed cell by cell.
*Text to add under "Due to others":* "Metrics that are small along a network of straight lines, and geodesics that change between these lines, go back to Hedlund's example; see V. Bangert, Ergodic Theory Dynam. Systems 10 (1990), 263–286, Section 5, and M. Levi, ibid. 17 (1997), 187–203. For Arnold diffusion by geodesics of the Jacobi metric of a mechanical system see V. Kaloshin, M. Levi, Bull. Amer. Math. Soc. 45 (2008), 409–427, and V. Kaloshin, M. Levi, M. Saprykina, arXiv:1104.0580."

**F3. Section 16, "What is trivial", or Section 17. Minor, for the reader's orientation.**
Without the cubic term the trivial time is reached by a local equation with four modes: B. Grébert, L. Thomann, Ann. Inst. H. Poincaré (C) 29 (2012), 455–477 (arXiv:1111.6827), for $`i u_t+u_{xx}=\pm\nu|u|^4u`$: the four squared amplitudes exchange energy at times of order $`\nu^{-1}`$, which is $`\varepsilon^{-4}`$ for data of size $`\varepsilon`$. Similarly F. Giuliani (arXiv:2009.04228v2, abstract) uses the non-convexity of the resonant Hamiltonian of two classes of PDEs on the circle to get "fast diffusion channels" with a large drift of the actions "in the optimal time". One sentence would show the point of Theorem 7: for $`\lambda\ne0`$ the convexity of the cubic part stops this simple exchange, and the theorem says that uniformly over the data it gains at most the factor $`\Omega^{804}`$.

**F4. Section 14, "Comparison with Theorem 4". Wording only.**
Corollary 4.1 of Part 2 assumes $`\|u(0)\|_1\le\varepsilon`$ in addition to $`\|u(0)\|_s\le K_0\varepsilon`$. For the class used here one applies it with $`K_0\varepsilon`$ instead of $`\varepsilon`$; only constants change. *Corrected text:* "(Corollary 4.1, with $`K_0\varepsilon`$ instead of $`\varepsilon`$)".

**F5. Section 14, sentence after Theorem 7. Wording only.**
$`P`$ is called a "polynomial of degree 6". This is correct in the sense of polynomials on a Banach space, but $`P`$ has infinitely many monomials, and a reader may miss that. *Suggested text:* "a homogeneous function $`P`$ of degree $`6`$, an infinite sum of resonant monomials (formula (15.3))".

**Remarks, no change needed.** (i) The bound $`|k|^2\le10`$ in (C6) holds for all sextics, by hand: a coefficient $`\pm3`$ would give $`3n=\sum m_i`$ and $`3n^2=\sum m_i^2`$ with three indices $`m_i`$, so $`m_i=n`$ and $`k=0`$. Hence each sign contributes at most $`4+1=5`$. (ii) Lemma 15.1 needs $`m\ge1`$, which holds for small $`\varepsilon`$. (iii) With constants of moderate size the inequalities used without comment hold only from $`\log\frac1\varepsilon\approx10^5`$–$`10^6`$ on. So $`\varepsilon_0`$ is extremely small; the text does not claim otherwise.

## 3. What I checked, item by item

### (a) Section 15.2

My own program (`my_check_C.py`, exact rational arithmetic) was written from the text before I opened `configB.py`. It lists all 38584 sextics (up to sign) on the 88 modes.

- (C1), (C2), (C4), (C5) and (C6) hold as stated.
- (C3): $`𝒦_0`$ has 353 elements up to sign and rank 69 over $`ℚ`$. The 15 functions are independent and orthogonal to it.
- `configB.py`, read afterwards, uses the definitions of the text and gives the same results.

*(C3) for every $`j`$.* This is really proved by translation. The null space of $`\tau^j𝒦_0`$ is the translate of the null space of $`𝒦_0`$. The 15-dimensional space is invariant under $`n\mapsto n-44j`$: on the regular and weak modes $`1=\sum_i(𝟏_{r,i}+𝟏_{w,i})`$, so $`n_j=n-44j`$ and $`n_j^2=n^2-88jn+\text{const}`$ stay in the span, and $`𝟏_{odd}`$ is invariant because 44 is even. The constant in $`|Q-u_j|\le C\eta_j`$ is therefore the same for all $`j`$.

### (b) Section 15.3

- *Coefficients of $`P`$.* Different $`k`$ give different monomials. The elements of $`𝒦_0`$ have weak weight at most 2 and are orthogonal to the patterns; $`L^1,L^2,L^3,S^1`$ are not orthogonal to the patterns; $`S^0,S^1`$ contain switch modes; the four tent harmonics have weak weight 4. So all coefficients of $`P`$ are at most $`|\lambda|`$. $`P\in𝒫_3`$, and by (1.1) the infinite sum over all translates converges and is analytic on $`H^1`$.
- *Coefficients of $`F`$.* By (1.2), for $`G\in𝒫_j`$, $`\frac1{k!}|\mathrm{ad}_\chi^kG|\le2^{j-1}(8|\chi|)^k|G|`$, with $`|\chi|\le|\lambda|/2`$. So the coefficients of $`F=(P-R_6)\circ\Phi^{-1}`$ in degree $`2l`$ are at most $`C_0(\lambda)^l`$.
- $`F`$ is real, gauge and translation invariant, and starts at degree 6. Neither $`\varepsilon`$ nor $`m`$ nor $`\omega`$ enters its definition.
- $`H_\lambda+F=(\Lambda+Z_4+P)\circ\Phi^{-1}`$ is an identity, since $`H_\lambda\circ\Phi=\Lambda+Z_4+R_6`$.

### (c) Section 15.4

- *Active harmonics.* I generated all harmonics from the infinite families (15.1), (15.2) and filtered by support, for 13 values of $`m`$ from 1 to 30. The list in 15.4 is complete and correct (for $`m=30`$: 1304 modes, 8769 permanent and 124 tent harmonics), and no harmonic has exactly one mode outside $`E`$. At most 104 active harmonics contain a given mode. No other resonant sextic occurs in $`P`$, so nothing else has to be listed.
- *Invariance.* $`E`$ is a union of full classes of modes. By neutrality a harmonic of $`𝒦`$ that is not supported in $`E`$ contains at least two modes outside $`E`$, so it does not act on $`\{w_\nu=0,\ \nu\notin E\}`$, and this space is invariant.
- *Powers of $`g`$.* The exponent is 0 or 1 for permanent harmonics and exactly 2 for the tents. (15.11) and (15.12) follow; I checked the second derivatives for all exponent patterns ($`\frac12,\frac12`$; $`1,1`$; four times $`\frac12`$).
- *Slow system.* Correct with the sign convention $`u_n=\sqrt{I_n}e^{-i\theta_n}`$ of Part 1. I also compared (15.9) with the complex equations of motion of $`\Lambda+Z_4+P`$ at random points with 40 digits, for $`\lambda=0.7,-1.3,2.1`$: the differences are about $`10^{-29}`$. On the invariant space (15.9) is exact; no term is neglected.
- *Order of the constants.* $`\lambda`$ fixes $`\chi,\Phi,P,F,C_0`$. $`\varepsilon`$ fixes $`\ell,\Omega,\rho,\Lambda_*,g,w,L_1`$, then $`m`$, then $`\omega_f,e`$, then $`E,J^0`$. $`\varepsilon_0`$ depends only on $`K`$ and $`\lambda`$: $`\lambda`$ enters through the factor $`1/|\lambda|`$ in $`T`$ and through $`\Phi`$, and $`K`$ only through $`\Phi`$ in 15.11. I found no circular choice.
- (15.5) to (15.7) and (15.13) are correct; $`\Lambda_*^{300}\le\Omega^{900}\le\varepsilon^{-0.09}`$ is the only place where $`\Omega\le\varepsilon^{-1/10^4}`$ enters.

### (d) Section 15.5, Lemma 15.1

The proof is correct line by line.

- *Windows.* The factor 4 covers $`\pm k`$ and the at most two windows that contain a given $`k`$. The shift $`l_{j+1}-l_j=88q_j+O(\cdot)`$ is right. The losses are $`(m+1)^{1/2}`$ for $`h_j,q_j`$, $`(m+1)^{3/2}`$ for $`l_j`$, and one more $`(m+1)^{1/2}`$ for the norm over all cells.
- *Locks.* $`L^3`$ gives $`c^\zeta_j=\frac12c^\zeta_{j-1}+O(\delta)`$, so the error does not accumulate. $`L^2`$ gives $`c^\alpha_j`$, $`L^1`$ gives $`c^\beta_j`$. $`S^0_m,S^1_m`$ give $`c^\gamma_m=O(\delta)`$, that is $`y_{m+1}=0`$. The case $`j=0`$ is the definition of $`y_0`$.
- (15.15) to (15.17), (15.21) and (15.22) are correct.

*Numerical test with my own matrices, 13 values of $`m`$ up to 30.* The null space of all permanent harmonics on $`ℝ^E`$ is exactly $`𝒩+V_1`$, of dimension $`3m+8`$ (exact null vectors, and the rank modulo $`2^{61}-1`$). The smallest eigenvalue on $`V_2`$ times $`(m+1)^4`$ tends to about 41:

| $`m`$ | 6 | 8 | 12 | 20 | 30 |
|---|---|---|---|---|---|
| smallest eigenvalue on $`V_2`$ | 8.3e-3 | 6.4e-3 | 1.46e-3 | 2.13e-4 | 4.47e-5 |
| times $`(m+1)^4`$ | 20 | 42.0 | 41.6 | 41.4 | 41.3 |

So the numbers agree with the lemma and suggest that the exponent $`-4`$ is the true one. A second proof is in Section 4.

### (e) Section 15.6

- $`0\le\theta_j\le2^{-j}`$, each $`\theta_j`$ is 1-Lipschitz, and $`\theta_j(2^{-m}ℤ)\subset2^{-m}ℤ`$. For $`x\in2^{-m}ℤ`$ we get $`\theta_m\in\{0,2^{-m}\}`$, hence $`\theta_{m+1}=0`$, which is the condition $`y_{m+1}=0`$ in (15.14).
- (15.24) and (D1) to (D4) hold. $`|v_i|^2\le10\cdot\frac43(1+\frac14+1)=30`$, so $`\mu_i\ge\frac1{2\sqrt{30}}>\frac1{11}`$.
- *Lattice points.* $`2^mv_i`$ has integer components, so $`k\cdot\mathsf g_i\in2\piℤ`$ for every integer vector $`k`$, in particular for all active harmonics.
- *Step (D2).* At most $`m+1`$ cells change, each by $`O(2^{-m})`$.
- *Mode 38.* $`\theta_1(\frac12)=\frac12`$, so the last direction has the component $`2\theta_1=1`$.

All this was also tested in exact rational arithmetic, for all $`i`$ with $`m\le10`$ and for 64 values of $`i`$ for each $`m=15,20,30,40`$.

### (f) Section 15.11

- *Truncation.* $`|\mu_iv_{i,\nu}|\le\frac13J^0_\nu`$, and the error $`\varepsilon^{1/4}`$ is much smaller than $`J^0_\nu\ge\Lambda_*^{-101}`$. So $`0.6J^0\le J\le1.4J^0`$: the actions stay positive and the truncated Hamiltonian is the original one near the orbit. The $`𝒩`$-component of $`\vartheta`$ is an integral of a known function.
- *Energy.* The whole orbit lies on $`\mathsf H=\frac18`$. This is compatible with the drift because $`J^0\perpℍ`$ and $`\mu_i|v_i|=\frac12+O((m+1)\varepsilon^2)`$ for every $`i`$.
- *Sign of $`\lambda`$.* $`\mathsf H`$ is even in $`\vartheta`$, so $`(J(-\sigma),-\vartheta(-\sigma))`$ is a solution. For both signs the actions run from the start of $`\gamma_0`$ to the end of $`\gamma_N`$.
- *Change.* $`J_{38}`$ goes from $`1+O(\varepsilon^{1/4})`$ to $`1+\mu_N+O(\varepsilon^{1/4})`$ with $`\mu_N\ge\frac1{11}`$. This gives $`\frac1{12}\varepsilon^2`$ for $`w`$ and $`\frac1{13}\varepsilon^2`$ for $`u`$.
- *Time.* $`(N+1)\cdot C2^m\le C4^m\le4C\varepsilon^{-2}\Lambda_*^{267}`$. Division by $`|\lambda|\varepsilon^2`$ and $`\Lambda_*\le\Omega^3`$ give $`\varepsilon^{-4}\Omega^{804}`$.
- *Weighted norm for all $`t`$.* It uses only the two-sided bound for $`J_\nu`$, which holds along the whole orbit, and $`\nu\le44(m+1)\le88\ell`$. In $`\mathsf C_j`$, $`\omega\le K2^{(j+1)/4}`$ is paid by $`2^{-j/2}`$, and $`\omega\le\Omega/\ell`$ is paid by $`\rho^{1/2}=\Omega^{-1}`$, with $`m+1\le2\ell`$ cells. The number $`2^m`$ enters only the time. No constant is exponential in the number of modes: all losses are powers of $`m+1`$ and are absorbed by $`\Lambda_*\ge\ell^3`$.
- *Return to $`u`$.* By (W1), (W2) the cubic field $`X_\chi`$ is bounded in $`|\cdot|_\omega`$ by $`2|\chi||w|_\omega^3`$, so $`u-w=O(\varepsilon^3)`$.

### (g) Corollaries, comparison, consistency

- *Corollary 7.1.* The three example weights satisfy (W1) to (W3). $`\lceil88\ell\rceil\le89\ell`$, $`88\cdot10^{-6}<10^{-4}`$ and $`804\cdot88=70752<71000`$. The powers of $`\ell`$ and the constants are absorbed as stated.
- *Corollary 7.2.* The scaling $`\varepsilon\to\varepsilon/C`$ and the use of the definition of $`M_c(a)`$ (Correction S-9: for fixed $`F`$, uniformly over the data) are correct. The lower bound needs one normal form step.
- *Claims.* Section 14 and Section 16 claim exactly what is proved. The restrictions (class $`𝒫`$, non-local $`F`$, profile depending on $`\varepsilon`$, uniform statements) are stated. Theorems 1 to 6, Corollaries 4.1 and 6.1, Corrections S-9, S-11 and T-6, and Section 11 of Part 2 are quoted correctly, apart from F4.
- *Consistency with the stability theorems.* For the data constructed here the time in (7.3) is at most about $`\varepsilon^{-4}\Omega/\ell`$ (the cells beyond the mode $`c\ell`$ carry $`w(c\ell)\sim\ell^3\rho`$), and (7.1) excludes a change of size $`\varepsilon^2`$ only up to $`c\,\varepsilon^{-4}\ell^3`$. The constructed time is larger than $`\varepsilon^{-4}\Lambda_*^{263}`$, with $`\Lambda_*=\Omega^2\ell`$, so there is no contradiction. For Sobolev weights $`\Omega/\ell\sim\ell^s`$, in agreement with the exponent $`s-\frac12`$ of Corollary 4.1 for the whole class. Theorem 1 gives more than $`\varepsilon^{-4}`$ only for $`a>\log(6\sqrt5)`$, far outside $`a\le10^{-6}`$. A Nekhoroshev bound of the finite dimensional type $`\exp(c\,\varepsilon^{-b/n})`$ is $`O(1)`$ for $`n\sim\log\frac1\varepsilon`$ degrees of freedom. Results for *most* small data (rational normal forms; for example Yu–Li, arXiv:2512.16299v3, Theorem 1) exclude a set of data of small measure, so they are not in conflict either; Section 16 says correctly that its statements are "without exclusion of resonant data".

### (h) Section 17

- *Fairness.* The credits are fair in tone but incomplete (F1, F2, F3). The descriptions of Berti–Biasco–Bolle (abstract of arXiv:math/0205307 read: a priori unstable systems, time $`\frac1\mu\log\frac1\mu`$, optimal) and of Yu–Li (arXiv:2610.29307v1, abstract, introduction and Section 11 read) are accurate. The bibliographic data of Bessi's paper are correct.
- *Is a statement of this kind known?* In finite dimension, yes (F1). For Hamiltonian PDEs on the circle whose frequencies are constructed together with the nonlinearity, Yu–Li. For the cubic NLS plus a perturbation in $`𝒫`$, with one $`F`$ for all $`\varepsilon`$ and all weights, I found no such statement. Searches: arXiv, Crossref, zbMATH Open, general web. J. Bernier and N. Camps (arXiv:2402.04122v2, Section 1) and N. Camps (JEDP, doi:10.5802/jedp.684, after Theorem 6) remark that the examples of Bourgain and Kaloshin suggest that stability for all data should fail in infinite dimension (Part 1 credits this remark in its Section 6); Theorem 7 is a precise result in this direction. F. Giuliani and M. Guardia (arXiv:2204.10602v1, abstract) construct Arnold diffusion for infinite lattices of pendula; the unperturbed system and the mechanism are different.
- *Growth of Sobolev norms.* Colliander–Keel–Staffilani–Takaoka–Tao and the later work of Guardia and others concern the two-dimensional equation and another mechanism. I checked only bibliographic data there. A citation is possible but not needed for fairness.
- *Bambusi and others.* The stability results of Bambusi and Pöschel are credited in Section 6 of Part 1 and Section 12 of Part 2, to which Section 17 refers. Nothing is missing there for Theorem 7.

### General questions

- *Constants.* None is used before it is chosen, and none depends on something it must not depend on (see (c)).
- *Hidden assumptions.* I found none. The only smallness assumptions are $`\varepsilon\le\varepsilon_0(K,\lambda)`$ and $`\Omega(\varepsilon)\le\varepsilon^{-1/10^4}`$, and both are stated. No genericity is used.
- *Sentences stronger than the proof.* None in Sections 14 to 16. In Section 17 the credits are too short, but no claim of novelty is false as far as I could check.
- *Quoted results.* My part uses (1.1), (1.2), the construction of $`\Phi`$ (Correction T-6) and the argument after (4.4) of Part 1, and the slow variables (10.8) of Part 2. Their hypotheses are satisfied at the places of use.

## 4. Second derivation of Lemma 15.1 (the most critical step of my part)

This is a dual, constructive proof. It uses only (C2), (C3), (C4) and gives the same exponent.

*Claim.* Every $`u\in V_2`$ can be written as $`u=\sum_{k\in𝒦_{per}}c_kk`$ with $`|c|\le C(m+1)^2|u|`$.

The claim implies the lemma: $`|u|^2=\sum c_k(k\cdot u)\le|c|\big(\sum(k\cdot u)^2\big)^{1/2}`$.

*Step 1, switch modes.* $`u\perp𝟏_{s,m}`$, so $`u-u_{33}S^0_m`$ (index in $`\mathsf C_m`$) vanishes on both switch modes. The products with the patterns do not change.

*Step 2, patterns.* Let $`A_j,B_j,G_j,Z_j`$ be the products of the current vector with $`\alpha_j,\beta_j,\gamma_j,\zeta_j`$. Subtract in this order:

1. $`\sum_{j=0}^mB_jL^1_j`$. Then all $`B_j=0`$.
2. $`\sum_{j=1}^mA_jL^2_j`$. Then $`A_j=0`$ for $`j\ge1`$.
3. $`\sum_{j=1}^mt_jL^3_j`$ with $`t_{m+1}=0`$, $`t_j=\frac12(t_{j+1}-Z_j)`$. Then $`Z_j=0`$ for $`j\ge1`$, and $`|t|\le|Z|`$.
4. $`-G_m(S^1_m-S^0_m)`$. Then $`G_m=0`$, and the switch modes stay empty.

All coefficients are bounded in $`\ell^2`$ by $`C|u|`$. The rest is still in $`V_2`$, because $`𝒦_{per}\subset V_2`$. Orthogonality to all $`v(z,y)`$ now reads
```math
(y_1-y_0)A_0+\sum_{j< m}y_{j+1}G_j+zZ_0=0\quad\text{for all }(z,y),
```
so $`A_0=G_j=Z_0=0`$. Call the rest $`u'`$. It is orthogonal to all patterns and to $`𝒩`$, and it vanishes on the switch modes.

*Step 3, moments.* By (C2) there are vectors $`f_{odd},f_1,f_2`$ on the regular and weak modes of one cell that are dual to $`𝟏_{odd},n_j,n_j^2`$ and orthogonal to $`𝟏_r,𝟏_w`$ and the four patterns. Let $`o_j,p_j,r_j`$ be the sums of $`u'𝟏_{odd},\,u'n_j,\,u'n_j^2`$ over $`\mathsf C_0\cup\dots\cup\mathsf C_j`$. Since $`\sum u'=0`$ on every cell,
```math
p_j=p_{j-1}+\sum_{\mathsf C_j}u'n_j,\qquad r_j=r_{j-1}-88p_{j-1}+\sum_{\mathsf C_j}u'n_j^2,\qquad o_m=p_m=r_m=0,
```
and $`|o_j|,|p_j|\le C(m+1)^{1/2}|u|`$, $`|r_j|\le C(m+1)^{3/2}|u|`$. For $`0\le j<m`$ let
```math
W_j=\begin{cases}o_jf_{odd}+p_jf_1+r_jf_2&\text{on }\mathsf C_j,\\-o_jf_{odd}-p_jf_1+(88p_j-r_j)f_2&\text{on }\mathsf C_{j+1}.\end{cases}
```
With $`n_j=n_{j+1}+44`$ one checks that $`W_j`$ is orthogonal to the 15 functions of the window $`j`$, and that $`u'-\sum_jW_j`$ is orthogonal, cell by cell, to the nine functions of (C2).

*Step 4.* By (C3) each $`W_j`$ and each cell part of $`u'-\sum W_j`$ is a combination of elements of one $`\tau^i𝒦_0`$ with coefficients bounded by $`C`$ times its norm. So $`|c|^2\le C(m+1)\cdot(m+1)^3|u|^2`$. $`\square`$

*Test* (`second_derivation_lemma151.py`, $`m\le20`$, random $`u`$ and the lowest eigenvector): reconstruction error at most $`4\cdot10^{-13}`$, and $`|c|/((m+1)^2|u|)\le0.26`$ for $`m\ge8`$.

## 5. Sections 15.7 to 15.10 (not my part; read because Theorem 7 depends on them)

I re-derived (15.26) to (15.40), Lemmas 15.2 to 15.6 and Steps 1 and 2, and found no error. The points I tested hardest:

- *Lemma 15.3(a):* the numbers close ($`0.0249-0.0051\ge0.019`$; $`0.603\le0.61`$; $`0.397\ge0.39`$; $`0.05q-(0.002+0.032q)(q-1)\ge0.01q`$ on $`[1,2]`$).
- *Lemma 15.4:* (15.38) covers all speeds $`b'`$. The passage from $`y_{m+1}=0`$ to $`y_0`$ costs a factor $`m+1`$, which is paid by $`\Lambda_*^{-1/2}`$.
- *Step 1:* a whole block of bad corners is replaced. The terms that grow with the block length $`n`$ are $`2(n-1)\Lambda_*^{-27}`$ against at most about $`10\,n\Lambda_*^{-30}`$.
- *Step 2:* the metric is not reversible, but only curves with a fixed orientation are compared. Local minimality at the junction points follows from Step 1, because the comparison point stays in the section $`\{z=z(\mathsf g_i)\}`$ and in $`\mathsf g_i+𝒢`$.

## 6. Attempts to break the statements

- *Orbits, not a proof.* I computed critical points of the discrete action with my own matrices, starting from the polygon (15.25).
  - In $`V_1`$ (infinitely strong locks), $`m=1,\dots,6`$, up to 33 edges and 144329 time steps, the orbit follows every edge. The momentum at mode 38 goes from 0.0000 to 0.114192 for $`m=6`$; the prediction $`\mu_N`$ is 0.114213.
  - With all active harmonics of 15.4 on $`ℍ`$ (dimensions 78, 118, 158 for $`m=1,2,3`$) the result is the same: for $`m=3`$ it goes from 0.0005 to 0.1126, predicted 0 to 0.1145.
  - In all these runs the second variation is positive definite.
  - In these runs $`m`$ is small, so $`w`$ is at most about ten times $`|\hat n_i-\hat n_{i-1}|^2`$, and the orbits pass the lattice points at a distance of one to six times $`w^{-1/2}`$. The text needs $`|y|_\infty<\frac1{10}`$ there. So I also computed single corners in $`V_1`$ for larger $`m`$, two for each $`m`$, with $`w=10^{-2}`$ and arcs up to length 40000. As the arcs get longer, the distance $`r=|y|_\infty`$ in the section $`z=z(\mathsf g_i)`$ settles at 0.57, 0.34, 0.16, 0.093, 0.046 for $`m=6,8,10,12,14`$ (the larger of the two values). This is 0.65 to 0.78 times $`(|\hat n_i-\hat n_{i-1}|/w^{1/2})^{1/2}`$. So in these numbers $`r`$ becomes small when $`2^{-m}\ll w^{1/2}`$, in agreement with Lemma 15.4 and Step 1 of 15.10; (15.5) gives $`2^{-m}\le w^{1/2}\Lambda_*^{-32}`$.
- *Where the mechanism fails.* If the tents are too weak compared with the squared change of direction, the orbit takes a straight short cut. If they are not weak compared with the locks times the gap of Lemma 15.1, the second variation at the polygon is not positive. The parameters (15.5), (15.6) avoid both cases ($`2^mw^{1/2}\ge\Lambda_*^{32}`$ and $`\lambda_*=w\Lambda_*^{98}`$).
- *Parameter inequalities.* All inequalities among powers of $`\Lambda_*,\varepsilon,m`$ in my part, and (15.41), the time bound and the weighted sum, were tested with 60 digits for $`\Omega=\ell^2,\ell^4,\varepsilon^{-1/10^4}`$, $`\ell`$ up to $`10^{20}`$, and constants $`C`$ up to $`10^4`$.
- *Author's scripts.* `configB.py` and `illustration_network.py` run and are described correctly in the text.

## 7. Limits of this audit

- The full texts of Bourgain–Kaloshin (2005), Bourgain (2000) and Bourgain (2004) were not accessible to me. I used the abstract of the first (ISTA repository, record 8516), Bounemoura's description, and the zbMATH entries of the other two (Zbl 0964.35143, Zbl 1087.37056). Levi (1997) is known to me only through its abstract, and Hedlund's paper only through Bangert.
- Parts 1 and 2 were not audited. I only checked that they are quoted correctly and used with the right hypotheses.
- The numerical results in Section 6 are illustrations and are not used in any verdict.

## 8. Programs

In `checks/part-3-audit-a`:

| Program | Purpose |
|---|---|
| `my_check_C.py` | (C1) to (C6), exact |
| `my_check_lemma151.py` | active harmonics, exact null space, spectral gap for $`m\le30`$ |
| `my_check_156.py` | 15.6 in exact rational arithmetic |
| `my_check_slow_system.py` | (15.9) against the complex equations of motion |
| `my_check_parameters.py` | inequalities between the parameters |
| `second_derivation_lemma151.py` | test of Section 4 |
| `my_orbit_test_V1.py`, `my_orbit_test.py` | orbits of the reduced system |
| `my_corner_test.py`, `my_corner_test_long.py` | single corners for larger $`m`$ |
