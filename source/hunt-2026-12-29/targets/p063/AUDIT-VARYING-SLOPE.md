*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The findings F1 to F4 are carried out in `NOTE-VARYING-SLOPE.md`. sha256 of the original report: 983a63cf490b6040c2fc78e2a2cf64c75f7a7c56ca6055804338a85fbce1b561; only names of files and references to internal documents are changed here.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of `NOTE-VARYING-SLOPE.md`

Object: the first version of `NOTE-VARYING-SLOPE.md`, 43428 bytes, sha256
`09aea4da54bc6073e662a80b58d4d94f648dab35600e0997e05d3e2dffb21630` (checked before and after the audit).
Audit of 30 December 2026 by an AI agent. No human has checked this report.

## 1. Verdict

**Whole text: VALID WITH MINOR FIXES.** Theorem 1 is correct, and its proof in Sections 0-8 is complete as it stands. I found no
error and no gap in three complete line-by-line passes, and I proved the critical step again by a different argument (Section 5
below). The fixes concern only the credit (header, Sections 10 and 11).

**The theorem is not new.** The equivalence of (i), (ii), (iii), for $`\alpha\in C^1`$ and under the same hypothesis (H), is Theorem 1.1
of Z. Wang, Hexagon 2612.09441, already in version 1 of 27 December 2026. The object should be presented as an independent second
proof of that theorem by a different method.

| Item | Verdict |
|---|---|
| Section 0: (0.1), definitions | VALID |
| Section 1: (iv) ⟹ (i), (ii) | VALID |
| Section 2: (i) ⟹ (iii), (ii) ⟹ (iii) | VALID |
| Section 3: (3.1), Lemma 1 | VALID |
| Section 4: (4.1), (4.2), Lemma 2, (P1)-(P3) | VALID |
| Section 5: (5.1)-(5.3), Lemma 3 | VALID |
| Section 6: (6.1)-(6.5), tightness, Lemma 4 | VALID |
| Lemma 5 | VALID |
| Lemma 6 | VALID |
| Proposition 7 | VALID |
| Section 8: (8.1), (iii) ⟹ (iv) | VALID |
| **Theorem 1** | **VALID** |
| Example in 9.1 | VALID |
| Remark 9.2 | VALID |
| Sections 10, 11 and header (scope, credit) | VALID WITH MINOR FIXES |
| **Whole text** | **VALID WITH MINOR FIXES** |

## 2. Findings

**F1. Header, Section 10 (first item), Section 11 ("I know of no source ..."): the theorem and the type of example are already in a
preprint.** *Must be corrected before the text is used; no effect on the mathematics.*

Section 11 says that no source is known for Theorem 1 for $`C^1`$ curves and $`L^2`$ weights or for Example 9.1. Wang's Theorem 1.1 is the
equivalence of (i), (ii), (iii) for $`C^1`$ curves. It is stated for a smooth weight, its proof covers bounded measurable weights, and
the step to $`L^2`$ weights is one line, (3.1) of the object. Wang's Theorem 1.3 contains a smooth curve $`\alpha_-`$ that agrees on no set of positive
measure with an affine function or with a curve from (iii), and for which decay and compactness fail. This is the statement of
Example 9.1, and more. The object says openly that it received the statement as a claim of this preprint and did not open it. So the
present wording is out of date, not unfair. The label "SOLVED-CLAIM" should go.

Corrected text for the header:

> **Status.** The equivalence of (i), (ii) and (iii) is Theorem 1.1 of Z. Wang, *Compactness of bilinear averages along smooth
> curves*, Hexagon 2612.09441 (version 1 of 27 December 2026, not refereed). This text gives a second proof by a different method; its
> author knew the statement but not the proof. Statement (iv) and weights in $`L^2`$ are added.

Corrected text for Section 11 (instead of the items "The statement was given to me ..." and "I know of no source ..."):

> *Z. Wang, Hexagon 2612.09441 (v1 of 27 December 2026, v2 of 30 December 2026; not refereed).* Theorem 1.1 there is the equivalence of
> (i), (ii), (iii) for $`\alpha\in C^1`$ under (H), with a weight in $`C_c^\infty`$; the proof covers bounded measurable weights. The statement of
> Theorem 1 was taken from there. The proof there is different: two applications of the Cauchy-Schwarz inequality, a fourfold integral, and
> an additive lemma which shows that the Jacobian of the fourfold change of variables vanishes only on a null set. The last step is the same in
> both texts: the countably many sets on which the first relation holds are cut out, a second pair of functions is used on them, and the
> explicit formulas for $`\alpha'`$ are differentiated along the set. For level sets $`\{\alpha'=a\}`$ of positive measure see Theorem 1.2 there. A
> smooth curve with the properties of Example 9.1 is in Theorem 1.3 there.

