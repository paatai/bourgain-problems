*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The findings F1 to F7 are carried out in `NOTE-SLOPE-0.md`. sha256 of the original report: b4045c6b12c235e827a714770a43590a2eb7575227079718840f96e0e499e36e; only names of files are changed here, and one dated remark is added in Section 7.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Referee report on "P063, slope 0: on the set where α' = 0 the condition (∗)₀ is sufficient"

**Object.** the first version of `NOTE-SLOPE-0.md`, 65033 bytes, sha256 `ecefcdae22090b1ac28a59664caff11499408130493173a870b1cea3a7afffbe` (checked). Line numbers refer to this file.

**Also read.** "v1" is the first version of `NOTE.md` (sha256 `41d9ca88cdec27ed8192a80c57dbc612a39d118a480a4ba0dfe6b7664145d940`), read completely; I did not referee its Theorem A again. "Wang" is Z. Wang, *Compactness of bilinear averages along smooth curves*, Hexagon 2612.09441v1 (27 December 2026, unrefereed), read in the source file.

**Date.** 30 December 2026.

## 1. Verdict

**The whole text: VALID WITH MINOR FIXES.**

I went through the text line by line three times and re-derived every statement. I found no gap and no mathematical error.

* Theorem C' (one set $`E`$ with (E1)–(E3)) is proved. Its proof is self-contained.
* Theorem C and Corollary C.1 are proved. Theorem C needs one lemma of v1, $`(*)_0\Rightarrow(**)_0`$. I re-derived it.
* Corollary C.2 is proved from the results it quotes: v1, Corollary 1.4, hence v1, Theorem A, and Wang's unrefereed preprint.

Two corrections are needed: one sentence in the header is false (F1), and the proof of Lemma 3.5 needs a one-line remark (F2). The other findings are cosmetic or concern the scope of a sentence. None of them affects a result.

## 2. Verdict for each statement

| Statement | Lines | Verdict | Remark |
|---|---|---|---|
| Header, "self-contained" | 3–4 | VALID WITH MINOR FIXES | F1 |
| Theorem C | 22–24 | VALID | uses v1, Lemma 1.1(ii); see F1 |
| Corollary C.1 | 26–29 | VALID | |
| Corollary C.2 | 31–34 | VALID | relative to v1, Corollary 1.4 and Wang |
| (1.4): (E3) for all densities | 40–43 | VALID | |
| Reduction to one set, (E1)–(E3) | 45–51 | VALID | |
| Theorem C' | 55–56 | VALID | |
| Theorem C' implies Theorem C (high frequencies in $`f`$, in $`g`$, and (K)) | 58–71 | VALID | |
| (1.5), notation, plan | 73–87 | VALID | wording F5 |
| Ultrapower, (2.1), windows, (2.2), (2.3) | 91–117 | VALID | |
| Lemma 2.1 | 119–124 | VALID | |
| Lemma 2.2 | 126–133 | VALID | |
| Lemma 2.3 | 141–157 | VALID | |
| (3.1), (3.2), (3.3) | 161–168 | VALID | |
| Lemma 3.1 | 170–176 | VALID | |
| Lemma 3.2 | 178–182 | VALID | |
| Lemma 3.3 (Rule 1) | 188–197 | VALID | |
| Lemma 3.4 (Rule 2) | 199–226 | VALID | cosmetic F3 |
| Lemma 3.5 (Rule 3) | 228–237 | VALID WITH MINOR FIXES | F2 |
| Lemma 4.1 | 245–251 | VALID | |
| Lemma 4.2 | 254–263 | VALID | |
| Lemma 4.3 (dichotomy) | 265–271 | VALID | |
| Lemma 4.4 (decreasing scales) | 273–283 | VALID | |
| Lemma 4.5, (P1)–(P4) | 287–305 | VALID | |
| Lemma 5.1 | 323–336 | VALID | |
| Measures $`\alpha_u,\beta_u,\gamma_u`$, (5.1) | 338–347 | VALID | |
| Proposition 5.2 | 356–382 | VALID | clarification F4 |
| Fibres, (5.4) | 384–387 | VALID | |
| Lemma 6.1 | 391–411 | VALID | |
| Measurable selection of atoms | 413–416 | VALID | |
| Corollary 6.2 | 418–423 | VALID | |
| Lemma 7.2 | 434–445 | VALID | |
| Proposition 7.1 | 427–496 | VALID | |
| End of the proof of Theorem C' | 500–505 | VALID | |
| Section 9 | 507–516 | VALID WITH MINOR FIXES | F1, F6, F7 |

## 3. Findings

