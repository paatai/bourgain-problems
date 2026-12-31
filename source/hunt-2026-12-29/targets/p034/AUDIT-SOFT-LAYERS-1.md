*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SOFT-LAYERS.md`: Sections 0 to 4. The verdict is VALID WITH MINOR FIXES: no error and no gap in a statement, a proof or a constant of these sections. The findings (wording and references) are carried out in the published version. Section 6 contains second derivations of the norm estimate in the proof of Theorem 4, of Theorem 1 and of Theorem 2, by other methods, written with knowledge of the text. The programs and their outputs are in `checks/soft-layers-1/`. sha256 of the original report: a3dbfa9ca1564a9aa967f547c47f8f9ff1659a380a4e378766cc5526ce3bd815.*

# Audit 1 of `NOTE-SOFT-LAYERS.md`: Sections 0 to 4

**Object.** `NOTE-SOFT-LAYERS.md` (56606 bytes, sha256 `2d00554b1c9277f2ec22047f5584faa92840232d57640cc6a310a4501075f0e2`) and a file of the author with proposed sentences for the problem sheet and for other notes ("the proposal"; it is not published). My part is Sections 0 to 4 (Lemmas 1 to 3, Theorems 1 to 4), line by line. I read the rest once, with its computations, and give no formal verdict on it. I read [L] and [D] completely, and [T], [W], [Q] at the places quoted, in their public versions of 31 December 2026; their theorems are taken as given. I opened no report on this text.

**Result.** I found no error and no gap in any statement, proof or constant of my part. Theorem 1, Theorem 2 and the step "Norm" of Theorem 4 are derived a second time in Section 6 below, by other methods, with the same conclusions. Four places should be corrected (F1 to F4). They concern wording and references; no formula, constant or step of a proof changes. So the part as a whole is **VALID WITH MINOR FIXES**.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 0: (L1) to (L6), quotation and use; translates; signs | VALID (editorial: F3) |
| (1.1), Lemma 1 (a), (b), (c), (d) | VALID |
| Theorem 4, with (2.1) to (2.9) | VALID |
| Remark after Theorem 4 (dependence on $`\Lambda`$) | VALID WITH MINOR FIXES (F4) |
| Lemma 2, Lemma 3 | VALID |
| Theorem 1 and (1.2) | VALID |
| Example after Theorem 1 | VALID WITH MINOR FIXES (F2) |
| Theorem 2 | VALID |
| Theorem 3 | VALID |
| Comments (2), (3) in Section 1 | VALID |
| **Sections 0 to 4 and the Summary as a whole** | **VALID WITH MINOR FIXES** (F1 to F4) |

## 2. Findings

All are minor.

**F1. Summary, "All this follows from a theorem on probability kernels (Theorem 4)".** This is more than is proved. The bounds $`C(\log N)^2`$ and $`C\,q(H)^2`$ for the *numbers of elements* (Corollaries 2 and 4) also use Theorem 2 of [T]. Section 8 says this correctly. Corrected text: "All this follows from a theorem on probability kernels (Theorem 4); for the numbers of elements in Corollaries 2 and 4 we also use Theorem 2 of [T]." The same correction is needed in the proposal, Section 1, at "This follows from a form of the theorem on layered sets".

**F2. Section 1, Example, "With $`\tau=1`$ we get Corollary E1 of [L]".** Corollary E1 is stated in [L] for $`K=K(\Lambda,L)`$, the *smallest* number of Theorem E there. Theorem 1 gives it with $`K_1(\Lambda,2L,1,\frac14)`$, which may be larger. Corrected text: "we get Corollary E1 of [L], up to the value of $`K`$" (as in Comment (2)).

**F3. Section 0, notation and translates (editorial).** For (L5) with translates one also needs that $`\mathrm{ov}(H_x,H_{x'})`$ does not change if the sets are translated. This is true and trivial. [D] says it; here the sentence is missing. Also $`sH'=\{sh:h\in H'\}`$ and $`2A-2A=A+A-A-A`$ (Comment (2)) are not defined. Suggested addition: "The numbers $`\mathrm{ov}(H_x,H_{x'})`$ do not change if the sets are translated."

**F4. Remark at the end of Section 2.** Remark 3 in Section 6 of [L] speaks of $`K(\Lambda,L)`$, not of $`N_1`$. The statement on $`N_1`$ is in the proof of Lemma 4.3 of [L]: $`N_1=(1+|\Phi|)\,3^{2k_0(\delta)}`$ for $`c=\frac1{33}`$. As (7.1) rests on this, the reference should be exact. Corrected text: "By the proof of Lemma 4.3 in [L] one can take $`N_1=(1+|\Phi|)3^{2k_0(\delta)}`$ with the numbers $`\delta,|\Phi|`$ in (L1) for $`c=\frac1{33}`$."

**F5. References and credit (editorial, outside my part).** The public name of [W] is `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md` (also in the proposal). Five other names (two texts of other authors, two reports of the AI agent whom the author had asked, an earlier version of [Q]) are names of files that are not public; the text should say so. The head of the note lists what comes from the reports of this agent without Theorem 2 and the remark on $`J_0`$; Section 8 lists both. The two lists should agree.

## 3. Sections 0 and 1

**Quoted facts.** (L1) to (L5) are Lemmas 0.1, 4.3, 2.1, 2.2 (b), 4.1 of [L], with the same hypotheses; (L3) is slightly weaker than the source, where $`v\in H`$. (L6) for $`|u|\le1`$: $`𝔼e^{\lambda\mathrm{Re}(u\zeta)}=\sum_k(\lambda|u|/2)^{2k}/(k!)^2\le e^{\lambda^2/4}`$; with $`\lambda=\sqrt2s/n`$ each of the four directions $`1,i,-1,-i`$ contributes $`e^{-s^2/(2n)}`$.

**Translates.** $`S_x=v_xS_x^\circ`$ gives $`|S_x|=|S_x^\circ|`$, which is all that (L4) needs. Also $`\psi(S_x)^{(\sigma)}=(\sigma v_x)\,\psi(S^\circ_x)^{(\sigma)}`$, so in (L5) $`\chi`$ becomes $`\chi+\sum\sigma_xv_x`$. The remark is correct.

**Signs.** From $`\hat J(h)=\int\bar h\,dJ`$ we get $`\int h(g-y)\,dJ(y)=\hat J(h)h(g)`$ without a conjugate, $`\int h\,dJ=\overline{\hat J(h)}`$ (the bar in (1.1)), and $`\int\bar b\,x\,dJ=\hat J(b-x)`$ in (3.2). I also tested these with measures $`J`$ that are not symmetric.

**Lemma 1.** The exponents $`-1,0,1`$ are different modulo 4, so the $`w^{-n}`$ are different characters of $`\mu_4^X`$. (a) $`D_J(X)=0`$ means $`\varphi_X=1`$, i.e. all coefficients with $`n\ne0`$ vanish. (b) Jensen's inequality for the probability $`\varphi_X\mathrm u`$ gives $`D_J(X)\le\log\sum\mathrm u\varphi_X^2`$; then Parseval, since $`\varphi_X`$ is real. (c) $`\varphi_{X_0}`$ is a marginal of $`\varphi_X`$, and $`t\log t`$ is convex. (d) If $`X`$ is quasi-independent, $`\int P(g,w)\,dg=1`$ for every $`w`$, so $`\varphi_X\le\|J\|_\infty`$.

**(1.2) and Theorem 2.** $`X_0`$ is the set of the rich elements of $`X`$. If $`|X_0|>256\tau^{-2}D_J(X)`$, then $`D_J(X_0)\le D_J(X)<\frac{\tau^2}{256}|X_0|`$, and the first statement applies to $`X_0`$. In Theorem 2 $`X_0=X`$, and $`\max(256\tau^{-2}D_J(X),\log\|J\|_\infty)\le256\tau^{-2}\log\|J\|_\infty`$ by Lemma 1 (d). For $`J=dg`$ the bound is $`0`$. This is consistent, because $`K\ge16`$ and $`\mathrm{cl}_\tau(dg)=\{0\}`$.

**Comment (2).** $`\log(D|A|)\le(1+\frac{\log D}{\log2})\log|A|`$ for $`|A|\ge2`$, and $`\hat J=0`$ outside $`2A-2A`$, so $`D_J(X)=0`$. Correct.

## 4. Theorem 4

**Constants.** They are chosen in the order $`N_1(\Lambda)`$; $`C_0,c_*(L,\tau,\beta)`$; $`\delta,\Phi(\Lambda,c_*)`$; $`m,\theta,d_0(\delta)`$; $`\theta_1,M(\theta,N_1)`$; $`d`$; $`d_1`$; $`K_1`$. No constant is used before it is chosen. None depends on $`X`$, $`|X|`$, $`J`$, the $`z_x`$, the $`A_x`$ or the kernel.

**Step 0.** By (2.2) $`\sum_x|a(b,x)|^2\le1`$, so $`b`$ lies in at most $`\beta^{-2}`$ sets $`A_x`$ and $`|\bigcup_{X_1}A_x|\ge\beta^2K_1|X_1|\ge(K_0+|\Phi|)|X_1|`$. This is Hall's condition for $`K_0+|\Phi|`$ copies of each $`x`$. An element $`0\in\Lambda`$ is harmless: $`a(0,x)=\int w_x\,dw=0`$, so $`0\notin A_x`$.

**Steps 1 and 2.** After the removal of $`\Phi`$ at least $`K_0(m,d_1)`$ elements remain. For partners: $`\theta_1d_1\le\theta d\le|Q_i|`$ and $`N_1\le|Q_i|/2`$ give the proportion $`\ge(\theta_1/2)^{N_1}`$. The $`sv'_i`$ are distinct because the $`A^1_{x_i}`$ are disjoint (this replaces the independence modulo $`\Gamma_1`$ in [L]). (L2) with $`A_2=sQ`$, $`|sQ|=N_1`$, gives $`|I|<N_1`$ and $`l<M`$.

**Step 3, overlaps.** For fixed $`A''_{x'}`$ one has at most $`2d_1^2`$ pairs $`(v,s)`$, each with probability at most $`\binom dj(d/d_1)^j\le(e/8)^j\le e^{-\theta d}`$. The expected number of bad pairs is at most $`\frac12M|X|\cdot2d_1^2e^{-\theta d}\le\frac1{16}|X|`$, and Markov's inequality gives at most $`\frac14|X|`$ with probability $`\ge\frac34`$.

**Step 3, "Norm".** $`S^u_x=z_x\cdot(\tilde S_x*J)`$ is correct with $`\hat J`$, not its conjugate. Hölder's inequality needs $`r\ge1`$, which holds since $`L,|X|\ge1`$. The change from $`J`$ to $`dg`$ costs $`\|J\|_\infty^{1/r}\le e`$; the shift and the reflection $`y\mapsto g-y`$ preserve $`dg`$. The supremum over $`g`$ is harmless: (2.4) bounds all $`g`$ at once by the single random number $`e\|\Sigma\|_{L^r(G)}`$. For fixed $`y`$ and fixed sets the $`\tilde S_x(y)`$ are independent, because the $`A''_x`$ are disjoint. Constants: $`1+\int_0^\infty2se^{-s^2/4}ds=5`$; $`z^{r/2}e^{-z/4}`$ is largest at $`z=2r`$; $`5^{|X|}\le5^r`$ since $`L\ge1`$; $`e\cdot4\cdot5\,(2/e)^{1/2}=20\sqrt{2e}=46.63<50`$. The bound $`\frac34`$ holds for every choice of the sets, so both events together have probability $`\ge\frac34+\frac34-1=\frac12`$.

**Steps 4 and 5.** Let $`F(w)=\hat T_w(\chi)`$ and $`\kappa_w=\int T_{wW}*T_W^-\,dW`$, where $`T^-`$ is the image under $`g\mapsto-g`$. This is a probability measure, and Parseval's formula for $`F(w\,\cdot)`$ and $`F`$ gives $`\hat\kappa_w(\chi)=\sum_n|a(\chi,n)|^2w^{-n}`$ for *every* $`w`$. As $`\nu^t=\iint\delta_y*\kappa_w\,N^t(y,w)\,dw\,dy`$, (2.8) follows, and $`\nu^t`$ is a probability measure. $`(w,W)\mapsto F(wW)`$ is Borel, since $`F`$ is Borel and multiplication is continuous. For $`\chi\ne0`$ the term $`n=0`$ vanishes because $`\hat N^t(\chi,0)=\int\bar\chi\,dy=0`$; the others are at most $`2^{-|n|}\delta|a(\chi,n)|^2`$, and $`\sum_n|a(\chi,n)|^2\le1`$. The squares are essential: with one kernel instead of two, $`\sum_n2^{-|n|}|a(\chi,n)|`$ has no bound independent of $`|X|`$.

**Step 6.** $`\int b\,d\nu^t=\hat\nu^t(-b)`$; only $`n=-𝟏_x`$ survives the mean over $`t`$; $`a(-b,-𝟏_x)=\overline{a(b,x)}`$; $`u_b|a(b,x)|^2=\beta^2`$. The mean of $`\int p^td\nu^t`$ is $`\frac{\beta^2\sqrt d}4\sum_{X'}\int\min(|S_x|,|S_x|^2)\ge\frac{\beta^2}{16}\sqrt d|X'|`$, against $`c_*\cdot\frac43C_0\sqrt d|X'|=\frac{\beta^2}{24}\sqrt d|X'|`$. The contradiction is correct.

The statement that only the constants and the paragraph "Norm" differ from [D], Section 3, is true; I compared the two texts mechanically.

## 5. Theorems 1 and 3

**Lemma 2.** $`k''=\frac43h'+(\frac43+\frac23t)h''-2=\frac43(\log t+\frac1t-1)\ge0`$, $`k(0)=\frac13`$. The first factor in the Cauchy–Schwarz inequality is $`\frac43+\frac23=2`$. **Lemma 3.** Given the past, $`w_i`$ has the law $`p_i`$ and $`W_i`$ the law $`q_i`$, so both marginals are right; the chain rule for a product $`q`$ gives $`\sum𝔼D(p_i\|q_i)=D(p\|q)`$.

**Theorem 1.** (3.1): $`(\frac{|X|}2\cdot\frac{\tau^2|X|}{256})^{1/2}=\frac{\tau|X|}{16\sqrt2}`$. $`T_W`$ is well defined: $`\varphi(w)=0`$ forces $`P(\cdot,w)J=0`$ and $`\gamma(w,\cdot)=0`$. (3.2): $`\sum\mathrm u(w)w_xw^{-n}\ne0`$ only for $`n=𝟏_x`$, since the exponents $`1-n_x\in\{0,1,2\}`$ and $`-n_{x'}`$ vanish modulo 4 only then. (3.3) holds because $`|W_x-w_x|\le2`$ and $`|\int\bar bP(\cdot,w)dJ|\le\varphi(w)`$. The mean over an arc is $`c_0=\frac2\pi\cdot2\sin\frac\pi4=\frac{2\sqrt2}\pi`$. Good letters: at least half of $`X`$, with $`|\tilde a(b,x)|\ge\frac{\sqrt2-1/2}\pi\tau=0.2910\,\tau>\frac\tau4`$. The marginal kernel keeps the influences by Fubini's theorem. Theorem 4 with $`2L`$ gives $`\log\|J\|_\infty>2L|X_1|\ge L|X|`$. Consistency: if $`0\in\Lambda\cap(x+\mathrm{cl}_\tau(J))`$, then $`I=0`$ for $`b=0`$, and (3.3) gives $`\epsilon_x\ge\frac\tau4`$; so $`x`$ is not a good letter, as it must be.

**Theorem 3.** A largest $`X`$ exists because the sizes are bounded by Theorem 1 and $`X=\emptyset`$ is admissible. The density of $`J'`$ is at most $`\sum_{\varphi(w)>0}\mathrm u(w)\,2^{|X|}\|J\|_\infty\le2^{|X|}\|J\|_\infty`$. For $`\chi\in R\setminus X`$, maximality gives $`D_J(X^+)-D_J(X)>\eta`$. The increment is at most $`\sum\mathrm u\varphi\,\frac12|m_w|^2=\frac12\hat J'(\chi)`$, since $`(1+s)\log(1+s)\le s+s^2`$ and $`\frac14\sum_\zeta(\mathrm{Re}\,\bar\zeta m)^2=\frac12|m|^2`$. For $`\chi\in X`$ one gets $`\frac14\ge\frac{\tau^2}{128}`$. All correct.

## 6. Second derivations

**A. The step "Norm" by entropy duality.** Fix the sets. For $`\lambda>0`$ and every $`g`$, the inequality $`\int f\,dJ\le D(J\|dg)+\log\int e^f\,dg`$ with $`f(y)=\lambda\Sigma(g-y)`$ gives
```math
\lambda\sum_x|S^u_x(g)|\le D(J\|dg)+\log\int_Ge^{\lambda\Sigma(y)}dy .
```
As $`\lambda|\tilde S_x|\le\frac{\lambda^2}{\tau^2}+\frac{\tau^2}4|\tilde S_x|^2`$, we have $`𝔼e^{\lambda\Sigma(y)}\le(5e^{\lambda^2/\tau^2})^{|X|}`$. By Fubini's theorem and Markov's inequality the last integral is at most $`4(5e^{\lambda^2/\tau^2})^{|X|}`$ with probability $`\ge\frac34`$. With $`D(J\|dg)\le\log\|J\|_\infty\le L|X|`$ and $`\lambda=\tau\sqrt L`$, for all $`g`$ together,
```math
\sum_x|S_x^u(g)|\le\frac{|X|}{\tau\sqrt L}(L+\log20+L)\le\frac{5\sqrt L}\tau|X| .
```
This confirms (2.3). (It uses only $`D(J\|dg)\le L|X|`$, so Theorem 4 holds with the relative entropy $`D(J\|dg)`$ in place of $`\log\|J\|_\infty`$. This is a remark, not a request.)

**B. Theorem 1 without coupling and without roots of unity.** Let $`X=\{x_1,\dots,x_n\}`$ and $`\rho=\tau/16`$. For $`W\in𝕋^n`$ (uniformly distributed, $`𝔼`$ is the mean over $`W`$) put $`J_0=J`$ and
```math
m_i=\int x_i\,dJ_{i-1},\qquad A_i=1+\rho\,\mathrm{Re}\bigl(\overline{W_i}(x_i-m_i)\bigr)>0,\qquad J_i=A_iJ_{i-1},\qquad T_W=J_n .
```
$`m_i`$ depends only on $`W_1,\dots,W_{i-1}`$, and $`\int A_i\,dJ_{i-1}=1`$. So $`(T_W)`$ is a probability kernel, and the mean of $`T_W`$ over $`W_{i+1},\dots,W_n`$ is $`J_i`$. As $`\int_{𝕋}W\,\mathrm{Re}(\overline Wz)\,dW=\frac z2`$, the influences are
```math
a(b,x_i)=\tfrac\rho2\bigl(\hat J(b-x_i)-𝔼\,m_i\hat J_{i-1}(b)\bigr),\qquad|a(b,x_i)|\ge\tfrac\rho2\bigl(|\hat J(b-x_i)|-𝔼|m_i|\bigr).\qquad(B1)
```
*Claim:* $`\frac18\sum_i𝔼|m_i|^2\le D_J(X)+\frac12n\rho^2`$.

*Upper bound.* The mean of $`\int\log A_i\,dT_W`$ is the mean of $`\int A_i\log A_i\,dJ_{i-1}`$, and $`A\log A\le(A-1)+(A-1)^2`$. So $`𝔼D(T_W\|J)\le\sum_i𝔼\int(A_i-1)^2dJ_{i-1}=\sum_i\frac{\rho^2}2𝔼\int|x_i-m_i|^2dJ_{i-1}\le\frac12n\rho^2`$. Let $`Q_W`$ be the image of $`T_W`$ under the channel $`g\mapsto P(g,\cdot)\mathrm u`$. The image of $`J`$ is $`\varphi_X\mathrm u`$, which is also the mean of the $`Q_W`$. By data processing $`𝔼D(Q_W\|\mathrm u)=D_J(X)+𝔼D(Q_W\|\varphi_X\mathrm u)\le D_J(X)+\frac12n\rho^2`$.

*Lower bound.* $`R_W(w)=\prod_i(1+\frac12\mathrm{Re}(\overline{m_i}w_i))>0`$ has mean $`1`$ with respect to $`\mathrm u`$; so $`D(Q_W\|\mathrm u)\ge\sum_wQ_W(w)\log R_W(w)`$. Given $`g`$, $`w_i`$ has the mean $`\frac12x_i(g)`$ and $`𝔼w_i^2=0`$, so $`(\mathrm{Re}(\overline{m_i}w_i))^2`$ has the mean $`\frac12|m_i|^2`$. With $`\log(1+s)\ge s-s^2`$ for $`|s|\le\frac12`$ the mean of the right side is at least $`\sum_i(\frac14-\frac18)𝔼|m_i|^2`$. This proves the claim.

If $`D_J(X)\le\frac{\tau^2}{256}n`$, then $`\sum_i𝔼|m_i|^2\le\frac{3\tau^2}{64}n`$. So $`𝔼|m_i|^2\le\frac{3\tau^2}{32}`$, hence $`𝔼|m_i|<\frac\tau3`$, for at least half of the letters. For them $`|a(b,x_i)|\ge\frac\tau{32}\cdot\frac{2\tau}3=\frac{\tau^2}{48}`$ on $`x_i+\mathrm{cl}_\tau(J)`$. Theorem 4 with $`(2L,\tau,\frac{\tau^2}{48})`$ and the marginal kernel on these letters gives $`\log\|J\|_\infty>L|X|`$. This is Theorem 1 with the same constant $`256`$ and another $`K`$. $`\square`$

**C. Theorem 2 without $`D_J`$.** Take the kernel of B with $`\rho=\frac18`$, and let $`X`$ be quasi-independent. For fixed $`W`$ let $`R_i=1+\frac18\mathrm{Re}(\overline{W_i}x_i)+\frac14\mathrm{Re}(\overline{m_i}x_i)>0`$. Then $`\int\prod R_i\,dg=1`$, so $`D(T_W\|\prod R_i\,dg)\ge0`$, that is $`\sum_i\int\log\frac{R_i}{A_i}dT_W\le\log\|J\|_\infty`$. Put $`\Delta_i=R_i-A_i=\frac18\mathrm{Re}(\overline{W_i}m_i)+\frac14\mathrm{Re}(\overline{m_i}x_i)`$. Then $`|\Delta_i|\le\frac38`$ and $`A_i\ge\frac34`$, so $`A_i\log(1+\Delta_i/A_i)\ge\Delta_i-\frac43\Delta_i^2`$. Integrated against $`J_{i-1}`$ this has a mean of at least $`(\frac14-\frac43\cdot\frac9{128})𝔼|m_i|^2=\frac5{32}𝔼|m_i|^2`$. So $`\sum_i𝔼|m_i|^2\le\frac{32}5\log\|J\|_\infty`$. If $`|X|>52\tau^{-2}\log\|J\|_\infty`$, more than half of the letters have $`𝔼|m_i|\le\frac\tau2`$ and influences $`\ge\frac\tau{32}`$ on $`x_i+\mathrm{cl}_\tau(J)`$. Theorem 4 with $`(2,\tau,\frac\tau{32})`$ then gives $`\log\|J\|_\infty>|X|`$, a contradiction. This is Theorem 2 with another $`K`$ (and with $`52`$ for $`256`$). $`\square`$

## 7. Attempts to break the statements

* **Sidon sets** (for example Hadamard sequences and independent sets; in groups of bounded exponent, by `NOTE-BOUNDED-EXPONENT.md`, all sets with (S)). Let $`\Lambda`$ have the Sidon constant $`S`$. Step 0 and (2.3) with $`u_b=1`$ and disjoint sets of $`k`$ elements give $`k|X|\le S\|\sum\varepsilon_bb\|_\infty\le SC_0\sqrt k|X|`$. So Theorem 4 holds directly with $`K_1=\lceil\beta^{-2}\rceil k`$ for any $`k>S^2C_0^2`$. No Sidon set can violate Theorems 1, 2 or 4.
* **$`K`$ must grow with $`L`$.** Let $`\Lambda\subset𝔽_2^{(ℕ)}`$ be an infinite independent set. Take $`n`$ letters $`x\in\Lambda`$ and for each of them $`k-1`$ further elements of $`\Lambda`$, and let $`V`$ be generated by the $`n(k-1)`$ differences. The letters are independent modulo $`V`$, each coset $`x+V`$ contains exactly $`k`$ elements of $`\Lambda`$, and $`\log|V|=n(k-1)\log2`$. So the number $`K`$ in Theorem 1 cannot be smaller than $`1+L/\log2`$. This does not contradict the theorem.
* **Lacunary sequence plus blocks**, $`y_j+H_j`$ with $`|H_j|\to\infty`$, $`H_j\subset[0,N_j]`$, $`\log N_j=o(j)`$, $`J`$ of Fejér type. Theorem 1 excludes (S). This agrees with Corollary 3 of [D].
* **$`X`$ inside $`\mathrm{cl}_\tau(J)`$.** The argument in B with constants $`m_i=\int x_i\,dJ`$ gives $`D_J(X)\ge\frac18\sum_{x\in X}|\hat J(x)|^2`$ for every $`X`$. So $`D_J(X)\ge\frac{\tau^2}8|X|`$, and the hypothesis of Theorem 1 fails, as it must.
* **Trivial kernels.** If $`T_w`$ does not depend on $`w`$, all influences are $`0`$. If $`G=𝕋^X`$ and $`T_w=\delta_w`$, then $`a(b,x)=1`$ for $`b=x`$ and $`0`$ otherwise, one element per letter. If $`G=𝕋^X\times G'`$ and $`T_w=\delta_{(w,g_0)}`$, then $`|a(b,x)|=1`$ on the coset $`x+\Gamma'`$ and $`0`$ elsewhere, and one gets the layered sets of Theorem E of [L].
* **Numerics** (double precision, all sums finite and complete; scripts and outputs in `checks/soft-layers-1/`). There was no violation beyond rounding errors in the following tests.
  * 660 random triples $`(G,J,X)`$; $`J`$ random, a Riesz product or of Fejér type, in general not symmetric; 392 of the sets $`X`$ have relations, many contain letters of $`J`$; exponent 2 included: Lemma 1 (b), (d), (3.3), $`\hat J'\ge|\hat J|^2`$. For 400 of them also (1.1), Lemma 1 (c), Lemma 3, (3.2) and the other inequalities of Theorem 3.
  * Six random kernels: (2.4), (2.8) with $`\nu^t`$ computed as the law of $`y+s-s'`$, and the mean in Step 6.
  * Theorem 3 with the true largest $`X`$, by brute force: 120 cases.
  * Steps 1 to 4 of Theorem 1 under the real hypothesis $`D_J(X)\le\frac{\tau^2}{256}|X|`$: 1298 cases (102 with $`D_J(X)>0`$). The smallest $`|\tilde a(b,x)|/\tau`$ for good letters was $`0.387`$; claimed is $`0.291`$.
  * Section 6: the inequality in A, 300 cases; (B1), 600 cases; the claim in B, 860 cases; the bound in C, 292 quasi-independent cases.

## 8. The rest of the text, and limits

I checked the computations in Sections 5 to 7 once and found no error: Proposition 1; Lemma 4 ($`40\log\frac98=4.711>1+\log40=4.689`$, $`\log(40e)\le5`$); Theorem 5; Corollaries 1 to 4; (7.1); (II\*) implies (II); Lemma 5; Proposition 2 ($`48e/256=0.51<1`$, $`25600\sqrt2<40000`$); and the paragraph on $`J_0`$. This is no substitute for the second audit.

I did not re-prove the quoted theorems of [L] and [T], and I did not check the literature or priority. The text does not claim (II) or an answer to the question of Pigno and Saeki, and I found no sentence in it that suggests one.
