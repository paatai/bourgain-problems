# Part 6. The KdV equation and the defocusing cubic Schrödinger equation on the circle with an analytic Hamiltonian perturbation of size $`\varepsilon`$: small smooth solutions whose actions change within the time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$

**The perturbations in this part, one for the KdV equation and one for the defocusing cubic nonlinear Schrödinger equation, are constructed for this purpose and are not local. Kuksin's Problems 7.5 and 7.6, which are about local perturbations of the KdV equation, stay open.**

*Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). Three other AI agents, who had no part in writing the text, audited it. Each of them read the whole text once and examined one part line by line. The first auditor examined Section 34 (`AUDIT-PART-6-A.md`). This auditor found no error and no gap, and no constant has to be changed; the proof of Lemma 34.2 used standard facts about Finsler metrics without proof and without a source, and the auditor wrote out a complete proof, which is now in 34.7. The second auditor examined Sections 35 and 36, with Theorem 12 and Corollary 12.1, (`AUDIT-PART-6-B.md`). This auditor took Proposition 34.1 as given and found no gap and no error which touches a statement, an exponent or a constant; the findings concern a sign convention in 35.1, the reason for the analyticity in Lemma 35.1, one missing line in 36.6, the wording, and the sentences on the problems of Kuksin, which are about local perturbations. The third auditor examined Sections 33, 37 and 38, the sources, the literature, and the logic of the whole (`AUDIT-PART-6-C.md`). This auditor found no gap and no error in a proof, also as a second reader of Sections 34 to 36; the findings concern what the theorems decide and what they do not decide about the questions of Kuksin and of Huang and Kuksin, the literature, and one short argument on analyticity in Section 37, which the auditor completed. After the audits the following was changed. A complete proof of Lemma 34.2 was added (34.7), and the end of the proof of Lemma 35.1 was replaced. Short proofs were added that the two functionals are not local (35.3 and Section 37) and that the Hamiltonian of the NLS equation is analytic in the actions near $`0`$ (Section 37). The word "optimal" for the trivial time was made precise by an estimate with a short proof (33.3, comment 1). What the theorems decide and what they do not decide is stated more exactly, and literature was added. No theorem, no exponent and no constant was changed. Two more AI agents read the same version for the author; they found no error in a statement or in a proof, and some corrections and additions are due to them. There is no independent second proof of the text as a whole, and no blind reconstruction was made. But the reports contain second derivations of several steps: the first one of Lemma 34.4(a) and (b), here by time averages, and of Step 1 in 34.6 as a discrete minimization problem; the second one of the quadratic term in (36.4), without a normal form. The third one contains a second derivation of (37.1), by the linearization at plane waves. Line numbers in the audit reports refer to the audited version (65365 bytes, sha256 `dcf564f21ef74c1322f30e6c8555ca30c4def77543714a548ab7a2030220de00`), which was one file. Theorem 13 is also proved in the paper `papers/p136-drift-of-actions-non-local-perturbations.pdf` (Theorem 3 there), with a larger exponent in the bound for the time. The text is not refereed, and no human has checked it.*

(Continuation of Parts 1 to 5, but independent of them. Part 1 is `NOTE.md` with the list of corrections `CORRECTIONS.md`; the Parts 2 to 5 are `NOTE-PART-2.md`, `NOTE-PART-3.md`, `NOTE-PART-4.md` and `NOTE-PART-5.md`. The sections of this part have the numbers 33 to 38, the formulas the numbers (33.x) to (37.x). Two results of other authors are used as they are stated in the sources, namely the global Birkhoff coordinates of the KdV equation ([HK], Theorem 3.2 and Section 3.6) and of the defocusing cubic NLS ([KM], Theorem 1.1). Everything else is proved here, by hand. The method is that of Section 15 of Part 3; the proof is written out completely, and it is simpler than there.)

**One text in two files.** GitHub does not show more than a certain number of formulas in one page. Therefore Section 34 is in a second file. The two files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| 33. Results | this file |
| 34. Orbits along a network of lines | [`NOTE-PART-6-2.md`](NOTE-PART-6-2.md) |
| 35. The functional | this file |
| 36. Proof of Theorem 12 | this file |
| 37. Proof of Theorem 13 | this file |
| 38. What is proved, what remains open, and credits | this file |

**What is shown.** The KdV equation on the circle is integrable, and its Hamiltonian is a strictly concave function of the actions near the origin (T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, Comm. Math. Phys. 346 (2016), 191–236). (Part 10A, `NOTE-PART-10A.md`, proves the strict concavity at all actions.) In finite dimension this would give stability of the actions over exponentially long times under every analytic Hamiltonian perturbation of size $`\varepsilon`$ (Nekhoroshev; for this theorem it does not matter whether the Hamiltonian is convex or concave). S. Kuksin asked to prove or disprove such a statement for KdV with the local perturbations $`\varepsilon\partial_xf(x,u)`$ and all smooth data (Problem 7.5 in his lecture *Fifteen years of KAM for PDE*, [K]). G. Huang and S. Kuksin asked whether a long-time stability result under Hamiltonian perturbations holds for all smooth data (Problem 4.18 in [HK]). We construct one analytic, translation invariant functional $`F`$ such that for the equation $`u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\nabla F(u)`$ the third integral $`𝒥_2`$ of the KdV hierarchy and eight fixed actions of certain small smooth solutions change by a power of $`1/\log\frac1\varepsilon`$ within the time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$. The norms of these solutions also tend to $`0`$ like a power of $`1/\log\frac1\varepsilon`$, and along the solution they keep their order of magnitude. So for the class of all analytic functionals $`F`$ no estimate $`|𝒥_2(u(t))-𝒥_2(u(0))|\le\varepsilon^a`$, $`a>0`$, can hold for all smooth data in a ball and all $`t\le\varepsilon^{-1-b}`$, $`b>0`$. A weaker stability, for which the change only has to tend to $`0`$ as $`\varepsilon\to0`$, is not refuted (it is refuted in Part 8, `NOTE-PART-8.md`, for another functional, which is not local either). $`F`$ is explicit in the Birkhoff coordinates, but it is not local (see 35.3). For the perturbations $`\varepsilon\partial_xf(x,u)`$ nothing is proved in this part (see Part 10B, `NOTE-PART-10B.md`), and Problem 7.5 itself is not decided; nor is Kuksin's Problem 7.6 (see 33.3, comment 3).

## 33. Results

### 33.1 The equation

Let $`𝕋=ℝ/ℤ`$. For $`p\ge0`$ let $`H^p`$ be the space of real functions $`u\in H^p(𝕋)`$ with $`\int u\,dx=0`$. Let $`\hat u_k,\hat u_{-k}`$ ($`k\ge1`$) be the coefficients of $`u`$ in the basis $`\sqrt2\cos2\pi kx`$, $`\sqrt2\sin2\pi kx`$, and
```math
\|u\|_p^2=\sum_{k\ge1}(2\pi k)^{2p}\big(\hat u_k^2+\hat u_{-k}^2\big).
```
$`\nabla`$ denotes the gradient with respect to the scalar product of $`L^2`$. The KdV equation
```math
u_t+u_{xxx}-6uu_x=0\qquad(33.1)
```
is the Hamiltonian system $`u_t=\partial_x\nabla H(u)`$ with $`H(u)=\int(\frac12u_x^2+u^3)dx`$. It has the integrals $`𝒥_l(u)=\int\big(\frac12(\partial_x^lu)^2+\dots\big)dx`$, $`l\ge0`$, where the dots stand for a polynomial in the derivatives of order $`<l`$ ([HK], Remark 3.3); the first three are
```math
𝒥_0=\int\tfrac12u^2dx,\qquad𝒥_1=H,\qquad𝒥_2=\int\big(\tfrac12u_{xx}^2+5uu_x^2+\tfrac52u^4\big)dx .
```
The perturbed equation is
```math
u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\nabla F(u).\qquad(33.2)
```
This is equation (4.1) of [HK], where it is assumed that "$`F(u)`$ is an analytic functional on $`H^1`$".

### 33.2 The theorem

We write $`\ell=\log\frac1\varepsilon`$. $`I_n(u)`$, $`n\ge1`$, are the actions of the KdV equation, see 35.1.

**Theorem 12.** *There is a function $`F:H^0\toℝ`$ with the properties*

* (F1) *$`F`$ is real analytic and bounded on bounded sets; for every $`p\ge0`$ $`u\mapsto\partial_x\nabla F(u)`$ is a real analytic map from $`H^p`$ to $`H^p`$, and each of its derivatives is bounded on bounded subsets of $`H^{p+1}`$;*
* (F2) *$`F(u(\cdot+c))=F(u)`$ for all $`c\in𝕋`$;*

*such that the following holds for every $`p\ge2`$. There are $`C_p`$ and $`\varepsilon_p>0`$ such that for every $`0<\varepsilon\le\varepsilon_p`$ there are a number*
```math
0< T\le\varepsilon^{-1}\,\ell^{\,1196p+2820}\qquad(33.3)
```
*and a solution $`u\in C^\infty([0,T]\times𝕋)`$ of (33.2) with*
```math
\sup_{0\le t\le T}\|u(t)\|_p^2\le C_p\,\ell^{-4p-11},\qquad(33.4)
```
```math
𝒥_2(u(T))-𝒥_2(u(0))\ge\ell^{-4p-11},\qquad\tfrac12\|u(T)\|_2^2-\tfrac12\|u(0)\|_2^2\ge\ell^{-4p-11},\qquad(33.5)
```
```math
|I_n(u(T))-I_n(u(0))|\ge\tfrac12\,\ell^{-4p-11}\qquad(n=13,14,15,17,20,22,23,24).\qquad(33.6)
```

$`F`$ depends neither on $`\varepsilon`$ nor on $`p`$. The solution depends on both. In the class $`C([0,T],H^2)`$ the solution of (33.2) with given initial value is unique (36.8).

**Corollary 12.1.** *Let $`F`$ be the functional of Theorem 12, and let $`a,b,R>0`$ and $`p\ge2`$. For every sufficiently small $`\varepsilon>0`$ there is $`u_0\in C^\infty(𝕋)`$ with $`\|u_0\|_p\le R`$ such that the solution $`u`$ of (33.2) with $`u(0)=u_0`$ exists on an interval $`[0,T]`$ with $`T\le\varepsilon^{-1-b}`$, and*
```math
|𝒥_2(u(T))-𝒥_2(u_0)|>\varepsilon^a .
```

*Proof.* For small $`\varepsilon`$ we have $`C_p\ell^{-4p-11}\le R^2`$, $`\varepsilon^{-1}\ell^{1196p+2820}\le\varepsilon^{-1-b}`$ and $`\ell^{-4p-11}>\varepsilon^a`$. $`\square`$

### 33.3 Comments

