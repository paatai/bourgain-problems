*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. Findings F1 to F4 and F6 are carried out in `NOTE.md`; Section 5 of the audited version is Section 4 there.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of P063 v1, "constant slopes in Bourgain's compactness question"

Audited file: the first version of `NOTE.md` in this folder, sha256 `41d9ca88cdec27ed8192a80c57dbc612a39d118a480a4ba0dfe6b7664145d940` (checked, matches).
Date: 30 December 2026. The auditor had no part in writing the file. "OK" below means that I recomputed the step, not only that I read it.

## 0. Verdicts

| Item | Verdict | Reason in one line |
|---|---|---|
| Theorem A | **VALID WITH MINOR FIXES** | Proof of the decay statement is complete. The word "(K)" in its last sentence uses (W3), or three extra lines (F1). |
| Theorem B | **VALID** | Construction, smoothness, (1.3), $`(*)_1`$ and the failure of (K), (D<sub>1</sub>), (D<sub>2</sub>) for every stated $`\tau`$ all check. |
| Lemma 1.1 | **VALID** | |
| Lemma 1.2 | **VALID** | |
| Corollary 1.3 | **VALID** | Follows from Theorem A, Lemma 1.2 and (W0)-(W3). It is conditional on Wang's unrefereed preprint. |
| Corollary 1.4 | **VALID** | Same remark. For P = (K) it needs the "(K)" of Theorem A, see F1. |
| Whole file | **VALID WITH MINOR FIXES** | Six findings, none touches a theorem. |

I looked for an error in every place named in the task and found no gap. The decisive steps (one-level inverse theorem, removal of light parts, one step, end of the induction) were recomputed formula by formula. Two of them were proved again in a different way (Section 5).

## 1. Findings

**F1 (minor; Section 1.1, sentence after (W3), and last sentence of Theorem A).** The text says that (W1)-(W3) are used only for the corollaries and that Theorem A is proved "from scratch". But "In particular $`\tau1_{E_a}`$ has ... (K)" is the implication (D<sub>2</sub>) $`\Rightarrow`$ (K), that is (W3), here for a weight that is only bounded and measurable. Either cite (W3) there (its proof works for bounded weights) or add this proof:

> *(K) for $`\omega=\tau1_{E_a}`$.* Let $`Q'`$ be a compact interval containing $`[0,1]+\alpha(\mathrm{supp}\,\tau)`$ and let $`\kappa>0`$. Choose $`N`$ with $`\|T_\omega(f,g)\|\le\kappa`$ for all $`\|f\|,\|g\|\le1`$ with $`\hat f=0`$ on $`(-N,N)`$. On $`\{f:\hat f=0\text{ off }[-N,N]\}`$ the map $`f\mapsto1_{Q'}f`$ is Hilbert-Schmidt, so there are $`f_1,\dots,f_r\in L^2`$ such that every such $`f`$ with $`\|f\|\le1`$ satisfies $`\|1_{Q'}(f-f_j)\|\le\kappa`$ for some $`j`$. On $`[0,1]`$ the function $`T_\omega(f,g)`$ depends only on $`1_{Q'}f`$, so by (1.1) it is within $`\kappa\|\omega\|`$ of $`T_\omega(f_j,g)`$. Finally $`g\mapsto T_\omega(f_j,g)|_{[0,1]}`$ has the kernel $`\omega(z-x)f_j(x+\alpha(z-x))`$, whose $`L^2(dx\,dz)`$ norm is at most $`\|\omega\|\|f_j\|`$, so it is compact. Hence the set in (K) is totally bounded.

**F2 (cosmetic; 2.4 and proof of Prop. 2.6).** The limit form is defined for $`\|\omega_i\|\le1`$, but Prop. 2.6 uses weights with $`|\omega_i|\le1_E`$, for which only $`\|\omega_i\|\le|E|^{1/2}`$. Replace "$`\|\omega_i\|\le1`$" by "$`\sup_i\|\omega_i\|<\infty`$" and "By (2.2) $`\|V_i\|\le1`$" by "By (2.2) $`\|V_i\|\le|E|^{1/2}`$". Only $`\|V_i\|\le C`$ is used later.

