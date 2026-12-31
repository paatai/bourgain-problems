*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). Six other AI agents, who had no part in writing it, audited it in a hostile way, five of them one part each and one the whole text: Sections 1 and 2 (`AUDIT-NON-DEGENERACY-1.md`: valid with minor fixes; one argument, Remark 2.1a (i), had a gap, which is closed); Section 3 (`AUDIT-NON-DEGENERACY-2.md`: valid with minor fixes); Sections 4, 8, 9 and 10 and the choice of the parameters (`AUDIT-NON-DEGENERACY-3.md`: valid with minor fixes); Sections 5 and 6 (`AUDIT-NON-DEGENERACY-4.md`: valid with minor fixes; one auxiliary statement, Remark 2.1a (i), was wrong as written, and the proof of Lemma 6.2 (c) had a small gap; both are repaired); Section 7 (`AUDIT-NON-DEGENERACY-5.md`: valid with minor fixes); the whole text, with attempts to refute it, a second derivation of the main term, and the powers of all terms (`AUDIT-NON-DEGENERACY-6.md`: valid with minor fixes, for version 2 together with all 154 corrections of the author; version 2 alone has a gap, because of Remark 2.1a (i)). In the second version Remark 2.1a (i) was false as printed, and so there was a gap in the proof of Lemma 6.2; two auditors found this independently of each other. The remark was replaced by a weaker statement, which is enough. Four auditors checked the new argument and found it right (later only the ranges of two variables were added), and one auditor closed the gap also in a second way. Some other steps were incomplete: the last part of the proof of Lemma 6.2, one step in Section 6.5 (E), some entries of the table in Lemma 7.2, and in the proofs of Lemmas 7.2 and 7.3 the parts that are not localised and those with high frequencies. Some of these places were found by the auditors, some by the author; all of them are repaired. The other findings are small (constants, lengths of intervals, smaller terms that were not mentioned, missing sentences). Theorem 2 and Theorem 3 are not changed. While the audits were running, and after them, the author made 154 corrections to the second version. The sixth auditor checked all of them against his own derivations (nos. 6, 38, 105, 109, 129, 153 and 154 with less detail, see Section 10 of his report), the third auditor the first 109 except one on the literature (outside of his part as a second opinion), and the other auditors those for their parts, as far as they were on the list when they wrote; they found them correct. The last 45 corrections (nos. 110 to 154), and changes in the words of 25 of the first 109, were made after the first five audits. The sixth auditor checked them; no other auditor has read them. Most of them come from a second reading by further AI agents who worked for the author. They are definitions, ranges (the one in Lemma 2.5 was too large), constants and wording, and in the proofs of Lemmas 3.4, 3.5, 7.2 and 7.3 and of (7.7) a missing or incomplete step was added; the one in Lemma 7.3 had been found and repaired by the fourth and the sixth auditor. The first and the fourth auditor read their sections once more with the corrections that existed at that time; there was no second round with new auditors. Several auditors derived critical steps a second time in other ways, among them the main term of Section 7. There is no independent second proof. It is not refereed, and no human has checked it. sha256 of the first version, with which the audits began: 5055f58282386b2f419a6a095ec82bc03b865e27f73c07f38af649217aadfbc7; of the second version: 91aec7c3cca2b3aba980ef0b463a469179927d17dfe35ed26df5c7821e58a15a.*

# P165 - The non-degeneracy condition (N*) for odd powers p >= 5

31 December 2026. This text proves the condition (N\*) of [C] for every odd $`p\ge5`$ (Theorem 2). With Theorem 1 of [C] it follows that the laws of the periodic solutions converge (Theorem 3 in Section 10). For $`p>6`$ it does not prove convergence in probability, the existence of a flow, or that every solution whose law at every time is the Gibbs measure has the limit law. See also the box "State of this text" at the end of Section 0 and Section 11.

[C] is the file `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md` in the same folder. All notation of [C], Section 0 is used: $`p=2q+1`$ odd, $`f(z)=|z|^{p-1}z`$, $`(\mathrm S_\theta)`$, $`\Pi=\Pi_\theta`$, $`f_\theta,F_\theta,V_\theta,U_\theta`$, $`V_0`$, $`\mu_{\theta,L}`$, $`𝕋_L=ℝ/2\pi Lℤ`$, $`D=-i\partial_x`$, $`\langle g,h\rangle=\mathrm{Re}\int g\bar h`$, $`Z_Y`$, $`P=1_{|D|\le N}`$, $`P_c=1_{N<|D|\le K}`$, $`K=\theta^\sigma`$, $`J=\lceil TN^4\rceil`$, $`t_j=jT/J`$, $`\varepsilon=N^{-1}`$.

**Contents.** The text is divided into three files, because GitHub shows only a limited number of formulas per page. References are by the numbers of sections, lemmas and formulas; the first number of a lemma or formula is the number of the section. (T1) to (T5) stand in Section 1, (N\*) in Section 0 of [C].

| Section | File |
|---|---|
| 0. Statement, parameters | this file |
| 1. Typical trajectories | this file |
| 2. Function spaces and one-vertex estimates | this file |
| 3. The solution $`Z`$ if (N\*) fails | [`NOTE-NON-DEGENERACY-ODD-POWERS-2.md`](NOTE-NON-DEGENERACY-ODD-POWERS-2.md) |
| 4. Reduction to a Gaussian estimate | [`NOTE-NON-DEGENERACY-ODD-POWERS-2.md`](NOTE-NON-DEGENERACY-ODD-POWERS-2.md) |
| 5. The model | [`NOTE-NON-DEGENERACY-ODD-POWERS-2.md`](NOTE-NON-DEGENERACY-ODD-POWERS-2.md) |
| 6. The model at the points of $`𝒞`$ | [`NOTE-NON-DEGENERACY-ODD-POWERS-2.md`](NOTE-NON-DEGENERACY-ODD-POWERS-2.md) |
| 7. The derivative of $`𝖯^{(1)}-𝖯^{(0)}`$ at the points of $`𝒞`$ | [`NOTE-NON-DEGENERACY-ODD-POWERS-3.md`](NOTE-NON-DEGENERACY-ODD-POWERS-3.md) |
| 8. The main term | [`NOTE-NON-DEGENERACY-ODD-POWERS-3.md`](NOTE-NON-DEGENERACY-ODD-POWERS-3.md) |
| 9. Proof of Proposition 4.2 | [`NOTE-NON-DEGENERACY-ODD-POWERS-3.md`](NOTE-NON-DEGENERACY-ODD-POWERS-3.md) |
| 10. Consequence: convergence of the laws for all odd $`p\ge5`$ | [`NOTE-NON-DEGENERACY-ODD-POWERS-3.md`](NOTE-NON-DEGENERACY-ODD-POWERS-3.md) |
| 11. What this does and does not settle | [`NOTE-NON-DEGENERACY-ODD-POWERS-3.md`](NOTE-NON-DEGENERACY-ODD-POWERS-3.md) |


---

## 0. Statement, parameters

The only change with respect to [C] is the choice of $`N`$:
```math
N=\exp\big((\log\theta)^{1/5}\big),\qquad 𝔩=\exp\big((\log\theta)^{1/6}\big)\qquad(0.1)
```
instead of $`N=\theta^{\sigma/20}`$ and the typical factor $`\theta^\kappa`$. (Section 10 explains why the proof of Theorem 1 of [C] works with (0.1).)

**Theorem 2.** *Let $`p=2q+1\ge5`$ be odd, $`T\ge1`$ and $`0<\sigma\le\frac1{100}`$. For all sufficiently large $`\theta`$ and all $`L\in2^{ℕ_0}`$ with $`\exp((\log\theta)^{1/3})\le L\le\theta^{1+\frac1{64}}`$ the condition (N\*)$`_{\theta,L,\sigma}`$ with $`N`$ as in (0.1) holds for the solution $`u`$ of $`(\mathrm S_\theta)`$ with $`\mathrm{Law}(u(0))=\mu_{\theta,L}`$ with probability $`\ge1-(\log\theta)^{-4}`$.*

**Idea.** If (N\*) fails there is a solution $`Z`$ of the linearised equation which is of size one in the observed modes $`|n|\le N`$ at some time $`t_0`$ and is practically zero at time $`0`$ (modes $`\le K`$) and at time $`T`$. The modes of $`u`$ of size $`M\ll K`$ are hidden. They pass through the region where $`Z`$ is large, and each resonant collision $`(6M,3M,-2M)\to7M`$ of hidden waves in this region leaves a trace in the mode $`7M`$ of $`Z(0)`$, with a coefficient which vanishes only for $`Z=0`$, because $`p\ne3`$. There are about $`M^2`$ such collisions which are practically independent, but the observed path and $`Z`$ in the domain of dependence are described by only $`M^{2-c_1}`$ numbers. So it is very unlikely that all traces vanish.

**The equation.** Let $`𝒩(u)=\Pi[f_\theta(\Pi u)-V_0\Pi u]`$, $`S(t)=e^{it(\partial_x^2-V_0)}`$. Then $`(\mathrm S_\theta)`$ is $`iu_t+u_{xx}-V_0u=𝒩(u)`$, and the linearised equation (0.1) of [C] is $`iZ_t+Z_{xx}-V_0Z=A_uZ`$ with
```math
A_uZ=D𝒩(u)Z=\Pi\big[(V_\theta(\Pi u)-V_0)\Pi Z+U_\theta(\Pi u)\overline{\Pi Z}\big].
```
$`A_u`$ is symmetric for $`\langle\cdot,\cdot\rangle`$. We write $`\langle\!\langle g,h\rangle\!\rangle=\int_0^T\langle g,h\rangle dt`$, $`\|\cdot\|`$ for the norm of $`L^2(𝕋_L)`$, and $`𝖣H(t)=-i\int_0^tS(t-s)H(s)ds`$.

