*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, about the paper `papers/p063-bilinear-averages-constant-slopes.tex` in the version before the corrections. The agent had no part in finding or writing the proofs. All its corrections F1 to F10 are made in the published version, so the line numbers below belong to the older file. The published version also names the second proof of Theorem A in its section on provenance. No human has checked the paper or this report. sha256 of the original report: 842235f9d1f5e031ed33997b9a2dae418034883a06067c23952584fb267c4242.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of the paper "bilinear averages, constant slopes" (P063, paper B)

**Object.** `p063-bilinear-averages-constant-slopes.tex`, 2263 lines, 56 pages, sha256 `6cb536dc285c6ca89971bcf13006a10d5233a3f707a60cf51aaaed2826467d40` (as expected). All line numbers below refer to this file.

**Date.** 30 December 2026. The audit was made by an AI agent that had no part in finding or writing the proofs.

**Method.** I read the whole text at least four times and derived every step again. I compared all statements about the literature with the sources. I tried to break the statements with simple examples and made five small numerical tests. Numerical tests are illustrations, not proofs.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

* I found no mathematical error and no gap. **Every numbered statement is VALID** (table in Section 3).
* There are ten findings (Section 2). They concern wording, one superfluous hypothesis, credit, and the section on provenance. No statement and no proof has to be changed in substance.
* Two sentences are wrong as they stand, both outside the statements and proofs: one sentence in "Main ideas" (F1) and one in "Provenance" (F8). One phrase of the abstract is ambiguous, and in one of its two readings it is false (F2). These three should be corrected before the paper is made public. F9 has to follow the decision on this audit. The other findings are optional.
* No constant is used before it is chosen. F1 is the only sentence that is stronger than what is proved.
* Theorems 1.1 and 1.2 depend on Theorem 2.7, which is quoted from the companion paper. I checked that the quotation is correct. I did not check its proof; it was audited separately.

All corrections are in `suggested_changes.diff` (apply with `patch -p1`). The corrected file compiles without warnings. It has 57 pages, because the bibliography runs over by a few lines.

## 2. Findings

### F1. Line 295, Section 1.8, "Main ideas", paragraph on Theorem B

*Text:* "By the estimate for Gauss sums no pair of characters sees these steps."

*Problem.* This is false. By (6.9) $`e(q_k\varphi)\to1`$ uniformly on $`E`$. So for the pairs with $`\lambda=q_k`$ and bounded $`\lambda+\mu`$ the integrals do not tend to 0, and $`(**)_1`$ fails. The paper says so itself in Section 6.5(1). Only the pairs with a high output frequency do not see the steps.

*Seriousness.* Wording. It should be corrected, because the sentence contradicts the paper.

*Corrected text:* "By the estimate for Gauss sums $`T`$ is small on all pairs of characters with a high output frequency, and so $`(*)_1`$ holds."

### F2. Line 90, abstract

*Text:* "For the compactness the corresponding tests are necessary, and together with the first condition they are sufficient if $`E_1`$ is a null set."

*Problem.* The sentence before states the test for decay ($`|\lambda|\to\infty`$, uniformly in $`\mu`$). At the slope 1 the test for compactness is a different one ($`|\lambda+\mu|\to\infty`$). A reader who takes "corresponding" as "the same" gets a false statement: for $`\alpha(y)=y+b`$ compactness holds, but the test for decay fails.

*Seriousness.* Wording, but in the abstract. It should be corrected.

*Corrected text:* "For the compactness the corresponding tests, in which the frequency $`\lambda+\mu`$ of the output tends to infinity, are necessary, and together with ..."

All other sentences of the abstract are correct.

### F3. Line 1746, Lemma 6.1

*Problem.* (a) The hypothesis "$`|E\cap(y-\delta,y+\delta)|>0`$ for all $`y\in E`$ and $`\delta>0`$" is used nowhere in the proof, neither for the extension nor for the slopes nor for (NR). (b) "real-analytic and not constant on every component" can be read as "not constant on at least one component". What is proved and used is: on each component it is not constant.

*Seriousness.* Clarity. The lemma is true as it stands.

*Corrected text:* "Let $`E\subsetℝ`$ be a nonempty compact set, and let $`\varphi`$ be flat on $`E`$. Then $`\varphi`$ can be extended to a function $`\varphi\in C^\infty(ℝ)`$ whose derivatives of order $`\ge1`$ all vanish on $`E`$, and which on each component of $`ℝ\setminus E`$ is real-analytic and not constant."

### F4. Line 1133, proof of Lemma 4.5(i), used in Rules 1 to 3 (lines 1189, 1210, 1260)

*Problem.* The proofs of the three rules take a function that is bounded by $`M`$ **and** has its frequencies in the window $`[\xi-KR,\xi+KR]`$; this is needed for Bernstein's inequality. An element $`V\in P^K_pℋ`$ with $`|V|\le M`$ has by definition one representative that is bounded and another one with frequencies in the window. That one representative has both properties is true but not said.

