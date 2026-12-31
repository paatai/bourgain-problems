*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-1F.md`; the findings 1 to 6 and the changes in other files that Section 12 proposes are carried out in the published versions. sha256 of the original report: 767b72fa70b7c5892874b02a8552aaea706057939e90e1e27b9859db6bdd62fd.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of RESULT-1F.md (P156, supplement to the first part)

* Object: `RESULT-1F.md`, 47461 bytes, sha256 `ae77d3ccf27b36726d3410e9a8c98b1185607f6f4f717896759ec9c22bdc5b24` (checked).
* [R1]: the first version of `RESULT.md`, sha256 `fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434` (checked). The public `RESULT.md` is [R1] below a heading of 17 lines. So line $`n`$ of [R1] is line $`n+17`$ of the public version.
* I read the object and [R1] completely, several times. I derived every statement of F.2 to F.5 again, and also every lemma, proposition and theorem of [R1] (Sections 1 to 10).
* I have not looked at any earlier report on this text.

## 1. Result

**The part as a whole is VALID WITH MINOR FIXES.** Theorem 1F is proved, and I found no gap, neither in the object nor in [R1]. On the main point: [R1] uses $`\omega\notin F_v`$ only in part (1) of the proof of Lemma 13, and through it in (7.1), 7.5 and 7.6. So Section F.1 is right.

The fixes concern the remark after Lemma F5 and some wording in F.0, F.1 and F.6. No lemma and no proof has to be changed.

The step that I find most critical is the lower bound $`\|F^l_{\gamma,\pi}\|\ge c\,\varrho_l^L`$ in Lemma F5. Section 8 gives a second proof. It does not use Łojasiewicz's inequality, and it gives an explicit exponent $`L`$.

## 2. Verdicts

| Item | Verdict |
|---|---|
| Claim of F.1: [R1] uses $`\omega\notin F_v`$ only through Lemma 13, part (1) | VALID |
| Lemma F1 (i), (ii) | VALID |
| (F.1), (F.2) | VALID |
| Lemma F2 | VALID |
| Lemma F3 | VALID |
| Lemma F4 | VALID |
| (R1), (R2) | VALID |
| Lemma F5 | VALID |
| Remark after Lemma F5 | VALID WITH MINOR FIXES (finding 1) |
| Section F.4, choice of the constants | VALID |
| Proposition DF | VALID |
| Remark at the end of F.5 | VALID |
| Theorem 1F | VALID |
| Text of F.0, F.1, F.6 | VALID WITH MINOR FIXES (findings 2 to 5) |
| [R1]: each of Lemmas 1 to 5 and 7 to 17, Propositions A to G, Theorems 1 and 2 | VALID |
| [R1]: Lemma 6 | VALID WITH MINOR FIXES (finding 6; done in the public version) |
| **Part as a whole** | **VALID WITH MINOR FIXES** |

## 3. Findings

1. **Remark after Lemma F5, first sentence. Minor; the proof does not use it.** Two claims are too strong.
   * "For $`l=2,3`$ the exponent $`L=d`$ can also be obtained by scaling and compactness" is true for $`|\gamma|=1`$, but the lemma allows $`|\gamma|\le1`$. $`F^l_{\gamma,\pi}`$ is homogeneous of degree $`n`$ in $`\gamma`$ and of degree $`d`$ in $`\pi`$. If $`|\gamma|=|\pi|=\epsilon`$ and $`\varrho_l=\epsilon`$, then $`F^l=O(\epsilon^{d+n})`$. So for $`|\gamma|\le1`$ one needs at least $`L=d+1`$ for $`l=2`$ and $`L=d+M_*-1`$ for $`l=3`$.
     Proof for $`|\gamma|=1`$. For $`l=2`$ let $`a=|s|`$, $`b=\max(|t|,|\alpha|,|\beta|)`$, $`\gamma'_{ij}=\gamma_{ij}b^ja^{d-j}`$ and $`\pi'=(t/b,s/a,\alpha/b,\beta/b)`$. Then $`F^2_{\gamma,\pi}=F^2_{\gamma',\pi'}`$ and $`|\gamma'|\ge\varrho_2^d`$. For $`l=3`$ let $`n=M_*-1`$, $`\kappa^n=|s/\tau|`$, $`\gamma'_{ij}=\gamma_{ij}\kappa^j`$ and $`\pi'=(\tau/|\tau|,s/|s|)`$. Then $`|F^3_{\gamma,\pi}|=|\tau|^d|F^3_{\gamma',\pi'}|`$ and $`|\tau|^d|\gamma'|^n\ge\varrho_3^d`$. In both cases $`\pi'`$ stays in a compact set where part (1) of the proof applies, so $`\|F^l_{\gamma',\pi'}\|\ge c|\gamma'|^n`$ (with $`n=1`$ for $`l=2`$).
   * "Łojasiewicz's inequality is really needed for the first family only". It is not needed for the first family either, see Section 8.
   * *Corrected text:* "For $`l=2,3`$ and $`|\gamma|=1`$, the only case that is used below, the exponent $`L=d`$ can also be obtained by scaling and compactness. Łojasiewicz's inequality is used for the first family only, and there a direct argument with an explicit $`L`$ can replace it."
2. **F.0, first paragraph. Wording.** "energies near finitely many levels the second order term … is a constant". It is constant only at the exceptional points themselves. *Corrected text:* "For $`\omega\in F_v`$ the second order term of perturbation theory, on which the proof of [R1, Proposition D] is based, is constant at finitely many points $`x_*`$, and almost constant near them. There we use the terms of fourth order instead."
3. **F.1, list of places. Wording.** Section 0.3 of [R1] is missing in the list. Its last sentence ("this function is periodic and not constant, hence not algebraic") uses $`\omega\notin F_v`$. It only describes the idea, so nothing follows from this. *Corrected text:* "in the discussions in 0.2, 0.3, 10 and 11".
4. **F.6, item 2. Incomplete, not wrong.** The paper version of [R1] has a remark on uniformity (`rem:uniform`, tex line 1396): $`\lambda_0`$ and $`N_0`$ can be chosen uniformly for all ω in a compact set that does not meet $`F_v`$, with fixed constants in the Diophantine condition. A reference would help.
   The statement that the constants of [R1, Lemma 13] degenerate at $`F_v`$ is correct. For a proof take $`\zeta=x_*`$ and $`F=W^{d_3-1}(𝒩-c_*W)/\max(1,|c_*|)`$, which tends to $`0`$ with all derivatives as $`\omega\to\omega_*`$.
5. **F.6, item 4 and "Checks". Update.** An explicit $`L`$ is available (Section 8); the other constants stay non-effective. The sentence "It has not been checked by an external auditor" has to be changed after the audits. F.6 cites the report `referee/REF_F_C.md` twice, and this file is not in the folder that I received. A published version has to contain it, or the two references have to go.
6. **[R1, Lemma 6], used in Lemmas F4 and F5.** It needs $`\eta_0\le\frac12`$ (correction 9 in the heading of the public version). This is harmless here, since $`\eta_0`$ and $`\eta_4`$ may be decreased. A reference to the corrected version is enough.

## 4. Special care (a): where [R1] uses ω

My own list, made from the text of [R1] line by line:

| Place in [R1] | What is used |
|---|---|
| 3.1 | fixes a Diophantine $`\omega\notin F_v`$; $`A_1=2A+4`$ |
| Lemma 9 | Diophantine: $`\lVert\frac P2\omega\rVert\ge c_\omega(\frac P2)^{-A}`$ with an integer $`1\le\frac P2\le B^3`$ |
| Lemma 10, Proposition A | only through Lemma 9 |
| Lemmas 11, 12, Propositions B, C | only $`T^j(x,y)=(x+t_j,y+j\omega)`$ with $`t_j`$ real and affine in $`y`$ |
| **Lemma 13, part (1)** | **$`\omega\notin F_v`$**; parts (2), (3), (4) only through (1) |
| (7.1), last line of 7.5, last paragraph of 7.6 | $`r_0`$, $`\rho_2`$, and the statement of Lemma 13 |
| 7.3, 7.4, rest of 7.5 | only Lemma 10 |
| (8.5), Lemma 16 | Diophantine |
| rest of Section 8, 9.1 | nothing |
| 9.2 | ω is irrational (Weyl sums) |
| Section 10 | nothing; Proposition G holds for all ω |

There is no hidden use. Proposition DF has the same quantifiers as Proposition D: $`q_D`$ does not depend on $`q_{\max}`$ or $`\lambda`$. So 9.1 can use it in the same way.

**7.3 to 7.5 with the constants of F.4.** Everything goes through:

* *Circle.* $`4M^2\lambda^{-4c_0}<\frac12\lambda^{-3c_0}`$. On it $`|v(x_k)-e|\ge C_R^{-1}\lambda^{-4Mc_0}-C_v\lambda^{-5Mc_0}\ge\lambda^{-5Mc_0}\ge\lambda^{-1/4}`$, because $`5Mc_0\le\frac14`$.
* *Smallness of $`Q`$.* $`n\le2M^2`$ and $`M_R=2M^2m`$ give $`|Q|\le\lambda^{-M_R/n}\le\lambda^{-m}`$. Here the new $`m`$ enters.
* *Claim for $`R(y)`$.* With $`q_D^2\ge100M_R/c_0`$ the exponent is $`\frac{q^3c_0}{8M_R}-\frac{c_0}2\ge12.5q-\frac12\ge3q`$. $`q_D`$ is chosen after $`M_R`$ and $`c_0`$.
* *Measure.* $`|I_0|=\frac12b^{-1}\lambda^{-5Mc_0-c_0}\ge\lambda^{-7Mc_0}`$. As $`c_2=20M^2c_0`$, $`|𝒳|\le Cb^2\lambda^{-20Mc_0}\le\frac12|I_0|`$. There are at most $`2M^2`$ choices of $`(k,\zeta)`$, so $`|ℰ_2|\ge|I_0|/(4M^2)\ge\lambda^{-8Mc_0}`$.
* *(7.3), (7.5), (7.6)* need $`c_2\le\frac12`$ and $`c_2\le\frac1{8M}`$. Both are in (F.6). Moreover $`|\mathrm{Im}\,\zeta|\le2\lambda^{-3c_0}+\lambda^{-1/M}\le\rho_*`$.
* $`𝒟`$ is compact, since $`I_0\setminus𝒳`$ is compact and the other conditions are closed.
* $`\Lambda'`$ is fixed in 7.3, before $`k`$, and $`|\Lambda'|\ge\sqrt b\ge4`$. An interval with at least 4 elements that contains $`k-1,k,k+1`$ contains $`k+2`$ or $`k-2`$.

**The other parts of [R1].** Theorem 1F also needs Propositions A, B, C, E, F and Section 9 for $`\omega\in F_v`$, so I derived them again, line by line. The points that I consider critical there are correct:

* *Proposition A.* At $`x_1`$ one has $`|v(x_k)-e|\ge\lambda^{-4Mc_0}=\lambda^{-1/4}`$ for $`k\in V_0`$, so $`|\varphi|\ge1`$. Lemma 5 gives radii $`\le\lambda^{-c_0(N^\beta-12M)/(48M)}`$.
* *Proposition B.* With $`H=6N^{\varepsilon'}DD_1`$ the exponent of the radii is $`\frac{N^\beta}{8H}-\frac12\ge N^{\sigma+\varepsilon'}`$.
* *Proposition C.* $`n\le2D_1|V|\le q^{1/4}`$, so $`|Q(y,\zeta_i(y))|\le\lambda^{-q^{3/2}}`$ for one $`i`$. The new triple has the properties (D1), (D2), (D3) at the scale $`q'=6D_1`$, and the degree does not grow.
* *Lemma 14.* The recursion for $`\xi^{(r)}`$ and the number of pairs are right. Points where a leading coefficient or a discriminant vanishes are put into $`I_{exc}`$.
* *Proposition E.* $`\kappa e_2(n_1)\ge0.36\,d_1^4\ge\sum w(\alpha)+1`$; in 8.5 $`\kappa\frac{n_2-1}2\ge9d_1`$ against $`2d_1`$; $`\deg B_2\le4d_1^2=d`$. The constructed triple in Lemma 16 is a $`q`$-datum.
* *Proposition F.* The chain $`q_{i+1}=\Phi(q_i)`$ ends in $`[q_D,q_*)`$, and all scales that are used lie in $`[N_0,N)`$.
* *Lemma 17 and Theorem 1.* The energy $`E`$ is fixed before $`L\to\infty`$, and the set of bad points is closed. So equidistribution can be used.

