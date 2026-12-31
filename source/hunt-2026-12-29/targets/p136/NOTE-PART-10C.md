# Part 10C. The cubic nonlinear Schrödinger equation on the circle: strict concavity of the Hamiltonian at fixed $`L^2`$ norm, and stability of the actions up to times $`T(\varepsilon)/\varepsilon`$

**This part is about the defocusing cubic nonlinear Schrödinger equation. The stability has no rate; the times are $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$, and only perturbations which conserve $`\int|u|^2dx`$ are covered. It says nothing about the KdV equation; Kuksin's Problems 7.5 and 7.6, which are about local perturbations of that equation, stay open.**

*Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). Three other AI agents, who had no part in writing the text, audited it, each of them a part: the first one Sections 59.1, 59.2, 59.4 (Comments 1 and 2) and 60.1 to 60.3, and the literature on the concavity (`AUDIT-PART-10C-1.md`); the second one Sections 59.3, 59.4 (Comments 3 to 5), 59.5, 61 and 62.1, the literature on the stability, and the proposed text for the problem sheet (`AUDIT-PART-10C-2.md`); the third one Sections 60.4 to 60.6, the facts (S1) to (S4) in 59.1, the statement on negative times in 59.3, and the quoted facts with their sources in 62.3 (`AUDIT-PART-10C-3.md`). The first auditor found no gap and no mathematical error. Its verdict is "valid" on Theorem 22, on the formulas (60.1) and (60.5), on the inequality (60.6) and on Proposition 60.3, and "valid with minor fixes" on Comments 1 and 2 in 59.4 and on its part as a whole; the findings concern credits and the wording. It found no proof of Theorem 22 in the literature; one paper of R. F. Bikbaev, which may contain a part of it, was not accessible. The second auditor found no error and no gap in the theorems, lemmas and proofs of its part. Its verdict is "valid" on Theorems 23 and 24, on Corollary 24.1, on Lemmas 61.1 and 61.2, on the use of Part 10B, on the statement on negative times and on 62.1, and "valid with minor fixes" on Comment 4 in 59.4 (its heading), on the proposed text for the problem sheet and on its part as a whole. It found no earlier theorem of this kind in the literature. The third auditor found no gap and no mathematical error; it also read 60.1 to 60.3 line by line and found no error there. Its verdict is "valid" on the facts (S1) to (S4), on the statement on negative times, on Lemmas 60.1 and 60.4, on the proof of Theorem 22(i) and on the proof of (S4), and "valid with minor fixes" on the proof of Theorem 22(ii), on the remark in 60.6, on 62.3 and on its part as a whole. The findings concern sources, reasons which should be given at the place where a fact is used, and the wording. After the audits the following was changed. One sentence of the introduction had to be corrected: it did not say that in Theorem 24 the number $`\varepsilon`$ has to be sufficiently small (the theorem itself says it). The introduction now also says that the perturbations for which we have neither a proof nor a counterexample are Hamiltonian ones. The comments on what was known, in 59.2 and in Comments 1, 2 and 5 of 59.4, are longer: for this equation and finitely many open gaps the count of zeros and results on the nondegeneracy of the frequencies are in papers of R. F. Bikbaev, and with these tools one can show that $`H_S^*`$ has a negative definite second derivative at every single point with finitely many open gaps, in the directions of these gaps; new, as far as we know, is a bound which does not depend on the number of the gaps. The compactness at the beginning of the proof of Lemma 60.4 is now proved there and no longer quoted. In 62.1 it is now said that for perturbations as general as in Theorem 23 there is no rate which holds for all of them; the proof is at the end of 62.1. This addition was checked only by the author and by another AI agent, which prepared the publication. The heading of Comment 4 in 59.4 says less than before. Reasons, conditions, sources and test results were added in 59.3, 59.5, 60.1(c), 60.2, 60.5, 60.6, 61.2, 61.4 and in Section 62. No theorem, corollary, proposition or lemma, no numbered formula and no constant was changed. Some of these corrections come from another AI agent, which read the text for the author before the audits. The second report contains a second proof of Theorems 23 and 24 (its Section 4; see the end of 61.4), which still uses Theorem 19, Theorem 22(i), Lemma 61.1 and parts of 61.2. The first report contains second derivations of (60.5) and of (60.6) and a proof of the definiteness at every single point with finitely many open gaps (its Sections 5.2 to 5.4), the third one another derivation of (60.5) (its Section 3). The author has read these proofs and agrees with them; no other agent has audited them. The first report also derives the formulas in 60.1(b) in another way (its Section 5.1). The audit reports refer to the audited version (67043 bytes, sha256 `9abc591d58eeb529f84d05f0129c27f2287e3ead733e5cad97526db987d3adde`). The text is unrefereed, and no human has checked it.*

**One text in two files.** GitHub does not show more than a certain number of formulas in one page. Therefore Section 60 is in a second file. The two files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| Introduction | this file |
| 59. Results | this file |
| 60. Proof of Theorem 22 | [NOTE-PART-10C-2.md](NOTE-PART-10C-2.md) |
| 61. Proof of Theorems 23 and 24 | this file |
| 62. What remains open, claims, delicate steps | this file |

(Continuation of Part 10A, `NOTE-PART-10A.md`, and Part 10B, `NOTE-PART-10B.md`. The sections have the numbers 59 to 62, the formulas the numbers (59.x) to (61.x). From Part 10B Theorem 19 and three statements from its proof are used; they are stated in 59.5. Nothing else from the other parts is used in the proofs. The method of Section 60 is that of Part 10A, and the proofs are written out here. The facts which are quoted from the literature are listed with their sources in 62.3.)

**What is shown.** We consider the defocusing cubic nonlinear Schrödinger equation $`iu_t=-u_{xx}+2|u|^2u`$ on the circle and prove the analogues of Theorem 18 (Part 10A) and of Theorems 20 and 21 (Part 10B).

* As a function $`H_S(I)`$ of the actions $`I=(I_n)_{n\inℤ}`$ the Hamiltonian is neither concave nor convex. But $`\sum I_n`$ is the square of the $`L^2`$ norm, and on the sets on which $`\sum I_n`$ is constant $`H_S`$ is strictly concave, with a negative definite second derivative: $`D^2H_S(I)(h,h)\le4(\sum h_n)^2-c\sum h_n^2`$ at all actions, and the number $`c>0`$ depends only on a bound for $`\sum(1+n^2)I_n`$ (Theorem 22). The number and the size of the gaps are arbitrary.
* We consider the perturbed equations $`iu_t=-u_{xx}+2|u|^2u+\varepsilon g(x,|u|^2)u`$ with an arbitrary smooth real function $`g`$, for example with a small potential $`\varepsilon V(x)u`$, and all initial values in a ball of $`H^p`$, where $`p\ge2`$ is an integer and the radius is arbitrary. For every $`T_0`$ and all sufficiently small $`\varepsilon`$ the solutions exist for $`0\le t\le T_0/\varepsilon`$, they stay bounded in $`H^p`$, and their actions change by $`o(1)`$ as $`\varepsilon\to0`$, uniformly for all these initial values and times. The change is measured in the norm which corresponds to $`H^{p-1}`$, see (59.5). So there is a function $`T(\varepsilon)`$ with $`T(\varepsilon)\to\infty`$ as $`\varepsilon\to0`$, which depends on $`g`$, $`p`$ and the ball, such that up to the time $`T(\varepsilon)/\varepsilon`$ the solutions exist and their actions change by $`o(1)`$ (Theorem 24, Corollary 24.1).
* For more general Hamiltonian perturbations $`\varepsilon\,\partial_{\bar u}F(u)`$ with $`F(e^{i\theta}u)=F(u)`$, for which $`\partial_{\bar u}F`$ is continuous from $`H^{p-1}`$ to $`H^{p-1}`$, the actions change by $`o(1)`$ up to the time $`T_0/\varepsilon`$, for every $`T_0`$, uniformly for all solutions which stay in a given ball of $`H^p`$ up to this time (Theorem 23).

**Which perturbations are covered.** The solutions are bounded in $`H^p`$ with an integer $`p\ge2`$. The phase space on which the perturbation acts is $`H^{p-1}`$, i.e. $`H^1`$ or a smaller space, and the changes are measured there. There are two classes.

* *Theorem 24:* $`\varepsilon\,g(x,|u|^2)u`$ with a real function $`g\in C^\infty(𝕋\timesℝ)`$, without a condition on the sign or the growth of $`g`$. Global solutions are not assumed. It is proved that for every $`T_0`$ and all sufficiently small $`\varepsilon`$ (how small depends on $`g`$, $`p`$, $`T_0`$ and the ball) all solutions with initial values in a ball of $`H^p`$ exist up to the time $`T_0/\varepsilon`$, and that they are bounded in $`H^p`$ up to this time by a number which does not depend on $`\varepsilon`$.
* *Theorem 23:* $`\varepsilon\,\partial_{\bar u}F(u)`$ with a real function $`F`$ of class $`C^1`$ on $`H^{p-1}`$ such that $`\partial_{\bar u}F`$ is a continuous map from $`H^{p-1}`$ to $`H^{p-1}`$ and $`F(e^{i\theta}u)=F(u)`$ for all real $`\theta`$. Here the existence of the solution on $`[0,T]`$ and its bound in $`H^p`$ on $`[0,T]`$ are hypotheses. What the solution does after the time $`T`$ plays no role.