*Seriousness.* Clarity. The convolution used in the proof of Lemma 4.5(i) gives such representatives.

*Added text:* "The representative $`F_i*k_{K,i}`$ of $`F*k_K`$ is bounded by $`3M`$, and at the same time its frequencies lie in the window of $`P_p^{2K}`$. If $`V\in P_p^Kℋ`$ and $`|V|\le M`$, then $`V=V*k_K`$ has such a representative too; we use this in Section 4.6."

### F5. Line 856, proof of Lemma 3.9

*Problem.* Part (i) works with $`\delta_*`$ and with "$`R`$ large", but $`\delta_*`$ is fixed only in part (ii). This is no circle: part (i) holds for every $`\delta_*\in(0,\frac1{100})`$, and the choice in (ii) depends only on $`a`$ and $`c`$.

*Seriousness.* Clarity (order of the choices).

*Corrected text:* "The number $`\delta_*`$ is chosen in part (ii), in terms of $`a`$ and $`c`$ only; part (i) holds for every $`\delta_*\in(0,\frac1{100})`$. "$`R`$ large" means $`R\ge R_1(c,𝔪_0)`$, where $`R_1`$ may depend on $`\delta_*`$."

### F6. Line 1339, proof of Lemma 4.14(c)

*Problem.* Step (a) is applied to $`\min(R_{n-1},r_n)`$. One has to say why this number belongs to $`𝔄`$.

*Seriousness.* Clarity.

*Corrected text:* "Given $`R_{n-1}\in𝔄`$, we apply (a) to $`\min(R_{n-1},r_n)`$, which is one of the two elements $`R_{n-1}`$, $`r_n`$ of $`𝔄`$, and get $`R_n\in𝔄`$ with $`R_n/\min(R_{n-1},r_n)\approx0`$."

### F7. Lines 2219 and 2223, Section 8.6

*Problem.* "after the reflection $`y\mapsto-y`$, which we do not write": it is not clear which symbols in the two displays are reflected.

*Seriousness.* Clarity. The formulas are correct if $`E_s,\varphi_1,\tau`$ are replaced by the reflected objects.

*Corrected text:* remove the clause, and write after the first display: "In this formula and in the next one the symbols $`E_s`$, $`\varphi_1`$ and $`\tau`$ stand for the reflected objects $`\{-y:y\in E_s\}`$, $`\varphi_1(-\,\cdot)`$ and $`\tau(-\,\cdot)`$."

### F8. Line 2232, Provenance

*Text:* "and it proved the second part of Theorem D in another way."

*Problem.* Theorem D of the paper has no such second part. The sentence refers to Theorem D of the earlier note `NOTE-SLOPE-1.md`, whose second part concerns $`\hat g=0`$ on $`(-N,N)`$. The report `AUDIT-SLOPE-0.md`, Section 4(h), contains the other argument for this.

*Seriousness.* A wrong reference. It should be corrected.

*Corrected text:* "and it proved in another way that $`T_{\tau1_{E_1}}(f,g)`$ is also small if $`g`$ has only high frequencies."

### F9. Lines 302 and 2234, provenance in the introduction and at the end

*Problem.* "The paper itself was not examined by another agent" and the sentence before it are no longer true after this audit.

*Seriousness.* To be updated if the corrections are adopted. A text for both places is in the diff. The statement that no human has checked the proofs stays.

### F10. Line 260, credit (optional)

*Problem.* Wang's Proposition 2.1 ends with the statement that (K) implies both decay properties if $`|E_1|=0`$. This is the equivalence of (K), (D<sub>1</sub>), (D<sub>2</sub>) in Theorem 1.2(ii). The paper describes Proposition 2.1 correctly, but it leaves out this consequence.

*Seriousness.* Courtesy. One sentence is enough.

*Added text:* "In particular (K), (D<sub>1</sub>) and (D<sub>2</sub>) are equivalent if $`|E_1|=0`$."

## 3. Verdict for every numbered statement, and dependence of the constants

"Qualitative" means: the statement has no rate, and the proof gives none.

