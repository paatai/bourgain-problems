*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The findings F1 and F3 to F9 are carried out in `NOTE-SLOPE-1.md`. Section 4 proves the two theorems for all smooth maps; Section 7 contains an example that has had no audit of its own (added on 31 December 2026: it was audited later, as Proposition G of the paper `papers/p063-bilinear-averages-constant-slopes.pdf`, see `PAPER-AUDIT-CONSTANT-SLOPES.md`, Sections 3 and 9.1). sha256 of the original report: 43173d6a7787e1eb45ddafef79a6da1cf816bc6d225d6842d8183dd5ce24d260; only names of files are changed here, and one dated remark is added in Section 6.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit: slope 1 (`NOTE-SLOPE-1.md`) and the two theorems for all smooth maps

30 December 2026. Independent referee (AI agent). Nothing was committed, pushed or posted.

**Summary.**

* OBJECT 1: every numbered statement is correct and completely proved, relative to the results it quotes. Only some remarks need changes.
* OBJECT 2: both theorems follow from the named pieces **without any use of Wang's preprint**. The chain lacks one line, for (D<sub>1</sub>) in the decay theorem; I supply it (F2).
* Two remarks in OBJECT 1 claim more than is proved (F1).
* The text leaves open whether (K) can hold at all when $`|E_s|>0`$. It can (F3, Section 7).

**Texts.** "l." means line numbers in these files.

| Name here | File | sha256 (first 16) |
|---|---|---|
| OBJECT 1 | first version of `NOTE-SLOPE-1.md` (20173 bytes) | `f8b431669d9b14d5` (checked) |
| v1 | first version of `NOTE.md`; Section 5 of it is Section 4 in `NOTE.md` | `41d9ca88cdec27ed` |
| S0 | first version of `NOTE-SLOPE-0.md` | `ecefcdae22090b1a` |
| VAR | first version of `NOTE-VARYING-SLOPE.md` | `09aea4da54bc6073` (checked) |
| S0 audit | `AUDIT-SLOPE-0.md` | `b4045c6b12c235e8` |
| Wang | Z. Wang, *Compactness of bilinear averages along smooth curves*, Hexagon 2612.09441v1 (27 December 2026, date as in v1), TeX source | `2f76f4047b785823` |

**Notation** (as in OBJECT 1). $`T_\omega(f,g)(x)=\int f(x+\alpha(y))g(x+y)\omega(y)dy`$, and (1.1) is $`\|T_\omega(f,g)\|\le\|\omega\|\|f\|\|g\|`$. (K): the image of the unit balls, restricted to $`[0,1]`$, is relatively compact in $`L^2[0,1]`$. (D<sub>r</sub>): $`\|T_\omega(f,g)\|_{L^r(Q)}\to0`$ uniformly for unit vectors with $`\hat f=0`$ on $`(-N,N)`$, $`N\to\infty`$, for each compact interval $`Q`$. $`U=\{\tau\ne0\}`$, $`E_a=\{y\in U:\alpha'(y)=a\}`$, $`𝒜=\{a:|E_a|>0\}`$, $`\beta(y)=\alpha(y)-y`$.
$`(\ast)_a`$: $`\sup_\lambda|\int_{E_a}\tau e(\lambda\beta+my)dy|\to0`$ as $`|m|\to\infty`$. $`(\ast\ast)_a`$: $`\sup_\mu|\int_{E_a}\tau e(\lambda\alpha+\mu y)dy|\to0`$ as $`|\lambda|\to\infty`$. (1.3): there are no real $`c,A,B`$ with $`cAB\ne0`$ and $`e^{c\alpha(y)}=Ae^{cy}+B`$ on a subset of $`U`$ of positive measure.

## 1. Verdicts

**OBJECT 1, numbered statements**

| Statement | Lines | Verdict | Remark |
|---|---|---|---|
| (2.1), (E1)–(E3) for $`-S`$, (2.2) | 50–63 | VALID | |
| Theorem D | 20–22, 65–71 | VALID | |
| Corollary D.1 | 24, 73–76 | VALID | |
| Corollary D.2 | 26–28, 78–79 | VALID | uses Wang through v1, Cor. 1.4; Section 4 removes this |
| Theorem E (i) | 32–36, 85–90 | VALID | |
| Theorem E (ii) | 38, 92–100 | VALID | |
| Theorem E (iii) | 40, 102–108 | VALID | |
| Corollary E.1 | 42–43, 110 | VALID | uses Wang as D.2 does |
| Proposition F, (4.1) | 118–132 | VALID | |

**OBJECT 1, text without number**

| Text | Lines | Verdict | Remark |
|---|---|---|---|
| Remark after Corollary E.1 | 45–46 | VALID WITH MINOR FIXES | F1 |
| Discussion after Proposition F | 134–136 | VALID | |
| First sentence of 4.1, Section 4.2 | 116, 140–148 | VALID WITH MINOR FIXES | F1, F5, F9 |
| Section 5 | 150–158 | VALID WITH MINOR FIXES | F3, F4, F6–F9 |

**OBJECT 2**

| Statement | Verdict | Remark |
|---|---|---|
| Theorem (decay, all smooth maps) | VALID WITH MINOR FIXES | The statement is correct. One line must be added to the chain (F2). |
| Theorem (compactness) | VALID | |