**Parameters.** $`M`$ is defined by
```math
\log M=\min\Big\{\frac\sigma{1000}\log\theta,\ \tfrac12\log L\Big\}.\qquad(0.2)
```
So $`L\ge M^2`$, $`K\ge M^{1000}`$, $`\theta\ge M^{10^5}`$ and $`\log M\ge\frac12(\log\theta)^{1/3}`$ for large $`\theta`$; hence for every $`C`$ and $`c>0`$
```math
(N\,𝔩\,\log\theta)^C\le M^c\qquad\text{for }\theta\ge\theta(C,c).\qquad(0.3)
```
We fix small numbers
```math
0<\epsilon\ll c''\ll c\ll b\ll c_1\ll c_3=\tfrac1{100p},
```
where each one is small depending on $`p`$ and on the numbers to the right of it, and put
```math
M_-=M^{1-c''},\quad M_+=M^{1+c''},\quad W=M^{1-c},\quad n_1=M^b,\quad a=W^{1/2}/M,\quad \delta=M^{-\frac12+c_3},\quad \Lambda=M^{2-c_1}.
```
$`W`$ is the width of the bands, $`n_1`$ the upper end of the "low" modes, $`\Lambda`$ the radius of the region in which the low modes are observed, $`a`$ the size of a wave packet train of the band. $`\Lambda_6\in[M^{2-2c_1},2M^{2-2c_1}]`$ will be chosen in Section 3; waves above $`\Lambda_6`$ are called fast.

*Notation $`\lesssim_+`$.* $`A\lesssim_+B`$ means $`A\le M^{C_pc''}B`$ with a constant $`C_p`$ which depends only on $`p`$ (in a few places also on $`c_1`$, for example in Lemma 6.2; this is allowed, because $`c''`$ is chosen after $`c_1`$). By (0.3) all factors $`N^C,𝔩^C,(\log\theta)^C`$ are allowed in $`\lesssim_+`$. As $`c''\ll c\ll b`$, a gain $`n_1^{-1/8}`$ or $`M^{-c/8}`$ is stronger than all these losses. $`M^{-B}`$ stands for a quantity which is smaller than every fixed negative power of $`M`$ that is needed. Dyadic frequencies are denoted by $`k,\lambda,y,g`$; $`P_k`$, $`P_{\le k}`$ are smooth Littlewood-Paley projections as in [C]; $`P_I`$ is a smooth projection to an interval $`I\not\ni0`$ of frequencies (symbol $`1`$ on $`I`$, supported in the $`\varrho`$-neighbourhood of $`I`$ with $`\varrho=\frac12\min(|I|,\mathrm{dist}(0,I))`$; for $`|I|\le\mathrm{dist}(0,I)`$ this is the interval with the same centre and the double length).
For dyadic $`m\le1`$ the projection $`P_{\le m}-P_{\le m/2}`$ is also denoted by $`P_m`$ (Remark 2.1a, proofs of Lemmas 3.2 and 6.2).

**State of this text.** Complete proof of Theorem 2 and, together with [C], of Theorem 3, written by one AI agent on 31 December 2026. Six other AI agents audited it, five of them one part each and one the whole text, and two others audited [C]; the first paragraph of this file and of [C] says what they found. So most parts of the proof were checked in detail by only one or two auditors. There is no independent second proof, and no human has checked it. Everything concerns convergence *in law* for odd powers; nothing is said about convergence in probability. The program `checks/non-degeneracy-exponents.py` repeats the arithmetic of the exponents in Sections 4 and 7 to 9; it does not check the estimates themselves.

*Places which need special care, and what could go wrong there:*

1. *(T2), (T3), Remark 2.1a.* A better sup bound of a partial product (for example of the coefficient $`V_\theta(w)-V_0`$ at frequencies $`\le1`$, or of the pair $`|h|^2-4s'`$) is multiplied by the gain $`\Omega^{-1/2}`$ of Lemma 2.1. If this were not allowed, Lemma 6.2 would lose a fixed power of $`M`$ at the frequencies $`\approx\Lambda_6`$.
2. *Lemma 2.3 and the weights (2.7), (2.8).* If one transition between distant frequencies, or into the slaved part, were more expensive than stated, the entries of Lemma 7.2 for low and high frequencies would be too optimistic.
3. *(3.3), (3.4), Lemmas 3.2, 3.3.* All modes of $`Z(0)`$ have to be small, also those above $`K`$, and $`\beta p`$ has to be small compared with $`PZ`$ near $`t_0`$; if one of the two failed, the function $`𝖠`$ could vanish although $`Z\ne0`$.
4. *Lemma 3.4.* The pair $`h,Z_h`$ is by itself of the size $`\Lambda_6^{-1}`$, which is too large; the cancellation uses that $`v_1'`$ is real and that only the frequencies $`\le j_*`$ of the pair are needed. An error term which is not covered by it would destroy 6.5 (E).
5. *Section 3.5.* One block $`Q`$ and one $`\Lambda_6`$ have to satisfy (d1) to (d7) at the same time with losses $`M^{Cc''}`$ only; later uses may need a bound that is not in this list.
6. *(4.3) to (4.5).* The representative truth of a cell must not depend on $`g_0^1,g_1^1,g^3`$, and the number of cells must stay below $`\exp(M^{2-2c})`$; a hidden dependence, or a further quantity that has to be put into the net, would break the union bound.
7. *Lemma 5.1.* For $`\|e\|\approx M^{-\frac12+2c_3}`$ the sup norm of $`v`$ may be as large as $`M^{2c_3}`$; without the contraction there would be no polynomial for Lemma 9.1.
8. *Lemma 6.2, 6.4, 6.5.* The needed bound $`M^{-3+4c_1}`$ is only by a factor $`M^{c_1}`$ larger than $`\Lambda_6^{-3/2}`$; a product which is missing in the case lists and is larger would destroy Proposition 6.1.
9. *Lemma 7.2.* The powers of $`n_1`$ matter: the gain $`n_1^{-1/2}`$ has to beat $`\eta^{-1}=M^{c/2}`$. A wrong power in an entry which is used in 7.5 or 7.6 can make a term comparable with $`𝖧`$.
10. *7.5, 7.6.* A forgotten term of the order $`𝖧`$ (a further resonance, or a process in two steps) would change $`𝖡_0`$, and Section 8 would treat the wrong form.
11. *(7.7).* The slaved part $`\Delta Z_{𝖫}`$ jumps at the times $`𝗍_j`$; its high modulations are treated separately.
12. *(8.2).* The sampling needs that $`𝖠`$ has only frequencies $`\ll W`$ in $`x`$ and $`\ll M`$ in $`t`$, up to small errors, and that the grids in $`n`$ and $`\tau`$ are fine enough for the support of $`G`$.
13. *Lemma 9.1.* The degree $`D_0`$ must not depend on $`M`$, and $`\varsigma\sqrt{r_0}`$ must be larger than $`\varepsilon_0`$ by a fixed power of $`M`$; the room is $`M^{c_3-4c_1-c}`$.
14. *Section 10.* The list of the places where $`N`$ enters the proof in [C] has to be complete.

---

## 1. Typical trajectories

### 1.1. Two moment estimates

Let $`𝔐`$ be a family of at most $`\theta^{C}`$ Fourier multipliers $`𝔪(D)`$ on $`𝕋_L`$ with $`|𝔪|\le1`$ whose kernels have $`L^1`$ norm $`\le C\log\theta`$. (The number of the multipliers is used only in the proof of Lemma 1.2. In Lemma 1.1 $`𝔐`$ can be the set of all multipliers with these two bounds; it contains with a symbol also its translates.) For $`m\inℕ_0`$ let $`𝔊_m`$ be the class of functions $`G=G(u)`$ of $`x`$ which are built from $`m`$ factors $`𝔪_i(D)u`$ or $`\overline{𝔪_i(D)u}`$, $`𝔪_i\in𝔐`$, by multiplication and by application of at most $`100p`$ further multipliers from $`𝔐`$ to partial products. Polynomials in $`\Pi u`$, in $`P_{\le k}u`$ etc. are sums of such functions. The expectation is taken with respect to $`\mu_{\theta,L}`$; all points of $`𝕋_L`$ are equivalent. By (1.5) of [C] $`\|𝔪(D)u(x)\|_{L^r(\Omega)}\le Cr^{1/2}`$, and $`\le Cr^{1/2}g^{-1/2}`$ if $`𝔪`$ lives on $`|k|\ge g\ge1`$. Multipliers with integrable kernels are bounded on $`L^2_x(L^r(\Omega))`$ and on $`L_x^\infty(L^r(\Omega))`$, so $`\|G(x)\|_{L^r(\Omega)}\le(r\log\theta)^{C}`$ for $`G\in𝔊_m`$, $`m\le8p`$. Below $`C`$ depends only on $`p`$.

**Lemma 1.1.** *Let $`G\in𝔊_m`$, $`m\le8p`$, $`r\ge2`$, $`K\in L^2(𝕋_L)`$.*

