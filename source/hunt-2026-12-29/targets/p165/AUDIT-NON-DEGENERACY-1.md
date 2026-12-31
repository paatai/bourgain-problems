*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 2 of `NOTE-NON-DEGENERACY-ODD-POWERS.md` (Sections 1 and 2). The auditor found one gap, in the argument of Remark 2.1a (i), and closed it completely; the statement that is used later is true. The author had found the same repair, and it is made in the published version. The other findings are small; they are corrected, too. The auditor also read Sections 1 and 2 once more with all corrections inserted. C1, C2, ... in this report (not to be confused with [C]) are the numbers of a list of corrections of the author to version 2, which is not published; its corrections are made in the published version. The programs are in `checks/non-degeneracy-1`. For the display on GitHub many simple formulas are written as plain text here. sha256 of the original report: bd0ad7d6d95a2e26545c9d1b16d2181b606e4e23d79af29c7522b88a816675ff.*

# First audit of [N]: Sections 1 and 2

31 December 2026. Generated using Grok Bot using Grok Build; not checked by a human.

**Object.** [N] = `NOTE-NON-DEGENERACY-ODD-POWERS.md`, version 2, 135795 bytes, sha256 `91aec7c3cca2b3aba980ef0b463a469179927d17dfe35ed26df5c7821e58a15a`. My first pass was made on version 1 (sha256 `5055f582...`). I then read all differences between the two versions in my part. Every verdict below is for **version 2 (v2)**. [C] = `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md` (sha256 `df7455f0...`), taken for granted here (it has its own audits).

**Corrections of the author.** They are not part of v2, and the list was still growing while I worked: first 13, then 74, then 109 corrections. I first opened it after F1 to F10 had been written down. F11 to F13 I found a little later; the 13 corrections which I had seen by then do not contain them. What I say about corrections refers to the last of these states (109 corrections, 89423 bytes, sha256 `a3356ba19e0dcb420e1db9ad34352cc0ea8790c255d25143da346d891ebffc18`). C1, C2, ... are the author's numbers. C1 to C3, C5 to C17, C61 to C63, C76 to C79 and C108 are in my part. The text of Sections 1 and 2 with these corrections inserted, as I checked it, has the sha256 `dba652bf61830ccebda5693de1eb3795b8a340ddb24edaf42cb0bb9e6050d491`. [Added for the publication: the published text of these two sections is the same, except for the way in which formulas are displayed.]

---

## 1. Verdict

**Part 1 as a whole (Sections 1 and 2 of v2): VALID WITH MINOR FIXES.** One fix is compulsory: the argument in Remark 2.1a (i) is wrong as it stands in v2, and this item alone is a GAP. I do not call the whole part a gap, because the conclusion that is used later is true, the repair is short and complete, and no statement that is used later changes.