Both verdicts are relative to v1 (Theorem A, Lemmas 1.1, 1.2, (W0)), S0 (Theorem C') and VAR (Theorem 1, Section 2); see Section 8. There is no GAP and nothing INVALID.

## 2. Findings

All findings are minor. None affects a numbered statement of OBJECT 1.

**F1. Two remarks claim more than is proved (l. 45–46 and l. 147–148; also the wording of l. 116).**
L. 45: "On $`E_s`$ such an answer is impossible". L. 147: "A condition that uses only the numbers $`\int_S\tau e(\lambda\beta+my)dy`$ one at a time cannot be sufficient, by v1, Theorem B."
The second sentence is false as written: $`(\ast\ast)^S`$ is such a condition, and by Theorem D it is sufficient for (K). (It is not necessary, and it never holds for $`S\subset E_s`$ with $`|S|>0`$.) What v1, Theorem B proves is that (1.3) and $`(\ast)_1`$ are not sufficient. A precise impossibility statement is true and easy:

> *Let $`𝒞`$ be a class of sequences $`(\lambda_j,m_j)`$ that depends neither on the map nor on $`\tau`$. The condition "$`\int_{E_1}\tau e(\lambda_j\beta+m_jy)dy\to0`$ for all sequences in $`𝒞`$" is not equivalent to (K) of $`\tau1_{E_1}`$ for all maps and all $`\tau`$.*
> Proof. Suppose $`𝒞`$ contains a sequence for which $`|m_j|`$ does not tend to $`\infty`$. Then $`m_j\to m_0`$ along a subsequence. For $`\alpha=y+b`$ (K) holds, but the modulus of the integral tends along this subsequence to $`|\int\tau e(m_0y)dy|`$, which is not 0 for a suitable $`\tau`$. So the condition fails although (K) holds. If $`|m_j|\to\infty`$ for all sequences in $`𝒞`$, the condition follows from $`(\ast)_1`$. In v1, Theorem B, $`(\ast)_1`$ holds and (K) fails.

*Corrected text.* L. 45: "On $`E_s`$ these conditions are not sufficient: in the example of v1, Theorem B, …". L. 116: "(1.3) and $`(\ast)_1`$ do not suffice on $`E_s`$." L. 147–148: "$`(\ast)^S`$ is not sufficient, by v1, Theorem B; and no condition of the form '$`\int_S\tau e(\lambda_j\beta+m_jy)dy\to0`$ for all sequences of a fixed class' is equivalent to (K) for all maps", with the proof above.

**F2. One line is missing in the chain for (D<sub>1</sub>) (OBJECT 2; VAR, Theorem 1 and Section 2, l. 91–94).**
VAR treats decay only in $`L^2(Q)`$, that is (D<sub>2</sub>). The decay theorem also needs: if $`\tau`$ has (D<sub>1</sub>), then (1.3) holds.
*Repair (complete).* In VAR, Section 2, $`h_t`$ is supported in $`[0,1]`$ and $`|h_t|\le\|\phi_3\|_\infty`$. So
```math
|\Lambda_w(f_t^N,g_t,h_t)|\le\|\phi_3\|_\infty\|T_w(f_t^N,g_t)\|_{L^1[0,1]} .
```
For fixed $`N`$ the left side tends to $`|\ell|>0`$ as $`t\to\infty`$. Hence for every $`N`$ the supremum in (D<sub>1</sub>) with $`Q=[0,1]`$ is at least $`|\ell|/(\|\phi_1\|\,\|\phi_2\|\,\|\phi_3\|_\infty)>0`$, and (D<sub>1</sub>) fails.

**F3. The paragraph "Not settled" is slightly wrong and incomplete (l. 155).**
(a) "Known there: $`(\ast)_1`$ is necessary". For (K) of $`\tau1_{E_s}`$ the necessary condition is $`(\ast)^{E_s}`$. $`(\ast)_1`$ is necessary for (K) of $`\tau1_{E_1}`$, but not for (K) of $`\tau1_{E_s}`$: it also contains $`(\ast)^{E_R}`$, which can fail (example 3d in Section 5). Take a map that is as in 3d near one interval and as in Section 7 near a disjoint one, and a $`\tau`$ without zeros on both. Then $`|E_s|>0`$ and $`\tau1_{E_s}`$ has (K), but $`(\ast)_1`$ fails. In v1, Theorem B, the two conditions agree, since there $`E_s=E_1`$ up to a null set.
(b) The text does not say whether (K) can hold when $`|E_s|>0`$. If it never could, "$`|E_s|=0`$" would be the missing condition and Corollary E.1 would be a complete answer. It can hold: see Section 7.
*Corrected text:* "Known there: $`(\ast)^{E_s}`$ is necessary and not sufficient (v1, Theorem B); the inequality of Proposition F is necessary; Wang's window test is necessary and sufficient but not explicit. Both cases occur: $`\tau1_{E_s}`$ does not have (K) in v1, Theorem B, and there are maps with |E<sub>s</sub>| = |E<sub>1</sub>| > 0 for which it has (K). So the condition on $`E_s`$ in Corollary E.1 cannot be replaced by $`|E_s|=0`$."

**F4. Nothing is said about rates (Section 1.2, l. 152).** S0 says that no rate is obtained. OBJECT 1 does not, although it answers a question of Bourgain whose Lemma 5 has a power rate $`N^{-\delta}`$. *Add in Section 5(a):* "All decay statements are qualitative; no rate is obtained."

**F5. Wording in 4.2.** L. 143, "the extremal inputs are concentrated …": it is not shown that these inputs are extremal. Write "the inputs that violate (K) ($`F_k`$, $`G_k`$ in v1, Section 3.3)". L. 142, "As in Section 2, (K) for the slope 1 means …": the implication from (K) is Step 1 of the proof of Proposition F; only the converse is the argument of Section 2.

**F6. Reference (l. 157).** 'Proposition "weak"' is the LaTeX label in Wang's source. In the paper it is Proposition 2.1.

**F7. Dependence on Wang (l. 78, 110, 157–158); information.** v1, Corollary 1.4 uses (W1) and (W2), which v1 takes from Wang's Theorems 1.1 and 1.2, but not (W3), his Proposition 2.1. (Wang's own proof of (W1) uses Proposition 2.1, so the sentence in l. 157–158 is not wrong.) By Section 4, (W1) can be replaced by VAR, Theorem 1, and (W2) by VAR, Section 2, with F2. *Suggested text:* "Corollaries D.2 and E.1 can also be proved without Wang's results, see …". The credit to Wang for the condition (1.3), the reduction to the sets $`E_a`$ and the answer when $`𝒜=\emptyset`$ should stay.

**F8. Attribution (l. 157); information.** The change of variables of Section 2 is already in v1, Section 5, item 5. The S0 audit, Section 4(h), derives from it that $`(\ast\ast)_1`$ implies decay for $`\tau1_{E_1}`$, gives another proof of the second statement of Theorem D, and states the decay criterion for all smooth maps. A reference would be in order. It is also an independent confirmation.

**F9. Wang's test for the weight $`\tau1_{E_s}`$ (l. 140, 155); information.** Wang states his test (Theorem 1.2, (1.7)) for the weight $`\tau1_{E_1}`$ with smooth $`\tau`$. OBJECT 1 uses it for $`\tau1_{E_s}`$. This is justified, but one sentence should say why: the proof in his Section 4 uses about the weight only that it is bounded with compact support and vanishes off $`E_1`$ (this enters in his Lemma 4.1).

## 3. OBJECT 1: what was re-derived

I read the text line by line and re-derived every step, twice.

**Change of variables (l. 50–53).** With $`u=x+y`$ and then $`y=-s`$, one has $`x=u+s`$ and $`\int T_\omega(f,g)h=\iint f(u+\beta(-s))h(u+s)g(u)\omega(-s)\,du\,ds`$. So in S0, Theorem C', one has $`F=f`$, $`G=h`$, $`H=g`$: the test function $`h`$ takes the place of the second input. Correct.

**(E1)–(E3) for the pieces $`E`$ of $`-S`$ (l. 55–60).** (E1) is clear. (E2): $`\beta'=0`$ on $`S`$ and $`|\beta''|=|\alpha''|\le2C_2`$, so Taylor's formula at a point of $`S`$ gives $`|\beta(y)-\beta(y')|\le C_2|y-y'|^2`$. (E3): $`b_1/\tau\in L^1(|\tau|1_S\,dy)`$, trigonometric polynomials are dense there, a factor $`e(n_ky)`$ only shifts $`\mu`$, and the supremum over all $`\mu`$ does not change under $`\mu\to-\mu`$. Correct. The proof of Theorem C' uses only (E1)–(E3); I checked this in S0, Sections 1.4–8.