In Section 10 replace "It settles the Claim completely" by "It proves Theorem 1.1 of Wang again".

**F2. Section 11, Joly-Métivier-Rauch: the relevant content is openly available, and the architecture of the proof is close to theirs.**
*Minor (credit).*

The object found no open copy of the Annals paper and leaves open how close Sections 6 and 7 are to it. The announcement (Séminaire
EDP 1993-1994, exposé III, 23 November 1993, Numdam SEDP_1993-1994____A3_0) is open, and I read it. The object also cites footnote 4 of
Christ's paper without saying what it contains. Text to add:

> *Announcement of Joly, Métivier and Rauch, Séminaire EDP 1993-1994, exposé III (Numdam).* Proposition 2.2: a nontrivial resonance
> destroys the weak continuity of the product. The functions $`f_t,g_t,h_t`$ of Section 2 are this construction for the resonance
> $`e^{c(x+\alpha(y))}-Ae^{c(x+y)}-Be^{cx}=0`$. Théorème 4.1: if the curvature of the 3-web does not vanish at a point, the product of three weakly convergent
> sequences converges weakly near this point. Here the curvature is $`\kappa'`$, $`\kappa=\alpha''/(\alpha'(\alpha'-1))`$, up to normalization. According to footnote 4 in
> Christ's paper, Theorem 2.2.3 of the Annals paper allows the curvature to vanish on a null set, with a stronger hypothesis on the functions.
> The proof has the architecture of Sections 3, 6 and 7: reduction to one dyadic frequency (Théorème 5.1), a sequence of frequencies that
> contradicts the estimate, semiclassical defect measures, domination of the defect measure of a product of two functions by a tensor product
> (Lemma 6.3), Fubini's theorem and a separate treatment of atoms (Théorème 6.4). Different here: $`\alpha`$ is only $`C^1`$ (choice of $`r_n`$); the functions
> are bounded, so the measures have fibres over almost every position; the atoms of the fibres lead to a functional equation on a set of positive
> measure (Lemmas 5, 6). Therefore the curvature may vanish on sets of positive measure.

**F3. Section 11: Christ-Zhou is missing.** *Minor (credit).* Text to add:

> *M. Christ, Z. Zhou, A class of singular bilinear maximal functions, arXiv:2203.16725v2 (7 April 2022).* By Lemma 2.3 there, for
> real-analytic curves and under nondegeneracy hypotheses, the relations $`\sum_jf_j\circ\varphi_j=0`$ with $`\varphi_0=x`$, $`\varphi_j=x+\gamma_j(t)`$ come only from a
> constant difference $`\gamma_i-\gamma_j`$ or from an identity $`\sum_jb_je^{a\gamma_j(t)}=\mathrm{const}`$, $`a\ne0`$. The second case is the relation in (iii). Theorem 2.2 there gives
> a power decay if there is no such relation. So for real-analytic $`\alpha`$ Theorem 1 was essentially known.

**F4. Statement (i) uses $`L^2(Q)`$; the problem sheet P063 defines the decay property with $`L^1(Q)`$.** *Not an error; one sentence makes the theorem cover
both.* Add at the end of the paragraph "(D) fails" in Section 2:

> As $`|h_t|\le\|\phi_3\|_\infty`$, the same functions give $`\sup\|T_w(f,g)\|_{L^1([0,1])}\ge|\ell|/(\|\phi_1\|\|\phi_2\|\|\phi_3\|_\infty)`$ for every $`N`$. The other
> direction is the Cauchy-Schwarz inequality on $`Q`$. So Theorem 1 remains true with $`L^1(Q)`$ in place of $`L^2(Q)`$ in (i).