| item (v2) | verdict | findings |
|---|---|---|
| Lemma 1.1 (a), (b), (c) | VALID WITH MINOR FIXES | F3 |
| Lemma 1.2, (T1) to (T4) | VALID WITH MINOR FIXES | F2, F4; the addition to (T2) in Section 2 |
| (1.1) | VALID WITH MINOR FIXES | F4 (range of $`s`$); the lowest frequencies (C61) |
| Lemma 1.3, (T5) | VALID WITH MINOR FIXES | F12, C10 (formal) |
| (2.1), (2.2), (2.3) | VALID WITH MINOR FIXES | F7 |
| Lemma 2.1 and (2.4) | VALID WITH MINOR FIXES | F4, F11 |
| Remark 2.1a (i) | **GAP** in v2; closed completely by the repair in Section 2 | F1 |
| Remark 2.1a (ii) | VALID | |
| Lemma 2.2, (2.5) | VALID WITH MINOR FIXES | F8 |
| slaved modes, (2.6) | VALID | |
| (2.7), (2.8), Lemma 2.3 | VALID | |
| Lemma 2.4 (h1), (h2) | VALID | (h1') was removed in v2; it was correct and unused |
| Lemma 2.4 (h3) | VALID WITH MINOR FIXES | F13 (formal) |
| (2.9), (2.10) | VALID | |
| Lemma 2.5 | VALID | |
| Lemma 2.6, (2.11) | VALID WITH MINOR FIXES | F9, F10 |

**With the author's corrections inserted** (last state), all my findings F1 to F13 are settled, Remark 2.1a (i) is VALID, and I know of no open point in Sections 1 and 2. I checked every correction in these two sections line by line (Section 6).

I derived every statement of the table myself. What I only read is listed in Section 9.

---

## 2. The main finding: F1, Remark 2.1a (i)

**Place.** v2, Section 2.2, Remark 2.1a (i). The author names this remark first in his list of places which need special care, rightly: without it Lemma 6.2 loses a fixed power of $`M`$.

**What is wrong.** The text says: "By the equation $`\partial_t^nR`$ is $`(M^{-2c''}\Omega)^n`$ times a sum of at most $`C_n`$ functions of the class $`𝔊^*`$ (with more factors), so the part of $`\rho`$ with time frequencies $`\ge c\Omega`$ is $`\le M^{-B}`$." This is right for $`n=1`$ and false for $`n\ge2`$. We have $`\partial_tu_y=i(\partial_x^2-V_0)u_y-iP_y𝒩(u)`$. The first term costs $`y^2\le M^{-2c''}\Omega`$. But $`P_y𝒩(u)`$ is a sum of products of waves of **all** frequencies up to $`\theta`$ whose sum lies near $`y`$, for example $`P_y[u_\lambda u_{\lambda'}\bar u_{\rm low}]`$ with $`\lambda'\approx-\lambda`$. Its time derivative contains $`\lambda^2`$, not $`y^2`$.

The conclusion "$`\le M^{-B}`$" is false too, for two reasons.
* *At the end points.* Outside of $`[0,T]`$ the waves are continued by free waves. So $`\partial_t\rho`$ jumps at $`t=0`$ and $`t=T`$ by the terms with $`P_{y_i}𝒩(u)`$. The high-frequency part of a function whose derivative jumps by $`J`$ is $`\approx|J|\,\Omega^{-1}`$ near the jump.
* *Inside.* For the example with $`\lambda\approx\Omega^{1/2}`$ a count of the variance gives the size $`\lambda^{-3/2}y^{1/2}`$ of the source and $`\Omega^{-1}\Omega^{-3/4}y^{1/2}`$ of its contribution to $`u_y`$: a fixed power.

A simulation (Section 8) shows both power laws. For free waves with the same data the quantity is smaller by a factor of about $`10^4`$ or more.

A second, smaller omission: the sup bound $`𝖻`$ of $`\rho`$ is needed for the continued function as well. There $`\rho`$ is a product of functions $`S(s)𝔪_i(D)u`$, and (T2) of v2 does not cover these.

**Repair (complete).**
*Addition to (T2):* the same bounds hold if every factor $`𝔪_i(D)u`$ of $`G`$ is replaced by $`S(s)𝔪_i(D)u`$ with one common $`s`$. Proof: the proof of Lemma 1.1 (b) uses only the moments of the factors and the norm of $`𝒞^{1/2}𝔪_i^*`$. $`S(s)`$ is unitary, commutes with $`𝒞`$, and does not change the Gaussian variance in (1.5) of [C].

*Claim.* Let $`j_0\le1`$, $`\rho=P_{j_0}\prod_iu_{y_i}^{(\sigma_i)}`$ with at most $`p`$ factors, $`y_i\le M^{-c''}\Omega^{1/2}`$, $`M^{3c''}\le\Omega\le M^{C}`$, and let $`𝖻`$ be the bound of (T2) for $`P_{j_0}`$ of products of the class. Then $`\|\chi(|D_t|>c\Omega)\rho\|_\infty\le C\,\Omega^{-1}𝖻`$.

*Proof.* For all $`t\inℝ`$, $`D_tu_y=-(D^2+V_0)u_y-1_{[0,T]}P_y𝒩(u)`$. Hence
```math
D_t\rho=\sum_i\mp y_i^2\,\rho_i+1_{[0,T]}\,\rho_{𝒩}.
```
Here $`\rho_i`$ is $`\rho`$ with the symbol of the $`i`$-th factor multiplied by $`y_i^{-2}(k^2+V_0)`$, a multiplier of the same class up to a constant. $`\rho_{𝒩}`$ is the sum of the products in which one factor $`u_{y_i}`$ is replaced by $`P_{y_i}𝒩(u)`$; these have at most $`2p-1`$ factors. All of them are $`P_{j_0}`$ of a function of the class, so all have the sup bound $`C𝖻`$. (If $`𝖻`$ comes from the last part of (T2), with two factors $`\ge g`$, note that $`P_y𝒩(u)`$, $`y\ge g`$, contains a factor with frequency $`\ge cg`$.) The multiplier $`D_t^{-1}\chi(|D_t|>c\Omega)`$ has a kernel with $`L^1`$ norm $`\le C\Omega^{-1}`$. Apply this again and again to the terms $`y_i^2\rho_i`$, **but only once to** $`\rho_{𝒩}`$. Each step on the first kind gives a factor $`CM^{-2c''}`$. After $`n=n(c'')`$ steps the sum is
```math
\le C_n\Omega^{-1}𝖻\sum_{l< n}M^{-2c''l}+C_nM^{-2c''n}𝖻\le C\,\Omega^{-1}𝖻.\qquad\square
```

*Consequence.* Write $`\rho=\rho_{\rm low}+\rho_{\rm high}`$. $`\rho_{\rm low}`$ has time frequencies $`\le c\Omega`$ and the sup bound $`C𝖻`$, so in Lemma 2.1 it counts as one factor: gain $`\Omega^{-1/2}𝖻`$, for free waves $`\Omega^{-1}𝖻`$. $`\rho_{\rm high}`$ is estimated trivially by $`C\Omega^{-1}𝖻`$. So the integral is $`\lesssim_+\Omega^{-1/2}𝖻`$ (for free waves $`\Omega^{-1}𝖻`$) times the other factors. This is exactly what the remark claims in the end.

**Second derivation, by a different route.** Fix $`t`$ and compare $`\rho(t+s)`$ with $`\rho^t(s)=P_{j_0}\prod_i(S(s)u_{y_i}(t))^{(\sigma_i)}`$ for $`|s|\le s_0=M^{c''}/\Omega`$.
1. $`\rho^t(s)`$ is a power series in $`s`$ whose $`n`$-th coefficient is $`\le(C\max y_i^2)^n\,𝖻`$, by (T2) (for $`t\notin[0,T]`$ with the addition) for finitely many modified symbols, and crudely for large $`n`$. As $`s_0\max y_i^2\le M^{-c''}`$, it is a polynomial of bounded degree up to $`M^{-B}`$. Let $`\varphi_\Omega`$ be the kernel of $`1-\chi(|D_t|>c\Omega)`$. The operator $`\chi(|D_t|>c\Omega)`$ annihilates polynomials, and the tails of $`\varphi_\Omega`$ beyond $`s_0`$ are $`\le M^{-B}`$.
2. Put $`g(r)=P_{j_0}\prod_i(S(s-r)u_{y_i}(t+r))^{(\sigma_i)}`$. Then $`g(0)=\rho^t(s)`$ and $`g(s)=\rho(t+s)`$. The derivative $`g'(r)`$ is zero for $`t+r\notin[0,T]`$. For $`t+r\in[0,T]`$ it is a sum of products at the **one** time $`t+r`$, in which one factor is $`S(s-r)P_{y_i}𝒩(u(t+r))`$ and the others are $`S(s-r)u_{y_l}(t+r)`$. As $`|s-r|y_i^2\le1`$, all $`S(s-r)P_{y_i}`$ are multipliers with bounded $`L^1`$ norm of the kernel, so (T2) gives $`|g'|\le C𝖻`$. Hence $`|\rho(t+s)-\rho^t(s)|\le C|s|𝖻`$.
3. Therefore $`|\chi(|D_t|>c\Omega)\rho(t)|\le C𝖻\int|s||\varphi_\Omega(s)|ds+M^{-B}\le C\Omega^{-1}𝖻+M^{-B}`$.

No iteration is used, and the result is the same.

**Is the weaker bound enough where the remark is used?** Yes. There are two places.
* *6.2 (b), $`H`$ big, one wave of $`u'`$ big and of the same type, first alternative of (6.3).* The edge wave has the amplitude $`(1+j_0)^{1/2}\Lambda_6^{-1}`$. For $`\Lambda_6^{-1}\le j_0\le1`$ we have $`𝖻=j_0^{1/2}`$, $`\Omega\sim j_0\Lambda_6`$, and get $`\Lambda_6^{-1}(\Omega^{-1/2}+\Omega^{-1})j_0^{1/2}\lesssim\Lambda_6^{-3/2}`$. If $`\Omega\le M^{3c''}`$, then $`\Lambda_6^{-1}j_0^{1/2}\le M^{2c''}\Lambda_6^{-3/2}`$ without any gain. If a wave of the coefficient is $`\ge M^{-c''}\Omega^{1/2}`$, then, as $`j_0\le1`$, there are two waves $`\ge cM^{-c''}\Omega^{1/2}`$, and the last part of (T2) gives $`M^{Cc''}\Omega^{-1/2}𝖻`$. For $`j_0\ge1`$ the bound $`j_0^{-1/2}`$ is already the product of the amplitudes, and Lemma 2.1 alone is enough.
* *The pair $`|h|^2-4s'`$ in 6.2 (b) and 6.5 (D)* uses part (ii), which is correct.

It matters that $`\rho_{\rm high}`$ keeps the factor $`𝖻`$. The cheap argument, (1.1) for each factor, gives only $`\Omega^{-1}`$ without $`𝖻`$. Then the edge term would be $`\Lambda_6^{-1}\min(j_0^{1/2},(j_0\Lambda_6)^{-1})`$, which is $`\Lambda_6^{-4/3}`$ at $`j_0=\Lambda_6^{-2/3}`$, and Lemma 6.2 would lose a factor $`\Lambda_6^{1/6}`$ at the frequencies $`\approx\Lambda_6`$. (C107 says that Proposition 6.1 would survive this. I did not check it. With the repair the question does not arise.)

The argument with $`\partial_t^n`$ occurs nowhere else in v2; all other places use one time derivative only.

**How serious.** The written proof fails; the used conclusion is true; the repair needs no new idea and no change elsewhere. The author's corrections 1 to 4 contain the same repair. My version was written down before I opened his. I do not know whether he had seen my notes.

---

## 3. The other findings

None of these changes a statement that is used later. "Formal" means: a hypothesis or a line is missing, and it is obviously true in every use. "C5" etc. is the author's correction which settles the point; these corrections appeared after my notes could be read by others, so they need not be independent of them.

| no. | place | what is wrong, how serious | corrected text |
|---|---|---|---|
| F2 | (T1) | $`P_I`$ has its symbol supported in the interval of double length. For $`I=[\frac\lambda2,2\lambda]`$ this contains $`0`$, and the gain $`\lambda^{-1}`$ of Lemma 1.1 (a) is not available. Formal: only intervals with $`\lvert I\rvert>\lambda/2`$ are concerned, and they can be cut into pieces. **C5.** | "the symbol of $`P_I`$ has transition regions of width $`\min(\lvert I\rvert/2,\lambda/8)`$" |
| F3 | Lemma 1.1 | In the induction the symbols are translated by $`n`$, so a fixed finite family $`𝔐`$ is not preserved. Formal: finiteness is not used there. **C6.** | "Let $`𝔐`$ be the class of all multipliers with $`\lvert𝔪\rvert\le1`$ and kernels of $`L^1`$ norm $`\le C\log\theta`$; it is invariant under translations of the symbol." Finite subsets only in Lemma 1.2. |
| F4 | definition of waves with amplitude, Lemma 2.1 | Waves are controlled for $`t\in[-1,T+1]`$, but the vanishing integral is over $`ℝ`$ and $`\varrho_\Omega`$ has tails. $`\theta`$ can be larger than every power of $`M`$, so the crude bound $`\theta^C`$ does not beat the tails $`\Omega^{-B}`$ if $`\Omega`$ is a small power of $`M`$. Formal. **C7, C8, C12 to C14, C36.** One consequence: with waves on all of $`ℝ`$, the version for free waves must not take $`\sup_t\int\lvert F\rvert\lvert H\rvert dx`$ over all $`t`$, because a free wave spreads (Lemma 2.6 needs $`\lesssim_+M^{1/2}`$). **C76, C77, C79.** | Require (T1), (T3) and the addition to (T2) for $`\lvert s\rvert\le\theta`$ (same proof, polynomial grid), and waves on $`[-\frac12\theta,\frac12\theta]`$. Beyond that the tails are $`\le\theta^{-B}`$. For free waves: "$`\sup_t(1+\lvert t\rvert)^{-1}\int\lvert F\rvert\lvert H\rvert dx`$"; the proof is the same, since $`\int\lvert\varrho_\Omega\rvert(1+\lvert t\rvert)dt\le C`$. |
| F5 | Lemma 2.1 | The shift of the phase by $`V_0`$ was missing in version 1. | **Repaired in v2**, correctly. |
| F6 | Remark 2.1a (i) | "with more factors" exceeded the limit $`8p`$ for large $`n`$. | Disappears with the repair of F1 (**C1**). |
| F7 | after (2.2) | "The same estimates hold with $`X^{1/2-2\epsilon}`$" is false for $`L^\infty_tL^2_x`$, since high modulations are not summable. It is true for $`L^4`$ and (2.2). Small: the false case is not used. In the proof of (2.3) the modulations have to be cut at $`M^{A(B)}`$ instead of $`M^{10}`$ to get $`M^{-B}`$; possible, since $`\epsilon`$ is chosen last. **C11.** | "The $`L^4`$ bound and (2.2) hold with ..." |
| F8 | Lemma 2.2, first case | The bound $`O(\Lambda_6^{-1})`$ for the difference of the means does not follow from Taylor's formula alone, because of the linear term. Small. **C15.** | Not needed: $`C\Lambda_6^{-1/2}\le Ck^{-1/4}`$ is trivial and enough, here and in 6.2 (b). The stronger bound is true up to logarithms: by stationarity only the part of $`\partial_zV(w)`$ with frequencies $`\ge\Lambda_6`$ is correlated with $`h`$, and it is $`\lesssim_+\Lambda_6^{-1/2}`$ by Lemma 1.1 (a). |
| F9 | Lemma 2.6, last claim | The commutator $`[\partial_x^2,\chi_R]`$ is not mentioned. The general remark in 2.5 gives only $`M^{-c''}`$ for it. Small. **C17.** | Add: "By (2.11), summed over the intervals $`Q'`$ in $`\mathrm{supp}\,\chi_R`$, the commutator is $`\lesssim_+R^{-1}M\cdot R^{1/2}aM^{-1/4}`$ in $`L^2_{tx}`$." |
| F10 | Lemma 2.6, parenthesis "One single wave ..." | $`j_0\ge y/4`$ does not follow if a second wave is only just below the threshold. Small. **C16** (better than my text: $`c`$ need not be changed). | "Let $`y\ge y'`$ be the two largest. If $`y'\ge y/(16p)`$, both are $`\ge c'(gj_0)^{1/2}`$: the case of two waves. Otherwise $`j_0\ge\frac3{16}y`$, hence $`y\ge\frac3{16}cg`$: case (i) with a smaller constant." |
| F11 | (2.4), "A Fourier multiplier of the partial products does no harm" | For (2.2) and (2.4) with a multiplier on a partial product that contains $`Z`$ this needs a word. It is used in 7.2 (d). Formal. **C62** (the same text as mine). | "$`\lVert𝔪(D)[ZG]F\rVert_{L^2}\le\int\lvert\kappa(y)\rvert\sup\lvert G\rvert\,\lVert Z(\cdot-y)F\rVert_{L^2}dy`$, and the norm of $`X`$ is translation invariant." |
| F12 | Lemma 1.3, "All times" | $`\lvert P_{>\lambda}u\rvert\le C\lambda^{-1/2}𝔩`$ is used for $`u`$ itself with all its modes, but (T1) stops at $`\theta^2`$. Formal: needed only at the grid times. **C9.** | Add: "The modes above $`\theta^2`$ are Gaussian and their sum is $`\le\theta^{-1/2}`$ at all grid times." |
| F13 | (h3), "live in an interval of length $`R`$" | This is also needed for $`Q_{\le c\Omega}F_e`$, which is spread by $`\approx nM^{c''}/\Omega`$. Formal. **C78.** | "with $`R\ge nM^{c''}/\Omega`$". In all uses $`n\sim M`$, $`\Omega=cM^2`$. |

Remarks without consequence. Lemma 1.1 (c) and (T4) are not used anywhere in v2 and could be dropped like (h1') (now said in C108). Bounds such as "phase $`\ge k^2/2`$" and "$`\ge\bar k\underline k/2`$" hold only with smaller constants if $`k,k'`$ are the dyadic numbers (C63; $`\frac15`$ is safe there).

---

## 4. Section 1: derivation, groups of questions (a) to (d)

**Quotes from [C].** (1.5) (Brascamp-Lieb for linear functionals, and $`\mathrm{Var}\,G\le𝔼\|𝒞^{1/2}\nabla G\|^2`$), (1.6) and (1.10) are quoted correctly and used for functions of $`\varphi`$ under $`\mu_{\theta,L}`$, where they hold. The bound $`|c_V-V_0|\le C\theta^{-1/4}+Ce^{-cL}`$ is step (d) of Lemma 1 of [C]. It is $`\le M^{-10}`$ because $`\theta\ge M^{10^5}`$ and $`L\ge M^2`$. Lemma 9 (a) of [C] is used correctly in Lemma 1.3.

**(a) Polynomial constant in (1.6).** Apply the variance bound to $`|G|^q`$ for real $`G`$ with $`𝔼G=0`$. With $`a_q=\|G\|_{L^q(\Omega)}`$, $`b_q=\|\,\|𝒞^{1/2}\nabla G\|\,\|_{L^q(\Omega)}`$ we get $`a_{2q}^{2q}\le a_q^{2q}+q^2a_{2q}^{2q-2}b_{2q}^2`$. As $`a_{2q}\ge a_q`$, this gives $`a_{2q}^2\le a_q^2+q^2b_{2q}^2`$. Summation over $`q=1,2,4,\dots`$ gives $`a_q\le Cq\,b_q`$. So the claim in the text is correct (complex functions: real and imaginary part; other $`r`$: the next power of $`2`$).

**(a), (c) Are the classes $`𝔊_m`$ closed under everything that is used?** Yes. $`f_\theta=e^{s_\theta\Delta}f`$ is a polynomial in $`z,\bar z`$ of degree $`p`$ with bounded coefficients, because $`p`$ is odd. $`\Pi`$ and $`P^\flat`$ are multipliers in $`𝔐`$; the kernel of $`P^\flat`$, with a transition region of width $`1`$, has an $`L^1`$ norm $`\le C\log\Lambda_6`$. So $`𝒩(u)`$, $`V`$, $`U`$ and all partial products that are used are finite sums of functions of these classes. Conjugates and multipliers of partial products are allowed by the definition. For translated symbols see F3.

**(a) Lemma 1.1.**
*Gradient.* $`\nabla\int KG=\sum_i𝔪_i^*[\Gamma_i]`$, and $`\|\,\|\Gamma_i\|_{L^2_x}\|_{L^r(\Omega)}\le(r\log\theta)^C\|K\|`$ by Minkowski ($`r\ge2`$), Hölder, and $`L^1`$ kernels acting on $`L^2_x(L^{r'}(\Omega))`$ and $`L^\infty_x(L^{r'}(\Omega))`$.
*(b)* $`𝒞\le1`$. With two factors $`\ge g`$: derivative on one of them, $`g^{-1}\cdot g^{-1/2}`$; on a third factor, $`g^{-1/2}g^{-1/2}`$. So $`g^{-1}`$, and $`g^{-3/2}`$ if there is no third factor.
*(a)* $`𝔼X=0`$, since $`𝔼G`$ does not depend on $`x`$ and $`\int K=0`$. Frequencies $`|n|\ge\lambda/4`$ of $`\Gamma_i`$: $`𝒞^{1/2}\le4/\lambda`$. For $`|n|<\lambda/4`$: $`\hat\Gamma_i(n)=(2\pi L)^{-1/2}\int(Ke^{\pm inx})G_n'\,dx`$, where $`G'_n`$ has $`m-1`$ factors and the multipliers are translated by $`n`$ (F3). $`Ke^{\pm inx}`$ has frequencies $`\ge\frac34\lambda`$. Induction, Minkowski in $`L^{r/2}(\Omega)`$ and $`(2\pi L)^{-1}\sum_{n\in L^{-1}ℤ}\langle n\rangle^{-2}\le C`$ finish the proof. After at most $`8p`$ steps $`\lambda`$ has shrunk by a constant factor; if it falls below $`1`$, use (b).
*(c)* Derivative on $`w_0`$: $`g^{-1}`$ times the moments $`j^{-1/2}`$ of $`P_{>j}G`$. Derivative on a factor of $`G`$: for $`|n|\ge g/8`$, $`8g^{-1}g^{-1/2}\le Cg^{-1}j^{-1/2}`$; for $`|n|\le j/4`$, induction; for $`j/4<|n|<g/8`$, (a) for each $`n`$ and $`(2\pi L)^{-1}\sum_{|n|>j/4}\langle n\rangle^{-2}\le C/j`$. Correct.

**(b) Lemma 1.2.** At one point all quantities are $`\int KG`$ with $`\|K\|\le C|I|^{1/2}`$, resp. $`C(m+L^{-1})^{1/2}`$.
*(T3):* the moments of $`S(s)w_i(x)`$ are bounded by its Gaussian variance ((1.5) of [C]), which does not depend on $`s`$. The gradient is $`𝔪_1^*S(s)^*[\bar K\,S(s)w_2]`$ and the corresponding term for $`w_2`$. So we get $`g^{-1}\cdot g^{-1/2}(m+L^{-1})^{1/2}`$, and $`g^{-1}\cdot|I|^{1/2}g^{-1}(m+L^{-1})^{1/2}`$ for a window. **No invariance of $`\mu_{\theta,L}`$ under $`S(s)`$ is used**; it would be false. By translation invariance $`𝔼[u_n\bar u_m]=0`$ for $`n\ne m`$, so the expectation in (T3) is the same for all $`s`$. (T3) with $`s\ne0`$ is used in Section 8, Step 2 ($`v_2=S(t)P_{I_2}\rho`$; there the lower bound of the expectation from Lemma 3.3 is needed for all $`t`$, and it holds for this reason; C103) and in Remark 2.1a (ii) outside of $`[0,T]`$. In the addition to (T2) the expectation may depend on $`s`$; this is harmless, because only the frequencies $`j_0>0`$ are used.
*Tail:* $`𝔩^{-r}=\theta^{-B'}`$ for $`r=B'(\log\theta)^{5/6}`$, and $`(r\log\theta)^{Cr}=\exp(O((\log\theta)^{5/6}\log\log\theta))=\theta^{o(1)}`$.
*Uniformity:* a grid of $`\theta^C`$ points in $`(t,s,x)`$ and $`\theta^C`$ intervals and functions suffice. The derivatives are $`\le\theta^C`$ outside of an event of probability $`\theta^{-B}`$, since only modes $`\le\theta^C`$ are involved. The random choice of $`\Lambda_6`$ later is harmless, because it has at most $`CM^2`$ possible values. Correct.

**(c) (1.1).** $`a(t)=S(-t)u_I(t)`$ has $`\partial_ta=-iS(-t)P_I𝒩(u)1_{[0,T]}`$. So $`Q_{>\Omega}u_I(t)=-i\int_0^T\kappa_\Omega(t-t')S(t-t')P_I𝒩(u(t'))dt'`$ with $`\|\kappa_\Omega\|_{L^1}\le C/\Omega`$, since the symbol is $`\chi(|\tau|>\Omega)/\tau`$ up to a constant. (T1) applies to $`G=𝒩(u)`$ for $`|t-t'|\le T+1`$, that is for $`t\in[-1,T+1]`$, the range that is used. (For $`t<-1`$ one needs $`|s|\le2T+1`$ in (T1); this is contained in F4.) In the formula for $`Q_{\le\Omega}`$ the times $`t'\notin[0,T]`$ give exactly $`S(t-T)u_I(T)`$ and $`S(t)u_I(0)`$. Correct. *The lowest piece $`|k|\le1`$ of* $`u`$ is not covered by (T1). The bound for it (C61) follows from Lemma 1.1 (b). It also follows from the list (T1), (T2) itself: $`S(s)P_{\le1}`$ has a kernel with $`L^1`$ norm $`\le C(1+|s|)^{1/2}`$, $`\int|\kappa_\Omega(s)|(1+|s|)^{1/2}ds\le C\Omega^{-1}`$, and $`|𝒩(u(t'))|\le C𝔩`$ by (T1); for $`u_{\le1}(t)`$ with $`t\notin[0,T]`$ use the addition to (T2) with one factor.

**(d) Lemma 1.3.** By the Markov property the conditional law on $`I'`$ is a Brownian bridge with a density. For $`|b_\pm|\le𝔩`$ Jensen's inequality gives $`𝒵\ge e^{-C𝔩^{p+1}}`$. The first and the last heat kernel have times $`\ge1`$ and are bounded, and $`h_3(b_-,b_+)\ge ce^{-C𝔩^2}`$. $`\int_0^1\min(1,Cr^2/s)ds\le Cr^2\log\frac1r`$. So the $`m`$-th moment is as stated. With $`m=\lceil𝔩^{p+2}\rceil`$ and $`Cm\,r\log\frac1r\le N^{-C_0/2}`$ the probability is $`\le\exp(C𝔩^{p+1}-\frac{C_0}2𝔩^{p+2}\log N)\le\theta^{-10}`$. Then transfer to $`\mu_{\theta,L}`$ in total variation and take the union over $`10L`$ intervals and $`N^{20C_0}=\theta^{o(1)}`$ times: the failure has probability $`\ll\theta^{-1/2}`$. Between grid times: splitting at $`\lambda=|t-t'|^{-1/2}`$ gives $`|t-t'|^{1/4}𝔩`$ for $`P_{\le n_1}u`$. The full $`u`$ is needed only at grid times. The set in (T5) is contained in $`\{|u(t')|\le4N^{-C_0}\}`$. Correct. In Lemma 3.5 the lemma is used for $`𝖮u`$ instead of $`P_{\le n_1}u`$: same proof.

---

## 5. Section 2: derivation, groups of questions (e) to (g)

**(e) (2.1).** The two sentences added in v2 are correct. In the variable $`a=S(-t)F`$ the operator $`𝖣`$ is $`-i\int_0^t`$. For $`h\in H^{-1/2+\epsilon}`$ the integral $`\int_0^th`$ is bounded, because $`1_{[0,t]}\in H^{1/2-\epsilon}`$, and its derivative is in $`H^{-1/2+\epsilon}`$. $`L^4`$: the measure of $`\{n:n^2+(n_0-n)^2\in[j,j+1)\}`$ is $`\le C`$, so there are $`\le C(L+1)`$ points.

**(e) (2.2).** The derivative in $`n`$ of $`n^2\pm(n_0-n)^2`$ has the modulus $`2|n\mp(n_0-n)|\ge\frac34k`$, because the frequency of $`H`$ is $`\le k/8`$. Hence there are $`\le C(L/k+1)`$ points, and the constant is $`C(k^{-1}+L^{-1})^{1/2}\le Ck^{-1/2}`$ for $`k\le4L`$. *Second check, on the line:* the change of variables $`(n,m)\mapsto(n+m,n^2+m^2)`$ has the Jacobian $`2|n-m|\sim k`$. Same power.

**(e) (2.3).** $`X'`$ is the dual of the space with exponent $`\frac12-\epsilon`$. Cut the modulation of $`H`$ at $`M^A`$: below, the norm changes by $`M^{2A\epsilon}`$; above, the pairing is $`\le\|GF\|_{L^2}M^{-A(1/2-\epsilon)}`$. See F7.

**(e) Lemma 2.1.** The low parts have the time frequencies $`-\sigma_i(n_i^2+V_0)`$, $`\mp(k^2+V_0)`$, $`k'^2+V_0`$, each up to $`c\Omega`$. The sum is the phase plus $`V_0(1\mp1-\sum\sigma_i)`$ plus at most $`(4p+3)c\Omega<\frac12\Omega`$. The shift is at most $`CV_0`$, harmless for $`\Omega\ge C`$; for $`\Omega\le C`$ the claim is trivial. So the new sentence of v2 is right. Telescoping gives one factor of the second kind: $`\Omega^{-1/2}`$ for $`F`$, $`H`$; $`\Omega^{-1}`$ for $`w_i`$; $`\|\varrho'_\Omega\|_{L^1}\le C\Omega^{-1}`$ together with the $`L^\infty_tL^2_x`$ norms. Free waves have no high part, so only $`\Omega^{-1}`$ remains.
**(2.4)** is the same with $`\|\varrho_\Omega'\|_{L^2_t}\le C\Omega^{-1/2}`$; a high part of a wave gives $`\Omega^{-1}\|F\|_{L^2}\|ZH\|_{L^2}`$.

**Remark 2.1a (ii).** $`\chi(|D_t|\le c\Omega)`$ kills $`P_{j_0}[Q_{\le c'\Omega}w_1\overline{Q_{\le c'\Omega}w_2}]`$, since its time frequencies are $`l^2-k^2+O(c'\Omega)`$. What remains contains a factor $`Q_{>c'\Omega}w_i`$ and is $`\lesssim_+\Omega^{-1}g^{-1}`$ by (1.1). The part with time frequencies $`>c\Omega`$ is $`\le C𝖻`$ by (T3); outside of $`[0,T]`$ this is (T3) with $`S(s)`$. Its integral against the low parts of the other factors and $`\varrho_\Omega`$ vanishes, so there is the further gain $`\Omega^{-1/2}`$ ($`\Omega^{-1}`$ for free waves). Correct.

**(f) Lemma 2.2.** *$`V`$-part, $`k'\sim k`$.* Frequencies $`\le k^{-1/2}`$ of $`V^\flat-V_0`$: (T2) gives $`(k^{-1/2}+L^{-1})^{1/2}\lesssim k^{-1/4}`$; for the mean see F8. For $`j_0\ge k^{-1/2}`$, $`c=(100p)^{-2}`$:
 (i) $`y_1^2\le ckj_0`$. Then $`|j|\le2p\,y_1`$ gives $`j_0\le k/625`$. So $`k,k'`$ have the same sign, $`|k'^2-k^2|\ge kj_0/4`$ and $`\sum n_i^2\le kj_0/(2500p)`$. The gain is $`(kj_0)^{-1/2}`$.
 (ii) $`y_1^2>ckj_0`$, $`j_0\le y_1/(8p)`$. Then there is a second wave $`\ge y_1/(8p)`$, and the amplitude is $`\lesssim_+y_1^{-1}\lesssim(kj_0)^{-1/2}`$.
 (iii) Otherwise $`j_0^2>ckj_0/(64p^2)`$, so $`j_0,y_1\ge c'k`$ and the amplitude is $`k^{-1/2}`$.
 The sum over $`j_0\ge k^{-1/2}`$ is $`k^{-1/4}`$.
*$`U`$-part:* the phase $`k'^2+k^2-\sum\sigma_in_i^2`$ is $`\ge0.49k^2`$, or there is a wave $`\ge k/(100p)`$.
*$`k'\not\sim k`$.* I did all eight cases separately ($`F`$ or $`\bar F`$; $`\sigma_1=\pm1`$; $`k'`$ or $`k`$ large):

| | $`k'=\bar k`$ | $`k=\bar k`$ |
|---|---|---|
| $`F`$, $`\sigma_1=+1`$ | $`2(k'-k)(k+r)-r^2`$, size $`\bar k\underline k`$ | $`k'^2-k^2-n_1^2`$, size $`\bar k^2`$ |
| $`F`$, $`\sigma_1=-1`$ | $`k'^2-k^2+n_1^2`$, size $`\bar k^2`$ | by exchange, size $`\bar k\underline k`$ |
| $`\bar F`$, $`\sigma_1=+1`$ | $`-2kk'+2(k+k')r-r^2`$, size $`\bar k\underline k`$ | the same, size $`\bar k\underline k`$ |
| $`\bar F`$, $`\sigma_1=-1`$ | sum of squares, size $`\bar k^2`$ | sum of squares, size $`\bar k^2`$ |

This agrees with the text of v2, which now lists the cases correctly. One large wave gives $`\bar k^{-1/2}(\bar k\underline k)^{-1/2}`$, two waves give $`\bar k^{-1/2}\underline k^{-1/2}`$. The last line of the lemma follows from the amplitudes. The extension to $`A_u`$ and $`k,k'\le M^3`$ is correct, since (2.2) is not used in the proof.

*Is $`k^{-1/4}`$ right for the diagonal transitions, and is it enough?* It is right: (T2) gives $`j_0^{1/2}`$ for the transfer $`j_0`$, the phase gives $`(kj_0)^{-1/2}`$, and both are $`k^{-1/4}`$ at $`j_0=k^{-1/2}`$. It is enough wherever (2.5) is used:
* in Lemma 2.3 and 6.2 (a) only $`n_1^{-1/4}`$ is needed, in Lemma 3.1 and 7.1 (A) only $`M^{-1/4}`$; any small power would do;
* the exponent itself matters only in Lemma 3.4. There $`k\ge\Lambda_6/2`$ gives $`\Lambda_6^{-1/4}\sim M^{-1/2+c_1/2}`$, and $`M^{-1/2+c_1}`$ is needed. The same holds for $`g^{-1/4}`$ in (2.11): $`(m'M)^{1/2}\Lambda_6^{-1/4}\sim M^{c_1/2}M^{-1/2+c_1/2}=M^{-1/2+c_1}`$ is exactly what Lemma 3.4 claims.

**(f) (2.6), $`𝖦^*`$.** $`(T/J_1)^{1/2}\le n_1^{-3}`$. The adjoint of $`-iS(t-s)`$ for the real scalar product is $`iS(s-t)`$; this gives the formulas for $`𝖣^*,𝖪^*`$. Correct.

**(f) Lemma 2.3.** I checked it by hand and with a program in exact rational arithmetic (`weights.py`; $`k=M^x`$ on a grid containing all break points; two sets of parameters). For $`𝒲_+`$ and $`𝒲_-`$ the largest exponent of a transition between distant blocks is **exactly** $`-c_5`$. For the low modes all exponents are $`\le-1.01\,b`$, in agreement with the text. For blocks at bounded distance the weights are comparable (constant $`8^{1/c''}`$), so (2.5) gives $`n_1^{-1/4}`$. The factors $`M^{C_pc''}`$ are absorbed, since $`c_5=C_6c''`$ with $`C_6`$ large depending on $`p`$ only. The choice of constants is not circular.

**(g) Lemma 2.4.** *(h1)* The output modulation is σ±τ+k′<sup>2</sup>∓k<sup>2</sup>+const. For fixed $`j,\sigma,\tau`$ the derivative in $`k`$ has the modulus $`2|k-k'|\ge2J_0`$ and changes its sign at most once. So $`\sum_k\langle\cdot\rangle^{-1+2\epsilon}\le CM^{C\epsilon}(1+L/J_0)`$, and with the factor $`L^{-1}`$ the claim follows. *Second check, on the line, for free waves:* $`\sum_{k,k'}|\hat G(k'-k,k'^2-k^2)|^2`$ with the Jacobian $`2|k'-k|\ge2J_0`$ and Plancherel give $`J_0^{-1}\|G\|^2`$. Same power.
*$`L^{-1/2}`$ against $`J_0^{-1/2}`$:* all $`J_0`$ that occur later are $`\le C\Lambda_6\le CL`$, so $`L^{-1/2}\le CJ_0^{-1/2}`$. *Lower sign:* here $`k'=-k+j`$ and the derivative of $`k'^2+k^2`$ is $`2(k-k')`$, again of modulus $`\ge2J_0`$; so the same bound holds for the conjugated input.
*(h2)* $`G(t)P_{\le n}`$ has the kernel $`G(t,x)K_n(x-y)`$, $`\|K_n\|\le C(n+L^{-1})^{1/2}`$; compose with bounded operators.
*(h3)* $`\|Q_{>c\Omega}F\|_{E\to L^2_{tx}}\le C\Omega^{-1}\kappa^1(F)`$, because $`\partial_t(S(-t)F)=-iS(-t)H_1`$ on $`[0,T]`$ (for $`𝖣`$ and for $`𝖣^*`$) and $`0`$ outside. The other factor is Hilbert-Schmidt by (h2). For $`\varrho'_\Omega`$ and for high modulations of $`w_i`$ or $`Z'`$ use (h2) directly. All cases give $`n^{1/2}\Omega^{-1}`$. Correct, with F13.

**(g) (2.9), (2.10), Lemma 2.5.** (2.9) is non-stationary phase for $`|x|\ge C\lambda M^{c''}`$. (2.10): $`\|\chi_Ru_\lambda\|_X`$ is estimated by the data and by the $`L^2_{tx}`$ norm of $`(i\partial_t+\partial_x^2-V_0)(\chi_Ru_\lambda)`$, in which the commutator is $`O(\lambda/R)`$. Lemma 2.5: there are $`\le C(L/\lambda+1)`$ frequencies $`n`$ with $`n^2`$ in a unit interval, so the constant is $`C(|I|(\lambda^{-1}+L^{-1}))^{1/2}`$; $`\lambda\le4\Lambda_6\le L`$ is the general assumption of Section 2.

**(g) Lemma 2.6.** $`\langle u_I(s)-S(s-t)u_I(t),\eta\rangle`$ is $`\int_t^s\int𝒩(u)\bar H`$ up to a factor of modulus one, with a free wave $`H`$ and $`\sup_t\int|H|dx\lesssim_+M^{1/2}`$. This is Lemma 2.1 for free waves with $`F=1`$ and with the time cut-off $`1_{[t,s]}`$ (same proof).
(i) $`g^{-1}\le|I|^{1/2}g^{-1}W^{-1/2}`$.
(ii) $`u_{y_1}`$ lies in a window of length $`C\max(|I|,j_0)`$. For $`j_0\le g^{-1/2}`$ we have $`g^{-1/4}`$ from (T2). For $`j_0>g^{-1/2}`$ there are either two waves $`\ge(cgj_0)^{1/2}`$, or the gain is $`(gj_0)^{-1}\le g^{-1/2}`$. For $`j_0\ge|I|`$ the factor $`j_0^{1/2}`$ of the window is compensated by $`j_0^{-1/2}`$.
(iii) The phase is $`\ge cg^2`$ (with a smaller constant than the $`\frac12`$ in the text; no consequence), the gain is $`g^{-2}`$.
So (2.11) holds. The sum over windows of length $`\min(M,g)`$ is almost orthogonal in $`L^2(Q')`$. For the last claim, with $`H\in X`$, the gain is $`(gj_0)^{-1/2}\le g^{-1/4}`$, and the commutator is F9. As $`W^{-1/2}\le M^{-1/4}`$, the bound $`R^{1/2}aM^{-1/4}`$ follows. Correct.

**General points.**
* *Constants.* The order $`0<\epsilon\ll c''\ll c_5=C_6c''\ll c\ll b\ll c_1`$ is respected: $`C_6`$ and all $`C_p`$ depend only on $`p`$; $`B_*`$ and the numbers $`n(c'')`$ of steps only on $`c''`$; $`\theta`$ is chosen last. One constant was used before it was fixed: $`C_0`$ in (T5), on which the definition of "typical" depends (C10).
* *Sentences stronger than what is proved:* Remark 2.1a (i) (F1); the sentence after (2.2) (F7); the bound $`O(\Lambda_6^{-1})`$ of the means (F8); outside of my part, one vertex bound in 7.1 (A), one use of (2.2) in 7.3 and one number in the proof of (7.7) (all in Section 7; the last two are harmless).
* *Unstated assumptions:* F2, F3, F4, F12, F13, C61. All of them are true in every use.
* *Quoted theorems:* only [C], (1.5), (1.6), (1.10), Lemma 1 (d), Lemma 9 (a). They are quoted correctly and the hypotheses hold.

---

## 6. Changes of version 2, and the author's corrections

*Version 1 to version 2, my part.*
* (2.1): a proof was added; correct.
* Lemma 2.1: the shift by $`V_0`$; correct. **This repairs F5, which I had found in version 1.**
* Lemma 2.2, second case: written out; correct in all eight cases.
* (h1'): removed; no reference to it is left.
* F1 to F4 and F6 to F13 are unchanged in v2.
* New list in Section 0: item 1 is F1; item 2 (Lemma 2.3 and the weights) is correct.

*The author's corrections (last state).* I applied all 109 to v2 with a script: each old text occurs exactly once, there are no overlaps, and the result is byte for byte the author's corrected text. My verdicts on the new texts, first in my part, then outside of it:

| correction | verdict | remark |
|---|---|---|
| **C1 to C4**: Remark 2.1a (i), the addition to (T2) with its proof, the use in 6.2 (b) | VALID | I derived every step. $`\partial_tR_{l-1}=R_l+r_l`$; $`\chi(\lvert D_t\rvert>c\Omega)\partial_t^{-l}`$ has a kernel with $`L^1`$ norm $`\le C_l\Omega^{-l}`$; the sum is $`\le C\Omega^{-1}𝖻`$ for $`n\ge1/c''`$, as $`\Omega\le M^2`$. The restriction to $`j_0\le1`$ loses nothing. |
| **C5** ($`P_I`$), **C6** (translates), **C7**, **C8** (long times), **C9** (modes above $`\theta^2`$; $`𝖮u`$) | VALID | (1.1) holds for $`\lvert t\rvert\le\frac12\theta`$, because then $`\lvert t-t'\rvert\le\theta`$ for $`t'\in[0,T]`$. |
| **C10** ($`C_0`$ is fixed before the definition of "typical"; $`\lVert u(0)\rVert\le\theta`$) | VALID | I had not listed this point. |
| **C11** ($`X^{1/2-2\epsilon}`$, (2.3)) | VALID | For modulations $`\Omega\ge M^{10}`$ Bernstein's inequality loses $`M^{3/4}\Omega^{1/4}`$ against $`\Omega^{-1/2+2\epsilon}`$. This leaves $`M^{-7/4+C\epsilon}\le k^{-1/2}`$ for $`k\le M^3`$, enough also for (2.2). |
| **C12 to C14** (waves for all times) with **C76**, **C77**, **C79** (free waves, weight $`(1+\lvert t\rvert)^{-1}`$) | VALID | $`\int(\lvert\varrho_\Omega\rvert+\Omega\lvert\varrho'_\Omega\rvert)(1+\lvert t\rvert)dt\le C`$, because the two functions decrease rapidly away from $`[0,T]`$, resp. from $`\{0,T\}`$. In Lemma 2.6 the free wave has its frequencies in an interval of length $`\le M`$, so it spreads at most to the length $`\lesssim_+M(1+\lvert t\rvert)`$, and $`\int\lvert H\rvert dx\lesssim_+M^{1/2}(1+\lvert t\rvert)^{1/2}`$. |
| **C15** (mean of $`V^\flat`$) | VALID | $`k\le4\Lambda_6`$. |
| **C16** (one single wave in Lemma 2.6) | VALID | If $`y>8p(cgj_0)^{1/2}`$, all other waves are $`<y/(8p)`$, so $`j_0\ge y/8`$, $`j_0\ge p^2cg`$, $`y\ge8p^2cg`$. |
| **C17** (commutator in Lemma 2.6) | VALID | $`R^{-1}g\cdot R^{1/2}W^{1/2}g^{-1}M^{-1/4}=\frac MR\,R^{1/2}aM^{-1/4}`$. |
| **C61** (lowest frequencies in (1.1)) | VALID | I had not listed this point. The first version of C61 pointed to (T2), which does not cover $`S(s)P_{\le1}𝒩(u)`$; the present text is right (Section 4 (c)). |
| **C62** (multiplier and $`Z`$), **C63** (constants) | VALID | C62 settles F11. In terms of the dyadic numbers all phases of the second case are $`\ge0.35\,\bar k\underline k`$, resp. $`\ge0.35\,\bar k^2`$; so $`\frac15`$ is safe. |
| **C78** ((h3), $`R\ge nM^{c''}/\Omega`$) | VALID | The same as F13. |
| **C108** ((T4) and Lemma 1.1 (c) are not used) | VALID | Checked by a search of the whole text. |
| **C45** (6.3, high modulations of the slaved part $`\zeta_L`$; not my part) | VALID | See Section 7. |
| **C81**, **C96**, **C103** (use of Lemma 2.1, (2.2), (T3); not my part) | VALID | See Section 7 and Section 4 (b). |
| **C24**, **C36**, **C40**, **C60**, **C47** (only the bracket on large transitions); not my part | VALID | They concern the use of Sections 1 and 2. |

I read all other corrections, but I have no verdict on them.

---

## 7. How the statements of Sections 1 and 2 are used later

I followed the references to my part in Sections 3 to 10 of v2 and checked the hypotheses, not the surrounding arguments.

*Uses which the statements of v2 do not cover literally.*
* **6.5 (D), (E), slaved part $`\zeta_L`$.** The gain of Lemma 2.1 is used also if $`\zeta_L`$ is a factor. But $`\zeta_L`$ jumps at the times $`𝗍_j`$ and is **not in $`X`$**. I had missed this; it is the author's C45. In (E) the trivial bound is enough only for $`j_0\ge M^{1-4c_1}`$, so for smaller $`j_0\ge j_*`$ the gain is needed. In (D) it is not needed for $`\zeta_L`$, because another factor with a frequency $`\ge cj_0`$ is always present. I derived the repair: $`S(-t)\zeta_L`$ vanishes at each $`𝗍_j`$; the squares of its jumps add up to $`\le(T/J_1)\|𝖮H\|^2\le n_1^{-6}\|𝖮H\|^2`$ (norm of $`L^2_{tx}`$, $`H=A^\flat\zeta`$); the kernels $`\kappa_\Omega(\cdot-𝗍_j)`$ have $`L^2_t`$ norms $`\le C\Omega^{-1/2}`$ and are almost orthogonal for $`\Omega\ge n_1^7`$. So $`\|Q_{>\Omega}\zeta_L\|_{L^2_{tx}}\le C(\Omega^{-1}+\Omega^{-1/2}n_1^{-3})\|𝖮H\|_{L^2_{tx}}`$, and $`\|𝖮H\|_{L^2_{tx}}\lesssim_+M^{-1/2+c_5}`$ by (6.5) and Lemma 2.2. This is enough, since $`\Omega\ge cj_*\Lambda_6\gg n_1^7`$. **The repair is complete.** I found no other place where a slaved part carries such a gain; (7.7) treats its case separately, and 6.2 (b) uses free test waves.
* **7.1 (A).** $`\mathrm{op}(A^{\rm lg})\lesssim_+M^{-1}`$ follows from the method of Lemma 2.2, not from its statement: a single big wave is non-resonant with a phase $`\ge cM_-^2`$ (C47; correct). The bound $`\mathrm{op}(𝖭\leftrightarrow𝗌_k)\lesssim_+(Mk)^{-1/2}`$ "by Lemma 2.2" is **false for the neighbours** of $`𝖭`$ ($`k`$ comparable with $`M_-`$ or $`M_+`$): there (2.5) gives only $`k^{-1/4}`$. I had overlooked this, too. The author changes the table in 7.2 for this reason (C47 to C53). Whether the new table is right belongs to the fifth audit; I have no verdict on it.
* **7.3, "$`\mathrm{op}(d,𝖭\to𝖭)\lesssim_+M^{-1/2}\Lambda_6^{-1}`$ by (2.2)".** (2.2) needs that one of the two functions has frequencies $`\le k/8`$. This is not so for the part of $`d`$ with frequencies comparable with $`M`$. I had overlooked this as well (C96). The product of the $`L^4`$ norms gives $`\Lambda_6^{-1}`$, and this is enough for Lemma 7.3, since $`\Lambda_6^{-1}\le M^{-2+2c_1}\le M^{-7/4}`$.
* 3.3 and 3.4: the estimate quoted as (2.4) is Lemma 2.1 with $`F=Z_k`$. Formal (C81); the bounds are right in this form.
* Lemma 3.2: (T2) is applied with a kernel that is not band limited. Trivial (C24).
* Section 8, Step 2: (T3) is used for a symbol which is cut off on the scale $`n_1`$. Same proof; the general bound in (T3) is also enough: $`M^{-3/2}n_1^{1/2}\ll a^2`$ (C60).

*The other uses are correct:*
* (T2), (T3), Remark 2.1a in 6.1, 6.2, 6.5: see Section 2. In all uses of (6.3) one of the two big factors has a frequency $`\ge\Lambda_6`$, so $`|k^2-l^2|\ge c\,j_0\Lambda_6`$; a single wave $`n`$ which is not big has $`n^2\le c_6\Lambda_6n`$ and does not disturb this. (If this single wave is $`\ge c\Lambda_6`$, the condition of Remark 2.1a on the other factors fails; but then $`j_0\ge c\Lambda_6`$, $`𝖻`$ is not better than the product of the amplitudes, and Lemma 2.1 alone is enough. This is C40.) The cut-off function $`F=\chi_{x_0,4R}`$ in 6.2 (b) shifts the frequencies by $`\lesssim M^{c''}/R`$. This is harmless, because $`R\ge\Lambda_6M^{2c''}`$ if $`H`$ is big, and $`j_0\ge1`$ where a gain is used in the other cases.
* (T3) in Lemma 3.3, Step 3: the error is $`M^{-1}m_0^{1/2}a\ll a^2`$.
* (2.2) is used for frequencies $`\le4\Lambda_6\le L`$, and except for 7.3 always with one function of much lower frequency (or $`L^4\cdot L^4`$ is named as the alternative). In Lemma 3.4 frequencies up to $`M^3`$ occur, which may exceed $`L`$; there only sup bounds and the gain of the phase are used.
* (2.4) in Section 7; I checked its three terms one by one. *7.1 (B), $`Z_b`$ alone:* $`\Omega^{-1/2}\lesssim_+M^{-1}`$, and each of the three $`L^2`$ norms is $`\lesssim_+M^{-1/2}`$ by $`L^4\cdot L^4`$ and (3.8). Correct. *7.2 (d):* the first two terms give $`\Omega^{-1/2}M^{-1/2}\le M^{-1/2-c/4}`$. The third term taken literally would give only $`M^{-c/4}`$; the text rightly replaces it by the $`L^1_tL^\infty_x`$ bound of the high modulations of $`Z`$, which gives $`\le M^{-1/2-3c/16}`$. Correct. *(7.7), conjugated transitions:* $`\Delta Z_{U_6}`$ and the part of $`\tilde e`$ in $`U_6^W`$ (a wave with amplitude $`\lesssim_+a`$) give $`M^{-1}a`$ as stated. For the part of $`\tilde e`$ outside of $`U_6^W`$ I get $`aM^{-1+c}`$ and not $`M^{-1}a`$. This is harmless, since (7.7) needs only $`aM^{-1/2+c_5}`$.
* (h1) in 7.1 and Section 8: windows at distance $`\sim M`$, also for the conjugated pair $`(\overline{6M},3M)`$. (h3) in 7.5, 7.6: $`\Omega=cM^2`$, $`R=R_M`$, exponents as stated.
* Lemma 2.6 in 3.3, 3.4, 7.5, 7.6, also for windows of length up to a constant times $`W`$ (other constants).
* Lemma 2.5 in 6.2 (c) for $`M\le R<R_\lambda`$.

---

## 8. Numerical checks (evidence, not proof)

The scripts are in `checks/non-degeneracy-1`.
* `weights.py`: Lemma 2.3, exact exponents; see Section 5.
* `phases.py`: random test of all phase claims of Lemma 2.2 for $`p=5,7,9,13`$. Smallest ratios: $`0.51`$ (first case, relative to $`kj_0`$), $`0.49`$ ($`U`$-part, relative to $`k^2`$), $`0.49`$ (second case, relative to $`\bar k\underline k`$). `phases2.py`: the second case with the end points of the dyadic blocks: $`0.458`$ relative to $`\bar k\underline k`$, and $`0.375`$ relative to $`\bar k^2`$ if two squares add up.
* `sizes.py`: exact sums for the Gaussian measure confirm the variances $`g^{-3}(m+L^{-1})`$ and $`g^{-4}|I|(m+L^{-1})`$ in (T3) and $`m+L^{-1}`$ in (T2). The interacting measure was not sampled. The counting constants of (2.2) (at most $`1.3`$) and of (h1) (at most $`10`$, where a logarithm is allowed) are bounded.
* `highmod.py`: quintic equation, $`L=8`$, modes $`\le64`$, $`y=2`$, two samples. For $`\Omega=400,800,1600,3200`$ the sup norm of the part of $`u_{\le y}`$ with time frequencies above $`\Omega`$, **inside** $`[0,T]`$, is $`5\cdot10^{-4},\ 1.9\cdot10^{-4},\ 5\cdot10^{-5},\ 1.6\cdot10^{-5}`$ in the first sample and $`7\cdot10^{-4},\ 1.6\cdot10^{-4},\ 5\cdot10^{-5},\ 1.9\cdot10^{-5}`$ in the second. This is a power law with exponent about $`-1.7`$; the count in Section 2 gives $`-7/4`$. For free waves with the same data it is $`5\cdot10^{-8},\ 5\cdot10^{-11}`$, then rounding errors (both samples). The products $`P_{1/2}|u_{\le y}|^2`$ and $`P_{1/2}|u_{\le y}|^4`$ behave in the same way.
* `highmod_ends.py`: the same **at the end points** of $`[0,T]`$, with the continuation by free waves. For $`u_{\le y}`$ the sup norm times $`\Omega`$ is $`6.3,\,6.3,\,6.2,\,6.1`$ for the same four values of $`\Omega`$; for $`P_{1/2}|u_{\le y}|^2`$ it is $`0.09,\,0.08,\,0.07,\,0.08`$. In the second sample the values are $`2.6,\,2.7,\,2.6,\,2.6`$ and $`0.13`$ (all four). So the size $`\Omega^{-1}`$ in the repaired remark is really attained, and "$`\le M^{-B}`$" is false. For these $`\Omega`$ all values for the products are below $`𝖻/\Omega`$.

---

## 9. What I did not check

* I read Sections 3 to 10, but checked only the places where Sections 1 and 2 are used. I have no verdict on them.
* [C] was taken for granted. I checked only that the quotations agree and that the hypotheses hold.
* The author's corrections which are not named in the table of Section 6 were only read. Later changes of that list are not covered.
* Explicit constants were not pursued.