## 5. Special care (b): Lemma F1

**(i)** $`h_{Y,Y'}`$ is holomorphic near the closed strip, so an accumulation point on the boundary of the strip causes no problem. If $`𝒵/ℤ`$ were infinite, all $`h_{Y,Y'}`$ would vanish, and (0.1) would be constant for every real $`x_*`$. By (10.1) every $`2x_*+\omega`$ would lie in $`𝒮_v`$. But $`𝒮_v`$ is finite. I checked the proof of this in Proposition G: $`𝒢`$ is a closed group; if it is infinite, it is $`𝕋`$, and then $`v'=p(v)`$, which is impossible for a nonconstant periodic real $`v`$.

**(ii)** The set of admissible $`(\chi,\zeta)`$ is closed, and compact modulo $`ℤ`$. Let $`\chi=(1,1)`$. A point $`\zeta\in𝒵`$ with $`|\mathrm{Im}\,\zeta|\le\rho_*`$ is real, so its distance to $`𝒵\capℝ`$ is $`0<\eta`$, and it is excluded. This covers the complex $`\zeta`$ near the axis. Parts (3) and (4) of the proof of Lemma 13 use neither the value $`d_3=d(3M+1)`$ nor part (1).

## 6. Special care (c): the four functions and their independence

**Own derivation of (F.2).** Put $`p_j=v(x_{k+j})-e`$ and $`q_j=v(x_{k-j})-e`$. The resonance equation is exactly
```math
\lambda^2(v(X)-e)=\cfrac1{p_1-\cfrac\mu{p_2-\cfrac\mu{p_3-\cdots}}}+\cfrac1{q_1-\cfrac\mu{q_2-\cfrac\mu{q_3-\cdots}}}=\frac1{p_1}+\frac1{q_1}+\mu\Big(\frac1{p_1^2p_2}+\frac1{q_1^2q_2}\Big)+O(\mu^2).
```
At $`(x_*,e_*)`$ we have $`p_1=f`$, $`q_1=g`$, $`p_2=f_2`$, $`q_2=g_2`$. Since $`g'(Y)=-v'(x_*-Y+\omega)`$ and $`f'/f^2+g'/g^2=0`$, the derivatives of the right side are
```math
\partial_\xi:\ -\frac{f'}{f^2}+\frac{g'}{g^2}=-\frac{2f'}{f^2},\qquad\partial_\nu:\ \frac1{f^2}+\frac1{g^2},\qquad\partial_\mu:\ \frac1{f^2f_2}+\frac1{g^2g_2}.
```
Multiplication by $`\Psi_0=fgf_2g_2`$ and $`g=uf`$ give (F.2). If a second neighbour is missing, its term and its factor are absent. So Lemma F3 is right for all three $`\iota`$.