The condition $`F(e^{i\theta}u)=F(u)`$ is what we mean by a perturbation which conserves the $`L^2`$ norm (in physical terms: the mass $`\int|u|^2dx`$). Along every solution of the perturbed equation $`\frac d{dt}\int|u|^2dx=\varepsilon\,dF(u)[iu]`$, and $`dF(u)[iu]=0`$ holds for all $`u`$ if and only if $`F(e^{i\theta}u)=F(u)`$ for all $`u`$ and $`\theta`$. For $`\varepsilon g(x,|u|^2)u`$ this condition is satisfied.

**What is not shown.**

* As in Part 10B there is no rate, neither for the $`o(1)`$ nor for $`T(\varepsilon)`$, and no stability is proved for times beyond $`T(\varepsilon)/\varepsilon`$, for example up to $`\varepsilon^{-1-b}`$ with $`b>0`$. What we know about longer times is in 59.4, comment 4.
* Hamiltonian perturbations which do not conserve $`\int|u|^2dx`$, for example $`\varepsilon V(x)\bar u`$ or $`\varepsilon\cos(2\pi x)`$, are not covered. Since $`D^2H_S`$ is indefinite, our argument does not apply to them; we have neither a proof nor a counterexample.
* Local perturbations which contain derivatives of $`u`$, and the focusing equation, are not covered.
* Kuksin's Problems 7.5 and 7.6, which are discussed in 55.4 of Part 10B, concern the KdV equation with local perturbations. Nothing in this part says anything about them.

## 59. Results

### 59.1 The equation and its actions

Let $`𝕋=ℝ/ℤ`$, $`\int\cdot\,dx=\int_0^1\cdot\,dx`$ and $`\langle n\rangle=\max(1,|n|)`$ for $`n\inℤ`$. $`H^m`$, $`m\inℤ`$, is the Sobolev space of the complex functions (distributions for $`m<0`$) on $`𝕋`$ with the norm $`\|u\|_m^2=\sum_n\langle n\rangle^{2m}|u_n|^2`$, $`u_n=\int ue^{-2\pi inx}dx`$, and $`L^2=H^0`$. For a real function $`F`$ of $`u`$ the gradient $`\partial_{\bar u}F`$ is defined by $`dF(u)[v]=2\mathrm{Re}\,\int\bar v\,\partial_{\bar u}F(u)\,dx`$. The unperturbed equation is
```math
iu_t=-u_{xx}+2|u|^2u=\partial_{\bar u}H_S(u),\qquad H_S(u)=\int(|u_x|^2+|u|^4)\,dx .\qquad(59.1)
```
For $`r\ge0`$ let $`𝔥^r`$ be the space of the complex sequences $`z=(z_n)_{n\inℤ}`$ with $`|z|_r^2=\sum\langle n\rangle^{2r}|z_n|^2<\infty`$, as a real Hilbert space. $`\ell^{1,2}`$ is the space of the real sequences $`I=(I_n)_{n\inℤ}`$ with $`|I|_{1,2}=\sum\langle n\rangle^2|I_n|<\infty`$, and $`\ell^{1,2}_+`$, $`\ell^1_+`$, $`\ell^2_+`$ are the sets of the nonnegative sequences in $`\ell^{1,2}`$, $`\ell^1`$, $`\ell^2`$. We write $`|h|^2=\sum h_n^2`$. There is a map $`𝒵:u\mapsto(z_n(u))_{n\inℤ}`$ with the following properties. The numbers $`I_n(u)=|z_n(u)|^2`$, $`n\inℤ`$, are the actions.

* (S1) For every integer $`m\ge0`$ the map $`𝒵`$ is a real analytic diffeomorphism from $`H^m`$ onto $`𝔥^m`$.
* (S2) $`𝒵`$ is symplectic: for $`u,a,b\in L^2`$, $`x=d𝒵(u)a`$ and $`y=d𝒵(u)b`$ we have $`\mathrm{Im}\,\int\bar a\,b\,dx=\sum_n\,\mathrm{Im}(\bar x_ny_n)`$.
* (S3) $`\sum_nI_n(u)=\int|u|^2dx`$ for $`u\in L^2`$.
* (S4) $`H_S(u)=H_S(I(u))`$ for $`u\in H^1`$, with a real function $`H_S(I)`$ on $`\ell^{1,2}_+`$ which has a real analytic extension to a neighbourhood of $`\ell^{1,2}_+`$ in $`\ell^{1,2}`$.

(See [KST], Theorem 2.1, and [KaMo], Theorem 1.1, where these facts are attributed to B. Grébert and T. Kappeler; for (S3) see [GKP], Proposition 13.4, and [M1], Introduction. In the notation of [KST] $`z_n=(x(n)-iy(n))/\sqrt2`$, and $`z_n(u)=-u_{-n}+O(\|u\|_0^2)`$. For (S4) see also 60.6.)

For $`u\in H^m`$ the torus $`𝒯(u)=\{w\in L^2:I_n(w)=I_n(u)\text{ for all }n\}`$ is a compact subset of $`H^m`$. Indeed, it is the image under $`𝒵^{-1}`$ of the set of all sequences $`(e^{-i\eta_n}z_n(u))_n`$ with real $`\eta_n`$, and this set is compact in $`𝔥^m`$.

### 59.2 Concavity

For small $`I`$ we have $`H_S(I)=\sum(2\pi n)^2I_n+2(\sum I_n)^2-\sum I_n^2+O(|I|_{1,2}^3)`$; see (37.1) of Part 6. We put
```math
H_S^*(I)=H_S(I)-\sum_n(2\pi n)^2I_n-2\Big(\sum_nI_n\Big)^2 .\qquad(59.2)
```
By a result of J.-C. Molnar ([M2], Theorem 18.3(ii); see also the remark after Theorem 0.2 there) $`H_S^*`$ has a real analytic extension to an open subset of $`\ell^2`$ which contains $`\ell^1_+`$. We denote it by $`H_S^*`$, too. It is used only in part (ii) of the following theorem.

**Theorem 22.** (i) *For every $`M>0`$ there is $`c(M)>0`$ such that for all $`I\in\ell^{1,2}_+`$ with $`|I|_{1,2}\le M`$ and all* $`h\in\ell^{1,2}`$
```math
D^2H_S^*(I)(h,h)\le-c(M)\sum_nh_n^2,\qquad\text{i.e.}\qquad D^2H_S(I)(h,h)\le4\Big(\sum_nh_n\Big)^2-c(M)\sum_nh_n^2 .\qquad(59.3)
```
(ii) *Let $`𝒦\subset\ell^1_+`$ be compact in $`\ell^1`$. There is $`c(𝒦)>0`$ such that $`D^2H_S^*(I)(h,h)\le-c(𝒦)|h|^2`$ for all $`I\in𝒦`$ and all $`h\in\ell^2`$.*

So $`H_S^*`$ is strictly concave on the convex set $`\ell^1_+`$, and $`H_S`$ is strictly concave on every set $`\{I\in\ell^{1,2}_+:\sum I_n=a\}`$, because there $`H_S-H_S^*`$ is an affine function. $`H_S`$ itself is neither concave nor convex: by (59.3) $`D^2H_S(I)(h,h)<0`$ if $`h\ne0`$ and $`\sum h_n=0`$, and $`H_S=I_0^2`$ if only $`I_0`$ is different from $`0`$ (example in 60.2). At $`I=0`$ we have $`D^2H_S(0)(h,h)=4(\sum h_n)^2-2\sum h_n^2`$. It follows from (ii), used on the segments in $`\ell^1_+`$, that the map $`\nabla H_S^*:\ell^1_+\to\ell^2`$ is injective, and from the lemma of Lax and Milgram that its derivative is an isomorphism of $`\ell^2`$ at every $`I\in\ell^1_+`$; we do not use this. (For generic $`I`$ similar facts are known. By [M2], Corollary 18.2, with $`p=4`$ there, $`\nabla H_S^*:V^2\to\ell^2`$ (for $`V^2`$ see 59.4, comment 1) is a Fredholm map of index $`0`$ and generically a local diffeomorphism. By arXiv:1603.09252, (1.7), the map from the actions to the frequencies $`\nabla H_S`$ is, for finitely many open gaps, a local diffeomorphism on an open and dense set.)

### 59.3 Stability

Let $`p\ge2`$ be an integer. The perturbed equation is
```math
iu_t=-u_{xx}+2|u|^2u+\varepsilon\,\partial_{\bar u}F(u).\qquad(59.4)
```
A *solution in $`H^p`$ on* $`[0,T]`$ is a function $`u\in C([0,T],H^{p-1})`$ with $`\sup_t\|u(t)\|_p<\infty`$ which satisfies the equation in the sense of distributions. The estimates are
```math
\sum_{n\inℤ}\langle n\rangle^{2p-2}|I_n(u(t))-I_n(u(0))|\le\delta,\qquad\mathrm{dist}_{H^{p-1}}\big(u(t),𝒯(u(0))\big)\le\delta .\qquad(59.5)
```