**"Theorem C' implies Theorem C" for this weight, and high frequencies in either function (l. 62–63).**
*First supremum* ($`\hat f=0`$ on $`(-N,N)`$). Approximate $`\omega^-\cdot1_E`$ in $`L^2(E)`$ by $`q=\sum c_ke(n_k\cdot)`$. As $`e(n_ks)h(u+s)=e(-n_ku)[e(n_k\cdot)h](u+s)`$, only $`h`$ and $`g`$ are modulated, and the frequencies of $`f`$ stay.
*Second supremum* ($`\hat h=0`$ on $`(-N,N)`$). The part $`f_2`$ of $`f`$ with frequencies $`\ge L`$ is small by the first supremum. For the rest $`T^-(f_1,h)=\sum_m\frac1{m!}f_1^{(m)}h_m`$ with $`\hat h_m(\eta)=\hat h(\eta)\int\omega^-(s)\beta^-(s)^me(\eta s)ds`$. For fixed $`L`$ this tends to 0 as $`N\to\infty`$, uniformly in $`f,h`$, by the Riemann–Lebesgue lemma.
Both are correct.
*Independent check.* $`\beta^-(s)=\alpha(-s)+s`$ is itself a smooth map, and its derivative $`1-\alpha'(-s)`$ vanishes exactly on $`-\{\alpha'=1\}`$. So for $`S=E_1`$, $`T^-`$ is the operator of S0 for the map $`\beta^-`$ and the weight $`\tau(-s)`$ on its zero-slope set $`-E_1`$. $`(\ast\ast)_1`$ for $`(\alpha,\tau)`$ is $`(\ast\ast)_0`$ for this pair, and (2.2) is literally S0, Theorem C.

**Second statement of Theorem D (l. 67–69).** Both $`f`$ and $`h`$ must be split, and they are. For almost every $`s`$ the Fourier transform of $`f_1(\cdot+\beta^-(s))h_1(\cdot+s)`$ lives in $`[-\frac N2,\frac N2]+[-\frac N2,\frac N2]=[-N,N]`$, so $`T^-(f_1,h_1)`$ pairs to 0 with $`g`$. The two other terms are bounded by $`\delta_{N/2}`$ (for $`f_2,h`$) and $`\delta'_{N/2}`$ (for $`f_1,h_2`$). Correct. The second proof mentioned in F8: for low-frequency $`f_1`$ expand $`f_1(x+y+\beta(y))`$ in powers of $`\beta(y)`$; $`f_1^{(m)}g`$ keeps high frequencies, and $`\int\omega\beta^me(\eta y)dy\to0`$.

**(K) and Corollary D.1 (l. 70–76).** The $`P_N`$-argument is right (Bernstein, Arzelà–Ascoli). In D.1, (2.3) is correct. The part of $`\hat\chi(\cdot-\lambda_j)`$ on $`(-|\lambda_j|/2,|\lambda_j|/2)`$ tends to 0 in $`L^2`$, so (D<sub>1</sub>) fails with $`N=|\lambda_j|/2`$, $`Q=[0,1]`$.

**(W0) (l. 83).** $`T_{\omega e(n\cdot)}(f,g)=e(-n\,\cdot)T_\omega(f,e(n\,\cdot)g)`$ changes only $`g`$ and the output. So (K), (D<sub>1</sub>) and (D<sub>2</sub>) pass to $`\omega q`$ for trigonometric polynomials $`q`$, and then to $`\omega b`$ by approximation in $`L^2(|\omega|^2dy)`$ and (1.1). For a countable partition the tail has norm at most $`\|\omega1_{\bigcup_{k>K}P_k}\|\to0`$. Correct for all three properties, elementary, and valid for every measurable map.

**The partition (l. 85–90).** (a) $`\nu_{S'}=\rho\nu_S`$ with $`0\le\rho\le1`$; approximate $`\rho`$ in $`L^1(\nu_S)`$. (b) Make the $`S_k`$ disjoint by (a); then $`\sum\nu_{S_k}`$ converges in total variation. The union of a maximizing sequence for $`|S|`$, $`S\inℱ`$, is in $`ℱ`$, so the maximum is attained. $`E_d`$ is unique because, up to null sets, it consists of the points whose level set in $`E_1`$ has positive measure. The rest of the uniqueness is as written. Correct.
Two remarks. The partition depends only on $`U`$ and $`\alpha`$, not on $`|\tau|`$, because Rajchman measures are stable under $`L^1`$ densities. If $`\nu|_B`$ is the Rajchman part of $`\nu`$, then $`E_R=E_1\cap\beta^{-1}(B)`$ up to a null set; so "has no Rajchman part" in Section 5(c) means the same as the third property in (i).

**Theorem E(ii) (l. 92–100).** $`E_d`$: convolution of $`F=f(\cdot+t)g`$, $`\|F\|_1\le1`$, with a kernel in $`L^2`$. Correct. $`(\ast)^S\Rightarrow(\ast\ast)^S`$ for $`S=E_R`$: for $`|\mu|\ge M`$ use $`(\ast)^S`$. For each fixed $`\mu`$ the image of $`\tau e(\mu\cdot)1_S\,dy`$ is $`\rho_\mu\nu_S`$ with $`|\rho_\mu|\le1`$, so its Fourier transform tends to 0; this is uniform for $`|\mu|\le M`$ by the Lipschitz constant $`2\pi\int_S|\tau||y|dy`$. Correct.

**Theorem E(iii), Corollary E.1 (l. 102–110).** $`(\ast)_1\Rightarrow(\ast)^S`$ for all Borel $`S\subset E_1`$: correct (for real $`n_k`$, $`|m+n_k|\to\infty`$ still). A Rajchman measure has no atoms (Wiener). I also re-derived v1, Lemma 1.1(i)–(iii) and Lemma 1.2; they are correct. The claim in l. 45 that "discrete plus Rajchman" implies $`|E_s|=0`$ is right.

**Proposition F (l. 118–132).** *Step 1:* only pairs with $`|i-j|\le C`$ contribute. After translation by $`i`$ all outputs live in $`[-C,C]`$, and (K) with translation invariance gives compactness there. Compact sets in $`L^2(ℝ)`$ have uniformly small Fourier tails. The triangle inequality and Cauchy–Schwarz for each $`i-j`$ give the factor $`2C+1`$. *Step 2:* with $`z=x+y`$ the phase is $`\lambda(z+\beta(y))+(\kappa-\lambda)z=\lambda\beta(y)+\kappa z`$. Cauchy–Schwarz uses $`\int_S\mu(x+y)dy\le1`$, then $`|\sqrt a-\sqrt b|^2\le|a-b|`$. The constants in (4.1) are right.
*Discussion:* the formula for $`|\hat Q(k)|`$ is right. For v1, Theorem B, take $`t\in\frac1{q_k}ℤ`$ nearest to $`\beta(y_0)`$, $`y_0\in S`$. For large $`k`$ the comb is almost invariant under the shifts $`\beta(y)-t`$, and the ends of the cut move by $`O(|J|^2)`$. So $`\|\mu(\cdot+\beta(y)-t)-\mu\|_1=O(|J|)`$, and the last term of (4.1) is $`(|J|\cdot O(|J|))^{1/2}=O(|J|)`$, while the left side is at least $`c|J|^{1/2}`$. Correct.

