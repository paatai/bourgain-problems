*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-2S.md`. sha256 of the original report: 230142be7fc043a74a33e1721a3d9a8899038fb020e6c363b924509c9eac800b.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of RESULT-2S.md (P156, supplement to the second part)

30 December 2026.

* Object: `RESULT-2S.md`, sha256 `54434e355e7f976d302df92759ba2709edfaab356ffa6c8ce66bbba00785fcd3` (checked).
* [R2] = `RESULT-2.md`, sha256 `dcb4515d82daebd112c6230e90d5aa9329ff699a9c55d1866a377d3e66565293`; [R1] = the first version of `RESULT.md`, sha256 `fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434` (the hash that [R2] quotes). Both checked.
* The supplement was read four times line by line, with the quoted parts of [R2] next to it. I have not looked for any report of the author's helpers.

## 1. Result

**The supplement as a whole: VALID**, relative to [R2], which I did not referee. Theorem 3 and Corollary 3 follow from [R2] as claimed. I found no gap, no wrong quotation of [R2], no constant that is used before it is chosen, and no hidden use of the hypothesis on $`v`$. There are only editorial remarks (Section 5); none of them changes a statement or a proof.

## 2. Verdicts

| Part of the supplement | Verdict |
|---|---|
| S.0: finiteness of the lines, integer directions, (S.1) | VALID |
| Theorem 3 | VALID (relative to [R2]) |
| Corollary 3 | VALID (relative to [R2]) |
| Remark S1 (a), (b) | VALID |
| S.1: change of coordinates; Lemma 8 at all levels | VALID |
| Lemma 13S | VALID |
| Function $`G`$, (S.2); Lemma S1 | VALID |
| Lemma 9S | VALID |
| "Consequences" (Lemma 10 and Proposition A at all levels; B, C, E, F, K and Section 10 unchanged) | VALID |
| Proposition DS, Case A | VALID |
| (S.3) and Lemma S2 | VALID |
| Proposition DS, Case B (Steps B1–B4) | VALID |
| Proposition DS | VALID |
| Lemma S3 and the example in S.3 | VALID |
| S.4 (scope, examples) | VALID |
| **Supplement as a whole** | **VALID** |

## 3. What is taken from [R2]

All quotations are correct: Proposition 1 with its proofs and Claim 1, Lemmas 3, 6, 8, 9, 10, 11, 13, Propositions A–F and K (with the bound $`N^{3\kappa}𝒟^{31}`$), (8.1), Section 7 Step 6, Section 8 Steps 1–5, 10.1, 10.2.

*Where the hypothesis on $`v`$ enters in [R2].* I went through [R2] section by section.

* 2.3: Lemma 8 needs only that $`v(\cdot,y)-e\not\equiv0`$ for real $`y`$. Lemma 13 needs $`R_{p_*}\not\equiv0`$, i.e. non-algebraicity.
* 3 and 4 (Lemma 7, Proposition K): only analyticity and periodicity, or no $`v`$ at all.
* 5: Lemma 9 uses Lemma 8 in (K1), Lemma 13 in (K2), and "$`v`$ not constant" for $`P\not\equiv0`$. Lemma 10 uses it only through Lemma 9. Proposition A uses Lemma 9 for C(N) and Lemma 8 for LDT(N).
* 6, 7, 9, 10: no use. (9 uses only the decay of the Fourier coefficients.)
* 8: Lemma 10 in Step 1, Lemma 8 in Step 2 (circle and (8.2)), Lemma 13 only at the end of Step 5.

So the claim of the supplement, that the hypothesis enters only through Lemmas 8 and 13, is correct. The replacements (Lemma 8 at all levels, Lemmas 9S and 13S, Proposition DS) cover every one of these places.

## 4. The points of special care

**(a) S.0.**
$`v`$ is constant on $`\{ax+by=c\}`$ iff $`g_n(c)=0`$ for all $`n\ne0`$ (Fourier coefficients in the variable along the line). This gives finiteness and integer directions, and (S.1) is the expansion in powers of $`L_\ell`$. Corollary 3: I verified all identities with computer algebra: $`T^{-1}`$, the image of $`\{x+by=c\}`$ under $`T^j`$, the four functions $`v\circ T^{\pm1}`$ on $`\ell_\pm`$ for $`a=1`$ and $`a=-1`$, the sum for the rotation, and $`𝗀=\partial_xv`$ on $`\ell_\pm`$. For (N1) only $`(b,j)=(1,2),(-1,-2)`$ remain, with the constant $`c\mp\omega`$. A numerical check of $`\sup_{\ell}|v\circ T^j|`$ for $`1\le|j|\le60`$ and four frequencies gave no value below 0.1. Remark S1 is correct. In (b) the composition of two point reflections is a translation along $`\ell`$, which gives the claim. No uniformity in $`a`$ near $`\pm1`$ is claimed, and none follows.

**(b) Lemma 13S.**
* Case 1 does not change.
* There are only finitely many complex lines modulo $`ℤ^2`$, because a direction must annihilate $`m_1`$ or some $`m-m_1`$. $`\mathrm{Im}\,c`$ is invariant under integer translations, so $`r_{ℂ}>0`$.
* $`R_p(Y)`$ is a polynomial in $`Y`$, in the coefficients of $`\hat Q`$ and in the power sums (contour integrals), so it is holomorphic in the complexified real parameters. All $`R_p^{(k)}(0)`$ live on the same $`𝒱_{ℂ}`$. So the theorem on decreasing sequences applies and gives one $`r_0`$ near $`p_*`$.
* $`R_p\equiv0`$ gives a monic common factor $`W_1`$ with a zero $`|X_1|<r`$, hence $`v=e`$ on a complex line with $`|\mathrm{Im}\,c|\le|a|r<(1+|a|)r_{ℂ}`$. So $`c`$ is real and $`e\in\Sigma`$.
* Łojasiewicz's inequality is applied to the real analytic function $`\Theta`$ of real parameters, and $`\mathrm{dist}(p,\{\Theta=0\})\ge\mathrm{dist}(e,\Sigma)`$, because $`e`$ is one of the coordinates of $`p`$.
* The proof of Lemma 6 with $`c'=c\varrho_e^C`$ needs only $`2C'\eta_0\le c'/2`$ and $`\eta_0\le\frac12`$. This gives the loss $`\varrho_e^{-C_1}`$ and the interval of length $`\eta_1\varrho_e^{C_1}`$. The exponent is $`r_1=nr_0`$.