**Theorem 23 (general perturbations).** *Let $`p\ge2`$ be an integer and $`F:H^{p-1}\toℝ`$ of class $`C^1`$, such that $`\partial_{\bar u}F`$ is a continuous map from $`H^{p-1}`$ to $`H^{p-1}`$, and*
```math
F(e^{i\theta}u)=F(u)\qquad\text{for all }\theta\inℝ .\qquad(59.6)
```
*For all $`\rho,T_0,\delta>0`$ there is $`\varepsilon_0>0`$ such that for $`0<\varepsilon\le\varepsilon_0`$ and $`0<T\le T_0/\varepsilon`$ every solution $`u`$ of (59.4) in $`H^p`$ on $`[0,T]`$ with $`\sup_t\|u(t)\|_p\le\rho`$ satisfies (59.5) for $`0\le t\le T`$.*

(The continuity of $`\partial_{\bar u}F`$ alone does not guarantee that solutions exist; an example is in Section 5.2 of the second audit report (`AUDIT-PART-10C-2.md`). So the solution is a hypothesis here.)

Now let $`g\in C^\infty(𝕋\timesℝ)`$ be real, $`𝖦(x,s)=\int_0^sg(x,\sigma)\,d\sigma`$ and $`F(u)=\int𝖦(x,|u(x)|^2)\,dx`$, so that $`\partial_{\bar u}F(u)=g(x,|u|^2)u`$ and (59.6) holds.

**Theorem 24 (local perturbations).** *Let $`p\ge2`$ be an integer, $`g\in C^\infty(𝕋\timesℝ)`$ real, and $`R,T_0,\delta>0`$. There are $`\varepsilon_0>0`$ and $`R'>0`$ such that for all $`0<\varepsilon\le\varepsilon_0`$ and all $`u_0\in H^p`$ with $`\|u_0\|_p\le R`$ the equation*
```math
iu_t=-u_{xx}+2|u|^2u+\varepsilon\,g(x,|u|^2)\,u\qquad(59.7)
```
*has a unique solution $`u\in C([0,T_0/\varepsilon],H^p)`$ with $`u(0)=u_0`$, and $`\|u(t)\|_p\le R'`$ and (59.5) hold for $`0\le t\le T_0/\varepsilon`$. If $`u_0\in C^\infty`$, then $`u`$ is smooth.*

**Corollary 24.1.** *Let $`p`$, $`g`$, $`R`$ be as in Theorem 24. There are $`\varepsilon_1>0`$ and a function $`T(\varepsilon)`$ on $`(0,\varepsilon_1]`$ with $`T(\varepsilon)\to\infty`$ as $`\varepsilon\to0`$, such that for all $`u_0\in H^p`$ with $`\|u_0\|_p\le R`$ the solution of (59.7) exists on $`[0,T(\varepsilon)/\varepsilon]`$ and satisfies (59.5) there with $`\delta=1/T(\varepsilon)`$.*

(The bound $`R'`$ in Theorem 24 depends on $`T_0`$. So we do not claim a bound in $`H^p`$ which is uniform up to the time $`T(\varepsilon)/\varepsilon`$; in $`H^{p-1}`$ (59.5) gives such a bound.)

Nothing is assumed about the sign and the growth of $`g`$. For example $`g(x,s)=V(x)`$ gives a small potential, and $`g(x,s)=\pm s^2`$ the small quintic term $`\pm\varepsilon|u|^4u`$. The numbers $`\varepsilon_0`$ and $`R'`$ do not depend on $`u_0`$.

The results hold also for negative times. Indeed, $`v(t,x)=\bar u(-t,x)`$ solves (59.7) with the same $`g`$ (and (59.4) with the functional $`u\mapsto F(\bar u)`$ in the place of $`F`$), and $`I_n(\bar u)=I_{-n}(u)`$. The last formula is true because of the following fact about the operator $`L(u)`$ of 60.1: if $`(f_1,f_2)`$ solves $`L(u)f=\lambda f`$, then $`(f_2,-f_1)`$ solves $`L(\bar u)f=-\lambda f`$. So $`\Delta(\lambda,\bar u)=\Delta(-\lambda,u)`$, and the indices of the gaps and of the actions change their signs.

### 59.4 Comments

