*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `NOTE-SLOPE-1-CRITERION.md`. Its findings F1 to F11 are carried out in the published version; for F5 it says "a geometric criterion" in place of "the answer". Line numbers refer to the audited file (two less than in the published text). sha256 of the original report: e6cd40d2590093ea31820f24843e1d52590611271ba688b885ebd4ca6ffd9f45.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of the note on the criterion (G) (P063, slope 1)

30 December 2026. Object: the first version of `NOTE-SLOPE-1-CRITERION.md`, 27026 bytes, sha256 `29ad19fd4a3093dacc7113066fdc766011232d3b52adb799be793136d574adfd` (checked). I checked the whole text line by line, mainly Theorem A with its proof and Section 3. I did not look for other reports on this object.

## 1. Result

**Theorem A is correct, with the constants and quantifiers as stated. I found no gap.** I derived every step twice by hand. I also proved the hard direction (small $`\gamma`$ forces small tail) a second time by a different argument (Section 4). The examples in Section 3 are correct, including Example 3 with the constants of v1. My findings are small: one inexact citation, one missing sentence on the status of a quoted result, and wording.

| Statement | Verdict |
|---|---|
| Lemma 1 | VALID |
| (2.1), (2.2) | VALID |
| Lemma 2 | VALID |
| Section 2.2, (2.3): first inequality of (1.5) | VALID |
| (2.4) | VALID |
| Proposition 3 | VALID |
| Section 2.4: second inequality of (1.5), (2.10), equivalences | VALID |
| **Theorem A (a), (b), (c)** | **VALID** |
| 3.1, 3.3, Example 2, Example 3 | VALID |
| 3.2, 3.4, Example 1 | VALID WITH MINOR FIXES (F7, F8, F9) |
| Corollary B, checked only relative to the results it quotes | VALID WITH MINOR FIXES (F1, F2) |
| Comments in 1.2 and 1.3, heading, Sections 4 and 5 | VALID WITH MINOR FIXES (F3, F4, F5, F10) |
| **The whole text, as far as I checked it** | **VALID WITH MINOR FIXES** |

F6 and F11 are slips of a few words inside Section 2. They do not change a verdict.

## 2. Findings

None of them touches the proof of Theorem A.

**F1. Section 1.3, after the proof of Corollary B. Citation; minor.** "By v1, Lemma 1.2, $`(*)_1`$ is a consequence of (G)$`_{E_1}`$." Lemma 1.2 of v1 assumes (K) for $`\tau`$. Here one only knows (K) for $`\tau1_{E_1}`$. The *proof* of Lemma 1.2 gives what is needed, and so does S1, Theorem E(iii).
*Corrected text:* "By S1, Theorem E(iii) (or by the proof of v1, Lemma 1.2, for the weight $`\tau1_{E_1}`$), $`(*)_1`$ is a consequence of (G)$`_{E_1}`$."

**F2. Corollary B and Section 4, "Settled", item 1. Status of a quoted result; minor.** Corollary B rests on v1, Corollary 1.4, which uses (W1) and (W2), two results of Wang's unrefereed text. The object does not say so. The dependence can be removed: take the proof in the audit of S1, Section 4.3, and use Theorem A in place of its item (h).
*Text to add:* "v1, Corollary 1.4 uses (W1) and (W2) from Wang's unrefereed text. The proof in the audit of S1, Section 4.3, with Theorem A in place of item (h) there, gives Corollary B without them."

**F3. Section 1.2, "a family of countably many tests". Wording.** Countably many *sets* $`S`$ suffice. But (G)$`_E`$ is one statement "for every $`c`$ there is $`\delta`$", uniform in $`S`$ and in all $`|s|\le\delta`$. Section 4, "Settled", item 1 says it correctly.
*Corrected text:* "and by (b) only countably many sets $`S`$ occur in it".