**F1. The header says that v1 is not used for Theorem C. This is false.**
*Place:* lines 3–4 ("v1 is used only for the necessity statements and for the corollaries in 1.2, not for the proof of Theorem C"), and the last sentence of Section 9.
*What is wrong:* line 40 uses v1, Lemma 1.1(ii), $`(*)_0\Rightarrow(**)_0`$, to get (E3) from the hypothesis $`(*)_0`$ of Theorem C. This implication is not a necessity statement. Only Theorem C' is independent of v1. The last sentence of Section 9 also omits that v1, Corollary 1.4 depends on v1, Theorem A.
*Seriousness:* wording only. The lemma is true and its proof is short.
*Corrected text for the header:* "Theorem C' is proved here without v1. The step from $`(*)_0`$ to (E3) in the proof of Theorem C uses v1, Lemma 1.1(ii). The corollaries in 1.2 use v1, Lemma 1.2 and, for C.2, v1, Corollary 1.4, which depends on v1, Theorem A and on Wang's paper."
*Or insert this proof in 1.3, which makes Theorem C self-contained:* Let $`w=\tau1_{E_0}`$ and $`b(\lambda,\mu)=\int w(y)e(\lambda\alpha(y)+\mu y)dy`$. The integral in $`(*)_0`$ is $`b(\lambda,m-\lambda)`$, so $`(*)_0`$ says that $`b(\lambda,\mu)\to0`$ as $`|\lambda+\mu|\to\infty`$. Suppose that $`|b(\lambda_j,\mu_j)|\ge\kappa>0`$ with $`|\lambda_j|\to\infty`$. Then $`\lambda_j+\mu_j`$ is bounded, so $`|\mu_j|/|\lambda_j|\to1`$. Put $`h_j=1/(2\mu_j)`$. Since $`e(\mu_j(y+h_j))=-e(\mu_jy)`$,
```math
2|b(\lambda_j,\mu_j)|\le\|w-w(\cdot+h_j)\|_1+2\pi|\lambda_j|\int|w(y)|\,|\alpha(y)-\alpha(y-h_j)|\,dy .
```
As $`\alpha'=0`$ where $`w\ne0`$ and $`\alpha\in C^2`$, the last term is $`O(|\lambda_j|h_j^2)\to0`$. This is a contradiction.

**F2. Lemma 3.2 is applied with a slightly different length.**
*Place:* lines 233–234 (Rule 3).
*What is wrong:* $`k_n`$ is supported in an interval of length $`\le\frac54l`$, but the partition consists of intervals of length $`1/l`$. Lemma 3.2 is stated for equal parameters.
*Seriousness:* trivial; only the absolute constant changes.
*Corrected text:* add "(Lemma 3.2 holds, with another absolute constant and the same proof, if $`k`$ is supported in an interval of length $`\frac54l`$ and the intervals $`J`$ have length $`1/l`$)".

**F3. Rule 2 uses $`M\ge1`$ without saying so.**
*Place:* lines 225–226. The two parts of (3.6) give $`C(M^4\varepsilon(L)^2+M^2Le^2)`$. This is $`\le CM^4(\varepsilon(L)^2+Le^2)`$ if $`M\ge1`$.
*Seriousness:* cosmetic. *Corrected text:* write "let $`|F|,|G|\le M`$ with $`M\ge1`$" in line 202.

**F4. Why $`\lambda`$ is well defined on $`𝒱`$ deserves one more sentence.**
*Place:* lines 375–376. The argument is there, but only implicitly.
*Seriousness:* cosmetic.
*Corrected text:* add "If $`\sum_k\theta_k1_{\sigma_k}=0`$ on $`X`$, write the sum at a common high level $`N`$. For $`\sigma'\in𝒯_N`$ with $`1_{\sigma'}\ne0`$ the sum of the corresponding $`\theta_k`$ vanishes on $`ℝ\times E`$. If $`1_{\sigma'}=0`$, then $`\lambda(\theta,\sigma')=0`$ by (5.2). So $`\sum_k\lambda(\theta_k,\sigma_k)=0`$ by (5.3)."

**F5. "Compact-like group $`𝒦`$".**
*Place:* line 84. $`𝒦`$ is a Polish group. In general it is neither compact nor locally compact, and nothing in the proof needs that.
*Seriousness:* wording. *Corrected text:* "the Polish group $`𝒦`$".

**F6. Reference to a file that is not in the package.**
*Place:* line 510, "The slope $`1`$ is treated in `NOTE-SLOPE-1.md`". I could not check that file. The present text proves nothing about slope 1. What follows from Theorem C' for slope 1 is stated and checked under (h) below. In particular the condition that comes out is $`(**)_1`$, not $`(*)_1`$.
*Seriousness:* scope.

**F7. "The complete answer to the question of the sheet".**
*Place:* lines 509–510. The sentence is correct only under the condition that v1, Theorem A and Wang's unrefereed results hold.
*Seriousness:* scope. *Corrected text:* add "conditionally on Wang's preprint" in the same sentence.

**F8. Notation.**
$`𝒜`$ denotes the set of slopes (line 15), an averaging operator (line 209) and sets of the ultrafilter (line 249). $`M'`$ has different meanings in 5.2 and in (5.2). $`\lambda`$ is a frequency and a measure. *Seriousness:* cosmetic; I found no place where this leads to an error.

## 4. What I checked, in the order of the questions (a)–(h)

### (a) Section 2: the ultrapower

* All objects ($`e_F(R)`$, $`ℋ_p`$, $`F_p`$, $`|F|\le M`$) are independent of the chosen representatives. $`\Gamma_R`$ is torsion-free because $`𝔬_R`$ is convex. Windows of different classes are disjoint for all real $`K,K'`$, so the spaces $`ℋ_p`$ are orthogonal.
* Lemma 2.1: the diagonal choice $`B_i\le\min(i,1/e_i)`$ is correct, also if $`e_i=0`$.
* Lemma 2.2(a): $`\|w\|_\infty\le(2KR)^{1/2}`$ and $`\|1_I(\cdot+h/R)-1_I\|\le(2|h|/R)^{1/2}`$ give the term $`(4K|h|)^{1/2}`$. For $`|\zeta|\ge R/h_0`$ the mean of $`|e(\zeta h/R)-1|^2`$ over $`(0,h_0)`$ is $`\ge2-1/\pi`$. So a sharp cut-off to an arbitrary interval keeps each $`ℋ_p`$. The adjoints are of the same kind, so the operators commute with the projections $`F\mapsto F_p`$. This is what (P2) and (P3) need later.
* Lemma 2.3: the kernel in (i) has $`L^1`$ norm $`\le3`$ and Fourier transform $`1`$ on $`[-1,1]`$ and $`0`$ off $`[-2,2]`$. In (iii) $`\theta_M`$ is a contraction, $`\theta_M(V)`$ is a norm limit of $`Vq_m(|V|^2)\in𝒮_0`$, and the nearest point of $`𝒮`$ is unique. In (iv) the space $`𝒮_0`$ is closed under $`U\overline VW`$, because frequencies add.