| Statement | Lines | Verdict | On what the constants depend; remarks |
|---|---|---|---|
| Theorem 1.1 (decay) | 178–187, proof 2035–2042 | VALID | Qualitative. Uses Theorem 2.7. The partition into the parts $`V`$ and $`E_a`$ can be infinite; no uniformity in $`a`$ is needed. |
| Theorem 1.2 (compactness) | 189–195, proof 2044–2049 | VALID | Qualitative. Uses Theorem 2.7. |
| Theorem A | 206–208, proof 539–990 | VALID | Qualitative, bounds not effective. |
| Theorem B | 212–214, proof 1771–1893 | VALID | One map for all $`\tau`$. The supremum in (D<sub>1</sub>) stays above $`I_0/6`$, $`I_0=\int_E\vert \tau\vert `$, for the weight $`\vert \tau\vert 1_E`$. |
| Theorem C | 216–218, proof 991–1633 | VALID | Qualitative, bounds not effective. |
| Theorem D | 222–224, proof 1654–1667 | VALID | Qualitative. |
| Theorem E | 226–234, proof 1669–1694 | VALID | The partition depends only on $`\alpha`$ and $`U`$. |
| Proposition F | 238–247, proof 1700–1720 | VALID | $`\varepsilon_N`$ depends only on $`\alpha,\tau,S`$; uniform in $`\varrho,\lambda,\mu,t`$. |
| Proposition G | 249–251, proof 1908–1993 | VALID | One map for all $`\tau`$. $`\theta_k=2(5/8)^{(k-1)/2}`$. |
| Lemma 2.1 | 347–369 | VALID | No uniformity in $`b`$ or in the number of parts; none is claimed or used. |
| Lemma 2.2 | 371–406 | VALID | (iii): factor $`4C+1`$, where $`C-1`$ bounds $`\vert y\vert `$ and $`\vert \beta(y)\vert `$ on $`\{w\ne0\}`$. Holds for Borel maps $`\beta`$. |
| Lemma 2.3 | 419–433 | VALID | The rate depends on $`b/v`$. |
| Lemma 2.4 | 445–464 | VALID | (ii) needs only $`\alpha\in C^2`$. |
| Lemma 2.5 | 466–476 | VALID | Lower bound $`\kappa/(2\Vert \chi\Vert ^2)`$ in (D<sub>1</sub>). |
| Lemma 2.6 | 481–509 | VALID | Borel maps. $`B\ne0`$ is needed; $`A\ne0`$ is not used in the proof. |
| Theorem 2.7 (quoted) | 514–520 | quotation correct | The proof is in the companion paper and not part of this audit. |
| Theorem 3.1 | 556–558, end 966–990 | VALID | $`j_*,b_j,R_0`$ depend on $`c,a,E,\alpha,w`$ and are chosen before $`N_0`$. |
| Lemma 3.2 | 570–583 | VALID | $`C_a=2/\min(1,\vert a\vert ,\vert a-1\vert )`$. |
| Lemma 3.3 | 611–635 | VALID | $`C'_m`$ depends on $`m,E,\alpha`$; uniform in $`w`$ with $`\vert w\vert \le1_E`$, $`\Vert w\Vert \le1`$. |
| Proposition 3.4 | 645–730 | VALID | $`\eta(\kappa,M;E,\alpha)`$ does not depend on $`\varepsilon`$; $`R_*(\kappa,M,\varepsilon;E,\alpha)`$. Uniform in $`w',F,G,H`$. Valid for $`a=0`$ too. |
| Lemma 3.5 | 750–756 | VALID | – |
| Lemma 3.6 | 758–778 | VALID | – |
| Proposition 3.7 | 780–801 | VALID | Qualitative. $`a\ne0`$ is needed for the bound of the dual functions. |
| Lemma 3.8 | 805–839 | VALID | Absolute constants. False for $`a=0`$, as the paper says. |
| Lemma 3.9 | 846–897 | VALID | $`\delta_*(a,c)`$, $`c_0(a)`$, $`R_1(c,𝔪_0;a,E,\alpha)`$. See F5. |
| Proposition 3.10 | 899–954 | VALID | $`\delta_0(a,c)`$; $`R_*,𝔪_1`$ depend on $`c,𝔪_0,a,E,\alpha,w`$ and are not effective. |
| Lemma 3.11 | 958–964 | VALID | $`c`$ depends on $`w`$. |
| Theorem 4.1 | 1010–1015, end 1626–1633 | VALID | Qualitative. |
| Corollary 4.2 | 1017–1033 | VALID | Qualitative. |
| Lemma 4.3 | 1083–1093 | VALID | – |
| Lemma 4.4 | 1095–1110 | VALID | – |
| Lemma 4.5 | 1116–1140 | VALID | Bounds $`3M`$, $`M`$, $`2M`$. See F4. |
| Lemma 4.6 | 1160–1170 | VALID | – |
| Lemma 4.7 | 1172–1178 | VALID | $`C_0`$ absolute. |
| Lemma 4.8 (Rule 1) | 1184–1203 | VALID | $`C`$ does not depend on $`A`$; this is essential, and it is proved. |
| Lemma 4.9 (Rule 2) | 1205–1253 | VALID | $`C`$ depends on $`E,\varphi`$ only. |
| Lemma 4.10 (Rule 3) | 1255–1271 | VALID | – |
| Lemma 4.11 | 1280–1292 | VALID | $`m_*\ge\kappa_0`$. |
| Lemma 4.12 | 1296–1310 | VALID | $`\vert G\vert \le2/m_*`$. Uses (C3). |
| Lemma 4.13 | 1312–1326 | VALID | – |
| Lemma 4.14 | 1328–1340 | VALID | See F6. |
| Lemma 4.15 | 1344–1364 | VALID | – |
| Lemma 4.16 | 1379–1395 | VALID | (c) uses (C3). |
| Proposition 4.17 | 1421–1472 | VALID | – |
| Lemma 4.18 | 1482–1503 | VALID | Absolute numbers. Needs that the groups $`\Gamma'_n`$ are torsion-free. |
| Corollary 4.19 | 1507–1517 | VALID | – |
| Proposition 4.20 | 1521–1622 | VALID | $`c`$ depends only on $`Z,E,\varphi`$, not on $`\Gamma,\Omega,p,q,r`$; this is essential, and it is proved. |
| Lemma 4.21 | 1531–1552 | VALID | Absolute constants. |
| Lemma 6.1 | 1745–1769 | VALID | See F3. |
| Proposition 6.2 | 2000–2012 | VALID | – |
| Lemma 7.1 | 2027–2033 | VALID | Uses Theorem 2.7. |
| Corollary 7.2 | 2054–2069 | VALID | – |
| Corollary 7.3 | 2073–2092 | VALID | – |
| Proposition 8.1 | 2180–2206 | VALID | $`\kappa`$ depends on $`m`$; $`c=\vert \tau(y_0)\vert /(2C'')`$ does not. |