**F3 (cosmetic).** There is no Section 4 (3 is followed by 5) and no (1.2). The letter $`𝒜`$ denotes the set of slopes, the averaging operator in Step 2 of Prop. 2.3 and the sets $`𝒜_F,𝒜_G`$ of atoms. In 2.1 the sets $`E^{(j)}`$ may be empty; say that those are dropped.

**F4 (credit; Section 5, last paragraph).** "the first examples with positive-measure slope sets are due to Wang" is not accurate. Theorem D of this project's own paper (see sheet P063) has $`\alpha=3y`$ on a fat Cantor set, so $`|E_3|>0`$, and (K), (D) fail there. Suggested text: "the first example with a slope set of positive measure, $`a\notin\{0,1\}`$, for which (K) holds, and the first one where (K) fails although every fixed linear projection is Rajchman, are, to our knowledge, due to Wang (Theorem 1.3); a map with $`\alpha=3y`$ on a fat Cantor set, for which (K) fails, is Theorem D of our paper."

**F5 (optional simplification; Lemma 2.10).** The lemma is correct, but its block decomposition is not needed, because Prop. 2.9 has no restriction on the size of a pair. If the supremum is $`\ge4c_1`$ for all $`N`$, take unit vectors with $`\hat F=0`$ on $`(-N_0,N_0)`$ and $`|\Lambda|\ge3c_1`$, truncate $`\hat F,\hat G`$ to $`[-X,X]`$ with $`X`$ large (then $`|\Lambda|\ge2c_1`$) and split $`\hat F`$ at $`0`$. One of the pairs $`([N_0,X],[-X,X])`$, $`([-X,-N_0],[-X,X])`$ has $`\|\Lambda\|_\pi\ge c_1`$. This does not use $`a\ne0`$.

**F6 (precision; Section 5, item 6).** "By Corollary 1.4 nothing else remains for smooth maps" should read "nothing else remains for the qualitative question, given (W1)-(W3)". Rates are not treated, and (W1)-(W3) come from an unrefereed preprint.

## 2. The points of special care

**(a) Induction on scales.** No loss accumulates.
- Type (I) steps lose the factor $`1-|\pi_k|^{-c_0}`$. Since $`|\pi_{k-i}|\ge R_0^{2^i}`$, the product over all steps is at least $`1/2`$, whatever their number (it grows with $`N_0`$).
- This works because Lemma 2.8 gives a power of $`R`$, not only $`1-\delta`$. The bootstrapping inequality $`\delta(Q)\le6R^{-1}+\frac14\delta(c_aQ)`$ is correct. I recomputed the constants $`6\delta_*/c`$, $`13\delta_*/c`$, $`14\delta_*/c`$, and the region claim: if $`|n'|\le c_aQ`$ and one offset exceeds $`Q`$, then all three are at least $`2c_aQ`$.
- Type (II) steps multiply $`\lambda(\pi)\le1`$ by $`1+\delta_0`$. Their number is less than $`j_*`$, which depends only on $`a`$ and $`c`$. ($`\delta_*`$ and $`\delta_0`$ can even be taken independent of $`a`$; $`c_0,R_*,w_1`$ depend on $`a`$.)
- $`b_j`$, $`R_0`$, $`j_*`$ are chosen before $`N_0`$. $`R_*`$ and $`w_1`$ depend on $`E,\alpha,\omega`$ but not on the position of the windows, since Lemma 2.2 and Prop. 2.3 are uniform in the central frequency (it is absorbed into the weight).