**Lemma F2.** The proof in the text is complete. I checked its step (2) also in another way. Divide $`\sum\beta_i\Psi_i=0`$ by $`\Psi_0`$. Let $`\iota_+=1`$, and let $`Y_1`$ be a zero of $`f_2`$ that is not a zero of $`g_2`$. Let $`f`$ have the order $`a\ge0`$ and $`f_2`$ the order $`b\ge1`$ at $`Y_1`$. Then $`\frac1{f^2f_2}`$ has a pole of order $`2a+b`$. The other terms have poles of order at most $`\max(a+1,2a)`$ if $`a\ge1`$, and no pole if $`a=0`$. So $`\beta_3=0`$. If $`\iota_+=0`$, a zero of $`g_2`$ does the same.

*Special cases:*

* *Complex $`\beta_i`$.* $`f'=p(f)`$ with a complex polynomial $`p`$ still has unique solutions, and $`f`$ is real and periodic.
* *$`c_*=0`$.* Then $`u=-1`$, and the last step reads $`\beta_0w^2+2\beta_2\equiv0`$.
* *Smaller period of $`v`$.* $`ℒ`$ is used only as a $`ℤ`$-invariant set that is finite modulo $`ℤ`$.
* *Order of the point $`x_*`$.* It is not used.
* *$`\omega=-2x_*`$, $`\omega=-2x_*+\frac12`$.* Only the irrationality of ω is used, in the step $`ℒ=ℒ+3\omega`$.