*Cross-check without $`r_{ℂ}`$.* There are finitely many complex lines, hence finitely many levels of complex lines. If $`e_*\notin\Sigma`$, then $`R_{p_*}\not\equiv0`$ as in [R2], because the common factor passes through the real point. If $`e_*\in\Sigma`$ and $`𝒱`$ is small in the direction of $`e`$, then $`R_p\equiv0`$ forces $`e=e_*`$. The conclusion is the same.

*The loss is real.* For $`v=\cos2\pi x+\cos2\pi y`$ and $`Q=(x-\frac12)^2-y^2-\frac e{2\pi^2}`$ one has $`Q\approx\frac e6\big((x-\frac12)^2+y^2\big)`$ on $`\{v=e\}`$ near $`(\frac12,0)`$. So the measure is of the order $`(\delta/|e|)^{1/2}`$ for $`Ce^2\le\delta\le c|e|`$, and it is not $`\le C\delta^{1/r}`$ uniformly in $`e`$ (take $`\delta=c|e|`$).

**(c) $`G`$ and Lemma S1.**
At a common point different lines have coprime equations, so $`G`$ is entire. In $`𝐞(x/2),𝐞(y/2)`$ it is a quotient of Laurent polynomials without poles on $`(ℂ\setminus\{0\})^2`$, hence a Laurent polynomial. The frequencies are in $`\frac12ℤ^2`$; half-integers do occur, for instance for $`v=\sin2\pi x+(1-\cos2\pi x)\cos2\pi y`$. In Lemma S1(i) a common factor would be $`L_\ell-n`$, and then $`(L_\ell-n)^{m_\ell+1}`$ would divide $`v-e_*`$, against $`𝗀_\ell\not\equiv0`$. In (ii) only $`|G|`$ has to be periodic, and this is true.