**(b) Ultraproduct.**
- Fixed: $`c,w_0,\delta_*,\delta_0,\omega`$. Tending to a limit: $`R_i\to\infty`$, the threshold $`1/i\to0`$ in (II), $`\lambda(\pi_i)`$, $`w(\pi_i)`$.
- Concentration is excluded by the $`L^1`$ bound of Lemma 2.1 ($`a\ne0`$ for $`F`$, $`a\ne1`$ for $`G`$).
- The order is right: first the light part of $`F`$ for arbitrary $`G,H`$ (Prop. 2.6); then, for one atom $`F_p`$, the light part of $`G`$ (almost orthogonality of windows, needs only one atom in $`\xi`$); then the frequency of $`H`$ is determined.
- $`\eta`$ in Prop. 2.3 does not depend on $`\epsilon`$. This is essential, because Lemma 2.4 gives $`\epsilon`$ after $`\eta`$. It is true: $`\epsilon`$ enters only through $`o(1)`$ terms.

**(c) Discrete inequality.** Correct. All six injectivity claims hold exactly for $`a\ne0,1`$. Constants: $`\delta\le10^{-6}`$ gives $`e_1\le2.83\cdot10^{-3}`$, $`k\le0.107`$, $`4k<\frac12`$, and $`2\delta+3k\le2\delta+10.1\,\delta^{1/4}\le16\delta^{1/4}`$. The example for $`a=0`$ is right ($`S\to1`$ with spread $`f`$).

**(d) One-level theorem and $`L^2`$ functions.** Prop. 2.3 is correct (Section 3). It is applied only to $`U^\sharp`$, which is bounded because it comes from the dual function and because $`P_{𝒲}`$ preserves $`L^\infty`$ bounds (Lemma 2.5). It is never applied to an unbounded $`F`$. A second proof that does not use the dual function is in Section 5.1.

**(e) Measurability and density points.** $`E_a`$ is a Borel set. $`E'`$ is contained in the compact set $`\mathrm{supp}\,\tau\cap\{\alpha'=a\}`$, hence covered by finitely many disjoint compact intervals as in (E2). Removing end points keeps every point an accumulation point. (E3) passes to subsets by the $`L^1`$ density argument (2.3). No interval structure of $`E_a`$ is used anywhere. Besides (E1) and (E3), Prop. 2.3 uses only that $`E`$ is bounded and that $`\{1_{E\cap(E-t)}\}`$ is compact in $`L^1`$.

**(f) Theorem B.** See Section 3. The map does not depend on $`\tau`$. (W0) with $`b=1_E|\tau|/\tau`$ reduces every stated $`\tau`$, also complex ones, to $`w=|\tau|1_E\ge0`$.

**(g) Conditions.** With $`b(\lambda,n)=\int\tau1_{E_a}e(\lambda\varphi_a+ny)`$, $`(*)_a`$ is decay in $`|n-(a-1)\lambda|`$ and $`(**)_a`$ is decay in $`|\lambda|`$ uniformly in $`n`$. They are equivalent for $`a\ne1`$. For $`a=1`$, $`(**)_1`$ is strictly stronger (Theorem B, or simply $`\alpha=y+b`$).

## 3. Line-by-line record

**Section 1.** (1.1), the proof of (W0), Lemma 1.1 (i)-(iii), (1.4) and Lemma 1.2: OK. In 1.1 (ii) the half-period shift gives $`O(|\lambda_j|/n_j^2)=O(1/|\lambda_j|)`$. In 1.1 (iii) the density argument works in both directions.

**2.1.** Infinite flatness (2.1), (2.2), Theorem A' $`\Rightarrow`$ Theorem A, reduction to bounded $`\omega`$: OK.

**2.2.** Lemma 2.1: the differences of arguments are $`\alpha(y)-y`$, $`\alpha(y)`$, $`y`$, with derivatives bounded below by (E2). (2.5), (2.6), $`2N_{\pi'}\subset2N_\pi`$, (2.7): OK. Lemma 2.2: kernel bound (2.8) independent of $`|𝒩|`$; the three ranges of $`t`$ each give $`RS^{-m}`$. OK.