1. *The trivial time.* The actions satisfy $`|\frac d{dt}I_n|\le C\varepsilon`$ along solutions of (33.2), with $`C`$ depending only on $`\|u(0)\|_0`$ (see 35.3). So a change of an action by $`\delta`$ needs at least the time $`c\,\delta\varepsilon^{-1}`$. For $`p\ge2`$ and $`R>0`$ let $`𝒯(\varepsilon,\delta)`$ be the supremum of the times up to which $`|I_{13}(u(t))-I_{13}(u(0))|\le\delta`$ for all solutions with smooth data in the ball $`\|u(0)\|_p\le R`$. Then, with $`c=c(R)>0`$, $`c\,\delta\,\varepsilon^{-1}\le𝒯(\varepsilon,\delta)\le4\,\delta\,\varepsilon^{-1}\ell^{1200p+2831}`$ for $`0<\delta<\frac12\ell^{-4p-11}`$ and small $`\varepsilon`$. For the second inequality let $`A\ge\frac12\ell^{-4p-11}`$ be the change of $`I_{13}`$ in Theorem 12. If $`\delta\le\frac A2`$, divide $`[0,T]`$ into $`N=\lceil A/\delta\rceil-1\ge\frac A{2\delta}`$ equal parts. As $`N\delta<A`$, the change is larger than $`\delta`$ on one of them, and the value of $`u`$ at its left end is a smooth datum in the ball. If $`\delta>\frac A2`$, take $`[0,T]`$ itself. In this sense the trivial time is optimal up to powers of $`\log\frac1\varepsilon`$. For fixed $`\delta`$ Theorem 12 gives no upper bound.
2. *$`𝒥_0`$ and $`𝒥_1`$.* By (F2) $`𝒥_0`$ is constant along the solutions of (33.2). As $`𝒥_1+\varepsilon F`$ is constant and $`F`$ is bounded on bounded subsets of $`H^0`$, $`𝒥_1`$ changes at most by $`C\varepsilon`$, for all times. So $`𝒥_2`$ is the first integral of the hierarchy for which there is a question.
3. *The questions.* (i) [HK], Section 4.6, says that a Nekhoroshev type stability may hold for (33.2) at least for data near the origin, but that no exact statement is available. It expects "long-time stability (at least in time interval of order $`\varepsilon^{-p}`$, $`p\ge1`$,) for some solutions" and asks: "Problem 4.18 Is it possible to prove a long-time stability result for perturbed KdV under hamiltonian perturbations, e.g. for equation (4.1), that holds for all 'smooth' initial data?" By Corollary 12.1 the answer is negative for the class of all analytic functionals $`F`$, if long time means $`\varepsilon^{-1-b}`$, $`b>0`$, or longer and stability means that $`𝒥_2`$ (or each action) stays within $`\varepsilon^a`$, $`a>0`$, of its initial value, uniformly for smooth data in a ball. Theorem 12 does not answer the question if stability only means that the change tends to $`0`$ as $`\varepsilon\to0`$. This weaker meaning occurs in [HK]: the averaging theorem (Theorem 4.7), which is cited there as a stability result for $`p=1`$ and typical data, gives closeness $`\rho`$ for $`\varepsilon\le\varepsilon_\rho`$, for every $`\rho>0`$. Whether such a weaker stability holds for all smooth data is not decided in this part. (See now Part 10B, `NOTE-PART-10B.md`: it holds for the times $`T_0/\varepsilon`$ with any fixed $`T_0`$, and even up to times $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$, uniformly for all solutions which stay in a given ball of $`H^p`$, $`p\ge3`$ an integer. For times $`\varepsilon^{-1-b}`$ it does not hold for all analytic functionals: see Part 8, `NOTE-PART-8.md`, for another functional, which is not local either.) For times $`\varepsilon^{-1-b}`$ the question remains open if the threshold for $`\varepsilon`$ may depend on the datum.

   (ii) Kuksin's Problem 7.5 (ETH preprint, p. 22) asks to prove or disprove: for any $`m\ge1`$ and $`K>0`$ there are $`a,b\in(0,1)`$ such that every solution of the perturbed KdV equation with $`H_1(u_0),\dots,H_m(u_0)\le K`$ satisfies $`|H_j(u(t))-H_j(u_0)|\le\varepsilon^a`$ for $`0\le t\le\exp(\varepsilon^{-b})`$ and $`j=1,\dots,\tilde m`$. Here $`H_j`$ are the Hamiltonians of the KdV hierarchy, $`\tilde m\le m`$, and $`\tilde m\to\infty`$ as $`m\to\infty`$. The equation there, (4.8), has the local perturbation $`\varepsilon\partial_xf(x,u)`$ (up to normalization). The functional $`F`$ of Theorem 12 is not of this form, so Problem 7.5 is not decided here. Theorem 12 shows that the analogous statement for the equations (33.2) with analytic functionals $`F`$ is false: for this one $`F`$ it fails for all $`K`$, $`a`$ and $`b`$ as soon as $`𝒥_2`$ is among the first $`\tilde m`$ integrals, and already for $`0\le t\le\varepsilon^{-1-b}`$. (Take $`p\ge\max(2,m)`$ in Theorem 12. The data tend to $`0`$ in $`H^p`$, so for small $`\varepsilon`$ they satisfy the condition with every $`K`$.) Kuksin adds that the statement might be easier for analytic data with $`|u_0|\le K`$ in a fixed complex strip; for such data nothing is shown here. Problem 7.6 there asks for solutions for which some $`H_j`$ changes by at least $`\delta>0`$, independent of $`\varepsilon`$. This is not solved here, not even for analytic functionals (for one analytic functional, which is not local, see now Part 8, `NOTE-PART-8.md`). (In Problem 7.6 the solutions have to be bounded independently of $`\varepsilon`$, as in Problem 7.5. Without such a bound the problem is trivial. Let $`f=u^5`$ and $`N=\lceil\varepsilon^{-1/6}\rceil`$, and let $`w`$ be a solution of the same equation with $`\varepsilon N^6`$ in place of $`\varepsilon`$, for which $`𝒥_2(-w)`$ is not constant. Then $`u(t,x)=N^2w(N^3t,Nx)`$ is a solution, and $`𝒥_2(-u)=N^8𝒥_2(-w)`$. The sign is due to the change $`u\mapsto-u`$, $`t\mapsto-\frac t4`$, which transforms (4.8) with $`\varepsilon=0`$ into (33.1).)