**References to S0 in 4.2.** Lemma 4.2 and Rules 1–3 (Lemmas 3.3–3.5) of S0 are described correctly.

**S0, Theorem C' itself.** Both objects rest on it, so I re-derived its whole proof (S0, Sections 2–8, with all constants of Section 7). I found no error.

## 4. OBJECT 2: complete proofs

The decay theorem is the statement of Corollary D.2, and the compactness theorem is Corollary E.1. The point is that Wang's results are not used.

### 4.1 The pieces

| | Piece | Place | Used for |
|---|---|---|---|
| (a) | (W0): products with bounded $`b`$, countable partitions | v1, l. 21 (with proof) | everywhere |
| (b) | $`(\ast\ast)_a\Rightarrow(\ast)_a`$ for every $`a`$ | v1, Lemma 1.1(i) | decay |
| (c) | $`(\ast)_0\Leftrightarrow(\ast\ast)_0`$ | v1, Lemma 1.1(ii) | $`a=0`$ |
| (d) | (K) $`\Rightarrow(\ast)_a`$ and (D<sub>1</sub>) $`\Rightarrow(\ast\ast)_a`$, $`a\in𝒜`$ | v1, Lemma 1.2 | necessity |
| (e) | $`(\ast)_a\Rightarrow\tau1_{E_a}`$ has (D<sub>1</sub>), (D<sub>2</sub>), (K), $`a\in𝒜\setminus\{0,1\}`$ | v1, Theorem A | sufficiency |
| (f) | $`(\ast\ast)_0\Rightarrow\tau1_{E_0}`$ has (D<sub>1</sub>), (D<sub>2</sub>), (K) | S0, Theorem C' with S0, Section 1.3 | $`a=0`$ |
| (g) | $`(\ast\ast)_1\Rightarrow\tau1_{E_1}`$ has (D<sub>1</sub>), (D<sub>2</sub>) | OBJECT 1, Theorem D, $`S=E_1`$ | decay, $`a=1`$ |
| (h) | $`\tau1_{E_1}`$ has (K) $`\iff(\ast)_1`$ holds and $`\tau1_{E_s}`$ has (K) | OBJECT 1, Theorem E(iii) | compactness, $`a=1`$ |
| (i) | under (H): no relation $`\Rightarrow\varepsilon_w(N)\to0\Rightarrow`$ (D<sub>2</sub>) and (K) | VAR, Theorem 1, (iii)⇒(iv)⇒(i),(ii) | the part without constant slope |
| (j) | a relation on a set of positive measure excludes (K) and (D<sub>2</sub>); (H) not needed | VAR, Section 2 | necessity |
| (k) | the same for (D<sub>1</sub>) | F2 | necessity |

None of these uses (W1)–(W3), that is, a result of Wang. v1 uses (W1)–(W3) only in Corollaries 1.3 and 1.4, S0 uses Wang only in Corollary C.2, and VAR does not use his paper. These corollaries, and D.2 and E.1 of OBJECT 1, are not used below.

