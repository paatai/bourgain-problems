*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SLOPE-1-SUFFICIENT-CONDITIONS.md`. Theorems 1 and 2 and Corollary 5 of the audited version were not part of this audit and are not published. The findings F1 to F17 are carried out in the published version; F2 concerns a sentence that is not published. The proofs in Section 4.2 and in Section 5 of this report (R1, R2, R3) are now, with more details, in Sections 3.7 and 4 of the note. The numbers of lines, sections and items are those of the audited version: its Sections 1.4, 1.5, 1.6, 6.3, 6.5, 7 and 8 are Sections 1.2, 1.3, 1.4, 5.1, 5.2, 6 and 7 of the published note, and item 3 of "Not settled" is item 1 there. Passages on the statements that are not published and names of internal files were removed. sha256 of the original report: 2540422127f8db3230eb24db09b89ce9dfbf5c14df6823797b173af8c4943027.*

# Audit of the note on sufficient conditions and on maps with independent increments (P063, slope 1)

*31 December 2026. Object: the audited version of `NOTE-SLOPE-1-SUFFICIENT-CONDITIONS.md`, 62475 bytes, sha256 `1a40990c345c6e580e00c56c5b887ce957eb0393b5ac4b7eeb291809e28779b5` (checked), with the three background notes. "l. n" is line n of the audited file. 1G, 1K and S1 are the background notes `NOTE-SLOPE-1-CRITERION.md`, `NOTE-SLOPE-1-EXCEPTIONAL-SET.md` and `NOTE-SLOPE-1.md`. "Paper 1" is `papers/p063-bilinear-averages-constant-slopes.tex` in this repository ("Bilinear averages along smooth maps: decay, compactness and sets of constant slope", 30 December 2026, read at commit `e31f5268`).*

## 0. Result

**As a whole: VALID WITH MINOR FIXES.**

Theorem 3, Theorem 4, Corollary 4.1, Lemmas L1 to L3, (3.1) to (3.5) and the statements in 1.6, 6.3 and 6.5 are proved. I derived every line again and found no gap. No theorem has to be changed. In a hypothesis one word changes: "measurably" in (I3) must be "Borel measurably" (F5).

The other findings concern comments: one is false (F1), three sentences in 1.6 and 7 say more than is proved or overlook results of the background notes (F2, F3, F4). The rest concerns the order of constants, a convention, wording and credit.

I add proofs of three remarks on the scope of Theorems 3 and 4 (Section 5):

* **R1.** Random flat maps whose increments have *continuous* distributions can fail (K). So "random flat maps have (K)" needs "two-valued".
* **R2.** If $`|E|>0`$, then (I1) to (I3) are never satisfied by a map $`\beta`$ that is injective on $`E`$. So Theorem 4 cannot be applied to injective $`\beta`$. This proves the part about Theorem 4 of the last sentence of "Not settled", item 3.
* **R3.** The map $`\alpha_+`$ of 1K, Corollary 4, satisfies (I1) to (I3) and has (K), but the conditions in Theorem 3(b) and Theorem 4(b) fail for it. So injective maps are not the only limit of these theorems.

*Independence.* I looked at no other report on this text and at no draft.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Section 1.1: (1.1), (1.2), (1.3), quotation of 1G (Theorem A, Lemma 2, (2.2)) | VALID |
| Theorem 3, (a) and both statements of (b) (Section 2) | VALID |
| Lemma L1 | VALID |
| (3.1) | VALID |
| (3.2), (3.3) | VALID |
| Theorem 4(a) | VALID WITH MINOR FIXES (F6) |
| Theorem 4(b) | VALID WITH MINOR FIXES (F5) |
| Theorem 4(c), "if" and "only if", with (3.5) | VALID WITH MINOR FIXES (F6) |
| Lemma L2 | VALID |
| Lemma L3 | VALID |
| Corollary 4.1 | VALID (heading and credit: F11, F13) |
| Comments in 1.4, 1.5 and 1.6 | VALID WITH MINOR FIXES (F1, F3, F7 to F10) |
| 6.3 | VALID |
| 6.5 | VALID |
| Section 7, as far as it is published | VALID WITH MINOR FIXES (F3, F4, F7, F8, F11 to F14) |
| Section 8, items 1, 2, 3, 9 | VALID |
| **As a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

None of them affects the truth of a theorem.

### 2.1 Sentences that are false or stronger than what is proved

**F1. Section 1.5, l. 86.** "(In the example of 1K, Theorem 5, whose increments have many values, this does happen.)"

*Wrong.* In 1K, Section 6, $`\varphi_l=Q_l^{-1}1[\{q_ly\}<1/p_l]`$ with $`p_l=l+2`$. The increments have two values. What fails is "fair": the non-zero value has probability $`1/(l+2)\to0`$.

*Severity:* false comment, used nowhere.

*Correct:* "(In the example of 1K, Theorem 5, this does happen. Its increments have two values as well, but they are not fair bits: the non-zero value of $`\varphi_l`$ has the probability $`1/(l+2)`$, which tends to 0.)"

**F2. Section 7, Settled 1, l. 322.** This finding concerns the wording of a sentence on a statement that was not part of this audit and is not published.

**F3. Section 1.6(4), l. 99.** (i) The heading of this item is too strong. It contradicts item 1 of the same list, by which (K)$`_E`$ holds if $`\mu`$ is purely atomic. Also, if $`\mu`$ is a Rajchman measure, then (K)$`_E`$ is equivalent to $`(*)_1`$ (S1, Theorem E(ii)).

(ii) "So ... '$`\mu`$ has dimension 1' or a Hölder condition for $`\mu`$ never hold" is proved only for $`\alpha\in C^\infty`$ (6.5). In the class $`C^1`$ of 1.1 it is false. *Example:* let $`E\subset[0,1]`$ be the symmetric Cantor set of positive measure whose gaps of stage $`k`$ have length $`g_k=c2^{-k}k^{-2}`$, let $`\varepsilon_k(y)\in\{0,1\}`$ be the digits of $`y\in E`$ and $`\beta=\sum_k\omega_k\varepsilon_k`$ with $`\omega_k=2^{-k}k^{-3}`$. If $`k`$ is the first index with $`\varepsilon_k(y)\ne\varepsilon_k(y')`$, then $`|\beta(y)-\beta(y')|\le2\omega_k\le\frac2{ck}|y-y'|`$. So $`\beta`$ extends to a $`C^1`$ function with $`\beta'=0`$ on $`E`$. Here $`\mu(I)\le C_s|I|^s`$ for every $`s<1`$, since only boundedly many of the $`2^k`$ sums $`\sum_{j\le k}\omega_j\varepsilon_j`$ lie in an interval of length $`\omega_k`$. So $`\mu`$ has dimension 1. (Absolute continuity is excluded for $`C^1`$ as well, as the text says.)

*Severity:* two comments that are too strong; no proof uses them.

*Correct:* a neutral heading, and "... So $`\mu`$ is singular. If $`\alpha\in C^\infty`$, then ... upper box dimension 0; so for $`\alpha\in C^\infty`$ a Hölder condition for $`\mu`$ never holds. Two conditions on $`\mu`$ are useful: if $`\mu`$ is purely atomic, then (K)$`_E`$ holds (item 1); if $`\mu`$ is a Rajchman measure, then (K)$`_E`$ is equivalent to $`(*)_1`$ (S1, Theorem E(ii))."

**F4. Section 7, Not settled 3, l. 330 (and the list 1.6(3)).** "A usable sufficient condition for injective $`\beta`$, for example for strictly monotone $`\beta`$ or for random flat maps whose increments have continuous distributions."

*Partly settled by the background:* (i) if $`\mu`$ is a Rajchman measure, then (K)$`_E\iff(*)_1`$, a test with single characters, also for injective $`\beta`$ (S1, Theorem E(ii)); (ii) Wang, version 2, Proposition 7.4, has two *strictly increasing* $`\beta`$ with Rajchman $`\mu`$, one with (K) and one without; (iii) Paper 1, Section "Examples", item (4): the random flat map $`\sum_l2^{-l^2}X_{l,i}`$ with uniformly distributed $`X_{l,i}`$ has decay and (K) almost surely; (iv) if the increments decrease faster, such maps can fail (K) (R1).

*Severity:* the open problem is described too broadly.

*Correct:* "3. A usable sufficient condition for injective $`\beta`$, for example strictly monotone $`\beta`$, if $`\mu`$ has no Rajchman part. (If $`\mu`$ is a Rajchman measure, then (K)$`_E`$ is equivalent to $`(*)_1`$, S1, Theorem E(ii). For random flat maps whose increments have continuous distributions both cases occur.)" For the sentence that follows there see F12. In 1.6(3) add: "If $`\mu`$ is a Rajchman measure, $`(*)_1`$ is necessary and sufficient."

### 2.2 Precision in hypotheses and proofs

**F5. (I3), l. 67.** "depending measurably on $`w`$" must be "depending *Borel* measurably on $`w`$". (1.9) and the proof of Theorem 4(b) use the sets $`\{y\in E:t-\beta(y)\in P\}`$, $`P=\{r_l\ge c\}`$, for *every* $`t`$, and (1.3) is stated for Borel $`P`$. Since $`\beta`$ maps Lebesgue measure to a singular measure, for a Lebesgue measurable $`P`$ these sets need not be measurable for every $`t`$. In all examples $`r_l`$ is continuous.

*Severity:* small, but it is a hypothesis of a theorem.

**F6. Section 3.4, l. 141 to 145.** $`k`$ must be chosen once, before $`\delta_0`$, and $`k\ge l_0`$ is missing. The text chooses $`k`$ from $`2^{2-k}\le c/4`$, then $`\delta_0(k)`$, and says two sentences later "For large $`k`$ this is $`\le c|S|`$". This can be repaired at once, because the numbers $`q_l`$ do not depend on $`\delta_0`$. In (c) the number $`q_l`$ is not defined.

*Correct:* "Let $`q_l`$ be the supremum in (1.8). Let $`k\ge l_0`$ be so large that $`2^{2-k}\le\frac c4`$ and $`\frac4c\sup_{l\ge k}q_l^{1/2}\le c`$; $`k`$ depends only on $`c`$ and $`ℱ`$. Then let $`\delta_0>0`$ be so small that $`2n_k\delta_0\le\frac c4`$." In (c): "the same with the supremum $`q_l`$ in (1.10) for $`\frac c2`$ in the place of $`c`$."

**F7. "Fair bits with separated scales", l. 98 and l. 324.** Not defined. It should say: "under the hypothesis on $`\kappa_l`$ in Theorem 4(c)". This is a real restriction: for fair bits with $`\omega_l=2^{-l}`$ it fails, since $`\kappa2^{-l}\approx\frac12`$ mod 1 implies $`\kappa2^{-l-1}\approx\frac14`$ or $`\frac34`$ mod 1.

**F8. Wording around Theorem 3, l. 59 and l. 323.** (i) "In (b) no set $`S`$ and no supremum over $`L^2`$ functions is left": for every single $`z`$ the number $`R_\delta(z)`$ still contains a supremum over *all pairs* $`(A,B)`$ of Borel sets. Say so. (ii) "correlated on arbitrarily fine scales": for given $`\delta`$ it is *some* scale $`|s|\le\delta`$. (iii) l. 323: "a set of measure $`>c^2`$ of values of $`\beta`$" should be "the values of $`\beta`$ on a set of $`y`$ of measure $`>c^2`$" (the set of values is a null set). (iv) "translations that do not change the pattern" is misleading: for injective $`\beta`$ all small $`z`$ belong to $`P_\delta(c)`$, by 1.6(5).

*Correct for l. 323:* "For all maps a failure forces, for every $`\delta>0`$, the values of $`\beta`$ on a set of measure $`>c^2`$ into one translate of $`-P_\delta(c)`$, where $`P_\delta(c)`$ is the set of those $`z`$ for which the joint distribution of $`\beta(y)`$ and $`\beta(y-z)`$ changes by more than $`c`$ under some change of $`z`$ by at most $`\delta`$ (Theorem 3)."

**F9. Section 1.6(5), l. 100.** "every Borel subset of $`E`$ is of the form $`E(A)`$" needs a reason: $`E`$ may be assumed to be Borel, $`\beta`$ is continuous, and an injective continuous map takes Borel sets to Borel sets (Lusin and Souslin). "For such maps the additive structure ... is decisive" is a heuristic comment; mark it as such.

**F10. Definition of $`r_l`$, l. 71, and (1.9).** If $`|E^{(l)}\cap(E^{(l)}+w)|\le2^{-l-1}`$, for example if $`|w|\ge1`$, then (1.7) holds with *every* $`\pi_{l,w}`$. So $`r_l(w)`$ is arbitrary there, and with a bad choice (1.9) fails, for large $`|t|`$, for no reason. Add: "(1.7) remains true if $`\pi_{l,w}`$ is replaced by $`\pi_l\otimes\pi_l`$ for all $`w`$ with $`|E^{(l)}\cap(E^{(l)}+w)|\le2^{-l-1}`$, in particular for $`|w|\ge1`$. So in (1.8) and (1.9) we may put $`r_l(w)=0`$ for these $`w`$." (They form a closed set, so $`\pi_{l,w}`$ remains a Borel function of $`w`$. (1.10) is not affected, and the examples in the text have no such problem.)

**F11. Heading of Corollary 4.1, l. 88, and Settled 3, l. 324.** The heading "random flat maps have (K)" should be "random flat maps *with two-valued increments* have (K)", see R1. "They show that (K) is the typical case for random flat maps with two-valued increments" is proved only for meshes $`1/M_l`$ that decrease as fast as in Corollary 4.1; for example $`M_l=2^l`$ is not covered. Add "if the meshes decrease fast enough".

**F12. "For such maps Theorems 3 and 4 give nothing", l. 330.** The text proves this only for Theorem 3 (1.6(5)). It is true for Theorem 4 as well, but for a reason that is not in the text: the hypotheses (I1) to (I3) exclude injective $`\beta`$ (R2). *And injective maps are not the only limit* (R3).

*Correct:* "For such maps Theorem 3 gives nothing, and Theorem 4 cannot be applied, since (I1)–(I3) exclude injective $`\beta`$." Without a proof of the second half: "For such maps Theorem 3 gives nothing." Suggested addition to 1.6(5): "Theorem 3 can also be useless for maps with (I1)–(I3) that have (K). For the map $`\alpha_+`$ of 1K, Corollary 4, the increments have many values, $`r_l(w)\to1`$ uniformly in $`w`$ and $`R_\delta(z)\ge\frac14|E\cap(E+z)|`$ for all $`z`$ and $`\delta`$. So the conditions in Theorems 3(b) and 4(b) fail; there 1K, Theorem 3, gives the answer."

### 2.3 Credit and literature

**F13. "New and known", l. 333.** Forerunners in the earlier texts on this problem and in Wang's preprint are not named.

(i) *Corollary 4.1.* The map of Proposition G of Paper 1 is a flat map $`\sum b_k\chi_k`$ with random two-valued $`\chi_k`$ on $`n_k`$ cells; it has (K), and $`E_1=E_s`$ up to a null set (notation of 1K). It comes from the audit of S1, Section 7, and 1K quotes it in the Remark at the end of Section 5. New in Corollary 4.1 are the explicit condition on $`M_l`$, the probability $`\ge1-\varepsilon`$, and that all admissible $`\omega_l`$ are allowed at the same time, without a relation like (G2) there. A random flat map of slope 1 with (K) is also in Wang, version 2, Proposition 7.4 (random digits with $`2^{2j+1}`$ equally likely values at the level $`j`$, Rajchman image).

(ii) This item concerns a statement that is not published.

(iii) *Theorem 4(c).* An exact criterion that tests one increment at a time is 1K, Theorem 2(ii) (equidistributed step functions without rare values). New are the condition (1.10), which contains no $`L^2`$ functions, and its proof through maximal correlation.

*Severity:* credit; the claims of novelty remain right in the restricted form.

**F14. (3.1) is known.** "Maximal correlation" is listed among the known tools without a reference. The whole of (3.1), not only the notion, is standard: R. Peyre, *Tensorizing maximal correlations*, arXiv:1004.1602v2 (30 December 2010), Theorem 1.1.19 and its proof, displays (AV) to (BA), with the same telescoping martingale differences (he attributes the theorem to Csáki and Fischer, 1963, Theorem 6.2, and mentions Witsenhausen, 1975, Theorem 1, for the operator proof; I have read only Peyre). Also E. Mossel, *Gaussian bounds for noise correlation of functions*, arXiv:math/0703683v6 (1 June 2009), Section 2.2, Definition 2.10 and Propositions 2.11 to 2.13 (finite products): the Efron–Stein decomposition commutes with $`T=\bigotimes T_i`$, and $`\|T f_S\|_2\le\prod_{i\in S}\rho_i\|f_S\|_2`$. A reference should be added. The *use* of (3.1) in (3.2) to (3.4) is, as far as I know, new.

**F15. Names of the quoted files, l. 5.** The three notes that are quoted there under the names of drafts are published as `NOTE.md`, `NOTE-SLOPE-1-CRITERION.md` and `NOTE-SLOPE-1-EXCEPTIONAL-SET.md`. The lines on Theorem E of `NOTE-SLOPE-1.md` that F3 and F4 propose need a name for that note (it is called S1 in 1K).

### 2.4 Optional

**F16.** The "if" part of (c) uses neither fair bits nor $`\kappa_l`$: for *all* maps with (I1) to (I3), (1.10) implies (K)$`_E`$. Since $`Z'_c(S)\subset Z_c(S)`$, this contains (b). It could be stated as (b').