## 7. Special care (d): Lemmas F4 and F5

**Lemma F4.**

* $`𝒞`$ is given by closed conditions in the compact set $`[0,\min(1,\frac{\rho_v}2)]\times\Theta`$. The number $`d_3`$ does not occur, so $`\eta_2`$ does not depend on $`d_3`$.
* The limit $`A=0`$ belongs to the parameter set. There Lemma F2 gives $`\theta=0\notin\Theta`$.
* If $`W_\iota(A\theta;\cdot)\equiv0`$, then $`(A,\theta)\in𝒞`$. So this is excluded for $`A\le\eta_2`$.
* Another exceptional point $`x_*'`$ near $`x_*`$ causes no problem. The parameters $`(\xi,\nu,\mu)=(x_*'-x_*,\,v(x_*')-e_*,\,0)`$ give a constant quotient, so they belong to $`𝒞`$ and have $`A>\eta_2`$.

**Lemma F5.**

* (R1) and (R2) hold for formal degrees also when leading coefficients vanish. (R1) is an identity of polynomials, and both sides of (R2) are polynomials in the $`Q_j`$.
* The leading coefficients of $`𝔈^l`$ are $`\tau\Psi_0`$, $`-s\Psi_1`$, $`\tau\Psi_0`$. If $`\varrho_l>0`$, they vanish only on a discrete set, and (R2) is used only outside this set. For $`l=1`$ this needs $`M_*\ge2`$, which is assumed.
* Part (1) is correct, including the case that the common zero is $`w=0`$.
* $`𝒱`$ has finite dimension: the degree in $`Y`$ is at most $`dn`$, and the degree in $`(\Psi_0,\dots,\Psi_3)`$ is $`d`$.
* $`𝖲`$ is a real polynomial in $`(\mathrm{Re}\,\gamma,\mathrm{Im}\,\gamma,\pi)`$. $`\varrho_l`$ is continuous and semialgebraic, the set is compact, and $`𝖲^{-1}(0)\subset\varrho_l^{-1}(0)`$ by part (1). These are the hypotheses of the quoted theorem.
* I read the theorem in the source (Bierstone and Milman, Theorem 6.4, p. 34). It is quoted correctly.
* $`L,r_2,\eta_4,C_2`$ depend on $`v,\omega,d`$ only, not on $`d_3`$ or $`m`$.

## 8. Second derivation of the critical step

(F.20) uses Lemma F5 with $`|\gamma|=1`$. Here is a proof of the lower bound without Łojasiewicz's inequality. $`C,c>0`$ depend on $`v,\omega,d`$ only.