**F4. Section 4, "Settled", item 2. Wording.** "$`\mathrm{tail}(N)`$, the exact measure of compactness" says too much. Lemma 2 only shows that $`\mathrm{tail}(N)\to0`$ is equivalent to (K)$`_E`$, with a loss of the factor $`2A+1`$.
*Corrected text:* "$`\mathrm{tail}(N)`$, which tends to 0 if and only if (K)$`_E`$ holds, and $`\gamma(\delta)`$ control each other polynomially (1.5)."

**F5. Title of 1.3 and Section 4, "Settled", item 1. Wording; optional.** "The answer": Wang's Theorem 1.2 (version 2) is also a necessary and sufficient condition for all smooth maps, as the object itself says later. "A geometric answer" would be exact. One could add that the question is taken in the form (K). Wang calls this the projective tensor interpretation and says that the Hilbert tensor product would give a different question.

**F6. Proposition 3, first line of the proof. Slip.** "$`m,M,c_0,c_1,c_2`$ are positive numbers": $`m`$ may be 0.
*Corrected text:* "$`m\ge0`$ is an integer and $`M,c_0,c_1,c_2`$ are positive numbers; they depend only on …".

**F7. Section 3.4. Wording.** For $`F_2(t)=e(kt)`$ the test function given by Section 2.2 is not $`\overline{(1_Ee(k\beta))(-x)}`$ itself. It is the difference of two close translates of this function, which suppresses the low frequencies.
*Corrected text:* "one tests with the difference of two close translates of $`\overline{(1_Ee(k\beta))(-x)}`$, that is, with a single character of $`\beta`$".

**F8. Example 1. Small omission.** Theorem A assumes (1.1). Here this holds only after a null set is removed from $`E`$: at every point of $`E_j`$ that is an accumulation point of $`E_j`$ one has $`\alpha'=1`$.
*Text to add:* "(then $`\alpha'=1`$ almost everywhere on $`E`$, and we remove a null set)".

**F9. Section 3.2. Citation.** Besides 1K, Lemma 1(iv), Lemma 1(iii) is used too, to pass between $`U_j`$ and $`U_j\setminus U_{j-1}`$ and between the weights $`\tau1_{U_j}`$ and $`1_{U_j}`$.

**F10. Heading. Inaccurate sentence.** "v1 and S0 are quoted only in Corollary B." v1 is also quoted in 1.1, after Corollary B and in Example 3 (parameters, (3.2), Section 3.3). S0, Corollary C.1 and 1K, Lemma 1(iv) are used in 3.2, and the remark on weights (1K, Lemma 1(iii)) is used in Corollary B. The statement that Theorem A and its proof are self-contained is correct.

**F11. Section 2.1, sentence after (2.2). Slip.** "The third bound is the only place where (1.1) is used." Lemma 1 is also used just before (2.1), where $`T_E(f,g)(x)`$ is defined for all $`x`$.
*Corrected text:* "(1.1) is used only through Lemma 1: here, and for the definition of $`T_E(f,g)(x)`$ for all $`x`$."

## 3. What was checked, point by point

**(a) Lemma 1, (2.2), Lemma 2.** On the compact closure of $`E`$ one has $`|\alpha'|\ge2\kappa`$. Uniform continuity gives $`\delta`$, and $`C_E=\#\{J\}/\kappa`$.
* The first two bounds in (2.2) hold for every bounded measurable $`\beta`$. Only the third one needs (1.1).
* Borel representatives are treated correctly. If $`S`$ changes by a null set, $`E(S)`$ can change by a set of positive measure, so (G)$`_E`$ is about sets and not classes. The sets $`S_{\theta,\rho}`$ are defined by fixed Borel functions $`|f_j|,\psi`$, and $`S=S_*-z'`$ is Borel.
* Lemma 2, "if": $`F\mapsto1_{[0,1]}P_NF`$ has Hilbert–Schmidt norm $`(2N)^{1/2}`$. "Only if": every point lies in exactly $`2A+1`$ of the intervals $`[j-A,j+A+1)`$, so $`\sum_ja_jb_j\le2A+1`$. Since $`\hat h=0`$ on $`(-N,N)`$, $`\int u(\cdot-j)h=\int(u-P_Nu)(\cdot-j)h`$. This handles the difference between $`L^2(ℝ)`$ and $`L^2[0,1]`$.