**(d) Lemma 9S.**
* Step 1: three visits contradict (T1), since $`\|n\omega_2\|\ge cN^{-3A}`$ and the left side is $`\le4N\cdot N^{-3A-2}`$. $`n`$ is an integer because the product of the three differences is even, and $`n\ne0`$ because $`a_\ell\tau\ne0`$. For the rotation already two visits contradict (N0).
* Step 2: the proof of Lemma 9 applies to $`G`$. $`N^{3\kappa}𝒟^{31}\le\frac12N^{4\kappa}`$ for large $`N`$.
* Step 3: $`2N^{C_8-C_7}\le N^{-\bar mC_9}`$, so one factor $`|\sin\pi L_\ell|`$ is $`\le N^{-C_9}`$.
* Step 4: $`\ell_2\ge cN^{-A-C_1C_7}`$ against $`\ell_2\le CN^{C_1C_7}N^{-A-2C_1C_7-1}`$.
* Order of the constants: $`C_9\to C_8\to C_7\to A_2\to C_*`$. They depend on $`v,T,\varepsilon`$ only, not on $`\lambda`$, $`N`$, $`e`$, $`z`$.

**(e) Case A.**
$`C_1c_5=5Mc_0^A`$, so $`r_y\le\eta_1\varrho_e^{C_1}`$ for $`b\ge1/\eta_1`$. The final inequality is $`\lambda^{-8Mc_0}\le3C_1\lambda^{5Mc_0-1/r_1}`$, and $`13Mc_0=\frac{13}{20r_1}<\frac1{r_1}`$. Correct.

**(f) Case B.**
* *(S.3).* A nonzero combination of at most $`n_v+1`$ exponentials with different real frequencies has only zeros of order $`\le n_v`$ (Vandermonde). So $`r_2=n_v`$ does not depend on $`j`$. $`C(j)`$ enters only into the threshold for $`\lambda`$, for $`|j|\le b(q_{\max})`$.
* *Lemma S2.* Correct; a second proof is in Section 6. The parameters $`\ell,\chi,\nu',\mu'`$, $`Y_0\bmod a_\ell`$ and the coefficients of $`\hat P(Y_0+Y,W)`$ run through a compact set, and $`F(Y_0+\cdot)`$ depends continuously on them because $`\Pi f`$ is entire.
* *Order of choice.* $`v,T,\varepsilon\to(M,r_1,C_1,r_G,r_2,r_F)\to c_5,c_6,c_7,c_2,c_0\to q_D\to q_{\max}=q_*\to\lambda`$. There is no circle; $`r_F`$ and $`r_2`$ do not depend on $`b`$.
* *B1.* $`|I_1|`$ and $`|I_2|`$ are at most $`C(q_{\max})\lambda^{-10Mc_0}`$, against $`|I_0|\ge\lambda^{-7Mc_0}`$.
* *B2.* For given $`k,\ell`$ there is one $`n`$, because $`z^{(k)}`$ is fixed and $`L_\ell(Z)-L_\ell(z^{(k)})`$ is small. At most $`b|ℒ|`$ pairs $`(k,\ell)`$ give (S.7).
* *B3.* (S.10) holds for all $`1\le|j|\le b`$, not only for $`k+j\in\Lambda'`$, so the comparison of $`v\circ T^{\pm1}-e`$ with $`h_{\pm1}`$ is justified. The Schur complement at $`\{k\}`$ is purely algebraic, so complex $`x`$ is allowed. $`𝖣^{-1}\Delta𝖣^{-1}`$ has zero diagonal, the entries $`(k-1,k+1)`$ vanish, and at an end of the block one term is missing ($`\chi=(1,0)`$ or $`(0,1)`$). $`\Lambda'`$ and $`k`$ are fixed, so $`\chi`$ does not depend on $`y`$. The errors are $`O(\lambda^{-4+3c_2})`$ and $`O(\lambda^{-2-c_7+3c_2})`$; after division by $`\rho_0\ge\lambda^{-2}`$ and by $`|𝗀|\ge\lambda^{-c_2}`$ one gets (S.11).
* *B4.* $`\kappa_Q\ge c\rho_0^{d/m}\ge c\lambda^{-2d}`$ is compensated by $`|Q^{(k)}|\le\lambda^{-2d-2}`$. The product over the roots of unity has $`W`$-degree $`\le d`$ and total degree $`\le dm`$.
* *Final inequality.* $`8Mc_0\le\frac{8c_7}{50r_F}<\frac{c_7}{5r_F}`$. Correct.