**Statements without a number.** The following are VALID: the remarks after Lemma 2.3 and before Lemma 2.4, the remarks at the end of Sections 4.10 and 4.11, the two remarks at the end of Section 5.3, (5.3), Section 5.5, remarks (1) and (2) in Section 6.5, the remark at the end of Section 6.6, the last paragraph of Section 6.7, the remark after Corollary 7.3, Section 8.1, the table and the examples (1) to (9) in Section 8.2, and Sections 8.4 and 8.5. Remark (3) in Section 6.5 is only a sketch and is called so. I filled in the details; it is correct, and it is not used.

## 4. The parts that only their writer had checked

**Proposition G, Section 6.6, with Lemma 6.1.**

* *Lemma 6.1.* The derivatives of the extension are bounded because $`\varphi`$ is flat to every order. The relation $`g_s'=g_{s+1}`$ at the points of $`E`$ follows from the estimates of second order. Off $`E`$ every set $`\{\alpha'=a\}`$ is a null set, because $`\varphi'`$ is real-analytic on each component, tends to 0 at an end point, and does not vanish identically. A relation as in (NR) gives, by difference quotients on $`E`$ or by a one-sided derivative at an end point of a component, $`e^{c\alpha(y_0)}=Ae^{cy_0}`$ and hence $`B=0`$.
* *(G1)–(G4)* can be satisfied in the stated order $`n_k,\chi_k,b_k`$. For a fixed shift $`i\ne0`$ the products $`\varsigma(j)\varsigma(j+i)`$ are independent, because they belong to the edges of a forest. Hoeffding's inequality is applied correctly. Between the lattice points the integral is affine in $`s`$. For $`k=1`$ condition (G4) is trivial, since $`\eta_1=1`$.
* *Step 1.* $`4^{k-1}\eta_k=(5/8)^{k-1}`$. The intervals $`I^*+t`$ are disjoint, since $`3\ell_k<\frac12b_{k-1}`$ and the values of $`\sigma_{k-1}`$ have distances $`\ge\frac12b_{k-1}`$. The sum is $`(1+3)(5/8)^{k-1}=\theta_k^2`$.
* *Step 2.* The recursion with $`A_k`$ and $`D_k`$ is correct, and so is the limit $`K\to\infty`$. The weight is 1<sub>[0,1)</sub> and the map is only a Borel map. Lemma 2.2(iii) is stated and proved in this generality.
* *Step 4.* There is no circle: Theorem 1.2 does not use Proposition G. It is applied with (NR), $`(*)_1`$ and (K) of $`\tau1_{E_s}`$.
* I give a second derivation of the compactness in Section 9.

**Proposition 6.2.** The two cases exhaust all classes; the empty class belongs to Case 2. In Case 1 (1) is true and (2) is false for $`\alpha(y)=y`$. In Case 2 (2) is true and (1) is false for the map of Theorem B. The addition on (NR) is correct.

**Lemma 7.1, Theorems 1.1 and 1.2, Corollaries 7.2 and 7.3.**

* For $`a\in𝒜`$ the set $`\{y\in V:\alpha'(y)=a\}`$ is empty, for $`a\notin𝒜`$ it is a null set. So Theorem 2.7 applies to $`\tau1_V`$.
* The deductions are complete. No result of Wang is used. In Sections 2 to 7 his preprint is cited only for credit and comparison.
* Corollary 7.2: outside $`E_1`$ the map $`\varphi_1`$ is locally a diffeomorphism, so this part of the image measure is absolutely continuous.
* Corollary 7.3: for complex $`\tau`$ the passage to negative frequencies goes through $`\bar\tau`$, and this is justified, since (7.1) passes to $`\tau b`$. The choice $`N_j=\frac23|\lambda_j|`$ leaves a distance $`\frac13|\lambda_j|`$ to both ends of $`[N_j,2N_j]`$. In the proof of (NR) the set $`J_t`$ is covered by a bounded number of dyadic intervals.