### (b) Section 3: the three rules

* **Rule 1.** With cells of length $`l=A/R`$ the freezing error is at most $`2\pi KRM\,C_2l^2=2\pi C_2KMA^2/R`$. This is infinitesimal, because $`R`$ is infinite and $`K,M,A`$ are real. The final constant does not depend on $`A`$, since $`\sum_n\sum_J\sup_J|m_n|^2\le C_0l|E|`$ and $`\#𝒩\le C/l`$.
* **Lemma 3.2.** The constant $`2+4\pi^2`$ and the scaling in $`l`$ are correct.
* **Rule 2.**
  * With $`v=x+y`$ one has $`x+\varphi(y)=v-\psi(y)`$ and $`x+\varphi(y+t)=v-\psi(y)+s(y,t)`$.
  * Replacing $`S_t`$ by its mean over $`[0,l]`$ costs $`O(M^2KRl)=O(M^2K/B)\approx0`$.
  * $`\sin^2x/x^2\le2/(1+x^2)`$, and $`\hat\kappa(\zeta)=2/(1+\pi^2l^2\zeta^2)`$ belongs to $`\kappa(\sigma)=\frac2le^{-2|\sigma|/l}`$, with $`\int\kappa=2`$.
  * The interchange of $`s`$ and $`\sigma`$ is the identity $`D_sF(u)\overline{D_sF(u+\sigma)}=D_\sigma F(u)\overline{D_\sigma F(u+s)}`$. Integration over $`(y,t)`$ then gives exactly $`|\int_Ee(\zeta\varphi)|^2`$.
  * For $`|\zeta|\ge L`$, (E3) is used with $`\mu=0`$ and $`b=1_E`$. For $`|\zeta|\le L`$, lightness of $`F`$ at $`BR`$ is used through $`\int_J|g_\zeta|\le\|P_{J+\zeta}F\|\,\|P_JF\|\le e^2`$.
  * The order of limits is correct: $`e\approx0`$ for fixed real $`L`$, then $`L\to\infty`$.
* **Rule 3.** Only frequencies of $`F`$ in an interval of length $`(2K+1)R`$ pair with $`h(\cdot-\varphi(y_n))A_nP_JG`$. The double sum is bounded by an absolute multiple of $`\|G\|`$, see F2.
* **Finite and infinitesimal $`R`$.** The rules are stated only for infinite $`R`$, and they are used only there. $`R=1`$ occurs only in Lemmas 3.1, 4.1 and 4.2. In Lemma 4.4(a) the new scale is $`\ge R^{1/2}`$, hence infinite. In 4.4(b) $`r_n`$ is infinite, because $`F`$ is light at every real $`K`$. So finite and infinitesimal scales are correctly excluded.

### (c) Section 4: the extremal triple

* Lemma 4.1: the reduction to light $`F`$ at $`R=1`$ uses $`\hat F_i=0`$ on $`(-N_i,N_i)`$ and Lemma 3.1. The diagonal argument works because $`𝒜_n\subset[n,\infty)`$.
* Lemma 4.2: $`\overline G=Q/m_*`$ gives $`|G|\le(4/3)^{1/2}/m_*`$. For $`H`$ and $`F`$ the truncation at height $`K`$ and (3.3) give limits of bounded elements; first $`K\to\infty`$, then $`L\to\infty`$. That $`F`$ and $`H`$ lie only in $`ℬ`$ is enough, since the rules ask for no more.
* Lemma 4.3: of the eight terms two vanish by Rule 1, two by Rule 2, one by Rule 3 and one by (2.2). $`F_{at}`$ and $`F_{li}`$ are again admissible, that is, light at $`R=1`$. The inequality $`1\le abc+a'b'c'`$ forces all norms to be $`0`$ or $`1`$.
* Lemma 4.4: (a) uses Rule 1 in its strong form ($`\inf_A e_G(R/A)=0`$). (b) uses the continuity of $`\rho\mapsto\sup_{|J|=\rho}\|P_JF_i\|^2`$. In (c) $`KR_n\le r_n`$ for every real $`K`$, so $`\|F_p\|^2\le1/(n+1)`$.
* Lemma 4.5, in particular (P3): $`P_\infty-P_*`$ is an orthogonal projection that fixes $`F`$, since $`P_\infty F=F`$ and $`P_*F=0`$. So $`F''`$ is bounded, close to $`F`$ and orthogonal to $`𝒮`$. For a chain $`\omega`$ the limit $`V`$ of $`F''_{\omega_n}`$ is a bounded element of $`ℋ_\omega`$, so $`V\in𝒮`$ and $`\|V\|^2=\langle F'',V\rangle=0`$. The cut-offs and translations commute with $`F\mapsto F_p`$. So (P2) and (P3) survive both modifications.

### (d) Section 5: measures on chains