**(g) The critical configurations.**
* *$`\nu`$ and $`\lambda^{-2}`$ of the same size, $`\nu=0`$:* these are points of the compact set $`\max(|\nu'|,\mu')=1`$. Lemma S2 is uniform there, also where $`\nu'`$ and $`\mu'(\ldots)`$ nearly cancel.
* *No real root of $`L^m`$:* $`x`$ is complex at every place where it is needed: (D3), Lemma 10, Lemmas 13, 13S and S1, $`I_1`$, the bound $`|\sin\pi w|\ge2\,\mathrm{dist}(w,ℤ)`$ for complex $`w`$, (S.8), Lemma 3, $`L'\inℂ`$. Only $`y`$ is real, and it stays real under $`T^k`$ and in $`Y`$.
* *$`m>1`$:* the root $`L'`$ may change its branch with $`y`$; the product over the roots of unity makes this irrelevant.
* *Two lines of the same level crossing near the orbit:* there $`𝗀_\ell`$ vanishes for both lines, so these $`y`$ belong to $`I_2`$, whose measure is negligible. Two resonant sites in one block are excluded by $`|h_j|>\lambda^{-c_2}`$.

**(h) S.3.**
Correct. (a) is the chain of Proposition F in the coordinates $`z'`$. In (b) $`\deg Q=1`$, $`\|Q\|_{z_0'}=1`$, $`|ℰ|=|𝖬_{21}||𝒳|`$, and $`𝒳`$ is closed. In (c) $`N\lambda^{-10D}<2\lambda^{-5D-3}`$, and the rest of the proof of Proposition B needs only $`D\le D_2\le\sqrt N`$, C(N) and Lemma 11. The example $`\sin2\pi y\,(2+\cos2\pi x)`$ satisfies (N0)–(N2) and shows that the detour is necessary.

**(i) The conditions.** All are used, and I found no other condition that is used silently.

| Condition | Used in |
|---|---|
| (N0) | $`a_\ell\ne0`$: Lemma 8 at all levels, $`p_\ell(Y)`$, Lemma 9S Step 1. Arithmetic: Lemma 9S Step 1, and (T1), (T2) after the change of coordinates |
| (N1) | (S.3) for $`h_{j,\ell}`$, $`1\le\lvert j\rvert\le b`$, hence (S.9), (S.10) |
| $`𝗀_\ell`$ not constant | Lemma S2, $`\mu'=0`$ |
| $`v\circ T^{\pm1}`$ not constant on $`\ell`$ | Lemma S2, $`\chi=(1,0)`$, $`(0,1)`$, $`(1,1)`$ |
| $`v\circ T+v\circ T^{-1}\not\equiv2e_\ell`$ | Lemma S2, $`\chi=(1,1)`$ |