**Section 8.2.**

* *Table.* All entries are correct. By Theorem E and Lemma 2.5 there is one possible row for $`E_d`$, two for $`E_R`$ and three for $`E_s`$, and all six occur.
* *Example (4), random digits.* The mean value is at most $`1/(\pi l)`$. Hoeffding's inequality gives exactly the stated bound. The net has at most $`2^{2l^2}`$ points for $`l\ge13`$; the text says "for large $`l`$". The Borel–Cantelli argument and the case $`|\mu|>2^{8l}`$ are correct. The set $`E`$ does not depend on the random variables, as it must.
* *Example (5), symmetric Cantor set.* $`d_k=2^{-k-1}+\frac32\,4^{-k}\le2^{1-k}`$. The product formula, the choice of $`\lambda`$ and the lower bound $`c`$, which does not depend on $`m`$, are correct. The conclusion for all $`\tau`$ with $`|E\cap U|>0`$ is correct.
* *Examples (6), (7)* agree with Wang's text, including the limit $`\frac14\int_E\tau`$.

**Proposition 8.1.** The short proof is correct. The point is that $`\kappa`$ depends on $`m`$ and the constant $`c`$ does not. The case $`a=1`$ is included.

**Section 2.** Lemma 2.2(iii) uses (K) only on $`[0,1]`$ and passes to all intervals by translation; at most $`4C+1`$ neighbours $`j`$ occur for each $`i`$. Lemmas 2.4, 2.5 and 2.6 are correct in the general form.

**Corollary 4.2 and Theorem D.** In Corollary 4.2 the high frequencies of $`g`$ are treated by the expansion in powers of $`\varphi(y)`$, with a summable majorant. The substitution $`u=x+y`$, $`y=-s`$ gives (5.1), $`\Lambda_w(f,g,h)=\Lambda^-_{w^-}(f,h,g)`$. Property (D<sub>\*</sub>) is symmetric in the three functions, and (C1)–(C3) pass to $`S^-`$.

**Theorem E.** Existence by exhaustion, uniqueness, (ii) and (iii) are correct. Also the remark that the partition does not depend on $`|\tau|`$, and the equivalence "$`|E_s|=0`$ if and only if the image measure is the sum of a discrete measure and a Rajchman measure".

## 5. Points of special care

* **Measurability.** The measures $`\mu^F_u,\mu^G_u,\mu^H_u`$ are built from countably many weak limits $`f_p,g_p,h_p`$, so one null set of exceptional $`u`$ is enough. Inverse images of null sets under $`(x,y)\mapsto x+\varphi(y)`$, $`x+y`$, $`x`$ are null sets, and the paper says so. The atoms are selected measurably by König's lemma. In Proposition 3.4 the interval $`J(t)`$ can be chosen measurably, because the quantity is continuous in its centre.
* **Saturation.** No abstract saturation is used. All infinite scales come from explicit diagonal choices (Lemmas 3.5, 4.3(ii), 4.11, 4.14).
* **Return from the ultrapower.** It is always by contradiction (Propositions 3.7 and 3.10, Theorem 4.1). The constants obtained in this way are not effective, and the paper does not claim more. In Proposition 3.10 the constants $`R_*`$ and $`𝔪_1`$ depend on $`w`$; this is stated, and at the end of the proof $`w`$ is fixed.
* **Circularity in Section 3.** Proposition 3.7 first takes $`\eta`$ from Proposition 3.4 and then $`\varepsilon`$ from Lemma 3.5. This works only because $`\eta`$ does not depend on $`\varepsilon`$. It does not.
* **Density points.** Theorem 3.1 is applied to the set $`E'`$ of the density points of $`E_a`$ in $`E_a`$. The null set $`E_a\setminus E'`$ is dropped by Lemma 2.1. Every point of $`E'`$ is an accumulation point of $`E'`$, which is what (3.1) needs.
* **Unit ball and bounded functions.** Proposition 3.4 is for bounded functions. Proposition 3.7 passes to $`L^2`$ with the dual function, which is bounded by Lemma 3.2 because $`a\ne0`$. In Section 4 the rules hold for limits of bounded functions, and Lemma 4.12 shows with (C3) that the extremal triple is of this kind. On $`E_s`$ this step fails, and by Theorem B it must fail. Section 8.6 describes this correctly.
* **The weight where it vanishes.** All sets are subsets of $`U=\{\tau\ne0\}`$. The four properties depend only on $`\alpha`$ and $`U`$ (Section 8.1). Points with $`\alpha'(y)=a`$ and $`\tau(y)=0`$ play no role.
* **Projective and Hilbert tensor product.** With the projective tensor product (K) is the compactness of $`T_1`$, by Mazur's theorem. The remark on the Hilbert tensor product is attributed to Wang, and it is correct.