**Claim.** *Let $`n=M_*,\ 1,\ M_*-1`$ for $`l=1,2,3`$, where $`M_*\ge2`$ if $`l\ne2`$. Let $`|\gamma|=1`$, $`|\pi|\le1`$, $`\varrho=\varrho_l(\gamma,\pi)>0`$, $`F=F^l_{\gamma,\pi}`$ and $`\sigma=\|F\|`$. Then $`\sigma\ge c\,\varrho^{L_l}`$ with*
```math
L_1=d(M_*+1)^2,\qquad L_2=3d,\qquad L_3=d\big(1+M_*(M_*-1)\big).
```

*Proof.* I write $`𝔈`$ for $`𝔈^l_\pi`$.

1. All norms on $`𝒱`$ are equivalent, so $`|F(Y)|\le C\sigma`$ for $`0\le Y\le nd+1`$.
2. $`\Psi_0,\Psi_1\not\equiv0`$ by Lemma F2. Choose $`\kappa>0`$ such that $`G=\{Y\in[0,1]:|\Psi_0|\ge\kappa,\ |\Psi_1|\ge\kappa\}`$ has measure at least $`\frac12`$. Let $`Y\in G`$. The coefficient of $`\xi^n`$ in $`𝔈(\cdot,Y)`$ has modulus at least $`\kappa\varrho`$. Let $`\xi_1,\dots,\xi_n`$ be the zeros of $`𝔈(\cdot,Y)`$. By periodicity they are also the zeros of $`𝔈(\cdot,Y+p)`$ for $`p\inℤ`$. So (R2) gives

   $`\displaystyle (\kappa\varrho)^d\prod_{i=1}^n|Q_\gamma(Y+p,\xi_i)|\le|F(Y+p)|\le C\sigma\qquad(p=0,1,\dots,nd).`$
3. For each of these $`nd+1`$ values of $`p`$ one factor is at most $`(C\sigma(\kappa\varrho)^{-d})^{1/n}`$. So there is one zero $`\xi_i`$, $`i=i(Y)`$, for which this holds for at least $`d+1`$ values of $`p`$. Write $`Q_\gamma(Y',\xi)=\sum_hq_h(\xi)Y'^h`$ with $`q_h(\xi)=\sum_j\gamma_{hj}\xi^j`$. Interpolation at these $`d+1`$ points gives $`|q_h(\xi_i)|\le\delta_2:=C(\sigma\varrho^{-d})^{1/n}`$ for all $`h`$.
4. Fix $`h`$ with $`\max_j|\gamma_{hj}|=1`$. It does not depend on $`Y`$. Let $`w_1,\dots,w_D`$, $`D\le d`$, be the zeros of $`q_h`$, and $`a_h`$ its leading coefficient. The coefficients of $`\prod_g\frac{\xi-w_g}{\max(1,|w_g|)}`$ are at most $`2^D`$. So $`|a_h|\prod_g\max(1,|w_g|)\ge2^{-d}`$, and

   $`\displaystyle |q_h(\xi)|\ge2^{-d}\prod_{g=1}^D\frac{|\xi-w_g|}{\max(1,|w_g|)}\qquad(\xi\inℂ).`$

   If $`4^d\delta_2\ge1`$, then $`\sigma\ge c\varrho^d`$ and the claim holds. This covers $`D=0`$, where $`1=|q_h(\xi_i)|\le\delta_2`$. Otherwise there is $`g=g(Y)`$ with $`|\xi_i-w_g|\le\delta_3\max(1,|w_g|)`$, where $`\delta_3:=(2^d\delta_2)^{1/d}<\frac12`$.
5. By Cauchy's bound $`|\xi_i|\le C/\varrho`$, hence $`|w_g|\le C/\varrho`$. On the segment from $`\xi_i`$ to $`w_g`$ we have $`|\partial_\xi𝔈|\le C\varrho^{-(n-1)}`$. So $`|𝔈(w_g,Y)|\le\delta_4:=C\delta_3\varrho^{-n}`$.
6. The numbers $`w_1,\dots,w_D`$ do not depend on $`Y`$. So there is one of them, $`w`$, for which $`|𝔈(w,Y)|\le\delta_4`$ on a set of $`Y\in G`$ of measure at least $`\frac1{2d}`$. Write $`𝔈(w,\cdot)=\sum_ib_i\Psi_i`$. Then $`\max|b_i|\le C\delta_4`$. Otherwise compactness would give coefficients with $`\max|b_i|=1`$ and $`\sum b_i\Psi_i=0`$ on a set of positive measure. By analyticity this would hold everywhere, in contradiction to Lemma F2.
7. *$`l=1`$:* $`b=(\tau w^{M_*}+t,\,-sw,\,-\alpha,\,-\beta)`$. As $`|s|\ge\varrho`$, $`|w|\le C\delta_4/\varrho`$. If this bound is at most 1, then $`|t|,|\alpha|,|\beta|\le C\delta_4/\varrho`$, so $`\varrho\le C\delta_4/\varrho`$. In both cases $`\varrho^2\le C\delta_4`$.
   *$`l=2`$:* $`b=(t,\,-sw,\,-\alpha,\,-\beta)`$ gives $`\varrho\le C\delta_4`$.
   *$`l=3`$:* $`b=(\tau w^n,\,-s,\,0,\,0)`$ gives $`\varrho\le|s|\le C\delta_4`$.