(N2) is exactly the condition that $`f`$ is not constant for all admissible $`(\nu',\mu',\chi)`$. If $`𝗀`$ is constant, take $`\mu'=0`$. If $`h_1\equiv c`$, take $`\chi=(1,0)`$ and $`\nu'=-\mu'/c`$. If $`h_1+h_{-1}\equiv0`$, take $`\chi=(1,1)`$ and $`\nu'=0`$. It is a condition of the method, and the text does not claim that it is necessary for the theorem.

*Attempts to break the lemmas.*
* Complex lines close to the real plane: $`v=(\cos2\pi x-\cosh2\pi\alpha)(2+\sin2\pi x\cos2\pi y)`$, $`Q=x^2+\alpha^2`$, $`\alpha>0`$ small. Here $`v`$ is constant and $`\ne0`$ on $`x=0`$ and on $`x=\frac12`$, $`v<0`$ on $`ℝ^2`$, so $`0\notin\Sigma\ne\emptyset`$, but $`v=0`$ on the complex lines $`x=\pm i\alpha`$. Lemma 13S would fail at $`e=0`$ if $`\eta_1\ge\alpha`$; but $`\eta_1`$ may depend on $`v`$, and $`r_{ℂ}`$ takes care of this.
* $`m=2,3`$; $`a_\ell=2`$; parallel and crossing lines of the same level; lines that are mapped to exceptional lines of another level.

None of them violates a lemma.

**(j) Literature.** I found no earlier proof of the result for $`\cos2\pi x\pm\cos2\pi y`$. No statement of the supplement is stronger than what is proved; only the summary "Settled" in S.4 does not repeat the condition $`\lambda\ge\lambda_0`$ (Finding 3).

* W. Liu, arXiv:2007.00578v1 (1 July 2020), read; of Anal. PDE 15 (2022), no. 8, I saw only the landing page. Two frequencies: exponent $`\frac1{8\kappa^2}-\varepsilon`$ (Corollary 3.5 with $`b=2`$) and $`\frac18-\varepsilon`$ for almost every $`\omega`$ (Corollary 3.6). Remark 4 attributes $`\frac13`$ for $`b=2`$ to Goldstein and Schlag. Skew-shift on $`𝕋^2`$: $`\frac1{32\kappa^2}-\varepsilon`$ (Theorem 3.15) and $`\frac1{18}-\varepsilon`$ for almost every $`\omega`$ (Corollary 3.17); before it, $`\frac1{24}`$ is attributed to Bourgain, Goldstein and Schlag. "Nonconstant on any line segment" occurs only for operators on $`ℤ^2`$ (Theorem 3.21, Corollary 3.22). So for $`\cos+\cos`$ these exponents were known, not $`1-\varepsilon`$.
* M. Goldstein, W. Schlag, preprint ESI 845, Proposition 10.2, read: every exponent $`<\frac13`$ for two frequencies where the Lyapunov exponent is positive. The version in Ann. of Math. 154 (2001) I have not read.
* M. Goldstein, W. Schlag, M. Voda, arXiv:1708.09711v1 (31 August 2017), read: $`\cos2\pi x+s\cos2\pi y`$ satisfies their genericity conditions only for $`s\ne0,\pm1`$. For $`s=\pm1`$ condition (iv) fails for shifts proportional to $`(\pm1,1)`$, i.e. because of the same lines. The paper has no modulus of continuity of the IDS.
* M. Powell, arXiv:2310.10472v1 (16 October 2023), Theorem 1.1, read: every Diophantine vector, exponent not specified.
* Y. Shi, Hexagon 2612.05306v3 (24 December 2026), abstract, Theorem and introduction read: for the rotation and a fixed Diophantine vector the density of states measure is absolutely continuous where the Lyapunov exponent is positive. This gives no modulus of continuity and does not contain Corollary 3 (nor conversely). The paper says that the author's own verification is still in progress.
* Bourgain, Goldstein, Schlag, Comm. Math. Phys. 220 (2001), 583–621, and Bourgain's book of 2005 are not openly accessible; not read. The only paper of Bourgain in J. Anal. Math. in 2007 that Crossref lists (101 (2007), 325–355) is on exponential sums. The paper meant is probably J. Anal. Math. 96 (2005), 313–355 (Lyapunov exponent for shifts on $`𝕋^d`$); not openly accessible, not read.
* Searches on 30 December 2026: arXiv API, Crossref, Semantic Scholar, and the titles of all 13920 works that Hexagon lists for September to December 2026. OpenAlex and zbMATH Open did not answer (errors 429 and 403). Nothing was found with an exponent above $`\frac1{18}`$ (skew-shift, $`v`$ on $`𝕋^2`$) or above $`\frac13`$ (two frequencies, large coupling). Recent Hölder results (e.g. arXiv:2603.07180v2, 2606.29154v1, 2009.08004v1) concern one phase variable.
* The two standard facts in Lemma 13S are quoted correctly: Demailly, version of 21 June 2012, Chapter II, Theorem (5.5), p. 103; Bierstone and Milman, Publ. Math. IHES 67 (1988), Theorem 6.4 and Remark 6.5, p. 34. Both read.