* $`𝒦`$ is a closed subgroup of a countable product of countable discrete groups, and the cells $`[p]`$ are a countable basis. The measures $`\alpha_u`$ exist by Kolmogorov's theorem for almost every $`u`$. They depend measurably on $`u`$, because the cells form a $`\pi`$-system. (5.1) follows from (P3) by dominated convergence.
* Lemma 5.1: (a) and (b) need no hypothesis on oscillation. (c) needs (E3) with $`\mu=0`$. This is right: the pair $`x+\varphi(y)`$, $`x`$ decorrelates only if the image of $`1_E\,dy`$ under $`\varphi`$ has a Fourier transform that tends to $`0`$.
* Proposition 5.2: (5.2) follows from Cauchy–Schwarz with $`r`$, $`p`$ or $`j`$ fixed. The cross terms vanish, because $`F_p\overline{F_{p'}}\inℋ_{p-p'}`$ has weak limit $`0`$ for $`p\ne p'`$. $`𝒱`$ is dense in $`L^2(|\lambda|+m_\kappa)`$, so the inequality extends to bounded Borel functions and gives absolute continuity.
* **Is $`\lambda`$ carried by $`p+j+r=0`$?** Yes, by construction, and rightly so. The terms $`\lambda(\theta;F_p,G_j,H_r)`$ with $`p+j+r\ne0`$ vanish: approximate $`\theta`$ by sums of $`\theta_1(x)e(\mu y)`$ and use Lemma 2.2(c) and (2.2). Hence $`\lambda(X)=\Lambda(F,G,H)`$.
* The statement on fibres is the uniqueness of disintegrations of $`|\lambda|`$ over $`ℝ\times E`$.

### (e) Section 6: atoms

* The localization at a Lebesgue point of the three densities is correct. If two coordinates of a point of $`𝒵`$ lie in their cells, so does the third.
* The inequalities $`|a|(1-|c|^2)\le4\epsilon`$ and $`|c|(1-|a|^2)\le4\epsilon`$ with $`\epsilon=1/100`$ show that $`|a|`$ takes no value in $`[\frac12,0.95]`$. Since $`\hat\Delta`$ is connected and $`|a(1)|=1`$, $`|a|^2\ge0.92`$ everywhere.
* **What is used about the group.** Only that the kernels $`\Delta`$ of $`\Gamma'_m\to\Gamma'_n`$ are torsion-free, so that $`\hat\Delta`$ is connected. This cannot be dropped: on the $`p`$-adic integers, with $`\alpha,\beta,\gamma`$ and $`\sigma`$ the Haar measures, all hypotheses hold and there are no atoms. That group is itself torsion-free, but its finite quotients are not. In the text the groups $`\Gamma_n`$ are torsion-free, so the lemma applies.
* The selection of atoms and Corollary 6.2 are correct. Preimages of null sets under $`(x,y)\mapsto x+\varphi(y),\,x+y,\,x`$ are null sets.

### (f) Sections 7 and 8: the functional equation

* All constants were recomputed, with exact arithmetic where possible. Step 1: $`|Y_z|\ge0.05l`$, $`(2\delta+2\eta)/0.05\le0.05`$, $`0.22+0.05\le0.3`$. Step 2: $`\frac43\cdot0.3=0.4`$, $`|𝒩_1|\le40\delta l`$, $`(4+16\pi^2)\cdot6<1000`$, $`80\delta+250\delta^2\le100\delta`$. Step 3: $`3600\cdot10^{-7}+3\cdot10^{-14}<10^{-3}`$.
* Measure-preserving maps are used correctly: $`(z,y)\mapsto(z-y,y)`$, $`(z,y)\mapsto(z-y,y+t)`$ and $`(u,y)\mapsto(u-\varphi(y),y)`$. All points that occur stay in the box $`𝔅`$.
* **Why the iteration closes.** The error at the end of Step 3 does not contain $`\eta`$. The sign argument in Step 2 only needs that a majority of $`y`$ is good, and then (E3) gives an error in terms of $`\delta`$ alone.
* **Does $`c`$ depend only on $`Z,E,\varphi`$?** Yes. $`l,L_0,\kappa`$ are chosen before $`\Gamma,p,q,r`$ appear. The number $`\tau`$ with $`\mathrm H(\tau)`$ depends on $`p`$, but only its supremum enters, and the Claim shows that this supremum is $`\ge c_*`$.
* Section 8: $`𝒢_n`$ has at most $`2/c^2`$ elements and $`\pi_n(𝒢_{n+1})\subset𝒢_n`$. König's lemma gives a chain $`\omega`$ with $`|\{𝐩=\omega\}|\ge c`$. This contradicts (5.1), hence (P3).

**Where the hypotheses enter.** (E3) is used at exactly five places: Lemma 3.1 (the only place where uniformity in $`\mu`$ is needed); (3.3), used in Lemma 4.2; Step 3 of Rule 2; Lemma 5.1(c); (7.3). (E2) is used for (1.5), for freezing $`y`$ on cells in Rules 1 and 3, and for the gain $`\tau\to(\tau/C_2)^{1/2}`$ in Step 1 of Section 7.

### (g) Section 1.3: reduction to one set

* (1.4): trigonometric polynomials are dense in $`L^1(|\tau|1_{E_0}dy)`$ and a factor $`e(n_ky)`$ only shifts $`\mu`$. So $`(**)_0`$ gives (E3) for every density in $`L^1(E_0)`$.
* First statement: $`e(n_ky)G(x+y)=e(-n_kx)[e(n_k\cdot)G](x+y)`$ changes only $`G`$ and $`H`$, not the high-frequency function $`F`$.
* Second statement: the part of $`f`$ with frequencies $`\ge L`$ is small by the first statement. For the rest the Taylor series in $`\alpha(y)`$ converges, and $`\int\omega\alpha^me(\eta y)dy\to0`$ by Riemann–Lebesgue.
* (K): the functions $`T_\omega(P_Nf,P_Ng)`$ have frequencies in $`[-2N,2N]`$, so Arzelà–Ascoli applies.
* C.1: the proof of v1, Lemma 1.2 indeed works for the weight $`\tau1_{E_0}`$ itself.