**2.3.** Prop. 2.3, all steps OK:
- Step 0: localisation to $`O(\kappa_1^{-2})`$ unit intervals.
- Step 1: three Cauchy-Schwarz steps, (2.9).
- Step 2: freezing costs $`Rl^m\le R^{-1}`$; $`1_{E_t}`$ is replaced by cell means uniformly in $`t`$; the multiplier bound needs $`a\ne1`$; (2.10).
- Step 3: $`D_sF\,\overline{D_sF(\cdot+\sigma)}=D_\sigma F\,\overline{D_\sigma F(\cdot+s)}`$. The window $`J(t)`$ does not depend on $`y`$, so the phase $`e(k_J\sigma)`$ disappears after the $`y`$-integration. $`𝒩(\zeta)\le C\varepsilon_0(\zeta)`$.
- Step 4: order $`L`$, then $`\eta`$, then $`R_*`$.
- The subsection indeed never uses $`a\ne0`$.

**2.4.** $`\Gamma`$ is a totally ordered real vector space; atoms, orthogonality, Lemma 2.4 (diagonal choice of $`x_i`$), Lemma 2.5 (Fejér means, characterisation of $`ℋ_0`$ by translations, nearest point), Prop. 2.6: OK apart from F2.

**2.5, 2.6.** Lemmas 2.7, 2.8 and Prop. 2.9: OK. In Prop. 2.9 the negation of the statement, (2.15), (2.16), the choice of representatives inside $`I_i,J_i`$, the comparison $`\lim w(\pi_i')\le\|P^{2\epsilon}_{ap+q}b\|`$ and the passage to finite sets are correct.

**2.7.** Lemma 2.10, the induction (2.17), the final contradiction and the second assertion: OK.

**3.1.** The order of choices is consistent. Measure count, $`|E^{(k)}\setminus E|\le2^{-k}`$, no isolated points: OK. Flatness: two points of $`E`$ separated at step $`k`$ are at distance at least $`2\rho_k`$ and $`2/r_k\le\frac12\rho_k^k`$. The extension is $`C^\infty`$ (the quadratic estimate $`|\psi_s(y)-\psi_s(y_0)|\le C|y-y_0|^2`$ gives all derivatives). $`𝒜=\{1\}`$ and (1.3): OK.

**3.2.** (3.3) (Gauss sums and $`\sum_s|a_s|\le C\log p`$), (3.4) uniformly in $`m\inℝ`$, telescoping, and the bound $`4\cdot2^{-l}+3\delta_l`$ for the $`l`$-th term, uniform in $`\lambda`$ and $`m`$: OK.

**3.3.** Integrality of $`r_k\varphi_i`$ and $`q_k\varphi_i`$ for $`i<k`$; the cost of the shift by at most $`2/r_k`$ is $`O((K_kq_k/r_k)^{1/2})`$ with $`K_kq_k/r_k\le k/(4^kp_k)`$; exceptional set of measure $`1/k`$; $`N_k\to I_0`$ in $`L^2`$; flat Fourier coefficients of $`c_k(-q_kx)`$; high-frequency localisation of $`F_k`$: OK.

**Section 5.** Items 1-6 are correct up to F4 and F6. The reflection argument in item 5 is right: with $`\tilde\alpha(y)=\varphi(-y)`$ the conditions $`(**)_1`$ and $`(**)_0`$ correspond, and local and global (D<sub>2</sub>) are equivalent.

## 4. Wang's theorems, examples, numerics

**Quotation.** Compared with the PDF and the source of 2612.09441v1. Places and numbers are right: Section 2.1 for (W0), Theorem 1.2 for (W2), Proposition 2.1 for (W3), equation (1.3). (W1) is not a numbered statement. It is the sentence in Section 3.3 "Assume (1.3). We prove sufficiency for any bounded measurable weight on the part of $`U`$ left after removal of all $`E_a`$ with $`a\in𝒜`$", quoted correctly. I also reread the proofs of (W0)-(W3), including Lemmas 3.1 and 3.2, and saw no problem. Corollaries 1.3 and 1.4 follow as written.