**(b) (2.3).** $`\hat h(\xi)=\overline{(1-e(s\xi))\hat u(\xi)}`$, and $`|1-e(s\xi)|\le2\pi\delta\cdot\delta^{-1/2}`$ for $`|\xi|<\delta^{-1/2}`$. The integrand $`F_1(\beta(y)+z)\overline{u(y-z+s)}`$ is measurable in $`(y,z,s)`$, so $`m`$ is measurable in $`(z,s)`$; in $`z`$ it is in $`L^1\cap L^\infty`$. The constant is $`\max(2\pi|E|,2|E|^{1/2})`$.

**(c) (2.4).** $`K_N`$ is even, so $`\int K_N(s)1_{E(S)}(y-z+s)ds=(K_N*1_{E(S)})(y-z)`$. The first expression gives $`|D_N(z;S)|\le|E(S-z)|\le|E|`$, and $`\int|E(S-z)|dz=|E||S|`$. So $`\|D_N(\cdot;S)\|\le|E||S|^{1/2}`$ for every $`S`$ of finite measure. The kernel is real and even, so $`Q_N`$ commutes with $`x\mapsto z'-x`$.

**(d) Steps 1 and 2.**
* $`\langle T,Q_NT\rangle=\int|\hat T|^2\min(|\xi|/N,1)\ge\lambda^2/4`$.
* For each $`(y,z)`$ at most one pair $`(i,j)`$ has $`f_j(z+\beta(y))g_i(z)\ne0`$. So the pointwise bound $`|fg|\le2^{-m}(|f|^2+|g|^2)`$ is integrated only once, and the pairs with $`|i-j|>m`$ give at most $`4C_E^{1/2}|E|2^{-m}`$.
* For $`|i-j|\le m`$ each $`i`$ has at most $`2m+1`$ partners. This gives $`(2m+1)|E|/M`$ in (b).
* With the chosen $`m`$ and $`M`$ both sums are $`\le\lambda^2/16`$. If all remaining pairs with $`\|f_j\|\|g_i\|>0`$ had $`|\Lambda|<c_0\|f_j\|\|g_i\|`$, their sum would be $`<c_0(2m+1)=\lambda^2/8`$, a contradiction. So a pair as in (2.6) exists.
* $`m`$, $`M`$, $`c_0`$ are chosen in this order and depend only on $`\lambda,|E|,C_E`$.

**(e) Step 3.** $`\int_0^{1/2}e(-v)dv=1/(\pi i)`$, and $`\int_0^11[|f_j|>2^{j+1}\rho]\,d\rho=2^{-j-1}|f_j|`$. Fubini is allowed, since the integrand is dominated by $`\sup|H|\,|g_i(z)|`$ on $`E\timesℝ`$ and $`\|g_i\|_{L^1}\le2^{-i}\|g_i\|^2`$. In (2.7) the powers $`b^2`$ (for $`|S_*|`$), $`b`$ (for $`\|g_*\|_{L^1}`$) and $`b`$ (for the pairing) are right. (2.8) is $`(c_0b/2\pi)^2/|E|`$.

**(f) Step 4.** $`Q_NT_*`$ is a bounded function defined everywhere, so $`J`$ is defined at every point. A suitable $`z'`$ exists, since otherwise $`\int|g_*||J|<c_1b^2`$. With $`x=z'+z-y`$ one gets $`x+y=z'+z`$ and $`z'-x=y-z`$, which is (2.9). The same $`S`$ appears twice because $`1_{S_*}`$ enters the form $`\langle Q_NT_*,T_*\rangle`$ twice, once through each factor, and both copies are moved by the same $`z'`$. The final power is $`b^2/b=b\ge|S|^{1/2}`$. If $`|S|=0`$, then $`|E(S-z)|=0`$ for almost all $`z`$, so $`J(z')=0`$, which is excluded. The size is $`\lambda^6(2m+1)^{-3}2^{-m}\ge c\lambda^9`$.