**F17.** In 3.4(b) $`\kappa`$ is a supremum of measures, in (c) $`\kappa_l`$ are frequencies; another letter in (b) would help. In 3.6 $`n_l`$ is an upper bound for the number of components, in 3.3 $`n_k`$ is this number (harmless, (3.2) holds with an upper bound).

## 3. Line-by-line record

**(a) Section 1.1.** (1.1) and (1.2) are (1.2) and (1.3) of 1G. The hypotheses ($`\alpha\in C^1`$, $`E`$ bounded and measurable, $`\inf_E|\alpha'|>0`$), $`T_E`$, the restriction to $`[0,1]`$ in (K)$`_E`$, $`\Lambda`$ (bilinear, without conjugation) and $`\mathrm{tail}(N)`$ are the same in both texts. Theorem A(a), Lemma 2 and (2.2), $`|\Lambda|\le|E|^{1/2}\|f\|\|g\|\|h\|`$, are quoted correctly. (1.3), first part: both numbers lie in $`[0,|E(S-z)|]`$. Second part: Fubini and $`t=z+\beta(y)`$. If $`E`$ is replaced by a Borel set of the same measure, nothing changes, and then $`z\mapsto m_S(z,s)`$ is Borel.

**(b) Theorem 3.** For fixed $`A,B,s`$ the function of $`z`$ in (1.5) is continuous (translations are continuous in $`L^1`$). So $`R_\delta`$ is lower semicontinuous and $`P_\delta(c)`$ is open; no question of measurability arises. (a): for $`z\in Z`$ take $`A=S-z`$, $`B=S`$ in (1.5); then $`c^2|S|<c|Z|\le\int_Z|E(S-z)|dz\le|S|\sup_t|\{y\in E:t-\beta(y)\in P_\delta(c)\}|`$ with strict first inequality, so a $`t`$ with (1.6) exists. $`c`$ comes from the negation of (G)$`_E`$ and does not depend on $`\delta`$. $`|S|>0`$ is justified. (b), first statement: contraposition. Second statement: $`P_\delta(c)\subset(-\eta,\eta)`$ for small $`\delta`$, and $`\sup_t\mu((t-\eta,t+\eta))\to0`$ as $`\eta\to0`$, since $`\mu`$ has compact support and no atoms.