**Theorem A on examples.**
- *$`E_a\supset`$ an interval, or $`\alpha=ay+b`$ on a fat Cantor set with flat bumps in the gaps ($`a\ne1`$).* $`\varphi_a`$ is constant on a set $`P`$ of positive measure. Restricting to $`P`$ by (2.3) and taking $`\mu=-a\lambda`$ shows that $`(**)_a`$, hence $`(*)_a`$, fails. The hypothesis of Theorem A is then not satisfied, so it says nothing, and Lemma 1.2 says that (K), (D<sub>1</sub>), (D<sub>2</sub>) fail. This agrees with Proposition 1.3 and Theorem D of the project's paper.
- *Comb.* If $`\varphi_a`$ has an atom (for instance finitely many values), $`(*)_a`$ fails for the same reason. Take $`\varphi`$ from Theorem B but slope $`a\ne1`$, that is $`\alpha=ay+\varphi`$. At $`(\lambda,m)=(q_k,(1-a)q_k)`$ the integral tends to $`\int_{E_a}\tau`$ (weight $`\tau e(ny)`$ if this vanishes), so $`(*)_a`$ fails. For $`a\ne1`$ a single pair of characters already sees the comb; for $`a=1`$ it does not. So Theorems A and B are consistent.
- *$`a`$ close to 0 or 1.* $`C_a`$, $`c_a`$, $`c_0(a)`$ and the overlap constants degenerate, but for fixed $`a`$ all are finite. No uniformity in $`a`$ is claimed or needed, also when $`𝒜`$ accumulates at 0 or 1, because of the countable partition in (W0).
- *Quadratic phases* $`F=e(Au^2)`$, $`G=e(-aAz^2)`$, $`H=e((a-1)Ax^2)`$ with a compensating weight give a large form if $`\varphi`$ is constant. If $`(*)_a`$ holds, $`\varphi_*(|\tau|1_{E_a})`$ has no atoms and the form tends to 0.

**Numerics (illustration, not proof).**

| Test | Outcome |
|---|---|
| Identities in Steps 1-4 of Prop. 2.3 on $`ℤ_{24}`$ | residuals below $`10^{-12}`$ |
| Lemma 2.7, alternating maximisation, 8 slopes from $`-1`$ to $`10`$ | $`\sup S=1`$; if $`\max f^2\le1-\theta`$ the loss is about $`\theta/2`$ |
| Region claim of Lemma 2.8, rational arithmetic, 11 slopes including $`\pm\frac1{100},\frac{99}{100},\frac{101}{100}`$ | 367,624 points, no violation |
| Prop. 2.3 for chirps without heavy windows, slope 2 | supremum 1.00 for $`\varphi=0`$; 0.32-0.37 for $`\varphi`$ random on 64 cells (noise level of the model, random signs: 0.26) |
| Window norms with weight $`e(Qy^2)`$, $`Q=4,8,16`$, slope 2 | $`\varphi=0`$: 0.67, 0.66, 0.65; $`\varphi`$ spread: 0.36, 0.27, 0.24. Same pattern for slopes $`-1,0.5,1.2,0.8,0.2`$ |
| Theorem B, two levels, toy parameters with exact divisibility ($`p=17,1009`$; $`q=8,5440`$) | $`T_w(F_2,G_2)(x)`$ agrees with $`I_0c_2(-q_2x)`$ within 0.07 at 8 random points; the integral at $`\lambda=q_2,m=0`$ equals $`\lvert E\rvert=0.82`$, so $`(**)_1`$ fails; largest value for $`\lvert m\rvert\ge2000`$ over 150 values of $`\lambda`$ is 0.051 (Gauss size 0.032) |