*(a) If $`K`$ has only frequencies $`|k|\ge\lambda`$, $`\lambda\ge1`$, then $`\big\|\int KG\,dx\big\|_{L^r(\Omega)}\le(r\log\theta)^C\lambda^{-1}\|K\|_{L^2}`$.*

*(b) For every $`K`$: $`\big\|\int K(G-𝔼G)dx\big\|_{L^r(\Omega)}\le(r\log\theta)^C\|K\|_{L^2}`$. If two factors of $`G`$ live on $`|k|\ge g\ge1`$, the right side can be multiplied by $`g^{-1}`$, and by $`g^{-3/2}`$ if $`G`$ has no other factors.*

*(c) Let $`K`$ have only frequencies $`|k|\ge g`$, let $`w_0=𝔪_0(D)u`$ with $`𝔪_0`$ supported in $`|k|\ge g`$, let $`1\le j\le g/8`$ and let $`P_{>j}\in𝔐`$ be supported in $`|k|\geq j`$. Then $`\big\|\int K\,w_0\,P_{>j}G\,dx\big\|_{L^r(\Omega)}\le(r\log\theta)^Cg^{-1}j^{-1/2}\|K\|_{L^2}`$.*

*Proof.* We use (1.6) of [C], $`\|X-𝔼X\|_{L^r(\Omega)}\le Cr\,\|\,\|𝒞^{1/2}\nabla X\|\,\|_{L^r(\Omega)}`$, $`𝒞=(1+D^2)^{-1}`$. (The induction which gives (1.6) produces a constant that is polynomial in $`r`$.) For $`X=\int KG\,dx`$ the gradient is a sum of at most $`m`$ terms $`𝔪_i(D)^*[\,\cdots]`$, one for each factor $`𝔪_i(D)u`$, in which $`K`$ is multiplied by the other factors, and the multipliers are applied to partial products; let $`\Gamma_i`$ be the function in the bracket (or its conjugate). By Minkowski's and Hölder's inequality $`\|\,\|\Gamma_i\|_{L^2_x}\|_{L^r(\Omega)}\le(r\log\theta)^C\|K\|_{L^2}`$.

(b) follows since $`𝒞\le1`$. If two factors live on $`|k|\ge g`$: when the derivative falls on one of them, $`𝒞^{1/2}𝔪_i^*`$ gives $`g^{-1}`$ and the other one has moments $`\le Cr^{1/2}g^{-1/2}`$; when it falls on a third factor, the two have moments $`\le Crg^{-1}`$.

(a) Induction on $`m`$. $`𝔼G`$ does not depend on $`x`$ and $`\int K=0`$, so $`𝔼X=0`$; this settles $`m=0`$. For $`\lambda\le2`$ the claim follows from (b), so let $`\lambda\ge2`$. The part of $`𝒞^{1/2}\Gamma_i`$ with frequencies $`|n|\ge\lambda/4`$ has a norm $`\le4\lambda^{-1}\|\Gamma_i\|_{L^2}`$. For $`|n|<\lambda/4`$ the Fourier coefficient $`(2\pi L)^{-1/2}\int\Gamma_ie^{-inx}dx`$ is of the form $`(2\pi L)^{-1/2}\int K_nG_n'dx`$ with $`G_n'\in𝔊_{m-1}`$ and $`K_n=Ke^{\pm inx}`$: the exponential is moved to $`K`$ through the multipliers, whose symbols are translated by $`n`$, and this does not change the $`L^1`$ norm of the kernels. $`K_n`$ has frequencies $`\ge\frac34\lambda`$. By induction its $`L^r(\Omega)`$ norm is $`\le(r\log\theta)^C(2\pi L)^{-1/2}\lambda^{-1}\|K\|`$, and $`(2\pi L)^{-1}\sum_n\langle n\rangle^{-2}\le C`$.

(c) Again $`𝔼X=0`$ for $`X=\int Kw_0P_{>j}G`$. Derivative of $`w_0`$: $`\|𝒞^{1/2}𝔪_0(D)^*[KP_{>j}G]\|\le g^{-1}\|KP_{>j}G\|`$, and $`P_{>j}G(x)`$ has moments $`\le(r\log\theta)^Cj^{-1/2}`$ by (a), applied to the kernels of the dyadic pieces of $`P_{>j}`$. Derivative of a factor of $`G`$: we have the function $`\Gamma=[\dots P_{>j}(Kw_0)\dots]`$ with $`m-1`$ further factors. Frequencies $`|n|\ge g/8`$ of $`\Gamma`$: $`𝒞^{1/2}`$ gives $`8g^{-1}`$, and $`\|\,\|\Gamma\|\,\|_{L^r(\Omega)}\le(r\log\theta)^Cg^{-1/2}\|K\|`$. Frequencies $`|n|<g/8`$: the coefficient is $`(2\pi L)^{-1/2}\int Ke^{\pm inx}\,w_0\,P^{(n)}G'_n\,dx`$, where the symbol of $`P^{(n)}`$ is that of $`P_{>j}`$ translated by $`n`$. If $`|n|\le j/4`$, it is supported in $`|k|\ge\frac34j`$, and by induction on $`m`$ the moments are $`\le(r\log\theta)^C(2\pi L)^{-1/2}g^{-1}j^{-1/2}\|K\|`$. If $`j/4<|n|<g/8`$ we use (a) (with $`\lambda=\frac34g`$ for $`Ke^{\pm inx}`$): $`\le(r\log\theta)^C(2\pi L)^{-1/2}g^{-1}\|K\|`$, and $`(2\pi L)^{-1}\sum_{|n|>j/4}\langle n\rangle^{-2}\le Cj^{-1}`$. $`\square`$

### 1.2. The typical set

Let $`c_G=𝔼_{\mu_{\theta,L}}G`$ for $`G\in𝔊_m`$. For an interval $`I`$ of frequencies with length $`|I|`$ and $`\frac\lambda2\le|k|\le2\lambda`$ on $`I`$, $`\lambda\geq 1`$, the kernel of $`S(s)P_I`$ has $`L^2`$ norm $`\le C|I|^{1/2}`$ (if $`|I|\ge L^{-1}`$).

**Lemma 1.2.** *Let $`𝔊^*`$ be a set of at most $`\theta^{C}`$ functions $`G\in𝔊_m`$, $`m\le8p`$. For every $`B`$ the following holds with probability $`\ge1-C_B\theta^{-B}`$, for all $`t\in[0,T]`$, $`|s|\le\theta`$, $`x\in𝕋_L`$, $`G\in𝔊^*`$, with $`G(t)=G(u(t))`$:*

* *(T1) $`|S(s)P_IG(t)|\le|I|^{1/2}\lambda^{-1}𝔩`$ for all intervals $`I\subset\{\frac\lambda2\le|k|\le2\lambda\}`$ with $`|I|\ge1`$, $`\lambda\le\theta^2`$ (end points in $`L^{-1}ℤ`$); in particular $`|S(s)P_\lambda G(t)|\le C\lambda^{-1/2}𝔩`$; and $`|G(t)|+|S(s)P_{\le1}G(t)|\le𝔩`$;*
* *(T2) $`|P_{\le m}(G(t)-c_G)|\le(m+L^{-1})^{1/2}𝔩`$ for all dyadic $`m\in[\theta^{-1},1]`$; if two factors of $`G`$ live on $`|k|\ge g\ge1`$, the right side can be multiplied by $`g^{-1}`$; the same is true if every factor $`𝔪_i(D)u`$ of $`G`$ is replaced by $`S(s)𝔪_i(D)u`$, with the same $`s`$ for all factors, and $`c_G`$ by the expectation of the new function;*
* *(T3) for $`w_i=𝔪_i(D)u`$, $`i=1,2`$, with $`𝔪_i`$ supported in $`|k|\ge g\ge1`$, and dyadic $`m\in[\theta^{-1},g]`$: $`\big|P_{\le m}\big(S(s)w_1\overline{S(s)w_2}-𝔼[\cdot]\big)(t)\big|\le g^{-3/2}(m+L^{-1})^{1/2}𝔩`$; if $`𝔪_1=𝔪_2=`$ symbol of $`P_I`$, $`|I|\geq 1`$, the bound is $`g^{-1}(m+L^{-1})^{1/2}(|I|^{1/2}g^{-1})𝔩`$;*
* *(T4) $`|S(s)[w_0P_{>j}G](t)|\le g^{-1/2}j^{-1/2}𝔩`$ for the parts with frequencies in $`\{g\le|k|\le 8g\}`$, $`w_0,j`$ as in Lemma 1.1 (c), $`𝔪_0`$ supported in $`g\le|k|\le8g`$.*