8. We have $`\delta_4=C(\sigma\varrho^{-d})^{1/(nd)}\varrho^{-n}`$. So $`\sigma\ge c\,\varrho^{d+nd(n+2)}=c\,\varrho^{d(n+1)^2}`$ for $`l=1`$, and $`\sigma\ge c\,\varrho^{d+nd(n+1)}`$ for $`l=2,3`$. $`\square`$

*Consequences.* For $`0<|\gamma|\le1`$ the homogeneity in $`\gamma`$ and $`\varrho_l(\gamma/|\gamma|,\pi)\ge\varrho_l(\gamma,\pi)`$ give the exponent $`L_l+n`$. With part (2) of the proof in the text this proves the whole Lemma F5 with $`L=d(M+1)^2+M`$. Sections F.4 and F.5 then work without any change. The exponent is not sharp; I did not try to improve it.

## 9. Special care (e): the order of the constants

There is no circle. The order is
```math
(\rho_*,\eta_2)\to(\rho_3,\kappa_3,\eta_3)\to(L,r_2,\eta_4)\to(c_{12},c_{11},c_{10},c_9)\to(J,d_3,m,M_R)\to(r_0,r_1)\to(c_0,c_2)\to q_D\to\lambda.
```
A circle was possible at two places:

* $`r_0`$ depends on $`\eta_3`$ and $`d_3`$, and $`\eta_3`$ depends on $`\eta_2`$. But $`\eta_2`$ does not depend on $`d_3`$.
* $`d_3`$ depends on $`c_9`$, and $`c_9`$ depends on $`L`$. But $`L`$ and $`r_2`$ depend on $`d`$, not on $`d_3`$.

(F.6) contains (7.1) for the new $`d_3`$ and $`r_0`$. No constant depends on $`e`$, $`z_0`$ or $`Q`$, and only $`\lambda`$ depends on $`q_{\max}`$.

## 10. Special care (f): Section F.5

**Step 1.** The Taylor remainder is at most $`C\lambda^{2-(J+1)/M}\le C\lambda^{-1}`$. The dimension count is $`d_3^2+d<(d_3+1)^2`$. The exponent in the identity is $`2d_3+1-m=-2d_3-2`$. Correct.

**Step 2.** The error in (F.11) is
```math
\frac{\mu^2(1+o(1))}{p_1^2p_2^2p_3}+\frac{\mu^2(1+o(1))}{q_1^2q_2^2q_3}.
```
Here $`p_3,q_3`$ belong to $`k\pm3`$, and a term is absent if $`\Lambda'`$ ends before. Each term has five small denominators, each of modulus at least $`\lambda^{-c_2}`$. So the error $`O(\lambda^{-4+5c_2})`$ in (F.11) is right, and this exponent cannot be improved in general. The Neumann series converges uniformly in the length of the block.

There are $`i_1+1\le1+2\log_2\lambda\le4\log\lambda`$ dyadic classes, so $`|ℰ_3|\ge\lambda^{-9Mc_0}`$. $`A`$ is constant on the chosen class. $`A\le\eta_2`$ uses $`C_v\ge1`$, which holds by definition. $`\frac12\le\max_j|\theta_j|\le1`$ is correct in all cases.

**Step 3.**

* *Rouché.* $`|\nu+\mu c_*|\le C_v\eta_3+\mu|c_*|\le\frac12\kappa_3`$. The $`\xi_j`$ are the zeros of $`v_*-\nu-\mu c_*`$, and nothing is assumed about the size of $`\nu`$ compared with $`|\xi|^{M_*}`$. So a large $`\nu`$ is covered. Multiple zeros are covered too, since only the lower bound by the product is used.
* *Distance.* $`\prod_j|\xi-\xi_j|\le C\mu A\lambda^{4c_2}\le C\lambda^{4c_2-c_9}A^{M_*}`$ and $`4c_2\le c_9/25`$ give the claim.
* *(F.15).* Replacing $`\theta`$ by $`\bar\theta`$ in a quotient with two denominators $`\ge\frac18\lambda^{-4c_2}`$ costs $`\lambda^{8c_2-c_9/(2M)}`$. Correct.
* *Elimination.* $`J\ge10M/c_9`$ gives the remainder $`\lambda^{4-(J+1)c_9/(2M)}\le\lambda^{-1}`$. The coefficients are at most $`C\lambda^{4d_3}`$, and $`4d_3+1-m=-2`$. Finally $`(4d_3+8)c_2\le12d_3c_2\le\frac{12c_9}{100M}\le\frac{c_9}{4M}`$.
* *End.* $`\bar\theta\in\Theta`$ and $`A\le\eta_2`$, so Lemma F4 applies. (F.14) and $`10Mc_0\le\frac{c_9}{8Mr_1}`$ give the contradiction.