**(c) (I1) to (I3), Lemma L1.** (1.7) is a statement on all $`G:(V_1\times\dots\times V_l)^2\to[-1,1]`$, not on products. This is needed: L1 applies it to $`𝒯_{l+1,w}\cdots𝒯_{K,w}G`$, whose values are in $`[-1,1]`$, for $`k\le l\le K`$; the errors sum to $`\le2^{1-k}`$. The passage from $`E^{(K+1)}`$ to $`E`$ costs $`2|E^{(K+1)}\setminus E|\to0`$. Cylinder functions are uniformly dense in $`C(\Omega^2)`$, and for a finite signed measure on a compact metric space the suprema over continuous and over Borel functions with values in $`[-1,1]`$ both are the total variation. $`w`$ is fixed in L1; measurability in $`w`$ is needed only for (3.4) and (1.9) (F5). The definition of $`r_l`$ makes sense if $`\pi_l`$ has atoms of mass 0, because then $`\pi_{l,w}`$ does not charge them.

**(d) Section 3.2.** $`\Delta_lp`$ depends on the coordinates $`k,\dots,l`$ and has mean 0 in the $`l`$-th one. For $`l<l'`$ the integral over the $`l'`$-th pair of $`\Delta_lp(𝐚)\Delta_{l'}q(𝐚')`$ sees only the second marginal $`\pi_{l'}`$ of $`\pi_{l',w}`$, so it is 0; for $`l>l'`$ one uses the first marginal. In $`ℬ_w(\Delta_lp,\Delta_lq)`$ the integral over the $`l`$-th pair is $`\le r_l(w)N(𝐚_{<l})N'(𝐚'_{<l})`$ with the $`L^2(\pi_l)`$ norms $`N,N'`$ (both functions have mean 0 in this coordinate), and Cauchy–Schwarz for the coupling of the earlier coordinates uses the marginals once more. The infinite sum is justified by $`|ℬ_w(p,q)|\le\|p\|\|q\|`$.