**(g) Section 2.4.** $`\int_{|s|>\delta}K_N\le2/(\pi^2N\delta)`$. With $`\delta=N^{-1/2}`$ one gets $`c\lambda^9\le\gamma(N^{-1/2})+|E|N^{-1/2}`$. Both parts of (2.10) are right: Chebyshev, and $`t^2\le ct`$ for $`0\le t\le c`$ together with $`\int|E(S-z)|dz=|E||S|`$. In (b) the finite Borel measure $`|\cdot|+\mu`$ on $`[-R,R]`$ can be approximated by finite unions of rational intervals, also if $`\mu`$ is singular or has atoms. Since $`(1-\varepsilon)|S|\le|I|\le(1+\varepsilon)|S|`$, the quotients in (1.4) converge. The restriction $`\delta\le1`$ is used here and is stated.

**(h) Section 3.** 3.1: the proof uses only that $`\beta`$ is bounded and measurable and that the image of $`1_Edy`$ under $`y+\beta(y)`$ has a bounded density. 3.3: the compactness of $`ℱ_n`$ is right, also for changing types of end points. Example 2: the phases of the two conditions differ by $`kaz-k(a-1)s`$. Example 3, compared with v1, Section 3:
* (3.1): $`2q_k/r_k\le2/(4^kp_k^2)\le1/(2kp_k)`$ by (3.2) of v1.
* $`r_k/(q_kK_k)\ge4^kp_k/k\to\infty`$, so $`|S_k|\sim3/(2K_k)`$ and $`|Z_k|\sim z_0/(16K_k)`$. The quotient tends to $`z_0/24>z_0/25`$.
* $`\nu_k(y-z)=\nu_k(y)`$ fails only on a set of measure about $`1/(2k)`$.
* In units of $`|E|`$: lower bound $`\frac38-\frac1{32}=\frac{11}{32}`$, mean value at most $`\frac14`$, difference $`\frac3{32}>\frac1{16}`$, and $`\frac1{16}(z_0/25)^{1/2}=\frac1{80}z_0^{1/2}`$.
* Only the easy direction (K)$`\Rightarrow`$(G), that is (2.3), is used. So this proof of the failure of (K) does not depend on Proposition 3.

## 4. Second derivation of the most critical step

The most critical step is Proposition 3, the passage from three arbitrary functions to one set. The text makes three choices there (a pair of levels, a point $`(\theta,\rho)`$, a point $`z'`$) and needs a bounded $`H`$. The following proof makes none of these choices and does not use $`H`$. It shares with the text the dyadic levels, the formula of Step 3 and the positivity of $`Q_N`$.

Fix $`N\ge1`$ and put $`Q=Q_N`$, $`𝒯(f,g)=Q^{1/2}T_E(f,g)`$, $`A=(\max(C_E,1)|E|)^{1/2}`$,
```math
\eta=\sup\{|S|^{-1/2}\|D_N(\cdot;S)\|:\ S\text{ Borel},\ 0<|S|<\infty\}.
```
By (2.4) and Section 2.4, $`\eta\le|E|`$ and $`\eta\le\gamma(N^{-1/2})+|E|N^{-1/2}`$.

**(A) A kernel identity.** For a Borel set $`S`$, $`|S|<\infty`$, and $`g\in L^1\cap L^2`$,
```math
\langle QT_E(1_S,g),T_E(1_S,g)\rangle=\iint g(z_1)\overline{g(z_2)}\,D_N(z_1-z_2;S-z_2)\,dz_1dz_2 .
```
*Proof.* With $`z=x+y`$ we have $`T_E(1_S,g)=\int g(z)v_z\,dz`$, where $`v_z(x)=1_{E(S-z)}(z-x)`$ and $`\|v_z\|^2\le|E|`$. So the left side is $`\iint g(z_1)\overline{g(z_2)}\langle v_{z_1},Qv_{z_2}\rangle`$. Since $`Q`$ commutes with reflections, $`(Qv_{z_2})(x)=(Q1_{E(S-z_2)})(z_2-x)`$. With $`y=z_1-x`$ and $`z=z_1-z_2`$
```math
\langle v_{z_1},Qv_{z_2}\rangle=\int_E1_{S-z_2}(\beta(y)+z)\,(Q1_{E(S-z_2)})(y-z)\,dy=D_N(z;S-z_2).\qquad\square
```