**Step 4.** (F.16) to (F.20) are correct. $`K_1\ge c(2+b)^{-d}A^d\ge\lambda^{-2d-1}`$, and $`m\ge2d+3`$ gives (F.19). In (F.18) the equation is multiplied by $`W_\iota`$, so no small denominator remains. The four cases are defined by $`\kappa_0`$ and $`|\tau|`$ alone and are exhaustive. In cases (3) and (4) $`\hat\mu<1`$ and $`|\hat\nu|<1`$ force $`A=A'`$ and $`i\ge1`$, so $`|\hat\xi|\ge\frac12`$ and the division by $`\hat\xi`$ is allowed.

| Case | $`\varrho_l\ge`$ | Needed | Holds because |
|---|---|---|---|
| (1) | $`\lambda^{-c_{11}-2c_9}`$ | $`L(c_{11}+2c_9)\le\frac12c_{12}`$ | the left side is $`(\frac14+\frac1{32L^2})c_{12}`$ |
| (2) | $`\lambda^{-c_{10}-2c_9}`$ | $`L(c_{10}+2c_9)\le\frac12c_{11}`$ | the left side is $`(\frac14+\frac1{8L})c_{11}`$ |
| (3) | $`\lambda^{-2c_9}`$ | $`2Lc_9\le\frac12c_{10}`$ | equality |
| (4) | not used | $`9Mc_0<c_9/r_2`$ | (F.6) |

* *$`M_*=2`$.* $`A<\lambda^{-2+c_9}`$, so $`\hat\mu>\lambda^{-c_9}`$, and $`|\tau|\ge|a_*|`$. Only case (1) occurs.
* *$`M_*\ge3`$.* All four cases have to be considered. Case (3) is typical at the energy with $`\lambda^2\nu+c_*=0`$: there $`t_0=0`$, $`A`$ has the order $`\lambda^{-2/(M_*-1)}`$ and $`\tau`$ the order 1.
* *$`e=e_*`$ exactly.* Then $`\nu=0`$ and $`t_0=-c_*/A`$. If $`c_*\ne0`$, (F.17) contradicts $`A\le\lambda^{-1/M}`$, so Regime II is empty. If $`c_*=0`$, then $`\kappa_0=\hat\mu`$, and the four cases apply as written.

## 11. Special care (g): tests

These are tests, not proof. I wrote my own scripts, with 60 to 190 digits. The 12 potentials have $`M_*=1,\dots,5`$, $`c_*=0`$ and $`c_*\ne0`$. Two have the period $`\frac12`$ with $`\omega=-2x_*+\frac12`$, one is odd about a point $`p\ne0`$, and one is not a trigonometric polynomial. The potential $`\sin2\pi x+\frac45\sin4\pi x`$ with $`\omega=-2x_*`$ is among them.

* **t1.** (F.1), (F.2) and Lemma F3 hold up to errors of at most $`2\cdot10^{-30}`$, also at a zero of $`\Psi_0`$ and for the derivative in the imaginary direction of $`\xi`$. With $`\Psi_0,\dots,\Psi_3`$ normalised in $`L^2`$, the smallest singular value of the system is between 0.32 and 0.61.
* **t2.** For all $`M_*`$ exact resonances in blocks with $`\iota=(1,1),(1,0),(0,1)`$ and $`\lambda=10^3,10^5,10^7`$, the error in (F.11) divided by the term predicted in Section 10 tends to 1. The errors in (F.13) and (F.18) have the claimed size.
* **t3.** All inequalities between exponents hold for 24860 sets of parameters, in exact rational arithmetic.
* **t4.** On the exact resonance curves over a window of length 0.03 in $`Y`$ (the variable $`y`$ is scaled to $`[-1,1]`$) I computed the smallest singular value $`\lambda^{-m'}`$ of the matrix of the monomials $`y^i\xi^j`$, $`i+j\le d`$, for $`d=1,2,3`$, at $`\nu=-\mu c_*`$ and at $`\nu=-\mu c_*+0.83\lambda^{-a}`$ with nine values of $`a`$ from 0.5 to 4. For $`\lambda=10^5,10^8,10^{11}`$ the number $`m'`$ stays bounded. At $`\lambda=10^{11}`$ it is at most 4.3, 8.7, 13.2 for $`M_*=1`$, and at most 2.2, 4.5, 6.9 for $`M_*\ge2`$. So at none of these energies are the curves close to algebraic curves of degree $`d`$. For $`M_*=1`$ the value $`4d`$ is expected: near $`e_*`$ the curve has a distance of order $`\lambda^{-4}`$ from a line. This is why $`m`$ has to be larger than in [R1].
* **t5.** The largest observed exponents of $`\|F^l\|`$ in terms of $`\varrho_l`$ are $`d(2-\frac1{M_*})`$ for $`l=1`$ (up to 10% more for $`M_*=4`$), and between $`d`$ and $`1.3d`$ for $`l=2,3`$ ($`M_*=2,3,4`$, $`d=1,2,3`$). All are below the bounds of Section 8. This agrees with the statement in F.6 that for $`l=1`$ the exponent is at least $`d(2-\frac1{M_*})`$.
* **t6.** In Regime I the distance to the nearest $`\xi_j`$ and the error in (F.15) have the claimed size, and $`\hat r`$ is not close to a constant.
* **t8.** The arithmetic of Lemmas 9 and 14, of Propositions A, B, C and of 8.3 to 8.5 in [R1] holds (exact arithmetic; (6.1) in floating point).
* The authors' scripts `check1` to `check5`, run again, give the same output. The numbers quoted in F.6 agree with it.