*Proof.* For fixed $`s,t,x`$ all quantities are of the form $`\int KG`$ with $`K`$ as in Lemma 1.1, since the law of $`u(t)`$ is $`\mu_{\theta,L}`$; so their $`r`$-th moments are bounded by $`(r\log\theta)^{C}`$ times the claimed bound without $`𝔩`$. (For $`S(s)P_{\le1}G`$ use Lemma 1.1 (b), because the kernel of $`S(s)P_{\le1}`$ has an $`L^2`$ norm $`\le C`$, and $`|𝔼G|\le(\log\theta)^C`$. For (T3) with $`P_I`$: the gradient is $`2P_IS(-s)[K\,S(s)P_Iu]`$, and $`S(s)P_Iu(x)`$ has moments $`\le Cr^{1/2}|I|^{1/2}g^{-1}`$ by (1.5) of [C]; $`S(s)`$ is unitary on $`L^2`$. For the last statement of (T2): $`S(s)`$ commutes with $`𝒞`$ and is unitary on $`L^2`$, and by (1.5) of [C] $`S(s)𝔪_i(D)u(x)`$ has the same moment bounds as $`𝔪_i(D)u(x)`$; so the proof of Lemma 1.1 (b) applies without a change.) With $`r=B'(\log\theta)^{5/6}`$ Chebyshev's inequality gives a probability $`\le𝔩^{-r}(r\log\theta)^{Cr}\le\theta^{-B'/2}`$ for the failure at one point. A grid of $`\theta^{C}`$ points suffices, since only modes $`\le\theta^C`$ are involved. $`\square`$

((T4) and Lemma 1.1 (c) are not used below.) We take for $`𝔊^*`$ all products of at most $`8p`$ factors which occur below; the number of cut-off functions which we use is bounded by a power of $`\theta`$. The means $`c_G`$: for $`V=V_\theta(\Pi u)`$ we have $`|c_V-V_0|\le C\theta^{-1/4}+Ce^{-cL}\leq M^{-10}`$ by step (d) of the proof of Lemma 1 of [C] ($`L^{1/2}\theta^{-3/2}\leq\theta^{-1/4}`$).

**High modulations.** For a function $`F`$ on $`ℝ\times𝕋_L`$ let $`Q_{>\Omega}F=S(t)\,\chi(|D_t|>\Omega)\,S(-t)F`$ (smooth cut-off), $`Q_{\le\Omega}=1-Q_{>\Omega}`$.
*If $`u`$ satisfies (T1) and $`u_I=P_Iu`$, extended to $`t\notin[0,T]`$ by $`S(t-T)u_I(T)`$ and $`S(t)u_I(0)`$, then for all* $`\Omega\geq 1`$
```math
\|u_I\|_\infty+\|Q_{\le\Omega}u_I\|_\infty\le C|I|^{1/2}\lambda^{-1}𝔩,\qquad\|Q_{>\Omega}u_I\|_{L^\infty}\le C\Omega^{-1}|I|^{1/2}\lambda^{-1}𝔩\qquad (|t|\leq\tfrac12\theta).\qquad(1.1)
```
Indeed $`a(t)=S(-t)u_I(t)`$ is Lipschitz with $`\partial_ta=-iS(-t)P_I𝒩(u(t))1_{[0,T]}`$, and $`\chi(|D_t|>\Omega)a=\int\kappa_\Omega(t-t')\partial_ta(t')dt'`$ with $`\|\kappa_\Omega\|_{L^1}\le C\Omega^{-1}`$ and rapidly decreasing $`\kappa_\Omega`$. Hence $`Q_{>\Omega}u_I(t)=-i\int\kappa_\Omega(t-t')S(t-t')P_I𝒩(u(t'))dt'`$, and $`𝒩(u)`$ is a sum of functions from $`𝔊^*`$. The same for $`Q_{\le\Omega}`$ with $`\int\varphi_\Omega(t-t')S(t-t')u_I(t')dt'`$; and the same for the piece $`\{|k|\le1\}`$ of $`u`$, with $`1`$ in place of $`|I|^{1/2}\lambda^{-1}`$ (by the last part of (T1)). $`\square`$

### 1.3. The low modes are rarely small

**Lemma 1.3.** *Let $`C_0\ge1`$. With probability $`\ge1-\theta^{-1/2}`$: for all $`t\in[0,T]`$ and all intervals $`I\subset𝕋_L`$ of length* $`1`$
```math
\big|\{x\in I:\ |P_{\le n_1}u(t,x)|\le N^{-C_0}\}\big|\le CN^{-C_0}.\qquad\text{(T5)}
```

*Proof.* Let $`r=4N^{-C_0}`$. *Fixed time, measure $`\mu_L`$.* Under $`\mu_L`$ the field $`\varphi`$ is a Markov process in $`x`$. Let $`I'`$ be the interval of length 3 with the same centre, and $`b_\pm`$ the values of $`\varphi`$ at its end points. Given $`\varphi`$ outside $`I'`$, the law of $`\varphi`$ on $`I'`$ is that of the planar Brownian bridge from $`b_-`$ to $`b_+`$ with the density $`𝒵^{-1}\exp(-\int_{I'}\frac12|\varphi|^2+F(\varphi))`$. If $`|b_\pm|\le𝔩`$, then $`𝒵\ge e^{-C𝔩^{p+1}}`$. For the bridge the joint density of $`\varphi(y_1),\dots,\varphi(y_m)`$, $`y_1<\dots<y_m`$ in $`I`$, is $`\le Ce^{C𝔩^2}\prod_{i<m}h_{y_{i+1}-y_i}(\varphi(y_i),\varphi(y_{i+1}))`$ with the heat kernel $`h`$ of $`ℝ^2`$. As $`\int_{|z'|\le r}h_s(z,z')dz'\le\min(1,Cr^2/s)`$, the $`m`$-th moment of $`X=|\{x\in I:|\varphi(x)|\le r\}|`$ is at most $`e^{C𝔩^{p+1}}m!\,(Cr^2\log\frac1r)^m`$. With $`m=\lceil𝔩^{p+2}\rceil`$ we get $`ℙ(X\ge r\,|\,b_\pm)\le e^{C𝔩^{p+1}}(Cm\,r\log\tfrac1r)^m\le\theta^{-10}`$, because $`𝔩^{C}\le N^{1/2}`$ and $`𝔩\ge(\log\theta)^{10}`$. The event $`\sup|\varphi|>𝔩`$ has probability $`\le\theta^{-10}`$. *Transfer.* By Lemma 9 (a) of [C] $`\|\mu_{\theta,L}-\mu_L\|_{TV}\le CL^{1/2}\theta^{-3/2}\le\theta^{-9/10}`$. So the bound $`X\le r`$ holds for $`u(t)`$ and all unit intervals (it suffices to take $`10L`$ of them) at all times of a grid of $`N^{20C_0}`$ points with probability $`\ge1-\theta^{-1/2}`$. *All times.* By (T1) $`|P_{\le\lambda}(u(t)-u(t'))|\le C\lambda^{3/2}𝔩|t-t'|`$ and $`|P_{>\lambda}u|\le C\lambda^{-1/2}𝔩`$. So $`|P_{\le n_1}(u(t)-u(t'))|\le C|t-t'|^{1/4}𝔩`$, and $`|u-P_{\le n_1}u|\le Cn_1^{-1/2}𝔩`$ at the times of the grid (the modes $`\ge\theta^2`$ of $`u`$ evolve by a linear equation, and by (1.5) of [C] their sum is $`\le\theta^{-1/2}`$ at all times of the grid with probability $`\ge1-C_B\theta^{-B}`$); both are $`\le N^{-C_0}`$ for neighbours of the grid. (T5) holds with the same proof for $`𝖮u`$, defined in 2.3, in place of $`P_{\le n_1}u`$. $`\square`$

**Definition.** Let $`C_0=C_0(p)`$ be the number which is fixed in the proof of Lemma 3.5. A trajectory $`u`$ (solution of $`(\mathrm S_\theta)`$) is *typical* if $`\|u(0)\|\le\theta`$ and if (T1) to (T4) and (T5) with this $`C_0`$, for $`P_{\le n_1}u`$ and for $`𝖮u`$, hold for it. The probability of this is $`\ge1-2\theta^{-1/2}`$. (By (1.5) of [C] $`𝔼\|u(0)\|^r\le(CrL)^{r/2}`$, and $`L\le\theta^{1+\frac1{64}}`$; so $`ℙ(\|u(0)\|>\theta)\le C_B\theta^{-B}`$.)

---

## 2. Function spaces and one-vertex estimates

In Sections 2 to 7 all response waves have frequencies $`\le4\Lambda_6\le L`$. $`C_\epsilon M^{C\epsilon}\lesssim_+1`$ is used without comment.