**(B)** Cauchy–Schwarz in $`z_1`$ for fixed $`z_2`$, and $`|S-z_2|=|S|`$, give
```math
\|𝒯(1_S,g)\|^2\le\eta\,|S|^{1/2}\|g\|_{L^1}\|g\| .
```

**(C)** Let $`|g|\le1_G`$. By Lemma 1, $`|T_E(1_S,g)|\le\min(C_E|S|,|G|)`$, and $`\int|T_E(1_S,g)|\le|E|\min(|S|,|G|)`$. So
```math
\|𝒯(1_S,g)\|\le A\min(|S|,|G|).
```
This is the only place where (1.1) is used.

**(D)** Let $`S\subset F`$, $`|g|\le1_G`$, $`|F|=\varphi`$, $`|G|=\psi`$, $`r=\varphi/\psi\in(0,\infty)`$. Then
```math
\|𝒯(1_S,g)\|\le(1+A)(\varphi\psi)^{1/2}\min\bigl(\eta^{1/3},\ \min(r,1/r)^{1/2}\bigr).
```
*Proof.* (C) gives $`A\min(\varphi,\psi)=A(\varphi\psi)^{1/2}\min(r,1/r)^{1/2}`$. (B) gives $`\eta^{1/2}\varphi^{1/4}\psi^{3/4}=(\varphi\psi)^{1/2}\eta^{1/2}r^{-1/4}`$, which is $`\le(\varphi\psi)^{1/2}\eta^{1/3}`$ if $`r\ge\eta^{2/3}`$. If $`r<\eta^{2/3}`$, (C) gives at most $`A(\varphi\psi)^{1/2}\eta^{1/3}`$. $`\square`$

**(E) Summation.** Let $`\|f\|,\|g\|\le1`$, let $`f_j,g_i`$ be as in Step 2, $`F_j=\{f_j\ne0\}`$, $`G_i=\{g_i\ne0\}`$, $`a_j=2^j|F_j|^{1/2}\le\|f_j\|`$, $`b_i=2^i|G_i|^{1/2}\le\|g_i\|`$. The formula of Step 3 for $`f_j`$ and Minkowski's inequality give $`\|𝒯(f_j,g_i)\|\le2^{j+1}\pi\sup_{\theta,\rho}\|𝒯(1_{S_{\theta,\rho}},g_i)\|`$ with $`S_{\theta,\rho}\subset F_j`$, and $`|2^{-i-1}g_i|\le1_{G_i}`$. By (D), with $`r=|F_j|/|G_i|`$,
```math
\|𝒯(f_j,g_i)\|\le4\pi(1+A)\,a_jb_i\min\bigl(\eta^{1/3},\min(r,1/r)^{1/2}\bigr).
```
Moreover $`a_jb_i\min(r,1/r)^{1/2}=2^{i+j}\min(|F_j|,|G_i|)`$, which is $`\le2^{-|i-j|}a_j^2`$ if $`j\ge i`$ and $`\le2^{-|i-j|}b_i^2`$ if $`i>j`$. Use the bound with $`\eta^{1/3}`$ for $`|i-j|\le m`$ and the other one for $`|i-j|>m`$. For every integer $`m\ge0`$
```math
\|𝒯(f,g)\|\le4\pi(1+A)\bigl((2m+1)\eta^{1/3}+2\cdot2^{-m}\bigr).
```
(The partial sums converge by (2.2).)