## 12. Special care (h): F.6, and what has to be changed elsewhere

No sentence of F.6 claims more than is proved. "Settled" is right, and item 3 describes (N1) and (N2) of `RESULT-2S.md` correctly. Findings 4 and 5 are additions.

**[R1], if Theorem 1F is accepted** (in the public `RESULT.md` add 17 to the line number):

| Line | Sentence | Change |
|---|---|---|
| 18 | "So for the cosine no Diophantine ω is excluded." | add: by `RESULT-1F.md` none is excluded for any $`v`$ |
| 22 | Theorem 1, "let $`\omega\notin F_v`$ be Diophantine" | "let ω be Diophantine", with a reference to `RESULT-1F.md` for $`\omega\in F_v`$ |
| 25 | "for $`v=\cos(2\pi x)`$ this holds for every Diophantine ω"; "for all Diophantine $`\omega\notin F_v`$" | for every $`v`$ and every Diophantine ω |
| 29 | Theorem 2, "In the situation of Theorem 1" | no change of the words; it now includes $`\omega\in F_v`$ |
| 36 | "this function is periodic and not constant" | add: for $`\omega\in F_v`$ terms of fourth order are needed |
| 93 | "Fix $`v`$, a Diophantine $`\omega\notin F_v`$" | delete "$`\notin F_v`$" here and assume it in Section 7 |
| 145 | "Only Proposition D uses $`\omega\notin F_v`$." | "Only the proof of Proposition D in Section 7 uses $`\omega\notin F_v`$; for $`\omega\in F_v`$ see Proposition DF." |
| 246, 248, 256–260, 307, 321 | Lemma 13, choice of constants, use of $`\rho_2`$ and $`r_0`$ | stay, for $`\omega\notin F_v`$ |
| 492 | "one would have to go to higher order in $`\lambda^{-1}`$. I have not done this." | refer to `RESULT-1F.md` |
| 499 | "outside the finite set $`F_v`$" | delete |
| 505 | item 3, "$`\omega\in F_v`$. Only Proposition D is missing" | delete |
| 507 | "Lemmas 8 and 13 use compactness" | add Lemmas F1, F4 and F5 |
| 513 | "(iii) the base lemma (Proposition D) with the set $`F_v`$" | add Proposition DF |

The heading of the public version needs one more item that points to `RESULT-1F.md`. Its item 7 can stay. Section 10 stays, because Lemma F1 uses the finiteness of $`𝒮_v`$.

**Other files of the repository** (`main`, line numbers of the commit `ebaff03c` of 30 December 2026):

* *Paper* `papers/p156-skew-shift-integrated-density-of-states.tex`. To be changed: lines 78 (abstract), 122 and 143 (theorems), 128, 154–158 ("For $`\omega\in F_v`$ our theorems say nothing. We do not know if they are true in this case"), 189 (open question), 210, 425, 531, 842, 852, 877, 1546 (`rem:higher`). Lines 130 and 1396 (uniformity on compact sets that do not meet $`F_v`$) stay true.
* *Problem sheet* `problems/p156-…/problem.tex`, lines 87 and 89. The same phrase, "every Diophantine frequency outside a finite set $`F_v`$", is in `problems.yaml` (line 1892), `scripts/target_pages.py` (line 16) and `README.md` (lines 34 and 229).
* `RESULT-2.md`, line 584: "[R1] applies if $`a\omega\notin F_u`$". With Theorem 1F it applies for every Diophantine ω.
* `project_status.yaml`, line 67, does not mention the exception. As it stands, it is correct only with Theorem 1F.

## 13. Sources read

* The object, [R1], and the parts of `RESULT-2S.md` to which F.6 refers. For Section 12 also the public `RESULT.md`, `RESULT-2.md` (line 584) and the paper version.
* E. Bierstone, P. D. Milman, *Semianalytic and subanalytic sets*, Publ. Math. IHÉS 67 (1988), 5–42, Theorem 6.4, p. 34 (Numdam).
* F.0 uses Baker's theorem for an example only. I know it, but did not look it up again.

The scripts and logs of the tests are in `checks/part-1f-audit`.