1. *What was known about the concavity.* In his thesis J.-C. Molnar writes ([M2], Introduction; we leave out two reference numbers): "Motivated by the perturbation theory of the dNLS equation, Korotyaev conjectured – see also Korotyaev & Kuksin – that the Hamiltonian $`H^\star`$ admits a real analytic extension to $`\ell^2_+`$ and is strictly concave there. We prove this conjecture in a neighborhood of the origin." He also proves that $`H^\star`$ (our $`H_S^*`$) extends real analytically to an open subset $`V^2`$ of the complex space $`\ell^2`$ which contains $`\ell^1_+`$, and calls it an open question whether $`V^2`$ contains all of $`\ell^2_+`$ and whether $`H^\star`$ is strictly concave (he writes "strictly convex") on all of $`\ell^2_+`$. Theorem 22 gives the strict concavity at all $`I\in\ell^1_+`$, i.e. for all potentials in $`L^2`$. About the points $`I\in\ell^2_+`$ with $`\sum I_n=\infty`$ we say nothing. We have looked for a proof of Theorem 22 in the literature and found none; the search was short and not complete, and one paper which may contain a part of it was not accessible to us (the last paper of Bikbaev in comment 2).
2. *The proof* of Theorem 22 is the one of Part 10A. For finitely many open gaps $`D^2H_S-4(\sum h_n)^2`$ is a sum of squares with negative coefficients (60.5), and in the normalization of (60.8) the absolute values of the coefficients have a positive lower bound which depends only on the number $`C_0`$ in (60.7), not on the number of the gaps. The tools for such a formula and the count of zeros which gives the sign are known; for the credits see Part 10A, Section 52. For the equation (59.1) they are in R. F. Bikbaev, *Algebro-geometric inequalities arising in perturbation theory: The nonlinear Schrödinger equation*, Algebra i Analiz 5 (1993), no. 4, 67–82 (St. Petersburg Math. J. 5 (1994), no. 4, 719–732). By Theorem 1 there the function $`2\chi`$ (see 60.1) increases on the bands and has exactly one simple pole in every gap; the proof counts zeros as in Lemma 60.2. The function $`\Psi`$ of 60.2 is (35) there. For the Whitham equations the count of zeros is also in Y. Kodama, arXiv:solv-int/9709012v1, Lemma 4.1. With these tools one can show, as for the KdV equation, that $`D^2H_S^*(I)`$ is negative definite on $`ℝ^N`$ for every single $`I\in(0,\infty)^N`$ (a proof is in Section 5.4 of the first audit report, `AUDIT-PART-10C-1.md`). New, as far as we know, is a bound which does not depend on the number of the gaps. For the nondegeneracy of the frequencies for finitely many gaps see Theorem 3 of the paper of 1993 (for an even number of gaps which lie symmetrically to $`0`$); R. F. Bikbaev, *Nondegeneracy of amplitude-frequency modulation for finite-gap solutions of integrable nonlinear equations*, Mat. Zametki 59 (1996), no. 1, 53–61 (Math. Notes 59 (1996), 39–44; for the focusing equation); and, by its title, R. F. Bikbaev, *The frequency map for the integrable nonlinear Schrödinger equation and geometry of zeros of Abelian differentials*, Russ. J. Math. Phys. 4 (1996), no. 1, 3–12, which we have not read. (The papers of 1993 and in Mat. Zametki we have read in a machine-read text of the Russian originals, https://www.mathnet.ru/eng/aa398 and https://www.mathnet.ru/eng/mzm1693.)
3. *The role of (59.6).* By (59.6) $`\int|u|^2dx=\sum I_n(u)`$ is conserved, also for $`\varepsilon>0`$. So the actions can move only in directions $`h`$ with $`\sum h_n=0`$, and in these directions $`D^2H_S`$ is negative definite. This is the condition under which the variant of Theorem 19 in 61.1 is applied. For what is known about the method of Theorem 19 see 55.4 of Part 10B.
4. *Longer times: no bound by a power of $`\varepsilon`$.* The functional $`F`$ of Theorem 13 in Part 6 satisfies the hypotheses of Theorem 23 for every $`p\ge2`$. ((59.6) follows from the last statement of Lemma 35.1 in Part 6 and from $`𝒵(e^{i\theta}u)=e^{i\theta}𝒵(u)`$. The last formula is true because by (S2) and (S3) both sides, as functions of $`\theta`$, are the solution with the initial value $`𝒵(u)`$ of the system with the Hamiltonian $`-\int|u|^2dx=-\sum|z_n|^2`$.) This $`F`$ is not local. For every $`p\ge2`$ and every small $`\varepsilon`$ there are $`T\le\varepsilon^{-1}\ell^{C(p)}`$, $`\ell=\log\frac1\varepsilon`$, and a smooth solution on $`[0,T]`$ whose norm in $`H^p`$ is bounded independently of $`\varepsilon`$ (it even tends to $`0`$ as $`\varepsilon\to0`$) and for which eight fixed actions change by at least $`\ell^{-C(p)}`$. So for this $`F`$ and every $`b>0`$ the changes of the actions up to the time $`\varepsilon^{-1-b}`$ are not bounded by a power of $`\varepsilon`$, uniformly for all smooth initial values in a ball of $`H^p`$. This does not contradict Theorem 23, because these solutions, and so also the changes of their actions, tend to $`0`$ as $`\varepsilon\to0`$. For the KdV equation there are examples in which the changes do not tend to $`0`$ (Part 8, Theorem 16); for the equation (59.1) we have not carried this out.
5. *Other results.* M. Berti, T. Kappeler and R. Montalto (*Large KAM tori for perturbations of the defocusing NLS equation*, Astérisque 403 (2018), https://doi.org/10.24033/ast.1053, arXiv:1603.09252; we have read only the abstract and the introduction) prove that for small semilinear Hamiltonian perturbations, also without (59.6), many of the finite-dimensional tori $`𝒯(u)`$ persist. Theorem 24 says less about single solutions, but it holds for all initial values, also between these tori and for infinitely many open gaps. An earlier KAM theorem, in which the tori need not be small either, is due to T. Kappeler and Z. Liang (*A KAM theorem for the defocusing NLS equation*, J. Differential Equations 252 (2012), no. 6, 4068–4113, https://doi.org/10.1016/j.jde.2011.11.028; we have read only the abstract); according to the introduction of the paper of Berti, Kappeler and Montalto it is about analytic perturbations which do not depend on $`x`$ explicitly. D. Bambusi, A. Maiocchi and L. Turri (*A large probability averaging theorem for the defocusing NLS*, Nonlinearity 32 (2019), no. 10, 3661–3694, https://doi.org/10.1088/1361-6544/ab17e8, arXiv:1805.10072; we have read only the abstract) consider initial data in a set of large measure with respect to the Gibbs measure, for a defocusing polynomial nonlinearity. They prove that the moduli of the Fourier coefficients are approximately constant for times of the order $`\beta^{2+\varsigma}`$, $`\varsigma=\frac1{10}`$, where $`\beta`$ is the inverse of the temperature.

### 59.5 What is used from Part 10B

We state it here with the numbers of Part 10B, but with the indices $`n\inℤ`$ in the place of $`n\ge1`$. (The numbering of the coordinates plays no role in the proof of Theorem 19.)

Let $`a_n`$, $`n\inℤ`$, be positive numbers. $`E`$ is the space of the real sequences $`h=(h_n)`$ with $`|h|_E=\sum a_n|h_n|<\infty`$, $`E'`$ is the space of the real sequences $`\xi`$ with $`|\xi|_{E'}=\sup_n|\xi_n|/a_n<\infty`$, and $`\langle\xi,h\rangle=\sum\xi_nh_n`$. For a complex sequence $`z`$ let $`I(z)=(|z_n|^2)_n`$, and for a real sequence $`\xi`$ and $`r\inℝ`$ let $`R^\xi_rz=(e^{-ir\xi_n}z_n)_n`$. Let $`ℬ`$ be a set of complex sequences which is compact in the topology of coordinatewise convergence, with $`R^\xi_rℬ=ℬ`$ for all $`\xi`$ and $`r`$. The hypotheses are:

* (H0) $`I(z)\in E`$ for all $`z\inℬ`$, and $`I:ℬ\to E`$ is continuous. We put $`K=I(ℬ)`$.
* (H1) $`\omega_n(I)=\lambda_n+\Omega_n(I)`$ with real numbers $`\lambda_n`$ and a map $`\Omega=(\Omega_n)`$ of class $`C^1`$ from an open set $`W\subset E`$ to $`E'`$; $`W`$ contains, with any two points of $`K`$, the segment between them.
* (H2) If $`I\in K`$, $`h\in E`$, $`h\ne0`$, and if $`h_n=0`$ for all $`n`$ with $`I_n=0`$, then $`\langle D\Omega(I)h,h\rangle\ne0`$.
* (H3) $`X_n:ℬ\toℂ`$ are continuous functions. With $`g_n(z)=2\mathrm{Re}(\bar z_nX_n(z))`$ the map $`g=(g_n)`$ is continuous from $`ℬ`$ to $`E`$. There is a continuous function $`F:ℬ\toℝ`$ such that for all $`z\inℬ`$ and all $`\xi`$ with only finitely many $`\xi_n\ne0`$ the function $`r\mapsto F(R^\xi_rz)`$ is differentiable, with
```math
\frac d{dr}F(R^\xi_rz)=-\big\langle\xi,g(R^\xi_rz)\big\rangle .\qquad(55.1)
```

The system is
```math
z_n'=-i\,\omega_n(I(z))\,z_n+\varepsilon X_n(z)\qquad(n\inℤ),\qquad(55.2)
```
and a *solution in $`ℬ`$ on* $`[0,T]`$ is a map $`z:[0,T]\toℬ`$ whose coordinates are of class $`C^1`$ and satisfy (55.2).

**Theorem 19 (Part 10B).** *Assume* (H0) *to* (H3). *For all $`T_0,\delta>0`$ there is $`\varepsilon_0>0`$ such that for $`0<\varepsilon\le\varepsilon_0`$ and $`0<T\le T_0/\varepsilon`$ every solution $`z`$ of (55.2) in $`ℬ`$ on $`[0,T]`$ satisfies $`|I(z(t))-I(z(0))|_E\le\delta`$ for $`0\le t\le T`$.*

**From the proof of Theorem 19 (Part 10B, Section 56).** *Assume* (H0), (H1) *and* (H3), *and suppose that the conclusion of Theorem 19 is false for some $`T_0,\delta>0`$. Then there are $`\theta_1>0`$, a Lipschitz continuous map $`J:[0,\theta_1]\to E`$ with values in $`K`$ and with $`J(\theta_1)\ne J(0)`$, and for almost every $`\tau\in(0,\theta_1)`$ a probability measure $`\mu_\tau`$ on $`ℬ`$, such that for almost every $`\tau`$ the derivative $`J'(\tau)`$ exists in the norm of $`E`$ and the following is true.*

* (P1) $`J'(\tau)=\int_{ℬ}g\,d\mu_\tau`$ (Lemma 56.2(c)).
* (P2) *If $`J_n(\tau)=0`$, then* $`J_n'(\tau)=0`$ (Lemma 56.2(d)).
* (P3) $`\langle D\Omega(J(\tau))J'(\tau),J'(\tau)\rangle=0`$ ((56.4) in 56.3).

The proof of these statements does not use (H2). With (H2) they give $`J'(\tau)=0`$ for almost every $`\tau`$, so $`J(\theta_1)=J(0)`$, a contradiction. This proves Theorem 19.

*Section 60, the proof of Theorem 22 (strict concavity: a formula for the second derivative, the signs of its coefficients, and bounds which do not depend on the number of the open gaps), is in [NOTE-PART-10C-2.md](NOTE-PART-10C-2.md).*

---

## 61. Proof of Theorems 23 and 24

### 61.1 A variant of Theorem 19

*Theorem 19 remains true if* (H2) *is replaced by the following condition.*

* (H2') *There is $`\eta\in E'`$ with the following two properties. First, $`\langle\eta,g(z)\rangle=0`$ for all $`z\inℬ`$. Second, if $`I\in K`$, $`h\in E`$, $`h\ne0`$, $`\langle\eta,h\rangle=0`$, and if $`h_n=0`$ for all $`n`$ with $`I_n=0`$, then $`\langle D\Omega(I)h,h\rangle\ne0`$.*

*Proof.* Suppose that the conclusion is false for some $`T_0,\delta`$. We use the statements (P1) to (P3) of 59.5, whose proof does not need (H2). For almost every $`\tau`$ the vector $`h=J'(\tau)`$ satisfies $`\langle\eta,h\rangle=\int_{ℬ}\langle\eta,g\rangle\,d\mu_\tau=0`$ by (P1), $`h_n=0`$ if $`J_n(\tau)=0`$ by (P2), and $`\langle D\Omega(J(\tau))h,h\rangle=0`$ by (P3). So $`h=0`$ by (H2'). Hence $`J(\theta_1)=J(0)`$, a contradiction. (Compare Remark 3 in 56.4 of Part 10B.) $`\square`$

### 61.2 Proof of Theorem 23

Let $`p\ge2`$ and $`\rho>0`$. For real sequences $`\eta`$ let $`R^\eta_1z=(e^{-i\eta_n}z_n)_n`$, and
```math
ℬ_\rho=\{R^\eta_1𝒵(u):\|u\|_p\le\rho,\ \eta\inℝ^{ℤ}\},\qquad𝒯_\rho=𝒵^{-1}(ℬ_\rho)=\bigcup_{\|u\|_p\le\rho}𝒯(u).
```
By definition $`R^\xi_rℬ_\rho=ℬ_\rho`$ for all $`\xi`$ and $`r`$. The ball $`\{\|u\|_p\le\rho\}`$ is compact in $`H^{p-1}`$. By (S1), with $`m=p-1`$, its image under $`𝒵`$ is compact in $`𝔥^{p-1}`$. The map $`(\eta,z)\mapsto R^\eta_1z`$ is continuous from $`(ℝ/2\piℤ)^{ℤ}\times𝔥^{p-1}`$ to $`𝔥^{p-1}`$ (dominated convergence). So $`ℬ_\rho`$ is compact in $`𝔥^{p-1}`$, and by (S1) $`𝒯_\rho`$ is compact in $`H^{p-1}`$. A continuous bijection from a compact space to a Hausdorff space is a homeomorphism. So on $`ℬ_\rho`$ the topology of $`𝔥^{p-1}`$ is the topology of coordinatewise convergence. We apply 61.1 with $`ℬ=ℬ_\rho`$ and $`a_n=\langle n\rangle^2`$, so $`E=\ell^{1,2}`$.

*(H0)* holds, because $`𝔥^{p-1}\subset𝔥^1`$ and $`z\mapsto(|z_n|^2)_n`$ is continuous from $`𝔥^1`$ to $`\ell^{1,2}`$. *(H1).* We have $`\lambda_n=(2\pi n)^2`$ and $`\Omega(I)=\nabla H_S(I)-\lambda`$. By (S4) this is an analytic map from a neighbourhood $`W`$ of $`\ell^{1,2}_+`$ in $`E`$ to $`E'`$, and $`\ell^{1,2}_+`$ is convex.

*(H3).* For $`z\inℬ_\rho`$ let $`u=𝒵^{-1}(z)\in H^{p-1}`$ and
```math
X(z)=d𝒵(u)[-i\,\partial_{\bar u}F(u)] .
```
By (S1) and the hypothesis on $`F`$ this is a continuous map from $`ℬ_\rho`$ to $`𝔥^{p-1}\subset𝔥^1`$. For $`z,z'\in𝔥^1`$ and $`X,X'\in𝔥^1`$ we have $`\sum\langle n\rangle^2|2\mathrm{Re}(\bar z_nX_n-\bar z_n'X_n')|\le2|z-z'|_1|X|_1+2|z'|_1|X-X'|_1`$. So $`g=(2\mathrm{Re}(\bar z_nX_n))_n`$ is continuous from $`ℬ_\rho`$ to $`E`$. By (S2), with $`a=-i\,\partial_{\bar u}F(u)`$, we have for $`b\in H^{p-1}`$ and $`y=d𝒵(u)b`$
```math
dF(u)[b]=2\mathrm{Re}\,\int\bar b\,\partial_{\bar u}F(u)\,dx=2\mathrm{Im}\,\int\bar a\,b\,dx=2\sum_n\,\mathrm{Im}(\bar X_ny_n).\qquad(61.1)
```
If only finitely many $`\xi_n`$ are different from $`0`$, then $`r\mapsto u(r)=𝒵^{-1}(R^\xi_rz)`$ is a $`C^1`$ curve in $`H^{p-1}`$, and $`y=d𝒵(u(r))[u'(r)]`$ has the coordinates $`-i\xi_nz_n(r)`$, where $`z(r)=R^\xi_rz`$. So (61.1) gives $`\frac d{dr}F(u(r))=-\sum\xi_n\,2\mathrm{Re}(\bar X_nz_n(r))=-\langle\xi,g(z(r))\rangle`$. This is (55.1) for the function $`F\circ𝒵^{-1}`$, which is continuous on $`ℬ_\rho`$.

*(H2').* Let $`\eta_n=1`$ for all $`n`$; $`\eta\in E'`$. By (S3) $`\sum_ng_n(z)`$ is the derivative of $`\int|u|^2dx`$ in the direction $`-i\,\partial_{\bar u}F(u)`$, so
```math
\langle\eta,g(z)\rangle=2\mathrm{Re}\,\int\bar u\,(-i)\,\partial_{\bar u}F(u)\,dx=2\mathrm{Re}\,\int\overline{iu}\;\partial_{\bar u}F(u)\,dx=dF(u)[iu]=0
```
by (59.6). For $`I\in K`$ and $`h\in E`$ with $`h\ne0`$ and $`\sum h_n=0`$ we have $`\langle D\Omega(I)h,h\rangle=D^2H_S(I)(h,h)<0`$ by Theorem 22(i).

*Solutions.* Let $`u`$ be a solution of (59.4) in $`H^p`$ on $`[0,T]`$ with $`\|u(t)\|_p\le\rho`$. We show that $`z(t)=𝒵(u(t))`$ is a solution of (55.2) in $`ℬ_\rho`$. Let $`𝟏_n`$ be the $`n`$-th unit sequence, $`W_n(u)=d𝒵(u)^{-1}[𝟏_n]`$ and $`W_n^*(u)=d𝒵(u)^{-1}[i𝟏_n]`$. By (S1) they belong to $`H^{p-1}`$ and depend continuously on $`u\in H^{p-1}`$. By (S2) with $`a=W_n`$ and $`a=W_n^*`$
```math
dz_n(u)[b]=-\mathrm{Im}\,\int\overline{W_n^*(u)}\,b\,dx+i\,\mathrm{Im}\,\int\overline{W_n(u)}\,b\,dx .\qquad(61.2)
```
The right side is defined for all $`b\in H^{1-p}`$. Since $`u\in C([0,T],H^{p-1})`$, equation (59.4) shows that $`u\in C^1([0,T],H^{p-3})`$, and $`H^{p-3}\subset H^{1-p}`$ because $`p\ge2`$. We have
```math
z_n(u(t'))-z_n(u(t))=\int_0^1dz_n\big(u(t)+\sigma(u(t')-u(t))\big)\big[u(t')-u(t)\big]\,d\sigma .
```
We divide by $`t'-t`$. For $`t'\to t`$ the functions $`W_n`$ and $`W_n^*`$ at the point $`u(t)+\sigma(u(t')-u(t))`$ converge in $`H^{p-1}`$, uniformly in $`\sigma`$, and $`(u(t')-u(t))/(t'-t)`$ converges in $`H^{1-p}`$. So $`z_n(u(t))`$ is of class $`C^1`$ and
```math
z_n'=dz_n(u)[iu_{xx}-2i|u|^2u]+\varepsilon X_n(z).
```
Here $`dz_n(u)[b]`$ is defined by (61.2). For smooth $`u`$ the first term is $`-i\omega_n(I(u))z_n(u)`$ with $`\omega=\nabla H_S`$. Indeed, let $`a=-i\,\partial_{\bar u}H_S(u)`$, $`x=d𝒵(u)a`$, $`b\in H^1`$ and $`y=d𝒵(u)b`$. As in (61.1) $`dH_S(u)[b]=2\sum\,\mathrm{Im}(\bar x_ny_n)`$, and by (S4) $`dH_S(u)[b]=\sum\omega_n\,2\mathrm{Re}(\bar z_ny_n)=2\sum\,\mathrm{Im}\,\big(\overline{(-i\omega_nz_n)}\,y_n\big)`$. Since $`y`$ is an arbitrary element of $`𝔥^1`$, $`x_n=-i\omega_nz_n`$. Both expressions are continuous functions of $`u\in H^{p-1}`$, so they are equal for all $`u\in H^{p-1}`$.

*End of the proof.* Suppose that Theorem 23 is false. Then there are $`\varepsilon_j\to0`$, solutions $`u_j`$ of (59.4) with $`\varepsilon=\varepsilon_j`$ in $`H^p`$ on $`[0,t_j]`$, $`t_j\le T_0/\varepsilon_j`$, with $`\|u_j(t)\|_p\le\rho`$, for which at the time $`t_j`$ one of the two quantities in (59.5) is larger than $`\delta`$. By 61.1 $`\sum\langle n\rangle^2|I_n(u_j(t_j))-I_n(u_j(0))|\to0`$. We may assume that $`u_j(0)\to u_*`$ and $`u_j(t_j)\to w`$ in $`H^{p-1}`$. By (S1) $`𝒵(u_j(0))\to𝒵(u_*)`$ and $`𝒵(u_j(t_j))\to𝒵(w)`$ in $`𝔥^{p-1}`$. So $`I(u_j(0))\to I(u_*)`$ and $`I(u_j(t_j))\to I(w)`$ in the norm $`\sum\langle n\rangle^{2p-2}|h_n|`$. Hence $`I(w)=I(u_*)`$, and the first quantity in (59.5) tends to $`0`$. Moreover $`𝒵(w)=R^\eta_1𝒵(u_*)`$ for some real sequence $`\eta`$. Let $`w_j=𝒵^{-1}(R^\eta_1𝒵(u_j(0)))`$. Then $`w_j\in𝒯(u_j(0))`$ and $`w_j\to w`$ in $`H^{p-1}`$. So $`\|u_j(t_j)-w_j\|_{p-1}\to0`$, and the second quantity tends to $`0`$, too. This is a contradiction. $`\square`$

### 61.3 Local solutions, and the integral of order $`p`$

Let $`0\le\varepsilon\le1`$ and $`\Phi(u)=2|u|^2u+\varepsilon g(x,|u|^2)u`$. The constants in 61.3 do not depend on $`\varepsilon`$.

**Lemma 61.1.** (i) *For every integer $`q\ge1`$ and $`u_0\in H^q`$ the equation (59.7) has a unique solution $`u`$ with $`u(0)=u_0`$ on a maximal interval $`[0,T^*)`$, $`u\in C([0,T^*),H^q)`$. If $`u_0`$ belongs to several of these spaces, then $`T^*`$ is the same for all of them. If $`T^*<\infty`$, then $`\|u(t)\|_1`$ is unbounded on $`[0,T^*)`$.*
(ii) *If $`u_0^k\to u_0`$ in $`H^q`$ and $`0<T<T^*`$, then the solutions $`u^k`$ with $`u^k(0)=u^k_0`$ exist on $`[0,T]`$ for large $`k`$, and $`u^k\to u`$ in $`C([0,T],H^q)`$.*
(iii) *For $`q\ge2`$ we have $`\|\Phi(u)\|_q+\|g(x,|u|^2)u\|_q\le C_q(\|u\|_{q-1})(1+\|u\|_q)`$ with an increasing function $`C_q`$. For $`q=1`$ this is true with $`C_1(\|u\|_1)`$.*

*Proof.* $`e^{it\partial_x^2}`$ is a unitary group in $`H^q`$, and for $`q\ge1`$ the map $`\Phi`$ is Lipschitz continuous on bounded subsets of $`H^q`$. So the existence, the uniqueness and (ii) are the standard facts on semilinear equations, and if $`T^*<\infty`$, then $`\|u(t)\|_q`$ is unbounded. (iii) For $`q=1`$ this is clear. Let $`q\ge2`$. $`\partial_x^q\Phi(u)`$ is a sum of products of a function which is bounded by $`C(\|u\|_{L^\infty})`$ and of derivatives of $`u`$ and $`\bar u`$ whose orders are $`\ge1`$ and have a sum $`\le q`$. If one of the orders is $`q`$, there is no other derivative. If all are $`\le q-1`$, then at most one of them is $`q-1`$, or $`q=2`$ and there are two factors of order $`1`$; then we use $`\|u_x\|_{L^\infty}\|u_x\|_0\le C\|u\|_2\|u\|_1`$. The derivatives of order $`\le q-2`$ are bounded by $`C\|u\|_{q-1}`$. This proves (iii). By (iii) $`\|u(t)\|_q\le\|u_0\|_q+\int_0^tC_q(\|u\|_{q-1})(1+\|u\|_q)\,dt'`$ for $`q\ge2`$. So $`\|u\|_q`$ is bounded on every bounded interval on which $`\|u\|_{q-1}`$ is bounded. Now let $`u_0\in H^q`$, and let $`T_j^*`$ be the end of the maximal interval in $`H^j`$, $`1\le j\le q`$. By the uniqueness $`T_j^*\le T_{j-1}^*`$. If $`T_j^*<T_{j-1}^*`$, then $`\|u\|_{j-1}`$ is bounded on $`[0,T_j^*]`$, so $`\|u\|_j`$ is bounded on $`[0,T_j^*)`$, a contradiction. So all $`T_j^*`$ are equal, and this gives the remaining claims of (i). $`\square`$

In particular the solutions with smooth initial values are smooth.

**Lemma 61.2.** *Let $`p\ge2`$. There is a functional $`J_p(u)=\int(|\partial_x^pu|^2+P)\,dx`$ on the smooth functions, which is constant along the smooth solutions of (59.1), where $`P`$ is a polynomial in $`u,\bar u`$ and their derivatives of order $`\le p-1`$, such that*
```math
\Big|\int P\,dx\Big|\le𝒞,\qquad\big|dJ_p(u)[-ig(x,|u|^2)u]\big|\le𝒞\,(1+\|u\|_p^2),\qquad𝒞=C(\|u\|_{p-1}),\qquad(61.3)
```
*with an increasing function $`C(\cdot)`$ which depends only on $`p`$ and $`g`$.*

*Proof.* Let $`(-1)^{p+1}J_p`$ be the Hamiltonian $`H_{2p+1}`$ of the hierarchy of (59.1) in [M1]. By [M1], Theorem 4, it is, up to a constant factor, the sum of the numbers $`\frac1{(2p+1)\pi}\oint_{\Gamma_n}\lambda^{2p+1}\Delta'(\Delta^2-4)^{-1/2}d\lambda`$. These depend only on $`\Delta(\cdot,u)`$.

*$`\Delta(\lambda,u(t))`$ is constant along the smooth solutions of (59.1).* This is due to V. E. Zakharov and A. B. Shabat; we give the short proof. The equation $`L(u)f=\lambda f`$ is $`f_x=𝖴f`$ with the first of the two matrices
```math
𝖴=\begin{pmatrix}-i\lambda&iu\\-i\bar u&i\lambda\end{pmatrix},\qquad𝖵=2\lambda\,𝖴+\begin{pmatrix}-i|u|^2&-u_x\\-\bar u_x&i|u|^2\end{pmatrix}.
```
For a smooth solution $`u(t,x)`$ of (59.1) one computes that $`𝖴_t-𝖵_x+𝖴𝖵-𝖵𝖴=0`$ for every $`\lambda`$. Let $`𝖬(t,x)`$ be the fundamental solution, i.e. $`𝖬_x=𝖴𝖬`$ and $`𝖬(t,0)=1`$. Then $`𝖭=𝖬_t-𝖵𝖬+𝖬\,𝖵(t,0)`$ satisfies $`𝖭_x=𝖴𝖭`$ and $`𝖭(t,0)=0`$, so $`𝖭=0`$. Since $`𝖵(t,1)=𝖵(t,0)`$, we get $`𝖬_t=𝖵(t,0)\,𝖬-𝖬\,𝖵(t,0)`$ at $`x=1`$. So the trace $`\Delta`$ of $`𝖬(t,1)`$ does not depend on $`t`$.

*The form of $`J_p`$.* By [M1], Corollary 22, $`J_p`$ has the form in the lemma, and $`P`$ is homogeneous of degree $`2p+2`$ if $`u`$, $`\bar u`$ and $`\partial_x`$ each count as one degree; every monomial has the same degree in $`u`$ and in $`\bar u`$. A factor of order $`p-1`$ counts as $`p`$. If a monomial contained three such factors, it would contain a fourth factor, because the number of the factors is even, and the degree would be at least $`3p+1>2p+2`$. So every monomial contains at most two factors of order $`p-1`$. The other factors are bounded by $`C\|u\|_{p-1}`$. This gives the first estimate.

Let $`v=-ig(x,|u|^2)u`$. By Lemma 61.1(iii) $`\|v\|_p\le𝒞(1+\|u\|_p)`$ and $`\|v\|_{p-1}\le𝒞`$. The first term of $`dJ_p(u)[v]`$ is $`2\mathrm{Re}\,\int\partial_x^pu\,\overline{\partial_x^pv}\,dx`$, which is at most $`𝒞(1+\|u\|_p^2)`$. The other terms are integrals of $`\partial_x^jv`$ or $`\partial_x^j\bar v`$, $`j\le p-1`$, times a derivative of $`P`$ with respect to $`\partial_x^ju`$ or $`\partial_x^j\bar u`$. For $`j\le p-2`$ this derivative of $`P`$ contains at most two factors of order $`p-1`$, so its $`L^1`$ norm is at most $`𝒞`$, and $`|\partial_x^jv|\le C\|v\|_{p-1}\le𝒞`$. For $`j=p-1`$ it contains at most one factor of order $`p-1`$, so its $`L^2`$ norm is at most $`𝒞`$, and $`\|\partial_x^{p-1}v\|_0\le𝒞`$. $`\square`$

### 61.4 Proof of Theorem 24

The proof follows 57.6 of Part 10B; it is complete here. The constants are chosen in the order $`R`$, $`M`$, $`R'`$, $`\varepsilon_0`$. Let $`𝒯_R`$ be the union of the tori $`𝒯(u_0)`$ with $`\|u_0\|_p\le R`$. It is compact in $`H^{p-1}`$ by 61.2. Let
```math
M=1+\max\{\|w\|_{p-1}:w\in𝒯_R\} .
```

*The number $`R'`$.* Let $`𝒞_M\ge1`$ be a number such that (61.3) holds with $`𝒞_M`$ in the place of $`𝒞`$ for all smooth $`u`$ with $`\|u\|_{p-1}\le M+1`$. Let $`0<\varepsilon\le1`$, and let $`u`$ be a smooth solution of (59.7) on $`[0,T]`$, $`T\le T_0/\varepsilon`$, with $`\|u(0)\|_p\le R+1`$ and $`\|u(t)\|_{p-1}\le M+1`$ for $`0\le t\le T`$. Let $`Y(t)=J_p(u(t))+𝒞_M+(M+1)^2+1`$. Since $`\|u\|_p^2\le\|\partial_x^pu\|_0^2+\|u\|_0^2`$ and $`\|\partial_x^pu\|_0\le(2\pi)^p\|u\|_p`$,
```math
Y\ge1+\|u\|_p^2,\qquad Y(0)\le Y_0:=(2\pi)^{2p}(R+1)^2+2\,𝒞_M+(M+1)^2+1 .
```
$`J_p`$ is constant along the solutions for $`\varepsilon=0`$, so $`Y'=\varepsilon\,dJ_p(u)[-ig(x,|u|^2)u]\le\varepsilon\,𝒞_MY`$. Hence
```math
\|u(t)\|_p\le R':=Y_0^{1/2}e^{𝒞_MT_0/2}\qquad(0\le t\le T).\qquad(61.4)
```
*The same estimate* (61.4) *holds for every solution $`u\in C([0,T],H^p)`$ of (59.7), $`0<\varepsilon\le1`$, $`T\le T_0/\varepsilon`$, with $`\|u(0)\|_p\le R`$ and $`\|u(t)\|_{p-1}\le M`$ for $`0\le t\le T`$.* Indeed, let $`u_0^k\to u(0)`$ in $`H^p`$ with smooth $`u_0^k`$. By Lemma 61.1(ii) the solutions $`u^k`$ converge to $`u`$ in $`C([0,T],H^p)`$, and for large $`k`$ (61.4) holds for $`u^k`$.

*The number $`\varepsilon_0`$.* Let $`\varepsilon_0\le1`$ be a number for which Theorem 23 holds with $`\rho=R'`$, the given $`T_0`$, and $`\min(\delta,\frac12)`$ in the place of $`\delta`$. ($`F(u)=\int𝖦(x,|u|^2)dx`$ satisfies the hypotheses of Theorem 23: since $`p-1\ge1`$, $`u\mapsto g(x,|u|^2)u`$ is continuous from $`H^{p-1}`$ to $`H^{p-1}`$.)

*Conclusion.* Let $`0<\varepsilon\le\varepsilon_0`$, $`\|u_0\|_p\le R`$, and let $`u\in C([0,T^*),H^p)`$ be the solution on the maximal interval. We have $`\|u_0\|_{p-1}\le M-1`$. Let $`t_1>0`$ be the supremum of the numbers $`t<T^*`$, $`t\le T_0/\varepsilon`$, for which $`\|u(s)\|_{p-1}\le M`$ for all $`s\in[0,t]`$. By (61.4) $`\|u(t)\|_p\le R'`$ for $`0\le t<t_1`$. So Theorem 23 can be applied on $`[0,T]`$ for every $`T<t_1`$. It gives (59.5) and, since $`𝒯(u_0)\subset𝒯_R`$,
```math
\|u(t)\|_{p-1}\le(M-1)+\tfrac12=M-\tfrac12\qquad(0\le t< t_1).
```
If $`t_1=T^*`$, then $`T^*<\infty`$ and $`\|u\|_1`$ is bounded on $`[0,T^*)`$, in contradiction to Lemma 61.1. So $`t_1<T^*`$. If $`t_1<T_0/\varepsilon`$, then by continuity $`\|u\|_{p-1}\le M`$ on a longer interval, in contradiction to the choice of $`t_1`$. So $`t_1=T_0/\varepsilon<T^*`$, and by continuity $`\|u(t)\|_p\le R'`$ and (59.5) hold for $`0\le t\le T_0/\varepsilon`$. The uniqueness and the last claim of the theorem are contained in Lemma 61.1. $`\square`$

*A second proof* of Theorems 23 and 24 is in Section 4 of the second audit report (`AUDIT-PART-10C-2.md`). It is due to the auditor, an AI agent, and it was read by the author only. The change of the phase $`\tilde z(t)=e^{4iSt}z(t)`$, $`S=\sum I_n`$, leads to the Hamiltonian $`H_S-2(\sum I_n)^2`$, whose second derivative is negative definite in all directions by (59.3); so Theorem 19 can be used as it stands. The bound in $`H^p`$ is derived from the theorem of T. Kappeler, B. Schaad and P. Topalov that $`𝒵`$ minus its linear part gains one derivative (arXiv:1505.04455v1, Theorem 1.1; see also [KaMo], Theorem 1.1), without the integrals of the hierarchy.

*Proof of Corollary 24.1.* Let $`\varepsilon_1>\varepsilon_2>\dots`$ be numbers with $`\varepsilon_k\to0`$ such that Theorem 24 holds for $`T_0=k`$, $`\delta=1/k`$ with $`\varepsilon_0=\varepsilon_k`$. Put $`T(\varepsilon)=k`$ for $`\varepsilon_{k+1}<\varepsilon\le\varepsilon_k`$. $`\square`$

---

## 62. What remains open, claims, delicate steps

### 62.1 What remains open

1. *Rates and longer times.* We have no estimate for the $`o(1)`$ and for $`T(\varepsilon)`$, and about the times beyond $`T(\varepsilon)/\varepsilon`$ we know only what is said in 59.4, comment 4. For perturbations as general as in Theorem 23 there is no rate which holds for all of them. This follows from an example of an auditor of Part 10B (Remark 3 in 55.1 there), which one applies to solutions with three open gaps and to functions $`F(u)=\Phi(z_0(u),z_1(u),z_2(u))`$ with $`\Phi(e^{i\theta}z)=\Phi(z)`$; for them the conservation of $`\sum I_n`$ leaves a system with two degrees of freedom. For the local perturbations of Theorem 24 we do not know whether a rate is possible. (Heuristically, near a resonance between two modes the actions change by an amount of the order $`\sqrt\varepsilon`$, as in a pendulum. So we do not expect a better rate than $`\sqrt\varepsilon`$. We have not proved this.)
2. *Perturbations without* (59.6), for example $`\varepsilon\,V(x)\bar u`$ or $`\varepsilon\cos(2\pi x)`$. Then $`\sum I_n`$ is in general not conserved. At small actions with at least two open gaps $`D^2H_S`$ is indefinite on the possible directions $`h`$, so the condition (H2) of Theorem 19 is not satisfied. The conservation of the energy gives one more equation for $`h=J'(\tau)`$, $`\langle\nabla H_S(I),h\rangle=0`$ (Remark 3 in 56.4 of Part 10B), but at small actions with $`I_{-1},I_0,I_1>0`$ this is not sufficient either: $`D^2H_S(0)`$ is positive on $`h=𝟏_0`$ and negative on $`h=𝟏_1-𝟏_{-1}`$, and both are orthogonal to $`\nabla H_S(0)=((2\pi n)^2)_n`$. By continuity, for small actions $`D^2H_S(I)`$ is indefinite on the plane of the vectors $`h`$ with $`\langle\nabla H_S(I),h\rangle=0`$ and $`h_n=0`$ for $`|n|>1`$. So $`D^2H_S(I)(h,h)=0`$ for some $`h\ne0`$ in this plane.
3. *Local perturbations which contain derivatives of $`u`$.*
4. *The concavity of $`H_S^*`$ at the points of $`\ell^2_+`$ which do not belong to $`\ell^1`$,* see 59.4, comment 1.
5. *The focusing equation.* The operator $`L(u)`$ is then not self-adjoint, and nothing here applies.

*Proof of the statement on rates in item 1.* Let $`\Phi`$ be a real function of class $`C^1`$ of $`(z_0,z_1,z_2)`$ with compact support in $`\{z_0z_1z_2\ne0\}`$ and $`\Phi(e^{i\theta}z)=\Phi(z)`$. Then $`F`$ satisfies the hypotheses of Theorem 23. Indeed, (59.6) holds because $`𝒵(e^{i\theta}u)=e^{i\theta}𝒵(u)`$ (59.4, comment 4), and by (S2) $`\partial_{\bar u}F(u)=i\,d𝒵(u)^{-1}[X]`$, where $`X_n=-i\,\partial\Phi/\partial\bar z_n`$ for $`n=0,1,2`$ and $`X_n=0`$ for all other $`n`$; by (S1) this is a continuous map from $`H^{p-1}`$ to $`H^{p-1}`$. The set of the $`u`$ with $`z_n(u)=0`$ for $`n\ne0,1,2`$ is invariant. Let $`z_n=\sqrt{I_n}\,e^{-i\theta_n}`$ and $`\Phi=G(\theta_0-\theta_2,\theta_1-\theta_2,I_0,I_1)\,\kappa(I_0+I_1+I_2)`$ with $`\kappa=1`$ near a number $`N>0`$. On $`\{I_0+I_1+I_2=N\}`$ the equations for $`\psi=(\theta_0-\theta_2,\theta_1-\theta_2)`$ and $`J=(I_0,I_1)`$ are $`\psi'=\nabla h_N(J)+\varepsilon\,\partial_JG`$, $`J'=-\varepsilon\,\partial_\psi G`$, where $`h_N(J)`$ is $`H_S`$ at the actions $`I_0=J_1`$, $`I_1=J_2`$, $`I_2=N-J_1-J_2`$ (and $`I_n=0`$ for all other $`n`$). For small $`N`$ the gradient $`\nabla h_N=(\omega_0-\omega_2,\omega_1-\omega_2)`$ is close to $`(-16\pi^2,-12\pi^2)`$, so it does not vanish. This is all that the construction for two-gap solutions in Section 5.2 of the audit report `AUDIT-PART-10B-1.md` uses: a short arc of a level curve of $`h_N`$, and a tube around the curve $`\psi^*`$ with $`\psi^*{}'=\nabla h_N`$. $`\square`$

### 62.2 Claims

*Claims.* Theorems 22, 23 and 24, Corollary 24.1, the variant of Theorem 19 in 61.1, Lemmas 60.1, 60.2, 60.4, 61.1 and 61.2, and Proposition 60.3. No computer-assisted step.

*Tests (not needed for the proofs; the programs are in the folder `checks/part-10C`).* The formula (60.5) was compared numerically, for random positions of one to four gaps, with difference quotients of $`4\sum h_ke_k`$ along a curve $`I+sh`$. The relative differences were smaller than $`10^{-8}`$, and all $`\rho_k`$ were negative. Before the audits two AI agents read this part for the author; one of them compared (60.5) with second differences of $`H_S`$ with an own program, for one to three gaps. The equation (59.7) with $`g=8\cos(2\pi x)`$ was simulated for 24 initial values $`u_0=\sqrt{40-b}+\sqrt b\,e^{2\pi ix+0.7i}`$, $`28\le b\le38.8`$, up to the time $`2/\varepsilon`$. For $`b`$ near $`37`$ two frequencies of the unperturbed equation are equal, $`\omega_{-1}=\omega_0`$. The largest change of an action $`I_n`$, $`|n|\le2`$, was about $`4.5`$, $`3.3`$, $`2.1`$, $`1.1`$ for $`\varepsilon=0.08`$, $`0.04`$, $`0.02`$, $`0.01`$. (With 32 values $`33\le b\le39`$ the last number is $`1.57`$.) For $`\varepsilon=0`$ and four of these initial values the computed changes up to the time $`200`$ were smaller than $`10^{-3}`$. These numbers agree with Theorem 24; they prove nothing.

### 62.3 Facts which are quoted from the literature, and their sources

1. *The Birkhoff coordinates, (S1), (S2), (S4):* [KST], Theorem 2.1; [KaMo], Theorem 1.1. Both papers attribute them to B. Grébert and T. Kappeler. For $`m=0`$ see also [GKP], Section 15 and Theorems 18.1 and 18.3. The analytic extension which (S4) speaks of is proved in 60.6.
2. *(S3):* [GKP], Proposition 13.4; [M1], Introduction.
3. *The discriminant and the spectrum of $`L(u)`$ on the functions of period $`2`$:* $`\Delta`$ is analytic in $`(\lambda,u)`$ ([GKP], Theorem 1.1); the asymptotics of $`\Delta^2-4`$ and $`\Delta'`$ ([GKP], Lemma 3.1); the Counting Lemma for the eigenvalues, uniform in a neighbourhood of every $`u\in L^2`$ ([GKP], Lemma 3.2); $`\sum|\lambda_n^\pm-\pi n|^2`$ is locally bounded ([GKP], Proposition 3.3); $`\Delta`$ is real for real $`\lambda`$, the $`\lambda_n^\pm`$ are real, their order, $`\Delta(\lambda_n^\pm)=2(-1)^n`$, and their continuity on $`L^2`$ ([GKP], Section 5 and Proposition 5.5). That $`\Delta'`$ has exactly one zero in every $`G_n`$ is proved in 60.1. Most of these facts are also stated in [M1], Section 2, without proof and with a reference to the book of B. Grébert and T. Kappeler: $`\lambda_n^\pm=\pi n+\ell^2_n`$; for real potentials the order of the $`\lambda_n^\pm`$ and the position of the zeros of $`\Delta'`$; and for all potentials in a neighbourhood of a given real one common disjoint discs $`U_n`$ with centres on the real axis, $`\lambda_n^\pm\in U_n`$ and $`\mathrm{dist}(U_n,U_m)\ge|n-m|/c`$. (With the compactness of the set $`𝒬`$ in 60.4 this gives the first claim of Lemma 60.4 directly.) Proofs are also in [M2], there for potentials with Fourier coefficients in $`\ell^p`$, $`1<p<\infty`$; we need $`p=2`$. Theorem 1.1 is the Counting Lemma, uniform in a neighbourhood, Theorem 1.2 is the local bound for $`\sum|\lambda_n^\pm-\pi n|^2`$, Lemma 8.1 contains the analyticity of $`\Delta`$ and the asymptotics, and Lemma 8.2 the continuity and the order of the $`\lambda_n^\pm`$. Theorem 1.1 gives, for real potentials and $`|n|\le n_0`$, the estimate $`|\lambda_n^\pm|<\pi n_0+\frac\pi2`$ instead of $`|\lambda_n^\pm|<\pi n_0+\frac\pi4`$; with this the second case in the proof of Lemma 60.4 reads $`\pi(|j|-n_0)-\frac{3\pi}4\ge\frac\pi4(|j|-n_0)`$. The equation $`\Delta(\lambda_n^\pm)=2(-1)^n`$ is used in the proof of Lemma 8.2 (as (2.5)) without a proof for $`p=2`$. It follows from the continuity: $`\Delta(\lambda_n^\pm(u))`$ has only the values $`\pm2`$, depends continuously on $`u\in L^2`$, and is $`2(-1)^n`$ for $`u=0`$.
4. *The actions.* $`I_n=\frac1\pi\oint_{\Gamma_n}\lambda\,\Delta'(\Delta^2-4)^{-1/2}d\lambda`$ is nonnegative, and $`I_n=0`$ if and only if $`\gamma_n=0`$ ([GKP], Theorem 13.1; [M1], Section 2). In [GKP], Section 15, the Birkhoff coordinates are defined with these $`I_n`$, so that $`I_n=\frac12(x_n^2+y_n^2)`$. The actions $`|z_n|^2`$ in [KST] and [KaMo] are the same functions. Both papers quote the coordinates from the book of B. Grébert and T. Kappeler, and [M1] recalls from this book the coordinates with $`I_n=\frac12(x_n^2+y_n^2)`$ (Introduction) and the definition of these $`I_n`$ by the contour integrals (Section 2).
5. *The map $`u\mapsto I(u)`$ from $`L^2`$ to $`\ell^1`$ is proper:* proved in 60.4 from (S1); see also [GKP], Proposition 18.2.
6. *The trace formulas* in 60.1(b) and 61.3 and the form of the integrals $`H_{2p+1}`$: [M1], formula (2), Theorem 4, Corollary 22 and Appendix B.
7. *$`\Delta`$ is constant along the smooth solutions of (59.1)* (V. E. Zakharov and A. B. Shabat): proved in 61.3.
8. *The extension of $`H_S^*`$ to a neighbourhood of $`\ell^1_+`$ in $`\ell^2`$,* only for Theorem 22(ii): [M2], Theorem 18.3(ii). See also the remark in 60.6.

About the kind of these sources: [KST], [KaMo] and [M1] are printed articles, which we have read in their arXiv versions. [GKP] is an arXiv text, and [M2] is a dissertation. The standard printed source for the items 1 to 5 is the book of B. Grébert and T. Kappeler, *The defocusing NLS equation and its normal form*, EMS Series of Lectures in Mathematics 2014, https://doi.org/10.4171/131, to which [KST], [KaMo], [M1] and [M2] refer. We have not read this book.

### 62.4 Delicate steps

1. *The term $`4(\sum h_k)^2`$ in (60.5)* comes from the point $`\lambda=\infty`$: here $`\Psi\dot w`$ is only $`O(\lambda^{-1})`$, while the corresponding function for the KdV equation (53.2 in Part 10A) is $`O(\lambda^{-2})`$.
2. *The factors in (b)*, $`\sum I_k=-2c_1`$ and $`H_S=-8c_3`$, were also checked with $`u=Ae^{2\pi ilx}`$ with an integer $`l`$, where one gap is open, $`w=\pi l'+\sqrt{(\lambda-\pi l')^2-A^2}`$ with $`l'=-l`$, $`I_{l'}=A^2`$ and $`H_S=(2\pi l)^2A^2+A^4`$.
3. *The lower bound* in Proposition 60.3 depends on the gaps only through (60.7), and Lemma 60.4 gives (60.7) uniformly, because the set of the potentials is compact in $`L^2`$.
4. *Theorem 23 is applied to the solution on $`[0,T]`$, $`T<t_1`$, with the ball of radius* $`R'`$, and $`R'`$ does not depend on $`\varepsilon_0`$.

### References

* Used in the proofs: Part 10B (`NOTE-PART-10B.md`), Theorem 19 and Section 56, see 59.5. Mentioned: Part 10A (`NOTE-PART-10A.md`), Theorem 18 and Sections 52 and 53; Part 10B, Theorems 20 and 21, 55.4 and 57.6; Part 6 (`NOTE-PART-6.md`), (37.1), Lemma 35.1 and Theorem 13; Part 8 (`NOTE-PART-8.md`), Theorem 16.
* [GKP] B. Grébert, T. Kappeler, J. Pöschel, *Normal form theory for the NLS equation*, arXiv:0907.3938v1. Read: Sections 1 to 3, 5, 12, 13, 15 and 18, in part.
* [KaMo] T. Kappeler, R. Montalto, *Canonical coordinates with tame estimates for the defocusing NLS equation on the circle*, Int. Math. Res. Not. IMRN, https://doi.org/10.1093/imrn/rnw233, arXiv:1607.04454v1. Read: Section 1 of the arXiv version.
* [KST] T. Kappeler, B. Schaad, P. Topalov, *Scattering-like phenomena of the periodic defocusing NLS equation*, Math. Res. Lett. 24 (2017), no. 3, 803–826, https://doi.org/10.4310/MRL.2017.v24.n3.a9, arXiv:1505.07394v1. Read: Sections 1 and 2 of the arXiv version.
* [M1] J.-C. Molnar, *New estimates of the nonlinear Fourier transform for the defocusing NLS equation*, Int. Math. Res. Not. IMRN 2015, no. 17, 8309–8352, https://doi.org/10.1093/imrn/rnu208, arXiv:1403.1369v2. Read: Sections 1, 2 and Appendix B of the arXiv version.
* [M2] J. C. Molnar, *Features of the nonlinear Fourier transform for the dNLS equation*, Dissertation, Universität Zürich 2016, https://doi.org/10.5167/uzh-126931; openly available on the author's page, https://janbernloehr.de/Download/fs16/diss.pdf (145 pages), and this is the copy which we have read. Read: the introduction, Sections 1, 3, 8, 14 and 18 and the end of Section 21, in part. The conjecture which is quoted in 59.4 is attributed there to E. Korotyaev, *Hamiltonian and small action variables for dNLS on the circle*, Int. Math. Res. Not. IMRN 2013, no. 10, 2203–2239, and to E. Korotyaev, S. Kuksin, *KdV Hamiltonian as a function of actions*, J. Dyn. Control Syst. 22 (2016), 661–682; of the first paper we have seen only the arXiv version 0911.5235v1, which does not contain the conjecture; the second paper states it for the KdV equation (arXiv:1110.4475v1, Remark 5).