## 5. Findings

No finding concerns correctness. All of the following are optional.

1. **Theorem 3, dependence on $`T`$** (clarity). After Theorem 1, [R2] says that all constants depend on $`T`$ only through $`\tau,A,c_\omega`$. This is not inherited: $`C(j)`$ in (S.3) and the compactness argument in Lemma S2 are for fixed $`T`$. The supplement writes $`\lambda_0(v,T,\varepsilon)`$, so it is correct, but a reader may transfer the remark of [R2]. Suggested sentence after Theorem 3: "In contrast to the remark after Theorem 1 of [R2], $`\lambda_0`$ and $`C`$ depend here on $`T`$ itself, through $`C(j)`$ in (S.3) and through the compactness argument in Lemma S2."
2. **Proof of Lemma S2, notation.** In "$`\deg(FG)=\deg F+\deg G`$, and $`\deg F=0`$ iff $`F`$ is constant" the letters $`F,G`$ already denote other functions. Suggested: "$`\deg(h\tilde h)=\deg h+\deg\tilde h`$, and $`\deg h=0`$ iff $`h`$ is constant."
3. **S.4, "Settled".** Add "for $`\lambda\ge\lambda_0(v,T,\varepsilon)`$".
4. **(N1).** For given $`\varepsilon`$ only $`1\le|j|\le b(q_*)`$ is used. This could be a remark.
5. **Step B4.** "$`3c_2dm\le\frac3{80}`$" is true; the choice of the constants gives even $`\frac3{320}`$. No change needed.
6. **Lemma 9S, Step 1.** For $`\tau=0`$ there is at most one visit; "at most two" is correct for both models. No change needed.

## 6. A second derivation of the critical step

The most critical step is the statement that the curve of exact resonance near an exceptional line is not almost algebraic, uniformly in $`\nu`$ (Steps B3, B4 and Lemma S2). Here is a derivation that uses neither the inverse of $`H_{\Lambda'\setminus\{k\}}-E`$, nor growth of algebraic functions, nor degrees.