### (h) Consequences for slope 1 and for all smooth α

* **C.2.** I compared the quotations (W0)–(W3) in v1 with Wang's source: Section 2.1 (weights and partitions), Section 3.3 (the part without level sets of positive measure, for bounded measurable weights), Theorem 1.2 (α smooth) and Proposition 2.1. The hypotheses are quoted correctly. C.2 follows from v1, Corollary 1.4 and C.1. If $`|E_0|=0`$, nothing about slope 0 is needed.
* **Slope 1.** Let $`\alpha(y)=y+\varphi(y)`$ on $`E_1`$, so $`\varphi'=0`$ there. With $`z=x+y`$ and then $`y\to-y`$,

  $`\displaystyle \iint_{E_1}\omega(y)f(x+y+\varphi(y))g(x+y)h(x)\,dy\,dx=\iint_{-E_1}\omega(-y)\,f(z+\tilde\varphi(y))\,h(z+y)\,g(z)\,dy\,dz,\qquad\tilde\varphi(y)=\varphi(-y).`$

  This is the form of slope 0 for $`(f,h,g)`$. Since $`\lambda\alpha(y)+\mu y=\lambda\varphi(y)+(\lambda+\mu)y`$, (E3) for $`\tilde\varphi`$ on $`-E_1`$ is equivalent to $`(**)_1`$. So Theorem C' gives: *$`(**)_1`$ implies $`L^2`$ decay for $`\tau1_{E_1}`$ if $`f`$ has high frequencies.* High frequencies in $`g`$ are also fine: for low-frequency $`f`$ expand in $`\varphi(y)`$ and use that $`f^{(m)}g`$ still has only high frequencies.
* **All smooth α.** Together with v1 (Theorem A, Lemma 1.2) and Wang's results this proves the conjecture in v1, Section 5, item 6: (D<sub>1</sub>) $`\iff`$ (D<sub>2</sub>) $`\iff`$ (1.3) and $`(**)_a`$ for every $`a\in𝒜`$. The text under review does not state this.
* For (K) and slope 1 nothing more follows. By v1, $`(*)_1`$ is necessary but not sufficient, and $`(**)_1`$ is sufficient (now) but not necessary (example $`\alpha=y+b`$ on $`E_1`$).

## 5. Tests on examples

**T1. $`E`$ an interval.** By (E2) $`\varphi`$ is constant, and (E3) fails with $`b=1`$, $`\mu=0`$. The conclusion fails too: take $`F=e(2N\cdot)\chi`$, $`H=e(-2N\cdot)\chi`$, $`G=\chi`$ with a fixed $`\chi\in C_c^\infty`$; the part of $`\hat F`$ in $`(-N,N)`$ is negligible. The first step of the proof that breaks is Lemma 3.1. Rule 2, (3.3), Lemma 5.1(c) and (7.3) break as well, all of them exactly where (E3) is quoted.

**T2. A fat Cantor set with very flat bumps.** Let $`E`$ be symmetric, so that a point of $`E`$ is $`y=\sum_k\varepsilon_k\ell_k`$ and normalized Lebesgue measure makes the $`\varepsilon_k\in\{0,1\}`$ independent fair bits. Let the bumps of $`\alpha'`$ in the gaps of stage $`k`$ have integral such that $`\varphi(y)=\sum_k\varepsilon_kb_k`$. Then
```math
\Bigl|\int_Ee(\lambda\varphi+\mu y)dy\Bigr|=|E|\prod_k|\cos\pi(\lambda b_k+\mu\ell_k)| .
```
* If the bumps have integral 0, then $`\varphi`$ is constant on $`E`$ and we are in case T1.
* If $`\sum_k(b_{k+1}/b_k)^2<\infty`$, for example $`b_k=2^{-k^2}`$, then (E3) fails already for $`\mu=0`$. One chooses $`\lambda_n\approx1/b_n`$ by nested intervals so that $`\|\lambda_nb_k\|\le2b_k/b_{k-1}`$ for $`k_0<k\le n`$. The finitely many other factors are bounded below somewhere in every interval of a fixed length. So very flat bumps on a symmetric set are typically a case where the theorem does not apply, and by C.1 the decay is false there.
* There are also deterministic examples with (E3). Let the gaps of stage $`k`$ have length $`c2^{-k}(9/10)^k`$ and $`b_k=(2/11)^k`$. Then (E2) holds after dividing $`E`$ into small pieces, as $`2/11<(9/20)^2`$. Here $`\lambda b_k+\mu\ell_k`$ is a combination of $`(2/11)^k`$, $`2^{-k}`$ and $`(9/20)^k`$. If it is close to integers $`n_k`$ on a run of consecutive $`k`$, the $`n_k`$ satisfy an exact linear recurrence with integer coefficients and characteristic roots $`\frac{11}2,2,\frac{20}9`$. Divisibility by powers of 2 then bounds the length of the run by a constant times $`1+`$ (distance of its start from the largest $`k`$ with $`\lambda b_k\ge1`$). So the number of $`k`$ at which the distance to the integers is not small is at least $`c\log\log|\lambda|`$ for large $`|\lambda|`$, uniformly in $`\mu`$. The product is therefore at most $`(\log|\lambda|)^{-c'}`$. The same argument for the part of $`E`$ in one interval of the construction, and density of the linear combinations, give (E3).