### 2.1. Spaces
$`X`$ and $`X'`$ are the spaces of functions on $`ℝ\times𝕋_L`$ with the norms $`\|\langle D_t\rangle^{\pm\frac12+\epsilon}S(-t)F\|_{L^2_{tx}}`$ (+ for $`X`$, $`-`$ for $`X'`$; $`X^s`$ is the space with the exponent $`s`$ in place of $`\frac12+\epsilon`$), and also their restrictions to $`[0,T]`$. We use the following facts; the constants depend on $`T,\epsilon`$ and not on $`L\ge1`$:
```math
\|F\|_{L^\infty_tL^2_x}+\|F\|_{L^4_{tx}}\le C\|F\|_X,\quad\|S(t)e\|_X\le C\|e\|,\quad\|𝖣H\|_X\le C\|H\|_{X'},\quad\|1_{[0,T]}H\|_{X'}\le C\|H\|_{X'}\le C'\|H\|_{L^2_{tx}},\qquad(2.1)
```
```math
\|F\,H^{(\pm)}\|_{L^2_{tx}}\le Ck^{-1/2}\|F\|_X\|H\|_X\quad\text{if }F\text{ lives on }|n|\sim k,\ H\text{ on }|n|\le k/8,\ 1\le k\le4L,\qquad(2.2)
```
($`H^{(+)}=H,H^{(-)}=\bar H`$). The bounds of $`S(t)e`$ and of $`𝖣H`$ are clear in the variable $`a(t)=S(-t)F(t)`$: $`𝖣`$ becomes $`-i\int_0^t`$, which maps $`H^{-1/2+\epsilon}_t`$ into $`H_t^{1/2+\epsilon}`$ on $`[0,T]`$; and multiplication by $`1_{[0,T]}`$ is bounded on $`H^{s}(ℝ)`$ for $`|s|<\frac12`$. For the first bound in (2.1) and for (2.2) it is enough to take free waves, since $`F=\int e^{it\tau}S(t)a_\tau d\tau`$ with $`\int\|a_\tau\|d\tau\le C\|F\|_X`$. The square of the left side of (2.2) is then bounded by $`C\|F\|^2\|H\|^2`$ times $`L^{-1}`$ times the number of $`n\in L^{-1}ℤ`$ for which $`n^2\pm(n_0-n)^2`$ lies in a given unit interval, $`|n|\sim k`$; this number is $`\le C(L/k+1)`$. For $`L^4`$ the corresponding number is $`\le C(L+1)`$. The $`L^4`$ bound and (2.2) hold also with $`\|\cdot\|_{X^{1/2-2\epsilon}}`$ in place of $`\|\cdot\|_X`$ at the price of a factor $`M^{C\epsilon}`$ for functions with frequencies $`\le M^3`$ (decompose dyadically in the modulation $`\Omega`$; for $`\Omega\ge M^{10}`$ the $`L^2_{tx}`$ norm is $`\le\Omega^{-\frac12+2\epsilon}`$, which is stronger than the loss $`\Omega^{\frac14}M^{\frac34}`$ in Bernstein's inequality). (2.2) and Lemma 2.5 are used only for frequencies $`\le4L`$. In the same way (for modulations $`\ge M^{4B}`$ of $`H`$ we use only the $`L^2_{tx}`$ norms of $`F,H`$) we get for functions $`G`$ with $`|G|\le M^C`$
```math
\|F\mapsto P[GF]\|_{X\to X'}\lesssim_+\sup\Big\{\Big|\int_0^T\!\!\int GF\bar H\Big|:\ \|F\|_X\le1,\|H\|_X\le1\Big\}+M^{-B}.\qquad(2.3)
```

### 2.2. Non-resonant products
A *wave with amplitude* $`𝖺`$ is a function $`w`$ on $`ℝ\times𝕋_L`$ such that for all $`\Omega\ge1`$ we have $`|Q_{\le\Omega}w|\le𝖺`$ and $`|Q_{>\Omega}w|\le\Omega^{-1}𝖺`$ for $`|t|\le\frac12\theta`$, and $`|w|+|Q_{\le\Omega}w|\le\theta^C`$ for all $`t`$. By (1.1), and since $`\|u(t)\|=\|u(0)\|\le\theta`$ for a typical $`u`$ (this gives the bound for all $`t`$), $`u_I=P_Iu`$ is a wave with amplitude $`C|I|^{1/2}\lambda^{-1}𝔩`$, in particular $`u_y=P_yu`$ is a wave with amplitude $`Cy^{-1/2}𝔩`$; $`S(t)e`$, $`\|e\|_{H^1}\le\theta^C`$, is a wave with amplitude $`\sup_{|t|\le\theta/2}\|S(t)e\|_\infty`$.

**Lemma 2.1.** *Let $`G`$ be a product of $`m\le4p`$ waves $`w_i^{(\sigma_i)}`$ with amplitudes $`𝖺_i`$, whose Fourier supports in $`x`$ are $`K_i`$; let $`K,K'`$ be the supports of $`F,H\in X`$. If*
```math
|k'^2\mp k^2-\textstyle\sum_i\sigma_in_i^2|\ge\Omega\ge1\quad\text{for all }k\in K,\ k'\in K',\ n_i\in K_i\ \text{with }k'=\pm k+\sum_i\sigma_in_i,
```
*then $`\big|\int_0^T\int GF^{(\pm)}\bar H\,dxdt\big|\le C\,\Omega^{-1/2}\prod_i𝖺_i\,\|F\|_X\|H\|_X`$, up to an error $`\le\theta^{-B}\|F\|_X\|H\|_X`$ which will not be mentioned any more. If $`F=S(t)f`$, $`H=S(t)h`$ are free waves, $`\Omega^{-1/2}`$ can be replaced by $`\Omega^{-1}`$ and $`\|F\|_X\|H\|_X`$ by $`\sup_{t\inℝ}(1+|t|)^{-1}\int|F||H|dx`$. A Fourier multiplier of the partial products does no harm.*

*Proof.* The constant $`V_0`$ in $`S(t)`$ changes the sum of the time frequencies by at most $`CV_0`$; for $`\Omega\le C`$ the claim is trivial, so this can be neglected. Let $`c=(8p+8)^{-1}`$. Write $`w_i=Q_{\le c\Omega}w_i+Q_{>c\Omega}w_i`$, the same for $`F,H`$, and $`1_{[0,T]}=\varrho_\Omega+\varrho'_\Omega`$, where $`\varrho_\Omega`$ has time frequencies $`\le c\Omega`$, $`|\varrho_\Omega|\leq C`$, and $`\|\varrho'_\Omega\|_{L^1}\le C\Omega^{-1}`$, $`\|\varrho'_\Omega\|_{L^2}\leq C\Omega^{-1/2}`$. [For $`|t|\ge\frac12\theta`$ both functions are $`\le C_n|t|^{-n}`$ for every $`n`$, so this region contributes at most $`\theta^{-B}\|F\|_X\|H\|_X`$, which is negligible.] If all factors have low modulation the integral over $`ℝ\times𝕋_L`$ is zero, since the time frequencies can not add up to zero. Otherwise at least one factor is of the second kind: $`\|Q_{>c\Omega}F\|_{L^2_{tx}}\le C\Omega^{-1/2}\|F\|_X`$ (the same for $`H`$), a factor $`\Omega^{-1}`$ for $`w_i`$, and $`\Omega^{-1}`$ for $`\varrho'_\Omega`$ together with the $`L^\infty_tL^2_x`$ norms of $`F,H`$. For free waves only $`w_i`$ and $`\varrho'_\Omega`$ contribute, and $`\int(|\varrho_\Omega|+\Omega|\varrho'_\Omega|)(1+|t|)dt\le C`$. $`\square`$

If one of the factors of $`G`$ is a function $`Z\in X`$ instead of a wave with a sup bound, the same proof gives
```math
\Big|\int_0^T\!\!\int Z\,G\,F^{(\pm)}\bar H\Big|\le C\,\Omega^{-1/2}\prod𝖺_i\ \Big\{\|F\|_X\|ZH^{(\cdot)}\|_{L^2_{tx}}+\|H\|_X\|ZF^{(\cdot)}\|_{L^2_{tx}}+\|Z\|_X\|FH^{(\cdot)}\|_{L^2_{tx}}\Big\},\qquad(2.4)
```
where the $`L^2_{tx}`$ norms are to be taken for $`Z,F,H`$ and for their parts of low modulation; they are estimated by (2.1), (2.2). (For $`\varrho'_\Omega`$ use its $`L^2_t`$ norm and $`\|H\|_{L^\infty_tL^2}`$. If a multiplier $`𝔪(D)`$ with the kernel $`\kappa`$ acts on a partial product $`ZG_1`$, then $`\|𝔪(D)[ZG_1]F\|_{L^2}\le\int|\kappa(y)|\sup|G_1|\,\|Z(\cdot-y)F\|_{L^2}dy`$, and (2.1), (2.2) hold for the translates $`Z(\cdot-y)`$ with the same constants.)

**Remark 2.1a (partial products with a better bound).** In Section 6 there are partial products $`\rho`$ of $`G`$ which by (T2) or (T3) have a better sup bound $`𝖻`$ than the product of the amplitudes. The gain of Lemma 2.1 can be combined with $`𝖻`$:
*(i)* Let $`j_0\le1`$ and $`\rho=P_{j_0}R`$ with a product $`R`$ of at most $`p`$ waves $`u_{y_i}`$ of a typical trajectory (extended to $`t\notin[0,T]`$ by free waves as in (1.1)), all $`y_i\le M^{-c''}\Omega^{1/2}`$, $`M^{3c''}\le\Omega\le M^{10}`$. The bound $`𝖻=Cj_0^{1/2}𝔩`$ of (T2) holds for all functions $`P_{j_0}G`$, $`G\in𝔊^*`$, also for the extended trajectory, $`|t|\le\frac12\theta`$ (larger $`|t|`$ are negligible as in the proof of Lemma 2.1). By the equation of $`u`$ we have $`\partial_tR=R_1+r_1`$, where $`R_1`$ is the sum of the products in which one factor $`u_{y_i}`$ is replaced by $`i(\partial_x^2-V_0)u_{y_i}`$, i.e. by $`CM^{-2c''}\Omega`$ times a function of the same kind, and $`r_1`$ is the sum of the products in which one factor $`u_{y_i}`$ is replaced by $`-i1_{[0,T]}P_{y_i}𝒩(u)`$; these products belong to $`𝔊^*`$. We treat $`R_1`$ in the same way (but not $`r_1`$), and so on: $`\partial_tR_{l-1}=R_l+r_l`$, $`l\le n`$. The multiplier $`\chi(|D_t|>c\Omega)(\partial_t)^{-l}`$ has a kernel with an $`L^1`$ norm $`\le C_l\Omega^{-l}`$. So the part of $`\rho`$ with time frequencies $`\ge c\Omega`$ is at most
```math
C_n\sum_{l=1}^n\Omega^{-l}\sup|P_{j_0}r_l|+C_n\Omega^{-n}\sup|P_{j_0}R_n|\le C_n\sum_{l=1}^n\Omega^{-l}(M^{-2c''}\Omega)^{l-1}𝖻+C_nM^{-2nc''}𝖻\le C\,\Omega^{-1}𝖻\qquad(n=n(c'')).
```
So $`\rho`$ is one factor with the sup bound $`C𝖻`$, its time frequencies are $`\le c\Omega`$ up to a part which is $`\le C\Omega^{-1}𝖻`$, and the proof of Lemma 2.1 applies. (If $`\Omega\le M^{3c''}`$ no gain is needed.) If one of the waves has a frequency $`y\ge M^{-c''}\Omega^{1/2}\ge M^{c''/2}`$, then there are two of them which are $`\ge cM^{-c''}\Omega^{1/2}`$, because $`j_0\le1`$; this is the second alternative in (6.3) with a loss $`M^{Cc''}`$. For $`j_0\ge1`$ this remark is not needed for $`𝖻=j_0^{-1/2}𝔩`$: the largest wave in $`R`$ has a frequency $`\ge cj_0`$, so already the product of the amplitudes is $`\lesssim_+j_0^{-1/2}`$, and Lemma 2.1 itself is enough.
*(ii)* Let $`\rho=P_{j_0}(w_1\bar w_2-𝔼[w_1\bar w_2])`$, $`w_i=𝔪_i(D)u`$ with frequencies $`\ge g`$, and suppose $`|k^2-l^2|\ge\Omega`$ for all frequencies $`k,l`$ of $`w_1,w_2`$ with $`|k-l|\sim j_0`$. By (1.1) the part of $`\rho`$ with time frequencies $`\le c\Omega`$ is $`\lesssim_+\Omega^{-1}g^{-1}`$, since for the parts of $`w_1,w_2`$ of low modulation it vanishes; the other part is $`\le C𝖻`$. If the low modulation parts of all other factors together have time frequencies $`\le\frac c2\Omega`$, the integral is $`\lesssim_+(\Omega^{-1/2}𝖻+\Omega^{-1}g^{-1})`$ times the other factors.

### 2.3. The potential of a typical trajectory
Let $`𝒩^\flat(w)=P^\flat[f^\flat(P^\flat w)-V_0P^\flat w]`$, where $`P^\flat`$ has a smooth symbol which is $`1`$ for $`|k|\le\Lambda_6`$ and $`0`$ for $`|k|\ge\Lambda_6+1`$, and $`f^\flat=e^{s'\Delta}f_\theta`$ with $`0\le s'\le C\Lambda_6^{-1}`$ (see (6.1)). $`A^\flat_w=D𝒩^\flat(w)`$. *Everything in this section is also true for $`A_u`$ itself ($`P^\flat`$ replaced by $`\Pi`$) and all $`k,k'\le M^3`$.*

**Lemma 2.2.** *Let $`u`$ be typical, $`k,k'\ge n_1`$ dyadic, $`\bar k=\max(k,k')`$, $`\underline k=\min(k,k')`$. Then, as operators $`X\to X'`$,*
```math
\|P_{k'}A^\flat_uP_k\|\lesssim_+\begin{cases}k^{-1/4}&\text{if }\frac k8\le k'\le8k,\\ \bar k^{-1/2}\underline k^{-1/2}&\text{otherwise.}\end{cases}\qquad(2.5)
```
*For functions $`F`$ with frequencies $`\le2n_1`$ and $`k\ge16n_1`$: $`\|P_kA^\flat_uF\|_{L^2_{tx}}\lesssim_+k^{-1/2}\|F\|_{L^2_{tx}}`$, $`\|P_{\le2n_1}A^\flat_uP_kF'\|_{L^2_{tx}}\lesssim_+k^{-1/2}\|F'\|_{L^2_{tx}}`$; and $`\|A^\flat_uF\|_{L^2_{tx}}\lesssim_+\|F\|_{L^2_{tx}}`$ for all $`F`$.*

*Proof.* $`A^\flat_uF=P^\flat[(V^\flat-V_0)P^\flat F+U^\flat\overline{P^\flat F}]`$ with polynomials $`V^\flat,U^\flat`$ in $`P^\flat u`$. The last line follows from the amplitudes: a product which transfers a frequency $`\geq k/2`$ contains a wave with $`y\ge k/(8p)`$.

*First case, $`V`$-part.* The mean of $`V^\flat(P^\flat u)`$ differs from $`V_0`$ by at most $`C\Lambda_6^{-1/2}`$, because $`𝔼|\Pi u-P^\flat u|^2\le C\Lambda_6^{-1}`$ by (1.5) of [C], $`|V^\flat-V_\theta|(z)\le C\Lambda_6^{-1}(1+|z|)^p`$ and $`|c_V-V_0|\le M^{-10}`$; and $`\Lambda_6^{-1/2}\le Ck^{-1/4}`$. By (T2) the part of $`V^\flat-V_0`$ with frequencies $`\le k^{-1/2}`$ is $`\lesssim_+k^{-1/4}`$. Consider the part with frequencies $`|j|\sim j_0`$, $`k^{-1/2}\le j_0\le20k`$, dyadic, and expand it in products of waves $`u_{y_i}`$, $`y_1\ge y_2\ge\dots`$. Let $`c=(100p)^{-2}`$. (i) If $`y_1^2\le ckj_0`$, then $`|k'^2-k^2|=|j||k+k'|\ge kj_0/4`$ (the case $`k'\approx-k`$ would need $`|j|\approx2k`$, hence $`y_1\ge k/(2p)`$ and $`y_1^2>ckj_0`$), and $`\sum n_i^2\le kj_0/100`$. Lemma 2.1 gives $`\lesssim_+(kj_0)^{-1/2}`$. (ii) If $`y_1^2>ckj_0`$ and $`j_0\le y_1/(8p)`$, then also $`y_2\ge y_1/(8p)`$ and the amplitude is $`\lesssim_+y_1^{-1}\lesssim(kj_0)^{-1/2}`$. (iii) If $`y_1^2>ckj_0`$ and $`j_0>y_1/(8p)`$, then $`j_0\geq c'k`$ and $`y_1\ge c'k`$, and the amplitude is $`\lesssim_+k^{-1/2}`$. The sum over $`j_0`$ is $`\lesssim_+k^{-1/4}`$. *$`U`$-part.* The phase is $`k'^2+k^2-\sum\sigma_in_i^2`$. If all $`y_i\le k/(100p)`$, it is $`\ge k^2/2`$; otherwise the amplitude is $`\lesssim_+k^{-1/2}`$.

*Second case.* Then $`y_1\ge\bar k/(8p)`$. If $`y_2\ge\underline k/(100p)`$, the amplitude is $`\lesssim_+\bar k^{-1/2}\underline k^{-1/2}`$. If all other waves are $`\le\underline k/(100p)`$, let $`r`$ be the sum of their (signed) frequencies, $`|r|\le\underline k/50`$, and let $`k'=\pm k+\sigma_1n_1+r`$. The phase has a modulus $`\ge\bar k^2/2`$ if $`F`$ is conjugated and $`\sigma_1=-1`$, and also if $`F`$ is not conjugated and either $`k'=\bar k,\sigma_1=-1`$ or $`k=\bar k,\sigma_1=+1`$ (then $`n_1\approx\bar k`$ and two squares of this size add up). In the other cases: for $`\sigma_1=+1`$ and $`k'=\bar k`$ we have $`k'^2\mp k^2-(k'\mp k-r)^2=\pm2kk'-(1\pm1)k^2+2(k'\mp k)r-r^2`$, whose modulus is $`\ge\bar k\underline k/4`$ (here $`k,k'`$ are the frequencies themselves; the larger one is at least $`4`$ times the other one, and $`|r|`$ is at most $`\frac1{25}`$ of the smaller one; with $`\bar k,\underline k`$ the dyadic numbers, the constants $`\frac12`$ of this proof have to be replaced by $`\frac15`$); the case $`k=\bar k`$ is the same with $`k,k'`$ exchanged (for $`F`$ not conjugated this exchanges the two values of $`\sigma_1`$). Lemma 2.1 gives $`\lesssim_+\bar k^{-1/2}(\bar k\underline k)^{-1/2}`$. $`\square`$

**The slaved low modes.** Let $`\pi_1`$ be the smooth multiplier with $`\pi_1^2=1-𝖮`$, where $`𝖮`$ has a symbol that is $`1`$ for $`|k|\le n_1`$ and $`0`$ for $`|k|\ge2n_1`$. Let $`J_1=\lceil Tn_1^6\rceil`$, $`𝗍_j=jT/J_1`$, and
```math
𝖪 H(t)=-i\int_{𝗍_j}^tS(t-s)𝖮H(s)ds\quad(𝗍_j\le t<𝗍_{j+1}),\qquad𝖦=\pi_1^2𝖣+𝖪.
```
$`𝖦^*`$, the adjoint for $`\langle\!\langle\cdot,\cdot\rangle\!\rangle`$, is $`𝖣^*\pi_1^2+𝖪^*`$ with $`𝖣^*H(s)=i\int_s^TS(s-t)H(t)dt`$ and $`𝖪^*H(s)=i\int_s^{𝗍_{j+1}}S(s-t)𝖮H(t)dt`$ for $`𝗍_j\le s<𝗍_{j+1}`$. It has the same bounds as $`𝖦`$. We have
```math
\|𝖪H\|_{L^\infty_tL^2_x}\le Cn_1^{-3}\|𝖮H\|_{L^2_{tx}}.\qquad(2.6)
```
A *state* is a function $`F=F_{\rm hi}+F_L`$ with $`F_{\rm hi}\in X`$, frequencies $`\ge n_1`$, and $`F_L\in L^\infty_tL^2_x`$, frequencies $`\le2n_1`$. $`𝖦H`$ is a state with $`F_{\rm hi}=\pi_1^2𝖣H`$, $`F_L=𝖪H`$.

**Weights.** Let $`c_5=C_6c''`$ with a large constant $`C_6=C_6(p)`$ (still $`c_5\ll c`$), $`B_*=1/c''`$, and for $`k\ge n_1`$
```math
w(k)=\min\Big\{\Big(\frac Mk\Big)^{B_*},M^{\frac12-c_5}k^{\frac12}\Big\}\ (k\le M),\qquad w(k)=\min\Big\{\Big(\frac kM\Big)^{B_*},(kM)^{\frac12-c_5}\Big\}\ (k\ge M).\qquad(2.7)
```
So $`w=1`$ at $`M`$, $`w(k)=M^{\frac12-c_5}k^{\frac12}`$ for $`k\le M_-`$ and $`w(k)=(kM)^{\frac12-c_5}`$ for $`k\ge M_+`$. Let
```math
\|F\|_{𝒲_+}=\sum_kw(k)\|P_kF_{\rm hi}\|_X+M^{\frac12-c_5}n_1^2\|F_L\|_{L^\infty L^2},\qquad\|F\|_{𝒲_-}=\sum_kw(k)^{-1}\|P_kF_{\rm hi}\|_X+M^{-\frac12+c_5}n_1\|F_L\|_{L^\infty L^2},\qquad(2.8)
```
and $`\|F\|_{𝒳}=\|F_{\rm hi}\|_X+n_1\|F_L\|_{L^\infty L^2}`$.

**Lemma 2.3.** *For typical $`u`$ the operators $`𝖦A^\flat_u`$ and $`𝖦^*A^\flat_u`$ have norms $`\le M^{-c_5/2}`$ on $`𝒲_+`$, on $`𝒲_-`$ and on $`𝒳`$. So $`𝖱=(1-𝖦A_u^\flat)^{-1}`$ and $`𝖱_*=(1-𝖦^*A^\flat_u)^{-1}`$ have norms $`\le2`$, and are given by Neumann series.*

*Proof.* For $`k\sim k'`$ the weights differ by a constant and (2.5) gives $`\lesssim_+n_1^{-1/4}`$. Let $`k'\ge8k`$. We need $`w(k')w(k)^{-1}(kk')^{-1/2}\lesssim M^{-c_5}`$ and $`w(k)w(k')^{-1}(kk')^{-1/2}\lesssim M^{-c_5}`$ (transitions up and down in $`𝒲_+`$; for $`𝒲_-`$ the two conditions are exchanged). If $`k'\le M`$: $`w(k')\le M^{\frac12-c_5}k'^{\frac12}`$, and either $`w(k)=M^{\frac12-c_5}k^{\frac12}`$, the first product being $`\le k^{-1}`$, or $`w(k)=(M/k)^{B_*}\ge w(k')`$, the first product being $`\le(kk')^{-1/2}`$. The second: $`w(k)\le M^{\frac12-c_5}k^{\frac12}`$, and $`w(k')=M^{\frac12-c_5}k'^{\frac12}`$ gives $`\le k'^{-1}`$, $`w(k')=(M/k')^{B_*}`$ gives $`\le M^{\frac12-c_5}k'^{-\frac12}(k'/M)^{B_*}\le M^{-c_5}`$. If $`k\le M\le k'`$: $`w(k')\le(k'M)^{\frac12-c_5}`$ and the first product is $`\le M^{\frac12-c_5}k^{-\frac12}w(k)^{-1}\le M^{-c_5}`$ in both cases for $`w(k)`$; the second is $`\le M^{\frac12-c_5}k'^{-\frac12}\le M^{-c_5}`$. If $`k\ge M`$: the first is $`\le M^{\frac12-c_5}k^{-\frac12}w(k)^{-1}\leq M^{-c_5}`$, and the second is $`\le(kk')^{-1/2}`$ as $`w(k)\le w(k')`$. (All up to constants depending on $`c''`$.) *Low modes.* By Lemma 2.2 and (2.6) the transitions $`F_L\to k`$ cost $`k^{-1/2}`$ ($`k\ge16n_1`$) or $`1`$, the transitions $`k\to F_L`$ cost $`n_1^{-3}k^{-1/2}`$ or $`n_1^{-3}`$, and $`F_L\to F_L`$ costs $`n_1^{-3}`$. In $`𝒲_+`$: $`w(k)k^{-\frac12}/(M^{\frac12-c_5}n_1^2)\lesssim n_1^{-2}`$ (and $`\lesssim n_1^{-3/2}`$ for $`k\le16n_1`$); $`M^{\frac12-c_5}n_1^2n_1^{-3}k^{-\frac12}/w(k)\lesssim n_1^{-1}`$ (for $`k\geq M_-`$ one has $`M^{1/2-c_5}k^{-1/2}\lesssim M^{-c_5/2}`$; for $`k\le16n_1`$ the bound is $`n_1^{-3/2}`$). In $`𝒲_-`$: $`k^{-\frac12}w(k)^{-1}M^{\frac12-c_5}n_1^{-1}\lesssim n_1^{-1}`$, and $`M^{-\frac12+c_5}n_1\,w(k)n_1^{-3}k^{-\frac12}\lesssim n_1^{-2}`$ (with $`n_1^{-3/2}`$ for $`k\le16n_1`$). As $`c''\ll c_5\ll b`$, everything is $`\le M^{-c_5/2}`$ up to factors $`M^{Cc''}`$ which are absorbed by the choice of $`C_6`$. The statement for $`𝒳`$ is clear. $`\square`$

### 2.4. Hilbert-Schmidt norms
Let $`E`$ be a finite dimensional Hilbert space. A linear map $`F:E\to`$ states is called an $`E`$-state. For a class $`𝖼`$ of frequencies we write $`\|F\|_{{\rm op},𝖼}`$ and $`\|F\|_{{\rm HS},𝖼}`$ for the operator norm and the Hilbert-Schmidt norm of $`e\mapsto P_{𝖼}F_e`$ into $`X`$; for the slaved part $`F_L`$ we take $`\sup_t\|F_L(t)\|_{E\to L^2_x}`$ in the operator or Hilbert-Schmidt norm.

**Lemma 2.4.** *(h1) Let $`K,K'`$ be sets of frequencies $`\le M^3`$ with $`|k-k'|\ge J_0\ge1`$ for all $`k\in K,k'\in K'`$. The Hilbert-Schmidt norm of $`F\mapsto P_{K'}[G\,(P_KF)^{(\pm)}]`$ from $`X`$ to $`X'`$ is $`\lesssim_+(J_0^{-1/2}+L^{-1/2})\|G\|_{L^2_{tx}}`$.*

*(h2) Let $`F,H`$ be $`E`$- and $`E'`$-states with $`\sup_t\|F(t)\|_{E\to L^2}\le\kappa_1`$, $`\sup_t\|H(t)\|_{E'\to L^2}\le\kappa_2`$, and let $`F`$ have only frequencies $`\le n`$, $`n\geq 1`$. Then the bilinear form $`\int_0^T\int GF_e\bar H_{e'}`$ on $`E\times E'`$ has a Hilbert-Schmidt norm $`\le C\kappa_1\kappa_2n^{1/2}\int_0^T\|G(t)\|_{L^2}dt`$, and $`e\mapsto GF_e`$ has the Hilbert-Schmidt norm $`\le C\kappa_1n^{1/2}\|G\|_{L^2_{tx}}`$ into $`L^2_{tx}`$.*

*(h3) Let $`F,H`$ be $`E`$- and $`E'`$-states of the form $`S(t)f+𝖣H_1`$ or $`S(t)f+𝖣^*H_1`$ with $`\|f\|+\|H_1\|_{L^2_{tx}}\le\kappa^1(F)`$ in the operator norm (the same for $`H`$), with frequencies $`\le n`$. Let $`G`$ be a product of waves with amplitudes $`𝖺_i`$ and possibly of one factor $`Z'`$ with $`\|Z'(t)\|\le𝖺_0`$, $`\|Q_{>\Omega}Z'\|_{L^2_{tx}}\le\Omega^{-1}𝖺_0`$; suppose that the phase condition of Lemma 2.1 holds with $`\Omega\ge1`$. Then the bilinear form $`\int_0^T\int GF_e^{(\pm)}\bar H_{e'}`$ has a Hilbert-Schmidt norm $`\le Cn^{1/2}\Omega^{-1}\kappa^1(F)\kappa^1(H)\,𝗀`$, where $`𝗀=𝖺_0\prod𝖺_i`$ if there is a factor $`Z'`$, and $`𝗀=R^{1/2}\prod𝖺_i`$ if the waves $`F_e`$ live in an interval of length $`R\ge nM^{c''}/\Omega`$ (then their parts of low and of high modulation do so, too, up to tails).*

*Proof.* (h1) In the variables (frequency, modulation) the square of the norm is
```math
\frac CL\sum_{k,j}\iint|\hat G(\sigma,j)|^2\langle\tau\rangle^{-1-2\epsilon}\langle\sigma\pm\tau+k'^2\mp k^2\rangle^{-1+2\epsilon}d\tau d\sigma,\qquad k'=\pm k+j,\ k\in K,k'\in K'.
```
For fixed $`j`$ the derivative of $`k'^2\mp k^2`$ with respect to $`k`$ is $`\pm2(k'-k)`$ for the upper and $`2(k-k')`$ for the lower sign, so its modulus is $`\ge2J_0`$, and it changes its sign at most once. So for fixed $`j,\sigma,\tau`$ the sum over $`k\in L^{-1}ℤ`$, $`|k|\le M^3`$, is $`\lesssim_+1+L/J_0`$. (h2) For fixed $`t`$ the Hilbert-Schmidt norm of $`G(t)P_{\le n}`$ on $`L^2`$ is $`\le Cn^{1/2}\|G(t)\|`$, because its kernel is $`G(t,x)K_n(x-y)`$ with $`\|K_n\|_{L^2}\le Cn^{1/2}`$. (h3) As in Lemma 2.1 one of the factors has a modulation $`\ge c\Omega`$ or the time cut-off is replaced by $`\varrho'_\Omega`$. $`\|Q_{>c\Omega}F\|_{E\to L^2_{tx}}\le C\Omega^{-1}\kappa^1(F)`$, and $`e'\mapsto GH_{e'}`$ has by (h2) the Hilbert-Schmidt norm $`\le Cn^{1/2}\kappa^1(H)𝗀`$ into $`L^2_{tx}`$. The other cases follow directly from (h2), with $`\|\varrho'_\Omega\|_{L^1}\le C\Omega^{-1}`$. $`\square`$

### 2.5. Localisation
*For $`|t|\le T+1`$, $`1\le\lambda\le\theta`$ and every interval $`I`$: if $`g`$ lives in $`I`$, then $`S(t)P_{\le\lambda}g`$ lives in the $`C\lambda M^{c''}`$-neighbourhood of $`I`$ up to an error whose size at the distance $`r\ge C\lambda M^{c''}`$ is $`\le M^{-B}(\lambda/r)^{B}\|g\|`$.* (2.9)
This is seen from the kernel (non-stationary phase). The multiplier $`P^\flat`$ and all smooth multipliers which we use have kernels which decrease faster than every power on the scale $`1`$ or on the scale $`1/m`$ of their transition region, $`m\ge M^{-1}`$. Therefore we can multiply waves with frequencies $`\le\lambda`$ by cut-off functions $`\chi((x-x_0)/R)`$, $`R\ge\lambda M^{c''}`$, without changing the estimates of this section: such a cut-off function $`\chi_R`$ commutes with $`i\partial_t+\partial_x^2`$ up to $`2\chi_R'\partial_x+\chi_R''=O(M^{-c''})`$. In particular, if $`u`$ is typical and $`R\ge\max(\lambda,M)M^{c''}`$, then
```math
\|\chi_Ru_\lambda\|_X\lesssim_+R^{1/2}\lambda^{-1/2},\qquad\|\chi_Ru_I\|_X\lesssim_+R^{1/2}|I|^{1/2}\lambda^{-1}.\qquad(2.10)
```

**Lemma 2.5 (local smoothing).** *If $`F\in X`$ has frequencies $`\sim\lambda`$, $`1\le\lambda\le4L`$, then $`\|F\|_{L^2([0,T]\times I)}\le C(|I|/\lambda)^{1/2}\|F\|_X`$ for all intervals $`I`$, $`1\le|I|\le\lambda`$.* (Free waves cross $`I`$ in the time $`|I|/\lambda`$; the proof is the counting argument of (2.2).) $`\square`$

**Lemma 2.6 (truth waves are locally close to free waves).** *Let $`u`$ be typical, $`M_-\le g\le M^3`$, and let $`I`$ be an interval in $`\{\frac g2\le|k|\le2g\}`$ with $`W\le|I|\le M`$. For all $`s,t\in[0,T]`$ and all intervals $`Q'`$ of length* $`M`$
```math
\|u_I(s)-S(s-t)u_I(t)\|_{L^2(Q')}\lesssim_+M^{\frac12}\,|I|^{\frac12}g^{-1}\big(g^{-\frac14}+W^{-\frac12}\big).\qquad(2.11)
```
*Consequently $`\|h_g(s)-S(s-t)h_g(t)\|_{L^2(Q')}\lesssim_+M^{\frac12}g^{-\frac12}(g^{-\frac14}+W^{-\frac12})`$ for $`h_g=P_gu`$ and for $`h_g=P_g(1-P^\flat)u`$. Moreover $`\|\chi_R(u_I-S(t)u_I(0))\|_X\lesssim_+R^{\frac12}aM^{-\frac14}`$ for $`|I|=W`$, $`g\le M_+`$, $`R\ge M^{1+2c''}`$.*

*Proof.* Let $`\eta\in L^2(Q')`$, $`\|\eta\|=1`$. $`H(s')=S(s'-s)P_I\eta`$ is a free wave, and since $`|I|\le M`$ it lives in an interval of length $`\lesssim_+M`$ which moves with the time; so $`\int|H(s')|dx\lesssim_+M^{1/2}(1+|s'|)^{1/2}`$, which is enough for Lemma 2.1. We have to estimate $`\int_t^s\int𝒩(u)\bar H\,dxds'`$ (Lemma 2.1 holds for every interval $`[t,s]\subset[0,T]`$ in place of $`[0,T]`$). $`P_I𝒩(u)`$ is a sum of products of waves, one of which, $`u_{y_1}`$, has $`y_1\ge g/(8p)`$. *(i) There is a second wave with $`y_2\ge cg`$, $`c=(100p)^{-2}`$:* the amplitude is $`\lesssim_+g^{-1}\le|I|^{1/2}g^{-1}W^{-1/2}`$. *(ii) All others are $`\le cg`$ and $`u_{y_1}`$ is unconjugated.* Then the product is $`R\,u_{y_1}`$, where, up to terms of the kind (i) and up to $`O(M^{-10})`$, $`R`$ is a part of $`V-V_0`$. If $`R`$ has frequencies $`|j|\sim j_0`$, then $`u_{y_1}`$ can be restricted to a window of length $`C\max(|I|,j_0)`$ and has the amplitude $`\lesssim_+\max(|I|,j_0)^{1/2}g^{-1}`$. For $`j_0\le g^{-1/2}`$ we use $`|R|\lesssim_+g^{-1/4}`$ from (T2) (all such $`j`$ together). For $`j_0>g^{-1/2}`$: if there are two waves with $`y^2\ge cgj_0`$ in $`R`$, the amplitude of $`R`$ is $`\lesssim_+(gj_0)^{-1/2}\le g^{-1/4}`$ and also $`\lesssim_+(gj_0)^{-1/2}\le j_0^{-1/2}g^{-1/4}`$ for $`j_0\ge1`$. If there is no such wave the phase is $`\ge gj_0/5`$ and Lemma 2.1 for free $`H`$ gives the gain $`(gj_0)^{-1}`$ in addition to the amplitude $`\min(1,j_0^{-1/2})`$ of $`R`$. (Let exactly one wave of $`R`$ have $`y^2\ge cgj_0`$. If $`y\le8p(cgj_0)^{1/2}`$, the bound of the phase is still true, because $`c=(100p)^{-2}`$. If $`y>8p(cgj_0)^{1/2}`$, then $`j_0\ge y/8\ge p(cgj_0)^{1/2}`$, hence $`j_0\ge p^2cg`$ and $`y\ge8p^2cg\ge cg`$; this is the case (i).) In all cases the amplitude times the gain is $`\lesssim_+|I|^{1/2}g^{-1}g^{-1/4}`$. *(iii) All others are $`\le cg`$ and $`u_{y_1}`$ is conjugated:* the phase is $`\ge g^2/10`$, the gain $`Cg^{-2}`$. This proves (2.11). The second statement follows by summing over a partition of $`\{|k|\sim g\}`$ into intervals of length $`M`$ (the pieces are almost orthogonal in $`L^2(Q')`$; the number of pieces is $`\sim g/M`$ for $`g\geq M`$). For the last one let $`\chi_{2R}=1`$ on $`\mathrm{supp}\,\chi_R`$ and $`D=u_I-S(t)u_I(0)`$. $`\chi_RD`$ vanishes at $`t=0`$ and solves the equation with the right side $`\chi_RP_I𝒩(u)+2\chi_R'\partial_xD+\chi_R''D`$. By (2.11), applied to at most $`CR/M`$ intervals $`Q'`$, the last two terms are $`\lesssim_+R^{-1}g\cdot R^{\frac12}W^{\frac12}g^{-1}M^{-\frac14}=\frac MR\,R^{\frac12}aM^{-\frac14}`$ in $`L^2_{tx}`$. By (2.10) the products in (ii) are potentials acting on $`\chi_{2R}u_{I'}\in X`$, and Lemma 2.1 is applied with $`F=\chi_{2R}u_{I'}`$, $`H\in X`$, which gives the gain $`(gj_0)^{-1/2}`$; for $`j_0\ge W`$ this is multiplied by $`\|\chi_{2R}u_{I'}\|_X\lesssim_+R^{1/2}j_0^{1/2}M^{-1}`$ and by $`j_0^{-1/2}`$. $`\square`$

---

Next part: [`NOTE-NON-DEGENERACY-ODD-POWERS-2.md`](NOTE-NON-DEGENERACY-ODD-POWERS-2.md) (Sections 3 to 6).