**F5. Presentation.** *Trivial.*
- "Claim", "weaker targets" and similar words refer to a document that the reader does not have (corrected).
- Several letters have more than one meaning: $`\sigma(y)`$ and $`\sigma_w(\lambda)`$; $`A`$ in (iii), the height $`A`$ in Lemma 2 and $`A_0,A_1,A_2`$ in Lemma 3; $`D`$ for
  the property, the dyadic sets, the distance in Lemma 2 and the intervals in Lemma 5; $`H,K`$ in the proof of (5.3) and the labels (H), (K).
- 9.2, "take $`\phi_1=1`$ on $`[-R,R]`$ with $`R`$ large": say that $`\phi_2,\phi_3`$ with $`\iint\phi_2(x+y)\phi_3(x)w1_P\ne0`$ are chosen first, then $`0\le\phi_1\le1`$ and $`R`$ by dominated
  convergence. Also say that $`\alpha'`$ is well defined a.e. there (two $`C^1`$ functions that agree on a set have the same derivative at its
  accumulation points).

## 3. The points that were checked with special care

**(a) Sections 1 and 2.** The pairing $`\int Fh`$ has no conjugation, so the duality in Section 1 needs a symmetric interval, and it has one. In Section 2
the phase is exactly $`t\sigma(y)e^{cx}`$ with $`\sigma=e^{c\alpha}-Ae^{cy}-B`$. The form is taken with the full weight $`w`$. For $`y\notin P`$ the inner integral tends to $`0`$, and
dominated convergence ($`w\in L^1`$) gives a limit $`\ell`$ that contains $`w1_P`$. So the counterexample works for $`w`$ itself. The choice $`\ell\neq0`$, the removal of
the low frequencies of $`f_t`$ and the lower bound are correct. (H) is not used, as stated.

**(b) Lemma 1.** The 7 + 9 = 16 kinds of product sets are disjoint and give exactly the admissible triples. In each kind two of the three projections are onto
single dyadic blocks. Cauchy-Schwarz in $`m`$ uses these two, and the third factor is bounded by its norm. So the sum over all scales is
bounded by 16 times the supremum, with no loss in the number of scales. A high-frequency condition on any one function forces $`2^m>N`$.

**(c) Lemma 2.** The off-diagonal terms decay like $`D^{-3}`$ against $`8D`$ pairs. The constants do not depend on $`n`$. The pigeonhole step gives one triple of unit
intervals for each $`n`$. Translation and normalization keep the frequency conditions, because the multipliers $`Q_n^i`$ are applied last. The truncation is made
in $`L^{3/2}`$, where (4.1) is available since $`w`$ is bounded and the $`|\kappa_i|`$ are bounded below on $`I`$. All properties hold at the same time.

**(d) Lemma 3.** The three errors are $`C\omega(2r)`$ (from $`\Theta_{y'-rt}`$), $`C\sup\|w(\cdot+\varsigma)-w\|`$, and $`C\lambda r\,\omega(2r)`$ (from $`|\Delta|\le2r\omega(2r)`$ and the
band limitation of $`F^1`$). They depend on the functions only through $`\prod\|F^i\|`$, so they are uniform. With $`r_n=M_n/\lambda_n`$ one has $`\lambda_nr_n=M_n\to\infty`$ and
$`M_n\omega(2r_n)\le\omega(2\lambda_n^{-1/2})^{1/2}\to0`$. No second derivative occurs. (5.3) is correct, including the signs $`(1,-\beta,\beta-1)`$.

**(e) Section 6, Lemma 4.** *Frequency 0:* the part $`|\kappa_{i_0}\zeta|\le M_n/8`$ is removed with the factor $`i_0`$ before the limit. On the rest
$`|\zeta|\ge c_1M_n`$, so both remaining frequencies have size at least $`\kappa_-c_1M_n`$; this justifies $`\chi(\xi_1)\chi(\xi_2)`$ for every pair $`(i,j)`$, also if $`i_0`$ is the
function that is removed. *Infinity:* tightness follows from (P2), (P3). *Products:* $`\mu_n^i\otimes\mu_n^j`$ converges because the two measures live in separate
variables, and the coupling $`\psi_\eta(\kappa_j^*\xi_1-\kappa_i^*\xi_2)`$ is a fixed continuous function. The weight $`W`$ is only measurable; it is replaced by a continuous one
with an error that is uniform in $`n`$, because the marginals in $`p`$ have bounded densities. *Order of limits:* first $`n\to\infty`$ for fixed $`\eta`$, then
$`\eta\to0`$. This is allowed, because $`C`$ in (6.5) does not depend on $`\eta`$. Measurability of the fibres follows from the disintegration.