**T3. $`\varphi`$ with countably many values.** Then a set $`\{\varphi=v\}`$ has positive measure, and (E3) fails with $`b=1_{\{\varphi=v\}}`$. More precisely, for $`0<S\le C_1`$ put $`F=(3S)^{-1/2}1_{[v-S,v+2S]}`$, $`H=S^{-1/2}1_{[0,S]}`$, $`G=(4C_1)^{-1/2}1_{[-2C_1,2C_1]}`$. These have norm 1,
```math
\Lambda(F,G,H)\ge(12C_1)^{-1/2}\,|\{y\in E:|\varphi(y)-v|\le S\}|,\qquad\int_{-N}^N|\hat F|^2\le6NS .
```
So a level set of positive measure makes the conclusion false (let $`S\to0`$ and $`N\to\infty`$ with $`NS\to0`$). This is consistent with the theorem.

**T4. Very slow decay in $`(*)_0`$.** The test functions in T3 and single characters show that $`\delta_N`$ is at least a constant times $`\sup_{|\lambda|\ge2N,\,\mu}|\int_Ee(\lambda\varphi+\mu y)dy|`$, up to a small error, and at least a constant times $`\sup_v|\{|\varphi-v|\le S\}|`$ for $`S=o(1/N)`$. So no rate can hold in general, and the text claims none. The proof uses (E3) only as "$`\approx0`$ at infinite frequencies" or as "$`\varepsilon(L)\to0`$ after all other limits". Slow decay therefore does no harm.

**T5. v1, Theorem B, after the change of variables.** The map of v1, Theorem B has slope 1 on $`E`$, and $`\alpha(y)-y=\sum_kv_k(y)/(r_kp_k)`$ with $`r_ip_i\mid q_k\mid r_k`$ for $`i<k`$. After $`z=x+y`$ and $`y\to-y`$ this is a map of slope 0. For $`\lambda=q_k`$, $`\mu=0`$ the terms with $`i<k`$ are integers and the others tend to 0. So $`\int_Ee(q_k\varphi)\to|E|`$, and (E3) fails. This is no counterexample to Theorem C. The condition $`(*)_1`$, which holds in v1, Theorem B, becomes a condition weaker than (E3).

**T6. Uniformity in $`\mu`$ cannot be dropped.** Let $`\varphi_-`$ be the function $`\phi`$ of Wang's Section 6 (his $`\alpha_-`$ is $`2y+\phi(y)`$), and take $`\alpha=\varphi_-`$, slope 0. Wang proves $`\int_Ee(\lambda\varphi_-)dy\to0`$. He also proves that for a sequence $`\lambda_j\to\infty`$ with suitable $`\eta_j`$ the integrals $`\int_Ew\,e^{i\lambda_j\varphi_-+i\eta_jy}dy`$ tend to $`\frac14\int_Ew`$ for every $`w\in L^1(E)`$. So (E3) restricted to $`\mu=0`$ holds, (E3) fails, and the decay fails. In the proof uniformity in $`\mu`$ enters in Lemma 3.1, and it is needed there.

**T7. (E2) cannot be dropped.** Let $`e^{\alpha(y)}=Ae^y+B`$ with $`A,B>0`$ on an interval. Then $`\alpha''\ne0`$, so (E3) holds by van der Corput's lemma. But the decay fails, as (1.3) is necessary (Wang, Theorem 1.1). The reason is the solution $`p(u)=te^u`$, $`q(z)=-tAe^z`$, $`r(x)=-tBe^x`$ of the functional equation. In Section 7 it is (E2) that excludes this solution, through the quadratic gain in Step 1.

**T8. An example in which the conclusion can be proved directly.** Let $`\varphi_+`$ be the function $`\phi`$ of Wang's Section 5: $`\varphi_+=\sum_ld_{I_l(y)}`$ with independent random digits $`d_I`$ of size about $`a_l=2^{-l^2}`$ on the $`2^l`$ intervals of stage $`l`$. It satisfies (E2) after division into small pieces. Fix a typical choice of the digits. Let $`𝒢_j`$ be the set of $`\xi`$ with $`\frac12\le|\xi|a_j<\frac12a_j/a_{j+1}`$, let $`W_j=2^{5j}`$ and $`p=\lceil3\sqrt j\rceil`$. Wang's lemma on random phases gives
```math
\beta_j:=\sup\Bigl|\int_{E\cap I}e(\xi\varphi_++\mu y)dy\Bigr|\le C2^{-j/32}\quad(\xi\in𝒢_j,\ \mu\inℝ,\ I\text{ an interval of stage }p).
```
(Wang states the lemma for frequencies in a lattice and for the $`U^3`$ norm. The $`U^3`$ norm dominates the Fourier coefficients. Real $`\xi,\mu`$ are obtained by multiplying with smooth functions that have absolutely summable Fourier coefficients.) Since $`2^p\beta_j\to0`$, (E3) holds. I checked the conclusion of Theorem C' for $`\varphi_+`$ without ultrapowers:
1. For $`\xi\in𝒢_j`$ the function $`1_Ee(\xi\varphi_+)`$ is within $`C2^{-j/2}`$ in $`L^2`$ of a step function with $`2^{j+1}`$ steps. So for $`F`$ with frequencies in $`𝒢_j`$ one may cut $`G`$ to frequencies $`|\eta|\le W_j`$ with an error $`C2^{-j/2}`$. These errors are summable in $`j`$.
2. Divide $`𝒢_j`$ into windows $`J`$ of length about $`W_j`$. With $`G`$ cut in this way, the functions $`T(P_JF,G)`$ have frequencies in sets of bounded overlap, for all $`j`$ and $`J`$ together. So it is enough to bound $`T`$ for $`F`$ in one window, uniformly in the window, by a quantity that tends to 0 as $`j\to\infty`$.
3. For one window let $`\|F\|,\|G\|,\|H\|\le1`$. The part of $`G`$ above height $`M'`$ contributes at most $`(4/3)^{1/2}/M'`$ by (3.2). Split $`F`$ at height $`M`$ and convolve both parts with the kernel of Lemma 2.3(i). The large part contributes at most $`M'(\varepsilon(L)+CL^{1/2}/M)`$ by (3.3). In the bounded part replace $`\varphi_+`$ by its value $`t_I`$ of stage $`p`$ on each of the $`2^p`$ intervals $`I`$; the error is $`CW_ja_{p+1}\le C2^{-4j}`$. What remains is at most $`3M\,2^p\beta_j`$.
4. Let $`j\to\infty`$, then $`M\to\infty`$, $`L\to\infty`$, $`M'\to\infty`$.