The growth conditions (3.1), (3.2) are only partly met by the toy parameters. The norms are lower bounds from a local optimiser.

## 5. Second derivations of the critical steps

### 5.1 Light parts do not contribute (replaces the proof of Prop. 2.6; no dual function)

After the modulation used in the file let $`F_i\in[-R_i,R_i]`$, $`\|F_i\|\le1`$, $`F=[F_i]`$ light, $`|\omega_i|\le1_E`$, $`\|G_i\|,\|H_i\|\le1`$, $`\Psi`$ as in the file, so $`\Psi F=F`$. For $`K\ge1`$ let $`F_i^K=F_i1_{|F_i|\le K}`$, $`F^K=[F^K_i]`$, $`e(K)=\lim_{𝒰}\int_{|F_i|>K}|F_i|^2`$ and $`e_\infty=\lim_{K\to\infty}e(K)`$. Then $`\|F_i-F_i^K\|_1\le1/K`$.

*Claim:* $`W:=P_{𝒲}F^K`$ satisfies $`\|W\|\le(e(K)-e_\infty)^{1/2}`$. By Lemma 2.5, $`W`$ has a representative bounded by $`K`$. As $`F\perp𝒲`$, for $`K'>K`$
```math
\|W\|^2=\langle W,F^K-F\rangle=-\langle W,F^{K'}-F^K\rangle-\langle W,F-F^{K'}\rangle\le\|W\|\,(e(K)-e(K'))^{1/2}+K/K' .
```
Let $`K'\to\infty`$.

Now $`F=\Psi(F-F^K)+\Psi W+\Psi(F^K-W)`$.
- The first term has $`L^1`$ norm $`\le C/K`$, so it contributes at most $`C/K`$ by Lemma 2.1 (here $`a\ne0`$ is used).
- The second contributes at most $`C(e(K)-e_\infty)^{1/2}`$ by (2.2).
- The third is light, bounded by $`CK`$, with derivative at most $`CKR_i`$. After truncating $`G`$ at height $`M`$ (cost $`C/M`$, Lemma 2.1, $`a\ne1`$), Lemma 2.4 and Prop. 2.3 show that it contributes 0.

So $`|\Lambda(F,G,H)|\le C/K+C(e(K)-e_\infty)^{1/2}\to0`$ as $`K\to\infty`$. $`\square`$

This shows directly why concentration is harmless: the concentrated part has small $`L^1`$ norm, and what truncation adds to $`𝒲`$ is small because $`e(K)`$ converges.

### 5.2 End of the proof without counting steps

For $`N,b>0`$ let $`\ell(N,b)=\sup\{\lambda(\pi):I\cap(-N,N)=\emptyset,\ \|\Lambda\|_\pi\ge b\}`$ ($`\sup\emptyset=0`$), $`\ell(b)=\lim_{N\to\infty}\ell(N,b)`$, $`\ell_0=\sup_{b>0}\ell(b)=\lim_{b\to0}\ell(b)\le1`$. If decay fails, there is $`c>0`$ with $`\ell(c)\ge c`$, so $`\ell_0\ge c`$. Let $`\delta_0=\delta_0(a,c/2)`$ and $`q=(1+\delta_0)^{1/4}`$. Choose, in this order:
- $`b\le c`$ with $`\ell(2b)\ge\ell_0/q`$;
- $`R_\sharp\ge\max(2,R_*(c/2,b))`$ with $`\prod_{i\ge0}(1-R_\sharp^{-c_02^i})\ge\max(\frac12,\frac1q)`$;
- $`b_1=\frac c2w_1(c/2,b)`$ and $`N_1`$ with $`\ell(N,b_1)<q\ell_0`$ for $`N\ge N_1`$.