**(f) Lemmas 5, 6.** Lemma 5: the half with the atom always wins, since $`\mu_p(D)<2\mu_p(\{x\})`$; the selections are measurable, because at each step only countably many
intervals occur. Lemma 6: with $`\epsilon=1/100`$ the inequalities needed are $`4\epsilon<\frac14<\frac12-4\epsilon`$, $`12\epsilon<\frac14`$ and $`\frac12-5\epsilon>0`$; all hold. $`u,v`$ are only
measurable, and the conclusion holds only on a subset of positive measure. Section 8 needs no more: there all sets $`Z_{a,b}`$ (or $`Y_{a,b}`$) of positive measure
are cut out first, so any coincidence set of positive measure is a contradiction.

**(g) Proposition 7, Section 8.** The zeros of $`\alpha'`$ and $`\alpha'-1`$ form a null set in $`U`$ by (H). The rest is exhausted by compact intervals; $`𝒲`$ is linear and
closed in $`L^2`$. The weights $`v1_{Z_0}`$, $`v1_{Y_0\setminus Z_0}`$ are bounded and measurable, which is all that Proposition 7 needs. In (8.1) only the explicit
functions $`u_1,u_2`$ are differentiated along $`Z`$, so $`\alpha''`$ is not needed. $`a=a'`$, $`A=K'`$, $`B=K'/K`$ are correct.

**(h) Role of (H).** It is used exactly twice: to discard $`\{\alpha'\in\{0,1\}\}`$ and to exclude $`c=0`$ at the end of (8.1). Test $`\alpha(y)=ay`$, $`a\ne0,1`$: nothing breaks
in Sections 3-7. Proposition 7 is true there with slope $`0`$; for plane waves the limit measures are single atoms. Only the last step, the exclusion of $`c=0`$, is
not available. So the proof does not prove too much.

## 4. Tests

**By hand; the theorem agrees with a direct argument in every case.**

1. $`\alpha=y^2`$. The level sets of $`\alpha'`$ are points. A relation (iii) on a set of positive measure would hold for all $`y`$ by analyticity, which is
   impossible by growth. So $`T_w`$ is compact, in agreement with Bourgain's theorem.
2. $`\alpha=\log(1+e^y)`$. Here $`e^{x+\alpha(y)}=e^x+e^{x+y}`$ for all $`x,y`$, so all four statements fail for every $`w\ne0`$.
3. *Relation only on a fat Cantor set $`P`$.* Let $`\alpha=\log(1+e^y)+\eta`$ with $`\eta\ge0`$ smooth, $`\eta=0`$ exactly on $`P`$, and $`\eta`$ real-analytic in the gaps. A relation on
   a part of a gap would hold in the whole gap. Comparing $`\alpha''/(\alpha'(1-\alpha'))`$, $`\alpha'`$ and $`\alpha`$ at an end point gives $`c=A=B=1`$, so $`\eta=0`$ there, a contradiction. (H) holds. The
   theorem says: decay if and only if $`|\{w\ne0\}\cap P|=0`$. For $`w`$ supported in the gaps this agrees with the real-analytic theory and closedness in $`L^2`$.
4. *$`C^1`$, nowhere $`C^2`$.* Let $`\alpha'`$ be continuous and strictly increasing with values in $`(0,1)`$ and $`\alpha''=0`$ a.e. (distribution function of biased coin tossing). The level
   sets are points. A relation on a set $`S`$, $`|S|>0`$, gives $`\alpha'=u`$ on $`S`$ with $`u'=cu(1-u)\neq0`$, against $`\alpha''=0`$ a.e. So $`T_w`$ is compact for every $`w`$.
5. *Only one of the two partial relations.* Let $`\alpha=\log(1+e^y)+b`$, with $`b`$ and $`P`$ from Example 9.1 ($`b'=0`$ on $`P`$, $`b`$ injective on $`P`$). On $`P`$ the relation for the pair $`(2,3)`$
   holds; the one for $`(2,1)`$ would make $`b`$ constant on a set of positive measure. The theorem gives decay. So the second pair is really needed.