**(e) Section 3.3.** $`m_S(z,s)=M(z,z-s)`$. L1 is applied to $`f_z\otimes f_0`$ with values in $`[0,1]`$, for $`w=z-s`$ and $`w=z`$: error $`2\cdot2^{1-k}`$. $`1_{E^{(k)}}F_0`$ has values in $`[0,1]`$, is constant on $`n_k`$ intervals and 0 elsewhere, so its variation is $`\le2n_k`$ and $`\Phi(z,\cdot)`$ is Lipschitz with constant $`2n_k`$. The second factor of $`M`$ is $`1_S(\beta(y-w))`$ without $`z`$; so $`P_l(0)`$, computed from $`f_0`$, depends neither on $`z`$ nor on $`s`$. (3.3): Bessel's inequality in $`H`$; for $`z=0`$ the bound is $`|E^{(k)}|\le1`$; $`\int f_z(𝐯)^2dz=\int1_S(z+\sum v_l)dz=|S|`$ for every $`𝐯`$, so Tonelli gives $`\sum_l\int P_l(z)dz\le|E^{(k)}||S|`$. Correct.

**(f) Section 3.4.** *(3.4):* Cauchy–Schwarz in $`z`$ gives $`\bigl(\int_{Z^*}r_l^2\bigr)^{1/2}\bigl(\int P_l\bigr)^{1/2}`$ and the same with $`Z^*-s`$; Cauchy–Schwarz in $`l`$ and (3.3) give the factor $`|S|^{1/2}`$. No loss over $`l`$. *(a):* $`Z\subset Z_c(S)`$ by (1.3); $`z\in Z_c(S)-s\iff|E(S-z-s)|\ge c\iff z\in Z_c(S-s)`$; $`|S-s|=|S|`$. *"If" in (c):* if $`z\in Z`$, one of $`m_S(z,0)`$, $`m_S(z,s)`$ is $`>c`$; replacing $`E+z-s`$ by $`E+z`$ costs $`|E\triangle(E+s)|\le c/4`$, so $`z\in Z'_{3c/4}(S)`$; for $`z\in Z^*-s`$ the same step gives $`z\in Z'_{c/2}(S-s)`$. *(b):* both inequalities follow from (1.3); $`r_l\le1`$ on $`P`$ and $`r_l<\eta`$ off $`P`$. *Weak convergence:* $`𝒯_{l,0}`$ maps $`(2a_{l'}-1)(2a_l-1)`$, a function of the first sequence only, to $`(2a_{l'}-1)\sum_a\pi_l(a)(2a-1)=0`$; so $`|\langle h_l,h_{l'}\rangle|\le\sigma_l`$ for $`l'<l`$. For $`n`$ indices with $`\sigma_l\le1/n`$ we get $`\|h\|^2\le n+n(n-1)/n\le2n`$. *(3.5):* $`h_l=P_Nh_l+(1-P_N)h_l`$, Lemma 2 for the second part, (2.2) for the first; $`\|P_Nh_l\|\to0`$ since $`\hat h_l\to0`$ pointwise and $`|\hat h_l|\le1`$. *Test functions:* the factors $`e(\pm\kappa_lz)`$ cancel; $`e(a/2)=-(2a-1)`$; the error is $`O(\epsilon_l)|Z'|`$ because all functions are bounded by 1 and $`|E|\le1`$. L1 with $`k=l`$ is applied to the Borel function $`f_z(𝐯)(2a_l-1)(2a'_l-1)`$; the conditional mean of $`2a'_l-1`$ given $`a_l`$ and all other coordinates is $`\bar r_l(z)(2a_l-1)`$, and $`(2a_l-1)^2=1`$. This gives $`\bar r_l(z)^2`$ after multiplication by $`g`$, so the sign of $`\bar r_l`$ is irrelevant. $`\|f\|=|S|^{1/2}`$, $`\|g\|\le|Z'|^{1/2}`$. $`\theta_l`$, $`\epsilon_l`$ do not depend on $`S`$, and $`|Z'|\le c^{-1}|E||S|`$; so (1.10) holds uniformly in $`S`$. The interpretation in l. 86 ("a failure is always caused by single increments") is covered: if (K) fails, then (1.10) fails, and by this computation $`\theta_l`$ is bounded below for infinitely many single $`l`$.

**(g) L2, L3, Corollary 4.1.** *L2:* $`a_l`$ is constant on $`(y-\rho_l,y+\rho_l)`$ and $`\psi_{\rho_l}`$ is supported in $`(-\rho_l/2,\rho_l/2)`$; so $`a_l*\psi_{\rho_l}`$ is *exactly* constant on $`(y-\rho_l/2,y+\rho_l/2)`$. Each differentiated series converges uniformly ($`\omega_l\rho_l^{-j}\le4^{-l}`$ for $`l\ge j`$), so every derivative of $`\tilde\beta`$ at $`y\in E`$ is a sum of zeros. No "small terms" remain, although $`\tilde\beta`$ need not be constant near $`y`$. *L3:* for $`j\in A`$ the indices $`j-q`$ and (if $`\theta>0`$) $`j-q-1`$ are $`\ge0`$, since $`J-w\subset[0,1)`$. In one parity class the pairs $`\{j,j-q'\}`$ are disjoint. Hoeffding for at most $`M`$ variables with range of length 1 and deviation $`M^{3/4}`$: $`2e^{-2\sqrt M}`$. The number of sums is at most $`16M^3`$ (the exact number is about $`4M^3`$), and $`32M^3e^{-2\sqrt M}\le e^{-\sqrt M}`$ for $`M\ge2^{12}`$ ($`\ln(32\cdot2^{36})=28.4\le64`$, and $`\sqrt M-\ln(32M^3)`$ is increasing there). All real $`w`$ are covered, because (3.6) is a convex combination of the two sums for $`q'=q,q+1`$. Total error $`2M^{-1/4}+2/M+\frac12\cdot\frac2M\le3M^{-1/4}`$. Negative $`w`$: $`y\mapsto y-w`$. *Corollary 4.1:* $`|E^{(l)}\setminus E^{(l+1)}|\le(M_l+1)2\rho_l\le\varepsilon2^{-l-3}`$, so even $`|E|\ge1-\varepsilon/8`$; at most $`1+\sum_{i<l}(M_i+1)\le n_l`$ components; $`M_l^{1/4}\ge2^{l+11}\varepsilon^{-1}n_l`$; error $`\le24\varepsilon2^{-l-11}+\varepsilon2^{-l-2}\le2^{-l}`$. $`M_1\ge2^{52}`$, so L3 applies for all $`l`$. The good event is defined by the $`\xi_{l,j}`$ alone; so it serves all sequences $`(\omega_l)`$ at once. $`\sum_le^{-\sqrt{M_l}}\le\varepsilon`$. Injectivity of $`(a_l)\mapsto\sum\omega_la_l`$ from $`\omega_{l+1}\le\omega_l/4`$, no atoms by L1, then (1.9). Correct.