## 6. Attempts to break the statements

None of these attempts succeeded.

* $`\alpha(y)=y+b`$: (K) and $`(*)_1`$ hold, all decay properties and $`(**)_1`$ fail. This agrees with Theorems 1.1, 1.2, D and E, Corollaries 7.2 and 7.3 and Proposition 6.2.
* $`\alpha(y)=ay+b`$ on a piece with $`a\ne1`$: all four properties fail, and $`(*)_a`$ fails.
* Constant $`\alpha`$: this is the relation of (NR) with $`A=0`$. It is not contained in (NR), but $`(*)_0`$ fails. So the exclusion of $`A=0`$ loses nothing.
* $`\varphi(y)=\log(e^y+1)`$: Theorem 4.1 is false without (C2). The paper says this in Section 8.5(2), and it is right.
* $`a=0`$ in Lemma 3.8: false, with a long arithmetic progression. The paper says so.
* Lemma 4.18 for groups with torsion: false, for example for the Haar measure on a profinite group. The proof uses torsion-freeness at the right place.
* $`E`$ finite in Lemma 6.1, $`k=1`$ in Proposition G, the empty class in Proposition 6.2, small $`l`$ in example (4), the two smallest factors of the product in example (5) ($`k=2`$ and $`i=1`$, both $`\cos(\pi/4)`$): all fine.

*Numerical tests* (folder `checks/paper-b-audit`; scripts and results):

* `check_examples`: for $`p`$ from 17 to 4099 the largest Fourier coefficient in (6.5) is $`p^{-1/2}`$ up to rounding, so the bound is sharp. In example (5) the smallest tested product is 0.93; the text claims at least 0.44.
* `check_propG_step`: for random signs the norm in Step 1 decays about like $`V^{-1/2}`$, where $`V`$ is the number of values of $`\sigma_{k-1}`$ (0.30 for $`V=16`$); for periodic signs it is clearly larger (0.50).
* `check_atoms_order`: for measures on $`ℤ`$ whose largest atom is at most 0.9, the smallest violation of the relations in Lemma 4.18 that was found is 0.36.
* `check_discrete_inequality`: for $`a=2,-1,3`$ the largest value of $`S`$ in Lemma 3.8 that was found stays away from 1 if $`\max f^2`$ does; for $`a=0`$ it is 1.
* `check_thmB_output`: $`T(f_k,g_k)`$ approaches $`I_0c_k(-q_kx)`$ as in (6.8); the mean error is 0.04 for $`k=16`$.

## 7. Literature and credit

**Wang, Hexagon 2612.09441, versions 1 (27 December 2026) and 2 (30 December 2026).** I read version 2 completely and compared every sentence of the paper about it.

* Correct: the description of Theorems 1.1, 1.2, 1.3 and of Propositions 2.1, 7.3 and 7.4; the windows $`|r-n|\le W`$, $`|s+an|\le(2+|a|)W`$; the factor between $`2^{-3/2}`$ and 1 in Lemma 4.2; the set $`H_R`$; the literal quotation "Even for one slope the test is a limit ..."; the remarks on maps of class $`C^1`$ and on countably many pieces $`y+b`$; the remark on the Hilbert tensor product; what is new in version 2.
* The credit is fair. The paper says in the abstract, in Section 1.4 and in Section 1.6 that both properties were characterised before by Wang for all smooth maps. For completeness see F10.
* **"Single characters are enough where Wang uses windows": correct.** Wang's conditions are, up to a bounded factor, conditions on the norms of bilinear maps with coefficients $`b_a(r,s)`$ in growing windows. $`(**)_a`$ and $`(*)_1`$ concern only the size of the single coefficients. Theorems A, C and D prove that this is enough for the decay at every slope, and so for the compactness at every slope except 1. Theorem B shows that it is not enough for the compactness at the slope 1. The paper does not claim more.

**Bourgain, preprint IHES/M/87/3 (February 1987).** The quotations from pages 2, 3 and 14 and the statement of Lemma 5 for $`R=1`$ agree with the scan. The first lower index of the Besov space is indeed only partly legible.

**Other sources.**

* Joly–Métivier–Rauch, Numdam exposé III: Proposition 2.2 and Théorème 4.1 are described correctly. The complete proofs are announced there for another paper.
* Christ, arXiv:2007.12753v2: Theorem 4.2 and Corollary 4.3 are described correctly.
* Christ–Zhou, arXiv:2203.16725v2: Theorem 2.2 and Lemma 2.3 give the gain of a power "in substance"; this wording is appropriate.
* Durcik–Guo–Roos, arXiv:1704.01546v3, Lemma 1.4, and Durcik–Roos, arXiv:2210.01326v1, Theorem 1: correct.
* Hsu–Lin, arXiv:2410.15791v2, Theorem 1.1: correct.
* Problem sheet P063: the two older results of the project are reported correctly.
* The bibliographic data agree with Crossref and arXiv.