**Attempts to construct a counterexample.** (1) Local frequencies that oscillate faster and faster with the position, so that the limit measures are spread
out. This does not help: the relation set is closed, and mass on closed sets is upper semicontinuous under weak convergence of tight sequences.
(2) Many pieces with different constants, $`\alpha=\log(1+e^y)+b_j`$ on the $`j`$-th piece. The pieces do not cooperate, in contrast to the affine case $`c=0`$,
where an offset changes the form only by a constant phase; that is the mechanism of Example 9.1, and (H) excludes it. (3) Unbounded weights and zeros of $`\alpha'(\alpha'-1)`$:
harmless by closedness in $`L^2`$. I found no counterexample.

**Checks by computer (not a proof).** Symbolic or exact: the phase identity in Section 2, the 16 kinds, the $`8D`$ pairs, the formulas in Section 8, the numbers in Example 9.1 (finitely many $`k`$). By quadrature: (5.3) for
four values of $`\beta`$; both sides of Lemma 3 for $`\alpha=y^2`$, $`\lambda=6`$, with differences 2.9e-2, 8.3e-3, 2.2e-3, 5.5e-4 for $`r=.4,.2,.1,.05`$. The table shows local maxima of the form, found by
iteration, for frequencies $`\le\lambda`$ with one function restricted to $`|\xi|\ge\lambda/2`$. They are lower bounds only; $`w=1_I`$, $`|I|=1`$, and the trivial bound is 1.

| $`\alpha`$ | $`\lambda=16,32,64,128,256,512`$ | Theorem 1 |
|---|---|---|
| $`\log(1+e^y)`$ | .945 .946 .946 .946 .946 .946 | no decay |
| $`0.6y`$ | .947 .947 .947 .947 (up to 128) | (H) fails, no decay |
| $`y^2`$ on $`[.7,1.7]`$ | .576 .525 .471 .422 .379 .340 | decay |
| $`\alpha'`$ a Weierstrass function | .889 .819 .755 .607 .492 .400 | decay |
| $`\alpha'`$ singular, strictly increasing | .876 .865 .849 .811 .724 .633 | decay |
| $`\log(1+e^y)+b_j`$, 4 pieces | .932 .903 .836 .731 .580 .492 | no decay, limit smaller |
| $`0.6y+b_j`$, $`b_j\in\frac18ℤ`$, 8 pieces | .749 .750 .749 (from 128) | (H) fails, no decay |

## 5. Second derivation of the critical step

The critical step is the passage from sequences without decay to an exact relation (Lemma 3, Section 6, and the first half of the proof of Proposition 7). The
following proof does not use Lemma 3, the scale $`r_n`$, the cut-off $`\psi_\eta`$ or Prokhorov's theorem.

**Claim.** Let $`w`$ be bounded, $`w=0`$ off $`I`$, $`\alpha'\notin\{0,1\}`$ on $`I`$, and let $`F_n^i,\lambda_n,i_0,J,\delta`$ be as in Lemma 2. Then for every pair $`i\ne j`$ there are
measurable families of finite measures $`\mu_p,\nu_q`$ on $`ℝ`$ such that the set of all $`(p,q)`$ with $`p-q=\gamma_{ij}(y)`$, $`y\in I`$, $`w(y)\neq0`$ and
$`(\mu_p\otimes\nu_q)(\{\kappa_j(y)\xi_1=\kappa_i(y)\xi_2\ne0\})>0`$ has positive measure. (From here Lemmas 5 and 6 finish the proof of Proposition 7 as in the object.)

*Step 0: one of $`F^i,F^j`$ has no low frequencies.* Let $`k`$ be the third index. If $`i_0\in\{i,j\}`$, this is (P2). If $`i_0=k`$, split $`F^i=L^i+H^i`$, $`F^j=L^j+H^j`$ with a smooth multiplier
that is $`1`$ for $`|\xi|\le\lambda_n/40`$ and $`0`$ for $`|\xi|\ge\lambda_n/20`$. The three frequencies in $`\Lambda_w`$ add up to $`0`$ and $`F^k`$ has none below $`\lambda_n/4`$, so the term with $`L^i,L^j`$
vanishes and $`\Lambda_w(F^i,F^j,F^k)=\Lambda_w(H^i,F^j,F^k)+\Lambda_w(L^i,H^j,F^k)`$. One of the two terms is $`\ge\delta/2`$ for infinitely many $`n`$. The new functions are again images of
$`f_n^i,f_n^j`$ under kernels as in (4.2), so (P1), (P3) hold. So we may assume that $`\hat F_n^{i_1}=0`$ on $`(-\epsilon_0\lambda_n,\epsilon_0\lambda_n)`$ for some $`i_1\in\{i,j\}`$, $`\epsilon_0=1/40`$.