*1. The equation.* Let $`\Lambda'=[k-p,k+q]`$, $`p+q\ge1`$, and $`u_j=v(T^j(X,Y))-e`$, so $`|u_j|\ge\frac12\lambda^{-c_2}`$ for $`j\ne0`$ by (S.10). Put $`r_q=\frac1{\lambda u_q}`$ and $`r_j=\frac1{\lambda u_j-r_{j+1}}`$ for $`1\le j<q`$. By induction from the end of the block $`|r_j|\le4\lambda^{-1+c_2}`$. If $`(H_{\Lambda'}-E)\psi=0`$, then $`\psi(k+1)=-r_1\psi(k)`$, and in the same way $`\psi(k-1)=-r_{-1}\psi(k)`$. So $`E`$ is an eigenvalue iff $`\lambda u_0=\chi_+r_1+\chi_-r_{-1}`$. Since $`r_1-\frac1{\lambda u_1}=\frac{r_2}{\lambda u_1(\lambda u_1-r_2)}=O(\lambda^{-3+3c_2})`$,
```math
v(X,Y)-e=\lambda^{-2}\Big(\frac{\chi_+}{u_1}+\frac{\chi_-}{u_{-1}}\Big)+O(\lambda^{-4+3c_2}).
```
With $`v-e_*=L^mg_\ell`$, $`|u_{\pm1}-h_{\pm1}|\le C\lambda^{-c_7}`$ and $`L=\rho_0^{1/m}L'`$ this is $`L'^m=f(Y)+O(\lambda^{-c_7+4c_2})`$, i.e. (S.11).

*2. $`f`$ is not constant.* Suppose $`f\equiv h`$, i.e. $`\mu'\big(\frac{\chi_+}{h_1}+\frac{\chi_-}{h_{-1}}\big)=h𝗀-\nu'`$. The right side is entire. A nonconstant real trigonometric polynomial has a complex zero, because it is $`\zeta^{-n}`$ times a polynomial of degree $`2n\ge2`$ in $`\zeta=e^{2\pi iY/a}`$ with nonzero constant term.
* If $`\mu'=0`$, then $`h𝗀=\nu'=\pm1`$, so $`𝗀`$ is constant.
* If $`\chi=(1,0)`$, then $`1/h_1`$ is entire, so $`h_1`$ is constant. The case $`(0,1)`$ is the same.
* If $`\chi=(1,1)`$, then all poles of $`\frac1{h_1}+\frac1{h_{-1}}`$ cancel. So $`h_1`$ and $`h_{-1}`$ have the same zeros with the same multiplicities, hence $`h_{-1}=ch_1`$ with a real $`c\ne0`$. Then $`(1+\frac1c)/h_1`$ is entire, so $`c=-1`$ and $`h_1+h_{-1}\equiv0`$.

Each case contradicts (N2).

*3. A nonconstant periodic $`f`$ is not algebraic.* Let $`\hat P(Y,f(Y))\equiv0`$. As $`f(Y+pa)=f(Y)`$, we get $`\hat P(Y+pa,f(Y))=0`$ for all $`p\inℤ`$. So the polynomial $`\hat P(\cdot,f(Y))`$ vanishes identically, for every $`Y`$ that is not a pole. If $`\hat P\ne0`$, there are only finitely many $`W`$ with $`\hat P(\cdot,W)\equiv0`$. So $`f`$ takes finitely many values on a connected set and is constant, which is excluded by 2.

*4. Uniformity.* $`F=\Pi^{dm}\hat P(Y,f)`$ is entire and depends continuously on parameters in a compact set, and $`F\not\equiv0`$ for each of them. So $`\max_{r\le r_F}|F^{(r)}(Y_0)|\ge c`$, and Lemma 6 gives Lemma S2.

*5. From $`Q`$ to $`\hat P`$.* The inverse of the affine map $`(Y,L')\mapsto(Y,X)`$, $`X=(c'-b'Y+\rho_0^{1/m}L')/a`$, has norm $`\le C\rho_0^{-1/m}`$, so the largest coefficient of $`\tilde Q`$ is $`\ge c\rho_0^{d/m}\ge c\lambda^{-2d}`$, and $`|\hat Q(Y,L')|\le\lambda^{-1}`$. Put $`\hat P_0(Y,W)=\pm\mathrm{Res}_{L'}\big(\hat Q(Y,L'),L'^m-W\big)=\prod_{\vartheta^m=1}\hat Q(Y,\vartheta W^{1/m})`$. It is not $`0`$, because $`L'^m-W`$ is irreducible and does not divide $`\hat Q\ne0`$, which does not contain $`W`$. So $`|\hat P(Y,f(Y))|\le\lambda^{-c_7/5}`$ on a set of measure $`\ge\lambda^{-8Mc_0}`$, against 4, because $`8Mc_0<\frac{c_7}{5r_F}`$. $`\square`$