## 8. Comparison with the three earlier audit reports

All corrections demanded in `AUDIT.md`, `AUDIT-SLOPE-0.md` and `AUDIT-SLOPE-1.md` are in the paper. Only an optional simplification (F5 of `AUDIT.md`) was not adopted. The section on provenance agrees with these reports, except for F8.

## 9. Second derivations of two critical steps

I chose the compactness in Proposition G, because only its finder and the writer of the paper had checked it. And I chose Lemma 4.18, because there measures on chains of windows become a pointwise relation, on which the end of the proof of Theorem C rests.

### 9.1 Proposition G: compactness for the weight 1<sub>[0,1)</sub> and the map y+φ(y)

This derivation uses (G1) to (G4), and (G4) only at the points $`s\in\ell_kℤ`$. It needs neither interpolation, nor neighbouring intervals, nor Lemma 2.2(iii).

Fix $`k`$ and write $`n=n_k`$, $`\ell=1/n`$. Let $`t_j`$ and $`\varsigma(j)`$ be the values of $`\sigma_{k-1}`$ and $`\varsigma_k`$ on the $`j`$-th cell. For unit vectors $`f,g`$ let
```math
T_k(f,g)(x)=\int_0^1\varsigma_k(y)\,f(x+y+\sigma_{k-1}(y))\,g(x+y)\,dy .
```
*Claim:* $`\|T_k(f,g)\|^2\le2(\tfrac58)^{k-1}`$.

Let $`\theta\in[0,\ell)`$, $`I_m=[m\ell+\theta,(m+1)\ell+\theta)`$ and $`a_t(m)=\int_{I_m}f(z+t)g(z)\,dz`$ for $`t\in V_{k-1}`$. For $`x=i\ell+\theta`$ and $`y`$ in the $`j`$-th cell the point $`x+y`$ runs through $`I_{i+j}`$. So
```math
T_k(f,g)(i\ell+\theta)=\sum_{j=0}^{n-1}\varsigma(j)\,a_{t_j}(i+j)
```
exactly. We square, sum over $`i\inℤ`$, and put $`m=i+j`$, $`s=j'-j`$. This gives
```math
\sum_i|T_k(f,g)(i\ell+\theta)|^2=n\sum_{s}\sum_{t,t'}\Bigl(\int\varrho_t(y)\varrho_{t'}(y+s\ell)\,dy\Bigr)\sum_ma_t(m)\,\overline{a_{t'}(m+s)} .
```
*Terms with $`s=0`$.* Here only $`t=t'`$ occurs, and the integral is $`|Y_t|\le(\frac58)^{k-1}`$. We have $`|a_t(m)|^2\le\|f1_{I_m+t}\|^2\|g1_{I_m}\|^2`$. For fixed $`m`$ the intervals $`I_m+t`$ are disjoint by (G2). So $`\sum_t\sum_m|a_t(m)|^2\le1`$, and these terms give at most $`n(\frac58)^{k-1}`$.

*Terms with $`s\ne0`$.* By (G4) the integral has modulus at most $`\eta_k`$. Since $`\sum_m|a_t(m)|\le1`$, these terms give at most $`n\,\eta_k4^{k-1}=n(\frac58)^{k-1}`$.

We integrate over $`\theta\in[0,\ell)`$ and get the claim.

Now let $`T^{(k)}`$ be the operator for $`\sigma_k`$, and let $`A_k,D_k`$ be as in the paper. Then $`T^{(k)}(f,g)=T^{(k-1)}(A_kf,g)+\frac12T_k(D_kf,g)`$, and $`\|A_k\|\le1`$, $`\|D_k\|\le2`$. We iterate and let $`K\to\infty`$. So for every $`k_0`$ the function $`T(f,g)`$ has distance at most
```math
\sum_{k>k_0}\sqrt2\,(\tfrac58)^{(k-1)/2}
```
from the set $`\{T^{(k_0)}(f',g):\|f'\|\le1\}`$. The operator $`T^{(k_0)}`$ is a finite sum of operators $`\int_If(x+y+t_I)\,g(x+y)\,dy`$. By the argument for $`E_d`$ in the proof of Theorem E(ii) each of them maps the unit balls to a relatively compact set in $`L^2[0,1]`$. So the set in (K) is totally bounded. $`\square`$

### 9.2 Lemma 4.18 by an ordering argument, without Fourier analysis

We make the reduction ($`\mu_1`$ has no atoms, $`\sigma\ne0`$) and the localisation of the paper, but with the bound $`\varepsilon=10^{-3}`$ for the three variation norms. Let $`m>n`$, and let $`\mu,\gamma,\nu`$ be the images of $`\mu_{1,n},\mu_{2,n},\mu_{3,n}`$ in $`\Delta=\ker(\Gamma'_m\to\Gamma'_n)`$ under $`p\mapsto p_m-p_m^0`$, $`j\mapsto j_m-j_m^0`$, $`r\mapsto r_m-r_m^0`$. These are probability measures on a countable group.