*Step 1: Cauchy-Schwarz on windows of length $`M/\lambda_n`$, $`M\ge1`$ fixed.* Let $`G(x,y)=F^i(x+\gamma_{ik}(y))F^j(x+\gamma_{jk}(y))w(y)`$, so $`\Lambda_w=\iint F^k(x)G(x,y)\,dy\,dx`$. Average $`G`$ in $`y`$ over
$`[z,z+M/\lambda_n]`$ and apply Cauchy-Schwarz in $`(x,z)`$. With $`C`$ independent of $`M`$ and $`n`$,
```math
\delta^2\le C\iint\frac1M\int_{-M}^M\Big(1-\frac{|t|}M\Big)G(x,y)\,\overline{G(x,y+t/\lambda_n)}\,dt\,dx\,dy .
```

*Step 2: linearization.* $`\gamma(y+t/\lambda_n)=\gamma(y)+\gamma'(y)t/\lambda_n+o(1/\lambda_n)`$ uniformly for $`|t|\le M`$; this is all that is used of $`\alpha\in C^1`$. By Bernstein's inequality
$`\|(F_n^i)'\|_\infty\le C\lambda_n`$, so the error is $`o(1)`$. Put $`R_n^i(p,\tau)=F_n^i(p)\overline{F_n^i(p+\tau/\lambda_n)}`$, $`(p,q)=(\pi_i,\pi_j)`$, $`J^*=J+[-1,1]`$, and let $`a,b,W_1`$ be $`\gamma_{ik}'`$, $`\gamma_{jk}'`$,
$`|w|^2/|\gamma_{ij}'|`$ as functions of $`p-q`$. By (P3)
```math
\delta^2\le o_M(1)+C\iint_{J^*\times J^*}W_1(p-q)\frac1M\int_{-M}^M\Big(1-\frac{|t|}M\Big)R_n^i(p,at)\,R_n^j(q,bt)\,dt\,dp\,dq .\qquad\text{(B)}
```

*Step 3: $`n\to\infty`$, $`M`$ fixed.* The $`R_n^i`$ are bounded and Lipschitz in $`\tau`$, uniformly in $`n`$. Along a subsequence $`R_n^i(\cdot,\tau)\to R^i(\cdot,\tau)`$ weak-* in $`L^\infty(J^*)`$ for all $`\tau`$. Cut
$`\gamma_{ij}(I)`$ into short intervals on which $`a,b`$ are nearly constant. There the integrand is, up to a small error, a fixed $`L^1`$ function of $`p-q`$ times a function of $`p`$ times a
function of $`q`$. So (B) holds for every $`M`$ with $`R^i,R^j`$ and without $`o_M(1)`$. Here it is essential that only two functions are left.

*Step 4: Bochner.* From $`\int\varphi(p)|\sum_lc_lF_n^i(p+\tau_l/\lambda_n)|^2dp\ge0`$ for $`\varphi\ge0`$ it follows that for a.e. $`p`$ the continuous function $`\tau\mapsto R^i(p,-\tau)`$ is positive definite. So
$`R^i(p,\tau)=\int e(-\tau\xi)\mu_p^i(d\xi)`$ with finite measures, measurable in $`p`$. If $`\hat\varphi\in C_c^\infty(-\epsilon_0,\epsilon_0)`$, then $`\int\varphi(\tau)R_n^{i_1}(p,\tau)d\tau`$ is $`F_n^{i_1}(p)`$ times the conjugate of
the function with Fourier transform $`\hat F_n^{i_1}(\xi)\overline{\hat\varphi(\xi/\lambda_n)}=0`$. So $`\mu_p^{i_1}((-\epsilon_0,\epsilon_0))=0`$ for a.e. $`p`$.