## 7. Tests

Numerical evidence is not proof. All scripts are in `checks/part-2s-audit`.

* `test_cor3.py` (computer algebra): all identities of the proof of Corollary 3 and the examples of S.3 and S.4.
* `test_B3.py` (60 digits): formula (S.11) for $`m=1,2,3`$, $`a_\ell=1,2`$, $`\tau=1,0,-2`$, all three $`\chi`$, $`\nu\in\{0,\pm\lambda^{-2},\pm7\lambda^{-2},\pm\lambda^{-1.2}\}`$, $`\lambda=10^4,10^6,10^8`$, all complex roots. The error decreases as predicted. In some rows it is still large for these $`\lambda`$ (up to 13 at $`\lambda=10^8`$, $`m=3`$, skew-shift). The reason is a sample point with $`|h_1|=2.3\cdot10^{-5}`$, which is excluded by (S.9) for these $`\lambda`$; with larger $`\lambda`$ (`test_large_lambda.py`) the error there falls like $`\lambda^{-2/3}`$, to $`6\cdot10^{-5}`$ at $`\lambda=10^{16}`$.
* `test_B4.py`, `test_B4_more.py`: on the exact resonance curve of a block of length 5 let $`\sigma_d`$ be the smallest size (smallest singular value) of a normalised polynomial of degree $`\le d`$. $`\sigma_d\rho_0^{-d/m}`$ stays the same for $`\lambda=10^5,10^7,10^9`$, or converges to a positive limit: $`\cos+\cos`$ in both models, $`m=1,2,3`$ with all branches, $`a_\ell=2`$, crossing lines, both ends of the block, $`\nu\in\{0,\pm\lambda^{-2},\pm\lambda^{-1}\}`$; $`d\le3`$ for $`\cos+\cos`$, $`d\le2`$ or $`d=1`$ for the other potentials. One row ($`a_\ell=2`$, skew-shift, $`d=2`$, $`\nu=\pm\lambda^{-1}`$) still decreases at $`\lambda=10^9`$; for larger $`\lambda`$ it converges to $`7.2666\cdot10^{-11}`$, the value for the rotation, as it must, because the limit curve is $`f=\pm1/𝗀`$ in both models (`test_large_lambda.py`). Control (`test_B4_control.py`): if (N2) fails, the same number tends to 0.
* `test_S2_uniform.py`: the linear map $`\hat P\mapsto F`$ for $`a=\pm1`$, both models, both lines, four frequencies, a grid of $`(\nu',\mu')`$ with both signs, degree $`\le3`$. The smallest singular value over the whole grid is $`5\cdot10^{-3}`$, $`1.5\cdot10^{-5}`$, $`4.9\cdot10^{-8}`$ for degree 1, 2, 3 (small, but far above the rounding error). Controls with (N2) violated give at most $`4\cdot10^{-16}`$.
* `test_exponents.py`: all inequalities between exponents in exact arithmetic for 200001 parameter values, no violation.
* `test_rest.py`: Fourier support of $`G`$ for six potentials; the resultant formula; $`\kappa_Q\ge c\rho_0^{d/m}`$; S.3(b) exactly for 2000 matrices in $`SL_2(ℤ)`$; visits to a line; the loss in Lemma 13S.
* `test_examples_report.py`: the two examples for Lemma 13S in this report (the size of the loss; complex lines close to the real plane).

## 8. Limits of this audit

* The verdicts are relative to [R2]. I read [R2] and found no contradiction in the parts that are used, but I give no verdict on it.
* Not read, because not openly accessible: see (j).
* No tracked file of the repository was changed; nothing was committed, pushed or posted.
