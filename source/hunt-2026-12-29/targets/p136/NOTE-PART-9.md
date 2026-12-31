# Part 9. The KdV equation with an analytic Hamiltonian perturbation of size $`\varepsilon`$: a change of the actions which does not tend to $`0`$, for solutions which are bounded in all Sobolev spaces

**The perturbation in this part is constructed for this purpose and is not local. The part is about the KdV equation; Kuksin's Problems 7.5 and 7.6, which are about local perturbations of this equation, stay open.**

*Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing the text, audited it. The first auditor examined Sections 47 and 48 and the subsections 51.1 to 51.4 (`AUDIT-PART-9-A.md`). This auditor took Lemma 49.1 and Proposition 50.1 as given and found no error and no gap; the five findings are optional and concern a classical fact on analytic functions which the text used without saying it, one more open case, the order of two reasons in comment 5, a pointer, and the wording on the problem sheet. The second auditor examined Sections 49 and 50 and the subsections 51.5 to 51.7, and 51.3 as second reader (`AUDIT-PART-9-B.md`). This auditor found no error and no gap; the four remarks are optional and concern the wording, the program `check9.py` and one more open question. Both auditors took the statements which are quoted from Parts 6 and 8, and the theorems from the literature, as given. After the audits the following was changed. Comment 3 of Section 47 now says why the construction cannot give data which are bounded in a space of analytic functions; in comment 5 the decisive reason stands first; 51.7 names two more open questions; and a few half sentences were added (Section 48, item 4; the proof of Lemma 49.1; 51.3; 51.6). A sentence on an example of Part 8 is taken out of comment 4, because this example was taken out of Part 8. No theorem, no exponent and no constant was changed. Before the audits two more AI agents read the first version for the author, and one of them also read the corrected version; they found no error and no gap, and their corrections were carried out before the audits. There is no independent second proof of the text as a whole, and no blind reconstruction was made. But the reports contain second derivations of two critical steps: the first one of Lemma 34.4(b) with weights (item 3 of Section 48), with a better dependence on the weights; the second one of Step 6 of Section 50, by a contour integral in the place of the inverse function. The second report also computes the cubic part of $`V_3`$ by hand, as a test of the formulas behind Section 50. These derivations were not audited, and they do not make a second proof of Theorem 17. The audit reports refer to the audited version (37941 bytes, sha256 `b40372fbfef4964c89dc1f56cc55134a3335051adf177f20c27e223b7353d1c8`). Theorem 17 and Corollary 17.1 are also proved in the paper `papers/p136-drift-of-actions-non-local-perturbations.pdf` (Theorem 1 and Corollary 2 there). The text is not refereed, and no human has checked it.*

(Supplement to Part 8. The sections have the numbers 47 to 51, the formulas the numbers (47.x) to (51.x). Used are: from Part 6 (`NOTE-PART-6.md`, and `NOTE-PART-6-2.md`, which contains Section 34) the notation of 33.1, 33.2 and 35.1, Section 34, the formula (35.4), and the arguments of 35.3, 36.6 and 36.8; from Part 8 (`NOTE-PART-8.md`, and `NOTE-PART-8-2.md`, which contains Section 44) Corollary 16.1, the comments in 42.2, and Sections 43 to 45. The rest is proved here, by hand.)

**What is shown.** As in Part 8, only the KdV equation on the circle and only one special perturbation are treated: a functional $`F`$ which is constructed for this purpose, by explicit formulas in the Birkhoff coordinates, and which is not local. Nothing is proved in this part for local perturbations $`\varepsilon\,\partial_xf(x,u)`$ (see Part 10B, `NOTE-PART-10B.md`); Kuksin's Problems 7.5 and 7.6 are not decided. The solutions in Theorem 16 depend on an index $`p`$, and they are bounded independently of $`\varepsilon`$ only in $`H^{p'}`$ with $`p'<p+\frac12`$. Here we show the same, for another functional $`F`$ and with the somewhat larger bound (47.1) for the time, with solutions which stay for all small $`\varepsilon`$ in one compact subset of $`C^\infty(𝕋)`$. So the instability is not caused by a lack of smoothness of the data in the scale of the spaces $`H^p`$. (For an abstract Hamiltonian system with a strictly convex integrable part, which does not come from KdV, the loss of stability for times $`\varepsilon^{-1-b}`$ is proved by another method in `INDEPENDENT-PROOF-LOSS-OF-STABILITY.md`.) For data which are bounded in a space of analytic functions nothing is proved (Section 47, comment 3). As in Part 8 the solutions are small, and their initial values depend on $`\varepsilon`$; they converge for $`\varepsilon\to0`$.

The proof is that of Part 8 with three changes. The cells of the chain get longer and longer, and the vectors $`D_j`$ annihilate polynomials of a degree which tends to infinity with $`j`$. In the estimate of the differences of the frequencies the modes are divided in another way (Step 6 of Section 50). And the variational proposition is used in a version with the kinetic energy $`\frac12\sum_k𝖼_kP_k^2`$ with different numbers $`𝖼_k\ge1`$ (Proposition 48.1).

## 47. Result

**Theorem 17.** *There are a function $`F:H^0\toℝ`$ with the properties* (F1), (F2) *of Theorem 12 and numbers $`\kappa_*\in(0,1)`$ and $`C_p`$ $`(p=0,1,2,\dots)`$ such that the following holds for every $`0<\kappa\le\kappa_*`$. There are a compact set $`𝒦_\kappa\subset C^\infty(𝕋)`$ with*
```math
\|u\|_p\le C_p\,\kappa^{1/2}\qquad(u\in𝒦_\kappa,\ p=0,1,2,\dots),
```
*a function $`u_0^*\in𝒦_\kappa`$ and $`\varepsilon_0=\varepsilon_0(\kappa)>0`$, and for every $`0<\varepsilon\le\varepsilon_0`$ there are a number*
```math
0< T_\varepsilon\le\varepsilon^{-1}\exp\big((\log\tfrac1\varepsilon)^{2/3}\big)\qquad(47.1)
```
*and a solution $`u^\varepsilon\in C^\infty([0,T_\varepsilon]\times𝕋)`$ of (33.2) with*

* (i) *$`u^\varepsilon(t)\in𝒦_\kappa`$ for $`0\le t\le T_\varepsilon`$, and $`u^\varepsilon(0)\to u_0^*`$ in $`C^\infty(𝕋)`$ as $`\varepsilon\to0`$;*
* (ii) *$`|I_n(u^\varepsilon(T_\varepsilon))-I_n(u^\varepsilon(0))|\ge0.6\,\kappa`$ for $`n=129,131,133,\dots,255`$;*
* (iii) *$`𝒥_2(u^\varepsilon(T_\varepsilon))-𝒥_2(u^\varepsilon(0))\le-\kappa^2`$.*

$`F`$ depends neither on $`\varepsilon`$ nor on $`\kappa`$. The set $`𝒦_\kappa`$ depends only on $`\kappa`$. In $`C([0,T],H^2)`$ the solution of (33.2) with given initial value is unique (36.8).

**Corollary 17.1.** *Let $`F`$ be the functional of Theorem 17, let $`b>0`$, and let $`𝒰`$ be a neighbourhood of $`0`$ in the space of the functions in $`C^\infty(𝕋)`$ with mean value $`0`$. There are a compact set $`𝒦\subset𝒰`$ and $`\delta,\varepsilon_1>0`$ such that for every $`0<\varepsilon\le\varepsilon_1`$ there is a solution $`u\in C^\infty([0,T]\times𝕋)`$ of (33.2) with $`T\le\varepsilon^{-1-b}`$, $`u(t)\in𝒦`$ for $`0\le t\le T`$, and*
```math
|𝒥_2(u(T))-𝒥_2(u(0))|\ge\delta,\qquad|I_n(u(T))-I_n(u(0))|\ge\delta\quad(n=129,131,\dots,255).
```