**(F) Conclusion.** The multiplier of $`Q`$ is 1 for $`|\xi|\ge N`$, so $`\mathrm{tail}(N)\le\sup\|𝒯(f,g)\|`$. If $`\eta=0`$, let $`m\to\infty`$; then $`\mathrm{tail}(N)=0`$. Otherwise choose $`m`$ with $`2^{-m}\le\min(1,\eta)^{1/3}<2^{1-m}`$. Then
```math
\mathrm{tail}(N)\le C\bigl(1+\log^+(1/\eta)\bigr)\eta^{1/3},\qquad C=C(|E|,C_E),\qquad\eta\le\gamma(N^{-1/2})+|E|N^{-1/2}.
```
Since $`\eta\le|E|`$, this contains the second inequality of (1.5). $`\square`$

**(G) Converse without $`\gamma`$.** For $`\|g\|\le1`$ and $`\tilde u(x)=1_{E(S)}(-x)`$ we have $`\int g(z)D_N(z;S)dz=\langle T_E(1_S,g),Q\tilde u\rangle`$. So $`\eta\le|E|^{1/2}\sup\|𝒯(f,g)\|`$, and $`\|𝒯(f,g)\|^2\le\varepsilon|E|+\mathrm{tail}(\varepsilon N)^2`$ for $`0<\varepsilon<1`$, $`\varepsilon N\ge1`$. Hence $`\mathrm{tail}(N)\to0`$ if and only if $`\eta=\eta_N\to0`$.

The identity (A) explains why one set is enough. For $`A_Sg=T_E(1_S,g)`$, the function $`D_N(z_1-z_2;S-z_2)`$ is the kernel of the positive operator $`A_S^*QA_S`$, and $`\eta|S|^{1/2}`$ bounds the $`L^2`$ norm of each of its rows. The better exponent is a by-product and has no importance.

## 5. Attempts to break the theorem

All of this is a test or an illustration, not a proof. Nothing contradicted the text.

**Identities in exact arithmetic.** (2.1), the identity of Section 2.2, both forms of (2.4), the formula for $`J`$, (2.9) for every tested $`z'`$, and (A) above were tested in the model $`ℤ`$ with Gaussian integers, on 800 random instances. All hold. Four deliberately wrong variants (sign of $`z'`$, $`y+z`$ for $`y-z`$, $`K`$ not even, $`h`$ without reflection) are detected.

**The proof run as an algorithm.** Steps 1–4 were carried out with the constants of the text on finite cyclic groups, for 557 random instances. Every displayed inequality holds.

**All sets $`S`$.** On $`ℤ/n`$ I computed $`\eta`$ over all $`2^n-1`$ sets $`S`$ ($`n=11,12,13,16,18`$) and $`L=\sup\|𝒯(f,g)\|`$ by alternating maximisation. The maps were random, affine, quadratic, squares mod $`p`$, with few values, and mixtures.
* The theory requires $`\eta\le|E|^{1/2}L`$. The largest quotient found is 0.82.
* The largest value of $`L/\eta^{1/3}`$ is 1.68. A hill climb over $`(E,\beta)`$ with $`n\le14`$, made to increase this quotient, reached 1.55.
* The case $`\eta=0<L`$ never occurred.

**Two maps from the same squares mod $`p`$.** $`\alpha_-`$ is the map of v1, Theorem B, without (K). $`\alpha_+`$ is the map of 1K, Corollary 4, with (K). I took one finite stage with two levels, $`p_1=p_2=p`$, $`E=[0,1)`$, $`N=0.9\,q_2`$, $`\delta=2/q_2`$. All values are lower bounds found by a search.

| $`p`$ | tail, $`\alpha_-`$ | $`\gamma`$, $`\alpha_-`$ | tail, $`\alpha_+`$ | $`\gamma`$, $`\alpha_+`$ |
|---|---|---|---|---|
| 5 | 0.595 | 0.263 | 0.571 | 0.295 |
| 11 | 0.631 | 0.142 | 0.407 | 0.091 |
| 17 | 0.604 | 0.191 | 0.339 | 0.080 |
| 23 | 0.657 | 0.106 | 0.270 | 0.065 |