**The part with varying slope.** The sets $`E_a`$, $`a\in𝒜`$, are disjoint, have positive measure and lie in a bounded set, so $`𝒜`$ is countable. Put
```math
U_0=U\setminus\bigcup_{a\in𝒜}E_a ,\qquad w_0=\tau1_{U_0}.
```
$`w_0`$ is bounded with compact support and $`\{w_0\ne0\}=U_0`$. **VAR's hypothesis (H) holds for $`w_0`$:** $`\{y\in U_0:\alpha'(y)=a\}`$ is empty for $`a\in𝒜`$ and is contained in the null set $`E_a`$ for $`a\notin𝒜`$. If (1.3) holds, then (iii) of VAR, Theorem 1, holds for $`w_0`$, since $`U_0\subset U`$. So by (i)
```math
\text{(1.3)}\ \Longrightarrow\ \tau1_{U_0}\text{ has (D}_2)\text{ and (K).}\qquad(4.1)
```
(If $`|U_0|=0`$ this is trivial.) The sets $`ℝ\setminus\bigcup_{𝒜}E_a`$ and $`E_a`$, $`a\in𝒜`$, form a countable measurable partition of $`ℝ`$. The corresponding parts of $`\tau`$ are $`\tau1_{U_0}`$ and $`\tau1_{E_a}`$.

### 4.2 Theorem (decay)

*(D<sub>1</sub>) $`\iff`$ (D<sub>2</sub>) $`\iff`$ (1.3) and $`(\ast\ast)_a`$ for every $`a\in𝒜`$.*

*Proof.* (D<sub>2</sub>) $`\Rightarrow`$ (D<sub>1</sub>): $`\|\cdot\|_{L^1(Q)}\le|Q|^{1/2}\|\cdot\|_{L^2(Q)}`$.

Let $`\tau`$ have (D<sub>1</sub>). By (k), with $`w=\tau`$, (1.3) holds. By (d), $`(\ast\ast)_a`$ holds for every $`a\in𝒜`$.

Let (1.3) and all $`(\ast\ast)_a`$, $`a\in𝒜`$, hold. We show (D<sub>2</sub>) for each part of $`\tau`$.
* $`\tau1_{U_0}`$: (4.1).
* $`\tau1_{E_a}`$, $`a\in𝒜\setminus\{0,1\}`$: $`(\ast)_a`$ holds by (b), then use (e).
* $`\tau1_{E_0}`$, if $`0\in𝒜`$: (f). In detail: $`(\ast\ast)_0`$ gives S0, (1.4), hence (E3) for the finitely many pieces of $`E_0`$. Theorem C' applies to each piece, and S0, l. 58–61, passes to the weight $`\tau1_{E_0}`$.
* $`\tau1_{E_1}`$, if $`1\in𝒜`$: (g).

By (W0) for the countable partition above, $`\tau`$ has (D<sub>2</sub>). $`\square`$

### 4.3 Theorem (compactness)

*(K) $`\iff`$ (1.3), $`(\ast)_a`$ for every $`a\in𝒜`$, and $`\tau1_{E_s}`$ has (K).*

*Proof.* Let $`\tau`$ have (K). By (j), with $`w=\tau`$, (1.3) holds. By (d), $`(\ast)_a`$ holds for every $`a\in𝒜`$. By (W0), $`\tau1_{E_s}`$ has (K).

Conversely let the three conditions hold. We show (K) for each part of $`\tau`$.
* $`\tau1_{U_0}`$: (4.1).
* $`\tau1_{E_a}`$, $`a\in𝒜\setminus\{0,1\}`$: (e).
* $`\tau1_{E_0}`$, if $`0\in𝒜`$: $`(\ast\ast)_0`$ holds by (c), then use (f).
* $`\tau1_{E_1}`$, if $`1\in𝒜`$: (h).

By (W0) $`\tau`$ has (K). $`\square`$

### 4.4 Is anything missing?

No. The points asked about:

* **Infinitely many slopes.** $`𝒜`$ is countable, and no uniformity in $`a`$ is needed. $`\|\tau1_{\bigcup_{a\in𝒜\setminusℱ}E_a}\|\to0`$ as the finite set $`ℱ`$ increases to $`𝒜`$, and (1.1) controls this part uniformly.
* **Null sets.** For $`a\notin𝒜`$ each $`E_a`$ is null, but the union of these sets is $`U_0`$ and can have positive measure. This is the part treated by VAR. $`E_s`$ is unique up to null sets, so $`\tau1_{E_s}`$ is well defined in $`L^2`$. If $`1\notin𝒜`$, then $`|E_s|=0`$ and the last condition is empty.
* **Slopes 0 and 1.** They enter only through $`\tau1_{E_0}`$ (S0) and $`\tau1_{E_1}`$ (OBJECT 1).
* **(1.3) violated only on a null set.** This has no effect: (1.3) and VAR, (iii), are both statements about sets of positive measure, for each triple $`(c,A,B)`$ separately.
* **A relation inside some $`E_a`$.** It cannot hold on $`P\subset E_a`$ with $`|P|>0`$. Difference quotients along $`P`$ give $`a\,e^{c\alpha(y)}=Ae^{cy}`$ at almost every $`y\in P`$. For $`a=0`$ this is impossible, for $`a=1`$ it gives $`B=0`$, and for $`a\ne0,1`$ it gives $`A(\frac1a-1)e^{cy}=B`$, which holds for at most one $`y`$. So (1.3) for $`U`$ and for $`U_0`$ are the same condition.
* **Smoothness.** VAR needs $`C^1`$, S0 and OBJECT 1 need $`C^2`$; $`C^\infty`$ is used in v1, Theorem A.

## 5. Examples

In all examples with a Cantor set, $`\alpha=y+\beta`$ on $`E`$, where $`\beta`$ is flat on $`E`$ ($`|\beta(y)-\beta(y')|\le C_m|y-y'|^m`$ for all $`m`$). $`\alpha`$ is extended to $`ℝ`$ as in v1, Section 3.1: in every gap it is real-analytic and not of the form y+const. As there, $`𝒜=\{1\}`$, $`E_1=E\cap U`$ up to a null set, and (1.3) holds.

| Example | $`E_1`$ | $`(\ast)_1`$ | $`(\ast\ast)_1`$ | (K) | (D<sub>1</sub>), (D<sub>2</sub>) |
|---|---|---|---|---|---|
| 1. $`y^2`$ | null | – | – | yes | yes |
| 2. $`y+b`$ | $`E_d=U`$ | yes | no | yes | no |
| 3a. $`\beta=0`$ on a fat Cantor set | $`E_d`$ | yes | no | yes | no |
| 3b. random digits | $`E_R`$ | yes | yes | yes | yes |
| 3c. symmetric set, very flat | $`E_s`$ | no | no | no | no |
| 3d. $`\phi`$ of Wang's Section 6 | $`E_R`$ | no | no | no | no |
| 4. v1, Theorem B | $`E_s`$ | yes | no | no | no |
| 5. Section 7 | $`E_s`$ | yes | no | yes | no |

**1. $`\alpha=y^2`$.** $`\alpha''=2`$, so $`𝒜=\emptyset`$. A relation on a set of positive measure would hold on $`ℝ`$ by analyticity. For $`c>0`$ the left side $`e^{cy^2}`$ grows faster than $`Ae^{cy}+B`$; for $`c<0`$ it is bounded while $`Ae^{cy}+B`$ is not. So (1.3) holds, and (K), (D<sub>1</sub>), (D<sub>2</sub>) hold for every $`\tau`$, in agreement with Bourgain.

**2. $`\alpha=y+b`$.** (1.3) holds, since $`(e^{cb}-A)e^{cy}=B`$ for infinitely many $`y`$ gives $`B=0`$. As $`\beta=b`$, the integral in $`(\ast)_1`$ has modulus $`|\hat\tau(-m)|\to0`$, and the supremum in $`(\ast\ast)_1`$ is $`\sup|\hat\tau|>0`$. So by the theorems **(K) is true and (D<sub>1</sub>) is false, as claimed.** Directly: $`T(f,g)`$ is the convolution of $`f(\cdot+b)g`$, which is bounded in $`L^1`$, with the smooth kernel $`\tau(-\cdot)`$; so (K) holds. Let $`\chi\in C_c^\infty`$ be 1 on a large interval and $`\hat\tau(-k)\ne0`$. For $`f_n=e(n\cdot)\chi(\cdot-b)`$, $`g_n=e((k-n)\cdot)\chi`$ one has $`|T(f_n,g_n)|=|\hat\tau(-k)|`$ on $`[0,1]`$ for all $`n`$, and all but $`o(1)`$ of the $`L^2`$ norm of $`\hat f_n`$ lies in $`|\xi|\ge n/2`$. So (D<sub>1</sub>) fails.

**3a.** Let $`\beta=0`$ on a fat Cantor set $`E`$. Then $`E_1=E_d`$, and the integrals are those of example 2 with $`\tau1_E`$ in place of $`\tau`$. (K) holds and (D<sub>1</sub>) fails, although $`\alpha`$ is affine on no interval.

**3b. A map for which $`(\ast\ast)_1`$ holds and $`|E_1|>0`$.** Let $`X_{l,i}`$ ($`l\ge1`$, $`0\le i<2^l`$) be independent and uniform on $`[0,1]`$, $`d_l=2^{-l^2}X_{l,i}`$ on $`[i2^{-l},(i+1)2^{-l})`$, and $`\beta=\sum d_l`$. Let $`E`$ be $`[0,1]`$ without the open intervals of radius $`\rho_l=2^{-2l-3}`$ about the points of $`2^{-l}ℤ`$, $`l\ge1`$; so $`|E|\ge\frac12`$. Two points of $`E`$ that are first separated at level $`l`$ have distance $`\ge2\rho_l`$, and $`\beta`$ differs there by at most $`2\cdot2^{-l^2}`$; so $`\beta`$ is flat on $`E`$.
*Claim: almost surely $`\sup_\mu|S(\lambda,\mu)|\to0`$ as $`|\lambda|\to\infty`$, where $`S(\lambda,\mu)=\int_Ee(\lambda\beta+\mu y)dy`$.* Let $`l`$ be the largest index with $`l2^{l^2}\le|\lambda|`$. Then $`S=\sum_{i<2^l}c_ie(\lambda2^{-l^2}X_{l,i})`$, where $`|c_i|\le2^{-l}`$ and $`c_i`$ does not depend on the variables of level $`l`$. The mean of $`e(\lambda2^{-l^2}X)`$ is at most $`1/(\pi l)`$ in modulus, so by Hoeffding's inequality $`P(|S|\ge\frac1l+2^{-l/4})\le4\exp(-2^{l/2}/4)`$. A net of mesh $`2^{-l}`$ in $`\{l2^{l^2}\le|\lambda|\le(l+1)2^{(l+1)^2},\ |\mu|\le2^{8l}\}`$ has at most $`2^{2l^2}`$ points for large $`l`$, and $`S`$ is Lipschitz. By Borel–Cantelli $`|S|\le\frac1l+2^{-l/4}+O(2^{-l})`$ on this set for all large $`l`$. For $`|\mu|>2^{8l}`$ replace $`\beta`$ by $`\sum_{j\le l+1}d_j`$ (error $`O(|\lambda|2^{-(l+2)^2})\to0`$) and $`E`$ by the set where only the levels $`\le2l`$ are removed (error $`\le2^{-2l}`$). What remains is a sum over at most $`2^{2l}`$ intervals on which the phase is linear, so it is at most $`2^{2l}/(\pi|\mu|)\to0`$. This proves the claim.
By density of trigonometric polynomials $`(\ast\ast)_1`$ holds for every $`\tau`$. So the image measure is Rajchman, $`E_R=E_1`$, and by the theorems all three properties hold. (Another example of this kind is $`y+\phi`$ with the function $`\phi`$ of Wang's Section 5, see the S0 audit, T8.)

**3c. A symmetric Cantor set.** From each of the $`2^{k-1}`$ intervals of stage $`k-1`$ remove the open middle interval of length $`4^{-k}`$; so $`|E|=\frac12`$. A point of $`E`$ is $`y=\sum\varepsilon_kd_k`$ with $`d_k\le2^{1-k}`$, and for the measure $`2\cdot1_Edy`$ the $`\varepsilon_k\in\{0,1\}`$ are independent fair bits. Let $`\beta(y)=\sum\varepsilon_k2^{-k^2}`$, which is flat on $`E`$. Then
```math
\Bigl|\int_Ee(\lambda\beta+my)dy\Bigr|=\tfrac12\prod_k|\cos\pi(\lambda2^{-k^2}+md_k)| .
```
Given $`m\ge1`$ let $`K\ge3`$, $`2^K\ge8m`$, and choose successively $`\lambda_K,\dots,\lambda_1`$, $`0\le\lambda_k<2^{k^2}`$, with $`(\lambda_K+\dots+\lambda_k)2^{-k^2}+md_k\inℤ`$. For $`\lambda=\sum\lambda_k`$ the distance of $`\lambda2^{-k^2}+md_k`$ from $`ℤ`$ is 0 for $`k=1`$, at most $`2^{2-2k}`$ for $`2\le k\le K`$, and at most $`2^{-1-i}`$ for $`k=K+i`$. So the product is at least $`\prod_{k\ge2}\cos(\pi2^{2-2k})\prod_{i\ge1}\cos(\pi2^{-1-i})>0`$ for every $`m`$. Hence $`(\ast)_1`$ fails for every $`\tau`$ without zeros on $`E`$, and by the theorems (K), (D<sub>1</sub>), (D<sub>2</sub>) all fail. Here $`E_1=E_s`$: $`\beta`$ is injective on $`E`$, so $`|E_d|=0`$, and $`e(2^{k^2}\beta)\to1`$ uniformly on $`E`$, so $`|E_R|=0`$.

**3d. $`E_R`$ with $`(\ast)_1`$ false.** Let $`E`$ be the set of 3c and $`\beta=\phi`$ on $`E`$ with the function $`\phi`$ of Wang's Section 6 (random digits with a bias at sparse levels; he uses it for the slope 2). I re-derived the two facts needed: almost surely the image of $`1_Edy`$ under $`\phi`$ is a Rajchman measure, so $`E_R=E_1`$; and by his (6.4) there are $`\lambda_j`$ and $`m_j`$, $`|m_j|\to\infty`$, with $`\int_Ew\,e(\lambda_j\phi+m_jy)dy\to\frac14\int_Ew`$ for every $`w\in L^1(E)`$. If $`(\ast)_1`$ held for $`\tau`$, it would hold with $`|\tau|`$ in place of $`\tau`$ (density of trigonometric polynomials), which contradicts the second fact. So $`(\ast)_1`$ fails, and by the theorems nothing holds. On $`E_R`$ the condition $`(\ast)^{E_R}`$ is therefore not automatic.

**4. v1, Theorem B.** I re-derived v1, Section 3. (1.3) and $`(\ast)_1`$ hold. On $`E`$, $`q_k\varphi\inℤ+[0,2q_k/r_k]`$, so $`e(q_k\varphi)\to1`$ uniformly; hence $`(\ast\ast)_1`$ fails and $`|E_R|=0`$. A value of $`\varphi`$ determines all $`v_k`$, and $`|\{v_k=v\}|=O(1/p_k)`$, so $`|E_d|=0`$. So $`E_s=E_1`$ up to a null set. By the decay theorem (D<sub>1</sub>) and (D<sub>2</sub>) fail. The compactness theorem only says that $`\tau`$ has (K) if and only if $`\tau1_{E_s}`$ has it, which is no information here; v1 proves that (K) fails. The theorems and the example agree.

## 6. What is settled and what is not

Bourgain's text gives two readings of "the compactness property". I could not open the paper itself (Section 8) and rely on the quotations in this project's `nonlinear_roth.tex`, l. 66–94. The introduction attaches "a certain compactness property" to the estimate of Lemma 5, which is decay in $`L^1[0,1]`$ with a power rate for $`\mathrm{supp}\,\hat f\subset[N,2N]`$. Remark (1) derives from it that $`T:L^2\times L^2\to L^2[0,1]`$ is compact, and Remark (2) asks for which $`\alpha`$ "the compactness property" holds.

**In two sentences.**

1. *For every smooth $`\alpha`$ and every bump function $`\tau`$ the theorems decide the decay property of Bourgain's Lemma 5 in qualitative form (without a rate): it holds if and only if there is no relation $`e^{c\alpha}=Ae^{cy}+B`$, $`cAB\ne0`$, on a subset of $`\{\tau\ne0\}`$ of positive measure, and $`\int_{E_a}\tau e(\lambda\alpha+\mu y)dy\to0`$ as $`|\lambda|\to\infty`$, uniformly in $`\mu`$, for every slope $`a`$ with $`|E_a|>0`$; if "the compactness property" is the one that the introduction attaches to Lemma 5, this answers the question.*
2. *For compactness of $`T:L^2\times L^2\to L^2[0,1]`$, the property named in the final remarks, they give a complete answer only when $`|E_s|=0`$, in particular when $`\alpha'\ne1`$ almost everywhere on $`\{\tau\ne0\}`$; when $`|E_s|>0`$ they reduce the question to the operator with weight $`\tau1_{E_s}`$, which can be compact or not and for which no explicit criterion is known, and in no case do they give a rate.* *(Added on 30 December 2026: a criterion for this operator is in `NOTE-SLOPE-1-CRITERION.md`, Theorem A.)*

**Why "Lemma 5 in qualitative form" is justified.** Lemma 5 (for $`R=1`$) concerns $`\hat f`$ supported in $`[N,2N]`$; (D<sub>1</sub>) concerns all $`\hat f`$ that vanish on $`(-N,N)`$. The two qualitative properties are equivalent. (D<sub>1</sub>) clearly implies the dyadic one. Let the dyadic one hold. The proof of (W0) applies to it, so it passes from $`\tau`$ to every weight $`\tau b`$, in particular to $`\overline\tau`$; by complex conjugation it then holds for $`\tau`$ and $`\mathrm{supp}\,\hat f\subset[-2N,-N]`$ too.
* If $`(\ast\ast)_a`$ failed, the inputs $`e(\lambda_j\cdot)\chi`$ of v1, Lemma 1.2, would give a contradiction, because up to $`o(1)`$ all their frequencies lie in one dyadic interval around $`\lambda_j`$.
* If (1.3) failed, take the inputs $`f_t=\phi_1e(te^{cx})`$ of VAR, Section 2. Up to $`o(1)`$ in $`L^2`$ their frequencies are of the size of $`t|c|e^{cx}`$, $`x\in\mathrm{supp}\,\phi_1`$, hence in a number of dyadic intervals that does not depend on $`t`$. Again there is a contradiction.

So (1.3) and all $`(\ast\ast)_a`$ hold, and the decay theorem gives (D<sub>1</sub>).

**The sentences of OBJECT 1.** L. 152 (a), (b) and l. 153 (c) are right; (a) should say that there is no rate (F4). L. 45–46 and 147–148 say too much (F1). L. 155 needs F3. L. 157: Theorem E(iii) is indeed consistent with Wang's Proposition 2.1, because $`\beta'\ne0`$ on $`U\setminus E_1`$, so the image of $`|\tau|1_{U\setminus E_1}dy`$ under $`\beta`$ is absolutely continuous and does not influence the Rajchman property.

## 7. An example: (K) can hold although |E<sub>s</sub>| = |E<sub>1</sub>| > 0

This is not needed for the verdicts. It supports F3(b).

**Proposition.** *There are $`\alpha\in C^\infty(ℝ)`$ and a compact $`E\subset[0,1]`$, $`|E|\ge\frac12`$, such that for every $`\tau\in C_c^\infty(ℝ)`$ with $`|E\cap U|>0`$: $`𝒜=\{1\}`$, $`E_1=E_s=E\cap U`$ up to null sets, (1.3) and (K) hold, and (D<sub>1</sub>), (D<sub>2</sub>) fail.*

*Construction.* Choose successively $`n_1,\varepsilon_1,b_1,n_2,\varepsilon_2,b_2,\dots`$. Here $`n_{k-1}\mid n_k`$, $`\ell_k=1/n_k`$, $`\varepsilon_k:[0,1)\to\{0,1\}`$ is constant on the cells $`[i\ell_k,(i+1)\ell_k)`$, $`r_k=2\varepsilon_k-1`$, $`b_k=1/q_k`$, $`q_{k-1}\mid q_k`$. Put $`\beta_k=\sum_{j\le k}b_j\varepsilon_j`$, $`\beta_0=0`$, $`\beta=\sum_jb_j\varepsilon_j`$. Let $`V_{k-1}`$ be the set of values of $`\beta_{k-1}`$ ($`\#V_{k-1}\le2^{k-1}`$), $`Y_t=\{\beta_{k-1}=t\}`$ and $`\varrho_t=r_k1_{Y_t}`$ for $`t\in V_{k-1}`$, and $`\rho_k=2^{-k-3}\ell_k`$. At step $`k`$ we first choose $`n_k`$ and $`\varepsilon_k`$ (conditions 2–4), then $`b_k`$ (condition 1):

1. $`b_k\le4^{-k}b_{k-1}`$ ($`k\ge2`$) and $`2b_k\le\rho_k^k`$;
2. $`3\ell_k<\frac12b_{k-1}`$ ($`k\ge2`$);
3. $`|Y_t\cap\{\varepsilon_k=\sigma\}|\le\frac58|Y_t|`$ for $`t\in V_{k-1}`$, $`\sigma\in\{0,1\}`$;
4. $`\bigl|\int\varrho_t(y)\varrho_{t'}(y+s)dy\bigr|\le\eta_k+1_{\{t=t'\}}|Y_t|1_{\{|s|<\ell_k\}}`$ for $`t,t'\in V_{k-1}`$, $`s\inℝ`$, where $`\eta_k=4^{-(k-1)}(\frac58)^{k-1}`$.

By 1, different sequences $`(\varepsilon_1,\dots,\varepsilon_{k-1})`$ give values of $`\beta_{k-1}`$ at distance $`\ge\frac12b_{k-1}`$, and different infinite sequences give different values of $`\beta`$. By 3, $`|\{\beta_k=t\}|\le(\frac58)^k`$ for all $`t`$.

*3 and 4 can be satisfied if $`n_k`$ is large.* Let the values of $`r_k`$ on the cells be independent random signs. 3 holds with probability tending to 1 as $`n_k\to\infty`$, because the finitely many sets $`Y_t`$ do not depend on $`n_k`$. In 4 the integral is an affine function of $`s`$ between neighbouring points of $`\ell_kℤ`$, and it equals $`1_{\{t=t'\}}|Y_t|`$ at $`s=0`$. At $`s=i\ell_k`$, $`i\ne0`$, it is $`\ell_k`$ times a sum of at most $`n_k`$ terms $`r_k(j)r_k(j+i)`$. For fixed $`i`$ these are independent signs, because the pairs $`\{j,j+i\}`$ are the edges of a disjoint union of paths. By Hoeffding's inequality the probability that 4 fails is at most $`4^{k-1}\cdot2n_k\cdot2\exp(-\eta_k^2n_k/2)\to0`$.

*Step 1. For unit vectors* $`f,g,h`$
```math
\Bigl|\iint_{[0,1)}r_k(y)f(z+\beta_{k-1}(y))g(z)h(z-y)\,dy\,dz\Bigr|\le\theta_k:=2(\tfrac58)^{(k-1)/2}.
```
Let $`G_t(z)=f(z+t)g(z)`$, so $`\|G_t\|_1\le1`$. With $`x=z-y`$ and Cauchy–Schwarz in $`x`$ the square of the left side is at most
```math
\sum_{t,t'}\iint G_t(u)\overline{G_{t'}(u')}\Bigl(\int\varrho_t(y)\varrho_{t'}(y+u'-u)dy\Bigr)du\,du'\le4^{k-1}\eta_k+\sum_t|Y_t|\iint_{|u-u'|<\ell_k}|G_t(u)G_t(u')|\,du\,du' .
```
Let $`I`$ run through the intervals $`[i\ell_k,(i+1)\ell_k)`$, and let $`\tilde I`$ be the union of $`I`$ and its two neighbours. The last double integral is at most $`\sum_I(\int_{\tilde I}|G_t|)^2\le\sum_I\|f1_{\tilde I+t}\|^2\|g1_{\tilde I}\|^2`$. By 2 the intervals $`\tilde I+t`$, $`t\in V_{k-1}`$, are disjoint, so the sum of this over $`t`$ is at most $`\sum_I\|g1_{\tilde I}\|^2\le3`$. As $`|Y_t|\le(\frac58)^{k-1}`$, the square is at most $`4(\frac58)^{k-1}`$.

*Step 2. The weight $`1_{[0,1)}`$ and the map $`y+\beta(y)`$ have (K).* Let $`\Lambda_k(f,g,h)=\iint_{[0,1)}f(z+\beta_k(y))g(z)h(z-y)dydz`$, and $`\Lambda`$ the same with $`\beta`$; so $`\Lambda(f,g,h)=\int T(f,g)h`$. Since $`\varepsilon_k=\frac12(1+r_k)`$,
```math
f(z+\beta_k(y))=(A_kf)(z+\beta_{k-1}(y))+\tfrac12r_k(y)(D_kf)(z+\beta_{k-1}(y)),\quad A_kf=\tfrac12(f+f(\cdot+b_k)),\ D_kf=f(\cdot+b_k)-f .
```
As $`\|A_kf\|\le\|f\|`$ and $`\|D_kf\|\le2\|f\|`$, Step 1 gives $`|\Lambda_k(f,g,h)-\Lambda_{k-1}(A_kf,g,h)|\le\theta_k`$. Iterate this from the index $`K`$ down to $`k_0`$ and let $`K\to\infty`$ ($`\Lambda_K(f,g,h)\to\Lambda(f,g,h)`$, first for $`f\in C_c`$, then by density and (1.1)). For unit vectors and every $`k_0`$
```math
|\Lambda(f,g,h)|\le\sup_{\|f'\|\le1}|\Lambda_{k_0}(f',g,h)|+\sum_{k>k_0}\theta_k .
```
$`\beta_{k_0}`$ is constant on each of the finitely many cells $`J`$ of length $`\ell_{k_0}`$. So $`|\Lambda_{k_0}(f',g,h)|\le\sum_J\sup_z|\int_Jh(z-y)dy|`$. If $`\hat h=0`$ on $`(-N,N)`$ this is at most $`\sum_J(\int_{|\xi|\ge N}|\hat1_J|^2)^{1/2}\to0`$ as $`N\to\infty`$. Hence $`\sup\{|\Lambda(f,g,h)|:\hat h=0\text{ on }(-N,N)\}\to0`$. So $`T(f,g)`$ is uniformly close to $`P_NT(f,g)`$, and (K) follows as in VAR, l. 57–63.

*Step 3. The smooth map.* Let $`E^{(\infty)}`$ be $`[0,1]`$ without the open intervals of radius $`\rho_k`$ about the points of $`\ell_kℤ`$, $`k\ge1`$. The measure removed is at most $`\sum_kn_k2\rho_k\le\frac14`$. Let $`E`$ be the set of the points of $`E^{(\infty)}`$ all of whose neighbourhoods meet it in positive measure. If $`y,y'\in E`$ are first separated by the grid of level $`k`$, then $`|y-y'|\ge2\rho_k`$ and $`|\beta(y)-\beta(y')|\le\sum_{j\ge k}b_j\le2b_k\le\rho_k^k\le|y-y'|^k`$. So $`\beta`$ is flat on $`E`$, and the extension of v1, Section 3.1, gives $`\alpha\in C^\infty`$ with $`\alpha=y+\beta`$ on $`E`$, $`𝒜=\{1\}`$, $`E_1=E\cap U`$ and (1.3).

*Step 4. Conclusion.* $`q_k\beta\inℤ+[0,2\cdot4^{-k-1}]`$, so $`e(q_k\beta)\to1`$ uniformly. Hence $`\int_S|\tau|e(q_k\beta)dy\to\int_S|\tau|>0`$ for every $`S\subset E\cap U`$ with $`|S|>0`$, and $`|E_R|=0`$. A level set of $`\beta`$ lies for every $`k`$ in a level set of $`\beta_k`$, so it is null, and $`|E_d|=0`$. So $`E_s=E_1`$. By Step 2 and (W0), which needs no regularity of the map, $`\tau1_{E_s}=\tau1_{E_1}`$ has (K). So $`(\ast)_1`$ holds, and by the compactness theorem $`\tau`$ has (K). $`(\ast\ast)_1`$ fails, since $`\sup_\mu|\int_{E_1}\tau e(q_k\beta+\mu y)dy|\to\sup_\mu|\int_{E_1}\tau e(\mu y)dy|>0`$. So (D<sub>1</sub>) and (D<sub>2</sub>) fail. $`\square`$

In the examples 3c, 4 and 5 one has $`e(\lambda_k\beta)\to1`$ uniformly on $`E`$ for a sequence $`\lambda_k\to\infty`$, but $`(\ast)_1`$ and (K) behave differently. So on $`E_s`$ these properties depend on how the values of $`\beta`$ are arranged on $`E`$, not only on such properties of the image measure.

## 8. What I did not check, and computations

* **v1, Theorem A, and VAR, Theorem 1.** Both theorems of OBJECT 2 depend on them. They were not the object of this audit; both have their own audits. I went through both proofs once, step by step, and found no error. This does not replace those audits.
* **Wang's proofs.** Not checked, except the two facts from his Section 6 in example 3d. They are not needed for OBJECT 2. For OBJECT 1 I compared the quotations of (W0)–(W3) with his text.
* **Bourgain's paper** (J. Anal. Math. 50 (1988), 169–181). On 30 December 2026 the open copy at `repo-archives.ihes.fr` answered with an access check (403), and `archives.ihes.fr` with a server error (502, twice). I did not try to get around this. The quotations are those of `nonlinear_roth.tex`, l. 66–94.
* **Novelty.** Not checked, neither for OBJECT 1 nor for the example in Section 7.
* **Computations.** `checks/slope1-check_identities.py` and `checks/slope1-check_examples.py` (with outputs) are illustrations and are used in no proof. In finite models (2.1), (2.3) and the inequality of Step 2 of Proposition F hold. In example 3c the chosen $`\lambda`$ keeps the product above 0.96 for all tested $`m`$. In Section 7, Step 1, the suprema found for $`k\le3`$ are below the bound.