So in this example the theorem is confirmed by an independent argument. It works because consecutive scales are far apart. The general case, where they are not, is what Sections 4–7 of the text are for.

*Numerics.* I ran small checks of the identities (3.1), (3.6), of the square expansion in Rule 2, of Lemma 3.2 and of the constants in Section 7 (`checks/slope0-check_identities.py`); all agree. An alternating maximization for finite models of T2 (`checks/slope0-example_norms.py`) shows no decay for $`b_k=5^{-k}`$, as it should, since (E3) fails there. At the depths I could reach it does not show the logarithmic decay for $`b_k=(2/11)^k`$ either. None of this is used as evidence.

## 6. Second derivation of the critical step

I consider Proposition 7.1 the most critical step, because its constant must not depend on the group and because of the iteration. Here is a proof of the Claim (line 458) that uses characters of $`\Gamma`$ instead of random signs. Notation and constants are as in the text: $`\delta=10^{-14}`$, $`\eta=10^{-3}`$, the box, $`E'`$, (7.3), $`\kappa`$, $`t_1`$. Let $`\mathrm H(\tau)`$ hold.

**(1) $`q`$ is stable.** As in the text, $`|\{z\in(-3.01l,3.01l):q(z+t)\ne q(z)\}|\le0.3l`$ for $`|t|\le t_1`$. This is a double counting over pairs $`(x,y),(x,y+t)\in Z`$, and it is the only place where $`\mathrm H(\tau)`$ and (E2) enter.

**(2) $`\Delta_hp`$ is stable.** Let $`|h|\le t_1`$, $`a=\Delta_hp`$, $`c=\Delta_hr`$. For $`u\in(-2l,2l)`$ let $`\nu_u`$ be the distribution on $`\Gamma`$ of $`c(u-\varphi(y))`$ when $`y`$ is uniformly distributed in $`E'`$. By (7.4), step (1) and (1.5) there is a set $`𝒩_1`$ with $`|𝒩_1|\le40\delta l`$ such that
```math
\nu_u(\{-a(u)\})\ge1-0.45l/|E'|\ge0.77\qquad(u\notin𝒩_1).
```
For a character $`\chi`$ of the discrete group $`\Gamma`$ put $`c_\chi=\chi(c)1_{(-3l,3l)}`$ and $`M_\chi(u)=|E'|^{-1}\int_{E'}c_\chi(u-\varphi(y))dy`$. For $`|u|<2l`$ this is $`\sum_k\nu_u(\{k\})\chi(k)`$. By Plancherel in $`u`$ and (7.3), for $`|v|\le\kappa`$,
```math
\int|M_\chi(u+v)-M_\chi(u)|^2du\le\sup_\xi\Bigl(|e(\xi v)-1|\,\frac{|\int_{E'}e(-\xi\varphi)|}{|E'|}\Bigr)^2\|c_\chi\|^2\le(2\pi\delta)^2\cdot6l\le240\,\delta^2l .
```
Average over $`\chi`$ with respect to the Haar probability on the compact dual group. By orthogonality of the characters,
```math
\int_{u,\,u+v\in(-2l,2l)}\ \sum_{k\in\Gamma}|\nu_{u+v}(\{k\})-\nu_u(\{k\})|^2\,du\le240\,\delta^2l .
```
If $`u,u+v\notin𝒩_1`$ and $`a(u+v)\ne a(u)`$, then the terms $`k=-a(u)`$ and $`k=-a(u+v)`$ are each $`\ge(0.77-0.23)^2`$, so the sum is $`\ge0.58`$. Hence
```math
|\{u:\ u,u+v\in(-2l,2l),\ \Delta_hp(u+v)\ne\Delta_hp(u)\}|\le80\delta l+420\delta^2l\le81\,\delta l .
```
The bound contains neither $`\Gamma`$ nor $`\eta`$.