For $`N\ge N_1`$ take $`\pi_0`$ off $`(-N,N)`$ with $`\|\Lambda\|_{\pi_0}\ge2b`$ and $`\lambda(\pi_0)\ge\ell_0/q^2`$, and apply Prop. 2.9 repeatedly while $`|\pi_k|\ge R_\sharp`$. As long as only (I) has occurred, $`\|\Lambda\|_{\pi_k}\ge b`$ and $`\lambda(\pi_k)\ge\ell_0/q^3\ge c/2`$, so the proposition applies with $`(c/2,b)`$. If (II) held, then $`\lambda(\pi')\ge q^4\ell_0/q^3=q\ell_0`$ and $`\|\Lambda\|_{\pi'}\ge\frac c2w_1=b_1`$, which contradicts $`\ell(N,b_1)<q\ell_0`$. So only (I) occurs. We reach $`|\pi_K|<R_\sharp`$ with
```math
b\le\|\Lambda\|_{\pi_K}\le(2(1+|a|)R_\sharp)^{1/2}\sup_{|\xi|\ge N}\sup_n|B(\xi,n)| .
```
The right side tends to 0 as $`N\to\infty`$ by (E3), while $`b,R_\sharp`$ do not depend on $`N`$. Contradiction. $`\square`$

### 5.3 Step 3 of Prop. 2.3 in other words: where (E3) enters

If $`|\Lambda_{\omega'}(F,G,H)|\ge\kappa`$ and $`R`$ is large, (2.10) gives $`\int\!\!\int_{E_t}\|P_{J(t)}D_{s(y,t)}F\|^2dy\,dt\ge c(\kappa)`$ with windows $`J(t)`$ independent of $`y`$. After one more Cauchy-Schwarz over pairs $`y,y'\in E_t`$ this says that, on average, $`D_\rho F`$ has a heavy window at frequency 0 for $`\rho=s(y',t)-s(y,t)`$. The law of $`\rho`$ has Fourier transform $`\int|\int_{E_t}e(-\zeta s(y,t))dy|^2dt\le C\varepsilon_0(\zeta)`$. So by (E3) only bounded frequencies $`\zeta`$ matter, and those force a heavy window of $`F`$ itself. For $`\varphi`$ constant, $`\rho=0`$, and quadratic phases survive, as they must.

## 6. What remains open, and overclaims

After this result, given (W1)-(W3), the qualitative question for smooth $`\alpha`$ is reduced to the weights $`\tau1_{E_0}`$ and $`\tau1_{E_1}`$.

- **Slope 0.** $`(*)_0\Leftrightarrow(**)_0`$ is necessary for (K), (D<sub>1</sub>), (D<sub>2</sub>), which are equivalent for $`\tau1_{E_0}`$. Whether it is sufficient is open. The two obstacles named in the file are the real ones: $`F`$ and $`H`$ may concentrate together, and near-extremisers of the discrete inequality can have many atoms.
- **Slope 1, decay.** $`(**)_1`$ is necessary. Its sufficiency is equivalent to the slope 0 question by reflection.
- **Slope 1, compactness.** $`(*)_1`$ is necessary and, by Theorem B, not sufficient. No explicit condition is known or proposed. *(Added on 30 December 2026: a necessary and sufficient condition is in `NOTE-SLOPE-1-CRITERION.md`, Theorem A.)* In the reflected slope 0 form, (K) is decay for high frequency of the second input, and any correct condition must exclude combs.
- Rates of decay are not addressed for any slope.

Sentences of the introduction that say more than is proved: only "Theorems A and B are proved here from scratch", because of the word (K) in Theorem A (F1). The answer "yes if $`𝒜\cap\{0,1\}=\emptyset`$, no in general" is correct. Its "yes" part depends on the unrefereed preprint, its "no" part does not. In Section 5 see F4 and F6.

I did not check novelty.

## 7. Files

In the folder `checks/`: the scripts with outputs `check_lemma27`, `check_lemma28_region`, `check_prop23_identities`, `check_prop23_numeric`, `check_thmA`, `run_thmA_parallel` / `check_thmA_parallel.out`, `check_thmB`.