*Proof.* $`𝒰`$ contains a set $`\{\|u\|_p<R\}`$. Choose $`\kappa\le\min(\kappa_*,\frac12)`$ with $`C_p\kappa^{1/2}<R`$, $`𝒦=𝒦_\kappa`$ and $`\delta=\kappa^2`$. For small $`\varepsilon`$ we have $`(\log\frac1\varepsilon)^{2/3}\le b\log\frac1\varepsilon`$. $`\square`$

*Comments.*

1. *Comparison with Theorem 16.* Corollary 17.1 contains Corollary 16.1, with the modes $`129,131,\dots,255`$ in the place of $`𝒩_p`$ and with another functional. In Theorem 16 the bound for the time is smaller, $`\varepsilon^{-1}(\log\frac1\varepsilon)^{C(p)}`$. Theorem 17 treats the question which was left aside in 42.2, comment 4, and in 46.2, item 2.
2. *Meaning.* A stability theorem for all analytic functionals $`F`$, that is, for the class of equation (4.1) of [HK], and for times $`\varepsilon^{-1-b}`$, which is uniform for data in bounded subsets of $`C^\infty(𝕋)`$ (sets which are bounded in every $`H^p`$), is impossible for $`𝒥_2`$ and for the actions, even in the sense of $`o(1)`$. The functional of Theorem 17 is a counterexample, in every neighbourhood of $`0`$. This is the analogue of Theorem 14 (Benjamin–Ono equation) for KdV.
3. *Analytic data.* For fixed $`\varepsilon`$ only finitely many actions of $`u^\varepsilon(t)`$ are different from $`0`$. But the bounds which are uniform in $`\varepsilon`$ decrease only like $`\exp(-c(\log n)^2)`$, that is, faster than every power of $`n`$, but not exponentially, and infinitely many actions of $`u_0^*`$ are really of this size. We do not know whether there are such solutions which are bounded, uniformly in $`\varepsilon`$, in a space of analytic functions. The present construction does not give them. If the initial values $`u^\varepsilon(0)`$ were bounded, for a sequence $`\varepsilon\to0`$, in a space of functions which are analytic in a fixed strip, then $`u_0^*`$ would be analytic. But the actions of a real analytic function decrease exponentially; this is classical (decay of the gap lengths of an analytic potential). We have not opened a source for it. If all modes of $`D_j`$ are $`\le N`$, then the bound $`\Xi_j`$ in Section 50 for the influence of the lower modes is at least $`\exp(-C(\log N)^2)`$, for every choice of the number $`r_j`$, and in the proof the actions of the modes of $`D_j`$ must not be smaller than this bound. So they cannot decrease like $`e^{-cn}`$.
4. *What is not covered.* The comments 2, 3 and 5 to 7 of 42.2 hold here, too, with one change in comment 3: the time (47.1) is optimal only up to the factor $`\exp((\log\frac1\varepsilon)^{2/3})`$, which is larger than every power of $`\log\frac1\varepsilon`$, but smaller than $`\varepsilon^{-b}`$ for every $`b>0`$ and small $`\varepsilon`$. In particular $`F`$ is not local: the part of lowest degree of $`F`$ at $`u=0`$ is $`-\sum I_{b_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}\circ d\Psi(0)`$ with the sum over all $`j`$ with $`|S(Y_{j+1})|=64`$, and the argument of 42.2, comment 6, applies.
5. *Stability near tori with a fixed finite set of open gaps.* G. Huang [H, Theorem 2.2 and Corollary 7.5] considers solutions of the perturbed KdV equation which start near such a torus. Let $`r_0`$ be the initial size of the Birkhoff coordinates of the other modes, in a weighted norm. He assumes that $`F`$ is analytic in a suitable sense, and that the solutions exist up to the time $`T_0/\varepsilon`$ and are bounded there in a Sobolev norm of higher order. Then he proves for small $`r_0`$ and $`\varepsilon`$ and for $`0\le t\le T_0/\varepsilon`$ that the actions change, in a weighted $`\ell^1`$ norm, at most by $`C(r_0^2+\varepsilon^{2\delta})`$, for every $`\delta\in(0,\frac14)`$. $`C`$ depends, among other things, on $`\delta`$, on $`T_0`$ and on the set of the open gaps. He verifies the hypotheses for example for $`F(u)=\int f(x,u)dx`$ with $`f`$ smooth in $`x`$ and analytic in $`u`$, for smooth initial values which are bounded in that Sobolev norm, if $`r_0`$ and $`\varepsilon`$ are small. This does not contradict Theorem 17. The times in our construction satisfy $`\varepsilon T_\varepsilon\to\infty`$ (51.4), so $`T_\varepsilon>T_0/\varepsilon`$ for every fixed $`T_0`$ and all small $`\varepsilon`$; up to the time $`T_0/\varepsilon`$ the actions of $`u^\varepsilon`$ change only by $`o(1)`$ (see 51.7). Moreover, the initial values converge to a function with infinitely many open gaps. So for every fixed finite set of open gaps $`r_0`$ does not tend to $`0`$, and neither does the bound. There are results for longer times in [H], too; for general $`F`$ they give times $`T`$ with $`\varepsilon T\to\infty`$ only if $`r_0\to0`$ as $`\varepsilon\to0`$ (Theorems 6.2 and 6.4, Corollaries 6.5 and 7.6). Section 1.3 of [H] also reports a statement of S. Kuksin from joint work with T. Kappeler (*Three theorems on perturbed KdV*, 2008, Theorem 2; we have seen only the abstract of this paper): for local perturbations, and for initial values with a small $`L^2`$ norm and with $`I_j=0`$ for $`j>n`$, where $`n`$ is fixed, the actions change by $`o(1)`$ up to the time $`\varepsilon^{-1}`$, and even up to $`\varepsilon^{-a}`$ with some $`a>1`$. This does not contradict Theorem 17 either: $`F`$ is not local, and the number of the open gaps of $`u^\varepsilon(0)`$ tends to infinity as $`\varepsilon\to0`$.

---

## 48. The variational proposition with weights

We use the notation of 34.1: $`m\ge1`$, $`K=m+2`$, $`n=2m+3`$, the points $`X=(d_0,\dots,d_m,y_0,\dots,y_{m+1})`$ and $`P`$, the forms (34.1), a Hamiltonian $`𝖧=𝗁(P)-V(P,X)`$ of the form (34.2), the numbers $`\Lambda,𝗎,𝗐,c_*,c_1,c_2`$, the vectors $`v_i`$ and $`N=2^{m-1}`$. (The constants $`c_1,c_2`$ of Section 34 are not the weights $`𝖼_1,𝖼_2`$ below, and the radius $`r_1`$ of Section 34 is not one of the numbers $`r_j`$ in (49.1).)

*Weights.* Let $`𝖼_0=1`$ and $`1\le𝖼_j\le𝖢`$ for $`0\le j\le m+1`$. For the indices $`k=d_j`$ and $`k=y_j`$ we put $`𝖼_k=𝖼_j`$. Let
```math
|P|_{𝖼}^2=\sum_k𝖼_kP_k^2,\qquad|X|_{𝖼*}^2=\sum_k𝖼_k^{-1}X_k^2,\qquad K_{𝖼}=𝖢^{1/2}K .
```
We replace the hypotheses (A2)–(A4) by the following ones, for all $`(P,X)`$ and $`\pi\inℝ^n`$:

* (A2') $`\big|𝖧-\frac12|P|_{𝖼}^2\big|\le\frac1{100}`$, $`\ \big|\partial_P𝖧-(𝖼_kP_k)_k\big|_{𝖼*}\le\frac1{100}`$, $`\ \big|\pi\cdot\partial_P^2𝖧\,\pi-|\pi|_{𝖼}^2\big|\le\frac1{100}|\pi|_{𝖼}^2`$;
* (A3') $`|\partial_PV|_{𝖼*}^2\le10^{-4}V`$;
* (A4') the inequalities (A4) with $`K_{𝖼}`$ in place of $`K`$.

As in 34.1 let $`P_i`$ be the point of $`\{𝗁\le\frac12\}`$ at which $`P\cdot v_i`$ is maximal; $`\nabla𝗁(P_i)=\mu_iv_i`$.

**Proposition 48.1.** *Assume (A1), (A2'), (A3'), (A4'). Then $`0.70\le\mu_i\le1.02`$, and there are numbers $`0=\tau_0<\tau_1<\dots<\tau_{N+1}=\sigma_1\le4\pi4^m`$ and a solution $`(P,X):[0,\sigma_1]\toℝ^n\timesℝ^n`$ of (34.3) with $`𝖧=\frac12`$, $`X(0)=0`$ and*
```math
|P(\sigma)-P_i|_{𝖼}\le\delta_*:=13\,(K\Lambda\sqrt{𝗐})^{1/3}\qquad\text{for }\tau_i\le\sigma\le\tau_{i+1},\ 0\le i\le N .\qquad(48.1)
```

*Proof.* The maps $`P\mapsto(𝖼_k^{1/2}P_k)_k`$ and $`X\mapsto(𝖼_k^{-1/2}X_k)_k`$ are isometries from the norms $`|\cdot|_{𝖼}`$ and $`|\cdot|_{𝖼*}`$ to the Euclidean norm. They preserve the pairing $`P\cdot X`$ and the form of the equations (34.3). After this change of the variables (A2'), (A3') are (A2), (A3). We follow the proof in Section 34. All lengths and angles are now those of the norms $`|\cdot|_{𝖼}`$ (for $`P`$) and $`|\cdot|_{𝖼*}`$ (for $`X`$); the forms (34.1), the coordinates $`z,e,y`$, the maximum norms $`|e|_\infty,|y|_\infty`$, the sets $`𝒢`$ and the lattice points $`g_i`$ are those of the original coordinates. We list all places in which the norms of concrete vectors or forms are used.

1. *(D2), (D3).* Since $`𝖼_k\ge1`$, $`𝖼_0=1`$ and $`d_0(v_i)=1`$, we have $`1\le|v_i|_{𝖼*}\le1.385`$ and $`|v_i-v_{i-1}|_{𝖼*}\le K^{1/2}2^{-m}`$. So 34.2 holds without changes, including the bounds for $`\mu_i`$, (34.6), (34.7) and Lemma 34.3.
2. *The set $`𝒢`$.* $`|\xi|_{𝖼*}\le|\xi|\le\frac15K^{1/2}`$ for $`\xi\in𝒢`$. We now take $`r_1^2=\frac{c_2}{5000K_{𝖼}^5\Lambda}`$.
3. *Norms of the forms.* The norms of $`e_j`$, $`A_j`$ and $`B_j`$ with respect to $`|\cdot|_{𝖼*}`$ are at most $`(𝖼_j+4𝖼_{j+1})^{1/2}\le(5𝖢)^{1/2}`$ (for $`j<m`$), $`𝖢^{1/2}`$ (for $`e_m`$), and $`(3𝖢)^{1/2}`$. They were $`\sqrt5`$, $`1`$ and $`\sqrt3`$. This changes Lemma 34.4 as follows.
   * (a) becomes $`ℐ_i(\gamma)\ge\frac1{40\,𝖢}\sqrt{𝗎}\,|e|_\infty^2`$. (In the proof $`\sqrt5`$ is replaced by $`(5𝖢)^{1/2}`$.)
   * (b) becomes $`ℐ_i(\gamma)\ge c_1K_{𝖼}^{-4}\sqrt{𝗐}\,|y|_\infty^4`$ if $`|y|_\infty\ge2K|e|_\infty`$. In the proof $`\delta=(6𝖢\eta)^{1/2}`$, and (34.11) becomes $`\min(|a|,|b|)\le80\,𝖢^{1/2}\eta^{1/4}`$: in the first case $`\min(|a|,|b|)\le(6000\,𝖢\eta)^{1/2}`$, and the second case is unchanged. The descent from $`j=m`$ to $`j=0`$ gives $`|y|_\infty\le160K𝖢^{1/2}\eta^{1/4}=160K_{𝖼}\eta^{1/4}`$.
   * (c) holds with $`K_{𝖼}^{-4}`$ in place of $`K^{-4}`$. If $`|e|_\infty`$ is large, (a) is used: $`\frac1{40𝖢}\ge c_2K_{𝖼}^{-4}`$ and $`\frac{r_1^2}{40\,𝖢}\ge c_1K_{𝖼}^{-4}r_1^4`$. Otherwise (b) is used; $`\frac1{10}\ge2Kr_e`$ by (A4').
4. *Lemma 34.5* holds without changes, because $`|\xi_e|_{𝖼*}\le|\xi_e|`$ and $`|\xi_y|_{𝖼*}\le|\xi_y|`$. The length $`𝗅=2\pi2^m|v_i|_{𝖼*}`$ is at least $`4L_1`$ by item 1 and (A4').
5. *Lemma 34.6* holds without changes. In the proof $`|P'|_{𝖼}=|\partial_XV|_{𝖼}\le9\,𝖢^{1/2}K\Lambda𝗎=9K_{𝖼}\Lambda𝗎\le1`$. In the last step the component $`d_0`$ is used; as $`𝖼_{d_0}=1`$, its modulus is at most the norm, so $`(P_i)_{d_0}\ge\mu_i-0.01`$ and $`\frac d{d\sigma}z\ge P_{d_0}-0.01`$ as before.
6. *Step 1 in 34.6.* The old sum is at least $`\frac1{50}\cdot2\,[c_2K_{𝖼}^{-4}+(n_b-1)c_1K_{𝖼}^{-4}r_1^4]\sqrt{𝗐}`$, the new one at most $`100K\Lambda r_1^2\sqrt{𝗐}\le\frac{c_2}{50}K_{𝖼}^{-4}\sqrt{𝗐}`$, and the linear terms are at least $`-0.21\,n_bK2^{-m}\ge-0.21\,n_bK_{𝖼}2^{-m}`$. With (A4') the difference is positive, by the same numbers as before with $`K_{𝖼}`$ in place of $`K`$. Step 2 and the conclusion are unchanged. The curve starts at $`g_0+\xi_0=0`$, so $`X(0)=0`$. $`\square`$

---

## 49. The functional

### 49.1 Numbers

For $`j\ge0`$ let $`\lambda_j=\log_2(j+1)`$ and
```math
r_j=\max\big(5,\lfloor\tfrac12\lambda_j\rfloor\big),\quad\beta_j=2^{r_j+1},\quad L_j=2\beta_j+1,\quad s_j=\sum_{i< j}L_i,\quad𝖼_j=\frac{\beta_j}{64},\quad\rho_j=2^{-\lambda_j^2/8}.\qquad(49.1)
```
For $`j\le4094`$ we have $`r_j=5`$, $`\beta_j=64`$, $`L_j=129`$, $`𝖼_j=1`$; these are the numbers of the chain $`\nu=0`$ in Part 8. We use the following facts.

* (N1) $`(j+1)^{1/2}\le\beta_j\le64(j+1)^{1/2}`$, $`\ 1\le𝖼_j\le(j+1)^{1/2}`$, $`\ L_{j+1}\le2L_j`$, $`\ 129\,j\le s_j\le129\,j^{3/2}`$, and $`s_i\le\frac ijs_j`$ for $`1\le i\le j`$ (because $`L_i`$ does not decrease).
* (N2) $`\rho_0=1`$, $`\rho_j`$ is decreasing, $`\rho_j\ge2^{-j}`$ (since $`\log_2(j+1)\le2\sqrt j`$), and $`\sum_j(j+1)^q\rho_j<\infty`$ for every $`q`$.
* (N3) *Let $`j\ge1`$, $`\theta=\frac1{4\lambda_j}`$, and let $`j'\ge0`$ satisfy $`s_{j'+1}>(1-\theta)s_j`$. Then $`\rho_{j'}\le2\rho_j`$.*

*Proof of (N3).* We may assume $`j'<j`$. By (N1) $`\frac{j'+1}j\ge\frac{s_{j'+1}}{s_j}>1-\theta`$. Hence $`\lambda_j-\lambda_{j'}\le\log_2\frac{j+1}j+\log_2\frac1{1-\theta}\le\frac2j+2\theta`$ (we have $`\theta\le\frac14`$), and $`\lambda_j^2-\lambda_{j'}^2\le2\lambda_j(\lambda_j-\lambda_{j'})\le\frac{4\lambda_j}j+4\theta\lambda_j\le5`$. So $`\rho_{j'}/\rho_j\le2^{5/8}`$. $`\square`$

### 49.2 Cells, $`𝖯`$ and $`F`$

We use only the odd modes $`n(i)=2i+1`$, $`i\ge0`$. For $`j\ge0`$ let
```math
D_j=2\sum_{a=0}^{\beta_j-1}\tau_a𝟏_{n(s_j+a)},\qquad Y_j=2\sum_{a=0}^{\beta_j-1}\tau_a𝟏_{n(s_j+\beta_j+a)},\qquad b_j=n(s_j+2\beta_j).\qquad(49.2)
```
The $`j`$-th block $`S(D_j)\cup S(Y_j)\cup\{b_j\}=\{n(i):s_j\le i<s_{j+1}\}`$ has $`L_j`$ modes $`n`$, with $`2s_j+1\le n\le2s_{j+1}-1`$. For an odd $`n`$ let $`j(n)`$ be the number of its block. By Lemma 43.1(a)
```math
\sum_nn^k(D_j)_n=\sum_nn^k(Y_j)_n=0\quad(0\le k\le r_j;\ r_j\ge5),\qquad|D_j|^2=|Y_j|^2=4\beta_j=256\,𝖼_j.\qquad(49.3)
```
Let $`F=𝖯\circ\Psi`$ with
```math
𝖯(v)=-\sum_{j\ge0}\Big\{\mathrm{Re}\,\zeta^{D_j-2D_{j+1}}+I_{b_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}+R_j(v)\Big\},\qquad(49.4)
```
where $`R_j`$ is given by (35.4) with the present vectors. (43.6) holds with these vectors.

**Lemma 49.1.** *$`𝖯`$ is a real analytic function on $`h^0`$, bounded on bounded sets. For every real $`p\ge0`$ the vector field $`𝖷_{𝖯}`$ is a real analytic map from $`h^p`$ to $`h^p`$, and it is bounded on bounded sets. $`𝖯`$ is invariant under $`\varphi_n\mapsto\varphi_n+\alpha+n\beta`$ $`(\alpha,\beta\inℝ)`$. So $`F`$ has the properties* (F1), (F2).

*Proof.* We consider complex sequences $`v`$ with $`|v|_0\le R`$; $`|\zeta_n|,|\bar\zeta_n|\le|v|_{(n)}\le R(2\pi n)^{-1/2}`$. The $`j`$-th term in (49.4) is a sum of at most $`12`$ monomials with coefficients of modulus $`\le1`$. Each monomial is a product of at least $`2\beta_{j+1}+2\ge130`$ factors $`\zeta_n,\bar\zeta_n`$ with modes $`n`$ of the blocks $`j`$ and $`j+1`$, and each mode occurs at most four times. Only the modes $`n<R^2`$ can have $`|v|_{(n)}>1`$; there are less than $`R^2`$ of them, each occurs at most four times, and $`|v|_{(n)}\le R`$. So every product of some of the factors is bounded by $`M_R:=(1+R)^{4R^2}`$. Every single factor is bounded by $`R(j+1)^{-1/2}`$, since $`n\ge2s_j+1\ge j+1`$. Hence the $`j`$-th term is bounded by $`12M_RR^4(j+1)^{-2}`$, and its derivative with respect to $`v_{\pm n}`$ is bounded by $`CM_RR^2(j+1)^{-1}\max|v|_{(n')}`$ with the maximum over the modes $`n'`$ of the blocks $`j`$ and $`j+1`$: from the at least $`129`$ remaining factors one is estimated by the maximum, two others by $`R(j+1)^{-1/2}`$, and the rest by $`M_R`$. By (N1) $`n\le Cn'`$ for modes $`n,n'`$ in the same block or in neighbouring blocks, and each $`n'`$ occurs for at most $`L_{j-1}+L_j+L_{j+1}\le C(j+1)^{1/2}`$ modes $`n`$, if $`n'`$ is in the block $`j`$. Only the terms $`j=j(n)`$ and $`j=j(n)-1`$ of (49.4) contain the mode $`n`$. So
```math
|𝖷_{𝖯}(v)|_p^2\le C(p,R)\sum_{n'}(j(n')+1)^{-2+\frac12}(2\pi n')^{2p+1}|v|_{(n')}^2\le C(p,R)|v|_p^2 ,
```
and the sums over $`j`$ converge uniformly on bounded sets of the complex spaces. This gives the first two claims. The last ones follow from (49.3) with $`k=0,1`$ and from 35.3, as in Part 8. $`\square`$

*Invariant subspaces.* For $`m\ge1`$ let $`E=\bigcup_{j\le m}S(D_j)\cup\bigcup_{j\le m+1}S(Y_j)\cup\{b_m\}`$. As in 43.3, $`h_E`$ is invariant for the Hamiltonian $`H_K(I)+\varepsilon𝖯(v)`$, and on $`h_E`$ (43.8) holds with $`a_\nu=1`$ and the present vectors.

---

## 50. Differences of the frequencies

**Proposition 50.1.** *There are absolute constants $`\kappa_1>0`$ and $`C_1`$ such that for all $`m\ge1`$, $`0<\kappa\le\kappa_1`$ and all $`I`$ with $`0<I_n\le9\kappa\rho_{j(n)}`$ for $`n\in E`$ and $`I_n=0`$ for* $`n\notin E`$
```math
|D_j\cdot\partial V_3(I)|\le C_1\beta_j\,\kappa^{3/2}\rho_j\ (0\le j\le m),\qquad|Y_j\cdot\partial V_3(I)|\le C_1\beta_j\,\kappa^{3/2}\rho_j\ (0\le j\le m+1),\qquad(50.1)
```
*and (44.26) holds with an absolute constant for all $`u`$ with the actions $`I`$.*

*Proof.* $`C`$ denotes absolute constants, and "$`\kappa`$ small" means smaller than a suitable absolute constant. We go through 44.5.

*Steps 1 to 4* hold with absolute constants: they use only
```math
\sum_n(2\pi n)^qI_n\le C_q\kappa\quad(q\ge0),\qquad\sum_nI_n^{3/2}\le C\kappa^{3/2},
```
which follows from (N1) and (N2). In Step 1 we take $`\|u\|_2\le C\kappa^{1/2}`$. So we have (44.18)–(44.22) and
```math
r_n+\tfrac34I_n=\langle G_{(n)}\rangle_n+O(\kappa^{3/2}\rho_{j(n)})\qquad(n\in E).\qquad(50.2)
```

*Step 5 (blocks $`j<j_1`$).* Let $`j_1`$ be an absolute constant, which is chosen in Step 6. For $`j<j_1`$ we have $`\rho_j\ge\rho_{j_1}`$, and $`|G_{(n)}|\le C\kappa^{3/2}`$ on $`g_n`$. So (44.5) and (50.2) give (50.1) with a constant which depends on $`j_1`$.

*Step 6 (blocks $`j\ge j_1`$).* Let $`S=D_j`$ or $`S=Y_j`$. The support of $`S`$ consists of the modes $`n=N+2a`$, $`0\le a<\beta_j`$, with $`N\ge2s_j+1>258j`$. Let $`\theta=\frac1{4\lambda_j}`$. Then $`\theta N\ge\frac{64j}{\lambda_j}`$, and if $`j_1`$ is large enough, then $`\theta N\ge10`$ and $`2\beta_j\le0.4\,\theta N`$. We divide $`\pm E`$ into the sets $`E_<`$ of all $`k`$ with $`|k|<(1-\theta)N`$ and $`E_\ge`$ of all $`k`$ with $`|k|\ge(1-\theta)N`$, and define $`q,w_<,G_<`$ with this $`E_<`$ as in 44.5. Let
```math
𝒟=\{|z-\pi N|<0.8\,\pi\theta N\},\qquad𝒟'=\{|x-\pi N|<0.6\,\pi\theta N\}.
```
The intervals $`g_k`$, $`k\in E_<`$, have a distance $`\ge0.2\pi\theta N-0.1\ge\frac12\theta N\ge5`$ from $`𝒟`$. So $`q,q',q''`$ are bounded in $`𝒟`$ by $`C\kappa`$ and $`G_<,G_<',G_<''`$ by $`C\kappa^{3/2}`$. For small $`\kappa`$ we have $`|q|\le\frac1{20}`$, $`|q'|\le\frac12`$ in $`𝒟`$. By Rouché's theorem on the circle $`|z-\pi N|=0.7\pi\theta N`$ the equation $`w_<(z)=x`$ has for $`x\in𝒟'`$ exactly one solution $`z=\psi(x)`$ in the disc bounded by this circle; $`\psi`$ is analytic in $`𝒟'`$ and $`|\psi'|\le2`$.

*The other modes.* Let $`k\in E_\ge`$, and let $`j'`$ be the block of $`|k|`$. Then $`2s_{j'+1}>|k|\ge(1-\theta)N>(1-\theta)2s_j`$. By (N3) $`\rho_{j'}\le2\rho_j`$, so $`I_k\le18\kappa\rho_j`$. As in 44.5 the contributions of these $`k\ne n`$ to $`W_{(n)}`$ and $`G_{(n)}`$ on $`g_n`$, $`n\in\,\mathrm{supp}\,S`$, are bounded by $`C\kappa\rho_j`$ and $`C\kappa^{3/2}\rho_j`$.

*One mode.* For $`n\in\,\mathrm{supp}\,S`$ we get as in 44.5 $`\pi n=w_<(c_n)+O(\kappa\rho_j)`$. The points $`\pi n`$ and $`w_<(c_n)`$ lie in $`𝒟'`$, and $`|c_n-\pi N|<0.7\pi\theta N`$, because $`|\pi n-\pi N|<2\pi\beta_j\le0.4\pi\theta N`$. So $`c_n=\psi(\pi n)+O(\kappa\rho_j)`$ and
```math
\langle G_{(n)}\rangle_n=(G_<\circ\psi)(\pi n)+O(\kappa^{3/2}\rho_j).
```

*Sum over the modes.* With (44.5) and (50.2)
```math
S\cdot\partial V_3(I)=16\sum_{a=0}^{\beta_j-1}\tau_a\,(G_<\circ\psi)(\pi N+2\pi a)+O(\beta_j\kappa^{3/2}\rho_j).
```
$`G_<\circ\psi`$ is analytic in $`𝒟'`$ and bounded there by $`C\kappa^{3/2}`$, and the discs of radius $`0.2\pi\theta N`$ around the points of $`[\pi N,\pi N+2\pi\beta_j]`$ are contained in $`𝒟'`$. Lemma 43.1(b) with $`r=r_j`$, $`h=2\pi`$ and $`\varrho=0.2\pi\theta N`$ shows that the sum is bounded by $`C\kappa^{3/2}\,\Xi_j`$ with
```math
\Xi_j=2^{r_j(r_j+1)/2}\,(r_j+1)!\,\Big(\frac{10}{\theta N}\Big)^{r_j+1}.
```
Let $`𝖱=r_j+1`$. If $`j_1\ge4095`$, then $`\frac12\lambda_j\le𝖱\le\frac12\lambda_j+1\le\lambda_j`$, and $`\frac{10}{\theta N}\le\frac{40\lambda_j}{258j}\le\lambda_j2^{-\lambda_j}`$. Therefore
```math
\log_2\Xi_j\le\tfrac12𝖱^2+𝖱\log_2𝖱+𝖱\log_2\lambda_j-𝖱\lambda_j\le-𝖱\big(\tfrac34\lambda_j-\tfrac12-2\log_2\lambda_j\big)\le-\tfrac12𝖱\lambda_j\le-\tfrac14\lambda_j^2,
```
if $`j_1`$ is so large that $`\frac14\lambda_j\ge\frac12+2\log_2\lambda_j`$ for $`j\ge j_1`$. So $`\Xi_j\le2^{-\lambda_j^2/4}\le\rho_j`$. This proves (50.1).

*(44.26).* The proof of Lemma 44.4 uses besides the exact formula (44.28) only (44.9), (44.18), (44.20) and $`\sum n^2I_n^2\le C\kappa^2`$, $`\sum n^{-1}I_n^3\le C\kappa^3`$. $`\square`$

---

## 51. Proof of Theorem 17

$`C`$ denotes absolute constants, $`C'`$ constants which may depend on $`\kappa`$. First $`\kappa\le\kappa_*`$ is fixed, where $`\kappa_*\le\kappa_1`$ is absolute; then $`\varepsilon`$ is small. $`\ell=\log\frac1\varepsilon`$.

### 51.1 Parameters

Let $`\lambda=\log_2(\ell+1)`$,
```math
\rho=2^{-\lambda^2/8},\quad\beta=64(\ell+1)^{1/2},\quad𝗎=\frac\varepsilon{1536}(\kappa\rho)^{3\beta},\quad𝗐=\frac\varepsilon{1536}(\kappa\rho)^{5\beta},\quad\Lambda=\Big(\frac9{\kappa\rho}\Big)^{5\beta},\qquad(51.1)
```
($`1536=24\cdot64`$), let $`m\ge1`$ be the smallest integer with $`2^m\ge c_*^{-1}\ell^{20}\Lambda^2𝗐^{-1/2}`$, $`K=m+2`$, and $`𝖢=K^{1/2}`$, so that $`K_{𝖼}=K^{5/4}`$. Since $`\beta\log\frac9{\kappa\rho}\le C'\ell^{1/2}(\log\ell)^2`$, the numbers $`𝗎/\varepsilon`$, $`𝗐/\varepsilon`$ and $`\Lambda`$ are between $`\exp(\mp C'\ell^{1/2}(\log\ell)^2)`$, and $`m\le\frac1{2\log2}\ell+C'\ell^{1/2}(\log\ell)^2`$. For small $`\varepsilon`$
```math
K\le\ell,\qquad\beta_j\le\beta,\ \rho_j\ge\rho,\ 𝖼_j\le𝖢\ (0\le j\le m+1),\qquad\beta^2K\Lambda𝗎\,\rho^{-2}\le\varepsilon^{1/2},\qquad(51.2)
```
and $`K^q\rho\to0`$ as $`\varepsilon\to0`$, for every $`q`$. Let $`E`$ be the set of 49.2 with this $`m`$, and
```math
J_n^0=6\rho_j\ \ (n\in S(D_j),\ j\le m,\ \text{or}\ n\in S(Y_j),\ j\le m+1),\qquad J^0_{b_m}=\rho .
```
For $`k=d_j`$ let $`S_k=D_j`$, for $`k=y_j`$ let $`S_k=Y_j`$, and in both cases $`\rho_k=\rho_j`$, $`𝖼_k=𝖼_j`$. Let $`\Delta(P)=\sum_kP_kS_k`$. By (49.3) $`|\Delta(P)|^2=256\,|P|_{𝖼}^2`$ and $`J^0\perp\Delta(P)`$.

### 51.2 Slow variables

As in 45.2 let $`I_n=\kappa J_n`$, $`\vartheta_n=\varphi_n+(2\pi n)^3t`$ and $`\sigma=1536\,\kappa t`$. In $`h_E`$ we get the Hamiltonian
```math
ℋ(J,\vartheta)=\frac{|J|^2}{512}-\frac{V_3(\kappa J)+\varepsilon\,𝖯(\kappa J,\vartheta)}{1536\,\kappa^2},
```
the affine space $`\{J^0+\Delta(P)\}`$ is invariant, and for $`P`$ and $`X=(d_0,\dots,y_{m+1})`$, $`d_j=D_j\cdot\vartheta`$, $`y_j=Y_j\cdot\vartheta`$, we get the system (45.4). The kinetic energy is $`\frac{|J|^2}{512}=\frac{|J^0|^2}{512}+\frac12|P|_{𝖼}^2`$. We truncate as in 45.2: $`\tilde P_k=\rho_k\Upsilon_0(P_k/\rho_k)`$, $`\tilde J(P)=J^0+\Delta(\tilde P)`$. Then
```math
3\rho_j\le\tilde J_n\le9\rho_j\ (n\in S(D_j)\cup S(Y_j)),\qquad\tilde J_{b_m}=\rho\le\rho_m .\qquad(51.3)
```
This gives a Hamiltonian $`𝖧=𝗁(P)-V(P,X)`$ of the form (34.2) with
```math
\begin{gathered}U_j=\tfrac\varepsilon{1536}\kappa^{\beta_j+2\beta_{j+1}-2}\tilde J_{S(D_j)}\tilde J_{S(D_{j+1})}^2\ (j< m),\quad U_m=\tfrac\varepsilon{1536}\kappa^{\beta_{m+1}-1}\rho\,\tilde J_{S(Y_{m+1})},\\ W_j=\tfrac\varepsilon{1536}\kappa^{3\beta_j+2\beta_{j+1}-2}\tilde J_{S(D_j)}\tilde J_{S(Y_j)}^2\tilde J_{S(Y_{j+1})}^2,\\ 𝗁(P)=\tfrac12|P|_{𝖼}^2-\frac{V_3(\kappa\tilde J(P))-V_3(\kappa J^0)}{1536\,\kappa^2}+\sum_{j=0}^m\big[U_j(P)-U_j(0)+W_j(P)-W_j(0)\big].\end{gathered}\qquad(51.4)
```

### 51.3 The hypotheses of Proposition 48.1

(A1). All factors $`\tilde J_n`$ are between $`\rho`$ and $`9`$, and the numbers of the factors (with multiplicity, including $`\rho`$ in $`U_m`$) are at most $`3\beta`$ in $`U_j`$ and at most $`5\beta`$ in $`W_j`$. So $`𝗎\le U_j\le\frac\varepsilon{1536}9^{3\beta}\le\Lambda𝗎`$ and $`𝗐\le W_j\le\frac\varepsilon{1536}9^{5\beta}=\Lambda𝗐`$.

(A2'). $`I=\kappa\tilde J(P)`$ satisfies the hypothesis of Proposition 50.1 for every $`P`$, and $`|\tilde J(P)|\le C`$ in $`\ell^2`$. We choose $`\kappa_*`$ so small that $`\kappa|\tilde J(P)|\le r_0`$, with $`r_0`$ from (44.1), for all $`P`$ and all $`\kappa\le\kappa_*`$. So (44.1) can be used, and the function $`\Phi_3(P)=V_3(\kappa\tilde J(P))/(1536\kappa^2)`$ is smooth on $`ℝ^{2m+3}`$. It satisfies $`|\Phi_3|\le C\kappa`$. By (50.1)
```math
\Big|\frac{\partial\Phi_3}{\partial P_k}\Big|=\Big|\frac{S_k\cdot\partial V_3(\kappa\tilde J)}{1536\,\kappa}\,\Upsilon_0'\Big(\frac{P_k}{\rho_k}\Big)\Big|\le C\,𝖼_k\,\kappa^{1/2}\rho_k,\qquad|\partial_P\Phi_3|_{𝖼*}\le C\kappa^{1/2}\Big(\sum_k𝖼_k\rho_k^2\Big)^{1/2}\le C\kappa^{1/2}.\qquad(51.5)
```
The second derivative is, as in 45.3, the sum of two matrices. For the first one the quadratic form at $`\pi`$ is $`\frac1{1536}\,\xi\cdot\partial^2V_3(\kappa\tilde J)\,\xi`$ with $`\xi=\sum_k\pi_k\Upsilon_0'(P_k/\rho_k)S_k`$, and $`|\xi|^2\le C|\pi|_{𝖼}^2`$; so it is bounded by $`C\kappa|\pi|_{𝖼}^2`$. The second one is diagonal, with entries bounded by $`C\kappa^{-1}\rho_k^{-1}𝖼_k\kappa^{3/2}\rho_k=C𝖼_k\kappa^{1/2}`$. Its quadratic form is bounded by $`C\kappa^{1/2}|\pi|_{𝖼}^2`$.

Each $`\tilde J_n`$ depends on one component of $`P`$ only, its first two derivatives are bounded by $`C`$ and $`C\rho^{-1}`$, and there are at most $`5\beta`$ factors. So
```math
|\partial_PU_j|\le C\beta\rho^{-1}U_j,\qquad|\partial_P^2U_j|\le C\beta^2\rho^{-2}U_j,\qquad(51.6)
```
and the same for $`W_j`$. As $`𝖼_k\ge1`$, we have $`|\cdot|_{𝖼*}\le|\cdot|\le|\cdot|_{𝖼}`$. So the contributions of $`U_j,W_j`$ to $`𝖧`$, to $`\partial_P𝖧`$ (in the norm $`|\cdot|_{𝖼*}`$) and to the quadratic form of $`\partial_P^2𝖧`$ (relative to $`|\pi|_{𝖼}^2`$) are bounded by $`C\beta^2K\Lambda𝗎\rho^{-2}\le C\varepsilon^{1/2}`$. If $`\kappa_*`$ is small enough, (A2') holds for small $`\varepsilon`$, and
```math
\Big|\frac{\partial𝗁}{\partial P_k}-𝖼_kP_k\Big|\le C𝖼_k\kappa^{1/2}\rho_k+C\varepsilon^{1/2}\le\frac{𝖼_k\rho_k}{100},\qquad\big|𝗁-\tfrac12|P|_{𝖼}^2\big|\le C\kappa+C\varepsilon^{1/2}.\qquad(51.7)
```

(A3'). $`V\le6K\Lambda𝗎`$ and $`|\partial_PV|\le C\beta\rho^{-1}V`$. So $`|\partial_PV|_{𝖼*}^2\le C\beta^2\rho^{-2}K\Lambda𝗎V\le C\varepsilon^{1/2}V`$.

(A4'). $`r_e=(\kappa\rho)^{\beta/2}\le\rho^{32}\le\frac1{20K_{𝖼}}`$, $`K_{𝖼}\Lambda𝗎\le10^{-3}`$ and $`K_{𝖼}\Lambda\sqrt{𝗐}\le10^{-8}`$ for small $`\varepsilon`$. By the choice of $`m`$ we have $`2^{-m}\le c_*\ell^{-20}\Lambda^{-2}\sqrt{𝗐}`$, and $`K_{𝖼}^{15}=K^{75/4}\le\ell^{20}`$.

### 51.4 The orbit

Let $`(P,X)(\sigma)`$, $`0\le\sigma\le\sigma_1`$, be the solution of Proposition 48.1. For small $`\varepsilon`$ we have $`\delta_*\le\frac\rho{100}`$. By (48.1) $`|P_k(\sigma)-(P_i)_k|\le\frac{\rho_k}{100}`$, and by (51.7) $`|𝖼_k(P_i)_k-\mu_i(v_i)_k|\le\frac{𝖼_k\rho_k}{100}`$. So for every $`k`$
```math
\big|P_k(\sigma)-\mu_i\,𝖼_k^{-1}(v_i)_k\big|\le0.02\,\rho_k\qquad(\tau_i\le\sigma\le\tau_{i+1},\ 0\le i\le N).\qquad(51.8)
```
Since $`0\le(v_i)_k\le2^{-j}\le\rho_j`$ for $`k=d_j,y_j`$ and $`\mu_i\le1.02`$, we have $`|P_k(\sigma)|\le1.04\rho_k`$. So the truncation is not active near the orbit, and as in 45.4 and 36.6 we get with $`T_\varepsilon=\frac{\sigma_1}{1536\kappa}`$ a solution $`v(t)\in h_E`$, $`0\le t\le T_\varepsilon`$, of the system with the Hamiltonian $`H_K(I)+\varepsilon𝖯`$, with $`I_n(t)=\kappa J_n(1536\kappa t)`$, $`J=J^0+\Delta(P)`$, and $`\varphi_n=0`$ ($`n\in E`$) at $`t=0`$; $`u^\varepsilon(t)=\Psi^{-1}(v(t))`$ is a solution of (33.2) in $`C^\infty([0,T_\varepsilon]\times𝕋)`$.

*The compact set.* Let $`𝒱_\kappa`$ be the set of all $`v`$ with $`v_n^2+v_{-n}^2\le18\kappa\rho_{j(n)}`$ for odd $`n`$ and $`v_{\pm n}=0`$ for even $`n`$, and $`𝒦_\kappa=\Psi^{-1}(𝒱_\kappa)`$. By (N1), (N2) $`\sum_n(2\pi n)^{2p+1}\rho_{j(n)}<\infty`$ for every $`p`$. So $`𝒱_\kappa`$ is compact in $`h^p`$ for every $`p\ge0`$, and $`|v|_p\le C_p\kappa^{1/2}`$ on $`𝒱_\kappa`$. As $`\Psi^{-1}:h^p\to H^p`$ is continuous, $`𝒦_\kappa`$ is compact in $`H^p`$ for every integer $`p\ge0`$, hence compact in $`C^\infty(𝕋)`$. For $`\kappa\le1`$ the set $`𝒱_\kappa`$ is contained in the convex compact set $`𝒱_1`$, on which the norm of $`d\Psi^{-1}(v):h^p\to H^p`$ is bounded; as $`\Psi^{-1}(0)=0`$, $`\|\Psi^{-1}(v)\|_p\le C_p|v|_p\le C_p\kappa^{1/2}`$ for $`v\in𝒱_\kappa`$. By (51.3) $`J_n\le9\rho_{j(n)}`$ along the orbit, so $`v(t)\in𝒱_\kappa`$ and $`u^\varepsilon(t)\in𝒦_\kappa`$.

*Actions.* $`𝖼_{y_0}=1`$, $`(v_0)_{y_0}=0`$ and $`(v_N)_{y_0}=\frac12`$. By (51.8) $`P_{y_0}`$ grows from a value $`\le0.02`$ to a value $`\ge0.33`$. As $`J_n=6\pm2P_{y_0}`$ for $`n\in S(Y_0)=\{129,131,\dots,255\}`$, (ii) follows.

*Time.* $`4^m\le4c_*^{-2}\ell^{40}\Lambda^4𝗐^{-1}\le\varepsilon^{-1}\exp(C'\ell^{1/2}(\log\ell)^2)`$. So $`T_\varepsilon\le\frac{4\pi4^m}{1536\kappa}\le\varepsilon^{-1}\exp(\ell^{2/3})`$ for small $`\varepsilon`$.

In the other direction $`\varepsilon T_\varepsilon\ge\ell^{40}`$; this is used only in Section 47, comment 5. The curve in the proof of Proposition 48.1 leads from $`g_0=0`$ to $`g_{N+1}`$ (34.6, with $`\xi_{N+1}=0`$), so $`d_0`$ grows by $`2\pi2^m(N+1)\ge\pi4^m`$. By (A2') and $`𝖧=\frac12`$ we have $`|P_{d_0}|\le|P|_{𝖼}\le1.01`$ and $`|\frac d{d\sigma}d_0|\le1.02`$. Hence $`\sigma_1\ge3\cdot4^m`$. By the choice of $`m`$ and since $`𝗐\le\frac\varepsilon{1536}`$, we have $`4^m\ge\ell^{40}𝗐^{-1}\ge1536\,\ell^{40}\varepsilon^{-1}`$, and so $`T_\varepsilon=\frac{\sigma_1}{1536\kappa}\ge\ell^{40}\varepsilon^{-1}`$.

### 51.5 The change of $`𝒥_2`$

As in 45.5, with (49.3) for $`k=2`$ and $`k=5`$ and Proposition 50.1,
```math
𝒥_2(u^\varepsilon(T_\varepsilon))-𝒥_2(u^\varepsilon(0))=-160\,\pi^2\kappa^2\Big[\sum_kN(S_k)P_k^2\Big]_{\sigma=0}^{\sigma=\sigma_1}+O(\kappa^{5/2}),\qquad N(S)=\sum_{n\in\,\mathrm{supp}\,S}n^2 .
```
By (48.1), (51.7) and $`\nabla𝗁(P_i)=\mu_iv_i`$ we have $`|P_k-\mu_i𝖼_k^{-1}(v_i)_k|\le C\kappa^{1/2}\rho_k+\rho`$ for small $`\varepsilon`$, with $`i=0`$ at $`\sigma=0`$ and $`i=N`$ at $`\sigma=\sigma_1`$. As $`N(S_k)\le C(j+1)^4`$ for $`k=d_j,y_j`$, we may replace $`P_k`$ by $`\mu_i𝖼_k^{-1}(v_i)_k`$, with an error $`O(\kappa^{1/2})`$ for small $`\varepsilon`$, by (N2) and because $`\rho\to0`$. By (51.7) and $`𝗁(P_i)=\frac12`$ we have $`|P_i|_{𝖼}=1+O(\kappa^{1/2})`$ and $`\mu_i|v_i|_{𝖼*}=|\nabla𝗁(P_i)|_{𝖼*}=1+O(\kappa^{1/2})`$. Let $`\Theta=\sum_{j\ge0}4^{-j}𝖼_j^{-1}`$, so $`\frac43-4^{-4000}\le\Theta\le\frac43`$. Then $`|v_0|_{𝖼*}^2\to\Theta`$ and $`|v_N|_{𝖼*}^2\to\Theta+\frac12`$ as $`\varepsilon\to0`$, and the bracket is
```math
\frac{N(Y_0)+N(Y_1)}{4(\Theta+\frac12)}-\Big(\frac1\Theta-\frac1{\Theta+\frac12}\Big)\sum_{j=0}^m\frac{4^{-j}}{𝖼_j^2}N(D_j)+O(\kappa^{1/2})
```
for small $`\varepsilon`$. The blocks $`j\le4094`$ are those of Section 45 for $`p=2`$. The blocks $`j\ge4095`$ contribute less than $`\frac12`$ to the sum, since $`N(D_j)\le\beta_j(2s_{j+1})^2\le10^7(j+1)^{7/2}`$, and if $`\Theta`$ is replaced by $`\frac43`$, the expression changes by less than $`\frac12`$. So by 45.5 the bracket is at least $`\frac23Q-1+O(\kappa^{1/2})`$ with $`Q=129^2\cdot64=1065024`$, and the difference above is $`\le-1000\,Q\kappa^2+C\kappa^{5/2}\le-\kappa^2`$, if $`\kappa_*`$ is small enough. This proves (iii).

### 51.6 The limit of the initial values

We repeat 45.6 in the Hilbert space of all sequences $`P=(P_k)`$, $`k=d_j,y_j`$, $`j\ge0`$, with $`|P|_{𝖼}^2=\sum_k𝖼_kP_k^2<\infty`$. The weights do not depend on $`m`$. The map $`P\mapsto\tilde J^\infty(P)`$ is Lipschitz continuous from this space to $`\ell^2`$, because $`|\Delta(\tilde P)|^2=256|\tilde P|_{𝖼}^2`$; $`𝗁_\infty(P)=\frac12|P|_{𝖼}^2-\frac1{1536\kappa^2}\big(V_3(\kappa\tilde J^\infty(P))-V_3(\kappa\tilde J^\infty(0))\big)`$; and $`\sup|𝗁-𝗁_\infty|\to0`$ on $`ℝ^{2m+3}`$ as $`\varepsilon\to0`$, because the contribution of the $`U_j`$ and $`W_j`$ to $`𝗁`$ is at most $`C\varepsilon^{1/2}`$ (see the lines after (51.6)), by (44.1), and because $`\sum_{j>m}\beta_j\rho_j^2+\rho^2\to0`$. (45.13) holds with the norm $`|\cdot|_{𝖼}`$ by (A2'). The functional $`P\mapsto P\cdot\omega=\sum_j2^{-j}P_{d_j}`$ is bounded with the norm $`|\omega|_{𝖼*}`$, and in the argument with the point $`Z`$ the vector $`\frac\omega{|\omega|}`$ is replaced by the vector $`e`$ with $`e_k=𝖼_k^{-1}\omega_k/|\omega|_{𝖼*}`$; it satisfies $`|e|_{𝖼}=1`$ and $`e\cdot\omega=|\omega|_{𝖼*}`$. So $`P_0(\varepsilon)`$ converges in this space to the point $`P^*`$ of $`\{𝗁_\infty\le\frac12\}`$ at which $`P\cdot\omega`$ is maximal, and by (48.1) $`P(0)\to P^*`$. With $`I_n^*=\kappa(6\rho_j+\Delta(P^*)_n)`$ for $`n\in S(D_j)\cup S(Y_j)`$, $`I_n^*=0`$ for all other $`n`$, and $`v^*=(\sqrt{2I_n^*},0)_n`$ we get as in 45.6 $`\Psi(u^\varepsilon(0))\to v^*`$ in $`h^p`$ for every $`p\ge0`$: the terms with $`n\ne b_m`$ in $`|\Psi(u^\varepsilon(0))-v^*|_p^2`$ tend to $`0`$ and are bounded by $`C(2\pi n)^{2p+1}\kappa\rho_{j(n)}`$, and the term with $`n=b_m`$ is $`\le C_pK^{3p+2}\kappa\rho\to0`$ with a constant $`C_p`$ which depends on $`p`$ (by (N1) $`b_m\le2s_{m+1}\le258\,K^{3/2}`$). Hence $`v^*\in𝒱_\kappa`$ and $`u^\varepsilon(0)\to u_0^*:=\Psi^{-1}(v^*)\in𝒦_\kappa`$ in $`H^p`$ for every $`p`$, i.e. in $`C^\infty(𝕋)`$. This completes the proof of Theorem 17. $`\square`$

### 51.7 What remains open, claims, delicate steps

*Not settled:* local perturbations, that is Kuksin's Problems 7.5 and 7.6; solutions which are bounded in a space of analytic functions (Section 47, comment 3); a fixed initial value or generic initial values for $`\varepsilon\to0`$; changes which do not tend to $`0`$ up to a time $`T_0/\varepsilon`$ with a fixed $`T_0`$ (in the construction all actions change only by $`o(1)`$ up to this time; the short proof is in `AUDIT-PART-9-A.md`, finding F2; this is now settled: by Part 10B, `NOTE-PART-10B.md`, Theorem 20, such changes are impossible for solutions which stay in a given ball of $`H^p`$, $`p\ge3`$); the question whether a time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$ is possible for solutions which are bounded in every $`H^p`$ (Section 47, comment 4); solutions which are not small; the defocusing cubic NLS.

*Possible improvements, which are not carried out here* (suggested by the two AI agents who read the first version of this part for the author): with numbers $`r_j`$ which tend to infinity more slowly the factor $`\exp((\log\frac1\varepsilon)^{2/3})`$ in (47.1) should become smaller, and with shorter vectors in the place of the Thue–Morse vectors one should get bounds in a Gevrey space.

*Claims.* Theorem 17, Corollary 17.1, Proposition 48.1, Lemma 49.1, Proposition 50.1. No computer-assisted step. The script `check9.py` (folder `checks/part-9`) tests the numbers in 49.1, (49.3), the bracket in 51.5 and the bound for $`\Xi_j`$; it is not needed for the proof. $`\kappa_*`$ and $`\varepsilon_0`$ are not explicit, and the values which the proof gives are extremely small.

*Delicate steps.*

1. *Proposition 48.1.* The weights enter only through the norms of the forms $`e_j,A_j,B_j`$, by the factor $`𝖢^{1/2}\le K^{1/4}`$, and this is absorbed in the powers of $`K`$ in (A4').
2. *The splitting of the modes in Step 6 of Section 50.* In 44.5 the modes were divided at $`|k|=\frac N2`$. Now $`\rho_j`$ decreases faster than every power, and $`\rho_{j'}\le C\rho_j`$ holds only for $`j'\ge j(1-\frac c{\log j})`$. So the modes are divided at $`(1-\theta)N`$ with $`\theta=\frac1{4\log_2(j+1)}`$; the price is the factor $`\theta^{-r_j-1}`$ in $`\Xi_j`$, which is harmless.
3. *The growth of $`r_j`$.* $`r_j`$ has to tend to infinity (for the decay of $`\rho_j`$), but $`\beta_j=2^{r_j+1}`$ must be so small that $`\rho_j^{5\beta_j}`$, $`j\le\ell`$, is not smaller than $`\varepsilon^{o(1)}`$. With $`r_j\approx\frac12\log_2j`$ both conditions are satisfied.
4. *The factor $`\beta_j`$ in (50.1)* is compensated by the weight $`𝖼_j`$: only the ratio of $`\partial\Phi_3/\partial P_k`$ and $`𝖼_k\rho_k`$ matters.

### References

The proof uses only the sources of Part 8 ([HK], [K], [KMMT]). In Section 47, comment 5, we mention

* [H] G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026). Read: Sections 1.2 to 1.4, 2.1 to 2.3, 6 and 7.4 to 7.6; we have not checked the proofs.
* S. B. Kuksin, *Three theorems on perturbed KdV*, in: Hamiltonian Dynamical Systems and Applications, Springer, 85–92, https://doi.org/10.1007/978-1-4020-6964-2_5. We have seen only the abstract.