The image of $`\sigma_n`$ lives on $`\{(a,b,c)\in\Delta^3:a+b+c=0\}`$. In the coordinates $`(a,b)`$ it is within $`\varepsilon`$ of each of the three measures $`\mu(a)\gamma(b)`$, $`\mu(a)\nu(-a-b)`$, $`\gamma(b)\nu(-a-b)`$. Hence
```math
\sum_a\mu(a)\,\|\gamma-\nu(-a-\cdot)\|_{\ell^1}\le2\varepsilon,\qquad\sum_b\gamma(b)\,\|\mu-\nu(-b-\cdot)\|_{\ell^1}\le2\varepsilon .
```
Let $`\kappa=\frac1{30}`$. By Chebyshev's inequality there is $`A\subset\Delta`$ with $`\mu(A)\ge1-\kappa`$ such that $`\|\gamma-\nu(-a-\cdot)\|_{\ell^1}\le2\varepsilon/\kappa=0.06`$ for $`a\in A`$. For $`a,a'\in A`$ and $`d=a'-a`$ we get $`\|\gamma-\gamma(\cdot+d)\|_{\ell^1}\le0.12`$, and so
```math
|\gamma(D)-\gamma(D+d)|\le0.06\qquad\text{for all }D\subset\Delta .
```
In the same way there is $`B`$ with $`\gamma(B)\ge1-\kappa`$ such that $`\mu`$ is almost invariant under all differences of elements of $`B`$.

The group $`\Delta`$ is a subgroup of $`\Gamma_{R_m}={}^*ℝ/𝔬_{R_m}`$, and $`𝔬_{R_m}`$ is convex. So $`\Delta`$ has a total order that is invariant under translations. (Every torsion-free abelian group has one. Here torsion-freeness is used.) Choose finite sets $`A'\subset A`$ and $`B'\subset B`$ with $`\mu(A'),\gamma(B')\ge1-2\kappa`$. Let $`a_\pm`$ and $`b_\pm`$ be their largest and smallest elements, $`d_A=a_+-a_-`$ and $`d_B=b_+-b_-`$.

*Claim: $`d_A=d_B=0`$.* Otherwise, by symmetry, let $`d=d_A\ge d_B`$ and $`d>0`$. Let $`D=\{b\in\Delta:b_-\le b\le b_+\}`$. Then $`\gamma(D)\ge1-2\kappa`$ and $`\gamma(D+d)\ge1-2\kappa-0.06`$. Since $`b_-+d\ge b_+`$, we have $`D\cap(D+d)\subset\{b_+\}`$. So
```math
\gamma(\{b_+\})\ge2(1-2\kappa)-0.06-1\ge0.80 ,
```
and by the almost invariance $`\gamma(\{b_++d\})\ge0.74`$. The sum of these two masses is larger than 1, a contradiction.

So $`A'`$ is a single point, and $`\mu`$ has an atom of mass at least $`1-2\kappa\ge0.93`$. This holds for every $`m>n`$. As in the paper these atoms form a chain, and $`\mu_1`$ has an atom, a contradiction. $`\square`$

*Remark.* The two displayed sums are the relations (3.12), and the rest is the argument of the second half of the proof of Lemma 3.8. So the two lemmas rest on the same fact. I do not recommend to change the text for this reason.

## 10. Readability

The paper is readable for an expert who sees it for the first time. The list of properties and conditions in Sections 1.2 and 1.3, the main ideas in Section 1.8 and the plan in Section 4.2 are sufficient for orientation. The places where $`a\ne0`$, $`a\ne1`$, (C2) and (C3) are used are marked. The reader is warned that $`\Gamma`$, $`ℋ_p`$, "light" and "atomic" have different meanings in Sections 3 and 4.

* *Wrong:* F1 and F8 only.
* *Unclear:* F2, F4, F5, F6, F7.
* *Could be omitted* (no need to do so): the paragraph after Theorem 2.7 (line 522), which is not used; the remark after Lemma 2.3 (line 436), which serves only for the comparison with Wang; remark (3) in Section 6.5 (line 1904), a sketch; the last paragraph of Section 8.6 (line 2229), heuristics.

## 11. What was not checked

* The proof of Theorem 2.7 (companion paper, audited separately).
* Wang's proofs, except where the paper describes them. Examples (6) and (7), Section 8.5(1) and the remark on his proof in Section 8.6 rest on his text. Nothing else depends on them.
* The journal version of Bourgain's paper and the paper of Joly, Métivier and Rauch in the Annals. The paper says that it has not seen them either.
* There is no formal (computer-checked) proof, and no human has checked this audit.

## 12. Files

* This report.
* `suggested_changes.diff` (not published): the corrections F1 to F10, 12 changed lines. All of them are made in the published version.
* `checks/paper-b-audit/` in this folder: five scripts with their results.