4. *What is not refuted.* (a) Local perturbations, i.e. $`F(u)=\int f(x,u)dx`$: here nothing is proved. (b) The change in (33.5) tends to $`0`$ as $`\varepsilon\to0`$, like a power of $`1/\log\frac1\varepsilon`$, because the solutions tend to $`0`$ in this way. Relative to the square of the norm the change is bounded from below, but stability without a rate (a change by $`o(1)`$, uniformly in a ball) is not refuted here (for times $`\varepsilon^{-1-b}`$ it is refuted in Part 8, `NOTE-PART-8.md`, for another functional, which is not local either; up to times $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$ it is proved in Part 10B, `NOTE-PART-10B.md`, for solutions which stay in a given ball of $`H^p`$, $`p\ge3`$). (c) The initial value depends on $`\varepsilon`$. For a fixed $`u_0`$ and $`\varepsilon\to0`$, or for typical $`u_0`$, nothing is said. (d) Data which are bounded in a fixed complex strip. The data of Theorem 12 are finite-gap potentials, hence analytic in $`x`$, but they are not bounded in any fixed strip uniformly in $`\varepsilon`$. (e) Data with a bounded number of open gaps. The solutions of Theorem 12 have about $`11.5\log\frac1\varepsilon`$ open gaps; for a fixed set of open gaps see 38.3.
5. *What was to be expected.* For times $`\exp(\varepsilon^{-b})`$ with fixed $`b`$ the failure in this class of functionals was to be expected: in finite dimension the exponent $`b`$ of the Nekhoroshev theorem has to tend to $`0`$ as the dimension grows (see Section 1 of Bounemoura's paper cited in 38.3), and one expects that finite-dimensional examples can be transferred to any finite number of Birkhoff coordinates. (The integrable part is then $`H_K`$ and not the one of the example.) The point of Theorem 12 is that one fixed $`F`$ leads to instability in the time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$. See 38.3 for the examples of J. Bourgain and V. Kaloshin in finite dimension.
6. *Bourgain's question.* J. Bourgain wrote: "Presently, there do not seem to be satisfactory PDE counterparts of the Nekhoroshev theorem under convexity assumption of the Hamiltonian, even endowing the phase space with the weak topology" (Lect. Notes Pure Appl. Math. 186 (1997), 17–38, final section; preprint IHES/M/95/79, p. 20). For KdV and the defocusing cubic NLS the literal counterpart (uniformly for all smooth data in a ball and for each analytic perturbation of size $`\varepsilon`$, a change of at most $`\varepsilon^a`$ for times $`\varepsilon^{-1-b}`$ or longer) is false by Theorems 12 and 13, also in the weak topology, because single actions with fixed numbers change. A counterpart has to restrict the data or the perturbation, or to admit a larger change, or to be content with times close to $`\varepsilon^{-1}`$. (With a change $`o(1)`$ and times $`T(\varepsilon)/\varepsilon`$, $`T(\varepsilon)\to\infty`$, both without a rate, such a statement is now proved for KdV in Part 10B, `NOTE-PART-10B.md`, for solutions which stay in a given ball of $`H^p`$, $`p\ge3`$, and for the defocusing cubic NLS in Part 10C, `NOTE-PART-10C.md`, for the perturbations in Theorem 23 there, which conserve $`\int|u|^2dx`$, and for solutions which stay in a given ball of $`H^p`$, $`p\ge2`$.)

### 33.4 The defocusing cubic NLS

For the equation $`iu_t=-u_{xx}+2|u|^2u`$ on $`𝕋`$ let $`𝖨_n(u)`$, $`n\inℤ`$, be the actions of [KM], Theorem 1.1, see Section 37, and let $`\|u\|_p^2=\sum_{n\inℤ}\max(1,|n|)^{2p}|u_n|^2`$, $`u_n=\int ue^{-2\pi inx}dx`$.

**Theorem 13.** *There is a real analytic function $`F:L^2(𝕋,ℂ)\toℝ`$, for which $`u\mapsto\partial_{\bar u}F(u)`$ is a real analytic map from $`H^p(𝕋,ℂ)`$ to itself for every integer $`p\ge0`$, such that for every integer $`p\ge2`$ and every sufficiently small $`\varepsilon>0`$ there are $`T`$ with (33.3) and a solution $`u\in C^\infty([0,T]\times𝕋)`$ of*
```math
iu_t=-u_{xx}+2|u|^2u+\varepsilon\,\partial_{\bar u}F(u)
```
*with $`\sup_{0\le t\le T}\|u(t)\|_p^2\le C_p\,\ell^{-4p-11}`$, $`\ \|u_{xx}(T)\|_{L^2}^2-\|u_{xx}(0)\|_{L^2}^2\ge\ell^{-4p-11}`$, and $`|𝖨_n(u(T))-𝖨_n(u(0))|\ge\frac12\ell^{-4p-11}`$ for the eight $`n`$ in (33.6).*

### 33.5 Idea

In the Birkhoff coordinates (33.2) is a perturbation of size $`\varepsilon`$ of an integrable system with the frequencies $`\partial H_K/\partial I_n=(2\pi n)^3-6I_n+O(I^2)`$. Integer vectors $`k`$ with $`\sum_nk_n n^3=0`$ are resonant at $`I=0`$. We use the vectors with $`\sum k_nn^r=0`$ for $`r=0,1,2,3`$ which come from the solution $`\{0,4,7,11\}`$, $`\{1,2,9,10\}`$ of the Prouhet–Tarry–Escott problem, translated along the integers. For actions of size $`\kappa`$, a negative power of $`\log\frac1\varepsilon`$, the system for $`\sim\log\frac1\varepsilon`$ excited modes becomes after a scaling $`\frac12|P|^2-V(X)`$ with a small potential, and up to small errors. We choose the monomials of the perturbation such that $`V\ge0`$ vanishes on a network of straight lines through the lattice points. The directions of these lines are computed by an iterated tent map, one iteration in each group of 24 modes; so there are more than $`\varepsilon^{-1/2}`$ lines, and neighbouring directions differ by less than $`\varepsilon^{1/2}`$, up to powers of $`\log\frac1\varepsilon`$. An orbit which follows one line can change to the next one near a lattice point, because the gain in length by the change of the direction is smaller than the cost of leaving the network. After $`\sim\varepsilon^{-1/2}`$ changes, each after a time $`\sim\varepsilon^{-1/2}`$, the momentum has changed by a fixed amount. The proof is a minimization of the Jacobi length.

---

*Section 34, the variational part (Proposition 34.1: orbits along a network of lines, with constants which do not depend on the dimension), is in [`NOTE-PART-6-2.md`](NOTE-PART-6-2.md).*

## 35. The functional

### 35.1 Birkhoff coordinates

For $`p\ge0`$ let $`h^p`$ be the space of the real sequences $`v=(v_n,v_{-n})_{n\ge1}`$ with $`|v|_p^2=\sum_{n\ge1}(2\pi n)^{2p+1}(v_n^2+v_{-n}^2)<\infty`$. For $`v\in h^0`$ let
```math
I_n=\tfrac12(v_n^2+v_{-n}^2),\qquad\zeta_n=\tfrac1{\sqrt2}(v_n+iv_{-n}),\qquad(v_n,v_{-n})=\sqrt{2I_n}\,(\cos\varphi_n,\sin\varphi_n),
```
so $`|\zeta_n|^2=I_n`$ and $`\zeta_n=\sqrt{I_n}\,e^{i\varphi_n}`$. Let $`h^1_I`$ be the space of the real sequences $`I=(I_n)_{n\ge1}`$ with $`|I|_{h^1_I}=2\sum_n(2\pi n)^3|I_n|<\infty`$.

By [HK], Theorem 3.2, there is a real analytic symplectomorphism $`\Psi`$ from $`H^0`$ with the symplectic structure of (33.1) to $`h^0`$ with the form $`\sum dv_n\wedge dv_{-n}`$ with the following properties.

1. $`\Psi:H^p\to h^p`$ is a real analytic diffeomorphism for every $`p\ge0`$;
2. $`|\Psi(u)|_0=\|u\|_0`$;
3. $`d\Psi(0)`$ maps $`u`$ to $`v`$ with $`v_{\pm n}=(2\pi n)^{-1/2}\hat u_{\pm n}`$;
4. $`H\circ\Psi^{-1}(v)=H_K(I)`$, where $`H_K`$ is analytic in a neighbourhood of the set of nonnegative sequences in $`h_I^1`$, and $`u(t)`$ is a solution of the KdV equation if and only if $`v=\Psi(u)`$ satisfies the Hamiltonian equations with the Hamiltonian $`H_K(I)`$.

In [HK] the basis vector with the index $`-n`$ is $`\sqrt2\sin(-2\pi nx)`$. So our $`\Psi`$ is the map of [HK] followed by the reflection $`v_{-n}\mapsto-v_{-n}`$, $`n\ge1`$. The reflection preserves 1., 2., 4. and the actions and changes the sign of $`\sum dv_n\wedge dv_{-n}`$. The symplectic structure of (33.1) is here the form $`\omega`$ with $`\omega(\partial_x\nabla F(u),\cdot)=dF(u)`$. Therefore (35.1) has the opposite sign to [HK], (3.7).

The actions of $`u`$ are the numbers $`I_n(u)=I_n(\Psi(u))`$. In these coordinates the Hamiltonian equations with a Hamiltonian $`ℋ(v)`$ are
```math
\dot v_n=\frac{\partialℋ}{\partial v_{-n}},\quad\dot v_{-n}=-\frac{\partialℋ}{\partial v_n}\qquad\text{or}\qquad\dot I_n=\frac{\partialℋ}{\partial\varphi_n},\quad\dot\varphi_n=-\frac{\partialℋ}{\partial I_n}\ \ (I_n>0).\qquad(35.1)
```
The sign follows from 3., 4. and the linear equation $`u_t=-u_{xxx}`$, for which $`\frac d{dt}\hat u_n=(2\pi n)^3\hat u_{-n}`$, $`\frac d{dt}\hat u_{-n}=-(2\pi n)^3\hat u_n`$. We write (35.1) as $`\dot v=𝖷_{ℋ}(v)`$.

### 35.2 Resonant vectors and the function $`𝖯`$

Let $`𝟏_n`$ be the unit vector at the mode $`n`$ and
```math
𝐪(t)=\sum_{a\in\{0,4,7,11\}}𝟏_{t+a}-\sum_{b\in\{1,2,9,10\}}𝟏_{t+b},\qquad D_j=2\,𝐪(24j+1),\quad Y_j=2\,𝐪(24j+13),\quad s_j=24j+6\qquad(j\ge0).
```
Let $`S(D_j)`$, $`S(Y_j)`$ be the supports of $`D_j,Y_j`$. $`S(D_j)`$ consists of the modes $`24j+n`$ with $`n\in\{1,2,3,5,8,10,11,12\}`$, $`S(Y_j)`$ of those with $`n\in\{13,14,15,17,20,22,23,24\}`$. All these sets are disjoint and do not contain any $`s_j`$. We have
```math
\sum_nn^r𝐪(t)_n=0\ (r=0,1,2,3),\qquad\sum_nn^4𝐪(t)_n=720,\qquad\sum_nn^5𝐪(t)_n=3600\,t+19800 .\qquad(35.2)
```
(For $`t=0`$ the sums over $`\{0,4,7,11\}`$ and over $`\{1,2,9,10\}`$ are $`22,22`$; $`186,186`$; $`1738,1738`$; $`17298,16578`$; $`178882,159082`$. The general case follows by expanding $`(t+a)^r`$.) The components of $`D_j`$ and $`Y_j`$ are $`\pm2`$ and $`0`$, and $`|D_j|^2=|Y_j|^2=32`$.

For an integer vector $`k`$ with finite support let $`\zeta^k=\prod_{k_n>0}\zeta_n^{k_n}\prod_{k_n<0}\bar\zeta_n^{|k_n|}`$, so $`\zeta^k=\prod_nI_n^{|k_n|/2}\,e^{ik\cdot\varphi}`$. For a finite set $`S`$ of modes let $`I_S=\prod_{n\in S}I_n`$. We put
```math
𝖯(v)=-\sum_{j\ge0}\Big\{\mathrm{Re}\,\zeta^{D_j-2D_{j+1}}+I_{s_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}+R_j(v)\Big\},\qquad(35.3)
```
```math
\begin{aligned}R_j={}&I_{S(D_j)}I_{S(Y_j)}I_{S(Y_{j+1})}\,\mathrm{Re}\,\zeta^{Y_{j+1}-Y_j}+I_{S(Y_j)}I_{S(Y_{j+1})}\,\mathrm{Re}\,\zeta^{Y_{j+1}+Y_j-D_j}\\&-\tfrac12I_{S(Y_j)}^2\mathrm{Re}\,\zeta^{2Y_{j+1}-D_j}-\tfrac12I_{S(Y_{j+1})}^2\mathrm{Re}\,\zeta^{D_j-2Y_j}.\end{aligned}\qquad(35.4)
```
The four monomials in $`R_j`$ have the same modulus $`I_{S(D_j)}I_{S(Y_j)}^2I_{S(Y_{j+1})}^2`$ up to the factors $`1,1,\frac12,\frac12`$. Let $`d_j=D_j\cdot\varphi`$, $`y_j=Y_j\cdot\varphi`$, and $`A_j=y_{j+1}-y_j`$, $`B_j=y_{j+1}+y_j-d_j`$. The phases of the four monomials are $`A_j`$, $`B_j`$, $`A_j+B_j`$, $`A_j-B_j`$, and
```math
\cos A+\cos B-\tfrac12\cos(A+B)-\tfrac12\cos(A-B)=1-(1-\cos A)(1-\cos B).\qquad(35.5)
```
Hence
```math
\begin{aligned}-𝖯=\sum_{j\ge0}\Big\{&I_{S(D_j)}I_{S(D_{j+1})}^2\cos(d_j-2d_{j+1})+I_{s_j}I_{S(Y_{j+1})}\cos y_{j+1}\\&+I_{S(D_j)}I_{S(Y_j)}^2I_{S(Y_{j+1})}^2\big[1-(1-\cos A_j)(1-\cos B_j)\big]\Big\}.\end{aligned}\qquad(35.6)
```

**Lemma 35.1.** *$`𝖯`$ is a real analytic function on $`h^0`$, bounded on bounded sets. For every $`p\ge0`$ $`𝖷_{𝖯}`$ is a real analytic map from $`h^p`$ to $`h^p`$, and $`|𝖷_{𝖯}(v)|_p\le C_p(1+|v|_0)^{79}|v|_p`$. $`𝖯`$ is invariant under $`\varphi_n\mapsto\varphi_n+\alpha+n\beta`$ $`(\alpha,\beta\inℝ)`$.*

*Proof.* We consider complex sequences $`v`$, too; then $`\zeta_n`$ and $`\bar\zeta_n:=\frac1{\sqrt2}(v_n-iv_{-n})`$ are independent variables, $`I_n=\zeta_n\bar\zeta_n`$, and $`\mathrm{Re}\,\zeta^k`$ stands for $`\frac12(\zeta^k+\zeta^{-k})`$. Let $`|v|_{(n)}=(|v_n|^2+|v_{-n}|^2)^{1/2}`$. The $`j`$-th term in (35.3) is a polynomial in the variables of the modes $`24j+1,\dots,24j+48`$ with a fixed number of monomials, of degrees $`48`$, $`18`$ and $`80`$ and with coefficients bounded by an absolute constant. So it is bounded by $`C(1+|v|_0)^{78}\max_n|v|_{(n)}^2`$ with the maximum over these modes, and the series converges absolutely and uniformly on bounded sets. A derivative $`\partial𝖯/\partial v_{\pm n}`$ gets contributions from at most two terms and is bounded by $`C(1+|v|_0)^{78}\max|v|_{(n')}`$ with the maximum over the modes $`n'`$ of the group $`\{24i+1,\dots,24i+24\}`$ which contains $`n`$ and of its two neighbours. For these $`n\le48n'`$. This gives the estimate for $`𝖷_{𝖯}`$ and for its partial sums, and for the sum over $`j\ge j_0`$ the bound $`C_p(1+|v|_0)^{78}\big(\sum_{n>24j_0}(2\pi n)^{2p+1}|v|_{(n)}^2\big)^{1/2}`$. So on the complexified space the partial sums are polynomial maps, bounded on bounded sets uniformly in the number of terms, and they converge at every point. By Cauchy's formula on complex lines and dominated convergence the limit is holomorphic on every complex line. As it is locally bounded, it is analytic. The last claim follows from $`\sum k_n=\sum nk_n=0`$ for all exponents $`k`$ in (35.3), (35.4). $`\square`$

### 35.3 The functional $`F`$

Let $`F=𝖯\circ\Psi`$.

*(F1).* $`F`$ is real analytic on $`H^0`$, and by 2. of 35.1 and Lemma 35.1 it is bounded on bounded sets. Since $`\Psi`$ is symplectic, it maps the Hamiltonian vector field of $`F`$ to that of $`𝖯`$:
```math
\partial_x\nabla F(u)=d\Psi(u)^{-1}\,𝖷_{𝖯}(\Psi(u)).\qquad(35.7)
```
(For the constant symplectic form $`\omega`$ of (33.1), $`\omega(\partial_x\nabla F(u),\cdot)`$ and $`dF(u)=d𝖯(\Psi(u))\circ d\Psi(u)`$ agree up to the sign convention; so the right side of (35.7), which is an element of $`H^0`$, is $`\partial_x\nabla F(u)`$.) By 1. of 35.1 and Lemma 35.1 the right side is a real analytic map $`H^p\to H^p`$. Its derivatives are continuous, and bounded subsets of $`H^{p+1}`$ are relatively compact in $`H^p`$; so they are bounded on bounded subsets of $`H^{p+1}`$.

*(F2).* The Hamiltonian system of $`𝒥_0=\frac12\int u^2dx`$ is $`u_t=u_x`$, with the solutions $`u(\cdot+t)`$. By 2. $`𝒥_0\circ\Psi^{-1}(v)=\frac12|v|_0^2=\sum2\pi nI_n`$. So for $`u\in H^1`$ the curve $`\Psi(u(\cdot+t))`$ is a solution of the system with the Hamiltonian $`\sum2\pi nI_n`$: its actions are constant and $`\varphi_n`$ is replaced by $`\varphi_n-2\pi nt`$. By continuity this holds for $`u\in H^0`$. Now (F2) follows from Lemma 35.1.

*Comments 1 and 2 in 33.3.* By (35.1) $`|\dot I_n|=\varepsilon|\partial𝖯/\partial\varphi_n|\le C\varepsilon(1+|v|_0)^{80}`$, and $`|v|_0=\|u\|_0`$ is constant, because $`\frac d{dt}𝒥_0(u)=\varepsilon\int u\,\partial_x\nabla F(u)dx=-\varepsilon\,dF(u)[u_x]=0`$ by (F2).

*$`F`$ is not local.* Suppose that $`F(u)=\int f(x,u)dx`$ for all small smooth $`u`$, with a smooth $`f`$. Then the part of degree $`18`$ of $`F`$ at $`u=0`$ is $`\int c(x)u^{18}dx`$, and by (F2) we may replace $`c(x)`$ by its mean value $`\bar c`$. On the other hand this part is $`𝖯_{18}\circ d\Psi(0)`$, where $`𝖯_{18}=-\sum_jI_{s_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}`$ is the part of lowest degree of $`𝖯`$. It vanishes for $`u=\cos2\pi x`$, because every monomial of $`𝖯_{18}`$ contains nine different modes. So $`\bar c=0`$ and $`𝖯_{18}\circ d\Psi(0)=0`$, a contradiction.

---

## 36. Proof of Theorem 12

Let $`p\ge2`$. $`C`$ denotes constants which depend only on $`p`$ and may change from line to line, "small $`\varepsilon`$" means $`\varepsilon\le\varepsilon_p`$. $`\ell=\log\frac1\varepsilon`$.

### 36.1 Parameters

```math
\rho=\ell^{-(2p+3)},\quad\kappa=\rho^2\ell^{-5}=\ell^{-(4p+11)},\quad𝗎=\frac\varepsilon{192}\kappa^{22}\rho^{24},\quad𝗐=\frac\varepsilon{192}\kappa^{38}\rho^{40},\quad\Lambda=12^{40}(\kappa\rho)^{-40},\qquad(36.1)
```
and let $`m\ge1`$ be the smallest integer with $`2^m\ge c_*^{-1}\ell^{15}\Lambda^2𝗐^{-1/2}`$, $`K=m+2`$. All quantities in (36.1) are powers of $`\ell`$, up to absolute constants and a factor $`\varepsilon`$ in $`𝗎`$ and $`𝗐`$. So $`m\le\frac12\log_2\frac1\varepsilon+C\log\ell`$, and $`K\le\ell`$ for small $`\varepsilon`$, since $`\frac1{2\log2}<0.73`$. We shall use that
```math
K\le\ell,\qquad\rho K^{2p+2}\le\ell^{-1},\qquad\kappa K^{7/2}\le\rho^2,\qquad\kappa\rho^{-1}K^7\le\rho\ell^2\le\ell^{-1},\qquad K\Lambda𝗎\,\rho^{-2}\le\varepsilon^{1/2}.\qquad(36.2)
```

### 36.2 The invariant subspace

Let $`E=\bigcup_{j=0}^mS(D_j)\cup\bigcup_{j=0}^{m+1}S(Y_j)\cup\{s_m\}`$. Then $`\max E=24K`$. Let $`h_E`$ be the finite-dimensional space of all $`v`$ with $`v_{\pm n}=0`$ for $`n\notin E`$. *$`h_E`$ is invariant for the Hamiltonian $`H_K(I)+\varepsilon𝖯(v)`$.* For $`H_K(I)`$ this is clear. Every monomial in (35.3) whose modes are not all in $`E`$ contains at least two factors $`\zeta_n,\bar\zeta_n`$ with $`n\notin E`$, so its gradient vanishes on $`h_E`$: for $`\mathrm{Re}\,\zeta^{D_j-2D_{j+1}}`$, $`j\ge m`$, take $`n\in S(D_{j+1})`$; for $`I_{s_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}`$, $`j\ne m`$, take $`n=s_j`$; for the terms of $`R_j`$, $`j\ge m+1`$, take $`n\in S(D_j)`$. The other terms are supported in $`E`$. So on $`h_E`$ (35.6) becomes, with the forms (34.1),
```math
-𝖯=\sum_{j< m}I_{S(D_j)}I_{S(D_{j+1})}^2\cos e_j+I_{s_m}I_{S(Y_{m+1})}\cos e_m+\sum_{j=0}^mI_{S(D_j)}I_{S(Y_j)}^2I_{S(Y_{j+1})}^2\big[1-(1-\cos A_j)(1-\cos B_j)\big].\qquad(36.3)
```

### 36.3 The Hamiltonian of KdV near the origin

By [HK], Section 3.6, $`dH_K(0)(I)=\sum(2\pi n)^3I_n`$ and $`d^2H_K(0)(I)=-6\sum I_n^2`$. Hence
```math
H_K(I)=\sum_n(2\pi n)^3I_n-3\sum_nI_n^2+V_3(I),\qquad(36.4)
```
where $`V_3`$ is analytic near $`0`$ in $`h_I^1`$ and vanishes at $`0`$ to the third order. By Cauchy's estimates there are absolute constants $`r_0>0`$ and $`C`$ such that for $`|I|_{h_I^1}\le r_0`$
```math
|V_3(I)|\le C|I|_{h_I^1}^3,\qquad|dV_3(I)|\le C|I|^2_{h_I^1},\qquad|d^2V_3(I)|\le C|I|_{h_I^1}\qquad(36.5)
```
in the norms of linear and bilinear forms on $`h_I^1`$.

*Check of the quadratic term.* Its form is essential for the proof (the same coefficient for all $`n`$ and no mixed terms), so we verify it independently. Let $`c_k`$, $`k\ne0`$, be the coefficients of $`u`$ with respect to $`e^{2\pi ikx}`$. Then $`H=H_2+H_3`$, $`H_2=\frac12\sum(2\pi k)^2|c_k|^2`$, $`H_3=\sum_{k+l+n=0}c_kc_lc_n`$, $`\{F_1,F_2\}=\sum_{j\ne0}2\pi ij\,\frac{\partial F_1}{\partial c_j}\frac{\partial F_2}{\partial c_{-j}}`$, and $`|c_k|^2=2\pi k\,I_k+O(|v|^3)`$ for $`k\ge1`$ by 3. of 35.1. The flow of $`H_2`$ is $`c_k\mapsto e^{i(2\pi k)^3t}c_k`$, it is periodic in $`t`$, and as $`k^3+l^3+n^3=3kln\ne0`$ for $`k+l+n=0`$, the function $`\chi=\sum_{k+l+n=0}\frac{c_kc_lc_n}{3i(2\pi)^3kln}`$ satisfies $`\{\chi,H_2\}=H_3`$. The quartic term of the normal form is the average of $`\frac12\{H_3,\chi\}`$ over the flow of $`H_2`$. (There is no cubic monomial which is invariant under this flow, because $`k^3+l^3+n^3=0`$ has no solution in nonzero integers. So the cubic generating function is unique, and the quartic term is unique.) We have
```math
\tfrac12\{H_3,\chi\}=-\frac3{2(2\pi)^2}\sum_{j\ne0}\ \sum_{l+n=-j,\ l'+n'=j}\frac{c_lc_nc_{l'}c_{n'}}{l'n'} .
```
A monomial is invariant if and only if $`l^3+n^3+l'^3+n'^3=0`$. Together with $`l+n+l'+n'=0`$, $`l+n\ne0`$ this means $`\{l,n\}=\{-l',-n'\}`$. So the average is $`-\frac3{2(2\pi)^2}\sum_{l'+n'\ne0}(2-\delta_{l'n'})\frac{|c_{l'}|^2|c_{n'}|^2}{l'n'}`$. The terms with $`l'\ne\pm n'`$ cancel, because the signs of $`l'`$ and $`n'`$ can be changed independently. There remain the terms with $`l'=n'`$: $`-\frac3{2(2\pi)^2}\cdot2\sum_{k\ge1}\frac{|c_k|^4}{k^2}=-3\sum_{k\ge1}I_k^2`$.

### 36.4 Slow variables

Consider a solution in $`h_E`$ of the system with the Hamiltonian $`H_K(I)+\varepsilon𝖯`$ with $`I_n>0`$ for $`n\in E`$. Let
```math
I_n=\kappa J_n,\qquad\vartheta_n=\varphi_n+(2\pi n)^3t,\qquad\sigma=192\,\kappa\,t .
```
All exponents $`k`$ in $`𝖯`$ satisfy $`\sum n^3k_n=0`$ by (35.2), so $`k\cdot\varphi=k\cdot\vartheta`$. By (35.1) and (36.4) the equations are
```math
\frac{d\vartheta}{d\sigma}=\frac{\partialℋ}{\partial J},\quad\frac{dJ}{d\sigma}=-\frac{\partialℋ}{\partial\vartheta},\qquadℋ(J,\vartheta)=\frac{|J|^2}{64}-\frac{V_3(\kappa J)+\varepsilon\,𝖯(\kappa J,\vartheta)}{192\,\kappa^2}.\qquad(36.6)
```
(For example $`\frac{d\vartheta_n}{d\sigma}=\frac1{192\kappa}\big(6I_n-\partial_{I_n}(V_3+\varepsilon𝖯)\big)`$.)

*Reference actions.* Let $`\rho_j=\max(2^{-j},\rho)`$ for $`j\ge0`$ and
```math
J_n^0=6\rho_j\ \ (n\in S(D_j),\ j\le m,\ \text{or}\ n\in S(Y_j),\ j\le m+1),\qquad J^0_{s_m}=\rho .
```
Let $`\Delta(P)=\sum_{j=0}^mP_{d_j}D_j+\sum_{j=0}^{m+1}P_{y_j}Y_j`$ for $`P\inℝ^{2m+3}`$, as in Section 34. $`ℋ`$ depends on $`\vartheta`$ only through $`d_j=D_j\cdot\vartheta`$ and $`y_j=Y_j\cdot\vartheta`$. So the affine space $`\{J^0+\Delta(P)\}`$ is invariant, and with $`J=J^0+\Delta(P)`$, $`X=(d_0,\dots,y_{m+1})`$, the equations (36.6) give
```math
\frac{dP}{d\sigma}=-\partial_Xℋ,\qquad\frac{dX}{d\sigma}=\partial_Pℋ,\qquadℋ=ℋ(J^0+\Delta(P),X).\qquad(36.7)
```
Since $`\sum_n(D_j)_n=\sum_n(Y_j)_n=0`$ and $`J^0`$ is constant on each of the supports, $`J^0\perp\Delta(P)`$, and $`|\Delta(P)|^2=32|P|^2`$. Thus $`\frac{|J|^2}{64}=\frac{|J^0|^2}{64}+\frac12|P|^2`$.

*Truncation.* Let $`\Upsilon\in C^\infty(ℝ)`$ have values in $`[\frac14,2]`$ and bounded derivatives, with $`\Upsilon(r)=r`$ on $`[\frac12,\frac32]`$. Let
```math
\tilde J_n(P)=J_n^0\,\Upsilon\big(1+\Delta(P)_n/J_n^0\big)\qquad(n\in E).
```
We replace $`J`$ by $`\tilde J(P)`$ in $`V_3`$ and $`𝖯`$, but not in $`|J|^2`$, and subtract the constant which makes the value at $`(P,X)=(0,0)`$ zero. This gives a Hamiltonian $`𝖧(P,X)=𝗁(P)-V(P,X)`$ of the form (34.2) with
```math
\begin{gathered}U_j=\tfrac\varepsilon{192}\kappa^{22}\tilde J_{S(D_j)}\tilde J_{S(D_{j+1})}^2\ (j< m),\qquad U_m=\tfrac\varepsilon{192}\kappa^7\rho\,\tilde J_{S(Y_{m+1})},\qquad W_j=\tfrac\varepsilon{192}\kappa^{38}\tilde J_{S(D_j)}\tilde J_{S(Y_j)}^2\tilde J_{S(Y_{j+1})}^2,\\ 𝗁(P)=\tfrac12|P|^2-\frac{V_3(\kappa\tilde J)-V_3(\kappa J^0)}{192\kappa^2}+\sum_{j=0}^m\big[U_j(P)-U_j(0)+W_j(P)-W_j(0)\big],\end{gathered}\qquad(36.8)
```
where $`\tilde J_S=\prod_{n\in S}\tilde J_n`$. (The three kinds of terms in (36.3) have the degrees $`24`$, $`9`$ and $`40`$ in $`I`$; one divides by $`192\kappa^2`$.) As long as $`\frac12\le J_n/J_n^0\le\frac32`$ for all $`n\in E`$, (36.7) and (34.3) are the same equations.

### 36.5 The hypotheses of Proposition 34.1

(A1). $`\frac14J_n^0\le\tilde J_n\le2J^0_n`$, so $`\rho\le\tilde J_n\le12`$ for all $`n\in E`$, $`n\ne s_m`$. Hence $`U_j\ge\frac\varepsilon{192}\kappa^{22}\rho^{24}=𝗎`$ for $`j<m`$, $`U_m\ge\frac\varepsilon{192}\kappa^7\rho^9\ge𝗎`$, and $`W_j\ge𝗐`$. In the other direction $`U_j\le12^{24}\rho^{-24}𝗎`$, $`U_m\le12^8\kappa^{-15}\rho^{-23}𝗎`$, $`W_j\le12^{40}\rho^{-40}𝗐`$. These are $`\le\Lambda𝗎`$, $`\Lambda𝗎`$, $`\Lambda𝗐`$.

(A2). Each $`\tilde J_n`$ depends on one component of $`P`$ only, $`|\partial_P\tilde J_n|\le C`$ and $`|\partial_P^2\tilde J_n|\le C\rho^{-1}`$. First we consider $`V_3`$. By (36.2)
```math
|\kappa\tilde J|_{h_I^1}\le C\kappa\Big(\sum_{j=0}^{m+1}(j+1)^3\rho_j+K^3\rho\Big)\le C\kappa\Big(\sum_{j\ge0}(j+1)^32^{-j}+K^4\rho\Big)\le C\kappa .
```
For $`\pi\inℝ^{2m+3}`$ the derivatives of $`\tilde J`$ in the direction $`\pi`$ satisfy $`|\partial\tilde J[\pi]|_{h_I^1}\le CK^3\sum_i|\pi_i|\le CK^{7/2}|\pi|`$ and $`|\partial^2\tilde J[\pi,\pi]|_{h_I^1}\le CK^3\rho^{-1}|\pi|^2`$. With (36.5) the function $`V_3(\kappa\tilde J)/\kappa^2`$ is bounded by $`C\kappa`$, its gradient by $`C\kappa^{-2}\cdot\kappa^2\cdot\kappa K^{7/2}=C\kappa K^{7/2}`$, and its second derivative by $`C\kappa^{-2}(\kappa\cdot\kappa^2K^7+\kappa^2\cdot\kappa K^3\rho^{-1})\le C\kappa\rho^{-1}K^7`$. All this tends to $`0`$ by (36.2). Next, by the product rule
```math
|\partial_PU_j|\le C\rho^{-1}U_j,\quad|\partial_P^2U_j|\le C\rho^{-2}U_j,\quad|\partial_PW_j|\le C\rho^{-1}W_j,\quad|\partial_P^2W_j|\le C\rho^{-2}W_j .\qquad(36.9)
```
So the contributions of $`U_j`$ and $`W_j`$ to $`𝖧`$ and to its first two derivatives in $`P`$ are at most $`CK\Lambda𝗎\rho^{-2}\le C\varepsilon^{1/2}`$. This gives (A2) for small $`\varepsilon`$. For later use we note
```math
\sup_P|\nabla𝗁(P)-P|\le C\kappa K^{7/2}+C\varepsilon^{1/2}\le\tfrac\rho{100},\qquad\sup_P\big|𝗁(P)-\tfrac12|P|^2\big|\le C\kappa+C\varepsilon^{1/2}.\qquad(36.10)
```

(A3). By (36.9) $`|\partial_PV|\le C\rho^{-1}V`$, and $`V\le6K\Lambda𝗎`$. So $`|\partial_PV|^2\le C\rho^{-2}K\Lambda𝗎\,V\le C\varepsilon^{1/2}V`$.

(A4). $`r_e=(𝗐/𝗎)^{1/4}=(\kappa\rho)^4\le\ell^{-2}\leq\frac1{20K}`$. The next two conditions hold for small $`\varepsilon`$, because $`K\Lambda𝗎`$ and $`K\Lambda\sqrt{𝗐}`$ are $`\varepsilon`$ and $`\varepsilon^{1/2}`$ up to powers of $`\ell`$. The last one follows from the choice of $`m`$ and $`K\le\ell`$.

### 36.6 The orbit

Let $`(P,X)(\sigma)`$, $`0\le\sigma\le\sigma_1`$, be the solution of Proposition 34.1. For small $`\varepsilon`$ $`\delta_*\le\frac\rho{100}`$. Since $`\nabla𝗁(P_i)=\mu_iv_i`$, (34.4) and (36.10) give
```math
|P(\sigma)-\mu_iv_i|\le\tfrac\rho{50}\qquad(\tau_i\le\sigma\le\tau_{i+1}).\qquad(36.11)
```
The components of $`v_i`$ are $`2^{-j}\le\rho_j`$ and $`\theta_j(x_i)\le2^{-j}\le\rho_j`$, and $`\mu_i\le1.02`$. So $`|P_{d_j}|,|P_{y_j}|\le1.02\rho_j+\frac\rho{50}\le1.04\rho_j`$, and for $`J=J^0+\Delta(P)`$
```math
|J_n-J_n^0|\le2.08\,\rho_j\le0.35\,J_n^0\quad(n\in S(D_j)\cup S(Y_j)),\qquad J_{s_m}=\rho .\qquad(36.12)
```
Therefore the truncation is not active near the orbit, and $`(P,X)(\sigma)`$ is a solution of (36.7).

Choose $`\vartheta(0)\inℝ^E`$ with $`D_j\cdot\vartheta(0)=d_j(0)`$, $`Y_j\cdot\vartheta(0)=y_j(0)`$ (the vectors are linearly independent), and let $`\vartheta(\sigma)`$ be the integral of $`\partial_Jℋ`$, taken at $`J(\sigma)=J^0+\Delta(P(\sigma))`$ and at the phases $`X(\sigma)`$. Then $`D_j\cdot\vartheta`$ and $`d_j`$ have the same derivative $`D_j\cdot\partial_Jℋ=\partial_{P_{d_j}}ℋ`$, and the same for $`y_j`$. So $`(J,\vartheta)(\sigma)`$ is a solution of (36.6). With $`T=\frac{\sigma_1}{192\kappa}`$ we get a solution $`v(t)\in h_E`$, $`0\le t\le T`$, of the system with the Hamiltonian $`H_K(I)+\varepsilon𝖯`$, with $`I_n(t)=\kappa J_n(192\kappa t)`$ for $`n\in E`$. It is smooth in $`t`$.

Let $`u(t)=\Psi^{-1}(v(t))`$. Since $`v(t)`$ is a smooth curve in $`h_E\subset h^{p'}`$ and $`\Psi^{-1}:h^{p'}\to H^{p'}`$ is analytic for every $`p'\ge0`$, we have $`u\in C^\infty([0,T],H^{p'})`$ for every $`p'`$, i.e. $`u\in C^\infty([0,T]\times𝕋)`$. Fix $`t_0`$. By 4. of 35.1, applied to the solution of the KdV equation through $`u(t_0)`$, we have $`d\Psi(u)^{-1}𝖷_{H_K}(\Psi(u))=-u_{xxx}+6uu_x`$ at $`u=u(t_0)`$. With (35.7) we get $`\dot u=d\Psi(u)^{-1}\dot v=-u_{xxx}+6uu_x+\varepsilon\partial_x\nabla F(u)`$, which is (33.2). (The solution through $`u(t_0)`$ is $`\Psi^{-1}`$ of the solution of the system with the Hamiltonian $`H_K`$ in $`h_E`$, so it is smooth.)

### 36.7 Norm, actions, $`𝒥_2`$, and time

*Norm.* By (36.12) and (36.2), for $`0\le t\le T`$,
```math
|v(t)|_p^2=2\kappa\sum_{n\in E}(2\pi n)^{2p+1}J_n\le C\kappa\Big(\sum_{j\ge0}(j+1)^{2p+1}2^{-j}+K^{2p+2}\rho\Big)\le C\kappa .\qquad(36.13)
```
As $`\Psi^{-1}:h^p\to H^p`$ is analytic and $`\Psi^{-1}(0)=0`$, $`\|u(t)\|_p\le C|v(t)|_p`$ for small $`\varepsilon`$. This is (33.4).

*Actions.* By (36.11) $`P=\mu_0v_0+O(\frac\rho{50})`$ at $`\sigma=0`$ and $`P=\mu_Nv_N+O(\frac\rho{50})`$ at $`\sigma=\sigma_1`$. Now $`x_0=0`$ gives $`\theta_j=0`$ for all $`j`$, and $`x_N=\frac12`$ gives $`\theta_0=\theta_1=\frac12`$ and $`\theta_j=0`$ for $`j\ge2`$. So
```math
v_0=(2^{-j};\,0),\qquad v_N=(2^{-j};\,\tfrac12,\tfrac12,0,\dots,0).
```
As $`\mu_N\ge0.70`$, $`P_{y_0}`$ changes by at least $`0.35-\frac\rho{25}\ge0.3`$. For $`n\in S(Y_0)=\{13,14,15,17,20,22,23,24\}`$ this means $`|J_n(\sigma_1)-J_n(0)|\ge0.6`$, and (33.6) follows.

*$`𝒥_2`$.* For $`\|u\|_2\le1`$ we have $`𝒥_2(u)=\frac12\|u\|_2^2+O(\|u\|_2^3)`$. By 3. of 35.1 $`\hat u_{\pm n}=(2\pi n)^{1/2}v_{\pm n}`$ up to an error which is $`O(|v|_2^2)`$ in $`H^2`$. Therefore
```math
𝒥_2(u)=\tfrac12\|u\|_2^2+O(|v|_2^3)=\sum_n(2\pi n)^5I_n+O(|v|_2^3),\qquad(36.14)
```
and $`|v(t)|_2\le|v(t)|_p\le C\kappa^{1/2}`$. By (35.2)
```math
\sum_nn^5\Delta(P)_n=\sum_{j=0}^m(172800j+46800)P_{d_j}+\sum_{j=0}^{m+1}(172800j+133200)P_{y_j}.
```
In this sum the error $`\frac\rho{50}`$ in (36.11) contributes at most $`C\rho K^{3/2}\to0`$. By (36.10) and $`𝗁(P_i)=\frac12`$ we have $`|P_i|\to1`$ and $`\mu_i|v_i|=|\nabla𝗁(P_i)|\to1`$ as $`\varepsilon\to0`$. Moreover $`|v_0|^2\to\frac43`$, $`|v_N|^2\to\frac43+\frac12=\frac{11}6`$, $`\sum_{j\ge0}2^{-j}=\sum_{j\ge0}j2^{-j}=2`$. So
```math
\sum_nn^5\big(J_n(\sigma_1)-J_n(0)\big)\longrightarrow\frac{439200+219600}{\sqrt{11/6}}-\frac{439200}{\sqrt{4/3}}=106197.6\ldots
```
as $`\varepsilon\to0`$. By (36.14) both differences in (33.5) are $`(2\pi)^5\kappa\,(106197.6+o(1))+O(\kappa^{3/2})\ge\kappa`$ for small $`\varepsilon`$.

*Time.* By Proposition 34.1, the choice of $`m`$, and (36.1)
```math
T=\frac{\sigma_1}{192\kappa}\le\frac{4\pi4^m}{192\kappa}\le\frac C\kappa\,\ell^{30}\Lambda^4𝗐^{-1}\le C\varepsilon^{-1}\ell^{30}\kappa^{-199}\rho^{-200}=C\varepsilon^{-1}\ell^{30+199(4p+11)+200(2p+3)}=C\varepsilon^{-1}\ell^{1196p+2819}.
```
This proves (33.3) and Theorem 12. $`\square`$

### 36.8 Uniqueness

Let $`u_1,u_2\in C([0,T],H^2)`$ be solutions of (33.2) with the same initial value, and $`w=u_1-u_2`$. Then $`w_t+w_{xxx}-3\big((u_1+u_2)w\big)_x=\varepsilon\big(𝒳(u_1)-𝒳(u_2)\big)`$ with $`𝒳=\partial_x\nabla F`$. By (F1) with $`p=0`$ $`𝒳`$ is Lipschitz with respect to $`\|\cdot\|_0`$ on bounded subsets of $`H^1`$. So $`\frac d{dt}\|w\|_0^2\le C\|w\|_0^2`$, because $`\int w\,((u_1+u_2)w)_xdx=\frac12\int(u_1+u_2)_xw^2dx`$. Hence $`w=0`$. (The formal computation is justified in the usual way: $`w\in C([0,T],H^2)\cap C^1([0,T],H^{-1})`$.)

---

## 37. Proof of Theorem 13

*Birkhoff coordinates.* [KM], Theorem 1.1 (attributed there to B. Grébert and T. Kappeler, and to T. Kappeler, B. Schaad and P. Topalov) contains the following. For the equation $`iu_t=\partial_{\bar u}ℋ^{nls}`$, $`ℋ^{nls}(u)=\int(|u_x|^2+|u|^4)dx`$, there is a map $`\Phi`$ from $`L^2(𝕋,ℂ)`$ to the space of the real sequences $`(x_n,y_n)_{n\inℤ}`$ with $`\sum(x_n^2+y_n^2)<\infty`$ such that for every integer $`p\ge0`$ $`\Phi`$ is a real analytic diffeomorphism from $`H^p(𝕋,ℂ)`$ to the space with the norm $`\big(\sum\max(1,|n|)^{2p}(x_n^2+y_n^2)\big)^{1/2}`$; $`\Phi`$ is canonical with $`\{x_n,y_n\}=-1`$; $`ℋ^{nls}\circ\Phi^{-1}`$ is a function $`𝖭(𝖨)`$ of the actions $`𝖨_n=\frac12(x_n^2+y_n^2)`$, analytic on the nonnegative sequences with $`\sum\max(1,|n|)^2𝖨_n<\infty`$; $`\Phi(0)=0`$, and $`d\Phi(0)`$ maps $`u`$ to $`(x_n,y_n)=(-\sqrt2\mathrm{Re}\,u_{-n},\sqrt2\mathrm{Im}\,u_{-n})`$. So $`𝖨_n(u)=|u_{-n}|^2+O(\|u\|^3)`$. In the angles of $`(x_n,y_n)`$ the equations with a Hamiltonian $`ℋ`$ are $`\dot\varphi_n=\partialℋ/\partial𝖨_n`$, $`\dot{𝖨}_n=-\partialℋ/\partial\varphi_n`$.

*Analyticity near $`0`$.* The function $`𝒩=ℋ^{nls}\circ\Phi^{-1}`$ is real analytic near $`0`$ on the space of the sequences $`v=(x_n,y_n)`$ with the norm $`|v|_1^2=\sum\max(1,|n|)^2(x_n^2+y_n^2)`$. Let $`𝒩=\sum_kq_k`$ be its expansion in homogeneous polynomials; so $`|q_k(v)|\le Cr^{-k}|v|_1^k`$ for complex $`v`$. As $`𝒩`$ depends only on the actions, each $`q_k`$ is invariant under the rotations of every pair $`(x_n,y_n)`$. So on sequences with finite support $`q_k=0`$ for odd $`k`$, and $`q_{2k}(v)=g_k(𝖨)`$ with a homogeneous polynomial $`g_k`$ of degree $`k`$. For complex $`𝖨`$ with finite support take $`x_n=\sqrt{2𝖨_n}`$, $`y_n=0`$. This gives $`|g_k(𝖨)|\le C\big(2r^{-2}\sum\max(1,|n|)^2|𝖨_n|\big)^k`$. So $`\sum_kg_k`$ is analytic near $`0`$ in the space with the norm $`\sum\max(1,|n|)^2|𝖨_n|`$, and it equals $`𝖭`$ on the nonnegative sequences. Cauchy's estimates give (36.5) for $`V_3=\sum_{k\ge3}g_k`$ in this norm.

*The quadratic term.* We need
```math
𝖭(𝖨)=\sum_n4\pi^2n^2𝖨_n+2\Big(\sum_n𝖨_n\Big)^2-\sum_n𝖨_n^2+V_3(𝖨),\qquad V_3=O(𝖨^3).\qquad(37.1)
```
This is well known; B. Grébert and T. Kappeler (Milan J. Math. 71 (2003), 141–174) and S. Kuksin and J. Pöschel (Ann. of Math. (2) 143 (1996), 149–179) are named as sources in the source text of [KM]; we have not read these two papers. A proof: let $`ℋ_2=\int|u_x|^2`$ and $`ℋ_4=\int|u|^4`$. The map $`\Phi^{-1}\circ d\Phi(0)`$ is symplectic and has the differential $`\mathrm{Id}`$ at $`0`$; so up to terms of order $`4`$ it is the time one map of a Hamiltonian $`\chi_3+\chi_4`$ with homogeneous polynomials $`\chi_3,\chi_4`$ of degree $`3`$ and $`4`$. As $`ℋ^{nls}`$ and $`𝖭`$ contain no terms of degree $`3`$, $`\{ℋ_2,\chi_3\}=0`$; therefore the terms of degree $`4`$ give $`𝖭_2=ℋ_4+\{ℋ_2,\chi_4\}`$. The flow of $`ℋ_2`$ is periodic in time. The average of $`\{ℋ_2,\chi_4\}`$ over this flow is zero, and $`𝖭_2`$ is invariant. So $`𝖭_2`$ is the average of $`ℋ_4=\sum_{k+l=k'+l'}u_ku_l\bar u_{k'}\bar u_{l'}`$, i.e. the sum over the terms with $`k+l=k'+l'`$, $`k^2+l^2=k'^2+l'^2`$, which means $`\{k,l\}=\{k',l'\}`$: $`2\big(\sum|u_k|^2\big)^2-\sum|u_k|^4`$.

*The functional.* Let $`𝖯`$ be the function (35.3) of the variables $`\zeta_n=\frac1{\sqrt2}(x_n+iy_n)`$, $`n\ge1`$, and $`F=𝖯\circ\Phi`$. As in 35.2 and 35.3 $`F`$ is real analytic on $`L^2`$, and $`\partial_{\bar u}F`$ maps $`H^p`$ analytically to $`H^p`$. (Without the weights $`2\pi n`$ the series (35.3) does not converge uniformly on bounded sets of $`\ell^2`$. But the bounds in the proof of Lemma 35.1 hold for all partial sums, so $`𝖯`$ is the sum of three bounded homogeneous polynomials of the degrees $`18`$, $`48`$ and $`80`$, and the same is true for its gradient; hence both are analytic.)

*This $`F`$ is not local either.* The argument is that of 35.3. Suppose that $`F(u)=\int f(x,u,\bar u)dx`$ for all small smooth $`u`$, with a smooth $`f`$. The part of degree $`18`$ of $`F`$ at $`u=0`$ is $`𝖯_{18}\circ d\Phi(0)`$, where $`𝖯_{18}`$ is the part of degree $`18`$ of $`𝖯`$. It does not change if $`u`$ is replaced by $`e^{i\alpha}u(\cdot+\tau)`$, because $`\sum k_n=\sum nk_n=0`$ for all exponents of $`𝖯`$. The average over $`\alpha`$ and $`\tau`$ shows that this part is $`c\int|u|^{18}dx`$ with a constant $`c`$. But it vanishes for $`u=e^{-2\pi ix}`$, because then only the mode $`1`$ is present. So $`c=0`$ and $`𝖯_{18}\circ d\Phi(0)=0`$, a contradiction.

*Slow variables.* We use the same set $`E\subset\{1,2,\dots\}`$ and put $`x_n=y_n=0`$ for $`n\notin E`$. By $`\sum k_n=0`$ the number $`M=\sum𝖨_n`$ is constant for the Hamiltonian $`𝖭+\varepsilon𝖯`$ on this space. Let $`𝖨_n=\kappa J_n`$, $`\vartheta_n=\varphi_n-(4\pi^2n^2+4M)t`$ and $`\sigma=-64\kappa t`$. As $`\sum k_n=\sum n^2k_n=0`$ for all exponents of $`𝖯`$, we get (36.6) with
```math
ℋ(J,\vartheta)=\frac{|J|^2}{64}-\frac{V_3(\kappa J)+\varepsilon𝖯(\kappa J,\vartheta)}{64\,\kappa^2}.
```
So 36.4 to 36.6 apply with $`64`$ in place of $`192`$ in (36.1), (36.6) and (36.8), and with the norm $`\sum\max(1,|n|)^2|𝖨_n|`$ in place of $`|𝖨|_{h_I^1}`$, for which the estimates in 36.5 hold a fortiori. The only difference is the sign of $`\sigma`$. The Hamiltonian $`𝖧(P,X)`$ of (36.8) is even in $`X`$. Hence with the solution $`(P,X)(\sigma)`$, $`0\le\sigma\le\sigma_1`$, of Proposition 34.1 also $`(P(-\sigma),-X(-\sigma))`$, $`-\sigma_1\le\sigma\le0`$, is a solution. With $`\sigma=-64\kappa t`$ it gives a solution for $`0\le t\le T=\frac{\sigma_1}{64\kappa}`$ whose actions at the time $`t`$ are $`\kappa J_n`$ with $`J=J^0+\Delta(P(64\kappa t))`$.

*Conclusion.* The bound for the norm and the change of the actions follow as in 36.7; here $`\|u\|_p^2`$ is comparable with $`\sum\max(1,|n|)^{2p}𝖨_n`$ for small $`u`$. Moreover $`\|u_{xx}\|_{L^2}^2=\sum(2\pi n)^4𝖨_n+O(\|u\|_2^3)`$, and by (35.2) $`\sum_nn^4\Delta(P)_n=1440\big(\sum_jP_{d_j}+\sum_jP_{y_j}\big)`$. So
```math
\sum_nn^4\big(J_n(\sigma_1)-J_n(0)\big)\to1440\Big(\frac{2+1}{\sqrt{11/6}}-\frac2{\sqrt{4/3}}\Big)=696.3\ldots>0,
```
and $`\|u_{xx}(T)\|_{L^2}^2-\|u_{xx}(0)\|_{L^2}^2\ge\kappa`$ for small $`\varepsilon`$. The bound for $`T`$ is the same up to a constant factor, which is absorbed by a factor $`\ell`$. $`\square`$

---

## 38. What is proved, what remains open, and credits

### 38.1 Proved

1. There is one analytic functional $`F`$, that of Theorem 12, with the following property. Let $`p\ge0`$ and $`R,a,b>0`$. For every sufficiently small $`\varepsilon`$ the estimate $`|𝒥_2(u(t))-𝒥_2(u_0)|\le\varepsilon^a`$, $`0\le t\le\varepsilon^{-1-b}`$, fails for (33.2) with this $`F`$ and some smooth $`u_0`$ with $`\|u_0\|_p\le R`$. So no such estimate can be proved for the class of all equations (4.1) in [HK]. The data which violate it depend on $`\varepsilon`$ and tend to $`0`$, and the change is a power of $`1/\log\frac1\varepsilon`$. So the analogue of Kuksin's Problem 7.5 for this class has a negative answer. (Problem 7.5 itself concerns local perturbations and is not decided, see 33.3, comment 3, and 38.2.)
2. In the sense of comment 1 in 33.3 the trivial time is optimal up to powers of $`\log\frac1\varepsilon`$ in this class. This is not proved for changes $`\delta`$ which do not tend to $`0`$. (For these see now Part 8, `NOTE-PART-8.md`.)
3. The same holds for the actions of the defocusing cubic NLS on the circle, with another $`F`$.

### 38.2 Not settled

1. *Local perturbations.* For $`F(u)=\int f(x,u)dx`$, in particular for $`f`$ independent of $`x`$, we prove here neither stability nor instability beyond the trivial time for all smooth data. (Stability with a change $`o(1)`$ up to times $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$, without a rate, is now proved in Part 10B, `NOTE-PART-10B.md`. For all smooth data and times $`\varepsilon^{-1-b}`$, $`b>0`$, we know neither stability nor instability.) This is the class of Kuksin's Problems 7.5 and 7.6; both remain open. A local functional is in the Birkhoff coordinates a series which contains all monomials with coefficients which we cannot choose, and terms of low degree with very different sizes. Our construction needs that at the lattice points the four monomials of $`R_j`$ have exactly the same amplitude and that all other forces are absent or have the same zeros.
2. *Changes which do not tend to $`0`$.* The solutions are small, $`\|u\|_p\sim\ell^{-2p-11/2}`$. The reason is the following. The vectors $`D_j`$, $`Y_j`$ annihilate the polynomials of degree $`\le3`$. The frequencies $`\partial H_K/\partial I_n`$ at a point $`I\ne0`$ are not of the form (polynomial in $`n`$) $`-6I_n`$; there are further terms of size $`O(|I|^2)`$. We estimate them by $`C|I|^2`$ times a power of $`K`$, and with this estimate they are harmless only if $`|I|^2`$ is much smaller than the actions in the last cells. This estimate is probably too pessimistic, because only the differences of the frequencies along the vectors $`D_j`$, $`Y_j`$ matter; we do not use this here. (For the Benjamin–Ono equation, with one constructed perturbation which is not local either, changes which do not tend to $`0`$ are proved in `NOTE-PART-7.md`. For the KdV equation they are proved in Part 8, `NOTE-PART-8.md`, for another functional, which is not local either.)
3. *A fixed initial value, or typical initial values, for $`\varepsilon\to0`$.*
4. The power of the logarithm. No effort was made to make it small.
5. *Stability with a change* $`o(1)`$, uniformly for smooth data in a ball, for the times $`T_0/\varepsilon`$ or longer (one reading of Problem 4.18 in [HK]); and the opposite, a change of at least $`\delta>0`$ independent of $`\varepsilon`$ (Kuksin's Problem 7.6). (The first is now proved in Part 10B, `NOTE-PART-10B.md`, for the times $`T_0/\varepsilon`$, and up to times $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$, for solutions which stay in a given ball of $`H^p`$, $`p\ge3`$. For one analytic functional, which is not local, the opposite is proved in Part 8, `NOTE-PART-8.md`, with times $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$. Problem 7.6 itself, for local perturbations, stays open.)

### 38.3 Credits

*Used from others:* the Birkhoff coordinates for KdV ([HK], Theorem 3.2, attributed there to T. Kappeler and co-authors) and for the defocusing NLS ([KM], Theorem 1.1); the form of the KdV Hamiltonian near $`0`$ ([HK], Section 3.6). The idea to study perturbations of KdV in these coordinates is classical; see [HK], Section 4.

*The method.* The variational construction (Maupertuis–Jacobi principle, minimal curves between sections, comparison of the gain at a corner with a barrier) is standard for instability in finite dimension; the sources are: V. Kaloshin, M. Levi, Bull. Amer. Math. Soc. 45 (2008), 409–427, and V. Kaloshin, M. Levi, M. Saprykina, Comm. Pure Appl. Math. 67 (2014), 748–775 (arXiv:1104.0580v1, Section 2.2); both name U. Bessi, Nonlinear Anal. 26 (1996), 1115–1135, and J. Mather as the origin of the variational approach; for metrics which are small along a network of lines G. A. Hedlund, Ann. of Math. 33 (1932), 719–739 (not read); V. Bangert, Ergodic Theory Dynam. Systems 10 (1990), 263–286, Section 5; M. Levi, ibid. 17 (1997), 187–203 (abstract). (These entries are those of Section 17 of Part 3, `NOTE-PART-3.md`.) The network which is produced by a tent map with the identity (35.5) is the one of Part 3 (published form: Theorem 2 of the paper `papers/p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.pdf`). New here is that no other forces are needed: the network is fixed by the terms $`\cos(d_j-2d_{j+1})`$ and $`\cos y_{m+1}`$ alone, the two amplitudes $`𝗎\gg𝗐`$ are separated by the degrees of the monomials, and all four amplitudes of $`R_j`$ agree identically, not only at the corners.

*Finite dimension.* J. Bourgain and V. Kaloshin (J. Funct. Anal. 229 (2005), 1–61; known to us through its abstract and through Section 1 of A. Bounemoura, Int. Math. Res. Not. IMRN 2012, no. 3, 685–716, arXiv:1006.2296v2) constructed perturbations of size $`\varepsilon`$ of quasi-convex integrable systems with about $`\log\frac1\varepsilon`$ degrees of freedom for which the actions drift by an amount of order one in a time which is linear in $`\frac1\varepsilon`$, or $`\varepsilon^{-1-c}`$ in one of the analytic examples. There the system depends on $`\varepsilon`$. Bounemoura (Section 1) concludes that for infinite dimensional systems "Nekhoroshev's mechanism does not survive and that 'fast diffusion' should prevail", and remarks that one cannot simply let the dimension be infinite in these examples. So the phenomenon of Theorem 12 was expected. For given $`\varepsilon`$ our orbit, too, lives in a system with about $`1.44\log\frac1\varepsilon`$ degrees of freedom. New is, as far as we know, that one fixed analytic $`F`$ serves all $`\varepsilon`$, and that the integrable part is that of KdV or NLS. The changes here tend to $`0`$; those in finite dimension do not. See also J. Bourgain, J. Anal. Math. 80 (2000), 1–35, and Ergodic Theory Dynam. Systems 24 (2004), 1331–1357 (both not openly accessible, not read). B. Yu and Y. Li (arXiv:2610.29307v1) construct two fixed analytic non-local Hamiltonian equations on the circle with small solutions of finite support whose norm is amplified after a time with the optimal order of the logarithm; there the linear frequencies are constructed as well. It is possible that the examples of Bourgain and Kaloshin can be carried over to KdV by the vectors $`𝐪(t)`$ of 35.2. We do not know of a published result of this kind for KdV or NLS. [HK] write in Section 4: "Despite there are no rigorously proven instability results for the perturbed KdV, we mention our believe that to study the instability, Theorem 3.2, 3.4 and 3.13 should be important." (In [HK] instability means changes of order one; the changes in Theorem 12 tend to $`0`$.)

*Stability.* The KAM theorem for perturbed KdV and the averaging theorems for typical data on the time interval $`\varepsilon^{-1}`$ are described in [HK], Section 4. Near finite-gap solutions with a *fixed* set of open gaps more is known. G. Huang (arXiv:2610.34601v3, Theorem 2.2) considers (33.2) with analytic $`F`$ and solutions which stay bounded in a stronger norm. Without any condition on the frequencies the actions change by at most $`C_\delta(r_0^2+\varepsilon^{2\delta})`$, $`0<\delta<\frac14`$, on $`[0,T_0/\varepsilon]`$, where $`r_0`$ is the initial size of the other modes. For $`r_0\le C\varepsilon^{1/4}`$ and under similar hypotheses he reaches the time $`\varepsilon^{-1-\alpha}`$ with some $`\alpha>0`$ (Corollary 6.5). For local perturbations S. Kuksin (*Three theorems on perturbed KdV*, 2008, 85–92; not openly accessible, quoted from Huang's Section 1.3) states that the change is $`o(1)`$ up to the time $`\varepsilon^{-1}`$ for data with $`I_j=0`$ for $`j>n`$, $`n`$ fixed, and small $`L^2`$ norm, and T. Kappeler and R. Montalto (Comm. Math. Phys. 385 (2021), 1871–1956) prove orbital stability of most finite-gap solutions for times of order $`\varepsilon^{-2}`$. For the Benjamin–Ono equation D. Bambusi and P. Gérard (Math. Z. 307 (2024), article 54, Theorem 2.2) prove stability of all actions near $`N`$-gap solutions, for bounded analytic perturbations and times exponentially long in $`\varepsilon^{-1/(2(N+1))}`$. For small data and a fixed local perturbation J. Bernier and B. Grébert (Arch. Ration. Mech. Anal. 241 (2021), 1139–1241; arXiv:2006.04397) treat generalized KdV equations for typical small data and times $`R^{-r}`$ for every $`r`$, where $`R`$ is the size of the data; they call their theorem a partial answer to the problem of [HK] which is quoted in 33.3 (they give it the number 5.18). These results do not contradict Theorem 12, where the number of open gaps grows like $`\log\frac1\varepsilon`$ and the solutions tend to $`0`$; in the last one the data are typical and the perturbation is local. The functional $`F`$ satisfies, after multiplication by a constant, the hypothesis on $`F`$ and $`\nabla F`$ in the KAM theorem of [HK] (Theorem 4.1).

*Other instability results near integrable equations* (only the abstracts were read): M. Guardia, Z. Hani, E. Haus, A. Maspero, M. Procesi, J. Eur. Math. Soc. 25 (2023), 1497–1551 (near finite-gap tori, for the cubic NLS on $`𝕋^2`$); H. Xu, arXiv:1508.01500v1 (cubic Szegő equation with a linear perturbation); Y. C. Li, arXiv:math/0607443v1 (discrete NLS, dimension 5); F. Giuliani, M. Guardia, arXiv:2204.10602v1 (lattices of pendula).

### 38.4 Exact claims and delicate steps

*Claims.* Theorem 12, Corollary 12.1, Theorem 13, Proposition 34.1. No computer-assisted step. The script `check6.py` (folder `checks/part-6`) repeats the integer computations in 35.2, 36.3 and 36.7 exactly and tests the formulas of 34.1 for small $`m`$; it is not needed for the proof.

*Delicate steps.*

1. *Uniformity in the dimension.* All constants in Section 34 are absolute; the dimension enters only through $`K=m+2`$, and $`2^{-m}`$ is smaller than $`\sqrt{𝗐}`$ by a fixed power of $`K\Lambda`$.
2. *$`V(P,\cdot)`$ vanishes identically on the line* $`g_i+ℝv_i`$, for every value of $`P`$, because $`U_j(1-\cos e_j)`$ and $`W_j(1-\cos A_j)(1-\cos B_j)`$ vanish there. So the reference momentum $`P_i`$ is the same at all points of the line, and no averaging of oscillating terms is needed.
3. *Lemma 34.4(b).* The deviation from the straight line is controlled by $`ℐ`$ itself. (34.12) holds for all speeds $`b'`$, so slow phases need no special treatment. The chain of inequalities for $`|y_j|`$ starts at $`y_{m+1}=e_m`$, which is fixed by the switch term.
4. *Step 1 in 34.6.* A whole interval of bad corners is replaced at once; a bad corner $`\xi_i\notin𝒢'`$ gives a barrier at two edges, which has to exceed $`0.21K2^{-m}`$. This fixes the condition on $`2^{-m}`$ in (A4).
5. *Positivity of the actions.* The momentum in the $`j`$-th cell has to be smaller than the actions there, which are as small as $`\rho`$. This is (36.11), (36.12), and it needs $`\sup|\nabla𝗁-P|\ll\rho`$, i.e. $`\kappa K^{7/2}\ll\rho`$.
6. *Convexity.* The second derivative of $`V_3(\kappa\tilde J)/\kappa^2`$ contains the factor $`\rho^{-1}`$ from the truncation; therefore $`\kappa\ll\rho K^{-7}`$.
7. *The quadratic term in (36.4)* and the vanishing of the third moments in (35.2).
8. *Smoothness.* $`v(t)`$ has finite support, so $`u(t)=\Psi^{-1}(v(t))`$ is smooth, although nothing is assumed about $`\Psi`$ in spaces of smooth functions except property 1.

### References

* [HK] G. Huang, S. Kuksin, *The KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2 (Nonlinearity 27 (2014), no. 9, R61–R88, https://doi.org/10.1088/0951-7715/27/9/R61). Read: Sections 1, 3.2, 3.3, 3.6, 4 (beginning), 4.1, 4.5 (partly), 4.6.
* [KM] T. Kappeler, R. Montalto, *Canonical coordinates with tame estimates for the defocusing NLS equation on the circle*, arXiv:1607.04454v1 (Int. Math. Res. Not. IMRN 2018, no. 5, 1473–1531, https://doi.org/10.1093/imrn/rnw233). Read: Section 1 up to Theorem 1.1 and the comments on it.
* [K] S. B. Kuksin, *Fifteen years of KAM for PDE*, preprint, ETH Zürich 2002, https://doi.org/10.3929/ethz-a-004447062; published in: Geometry, Topology, and Mathematical Physics, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, https://doi.org/10.1090/trans2/212/12. Read: Example 4.2 (equation (4.8), p. 17) and Problems 7.5 and 7.6 (p. 22), in excerpts from the preprint.

Further works which are cited above, with what was read for this note, by its author or by the third auditor:

* J. Bourgain, *Quasi-periodic solutions of Hamiltonian evolution equations*, in: Stochastic processes and functional analysis, Lect. Notes Pure Appl. Math. 186 (1997), 17–38. The sentence in 33.3, comment 6, is quoted from the public problem sheet P136, which quotes the preprint IHES/M/95/79.
* J. Bourgain, *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35, https://doi.org/10.1007/BF02791532, and *Remarks on stability and diffusion in high-dimensional Hamiltonian systems and partial differential equations*, Ergodic Theory Dynam. Systems 24 (2004), no. 5, 1331–1357, https://doi.org/10.1017/S0143385703000750. Not read.
* J. Bourgain, V. Kaloshin, *On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), no. 1, 1–61, https://doi.org/10.1016/j.jfa.2004.09.006. Read: the abstract.
* A. Bounemoura, *An example of instability in high-dimensional Hamiltonian systems*, Int. Math. Res. Not. IMRN 2012, no. 3, 685–716, https://doi.org/10.1093/imrn/rnr043, arXiv:1006.2296v2. Read: Section 1.
* T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, *On the convexity of the KdV Hamiltonian*, Comm. Math. Phys. 346 (2016), no. 1, 191–236, https://doi.org/10.1007/s00220-015-2563-x, arXiv:1502.05857v1. Read: the abstract.
* G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3. Read: Section 1 and the statements in Sections 2 and 6.
* S. B. Kuksin, *Three theorems on perturbed KdV*, in: Hamiltonian dynamical systems and applications, Springer 2008, 85–92, https://doi.org/10.1007/978-1-4020-6964-2_5. Not read.
* T. Kappeler, R. Montalto, *On the stability of periodic multi-solitons of the KdV equation*, Comm. Math. Phys. 385 (2021), no. 3, 1871–1956, https://doi.org/10.1007/s00220-021-04089-9, arXiv:2009.02721v2. Read: Theorem 1.1 and the comments on it.
* D. Bambusi, P. Gérard, *A Nekhoroshev theorem for some perturbations of the Benjamin–Ono equation with initial data close to finite gap tori*, Math. Z. 307 (2024), no. 3, article 54, https://doi.org/10.1007/s00209-024-03539-z, arXiv:2312.02833v1. Read: Theorem 2.2.
* J. Bernier, B. Grébert, *Long time dynamics for generalized Korteweg–de Vries and Benjamin–Ono equations*, Arch. Ration. Mech. Anal. 241 (2021), no. 3, 1139–1241, https://doi.org/10.1007/s00205-021-01666-z, arXiv:2006.04397. Read: the introduction.
* B. Yu, Y. Li, *Effective stability and sharp logarithmic time scales for Hamiltonian PDEs on the circle*, arXiv:2610.29307v1. Read: the abstract.
* Primary sources for the Birkhoff coordinates, which we quote through [HK] and [KM]: T. Kappeler, J. Pöschel, *KdV & KAM*, Springer 2003, https://doi.org/10.1007/978-3-662-08054-2, and B. Grébert, T. Kappeler, *The defocusing NLS equation and its normal form*, EMS 2014, https://doi.org/10.4171/131. An open source for the NLS coordinates is B. Grébert, T. Kappeler, J. Pöschel, *Normal form theory for the NLS equation*, arXiv:0907.3938v1.