*Step 5: $`M\to\infty`$.* $`\frac1M\int_{-M}^M(1-\frac{|t|}M)e(-t\theta)dt=\big(\frac{\sin\pi M\theta}{\pi M\theta}\big)^2`$ is in $`[0,1]`$ and tends to $`1_{\{\theta=0\}}`$. By dominated convergence
```math
0<\delta^2\le C\iint_{J^*\times J^*}W_1(p-q)\,(\mu_p^i\otimes\mu_q^j)\big(\{a\xi_1+b\xi_2=0\}\big)\,dp\,dq .
```
Since $`\gamma_{ik}'=\mp\kappa_j`$ and $`\gamma_{jk}'=\pm\kappa_i`$, the set is $`\{\kappa_j\xi_1=\kappa_i\xi_2\}`$. By Step 4 one of the two variables is almost everywhere $`\neq0`$ on it, hence both are. $`\square`$

## 6. Comparison with Wang, Hexagon 2612.09441 (read only after my opinion on the object was fixed)

**Statements.** Under (H) the two theorems are equivalent up to soft arguments. Wang's Theorem 1.1 has (i), (ii), (iii), with $`L^1(Q)`$ and $`L^2(Q)`$ in (i). The object adds (iv), $`L^2`$ weights
and Remark 9.2. But (iv) follows from (i) and (ii): localize in $`x`$ with smooth cut-offs (they change the frequency condition only by rapidly small terms); this gives
the cases of high $`f`$ and high $`h`$. If $`g`$ has only high frequencies, then $`f`$ or $`h`$ has a high frequency, since the three frequencies add up to $`0`$. Outside (H) only
Wang has results: Theorem 1.2 (all smooth $`\alpha`$, through frequency tests on the sets $`\{\alpha'=a\}`$), Proposition 2.1 (relation between decay and compactness), Theorem 1.3 (examples), and in v2
Section 7.

**Methods.** The analytic cores are different. Wang: $`\|K_f\|^4\le\|K_fK_f^*\|_{HS}^2`$, a fourfold integral; its Jacobian vanishes only if $`F(y_{11})+F(y_{22})=F(y_{12})+F(y_{21})`$ with
$`F=\log|\alpha'/(1-\alpha')|`$; an additive lemma for continuous $`F`$ on measurable sets; weak convergence of $`f_j\otimes\bar f_j\otimes f_j\otimes\bar f_j`$ to $`0`$. Object: phase space, one Cauchy-Schwarz inequality,
defect measures, atoms, a functional equation with measurable unknowns. Wang's argument is shorter; the object shows more directly why frequencies must satisfy the relation. The last step
(cutting out the sets of the first relation, second pair, differentiation along the set) is the same.

**Check of Wang's proof.** I checked the proof of his Theorem 1.1 (the parts of Section 2 that it uses, Lemmas 3.1 and 3.2, Section 3.3) and found no gap. So the equivalence of (i), (ii), (iii) now
has two independent proofs. I did not check his Theorems 1.2 and 1.3 or Sections 4-7.

**Credit.** Honest, but it must be updated: F1, F2, F3. The quotations from Christ's paper in Section 11 are accurate. The document from which the statement was taken describes Wang's theorem as one for smooth $`\alpha`$;
Theorem 1.1 is for $`C^1`$ in both versions.

**Possible use (remark, not audited).** Part 2 of the P063 sheet uses Wang's Theorem 1.1 for the part of $`U`$ outside the level sets of $`\alpha'`$ of positive measure. The object's Theorem 1 with the weight
$`\tau1_{U\setminus\bigcup E_a}`$ covers this part, since (H) holds for this weight.

## 7. Sources and limits

Read: Z. Wang, Hexagon 2612.09441v2 (30 December 2026, 20 pp., completely) and v1 (27 December 2026, 15 pp., Sections 1-3); M. Christ, arXiv:2007.12753v2 (31 March 2022), Sections 4 and
7-11; M. Christ, Z. Zhou, arXiv:2203.16725v2 (7 April 2022), Section 2; J.-L. Joly, G. Métivier, J. Rauch, Séminaire EDP 1993-1994, exposé III (Numdam); the problem sheet P063 in
the repository. Not read: the Annals paper of Joly, Métivier and Rauch (closed) and Bourgain's paper (the preprint archive returned errors 403 and 502).


Limits: this is an audit by one AI agent. The proof is not formalized. The numerical tables are plausibility checks only.

Files: `SECOND-DERIVATION-VARYING-SLOPE.md` (Section 5 with more detail), and in the folder `checks` the programs `varying-check_algebra.py`, `varying-check_lemma3.py`, `varying-experiment2.py`.