For $`\alpha_+`$ both columns fall. For $`\alpha_-`$ the tail does not fall. The $`\gamma`$ values for $`\alpha_-`$ go up and down, and as lower bounds from a coarse search they do not show a trend. The sets $`S_k`$ of Example 3 give a cleaner picture in the limit $`r_2\to\infty`$. For $`\alpha_-`$ their quotient in (1.4) is 0.181, 0.091, 0.126, 0.101, 0.090 for $`p=5,11,23,47,71`$, and the limit computed by hand is $`108^{-1/2}=0.096`$. For $`\alpha_+`$ it is 0.150, 0.040, 0.009, 0.002, 0.001.

**Examples 2 and 3 in numbers.** The formula of Example 2 was compared with exact rational values for three affine maps; the error falls like $`1/k`$. In Example 3, with $`K=kp`$ and $`r=4^kp^2q`$, the smallest $`m_{S}(z,0)`$ was 0.349 (text: at least $`0.344-o(1)`$). The largest mean over $`s`$ was 0.263 for $`p=257`$ and 0.285 for $`p=1031`$ (text: at most $`0.25+o(1)`$). The second excess is the known bias of squares for $`p\equiv3`$ mod 4: the share of $`j`$ with $`j^2\bmod p<p/2`$ is 0.534, and $`0.534^2=0.285`$. It tends to 0 as $`p\to\infty`$.

**Consistency with the condition (X).** This test is not in the text. If $`e^{c\alpha(y)}=Ae^{cy}+B`$ on $`E`$, $`cAB\ne0`$, $`|E|>0`$, then (K)$`_E`$ is known to fail, so by Theorem A (G)$`_E`$ must fail as well. This can be seen directly. Let $`S_\mu=\{t\in[-R,R]:\{\mu e^{ct}\}<\frac12\}`$. Since $`e^{c\beta(y)}=A+Be^{-cy}`$, the phases of $`\beta(y)+z`$ and $`\beta(y-z+s)`$ differ by
```math
\mu A(e^{cz}-1)+\mu Be^{c(z-y)}(1-e^{-cs}).
```
For $`s=0`$ this does not depend on $`y`$, so $`m_{S_\mu}(z,0)=|E\cap(E+z)|\bigl(\tfrac12-|\mu A(e^{cz}-1)|_{𝕋}\bigr)+o(1)`$. For $`s=\sigma/\mu`$ with a large fixed $`\sigma`$ the difference is spread over the circle, and $`m_{S_\mu}(z,s)`$ is close to $`\frac14|E\cap(E+z)|`$. So (G)$`_E`$ fails with $`s\to0`$. For $`\alpha(y)=\log(e^y+1)`$, $`E=[0,1]`$, the numbers agree with the limit formulas up to 0.0003 at $`\mu=3200`$. The author may add this as a further example.

## 6. What I did not check

* The proofs of v1, Theorem A, of S0, Theorem C, and of Wang's (W1) and (W2). I checked only that they are quoted correctly and that Corollary B follows from them. The chain of published results is the subject of the other report, `AUDIT-SLOPE-1-CRITERION-B.md`.
* 1K beyond Lemma 1 (whose proof I checked). I used the construction in 1K, Corollary 4, only for tests.
* The claims "new, as far as I know" and the remarks on the history of this work.
* Bourgain's original text. I know it only through Wang's description.

The quotation from Wang ("gives neither a finite stopping rule nor a general geometric criterion") is exact. I read it in the TeX source of Hexagon 2612.09441, version 2 (30 December 2026), after Theorem 1.2. The description of his Theorem 1.2 in the object is right.

## 7. Files

In `checks/criterion-audit-a/`: `exact_identities.py`, `mutation.py`, `steps_1_to_4.py`, `finite_model.cpp`, `families.py`, `families2.py`, `families3.py` (with `cells.c`, `test_cells.py`, `families3.log`), `combs_limit.py`, `examples_2_3.py`, `exp_relation.py`.