**(h) Section 1.6, 6.3, 6.5.** *1:* a constant $`\beta`$ gives a convolution of an $`L^1`$ function with $`1_{-E}`$, which is compact into $`L^2[0,1]`$; 1K, Lemma 1, for the rest. *2:* with $`f(u)=e(\lambda u)`$, $`g(u)=e((m-\lambda)u)`$ on a large interval, $`T_E(f,g)(x)=e(mx)\int_Ee(\lambda\beta+my)dy`$ on $`[0,1]`$; so $`(*)_1`$ is necessary. *3:* see F7. *4:* $`|\beta(E)|\le\int_E|\beta'|=0`$; see F3. *5:* with $`E(B)=\{y\in E:\{y/(2s)\}<\frac12\}`$ and $`E(A)=E\cap(E(B)+z)`$ the two measures in (1.5) are $`0`$ and $`|E\cap(E(B)+z)|=\frac12|E\cap(E+z)|+o(1)`$; so $`R_\delta(z)\ge\frac12|E\cap(E+z)|`$ for every $`\delta`$, and for $`c<\frac12|E|`$ the set $`P_\delta(c)`$ contains an interval around 0 that does not depend on $`\delta`$. The supremum in (b) then does not tend to 0. Correct. *6.5:* $`F_{j+1}`$ is the derived set of $`F_j`$; $`\beta^{(j)}=0`$ on $`F_j`$ implies $`\beta^{(j+1)}=0`$ on $`F_{j+1}`$; $`E\setminus F`$ is countable; Taylor's formula with centre in $`F`$ gives $`N(C'_jn^{-j})\le O(n)`$, so the upper box dimension is $`\le1/j`$ for all $`j`$; the Hölder condition contradicts $`|E|=|E\cap F|>0`$. Correct. *6.3:* with $`F_2`$ in the place of $`1_S`$ in the second condition: L1 applies to $`f_z\otimes F_2(\sum v_j)`$ with values in $`[-1,1]`$; the new $`1_{E^{(k)}}F_0`$ has values in $`[-1,1]`$ and still variation $`\le2n_k`$; $`\sum P_l(0)\le1`$; $`P_l(z)`$ and (3.3) for $`z`$ are unchanged; the two measures are replaced by numbers in $`[-|E(S-z)|,|E(S-z)|]`$, so $`Z\subset Z_{c/2}(S)`$. So the two changes named are enough, and the bound is uniform in $`F_2`$. Correct.

**(i) Section 7.** Sentence by sentence: Settled 1 and 2, as far as they are published: F8. Settled 3: F3, F7, F11. Not settled 1, 2, 4: open questions, worded correctly. Not settled 3: F4, F12. New and known: F13, F14. The sentence on Wang is right: version 2, Proposition 7.4 (a pair of slope 1 with injective intercepts, one map with (K), one without) and Proposition 7.5 (for the slopes 1 and 2 the covering conclusions, his condition (X) and Fourier decay in every fixed direction do not imply compactness).

**Section 8.** Items 1, 2, 3 and 9 are correct descriptions of the proofs.

## 4. Second derivations of the critical steps

**4.1 (3.2) to (3.4) without martingales.** Fix $`k\ge l_0`$. For $`q\in H`$ let $`U_wq(𝐚)`$ be the conditional expectation of $`q(𝐚')`$ given $`𝐚`$ under $`\bigotimes_{l\ge k}\pi_{l,w}`$. So $`ℬ_w(p,q)=\langle p,U_wq\rangle`$ and $`U_w=\bigotimes_{l\ge k}U_{l,w}`$. $`U_{l,w}`$ fixes the constants, maps the functions of mean 0 to functions of mean 0, and has the norm $`r_l(w)`$ on them. Let $`H=\bigoplus_AH_A`$, $`A\subset\{k,k+1,\dots\}`$ finite, where $`H_A`$ is spanned by the products of functions of mean 0 of the coordinates in $`A`$; let $`p_A`$ be the component of $`p`$. $`U_w`$ maps $`H_A`$ into $`H_A`$ with norm $`\le r_A(w):=\prod_{l\in A}r_l(w)`$. Therefore

```math
ℬ_w(p,q)=\sum_A\langle p_A,U_wq_A\rangle,\qquad|\langle p_A,U_wq_A\rangle|\le r_A(w)\|p_A\|\|q_A\| .
```

(For fair bits this is $`\sum_A\hat p(A)\hat q(A)\prod_{l\in A}\bar r_l(w)`$, a Walsh expansion.) Put $`N_A(z)=\int_{E^{(k)}}\|(f_z(𝐯_{k-1}(y),\cdot))_A\|^2dy`$. As in (3.3), $`\sum_{A\ne\emptyset}N_A(0)\le1`$ and $`\sum_{A\neq\emptyset}\int N_A(z)dz\le|S|`$. So with L1 and the term $`A=\emptyset`$ (which is $`\Phi`$)

```math
|m_S(z,s)-m_S(z,0)|\le2^{2-k}+2n_k|s|+\sum_{A\ne\emptyset}\bigl(r_A(z)+r_A(z-s)\bigr)N_A(z)^{1/2}N_A(0)^{1/2}.
```

Let $`2^{2-k}+2n_k|s|\le c/2`$, $`Z\subset Z^*`$ and $`\tau>0`$. By $`xy\le\frac12(\tau^{-1}x^2+\tau y^2)`$ with $`x=r_A(z)N_A(0)^{1/2}`$, $`y=N_A(z)^{1/2}`$,

```math
\sum_{A\ne\emptyset}\int_{Z^*}r_A(z)N_A(z)^{1/2}N_A(0)^{1/2}dz\le\frac1{2\tau}\sum_{A\neq\emptyset}N_A(0)\int_{Z^*}r_A^2+\frac\tau2|S|\le\frac1{2\tau}\sup_{l\ge k}\int_{Z^*}r_l^2+\frac\tau2|S|,
```

because $`r_A\le r_l`$ for $`l\in A`$. The best $`\tau`$ gives $`|S|^{1/2}\sup_{l\ge k}(\int_{Z^*}r_l^2)^{1/2}`$. The term with $`z-s`$ gives the same with $`Z^*-s`$. This is (3.4). The text's version follows by collecting the sets $`A`$ with $`\max A=l`$. One sees again what is essential: $`\sum_AN_A(0)\le1`$ is used *before* the integration over $`z`$, which is possible only because the second factor does not depend on $`z`$.

**4.2 Corollary 4.1 without Theorem 4.** Let the event of 3.6 hold. Let $`\eta>0`$, $`|z|\ge\eta`$, $`|s|\le\delta\le\eta/2`$, and let $`k`$ be so large that $`M_k\ge2/\eta`$. Then $`r_l(w)=(1-M_l|w|)_+=0`$ for $`w\in\{z,z-s\}`$ and all $`l\ge k`$, that is, $`\pi_{l,w}=\pi_l\otimes\pi_l`$. By L1, for Borel sets $`A,B`$ and these $`w`$,

```math
|E(A)\cap(E(B)+w)|=\int_{E^{(k)}\cap(E^{(k)}+w)}F_A(y)F_B(y-w)\,dy+O_1(2^{1-k}),\qquad F_A(y)=\pi_{\ge k}\Bigl(\sum_{i< k}\varphi_i(y)+\sum_{l\ge k}v_l\in A\Bigr)\in[0,1],
```

and $`1_{E^{(k)}}F_B`$ is constant on at most $`n_k`$ intervals. So $`R_\delta(z)\le2^{2-k}+2n_k\delta`$ for all $`|z|\ge\eta`$. Choose first $`k`$, then $`\delta`$: $`\sup_{|z|\ge\eta}R_\delta(z)\to0`$. $`\mu`$ has no atoms. By Theorem 3(b), second statement, (K)$`_E`$ holds. This uses L1, L2, L3 and Theorem 3, but not 3.2 to 3.4. So the Corollary has two proofs that are independent in their main step.

## 5. Proofs of the remarks R1, R2, R3

**R1. Continuous distributions: (K) can fail.** *In Corollary 4.1 let the $`\xi_{l,j}`$ be replaced by independent random variables $`U_{l,j}`$ with the uniform distribution on $`[0,1]`$. Then almost surely there are numbers $`\omega_l`$ with $`0<\omega_l\le4^{-l}\rho_l^l`$, $`\omega_{l+1}\le\frac14\omega_l`$ such that (K)$`_E`$ fails for the map $`\alpha(y)=y+\sum_l\omega_lU_{l,\lfloor M_ly\rfloor}`$ on $`E`$.*

*Proof.* Almost surely the numbers $`U_{l,j}`$ are linearly independent over $`ℚ`$ (countably many relations, each of probability 0). Fix such values. We choose *rational* $`\omega_l`$; then the numbers $`\omega_iU_{i,j}`$ are linearly independent over $`ℚ`$ as well. If $`\omega_1,\dots,\omega_l`$ are chosen, Kronecker's theorem gives $`\lambda_l>0`$ with

```math
|\lambda_l\omega_iU_{i,j}|_{𝕋}\le2^{-l}/l\ (i< l,\ j< M_i),\qquad|\lambda_l\omega_lU_{l,j}+lj/M_l|_{𝕋}\le2^{-l}\ (j< M_l).
```

Then choose $`\omega_{l+1}\le2^{-l}/\lambda_l`$, small enough for the other conditions. For $`y\in E`$ in the cell $`j`$ of level $`l`$, $`\lambda_l\beta(y)+ly`$ is mod 1 the sum of the terms with $`i<l`$, of $`\lambda_l\omega_lU_{l,j}+lj/M_l`$, of $`l(y-j/M_l)\in[0,l/M_l]`$ and of $`\lambda_l\sum_{i>l}\omega_iU_{i,\cdot}\le\frac43\lambda_l\omega_{l+1}`$. So $`|\lambda_l\beta(y)+ly|_{𝕋}\le4\cdot2^{-l}+l/M_l\to0`$ uniformly on $`E`$, and $`|\int_Ee(\lambda_l\beta(y)+ly)dy|\to|E|`$. So $`(*)_1`$ fails, and (K)$`_E`$ fails. The map is in $`C^\infty`$ by Lemma L2 with $`a_l(y)=U_{l,\lfloor M_ly\rfloor}\in[0,1]`$. $`\square`$

If the $`\omega_l`$ are chosen such that also $`4\omega_{l+1}\le\omega_l\min_{j\ne j'}|U_{l,j}-U_{l,j'}|`$, then $`\beta`$ is injective on $`E`$ (look at the first level at which two points of $`E`$ lie in different cells).

So the statement of Corollary 4.1 "for all admissible $`\omega_l`$" is false for uniformly distributed increments. On the other hand (K) holds almost surely for $`\sum2^{-l^2}X_{l,i}`$ on $`2^l`$ cells (Paper 1, Example (4)). So for continuous distributions both cases occur. For two-valued increments and rapidly growing $`M_l`$ the size of the $`\omega_l`$ has no influence (Corollary 4.1).

**R2. (I1) to (I3) exclude injective $`\beta`$.** *If $`|E|>0`$ and (I1) to (I3) hold, then $`\beta`$ is not injective on $`E`$.*

*Proof.* Suppose that $`\beta`$ is injective on $`E`$. Let $`l\ge l_0`$; $`C`$ denotes numbers that do not depend on $`l`$.

*Step 1: a translation acts on each increment separately.* Let $`\eta\in(0,1)`$ with $`|E\cap(E+w)|\ge\frac12|E|`$ for $`|w|<\eta`$. $`𝐯(y)`$ determines $`\beta(y)`$ and hence $`y`$. So for $`|w|<\eta`$ the compact set $`\Gamma_w=\{(𝐯(y),𝐯(y-w)):y\in E\cap(E+w)\}`$, which carries $`\lambda_w`$, contains for every $`𝐯`$ at most one point $`(𝐯,𝐯')`$. By L1 with $`k=l`$, $`\lambda_w^{(l)}(\Omega^2\setminus\Gamma_w)\le2^{1-l}`$. Fix all coordinates of $`𝐯`$ and $`𝐯'`$ except the $`l`$-th ones. The section of $`\Gamma_w`$ contains for every $`a\in V_l`$ at most one pair $`(a,a')`$, so its $`\pi_{l,w}`$-measure is at most $`\sum_a\max_{a'}\pi_{l,w}(a,a')=:1-e_l(w)`$. Under $`\lambda_w^{(l)}`$, whose total mass is $`\ge\frac12|E|`$, the $`l`$-th pair is independent of the other coordinates. So $`\frac12|E|\,e_l(w)\le2^{1-l}`$. Let $`\tau_{l,w}(a)`$ be a value $`a'`$ with the largest $`\pi_{l,w}(a,a')`$. By (1.7), for the indicator function of $`\{a'\ne\tau_{l,w}(a)\}`$,

```math
\bigl|\{y\in E\cap(E+w):\ \varphi_l(y-w)\ne\tau_{l,w}(\varphi_l(y))\}\bigr|\le e_l(w)+2^{-l}\le\epsilon_l:=C2^{-l}\qquad(|w|<\eta).\qquad(R)
```

*Step 2: for large $`l`$, $`\varphi_l`$ has a value on a set of measure $`\ge c_2`$, where $`c_2>0`$ does not depend on $`l`$.* Let $`I`$ be an interval with $`|I|<\eta`$, $`|E\cap I|\ge0.99|I|`$, and $`c_2=|I|/1000`$. Let $`\varphi=\varphi_l`$ and $`g(s)=|I|^{-1}|\{x\in E\cap I:x+s\in E,\varphi(x+s)\ne\varphi(x)\}|`$. $`g`$ is continuous and $`g(0)=0`$. Suppose that $`g(s)\ge\frac1{10}`$ for some $`|s|\le c_2`$. Then, possibly after a reflection, there is $`t\in(0,c_2]`$ with $`g(t)=\frac1{10}`$ and $`g(s)\le\frac1{10}`$ for $`|s|\le t`$. For $`0<s<t`$ we have $`g(s)+g(t-s)\ge g(t)-0.012`$, because $`\varphi(x+t)\ne\varphi(x)`$ implies $`x+s\notin E`$ or $`\varphi(x+s)\ne\varphi(x)`$ or $`\varphi(x+t)\ne\varphi(x+s)`$. So $`\int_0^tg\ge0.044\,t`$.

Choose $`y`$ uniformly in $`E\cap I`$, and then $`y'`$ uniformly in the set of all $`y'\in E`$ with $`|y'-y|<t`$, $`\varphi(y')=\varphi(y)`$; let $`n(y)\le2t`$ be the measure of this set, which is positive for almost all $`y`$. The density of $`y'`$ is at most $`2/|E\cap I|`$: if $`Y`$ is the set of the $`y\in E`$ with $`\varphi(y)=\varphi(y')`$ and $`0\le y-y'<t`$, or the one with $`0\le y'-y<t`$, then $`n(y)\ge|Y|`$ for $`y\in Y`$, so $`\int_Ydy/n(y)\le1`$. So by (R), for $`|w|\le|I|`$, the probability that $`y-w,\,y'-w\in E`$ and $`\varphi(y-w)\ne\varphi(y'-w)`$ is at most $`3\epsilon_l/|E\cap I|`$. Integrate this over $`|w|\le|I|`$. As $`x=y-w`$ runs through an interval that contains $`I`$, the mean value of $`g(y'-y)`$ is at most $`6\epsilon_l/|E\cap I|`$. On the other hand, this mean value is at least

```math
\frac1{2t\,|I|}\int_{|s|< t}g(s)\,\bigl|\{y\in E\cap I:y+s\in E,\ \varphi(y+s)=\varphi(y)\}\bigr|\,ds\ge\frac{0.87}{2t}\int_0^tg(s)\,ds\ge0.019 .
```

For large $`l`$ this is impossible. So for large $`l`$ we have $`g<\frac1{10}`$ on $`[-c_2,c_2]`$. Then the mean value over $`x\in E\cap I`$ of $`|\{x'\in E:|x'-x|<c_2,\varphi(x')=\varphi(x)\}|`$ is at least $`2c_2\cdot0.87>c_2`$, and the claim follows.

*Step 3: such a set is almost a union of fixed pieces of $`E`$.* For large $`l`$ let $`F_l=\{y\in E:\varphi_l(y)=a_l\}`$ with $`|F_l|\ge c_2`$. Let $`0<\eta'\le\eta`$ with $`|E\setminus(E+w)|\le\frac12c_2`$ for $`|w|<\eta'`$. The number $`c(w)=|\{y\in F_l:y-w\in F_l\}|`$ is continuous in $`w`$ and $`c(0)=|F_l|\ge c_2`$. By (R), $`c(w)\le\epsilon_l`$ if $`\tau_{l,w}(a_l)\ne a_l`$, and $`c(w)\ge|F_l\cap(E+w)|-\epsilon_l\ge\frac12c_2-\epsilon_l`$ if $`\tau_{l,w}(a_l)=a_l`$. So for large $`l`$ the second case holds for all $`|w|<\eta'`$, and by (R) $`|\{y\in F_l:y-w\in E\setminus F_l\}|\le\epsilon_l`$ for these $`w`$. Divide $`[0,1]`$ into finitely many intervals of length $`<\eta'`$, and let $`E_1,\dots,E_N`$ be their intersections with $`E`$ that have positive measure. Integration over $`w`$ gives $`|E_i\cap F_l|\,|E_i\setminus F_l|\le2\eta'\epsilon_l`$. So each $`E_i`$ is, up to a set of measure $`\le C2^{-l}`$, contained in $`F_l`$ or disjoint from $`F_l`$.

*Step 4: end.* Suppose that for infinitely many $`l`$ at least one $`E_i`$ is almost disjoint from $`F_l`$. For infinitely many of these $`l`$ the set of the other indices $`i`$ is the same, and along these $`l`$ the sets $`F_l`$ converge in measure to a set $`A`$ with $`c_2\le|A|<|E|`$. But by L1 with $`w=0`$, $`|F_l\cap F_{l'}|=|F_l||F_{l'}|/|E|+o(1)`$ for $`l<l'`$, $`l\to\infty`$. So $`|A|=|A|^2/|E|`$, a contradiction. Hence $`|E\setminus F_l|\le C2^{-l}`$ for all large $`l`$, and for large $`k`$ the set $`\bigcap_{l\ge k}F_l`$ has positive measure. On this set $`\beta`$ has only finitely many values, against injectivity. $`\square`$

**R3. The map $`\alpha_+`$ of 1K, Corollary 4.** *There $`\varphi_l(y)=(i_l(y)^2\bmod p_l)/(r_lp_l)`$, $`i_l(y)=\lfloor p_l\{q_ly\}\rfloor`$ (with the integers $`r_l`$ of 1K; the maximal correlation is always written $`r_l(w)`$), $`E=E_+`$, (K)$`_E`$ holds and $`\mu`$ has no atoms. (I1) to (I3) hold, but $`r_l(w)\to1`$ as $`l\to\infty`$, uniformly in $`w`$, and $`R_\delta(z)\ge\frac14|E\cap(E+z)|`$ for all $`z\inℝ`$, $`\delta>0`$. So (1.8), (1.9) and the condition in Theorem 3(b) fail.*

*Proof.* Let $`n_i=p_iq_i`$, $`\rho_i=2^{-i-3}/n_i`$ and let $`E^{(l)}`$ be $`[0,1]`$ without the open intervals of radius $`\rho_i`$ about the points of $`n_i^{-1}ℤ`$, $`i<l`$. Then (I1), (I2) hold up to a null set (1K, proof of Lemma 9). (I3) holds: on each of the at most $`2n_{l-1}`$ intervals of $`E^{(l)}\cap(E^{(l)}+w)`$ on which the earlier increments are constant, the pair $`(\varphi_l(y),\varphi_l(y-w))`$ has the period $`1/q_l`$, and $`n_{l-1}/q_l\le4^{-l}`$; the error in (1.7) is at most $`4n_{l-1}/q_l+2|E^{(l)}\setminus E^{(l+1)}|\le2^{-l}`$ for large $`l`$. Here $`\pi_{l,w}`$ is the law of $`(i^2,i'^2)`$ mod $`p=p_l`$, $`i`$ uniform mod $`p`$, where $`i'=i-j`$ with probability $`1-\theta`$ and $`i'=i-j-1`$ with probability $`\theta`$ if $`q_lw\equiv(j+\theta)/p`$ mod 1.

Functions of $`i^2`$ are the even functions of $`i`$. For $`\psi_k(i)=\cos(2\pi ki/p)`$, $`k\not\equiv0`$, one has $`𝔼[\psi_k(i')|i^2]=\bigl((1-\theta)\cos\frac{2\pi kj}p+\theta\cos\frac{2\pi k(j+1)}p\bigr)\psi_k(i)`$. Let $`K=\lfloor p^{1/3}\rfloor`$. By Dirichlet there is $`1\le k\le K`$ with $`|2kj/p|_{𝕋}\le1/K`$. Then the first cosine is $`\pm1`$ up to $`5/K^2`$ and the second one differs from it by at most $`2\pi K/p`$. So $`r_l(w)\ge1-5K^{-2}-2\pi K/p\to1`$, uniformly in $`w`$. (For any other choice of $`\pi_{l,w}`$ that satisfies (1.7) the same holds uniformly on $`\{w:|E\cap(E+w)|\ge c\}`$, for every $`c>0`$, because the functions $`\psi_k`$ are bounded.) So there is $`\eta>0`$ with $`r_l(w)\ge\frac12`$ for all $`|w|<\eta`$ and all large $`l`$, and (1.9) fails. (1.8) fails for every non-empty translation-invariant family: if $`|Z_c(S_0)|>0`$ and $`z_0`$ is a point of density of $`Z_c(S_0)`$, then $`Z_c(S_0-z_0)=Z_c(S_0)-z_0`$ has positive measure in $`(-\eta,\eta)`$.

For the statement on $`R_\delta`$ let $`A`$ be a Borel set with $`E(A)=\{y\in E:\cos(2\pi i_l(y)/p)>0\}`$; it exists for large $`l`$, because $`\beta(y)`$ determines $`\varphi_l(y)`$ (1K, Section 5.2). Two half circles with the distance $`t`$ have the overlap $`\frac12-|t|_{𝕋}`$. So as in (I3) $`|E(A)\cap(E(A)+w)|=|E\cap(E+w)|(\frac12-|q_lw|_{𝕋})+o(1)`$ as $`l\to\infty`$, uniformly in $`w`$. For given $`z`$ there is $`|s|\le1/q_l`$ for which $`|q_l(z-s)|_{𝕋}`$ and $`|q_lz|_{𝕋}`$ differ by $`\frac14`$. Let $`l\to\infty`$. For $`c<\frac14|E|`$ the set $`P_\delta(c)`$ therefore contains an interval around 0 that does not depend on $`\delta`$, and the condition in Theorem 3(b) fails. $`\square`$

No statement of the text is contradicted: (1.9) and Theorem 3(b) are only claimed to be sufficient. But for increments with many values the maximal correlation is too large a quantity, and in this respect the two sufficient conditions are far from necessary.

## 6. Attempts to break the statements

*By examples.* (i) Finitely many values: $`V_l=\{0\}`$ for large $`l`$, $`r_l=0`$, Theorem 4(b) gives (K), as it should. (ii) Periodic fair bits $`\varphi_l=\omega_l1[\{q_ly\}<\frac12]`$ with separated scales: $`\bar r_l(w)=1-4|q_lw|_{𝕋}`$, (1.10) fails for an interval $`S`$, so (K) fails by (c); directly, $`|\int_Ee(\kappa_l\beta+q_ly)dy|\to\frac2\pi|E|`$, so $`(*)_1`$ fails. Consistent. (iii) Rare bits (1K, Theorem 5): there $`r_l(w)`$ is near 1 for $`w`$ near $`q_l^{-1}ℤ`$, and for $`S=\{t\in I:|q_lt|_{𝕋}\le1/p_l\}`$ the set $`Z_c(S)`$ is essentially $`S`$; so (1.8) fails for the family of all Borel sets, in accordance with the failure of (K), although the variance of each increment tends to 0. (iv) Injective $`\beta`$: excluded by (I1) to (I3), R2. (v) Many values: R3. (vi) Continuous distributions: R1.

*By computation (evidence only, no part of a proof).* All programs are in `checks/slope-1-sufficient-conditions/`.

* `test_A_bilinear_form.py`: (3.1) by full enumeration with random alphabets and random couplings with common marginals, 40 digits. The identity and the vanishing of the mixed terms hold to $`10^{-30}`$; the largest quotient $`|ℬ_w(\Delta_lp,\Delta_lq)|/(r_l\|\Delta_lp\|\|\Delta_lq\|)`$ is 1 (attained).
* `test_B_main_estimate.py`: (3.2) and (3.3) for maps with 4 levels (periodic and random bits), with the *measured* defects of (1.7) in the place of $`2^{-l}`$: about 1800 non-trivial cases, largest quotient of the two sides 0.65; (3.3) exact for step functions in 30 cases.
* `test_C_lemma_L3.py`: L3 for all shifts $`q/M`$, all runs of cells and all signs: largest deviation 0.021, 0.017, 0.0125 for $`M=2^{12},2^{13},2^{14}`$; the bounds $`3M^{-1/4}`$ are 0.375, 0.315, 0.265.
* `test_D_remarks.py`: an instance of the mechanism of R1. (The first half of the file tests an inequality between $`r_l`$ and $`e_l`$ that the final version of this report does not use.)
* `test_E_squares.py`: $`\min_wr_l(w)=0.52,\ 0.66,\ 0.86,\ 0.92,\ 0.95,\ 0.96`$ for $`p=7,13,31,61,101,151`$ (R3).
* `test_F_injective_excluded.py`: the inequalities in Step 2 of R2 in a discrete model, for 24 step functions of six kinds with holes in $`E`$.

## 7. Literature

*Read:* Z. Wang, *Compactness of bilinear averages along smooth curves*, Hexagon 2612.09441, version 2 (30 December 2026), completely, in the TeX source (on 31 December version 2 is the current one); Mossel, arXiv:math/0703683v6, Section 2; Peyre, arXiv:1004.1602v2, Section 1.1; of Paper 1 the introduction, the section on Theorem B and Proposition G, and the examples.

*Searched:* the complete Hexagon listings of November and December 2026 (13850 titles, filtered by key words), about 25 queries on arXiv and 5 on OpenAlex (bilinear averages, nonlinear Roth, trilinear smoothing, flat and convex curves, compactness and compensated compactness, maximal correlation, noise correlation, Efron–Stein, random flat maps).

*Result:* I found nothing that contains Theorem 3 or 4 or Corollary 4.1. For the papers other than those listed under "Read" I judged by title and abstract or by a key word search in the text. I do not cite them.

## 8. What I did not check

Theorems 1 and 2 and Corollary 5 of the audited version were not part of this audit and are not published. I also did not check the proofs in 1G, 1K and S1, and not the search described in l. 333, because the record named there was not part of the material. The public versions of 1G and 1K with small corrections were not compared with the background copies.