**(3) From $`\Delta_hp`$ to $`p`$.** Let $`g_u(h)=p(u+h)-p(u)`$ and $`I'=(-2l+\kappa,2l-\kappa)`$. By (2) and Fubini, for all $`u\in I'`$ outside a set of measure $`\le324\delta^{1/2}l`$ the relation $`g_u(h+h')=g_u(h)+g_u(h')`$ fails on a set of measure $`\le\delta^{1/2}t_1^2`$ in $`(-t_1,t_1)^2`$. Fix such a $`u`$, put $`g=g_u`$ and $`I=(-\frac{t_1}2,\frac{t_1}2)`$. As in (7.2), for every $`h\in I`$ the difference $`g(h+h')-g(h')`$ has the same value $`k(h)`$ for all $`h'\in I`$ outside a set of measure $`\le2\delta^{1/2}t_1`$. The function $`k`$ is measurable, and $`k(h_1+h_2)=k(h_1)+k(h_2)`$ whenever $`h_1,h_2,h_1+h_2\in I`$. So $`k`$ extends to a measurable homomorphism $`ℝ\to\Gamma`$. Its kernel has countable index and is therefore a measurable subgroup of positive measure. By Steinhaus' theorem it contains an interval around 0, so it is $`ℝ`$, and $`k=0`$. So for $`(h,h')\in I^2`$ outside a set of measure $`\le3\delta^{1/2}t_1^2`$ we have $`g(h)=g(h+h')-g(h')=k(h)=0`$. Hence $`g=0`$ on $`I`$ outside a set of measure $`\le3\delta^{1/2}t_1`$.

**(4) Conclusion.** So $`p(u+h)\ne p(u)`$ holds on a set of $`(u,h)\in I'\times I`$ of measure at most $`324\delta^{1/2}lt_1+12\delta^{1/2}lt_1=336\,\delta^{1/2}lt_1`$. For $`|s|\le t_1/2`$ and $`p(u+s)\ne p(u)`$ compare both values with $`p(u+h)`$ for the $`h`$ with $`h,h-s\in I`$; these $`h`$ form an interval of length $`\ge t_1/2`$. This gives
```math
|\{u\in(-2l,2l):p(u+s)\ne p(u)\}|\le1344\,\delta^{1/2}l+3\delta l<\eta l ,
```
which is $`\mathrm H(t_1/2)`$. $`\square`$

**A second check of Rule 2.** Let $`|F|,|G|\le M`$, $`G=e(\nu\cdot)g`$ and $`l=1/(BR)`$ be as in the text. Let $`a`$ run through a translate of $`lℤ`$. For $`x=a+w`$, $`0\le w<l`$, replace $`g(a+w+y)`$ by $`g(a+y)`$; the error in $`T(F,G)`$ has norm $`O(KRMl)\approx0`$. Expand the square on each cell and average over the translate:
```math
\|T(F,G)\|^2\le2\iint_{E\times E}\int|g(a+y)g(a+y')|\,|A(a+\varphi(y),\varphi(y')-\varphi(y))|\,da\,dy\,dy'+o,\quad A(v,r)=\frac1l\int_0^lF(v+w)\overline{F(v+w+r)}dw .
```
By Cauchy–Schwarz this is at most $`2M|E|\bigl(\iint_{E\times E}\|A(\cdot,\varphi(y')-\varphi(y))\|^2dy\,dy'\bigr)^{1/2}+o`$. The last double integral is at most the integral on the right side of (3.6), by the same interchange of $`r`$ and $`\sigma`$. For $`|\zeta|\ge L`$ use $`\varepsilon(L)`$. For $`|\zeta|\le L`$ let $`J`$ run through a partition of $`ℝ`$ into intervals of length $`1/l`$. The decay of $`\hat\kappa`$ and Schur's test give $`\int\kappa(\sigma)|\widehat{D_\sigma F}(\zeta)|^2d\sigma\le C\sum_J\bigl(\int_J|g_\zeta|\bigr)^2\le C\sum_J\|P_{J+\zeta}F\|^2\|P_JF\|^2\le Ce^2`$. This confirms the bound $`\|T(F,G)\|^4\le C_M(\varepsilon(L)^2+Le^2)+o`$ without the variables $`t`$ and $`E_t`$.

## 7. What remains open, and sentences that say more than is proved

After this result (with v1, Wang's preprint and the change of variables in (h)) the following is open for Bourgain's question.

* **(K) for slope 1.** If $`(**)_1`$ fails, no explicit criterion for (K) of $`\tau1_{E_1}`$ is known. *(Added on 30 December 2026: a criterion is in `NOTE-SLOPE-1-CRITERION.md`, Theorem A.)* $`(*)_1`$ is necessary but not sufficient, and $`(**)_1`$ is sufficient but not necessary.
* **Rates.** The proof gives none, and T4 shows that none holds in general.
* **Less smooth maps.** (E2) needs $`\alpha\in C^2`$ (or $`C^{1,1}`$). Wang's tests also cover $`C^1`$ maps; an explicit condition for slope 0 is open there.
* **Dependence on sources.** The answer for all smooth maps rests on v1, Theorem A and on Wang's unrefereed preprint.

Sentences that say more than is proved: the header sentence and the last sentence of Section 9 (F1), and "the complete answer" in Section 9, which is conditional (F7). I found no other sentence of this kind. The statements of Theorem C, Theorem C' and the corollaries, the remarks "no rate of decay is obtained" and "only (E1)–(E3) are used for Theorem C'", and the remark on $`\varphi(y)=y^2`$ are accurate.

## 8. What I did not check

* The proof of v1, Theorem A, and the proofs in Wang's paper. I checked only that the quoted statements and their hypotheses agree with the source. For T6 and T8 I followed Wang's Sections 5 and 6.
* `NOTE-SLOPE-1.md`, which is not in the package.
* The claims of novelty in Section 9.
