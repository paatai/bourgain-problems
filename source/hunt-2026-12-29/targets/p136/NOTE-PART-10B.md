# Part 10B. Stability of the actions up to times $`T(\varepsilon)/\varepsilon`$ with $`T(\varepsilon)\to\infty`$: an abstract theorem under strict convexity, and the KdV and Benjamin–Ono equations with local Hamiltonian perturbations

**The stability in this part has no rate; the times are $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$. Kuksin's Problems 7.5 and 7.6, which are about local perturbations of the KdV equation, stay open.**

*Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing the text, audited it. The first auditor examined Sections 55, 56, 57.1 and 57.2 and the literature (`AUDIT-PART-10B-1.md`), the second one Sections 56 and 57 (`AUDIT-PART-10B-2.md`). The first auditor tried to break Theorem 19 and could not, and found no error in a theorem, in a proof or in a constant; its verdict is "valid" on Section 56, on 57.1 and 57.2 and on all theorems, and "valid with minor fixes" on the introduction, on Sections 55 and 58 and on the part as a whole. The findings concern the wording, hypotheses which were not named in 55.3, the description of earlier results, and credits. The report also contains an example (its Section 5.2) which shows that no rate is possible in the generality of Theorems 19 and 20, and that the compactness in the hypotheses of Theorem 19 cannot be replaced by boundedness. The second auditor found no error and no gap; its verdict on the part as a whole and on every item is "valid", and its seven remarks concern the wording. After the audits the following was changed. The definition of stability in the introduction and the two statements in 55.3 now say exactly up to which time the solutions are bounded, which hypotheses are used and for which perturbations each statement holds. An example at the end of 57.2 shows why the existence of the solution is a hypothesis in Theorem 20. Remark 3 in 55.1 is new: for perturbations which are only of class $`C^1`$ no rate is possible which holds for all of them. It is due to the first auditor, and the proofs are in Section 5.2 of its report; the author of this text and the agent that coordinated the work, both AI agents, checked them independently of each other. The second paragraph of this remark is an addition of the author after the audits: for every given function $`T_0(\varepsilon)`$ which tends to infinity there is such a perturbation for which, for arbitrarily small $`\varepsilon`$, some actions change by a fixed amount within the time $`T_0(\varepsilon)/\varepsilon`$. It was checked only by the author and by the agent that coordinated the work. In 56.4 a remark on strict convexity in the usual sense was added, with a proof. In 55.4 the results of G. Huang are described more exactly, and the comments on finite dimension, on what is known about the method and on examples with many degrees of freedom are new or longer. Some sentences in 57.3 and 57.7 were completed. No theorem, corollary or lemma, no formula and no constant was changed. Some of these corrections come from another AI agent, which read the text for the author. The first report also contains a second proof of Theorem 19, which uses Fourier coefficients in the angles in the place of measures (its Section 4). The second report contains another proof of this theorem, which its author wrote down before reading Section 56 (its Section 3), and second derivations of (57.7) for the Benjamin–Ono equation and of the estimates in 57.6 (its Section 5). Nobody audited these. There is an independent proof of Theorem 19 and, for smooth initial values, of Theorem 21: another AI agent, which knew only the statements and not this text, wrote `INDEPENDENT-PROOF-PART-10B.md`, and three further AI agents audited it, each of them a part (`AUDIT-INDEPENDENT-PROOF-PART-10B-1.md`, `AUDIT-INDEPENDENT-PROOF-PART-10B-2.md` and `AUDIT-INDEPENDENT-PROOF-PART-10B-3.md`). It does not use Part 10A, but contains an own proof of the strict concavity of the KdV Hamiltonian at the actions of the potentials in $`H^1`$. For finitely many open gaps this is the same argument as in Part 10A, found independently; the passage to infinitely many open gaps is different. `INDEPENDENT-PROOF-LOSS-OF-STABILITY.md`, by another AI agent which knew only a statement and not this text, does not concern KdV: it proves, by another method, the abstract counterpart of what Parts 8 and 9 prove for one non-local perturbation of KdV, namely that under the hypotheses (H1), (H2), (H3) of the abstract theorem no stability for times $`\varepsilon^{-1-b}`$ holds (compare 55.3). Two further AI agents audited it, each of them a part (`AUDIT-INDEPENDENT-PROOF-LOSS-OF-STABILITY-1.md` and `AUDIT-INDEPENDENT-PROOF-LOSS-OF-STABILITY-2.md`). The audit reports refer to the audited version (61434 bytes, sha256 `5a3f2349520721255ff2cd8541b1eba21f1a2c9368cb4969246f333f467e2fd7`). The text is unrefereed, and no human has checked it.*

(Continuation of Part 10A, `NOTE-PART-10A.md`. Section 35 is in `NOTE-PART-6.md`, Section 39 in `NOTE-PART-7.md`, Section 51 in `NOTE-PART-9.md`. The sections of this part have the numbers 55 to 58, the formulas the numbers (55.x) to (57.x). The abstract Theorem 19 is proved here completely. For the KdV equation Theorem 18 of Part 10A is used; for the Benjamin–Ono equation it is not needed. The other facts which are used about the two equations are quoted in 57.1.)

**What is shown.** We consider the KdV equation on the circle with a *local* Hamiltonian perturbation, $`u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_xf(x,u)`$, where $`f`$ is any smooth function, for all initial values in a ball of $`H^p`$. Here $`p\ge3`$ is an integer, and the radius of the ball is arbitrary. There is no smallness condition, no condition on the number or the size of the gaps, and no nonresonance condition. For every $`T_0`$ and all sufficiently small $`\varepsilon`$ the solutions exist for $`0\le t\le T_0/\varepsilon`$, they stay bounded in $`H^p`$, and their actions change by $`o(1)`$ as $`\varepsilon\to0`$, uniformly for all these initial values and times. The change is measured in a weaker norm than the one in which the data are bounded; it corresponds to the space $`H^{p-1}`$. In other words, there is a function $`T(\varepsilon)`$ with $`T(\varepsilon)\to\infty`$ as $`\varepsilon\to0`$ such that the changes are $`o(1)`$ up to the time $`T(\varepsilon)/\varepsilon`$ (Theorem 21, Corollary 21.1). The same is true for the Benjamin–Ono equation. For a general perturbation $`\varepsilon\,\partial_x\nabla F(u)`$, with a function $`F`$ of class $`C^1`$ on $`H^1`$, we prove the same for all solutions which stay in a ball of $`H^p`$ up to the time in question; here the bound in $`H^p`$ is a hypothesis (Theorem 20). Both results follow from an abstract theorem on perturbations of infinite-dimensional integrable systems with a strictly convex or strictly concave Hamiltonian, on sets which are compact in the weak topology (Theorem 19).

**What is not shown.** The proof is by contradiction and compactness. It gives no rate, neither for the $`o(1)`$ nor for $`T(\varepsilon)`$. (For perturbations which are only of class $`C^1`$, as in Theorems 19 and 20, no rate is possible which holds for all of them, see Remark 3 in 55.1. For analytic $`F`$ and for the local perturbations of Theorem 21 we do not know whether one is possible.) Nothing is proved about changes of the size $`\varepsilon^a`$, and nothing about times $`\varepsilon^{-1-b}`$ with $`b>0`$. The trivial estimate $`|I(t)-I(0)|\le C\varepsilon t`$ shows that the changes are small for $`t\le c/\varepsilon`$ with a small $`c`$. Our theorems go from there to $`T(\varepsilon)/\varepsilon`$, and not further. Kuksin's Problems 7.5 (stability for exponentially long times) and 7.6 (diffusion), which concern local perturbations, are not decided.

**A problem of Huang and Kuksin.** [HK], Section 4.6, asks: "Problem 4.18 Is it possible to prove a long-time stability result for perturbed KdV under hamiltonian perturbations, e.g. for equation (4.1), that holds for all 'smooth' initial data?" Equation (4.1) is $`u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\nabla F(u)`$ with an analytic functional $`F`$ on $`H^1`$. Just before this the authors speak of times of order $`\varepsilon^{-q}`$, $`q\ge1`$ (they write $`p`$ for $`q`$), they recall that their averaging theorem gives $`q=1`$ for typical initial data and smoothing perturbations, and they write: "Stability on time-intervals of order $`\epsilon^{-2}`$ seems to be a much harder question." Let stability up to the time $`T`$ mean the following, for every ball of $`H^p`$, $`p\ge3`$: if a solution stays in the ball on an interval $`[0,t]`$ with $`t\le T`$, then its actions change on this interval by $`o(1)`$ as $`\varepsilon\to0`$, uniformly for all these solutions and all these $`t`$. Then we can say the following.

* (a) For every $`F`$ as in (4.1) there is stability up to the time $`T_0/\varepsilon`$, for every $`T_0`$ (Theorem 20). That the solutions exist and stay in a ball does not follow from the analyticity of $`F`$ on $`H^1`$ alone; so for general $`F`$ we cannot say "for all initial data". For example let $`F(u)=\int\varphi u\,dx`$ with $`\varphi\in H^{-1}`$, $`\varphi\notin L^2`$. This $`F`$ is analytic on $`H^1`$, but for it and for $`\varepsilon\ne0`$ the equation (4.1) has no solution in $`H^p`$, $`p\ge3`$, on any interval $`[0,T]`$, $`T>0`$ (see the end of 57.2). For the local perturbations $`\varepsilon\,\partial_xf(x,u)`$ with smooth $`f`$ we can say it: for small $`\varepsilon`$ all solutions with initial values in a given ball of $`H^p`$ exist and stay in a larger ball up to the time $`T_0/\varepsilon`$, and their actions change by $`o(1)`$, uniformly (Theorem 21).
* (b) Stability up to the time $`\varepsilon^{-1-b}`$ is false in the class (4.1), for every $`b>0`$. By Theorem 16 there is an analytic functional $`F`$, which is not local and is constructed for this purpose, such that for all small $`\varepsilon`$ there are smooth solutions on intervals $`[0,T_\varepsilon]`$, $`T_\varepsilon\le\varepsilon^{-1}(\log\frac1\varepsilon)^{C(p)}`$, which are bounded in $`H^p`$ on these intervals independently of $`\varepsilon`$, and for which certain fixed actions change by at least $`0.6\,\kappa`$. Here $`\kappa>0`$ does not depend on $`\varepsilon`$; the initial values depend on $`\varepsilon`$. (Theorem 17 gives such solutions, for another $`F`$, in one compact subset of $`C^\infty`$.)

So for the class (4.1) the exponent $`q=1`$ is optimal in this sense. For local perturbations and all initial values in a ball of $`H^p`$ everything beyond the time $`T(\varepsilon)/\varepsilon`$ remains open. (For special initial values more is known, see 55.4, comment 2.)

## 55. Results

### 55.1 The abstract theorem

Let $`a_n`$, $`n\ge1`$, be positive numbers. $`E`$ is the space of the real sequences $`h=(h_n)_{n\ge1}`$ with $`|h|_E=\sum a_n|h_n|<\infty`$, and $`E'`$ is the space of the real sequences $`\xi`$ with $`|\xi|_{E'}=\sup_n|\xi_n|/a_n<\infty`$. We write $`\langle\xi,h\rangle=\sum\xi_nh_n`$. For a complex sequence $`z=(z_n)_{n\ge1}`$ let $`I(z)=(|z_n|^2)_{n\ge1}`$. For a real sequence $`\xi`$ and $`r\inℝ`$ let
```math
R^\xi_rz=\big(e^{-ir\xi_n}z_n\big)_{n\ge1}.
```
Let $`ℬ`$ be a set of complex sequences which is compact in the topology of coordinatewise convergence (this topology is metrizable) and invariant under rotations: $`R^\xi_rℬ=ℬ`$ for all $`\xi`$ and $`r`$. We assume:

* (H0) $`I(z)\in E`$ for all $`z\inℬ`$, and $`I:ℬ\to E`$ is continuous. So $`K=I(ℬ)`$ is a compact subset of $`E`$.
* (H1) $`\omega_n(I)=\lambda_n+\Omega_n(I)`$ with arbitrary real numbers $`\lambda_n`$ and a map $`\Omega=(\Omega_n)_{n\ge1}`$ of class $`C^1`$ from an open set $`W\subset E`$ to $`E'`$; $`W`$ contains, with any two points of $`K`$, the segment between them.
* (H2) If $`I\in K`$, $`h\in E`$, $`h\ne0`$, and if $`h_n=0`$ for all $`n`$ with $`I_n=0`$, then $`\langle D\Omega(I)h,h\rangle\ne0`$.
* (H3) $`X_n:ℬ\toℂ`$, $`n\ge1`$, are continuous functions. With $`g_n(z)=2\mathrm{Re}(\bar z_nX_n(z))`$ the map $`g=(g_n)_{n\ge1}`$ is continuous from $`ℬ`$ to $`E`$. There is a continuous function $`F:ℬ\toℝ`$ such that for all $`z\inℬ`$ and all $`\xi`$ with only finitely many $`\xi_n\ne0`$ the function $`r\mapsto F(R^\xi_rz)`$ is differentiable, with
```math
\frac d{dr}F(R^\xi_rz)=-\big\langle\xi,g(R^\xi_rz)\big\rangle .\qquad(55.1)
```

We consider the system
```math
z_n'=-i\,\omega_n(I(z))\,z_n+\varepsilon X_n(z)\qquad(n\ge1).\qquad(55.2)
```
A *solution in $`ℬ`$ on* $`[0,T]`$ is a map $`z:[0,T]\toℬ`$ whose coordinates are of class $`C^1`$ and satisfy (55.2).

If $`\omega=\nabla H`$, then $`D\Omega(I)`$ is the second derivative of $`H`$, and (H2) says that this second derivative is definite in the directions $`h`$ which leave the vanishing actions fixed. (For strict convexity in the usual sense see Remark 4 in 56.4.) (55.1) is the only part of the Hamiltonian structure which is used: it holds if $`X_n=-i\,\partial F/\partial\bar z_n`$, and it says nothing about $`\mathrm{Im}(\bar z_nX_n)`$. (The sign in (55.1) plays no role, because $`F`$ may be replaced by $`-F`$.)

**Theorem 19.** *Assume* (H0) *to* (H3). *For all $`T_0,\delta>0`$ there is $`\varepsilon_0>0`$ such that for $`0<\varepsilon\le\varepsilon_0`$ and $`0<T\le T_0/\varepsilon`$ every solution $`z`$ of (55.2) in $`ℬ`$ on $`[0,T]`$ satisfies*
```math
|I(z(t))-I(z(0))|_E\le\delta\qquad(0\le t\le T).
```

**Corollary 19.1.** *There are $`\varepsilon_1>0`$ and a function $`T(\varepsilon)`$ on $`(0,\varepsilon_1]`$ with $`T(\varepsilon)\to\infty`$ as $`\varepsilon\to0`$, such that $`|I(z(t))-I(z(0))|_E\le1/T(\varepsilon)`$ for $`0\le t\le T`$, for all $`0<T\le T(\varepsilon)/\varepsilon`$ and all solutions of (55.2) in $`ℬ`$ on $`[0,T]`$.*

*Proof.* Let $`\varepsilon_1>\varepsilon_2>\dots`$ be numbers with $`\varepsilon_k\to0`$ such that Theorem 19 holds for $`T_0=k`$, $`\delta=1/k`$ with $`\varepsilon_0=\varepsilon_k`$. Put $`T(\varepsilon)=k`$ for $`\varepsilon_{k+1}<\varepsilon\le\varepsilon_k`$. $`\square`$

*Remarks.*

1. *The weak topology.* The typical example is a ball $`ℬ=\{z:\sum b_n|z_n|^2\le R^2\}`$ with $`b_n/a_n\to\infty`$. On such a ball of a Hilbert space the topology of coordinatewise convergence is the weak topology. (H0) holds because $`\sum_{n>N}a_n|z_n|^2\le R^2\max_{n>N}a_n/b_n`$. (H3) requires that the perturbation is continuous in the weak topology, in the sense which is stated there. The theorem concerns all solutions which stay in $`ℬ`$. That they do so has to be shown separately.
2. *(H2) cannot be omitted.* Let $`\omega(I)=(2I_1,-2I_2,0,0,\dots)`$ and $`F=\mathrm{Re}(z_1z_2)`$, so $`X_1=-\frac i2\bar z_2`$, $`X_2=-\frac i2\bar z_1`$, and $`X_n=0`$ for $`n>2`$. The set $`\{I_1=I_2\}`$ is invariant, and on it $`w=z_1z_2`$ satisfies $`w'=-i\varepsilon|w|`$. For $`w(0)=-is`$, $`s>0`$, we get $`I_1(t)=I_2(t)=se^{\varepsilon t}`$. So the actions change by a fixed amount within a time $`C/\varepsilon`$. Here $`\langle D\Omega(I)h,h\rangle=2h_1^2-2h_2^2`$. (This is a version of a classical example of N. Nekhoroshev, see 55.4, comment 5.)
3. *No rate is possible in this generality.* (This remark is due to the first auditor of this part, an AI agent. The proofs are in Section 5.2 of the audit report `AUDIT-PART-10B-1.md`.) Let $`h=\frac12(I_1^2+I_2^2)`$, with two degrees of freedom, i.e. $`\omega_n(I)=I_n`$ for $`n=1,2`$. For every function $`\eta(\varepsilon)`$ with $`\eta(\varepsilon)\to0`$ as $`\varepsilon\to0`$ there are a perturbation $`F`$ of class $`C^1`$, which satisfies the hypotheses of Theorem 19, and numbers $`\varepsilon_m\to0`$ such that for $`\varepsilon=\varepsilon_m`$ some solution satisfies $`|I(z(1/\varepsilon_m))-I(z(0))|\ge\eta(\varepsilon_m)`$. The same is true for Theorem 20, with a function $`F\in C^1(H^1)`$ which depends only on the coordinates $`z_1(u)`$, $`z_2(u)`$ of 57.1, and with two-gap solutions. Moreover, Theorem 19 is false if in (H0) and (H3) the maps $`I`$ and $`g`$ are only bounded in $`E`$ and continuous in each coordinate. This remark says nothing about analytic $`F`$, and nothing about the local perturbations of Theorem 21: for them we do not know whether a rate is possible.

   (Added after the audits; it was checked only by the author and by the coordinating AI agent.) In the same way one sees that the time cannot be estimated either. *For every function $`T_0(\varepsilon)`$ with $`T_0(\varepsilon)\to\infty`$ as $`\varepsilon\to0`$ there are, for the same $`h`$, a perturbation $`F`$ of class $`C^1`$ and numbers $`\varepsilon_m\to0`$ such that for $`\varepsilon=\varepsilon_m`$ the actions of some solution change by more than $`\frac12`$ within the time $`T_0(\varepsilon_m)/\varepsilon_m`$.* Proof. The example in Section 5.2 of the report is, for small $`\varepsilon`$, a smooth function $`F_\varepsilon`$ of $`(\theta,I)`$ with $`|F_\varepsilon|\le\varepsilon`$ and with first derivatives which are bounded independently of $`\varepsilon`$, such that for the perturbation $`\varepsilon F_\varepsilon`$ the actions of a solution run with the speed $`\varepsilon`$ along the arc $`\{(\cos\varphi,\sin\varphi):\frac\pi6\le\varphi\le\frac\pi3\}`$. The same construction works for the arcs with the radius $`r\in[1,\frac32]`$ in the place of $`1`$, with the same bounds. (In the proof that the supports are disjoint $`\pi+2\varepsilon`$ is replaced by $`\frac{3\pi}2+2\varepsilon`$, which is still smaller than $`2\pi`$.) On the support of the function we have $`\big||I|-r\big|\le\varepsilon`$. For $`m\ge1`$ let $`r_m=1+2^{-m}`$ and $`\ell_m=\frac1m`$, and let $`F^{(m)}`$ be the function of the example for the radius $`r_m`$ and a number $`\varepsilon'_m\le2^{-m-4}`$ in the place of $`\varepsilon`$. The supports of the $`F^{(m)}`$ are disjoint, their first derivatives are bounded by one constant, and $`\ell_m\to0`$. So $`F=\sum\ell_mF^{(m)}`$ converges in $`C^1`$. Let $`\varepsilon_m=\varepsilon'_m/\ell_m`$. For $`\varepsilon=\varepsilon_m`$ we have $`\varepsilon F=\varepsilon'_mF^{(m)}`$ near the curve which belongs to $`F^{(m)}`$. So this curve is a solution. On it the actions change by $`2r_m\sin\frac\pi{12}>\frac12`$ in the time $`\frac\pi6r_m/\varepsilon'_m\le1/(\ell_m\varepsilon_m)`$. Finally we choose $`\varepsilon'_m`$ so small that $`\varepsilon_m\le\frac1m`$ and $`T_0(\varepsilon_m)\ge1/\ell_m`$. $`\square`$ For Theorem 20 the same is true, with two-gap solutions and with a number $`\delta_0>0`$ in the place of $`\frac12`$: one takes arcs of a fixed small length on different level curves of the unperturbed Hamiltonian, as in the report.

### 55.2 The KdV and the Benjamin–Ono equation

We treat two equations for real functions $`u`$ on the circle with mean value $`0`$:
```math
\text{KdV:}\quad u_t=-u_{xxx}+6uu_x+\varepsilon\,\partial_x\nabla F(u),\qquad x\in𝕋=ℝ/ℤ,\qquad(55.3)
```
```math
\text{BO:}\quad u_t=𝖧\partial_x^2u-\partial_x(u^2)+\varepsilon\,\partial_x\nabla F(u),\qquad x\in𝕋=ℝ/2\piℤ,\qquad(55.4)
```
where $`𝖧`$ is the Hilbert transform. In both cases $`\int\cdot\,dx`$ denotes the *mean value over one period*, i.e. $`\int_0^1`$ for KdV and $`\frac1{2\pi}\int_0^{2\pi}`$ for BO, and $`\nabla`$ is the gradient with respect to $`\int uv\,dx`$. $`H^m`$, $`m\inℤ`$, is the Sobolev space of the real functions (distributions for $`m<0`$) with mean value $`0`$, and $`\|u\|_m=(\int(\partial_x^mu)^2dx)^{1/2}`$ for $`m\ge0`$; so $`\|u\|_m\le\|u\|_{m+1}`$. $`I_n(u)`$, $`n\ge1`$, are the actions of the unperturbed equation. For KdV they are those of 35.1 and of Part 10A, for BO they are the numbers $`\gamma_n(u)`$ of 39.1. For $`u\in H^m`$ we have $`\sum n^{2m+1}I_n(u)<\infty`$. The set
```math
𝒯(u)=\{w\in H^0:I_n(w)=I_n(u)\text{ for all }n\}
```
is the invariant torus of the unperturbed equation which contains $`u`$. If $`u\in H^m`$, then $`𝒯(u)`$ is a compact subset of $`H^m`$.

Let $`p\ge3`$ be an integer and $`F:H^1\toℝ`$ of class $`C^1`$, so that $`\nabla F(u)\in H^{-1}`$. A *solution in $`H^p`$ on* $`[0,T]`$ is a function $`u\in C([0,T],H^{p-1})`$ with $`\sup_t\|u(t)\|_p<\infty`$ which satisfies the equation in the sense of distributions. The estimates are
```math
\sum_{n\ge1}n^{2p-1}|I_n(u(t))-I_n(u(0))|\le\delta,\qquad\mathrm{dist}_{H^{p-1}}\big(u(t),𝒯(u(0))\big)\le\delta .\qquad(55.5)
```

**Theorem 20 (general perturbations).** *Let $`p\ge3`$ be an integer, $`F:H^1\toℝ`$ of class $`C^1`$, and $`\rho,T_0,\delta>0`$. There is $`\varepsilon_0>0`$ such that for $`0<\varepsilon\le\varepsilon_0`$ and $`0<T\le T_0/\varepsilon`$ every solution $`u`$ of (55.3) in $`H^p`$ on $`[0,T]`$ with $`\sup_t\|u(t)\|_p\le\rho`$ satisfies (55.5) for $`0\le t\le T`$. The same is true for (55.4).*

Now let $`f`$ be a real function in $`C^\infty(𝕋\timesℝ)`$, $`𝖥(x,s)=\int_0^sf(x,\sigma)\,d\sigma`$ and
```math
F(u)=\int𝖥(x,u(x))\,dx,\qquad\text{so that}\quad\partial_x\nabla F(u)=\partial_xf(x,u).
```

**Theorem 21 (local perturbations).** *Let $`p\ge3`$ be an integer, $`f\in C^\infty(𝕋\timesℝ)`$ real, and $`R,T_0,\delta>0`$. There are $`\varepsilon_0>0`$ and $`R'>0`$ such that for all $`0<\varepsilon\le\varepsilon_0`$ and all $`u_0\in H^p`$ with $`\|u_0\|_p\le R`$ the equation*
```math
u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_xf(x,u)
```
*has a unique solution $`u`$ in $`H^p`$ on $`[0,T_0/\varepsilon]`$ with $`u(0)=u_0`$, and $`\|u(t)\|_p\le R'`$ and (55.5) hold for $`0\le t\le T_0/\varepsilon`$. If $`u_0\in C^\infty`$, then $`u`$ is smooth. The same is true for the equation $`u_t-𝖧\partial_x^2u+\partial_x(u^2)=\varepsilon\,\partial_xf(x,u)`$.*

No growth condition on $`f`$ is needed. $`\varepsilon_0`$ and $`R'`$ depend on $`p`$, $`f`$, $`R`$, $`T_0`$ (and $`\varepsilon_0`$ on $`\delta`$), but not on $`u_0`$. The theorem is also true on $`[-T_0/\varepsilon,0]`$, because $`(t,x)\mapsto(-t,-x)`$ transforms the equation into one of the same kind, with $`f(-x,s)`$ in the place of $`f(x,s)`$, and does not change the actions. For initial values with mean value different from $`0`$ see 57.7.

**Corollary 21.1.** *Let $`p`$, $`f`$, $`R`$ be as in Theorem 21. There are $`\varepsilon_1>0`$ and a function $`T(\varepsilon)`$ on $`(0,\varepsilon_1]`$ with $`T(\varepsilon)\to\infty`$ as $`\varepsilon\to0`$, such that for all $`u_0\in H^p`$ with $`\|u_0\|_p\le R`$ the solution exists on $`[0,T(\varepsilon)/\varepsilon]`$ and satisfies (55.5) there with $`\delta=1/T(\varepsilon)`$. For KdV the integrals $`𝒥_l(u)=\int(\frac12(\partial_x^lu)^2+\dots)dx`$, $`0\le l\le p-1`$, and the eigenvalues $`\lambda_0(u)<\lambda_1^-(u)\le\lambda_1^+(u)<\dots`$ of $`-\partial_x^2+u`$ on the functions of period $`2`$ also change by $`o(1)`$, uniformly for all these $`u_0`$, for $`0\le t\le T(\varepsilon)/\varepsilon`$ and for all indices of the eigenvalues.*

(The bound $`R'`$ in Theorem 21 depends on $`T_0`$. So we do not claim a bound in $`H^p`$ which is uniform up to the time $`T(\varepsilon)/\varepsilon`$; in $`H^{p-1}`$ (55.5) gives such a bound.)

### 55.3 Two statements side by side

In 1997 J. Bourgain wrote (*Quasi-periodic solutions of Hamiltonian evolution equations*, Lect. Notes Pure Appl. Math. 186, final section; quoted from the public problem sheet P136): "Presently, there do not seem to be satisfactory PDE counterparts of the Nekhoroshev theorem under convexity assumption of the Hamiltonian, even endowing the phase space with the weak topology." The following two statements concern this sentence. We state them with their hypotheses, and leave it to the reader to judge what they say together.

*(A) Stability up to the time $`T(\varepsilon)/\varepsilon`$.* Hypotheses: the frequencies are $`\lambda+\Omega(I)`$ with $`\Omega`$ of class $`C^1`$ in the sense of (H1), and $`D\Omega(I)`$ is definite, in the sense of (H2), at all actions which occur; the perturbation is Hamiltonian and continuous in the weak topology, in the sense of (H3); the solutions stay in a set $`ℬ`$ which is compact in the weak topology, is invariant under the rotations of the angles, and satisfies (H0). Conclusion: there is a function $`T(\varepsilon)`$ with $`T(\varepsilon)\to\infty`$ such that the actions of all these solutions change by $`o(1)`$, uniformly, for $`t\le T(\varepsilon)/\varepsilon`$, as long as the solutions stay in $`ℬ`$ (Corollary 19.1). $`T(\varepsilon)`$ depends on the perturbation and on $`ℬ`$. There is no estimate for $`o(1)`$ and for $`T(\varepsilon)`$; for perturbations which are only of class $`C^1`$ there cannot be one which holds for all of them (Remark 3 in 55.1). For KdV and BO the hypotheses hold for every ball of $`H^p`$, $`p\ge3`$, and every $`F`$ of class $`C^1`$ on $`H^1`$, if the solutions stay in the ball; $`ℬ`$ is the image, in the coordinates $`z`$, of the union of the invariant tori which meet the ball (Theorem 20 and 57.2). For local perturbations with smooth $`f`$ the solutions stay in a larger ball, which depends on $`T_0`$, up to the time $`T_0/\varepsilon`$, for every $`T_0`$ and all small $`\varepsilon`$ (Theorem 21); the conclusion holds for them, too (Corollary 21.1).

*(B) Loss of stability within times shorter than $`\varepsilon^{-1-b}`$, for every $`b>0`$.* For KdV there is a functional $`F`$, analytic on $`H^0`$, invariant under translations, with $`\partial_x\nabla F`$ analytic from $`H^m`$ to $`H^m`$ for every $`m\ge0`$, not local, and constructed for this purpose, such that for every integer $`p\ge2`$, every sufficiently small $`\kappa>0`$ and all sufficiently small $`\varepsilon`$ there is a smooth solution on an interval $`[0,T_\varepsilon]`$, $`T_\varepsilon\le\varepsilon^{-1}(\log\frac1\varepsilon)^{C(p)}`$, with $`\|u(t)\|_p\le C_p\kappa^{1/2}`$, for which certain fixed actions change by at least $`0.6\,\kappa`$ (Theorem 16). For another such $`F`$ the solutions stay in one compact subset of $`C^\infty`$, with $`T_\varepsilon\le\varepsilon^{-1}\exp((\log\frac1\varepsilon)^{2/3})`$ (Theorem 17). For BO there is a similar result, for every $`\kappa>0`$ (Theorem 14). The initial values depend on $`\varepsilon`$. (For an abstract system as in (A), with a Hamiltonian which is a quadratic function of the actions, and for a sequence of values of $`\varepsilon`$ which tends to $`0`$, such a loss of stability is proved by another method in `INDEPENDENT-PROOF-LOSS-OF-STABILITY.md`.)

The functionals in (B) are of class $`C^1`$ on $`H^1`$, so (A) applies to them. For the functional of Theorem 16, for $`p\ge3`$ and the ball of radius $`C_p\kappa^{1/2}`$ in $`H^p`$, every function $`T(\varepsilon)`$ with the property in (A) is smaller than $`(\log\frac1\varepsilon)^{C(p)}`$ for small $`\varepsilon`$. (In particular, for solutions which are bounded in $`H^p`$, $`p\ge3`$, changes as in (B) are not possible within a time $`T_0/\varepsilon`$ with a fixed $`T_0`$. This was left open in 51.7 of Part 9.) So for each of the perturbations of KdV and BO in (A), and uniformly for the solutions which stay in a given ball of $`H^p`$, $`p\ge3`$, there is stability up to a time $`T(\varepsilon)/\varepsilon`$ with $`T(\varepsilon)\to\infty`$; the function $`T(\varepsilon)`$ depends on the perturbation and on the ball. For some of these perturbations, which are even analytic, there is no stability up to $`\varepsilon^{-1-b}`$, for any $`b>0`$, and hence none for exponentially long times as in the finite-dimensional theorem. For local perturbations we have (A), and we know nothing like (B). (B) says nothing about solutions which are bounded, uniformly in $`\varepsilon`$, in a space of analytic functions, nothing about fixed initial values for $`\varepsilon\to0`$ (for BO see Theorem 15, where the changes may tend to $`0`$), and nothing about typical initial values.

### 55.4 Further comments

1. *Kuksin's problems.* Problem 7.5 of [K] asks to prove or disprove, for $`u_t=\frac14\partial_x(u_{xx}+3u^2+\varepsilon f(x,u))`$ and initial values with $`H_j(u_0)\le K`$ for $`j\le m`$, that the integrals $`H_j`$ of the KdV hierarchy change at most by $`\varepsilon^a`$ for $`0\le t\le\exp(\varepsilon^{-b})`$ and $`j\le\tilde m`$, where $`\tilde m\to\infty`$ as $`m\to\infty`$. Up to a change of the variables this is the equation of Theorem 21. We get $`o(1)`$ in the place of $`\varepsilon^a`$ and $`T(\varepsilon)/\varepsilon`$ in the place of $`\exp(\varepsilon^{-b})`$. This neither proves nor disproves the statement. Problem 7.6 asks for solutions for which some $`H_j`$ changes by $`\delta>0`$ up to a time $`T_\varepsilon`$, where $`j`$ and $`\delta`$ do not depend on $`\varepsilon`$. For such solutions with initial values in a fixed ball of $`H^p`$, $`p\ge3`$, and $`j\le p-1`$, Corollary 21.1 gives only a necessary condition: $`\varepsilon T_\varepsilon\to\infty`$.
2. *Earlier results on perturbed KdV.* The averaging theorem of G. Huang and S. Kuksin ([HK], Theorem 4.7) concerns times $`T/\varepsilon`$, perturbations without loss of derivatives, which need not be Hamiltonian, and typical initial values with respect to a quasi-invariant measure; such a measure is given in [HK] for smoothing perturbations. Problem 4.11 of [HK] asks for an averaging theorem for unbounded perturbations. For local Hamiltonian perturbations Theorem 21 is such a theorem, for all initial values and with the trivial averaged equation. This does not contradict [HK]: there the authors expect that for general perturbations the averaging fails for some initial values, because of capture in resonance, and Problem 4.12 asks for a proof. For the Hamiltonian equations (4.1) Theorem 20 excludes this for all solutions which stay in a ball of $`H^p`$, $`p\ge3`$, up to the time $`T_0/\varepsilon`$.
   For initial values with $`I_n(u_0)=0`$ for $`n>N`$, with a fixed $`N`$ and a small $`L^2`$ norm, S. Kuksin stated in 2008, from joint work with T. Kappeler, that for local perturbations the actions change by $`o(1)`$ up to the time $`\varepsilon^{-1}`$, and even up to $`\varepsilon^{-a}`$ for some $`a>1`$ (we know this from [H], Section 1.3). G. Huang [H] considers solutions which start at a small distance $`r_0`$ from tori with a fixed finite set of open gaps and which stay bounded in a higher norm. He proves that the changes of the actions up to the time $`T_0/\varepsilon`$ are at most $`C(r_0^2+\varepsilon^{2\delta})`$, for every $`\delta<\frac14`$ (Theorem 2.2); for a fixed $`r_0>0`$ this bound does not tend to $`0`$ as $`\varepsilon\to0`$. For local perturbations whose density is analytic in $`u`$, smooth initial values and small $`r_0`$ he proves the bound in the higher norm (Corollary 7.5). If $`r_0=o(\varepsilon^\delta)`$, uniformly, with a fixed $`\delta\in(0,\frac14)`$, he obtains stability up to a time $`S(\varepsilon)/\varepsilon`$ with $`S(\varepsilon)\to\infty`$ (Corollary 7.6). Under a further assumption, a uniform bound in a still higher norm up to the time in question, he gets times $`\varepsilon^{-1-\alpha}`$ with a small $`\alpha>0`$ if $`r_0\le C\varepsilon^{1/4}`$ (Corollary 6.5; see also Theorem 6.4). T. Kappeler and R. Montalto [KMo] prove for local perturbations that solutions which start in $`H^s`$, with a large $`s`$, at a distance $`\le\varepsilon`$ from a finite-gap torus stay at a distance $`O(\varepsilon)`$ from this torus for times of order $`\varepsilon^{-2}`$, if the frequencies of the torus satisfy certain Diophantine and Melnikov conditions (we know this from the abstract and from [H], Section 1.3). For generic small initial values [H] also names J. Bernier and B. Grébert, *Long time dynamics for generalized Korteweg–de Vries and Benjamin–Ono equations*, Arch. Ration. Mech. Anal. 241 (2021). In Theorem 21 there is no rate, but the number of the open gaps is arbitrary, also infinite, there is no condition on the frequencies, and nothing is small except $`\varepsilon`$.
3. *BO.* D. Bambusi and P. Gérard [BG] prove stability for exponentially long times for solutions which start near $`N`$-gap states, for perturbations whose vector field is analytic on the energy space. The local perturbations of Theorem 21 do not belong to this class, because $`\partial_xf(x,u)`$ contains $`u_x`$ if $`f`$ depends on $`u`$.
4. *What is used from Part 10A.* Theorem 18 is used only for (H2), i.e. for the statement that $`D^2H^*(I)(h,h)\ne0`$ for $`h\ne0`$. This strict concavity was conjectured by E. Korotyaev and S. Kuksin ([KK], Remark 5 in Section 1). They also write that they "are certain that results of this work will help to study perturbations of the KdV equation (1.1), especially, those which are Hamiltonian" (end of Section 1). In the same direction, [HK] says in Section 4.6, just before Problem 4.18, that the convexity "suggests that an Nekhoroshev type stability may hold for perturbed KdV under hamiltonian perturbations (see equation (4.1)), at least for initial data in a neighborhood of the origin, where the strict convexity should hold. But at the moment of writing no exact statement is available." Near $`I=0`$ the strict concavity is contained in [KMMT], Theorem 1.1. The results for BO do not depend on Part 10A.
5. *Finite dimension.* For analytic systems with finitely many degrees of freedom much more is known: the theorem of Nekhoroshev, with exponentially long times. For quasi-convex $`h`$ with $`n`$ degrees of freedom and perturbations which are small in $`C^k`$, $`k\ge3`$, A. Bounemoura ([Bo], Theorem 2.1) proves that the changes of the actions are at most $`c\,\varepsilon^{1/(2n)}`$ up to the time $`c\,\varepsilon^{-(k-2)/(2n)}`$. This time is longer than $`1/\varepsilon`$ only if $`k>2n+2`$. We need only class $`C^1`$, but the constants cannot be controlled. For a fixed quasi-convex $`h`$ with finitely many degrees of freedom (i.e. $`D^2h(I)`$ is definite on the orthogonal complement of $`\nabla h(I)`$) Theorem 19 is uniform for all perturbations in a bounded set of $`C^{1,\alpha}`$, $`\alpha>0`$: $`\varepsilon_0`$ can be chosen independently of the perturbation. This follows from Remarks 2 and 3 in 56.4, because such a set is relatively compact in $`C^1`$. For bounded sets of $`C^1`$ it is false, already for two degrees of freedom (Section 5.2 of the first audit report, see Remark 3 in 55.1). The example in Remark 2 of 55.1 is a version of the classical one $`h=\frac12(I_1^2-I_2^2)`$ of N. Nekhoroshev (1977), where the perturbation depends only on $`\theta_1-\theta_2`$; for this example see [BK], 1.1.7, where also J. Moser (1960) is named.
6. *What is known about the method.* The first half of the proof of Theorem 19 is a known method in finite dimension: the limits of the slow variables are described by invariant measures of the frozen fast flow, see Z. Artstein and A. Vigodner [AV], and, for fast angles on a torus, where resonances give many invariant measures, G. Grammel [Gr]. (We know this from one of the auditors of this part, an AI agent, who read the abstract of [AV] and the introduction and the part on fast angles of [Gr]; we have not read these papers.) We have not found the second half in the literature, i.e. the step from (55.1) and (H2) to $`J'=0`$, nor the infinite-dimensional compact setting. We have looked for a statement like Theorem 19 or Theorem 21 and found none; the search was short and not complete.
7. *Many degrees of freedom.* J. Bourgain and V. Kaloshin [BoK] constructed, for every $`n`$, quasi-convex systems with $`n`$ degrees of freedom and perturbations of the size $`\varepsilon_n\sim e^{-n}`$ for which the actions change by an amount of order one within a time of the order $`1/\varepsilon_n`$. (We know this from the abstract of [BoK] and from Section 1 of [Bo2].) This does not contradict Theorem 19, where the system and the compact set $`ℬ`$ are fixed while $`\varepsilon\to0`$; for quasi-convex systems see Remark 3 in 56.4. It indicates that $`\varepsilon_0`$ in Theorem 19 cannot be chosen independently of the number of the degrees of freedom. Conversely, by Theorem 19 such examples cannot be combined to one system which satisfies (H0) to (H3) on one compact set $`ℬ`$, with times of the order $`1/\varepsilon`$. In (B) of 55.3 the times are longer than $`T_0/\varepsilon`$ for every $`T_0`$.

### 55.5 Idea of the proof of Theorem 19

If the theorem is false, there is a limit curve $`J(\tau)`$ of the actions in the slow time $`\tau=\varepsilon t`$, and $`J`$ is not constant. For almost every $`\tau`$ the values of the solutions near the time $`\tau/\varepsilon`$ define in the limit a probability measure on the torus $`\{I(z)=J(\tau)\}`$. It is invariant under the linear flow with the frequencies $`\omega(J(\tau))`$, and $`J'(\tau)`$ is the mean value of $`g`$. If a direction $`\xi`$ is orthogonal to all integer vectors $`k`$ with $`k\cdot\omega(J(\tau))=0`$, then the measure is also invariant under $`R^\xi_r`$. Since $`\langle\xi,g\rangle`$ is a derivative along $`R^\xi_r`$, we get $`\langle\xi,J'(\tau)\rangle=0`$. Now for almost every $`\tau`$ the direction $`\xi=D\Omega(J(\tau))J'(\tau)`$ is of this kind: if $`k\cdot\omega(J)`$ vanishes on a set of times, then its derivative $`\langle k,D\Omega(J)J'\rangle`$ vanishes at almost all these times. So $`\langle D\Omega(J)J',J'\rangle=0`$, and (H2) gives $`J'=0`$. No small divisors and no normal forms are used, and it does not matter how many resonances there are.

---

## 56. Proof of Theorem 19

### 56.1 Preparations

The numbers $`C`$ depend only on $`ℬ`$, $`\Omega`$, $`(X_n)`$, and $`C_n`$ may also depend on $`n`$. Let $`G=\max_{ℬ}|g|_E`$. The union of the segments between points of $`K`$ is the image of $`K\times K\times[0,1]`$ under a continuous map, so it is a compact subset of $`W`$, and $`D\Omega`$ is bounded on it. Hence there is a number $`L`$ with
```math
|\Omega(I)-\Omega(I')|_{E'}\le L\,|I-I'|_E\qquad(I,I'\in K).\qquad(56.1)
```
Let $`z`$ be a solution of (55.2) in $`ℬ`$ on $`[0,T]`$. Since $`\omega_n`$ is real, $`\frac d{dt}|z_n|^2=2\mathrm{Re}(\bar z_nz_n')=\varepsilon g_n(z)`$. The map $`t\mapsto g(z(t))\in E`$ is continuous. So
```math
I(z(t))-I(z(s))=\varepsilon\int_s^tg(z(t'))\,dt'\ \text{ in }E,\qquad|I(z(t))-I(z(s))|_E\le G\varepsilon|t-s| .\qquad(56.2)
```
For $`z\inℬ`$ and $`r\inℝ`$ let $`S_rz=\big(e^{-ir\omega_n(I(z))}z_n\big)_{n\ge1}`$. This is the flow of (55.2) for $`\varepsilon=0`$. $`S_r`$ is a continuous map from $`ℬ`$ to $`ℬ`$, $`S_rz`$ is continuous in $`(r,z)`$, $`I(S_rz)=I(z)`$ and $`S_rS_{r'}=S_{r+r'}`$.

**Lemma 56.1.** *For every $`n`$ there is $`C_n`$ with $`|z_n(t+r)-(S_rz(t))_n|\le C_n\,\varepsilon\,(r+r^2)`$ for all $`\varepsilon>0`$, all solutions $`z`$ in $`ℬ`$ on $`[0,T]`$ and all $`t,r\ge0`$ with $`t+r\le T`$.*

*Proof.* Let $`y(r)=e^{ir\omega_n(I(z(t)))}z_n(t+r)`$. Then
```math
|y'(r)|\le|\Omega_n(I(z(t+r)))-\Omega_n(I(z(t)))|\,|z_n(t+r)|+\varepsilon|X_n(z(t+r))|\le C_n\,\varepsilon\,(1+r)
```
by (56.1), (56.2) and because $`z_n`$ and $`X_n`$ are bounded on $`ℬ`$. We integrate, with $`y(0)=z_n(t)`$. $`\square`$

### 56.2 The limit curve and the measures

Suppose that the theorem is false for some $`T_0`$, $`\delta`$. Then there are $`\varepsilon_j\to0`$ and solutions $`z^j`$ of (55.2) with $`\varepsilon=\varepsilon_j`$, in $`ℬ`$ on $`[0,t_j]`$, with $`\varepsilon_jt_j\le T_0`$ and $`|I(z^j(t_j))-I(z^j(0))|_E>\delta`$. By (56.2) $`\varepsilon_jt_j\ge\delta/G`$. We may assume that $`\varepsilon_jt_j\to\theta>0`$. Let $`I^j(\tau)=I(z^j(\tau/\varepsilon_j))`$ for $`0\le\tau\le\varepsilon_jt_j`$, and constant for $`\varepsilon_jt_j\le\tau\le T_0`$. These curves have values in the compact set $`K`$ and the Lipschitz constant $`G`$. By the theorem of Arzelà and Ascoli we may assume that $`I^j\to J`$ in $`E`$, uniformly on $`[0,T_0]`$. $`J:[0,T_0]\to K`$ has the Lipschitz constant $`G`$, and $`|J(\theta)-J(0)|_E\ge\delta`$. We choose $`\theta_1\in(0,\theta)`$ with
```math
|J(\theta_1)-J(0)|_E\ge\delta/2 .\qquad(56.3)
```
For every $`r\ge0`$ and all large $`j`$ the point $`z^j(\tau/\varepsilon_j+r)`$ is defined for all $`\tau\in[0,\theta_1]`$.

Let $`\nu^j`$ be the image of the Lebesgue measure on $`[0,\theta_1]`$ under the map $`\tau\mapsto(\tau,z^j(\tau/\varepsilon_j))`$ into the compact metrizable space $`[0,\theta_1]\timesℬ`$. We may assume that $`\nu^j`$ converges weakly to a measure $`\nu`$. The projection of $`\nu`$ to $`[0,\theta_1]`$ is the Lebesgue measure. So there are probability measures $`\mu_\tau`$ on $`ℬ`$ with $`\int\Phi\,d\nu=\int_0^{\theta_1}\int_{ℬ}\Phi(\tau,z)\,d\mu_\tau(z)\,d\tau`$ for all continuous $`\Phi`$, where the inner integral is measurable in $`\tau`$.

**Lemma 56.2.** *For almost every $`\tau\in(0,\theta_1)`$ the following is true.*

* (a) *$`\mu_\tau(Z_\tau)=1`$, where $`Z_\tau=\{z\inℬ:I(z)=J(\tau)\}`$.*
* (b) *$`\mu_\tau`$ is invariant under $`S_r`$ for every $`r\inℝ`$.*
* (c) *$`J`$ is differentiable at $`\tau`$ in the norm of $`E`$, and $`J'(\tau)=\int_{ℬ}g\,d\mu_\tau`$.*
* (d) *If $`J_n(\tau)=0`$, then $`J_n'(\tau)=0`$.*
* (e) *If $`k`$ is an integer vector with only finitely many $`k_n\ne0`$, and $`k\cdot\omega(J(\tau))=0`$, then $`\langle D\Omega(J(\tau))J'(\tau),k\rangle=0`$. Here $`k\cdot\omega=\sum k_n\omega_n`$.*

*Proof.* (a) $`\Phi(\tau,z)=|I(z)-J(\tau)|_E`$ is continuous, and $`\int\Phi\,d\nu^j=\int_0^{\theta_1}|I^j(\tau)-J(\tau)|_E\,d\tau\to0`$. So $`\int\Phi\,d\nu=0`$.

(b) Let $`\varphi\in C(ℬ)`$, $`r\ge0`$, and let $`\chi`$ be continuous with compact support in $`(0,\theta_1)`$. By Lemma 56.1 and the uniform continuity of $`\varphi`$, $`\varphi(z^j(\tau/\varepsilon_j+r))-\varphi(S_rz^j(\tau/\varepsilon_j))\to0`$ uniformly for $`\tau\in[0,\theta_1]`$. A shift of the variable gives for large $`j`$
```math
\int\chi(\tau)\,\varphi\big(z^j(\tfrac\tau{\varepsilon_j}+r)\big)d\tau=\int\chi(\tau-\varepsilon_jr)\,\varphi\big(z^j(\tfrac\tau{\varepsilon_j})\big)d\tau .
```
For $`j\to\infty`$ we get $`\int\chi(\tau)\int\varphi\circ S_r\,d\mu_\tau\,d\tau=\int\chi(\tau)\int\varphi\,d\mu_\tau\,d\tau`$. So for fixed $`\varphi`$ and $`r`$ we have $`\int\varphi\circ S_r\,d\mu_\tau=\int\varphi\,d\mu_\tau`$ for almost every $`\tau`$. For almost every $`\tau`$ this holds for all rational $`r\ge0`$ and all $`\varphi`$ in a countable dense subset of $`C(ℬ)`$, and then by continuity for all $`r\ge0`$ and all $`\varphi`$. For $`r<0`$ apply it to $`-r`$ and $`\varphi\circ S_r`$.

(c) For fixed $`\tau`$ the function $`(s,z)\mapsto1_{[0,\tau]}(s)\,g_n(z)`$ is bounded, and it is continuous outside of the set $`\{\tau\}\timesℬ`$, which has $`\nu`$-measure $`0`$. So (56.2) gives $`J_n(\tau)-J_n(0)=\int_0^\tau\int g_n\,d\mu_s\,ds`$. The function $`s\mapsto\int g\,d\mu_s\in E`$ is bounded by $`G`$, and it is measurable, because its coordinates are measurable and $`E`$ is separable. So $`J(\tau)-J(0)`$ is the Bochner integral of this function over $`[0,\tau]`$, and Lebesgue's differentiation theorem for Bochner integrals gives the claim.

(d) $`J_n\ge0`$, so $`J_n`$ has a minimum at $`\tau`$.

(e) Let $`q(\tau)=k\cdot\omega(J(\tau))=\sum k_n\lambda_n+\langle\Omega(J(\tau)),k\rangle`$. Where $`J`$ is differentiable, the chain rule gives $`q'(\tau)=\langle D\Omega(J(\tau))J'(\tau),k\rangle`$. A zero $`\tau`$ of $`q`$ with $`q'(\tau)\ne0`$ is an isolated point of the set of the zeros of $`q`$. So for every $`k`$ the claim is false for at most countably many $`\tau`$ at which $`J`$ is differentiable, and there are only countably many $`k`$. $`\square`$

### 56.3 End of the proof

We fix $`\tau\in(0,\theta_1)`$ with the properties (a) to (e) and write $`J=J(\tau)`$, $`h=J'(\tau)\in E`$, $`\mu=\mu_\tau`$, $`Z=Z_\tau`$, $`𝖲=\{n:J_n>0\}`$ and $`\xi=D\Omega(J)h\in E'`$. We show
```math
\langle\xi,h\rangle=0 .\qquad(56.4)
```
If $`𝖲`$ is empty, then $`h=0`$ by (d). Let $`𝖲\ne\emptyset`$.

*Step 1: $`\mu`$ is invariant under $`R^\xi_r`$ for every $`r\inℝ`$.* $`Z`$ is compact and invariant under $`S_r`$ and $`R^\xi_r`$. For an integer vector $`k`$ with only finitely many $`k_n\ne0`$ and with $`k_n=0`$ for $`n\notin𝖲`$ let
```math
e_k(z)=\prod_{n\in𝖲}\big(z_n/\sqrt{J_n}\big)^{k_n}\qquad(z\in Z).
```
This is a continuous function of modulus $`1`$ on $`Z`$, because $`|z_n|=\sqrt{J_n}`$ there. We have $`e_k(S_rz)=e^{-irk\cdot\omega(J)}e_k(z)`$ and $`e_k(R^\xi_rz)=e^{-irk\cdot\xi}e_k(z)`$. If $`k\cdot\omega(J)\ne0`$, then by (b) $`\int e_kd\mu=e^{-irk\cdot\omega(J)}\int e_kd\mu`$ for all $`r`$, so $`\int e_kd\mu=0`$, and hence $`\int e_k\circ R^\xi_r\,d\mu=0=\int e_kd\mu`$. If $`k\cdot\omega(J)=0`$, then $`k\cdot\xi=0`$ by (e), and $`e_k\circ R^\xi_r=e_k`$. So in both cases
```math
\int e_k\circ R^\xi_r\,d\mu=\int e_k\,d\mu .
```
The linear combinations of the functions $`e_k`$ are an algebra which contains the constants and is closed under complex conjugation, and they separate the points of $`Z`$, because $`z_n=0`$ on $`Z`$ for $`n\notin𝖲`$. By the theorem of Stone and Weierstrass they are dense in $`C(Z)`$. This proves the claim.

*Step 2: for all* $`z\inℬ`$
```math
F(R^\xi_1z)-F(z)=-\int_0^1\big\langle\xi,g(R^\xi_rz)\big\rangle\,dr .\qquad(56.5)
```
Let $`\xi^N=(\xi_1,\dots,\xi_N,0,0,\dots)`$. By (55.1) the formula is true for $`\xi^N`$; the derivative in (55.1) is continuous in $`r`$. For $`N\to\infty`$ we have $`R^{\xi^N}_rz\to R^\xi_rz`$ in $`ℬ`$ for every $`r`$, $`F`$ and $`g`$ are continuous, and
```math
\big|\langle\xi^N,g(R^{\xi^N}_rz)\rangle-\langle\xi,g(R^\xi_rz)\rangle\big|\le|\xi|_{E'}\,\big|g(R^{\xi^N}_rz)-g(R^\xi_rz)\big|_E+\sum_{n>N}|\xi_n|\,|g_n(R^\xi_rz)|\to0 .
```
The left side is at most $`2G|\xi|_{E'}`$. So (56.5) follows by dominated convergence.

*Step 3.* We integrate (56.5) with respect to $`\mu`$. By Step 1 the integral of the left side is $`0`$, and the integral of the right side is $`-\int\langle\xi,g\rangle\,d\mu=-\langle\xi,\int g\,d\mu\rangle`$, which is $`-\langle\xi,h\rangle`$ by (c). This is (56.4).

By (56.4) $`\langle D\Omega(J)h,h\rangle=0`$. Here $`J\in K`$, $`h\in E`$, and $`h_n=0`$ if $`J_n=0`$, by (d). So $`h=0`$ by (H2). We have shown that $`J'(\tau)=0`$ for almost every $`\tau\in(0,\theta_1)`$. By (c) $`J(\theta_1)=J(0)`$, in contradiction to (56.3). $`\square`$

### 56.4 Remarks

1. *The truncation* is used only in (56.5), which holds for every $`z\inℬ`$. The measure $`\mu`$ is in general not invariant under $`R^{\xi^N}_r`$.
2. *Parameters.* Let $`\lambda_n`$, $`\Omega`$, $`X_n`$, $`F`$ depend on a parameter $`c`$ in a compact metric space $`𝒫`$, such that (H1) to (H3) hold for every $`c`$ (with the same $`W`$), $`\lambda_n(c)`$ is continuous on $`𝒫`$, $`\Omega`$ and $`D\Omega`$ are continuous on $`W\times𝒫`$, $`X_n`$ is continuous on $`ℬ\times𝒫`$, and $`g`$ is continuous from $`ℬ\times𝒫`$ to $`E`$. Then $`\varepsilon_0`$ in Theorem 19 can be chosen independently of $`c`$. In the proof the $`z^j`$ are now solutions for parameters $`c_j`$, and we may assume that $`c_j\to c`$. The constants $`G`$, $`L`$, $`C_n`$ do not depend on the parameter. For $`j\to\infty`$ the functions $`g`$, $`\Omega_n`$ and $`\lambda_n`$ for $`c_j`$ converge to those for $`c`$, uniformly on $`ℬ`$ and on $`K`$. So Lemma 56.2 and 56.3 hold with the functions for $`c`$.
3. *Weaker convexity.* If $`\lambda\in E'`$, then Steps 1 to 3 can be applied to $`\xi=\omega(J)`$, too, and give $`\langle\omega(J),J'\rangle=0`$ almost everywhere. If $`F(R^\eta_rz)=F(z)`$ for all $`r`$, $`z`$ with some $`\eta\in E'`$, then $`\langle\eta,J'\rangle=0`$. So in (H2) it is enough to consider the vectors $`h`$ which also satisfy these equations, i.e. $`\langle\omega(I),h\rangle=0`$ if $`\lambda\in E'`$, and $`\langle\eta,h\rangle=0`$. We do not use this.
4. *Strict convexity in the usual sense.* Let $`\Omega=\nabla H`$ with a function $`H`$ of class $`C^2`$ on $`W`$, and let $`\langle D\Omega(I)h,h\rangle\ge0`$ for all $`I\in K`$ and $`h\in E`$ (or $`\le0`$ for all of them). Then (H2) may be replaced by the condition that $`\Omega`$ is injective on $`K`$. This condition holds if $`H`$ is strictly convex (or strictly concave) on a convex subset of $`W`$ which contains $`K`$: for $`I\ne I'`$ in this subset $`\langle\Omega(I)-\Omega(I'),I-I'\rangle>0`$ (or $`<0`$). *Proof.* (56.4) was proved without (H2). The form $`\langle D\Omega(J)\cdot,\cdot\rangle`$ on $`E`$ is symmetric and semidefinite. So (56.4) and the Cauchy–Schwarz inequality give $`\langle D\Omega(J(\tau))J'(\tau),k\rangle=0`$ for all $`k\in E`$, i.e. $`\frac d{d\tau}\Omega_n(J(\tau))=0`$ for all $`n`$ and almost every $`\tau\in(0,\theta_1)`$. The functions $`\Omega_n\circ J`$ are Lipschitz continuous by (56.1), so they are constant on $`[0,\theta_1]`$. Since $`\Omega`$ is injective on $`K`$, $`J`$ is constant there, in contradiction to (56.3). $`\square`$
5. A second proof of Theorem 19 without measures is in Section 4 of the first audit report (`AUDIT-PART-10B-1.md`).

---

## 57. Proof of Theorems 20 and 21

### 57.1 Facts which are used

We treat both equations at the same time and write them as
```math
u_t=ℒu+\partial_xN(u)+\varepsilon\,\partial_x\nabla F(u),\qquad(57.1)
```
with $`ℒ=-\partial_x^3`$, $`N(u)=3u^2`$ for KdV and $`ℒ=𝖧\partial_x^2`$, $`N(u)=-u^2`$ for BO. For $`r\ge0`$ let $`𝔥^r`$ be the space of the complex sequences $`z=(z_n)_{n\ge1}`$ with $`|z|_r^2=\sum n^{2r}|z_n|^2<\infty`$, as a real Hilbert space. There is a map $`𝒵:u\mapsto(z_n(u))_{n\ge1}`$ with $`I_n(u)=|z_n(u)|^2`$ and the following properties.

* (Z1) For every integer $`m\ge0`$ the map $`𝒵`$ is a real analytic diffeomorphism from $`H^m`$ onto $`𝔥^{m+1/2}`$.
* (Z2) $`𝒵`$ is symplectic: for $`u,a,b\in H^0`$, $`x=d𝒵(u)a`$ and $`y=d𝒵(u)b`$ we have $`\int(\partial_x^{-1}a)\,b\,dx=2\sum_n\,\mathrm{Im}(\bar x_ny_n)`$.
* (Z3) For smooth $`u`$ and $`z=𝒵(u)`$, $`I=I(u)`$, $`d𝒵(u)[ℒu+\partial_xN(u)]=(-i\omega_n(I)z_n)_{n\ge1}`$ with $`\omega_n(I)=\lambda_n+\Omega_n(I)`$, where
```math
\text{KdV: }\lambda_n=(2\pi n)^3,\ \ \Omega(I)=\nabla H^*(I);\qquad\text{BO: }\lambda_n=n^2,\ \ \Omega_n(I)=-2\sum_{l\ge1}\min(n,l)\,I_l .
```

For KdV $`z_n=\frac1{\sqrt2}(v_n+iv_{-n})`$ with the coordinates $`v=\Psi(u)`$ of 35.1; see [HK], Theorem 3.2, and (35.1). $`H^*`$ is the function of Part 10A. For BO $`z_n=\bar\zeta_n`$ with the coordinates $`\zeta_n`$ of 39.1; see [GKT], Theorem 1.1, for (Z1), [GK], Theorem 1 and Proposition 8.1, and [BG], (2.4) to (2.7). (The sign in (Z2) follows for KdV from the formula for $`d\Psi(0)`$, and for BO from (B2) in 39.1: if $`a=\partial_x\nablaℋ(u)`$, then $`\int(\partial_x^{-1}a)b\,dx=dℋ(u)[b]`$ and $`x_n=-i\,\partialℋ/\partial\bar z_n`$. It plays no role in the following, see 55.1.)

For $`w\in H^m`$ and a real sequence $`\eta`$ the sequence $`R^\eta_1𝒵(w)`$ belongs to $`𝔥^{m+1/2}`$, and $`𝒯(u)=\{𝒵^{-1}(R^\eta_1𝒵(u)):\eta\inℝ^{ℕ}\}`$. The map $`(\eta,z)\mapsto R^\eta_1z`$ is continuous from $`(ℝ/2\piℤ)^{ℕ}\times𝔥^r`$ to $`𝔥^r`$ (dominated convergence). So $`𝒯(u)`$ is a compact subset of $`H^m`$ if $`u\in H^m`$.

### 57.2 Proof of Theorem 20

Let $`p\ge3`$ and $`\rho>0`$. Let
```math
ℬ_\rho=\{R^\eta_1𝒵(u):\|u\|_p\le\rho,\ \eta\inℝ^{ℕ}\},\qquad𝒯_\rho=𝒵^{-1}(ℬ_\rho)=\bigcup_{\|u\|_p\le\rho}𝒯(u).
```

**Lemma 57.1.** *$`ℬ_\rho`$ is compact in $`𝔥^{p-1/2}`$ and $`𝒯_\rho`$ is compact in $`H^{p-1}`$. On $`ℬ_\rho`$ the topology of $`𝔥^{p-1/2}`$ is the topology of coordinatewise convergence.*

*Proof.* $`\{\|u\|_p\le\rho\}`$ is compact in $`H^{p-1}`$. By (Z1), with $`m=p-1`$, its image under $`𝒵`$ is compact in $`𝔥^{p-1/2}`$, and $`ℬ_\rho`$ is the image of a compact set under the continuous map $`(\eta,z)\mapsto R^\eta_1z`$. By (Z1) $`𝒯_\rho`$ is compact. A continuous bijection from a compact space to a Hausdorff space is a homeomorphism; this gives the last claim. $`\square`$

We apply Theorem 19 with $`ℬ=ℬ_\rho`$ and $`a_n=n`$. So $`E`$ is the space of the sequences with $`\sum n|h_n|<\infty`$, $`E\subset\ell^2`$, and $`\ell^2`$ and $`\ell^\infty`$ are contained in $`E'`$.

*(H0)* follows from $`𝔥^{p-1/2}\subset𝔥^{1/2}`$. The sequences in $`K`$ are nonnegative.

*(H1).* KdV: by [KMMT], Theorem 1.1, $`\Omega=\nabla H^*`$ is an analytic map from a neighbourhood of $`\ell^2_+`$ in the real space $`\ell^2`$ to $`\ell^2`$. The intersection of this neighbourhood with $`E`$ is an open set $`W`$ in $`E`$ which contains all nonnegative sequences in $`E`$. BO: $`\Omega`$ is linear, and $`|\Omega_n(I)|\le2\sum l|I_l|`$, so $`\Omega`$ is bounded from $`E`$ to $`\ell^\infty\subset E'`$; $`W=E`$.

*(H2).* KdV: $`\langle D\Omega(I)h,h\rangle=D^2H^*(I)(h,h)<0`$ for $`h\in E\subset\ell^2`$, $`h\ne0`$, by Theorem 18. BO:
```math
\langle D\Omega(I)h,h\rangle=-2\sum_{n,l}\min(n,l)\,h_nh_l=-2\sum_{m\ge1}\Big(\sum_{n\ge m}h_n\Big)^2 .
```
(The double series converges absolutely, because $`\min(n,l)\le nl`$.) This is $`0`$ only if all the sums $`\sum_{n\ge m}h_n`$ vanish, i.e. for $`h=0`$.

*(H3).* Let $`F:H^1\toℝ`$ be of class $`C^1`$. For $`z\inℬ_\rho`$ let $`u=𝒵^{-1}(z)`$; $`u\in H^{p-1}`$ depends continuously on $`z`$. We write $`e_n`$ for the $`n`$-th unit sequence. By (Z1) with $`m=p-1`$
```math
W_n(u)=d𝒵(u)^{-1}[e_n],\qquad W_n^*(u)=d𝒵(u)^{-1}[ie_n],\qquad V_n(u)=d𝒵(u)^{-1}[-iz_ne_n]
```
belong to $`H^{p-1}\subset H^1`$ and depend continuously on $`u\in H^{p-1}`$. By (Z2) with $`a=W_n`$ and $`a=W_n^*`$ we get for $`b\in H^0`$ and $`y=d𝒵(u)b`$ that $`\int(\partial_x^{-1}W_n)b\,dx=2\mathrm{Im}\,y_n`$ and $`\int(\partial_x^{-1}W^*_n)b\,dx=-2\mathrm{Re}\,y_n`$. So
```math
dz_n(u)[b]=\int Z_n(u)\,b\,dx,\qquad Z_n(u)=\tfrac12\,\partial_x^{-1}\big(iW_n(u)-W_n^*(u)\big),\qquad(57.2)
```
and $`Z_n(u)`$ belongs to the complex space $`H^p`$ and depends continuously on $`u\in H^{p-1}`$. We put
```math
X_n(z)=\int Z_n(u)\,\partial_x\nabla F(u)\,dx=-\tfrac12\,dF(u)\big[iW_n(u)-W_n^*(u)\big].\qquad(57.3)
```
(The integral is the pairing of $`H^p\subset H^2`$ with $`H^{-2}`$, and $`dF(u)`$ is extended to complex functions as a complex linear map.) $`X_n`$ is continuous on $`ℬ_\rho`$. For $`z_n=\alpha+i\beta`$ we have $`-iz_n=\beta-i\alpha`$, so $`V_n=\beta W_n-\alpha W_n^*=\mathrm{Re}\,\big(\bar z_n(iW_n-W_n^*)\big)`$, and hence
```math
g_n(z)=2\mathrm{Re}(\bar z_nX_n(z))=-dF(u)[V_n(u)] .\qquad(57.4)
```
*Continuity of $`g`$.* Each $`g_n`$ is continuous. Let $`A`$ be a finite set of indices $`n>m_0`$ and $`\sigma_n\in\{-1,0,1\}`$. By (57.4)
```math
\Big|\sum_{n\in A}\sigma_nn\,g_n(z)\Big|=\Big|dF(u)\Big[d𝒵(u)^{-1}\Big(\sum_{n\in A}-i\sigma_nn\,z_ne_n\Big)\Big]\Big|\le C_\rho\,\Big|\sum_{n\in A}n\,z_ne_n\Big|_{3/2}\le C_\rho\Big(\sum_{n>m_0}n^{5}|z_n|^2\Big)^{1/2},
```
where $`C_\rho`$ is a bound for the norm of $`dF(u)`$ on $`H^1`$ times the norm of $`d𝒵(u)^{-1}:𝔥^{3/2}\to H^1`$, for $`u`$ in the compact set $`𝒯_\rho`$. With $`\sigma_n=\mathrm{sign}\,g_n(z)`$ we see that $`\sum_{n>m_0}n|g_n(z)|`$ has the same bound. Since $`5\le2p-1`$ and $`ℬ_\rho`$ is compact in $`𝔥^{p-1/2}`$, it tends to $`0`$ for $`m_0\to\infty`$, uniformly on $`ℬ_\rho`$. Hence $`g:ℬ_\rho\to E`$ is continuous.

*The formula (55.1)*, for the function $`z\mapsto F(𝒵^{-1}(z))`$. If only finitely many $`\xi_n`$ are different from $`0`$, then $`r\mapsto z(r)=R^\xi_rz`$ is a $`C^1`$ curve in $`𝔥^{p-1/2}`$ with $`z'(r)=(-i\xi_nz_n(r))_n`$. So $`u(r)=𝒵^{-1}(z(r))`$ is a $`C^1`$ curve in $`H^{p-1}\subset H^1`$ with $`u'(r)=\sum\xi_nV_n(u(r))`$, and $`\frac d{dr}F(u(r))=\sum\xi_n\,dF(u(r))[V_n(u(r))]=-\langle\xi,g(z(r))\rangle`$ by (57.4).

*Solutions.* Let $`u`$ be a solution of (57.1) in $`H^p`$ on $`[0,T]`$ with $`\|u(t)\|_p\le\rho`$. We show that $`z(t)=𝒵(u(t))`$ is a solution of (55.2) in $`ℬ_\rho`$. Since $`u\in C([0,T],H^{p-1})`$ and $`p-1\ge2`$, the right side of (57.1) belongs to $`C([0,T],H^{-2})`$, so $`u\in C^1([0,T],H^{-2})`$. By (57.2)
```math
z_n(u(t'))-z_n(u(t))=\int_0^1\int Z_n\big(u(t)+\sigma(u(t')-u(t))\big)\,\big(u(t')-u(t)\big)\,dx\,d\sigma .
```
We divide by $`t'-t`$. For $`t'\to t`$ the first factor converges in $`H^2`$ and the second one in $`H^{-2}`$. So $`z_n(t)`$ is of class $`C^1`$ and
```math
z_n'=\int Z_n(u)\,\big(ℒu+\partial_xN(u)\big)\,dx+\varepsilon X_n(z).
```
The first integral is equal to $`-i\omega_n(I(u))z_n(u)`$ for smooth $`u`$, by (Z3). Both expressions are continuous functions of $`u\in H^{p-1}`$, since $`ℒu\in H^{p-4}`$ and $`Z_n(u)\in H^p`$. So they are equal for all $`u\in H^{p-1}`$.

*End of the proof.* Suppose that Theorem 20 is false. Then there are $`\varepsilon_j\to0`$, solutions $`u_j`$ of (57.1) in $`H^p`$ on $`[0,t_j]`$, $`t_j\le T_0/\varepsilon_j`$, with $`\|u_j(t)\|_p\le\rho`$, for which at the time $`t_j`$ one of the two quantities in (55.5) is larger than $`\delta`$. By Theorem 19 $`\sum n|I_n(u_j(t_j))-I_n(u_j(0))|\to0`$. We may assume that $`u_j(0)\to u_*`$ and $`u_j(t_j)\to w`$ in $`H^{p-1}`$. The map $`u\mapsto I(u)`$ is continuous from $`H^{p-1}`$ to the space of the sequences with $`\sum n^{2p-1}|h_n|<\infty`$, by (Z1). So $`I(w)=I(u_*)`$, and the first quantity in (55.5) tends to $`0`$. Moreover there is $`\eta`$ with $`𝒵(w)=R^\eta_1𝒵(u_*)`$. The functions $`w_j=𝒵^{-1}(R^\eta_1𝒵(u_j(0)))\in𝒯(u_j(0))`$ converge to $`w`$ in $`H^{p-1}`$. So $`\|u_j(t_j)-w_j\|_{p-1}\to0`$, and the second quantity tends to $`0`$, too. This is a contradiction. $`\square`$

*Remark (existence).* In Theorem 20 the solution is a hypothesis. For some $`F`$ there is none. Let $`F(u)=\int\varphi u\,dx`$ with $`\varphi\in H^{-1}`$, $`\varphi\notin L^2`$. This is a continuous linear functional on $`H^1`$, so it is analytic, and (55.3) is the equation $`u_t=-u_{xxx}+6uu_x+\varepsilon\,\partial_x\varphi`$. Suppose that $`\varepsilon\ne0`$ and that $`u`$ is a solution in $`H^p`$, $`p\ge3`$, on $`[0,T]`$, $`T>0`$. By Duhamel's formula the function
```math
v(t)=u(t)-e^{-t\partial_x^3}u(0)-\int_0^te^{-(t-s)\partial_x^3}\,6uu_x(s)\,ds
```
has the Fourier coefficients $`\varepsilon\,\hat\varphi_n\,(e^{i(2\pi n)^3t}-1)/(2\pi n)^2`$, $`n\ne0`$. Since $`u`$ is bounded in $`H^p`$ and $`6uu_x=3\partial_x(u^2)`$, $`v`$ is bounded in $`H^{p-1}\subset H^2`$ for $`0\le t\le T`$. So $`\sum_n|\hat\varphi_n|^2|e^{i(2\pi n)^3t}-1|^2\le C`$ for all these $`t`$. We integrate over $`[0,T]`$. The integral of $`|e^{i(2\pi n)^3t}-1|^2`$ is positive for every $`n\ne0`$ and tends to $`2T`$ for $`|n|\to\infty`$, so it has a positive lower bound. Hence $`\sum|\hat\varphi_n|^2<\infty`$, in contradiction to $`\varphi\notin L^2`$.

### 57.3 Estimates for $`f(x,u)`$

In 57.3 to 57.5 all functions are smooth, except the solutions in Lemma 57.4(ii). $`C(\cdot)`$ denotes increasing functions which depend only on $`p`$ and $`f`$, and $`𝒞=C(\|u\|_{p-1})`$; they may change from line to line.

**Lemma 57.2.** *Let $`p\ge3`$, $`f\in C^\infty(𝕋\timesℝ)`$ and $`\varphi(x)=f(x,u(x))`$. Then $`\|\partial_x^j\varphi\|_0\le𝒞`$ for $`0\le j\le p-1`$, $`\|\partial_x^p\varphi\|_0\le𝒞(1+\|u\|_p)`$, and*
```math
\Big|\int\partial_x^pu\;\partial_x^{p+1}\varphi\,dx\Big|\le𝒞\,(1+\|u\|_p^2).\qquad(57.5)
```

*Proof.* The derivatives $`\partial_x^ju`$ with $`j\le p-2`$ are bounded by $`C\|u\|_{p-1}`$. $`\partial_x^j\varphi`$ is a sum of products of a derivative of $`f`$ at $`(x,u)`$, which is bounded by $`𝒞`$, and of derivatives $`\partial_x^{j_i}u`$ with $`j_i\ge1`$ and $`\sum j_i\le j`$. If $`j\le p-1`$, then at most one $`j_i`$ is equal to $`p-1`$ and no one is larger. This gives the first claim. If $`j=p`$, then there is the term $`f_u\,\partial_x^pu`$, and in the other terms again at most one $`j_i`$ is equal to $`p-1`$, because $`2(p-1)>p`$. This gives the second claim. For $`j=p+1`$ we have
```math
\partial_x^{p+1}\varphi=f_u\,\partial_x^{p+1}u+(p+1)(f_u)_x\,\partial_x^pu+\varrho,\qquad(f_u)_x=\frac d{dx}f_u(x,u(x)),
```
where $`\varrho`$ contains only derivatives of $`u`$ of order $`\le p-1`$. Two factors of order $`p-1`$ are possible only for $`p=3`$, in the term $`3f_{uu}u_{xx}^2`$, and $`\|u_{xx}^2\|_0\le\|u_{xx}\|_{L^\infty}\|u_{xx}\|_0\le C\|u\|_3\|u\|_2`$. So $`\|\varrho\|_0\le𝒞(1+\|u\|_p)`$. Since $`\int\partial_x^pu\,f_u\,\partial_x^{p+1}u\,dx=-\frac12\int(f_u)_x(\partial_x^pu)^2dx`$, the integral in (57.5) is
```math
(p+\tfrac12)\int(f_u)_x(\partial_x^pu)^2dx+\int\partial_x^pu\;\varrho\,dx ,
```
and $`|(f_u)_x|=|f_{xu}+f_{uu}u_x|\le𝒞`$, because $`p-1\ge2`$. $`\square`$

### 57.4 The integrals of order $`p`$

**Lemma 57.3.** *Let $`p\ge3`$. There is a functional $`J_p`$ on the smooth functions with mean value $`0`$, which is constant along the smooth solutions of (57.1) with $`\varepsilon=0`$, such that*
```math
\big|J_p(u)-\tfrac12\|u\|_p^2\big|\le𝒞\,(1+\|u\|_p),\qquad(57.6)
```
```math
\big|dJ_p(u)[\partial_xf(x,u)]\big|\le𝒞\,(1+\|u\|_p^2).\qquad(57.7)
```

*Proof for KdV.* By [HK], Remark 3.3, there is an integral of the form $`\int(\frac12(\partial_x^pu)^2+P)dx`$, where $`P`$ is a polynomial in $`u,\partial_xu,\dots,\partial_x^{p-1}u`$. We give $`\partial_x^ju`$ the weight $`j+2`$. If $`u(t,x)`$ is a solution and $`k\ge1`$ an integer, then $`k^2u(k^3t,kx)`$ is a solution of period $`1`$, too. So for every $`k`$ the functional $`\sum_mk^mJ^{(m)}`$ is an integral, where $`J^{(m)}`$ is the part of weight $`m`$. Hence every $`J^{(m)}`$ is an integral. We take $`J_p=J^{(2p+4)}`$. It has the same form, and now all monomials of $`P`$ have the weight $`2p+4<3(p+1)`$. So each of them contains at most two factors $`\partial_x^{p-1}u`$. The other factors are bounded by $`𝒞`$. Hence $`|\int P\,dx|\le𝒞`$, which gives (57.6). With $`\varphi=f(x,u)`$
```math
dJ_p(u)[\partial_x\varphi]=\int\partial_x^pu\,\partial_x^{p+1}\varphi\,dx+\sum_{j=0}^{p-1}\int\frac{\partial P}{\partial(\partial_x^ju)}\,\partial_x^{j+1}\varphi\,dx .
```
The first term is estimated in (57.5). For $`j\le p-2`$ the factor $`\partial P/\partial(\partial_x^ju)`$ contains at most two factors $`\partial_x^{p-1}u`$, so its $`L^1`$ norm is at most $`𝒞`$, and $`|\partial_x^{j+1}\varphi|\le C\|\partial_x^{j+2}\varphi\|_0\le𝒞(1+\|u\|_p)`$. For $`j=p-1`$ it contains at most one factor $`\partial_x^{p-1}u`$, so its $`L^2`$ norm is at most $`𝒞`$, and $`\|\partial_x^p\varphi\|_0\le𝒞(1+\|u\|_p)`$. $`\square`$

*Proof for BO.* Let $`\Pi`$ be the projection onto the Hardy space, i.e. onto the frequencies $`\ge0`$, $`u_+=\Pi u`$, $`D=-i\partial_x`$, $`\langle f|g\rangle=\int f\bar g\,dx`$, $`\|f\|=\langle f|f\rangle^{1/2}`$, and for functions in the Hardy space $`T_bf=\Pi(bf)`$ and $`L_uf=Df-T_uf`$. We put
```math
J_p(u)=\|L_u^p\,u_+\|^2 .
```
*$`J_p`$ is an integral.* $`L_u1=-u_+`$, so $`J_p(u)=\|L_u^{p+1}1\|^2=\langle L_u^{2p+2}1|1\rangle`$. By [GK], (2.1), (2.2) and Remark 2.1, along smooth solutions of the Benjamin–Ono equation $`\frac d{dt}L_u=[B_u,L_u]`$ with $`B_u=iD^2+2iT_{D(\Pi u)}-2iDT_u`$, and $`B_u-iL_u^2=i(T_{|\partial_x|u}-T_u^2)`$, so $`B_u`$ is skew-adjoint. We have $`B_u1=2iDu_+-2iDu_+=0`$. Hence
```math
\tfrac d{dt}\langle L_u^k1|1\rangle=\langle B_uL_u^k1|1\rangle-\langle L_u^kB_u1|1\rangle=-\langle L_u^k1|B_u1\rangle=0 .
```
*Estimates.* We use the norm $`\|\cdot\|_{H^s}`$ of the full Sobolev space of complex functions, and for integers $`0\le s\le m`$, $`m\ge1`$, the inequality $`\|ab\|_{H^s}\le C\|a\|_{H^m}\|b\|_{H^s}`$. Let $`w_0=u_+`$, $`w_{j+1}=L_uw_j`$ and $`w_j=D^ju_++r_j`$. Then $`r_0=0`$ and $`r_{j+1}=Dr_j-\Pi(uw_j)`$. By induction
```math
\|r_j\|_{H^{p-j}}\le𝒞,\qquad\|r_j\|_{H^{p+1-j}}\le𝒞(1+\|u\|_p)\qquad(0\le j\le p).\qquad(57.8)
```
Indeed, for $`0\le j\le p-1`$ we have $`\|uw_j\|_{H^{p-1-j}}\le C\|u\|_{H^{p-1}}\|w_j\|_{H^{p-1-j}}\le𝒞`$ by the first estimate for $`r_j`$; and $`\|uw_j\|_{H^{p-j}}\le C\|u\|_{H^{p-1}}\|w_j\|_{H^{p-j}}\le𝒞(1+\|u\|_p)`$ for $`1\le j\le p-1`$, while for $`j=0`$ we use $`\|uu_+\|_{H^p}\le C(\|u\|_{L^\infty}\|u_+\|_{H^p}+\|u_+\|_{L^\infty}\|u\|_{H^p})\le𝒞(1+\|u\|_p)`$. For $`j=p`$ (57.8) says that $`\|r_p\|\le𝒞`$ and $`\|r_p\|_{H^1}\le𝒞(1+\|u\|_p)`$. Since $`\|D^pu_+\|^2=\frac12\|u\|_p^2`$, we get (57.6).

Let $`\psi=\partial_xf(x,u)`$, $`\psi_+=\Pi\psi`$, and let a dot denote the derivative in the direction $`\psi`$. By Lemma 57.2 $`\|\psi\|_{H^{p-1}}\le𝒞(1+\|u\|_p)`$. We have $`\dot w_j=D^j\psi_++\dot r_j`$, $`\dot r_0=0`$ and $`\dot r_{j+1}=D\dot r_j-\Pi(\psi w_j)-\Pi(u\dot w_j)`$. By induction, with the same inequality,
```math
\|\dot r_j\|_{H^{p-j}}\le𝒞\,\|\psi\|_{H^{p-1}}\le𝒞(1+\|u\|_p)\qquad(0\le j\le p),
```
because $`\|\psi w_j\|_{H^{p-1-j}}\le C\|\psi\|_{H^{p-1}}\|w_j\|_{H^{p-1-j}}`$ and $`\|u\dot w_j\|_{H^{p-1-j}}\le C\|u\|_{H^{p-1}}(\|\psi\|_{H^{p-1}}+\|\dot r_j\|_{H^{p-1-j}})`$. Now
```math
dJ_p(u)[\psi]=2\mathrm{Re}\,\langle\dot w_p|w_p\rangle=2\mathrm{Re}\,\langle D^p\psi_+|D^pu_+\rangle+2\mathrm{Re}\,\langle D^p\psi_+|r_p\rangle+2\mathrm{Re}\,\langle\dot r_p|w_p\rangle .
```
The last term is at most $`2\|\dot r_p\|\,\|w_p\|\le𝒞(1+\|u\|_p)^2`$. The second one is $`2\mathrm{Re}\,\langle D^{p-1}\psi_+|Dr_p\rangle`$, which is at most $`2\|\psi\|_{H^{p-1}}\|r_p\|_{H^1}\le𝒞(1+\|u\|_p)^2`$. Since $`\psi`$ and $`u`$ are real with mean value $`0`$, the first one is $`\int\partial_x^p\psi\,\partial_x^pu\,dx=\int\partial_x^{p+1}\varphi\,\partial_x^pu\,dx`$ with $`\varphi=f(x,u)`$, and it is estimated in (57.5). $`\square`$

### 57.5 Smooth solutions

**Lemma 57.4.** *Let $`0\le\varepsilon\le1`$, and let $`F`$ be the local functional with the function $`f`$.*
(i) *For every smooth $`u_0`$ with mean value $`0`$ there is a unique smooth solution of (57.1) with $`u(0)=u_0`$ on a maximal interval $`[0,T^*)`$. If $`T^*<\infty`$, then $`\|u(t)\|_3`$ is unbounded on $`[0,T^*)`$.*
(ii) *If $`u`$ and $`\tilde u`$ are two solutions in $`H^3`$ on $`[0,T]`$, then $`\|u(t)-\tilde u(t)\|_0\le e^{Ct}\|u(0)-\tilde u(0)\|_0`$, where $`C`$ depends only on $`f`$ and on bounds for $`\|u\|_2`$ and $`\|\tilde u\|_2`$.*

*Proof.* Let $`𝖦(x,s)=N(s)+\varepsilon f(x,s)`$, so (57.1) is $`u_t=ℒu+\partial_x𝖦(x,u)`$. (ii) $`w=u-\tilde u`$ satisfies $`w_t=ℒw+\partial_x(Aw)`$, $`A=\int_0^1𝖦_u(x,\tilde u+\sigma w)d\sigma`$. All terms belong to $`L^2`$ for almost every $`t`$, with bounded norms. $`ℒ`$ is skew-symmetric, so $`\frac d{dt}\|w\|_0^2=2\int w\,\partial_x(Aw)\,dx=\int A_xw^2dx\le C\|w\|_0^2`$.
(i) Let $`𝖯_N`$ be the projection onto the frequencies $`|k|\le N`$, and let $`u^N`$ be the solution of the ordinary differential equation $`u^N_t=ℒu^N+𝖯_N\partial_x𝖦(x,u^N)`$, $`u^N(0)=𝖯_Nu_0`$. Since $`𝖯_N`$ is symmetric, commutes with $`\partial_x`$ and does not change $`u^N`$, we have for every integer $`q\ge3`$
```math
\tfrac d{dt}\|u^N\|_q^2=2\int\partial_x^qu^N\,\partial_x^{q+1}𝖦(x,u^N)\,dx\le C_q(\|u^N\|_{q-1})\,(1+\|u^N\|_q^2),
```
by (57.5) with $`q`$ and $`𝖦`$ in the place of $`p`$ and $`f`$. The function $`C_q(\cdot)`$ depends neither on $`N`$ nor on $`\varepsilon\in[0,1]`$. For $`q=3`$ this shows that there is $`t_1>0`$, which depends only on $`f`$ and $`\|u_0\|_3`$, with $`\|u^N(t)\|_3\le1+\|u_0\|_3`$ for $`0\le t\le t_1`$ and all $`N`$. Then by induction on $`q`$ all norms $`\|u^N\|_q`$ are bounded on $`[0,t_1]`$, uniformly in $`N`$, and by the equation the same holds for the derivatives with respect to $`t`$. So a subsequence converges in $`C^\infty([0,t_1]\times𝕋)`$ to a solution. It is unique by (ii). Since $`t_1`$ depends only on $`f`$ and $`\|u_0\|_3`$, a solution can be continued as long as $`\|u(t)\|_3`$ is bounded. $`\square`$

### 57.6 Proof of Theorem 21 for smooth initial values: the bound in $`H^p`$

Let $`p,f,R,T_0,\delta`$ be as in Theorem 21. The constants are chosen in the order $`R`$, $`M`$, $`R'`$, $`\varepsilon_0`$.

*The number $`M`$.* By Lemma 57.1 the set $`𝒯_R`$, the union of the tori $`𝒯(u_0)`$ with $`\|u_0\|_p\le R`$, is compact in $`H^{p-1}`$. Let
```math
M=1+\max\{\|w\|_{p-1}:w\in𝒯_R\}.
```
In particular $`\|u_0\|_{p-1}\le M-1`$ if $`\|u_0\|_p\le R`$.

*The number $`R'`$.* Let $`0<\varepsilon\le1`$, and let $`u`$ be a smooth solution of (57.1) on $`[0,t_1)`$, $`t_1\le T_0/\varepsilon`$, with $`\|u(0)\|_p\le R`$ and $`\|u(t)\|_{p-1}\le M`$ for $`0\le t<t_1`$. Let $`𝒞_M\ge1`$ be a number such that (57.6) and (57.7) hold with $`𝒞_M`$ in the place of $`𝒞`$ for all smooth $`u`$ with $`\|u\|_{p-1}\le M`$, and $`Y(t)=J_p(u(t))+𝒞_M+𝒞_M^2+1`$. By (57.6) and $`𝒞_M\|u\|_p\le\frac14\|u\|_p^2+𝒞_M^2`$
```math
Y\ge\tfrac14\,(1+\|u\|_p^2),\qquad Y(0)\le Y_0:=\tfrac12R^2+𝒞_M(1+R)+𝒞_M+𝒞_M^2+1 .
```
$`J_p`$ is constant along the solutions for $`\varepsilon=0`$, so $`dJ_p(u)[ℒu+\partial_xN(u)]=0`$ for all smooth $`u`$. By (57.7)
```math
Y'=\varepsilon\,dJ_p(u)[\partial_xf(x,u)]\le\varepsilon\,𝒞_M(1+\|u\|_p^2)\le4\varepsilon\,𝒞_M\,Y .
```
So $`Y(t)\le Y_0e^{4𝒞_MT_0}`$, and
```math
\|u(t)\|_p\le R':=2\,Y_0^{1/2}\,e^{2𝒞_MT_0}\qquad(0\le t< t_1).\qquad(57.9)
```
$`R'`$ depends only on $`p,f,R,T_0`$.

*The number $`\varepsilon_0`$.* Let $`\varepsilon_0\le1`$ be a number for which Theorem 20 holds with $`\rho=R'`$, the given $`T_0`$, and $`\min(\delta,\frac12)`$ in the place of $`\delta`$.

*Conclusion.* Let $`0<\varepsilon\le\varepsilon_0`$, $`u_0`$ smooth, $`\|u_0\|_p\le R`$, and let $`u`$ be the smooth solution on the maximal interval $`[0,T^*)`$. Let $`t_1`$ be the supremum of the numbers $`t<T^*`$, $`t\le T_0/\varepsilon`$, for which $`\|u(s)\|_{p-1}\le M`$ for all $`s\in[0,t]`$. Then $`t_1>0`$. By (57.9) $`\|u(t)\|_p\le R'`$ for $`0\le t<t_1`$. So Theorem 20 can be applied on $`[0,T]`$ for every $`T<t_1`$. It gives (55.5) and, since $`𝒯(u_0)\subset𝒯_R`$,
```math
\|u(t)\|_{p-1}\le(M-1)+\tfrac12=M-\tfrac12\qquad(0\le t< t_1).
```
If $`t_1=T^*`$, then $`T^*<\infty`$ and $`\|u\|_3\le\|u\|_p\le R'`$ on $`[0,T^*)`$, in contradiction to Lemma 57.4. So $`t_1<T^*`$. If $`t_1<T_0/\varepsilon`$, then $`\|u(t_1)\|_{p-1}\le M-\frac12`$, and by continuity $`\|u\|_{p-1}\le M`$ on a longer interval, in contradiction to the choice of $`t_1`$. So $`t_1=T_0/\varepsilon<T^*`$, and by continuity $`\|u(t)\|_p\le R'`$ and (55.5), with $`\min(\delta,\frac12)`$, hold for $`0\le t\le T_0/\varepsilon`$. $`\square`$

### 57.7 Initial values in $`H^p`$, Corollary 21.1, mean value

*Initial values in $`H^p`$.* Let $`\|u_0\|_p\le R`$ and $`0<\varepsilon\le\varepsilon_0`$. Let $`u^k`$ be the smooth solutions with $`u^k(0)=𝖯_ku_0`$; $`\|𝖯_ku_0\|_p\le R`$. On $`[0,T_0/\varepsilon]`$ we have $`\|u^k(t)\|_p\le R'`$, and by Lemma 57.4(ii) and the interpolation inequality $`\|w\|_{p-1}\le\|w\|_0^{1/p}\|w\|_p^{1-1/p}`$ the sequence $`u^k`$ is a Cauchy sequence in $`C([0,T_0/\varepsilon],H^{p-1})`$. The limit $`u`$ is a solution in $`H^p`$ with $`u(0)=u_0`$ and $`\|u(t)\|_p\le R'`$. By Lemma 57.4(ii) it is the only one. For (55.5) let $`t`$ be fixed. $`I(u^k(t))\to I(u(t))`$ and $`I(u^k(0))\to I(u_0)`$ in the norm $`\sum n^{2p-1}|\cdot|`$, by (Z1). There are $`\eta_k`$ such that the distance of $`u^k(t)`$ and $`𝒵^{-1}(R^{\eta_k}_1𝒵(u^k(0)))`$ in $`H^{p-1}`$ is at most $`\delta`$. For a subsequence $`\eta_k`$ converges modulo $`2\pi`$ in every coordinate to some $`\eta`$, and the distance of $`u(t)`$ and $`𝒵^{-1}(R^\eta_1𝒵(u_0))`$ is at most $`\delta`$. This completes the proof of Theorem 21. $`\square`$

*Corollary 21.1.* The first claim follows from Theorem 21 as Corollary 19.1 from Theorem 19. For the second one we note that $`𝒥_l`$, $`l\le p-1`$, is continuous on $`H^{p-1}`$ and constant on every torus $`𝒯(u_0)`$, because it is a function of the actions ([HK], Remark 3.3). Since $`𝒯_R`$ is compact, for every $`\delta'>0`$ there is $`\delta>0`$ such that $`|𝒥_l(u)-𝒥_l(w)|\le\delta'`$ if $`w\in𝒯_R`$ and $`\|u-w\|_{p-1}\le\delta`$. For the eigenvalues we use two facts. All $`w\in𝒯(u_0)`$ have the same eigenvalues on the functions of period $`2`$ ([KMMT], Corollary 5.7), with the same multiplicities, because the $`n`$-th gap is closed if and only if $`I_n=0`$ ([HK], Section 3.2). The $`n`$-th eigenvalues of $`-\partial_x^2+u`$ and $`-\partial_x^2+w`$ differ at most by $`\|u-w\|_{L^\infty}\le C\|u-w\|_{p-1}`$. $`\square`$

*Mean value.* The mean value $`c`$ of a solution of the equations in Theorem 21 is constant. For $`u=c+w`$ we get
```math
w_t=ℒw+\partial_xN(w)+6c\,w_x+\varepsilon\,\partial_xf(x,c+w)\ \text{(KdV)},\qquad w_t=ℒw+\partial_xN(w)-2c\,w_x+\varepsilon\,\partial_xf(x,c+w)\ \text{(BO)}.
```
The term with $`w_x`$ is $`\partial_x\nabla`$ of $`3c\|w\|_0^2=12\pi c\sum nI_n(w)`$, and of $`-c\|w\|_0^2=-2c\sum nI_n(w)`$, respectively. So it changes only the numbers $`\lambda_n`$, by $`12\pi cn`$ and by $`-2cn`$. The functionals $`J_p`$ are invariant under translations, so they are still integrals for $`\varepsilon=0`$. In Lemmas 57.2 to 57.4 the constants for the functions $`f(x,c+s)`$ are uniform for $`|c|\le R`$. In the proof of Lemma 57.4 the function $`𝖦`$ gets the additional term $`6cs`$ (KdV) or $`-2cs`$ (BO), which does not contribute to the estimates. Theorem 19 is uniform in $`c`$ by 56.4, remark 2: $`\Omega`$ does not depend on $`c`$, the numbers $`\lambda_n`$, the functional $`F`$, the functions $`X_n`$ and $`g_n`$ depend continuously on $`c`$ and $`z`$, because $`f(x,c+w)`$ and its derivatives do, and the estimate of the sums over $`n>m_0`$ in 57.2 is uniform for $`|c|\le R`$. *So Theorem 21 and Corollary 21.1 hold for all $`u_0=c+w_0`$ with $`|c|\le R`$, $`\|w_0\|_p\le R`$, with constants which do not depend on $`c`$, if in (55.5) and in $`𝒥_l`$ the function $`u`$ is replaced by $`u-c`$.* (The eigenvalues for $`u`$ are those for $`u-c`$, shifted by $`c`$.)

---

## 58. What remains open, claims, delicate steps

### 58.1 What remains open

1. *Rates.* We have no estimate for $`o(1)`$ and for $`T(\varepsilon)`$. For local perturbations it is open whether the actions stay almost constant, uniformly for data in a ball of $`H^p`$, for times $`\varepsilon^{-1-b}`$ or longer, and whether there is a diffusion as in Problem 7.6 of [K]. For general perturbations (Theorem 20) there is no lower bound for $`T(\varepsilon)`$ which holds for all $`F`$ of class $`C^1`$ on $`H^1`$ (Remark 3 in 55.1). For analytic $`F`$ we do not have one either; for KdV and the functional $`F`$ of Theorem 16, which is analytic, $`T(\varepsilon)`$ is at most a power of $`\log\frac1\varepsilon`$ for small $`\varepsilon`$ (55.3).
2. *The norm.* The data are bounded in $`H^p`$ and the changes are small in $`H^{p-1}`$. By the sources (Z1) is true for all real $`m\ge0`$. With this, the proof in 57.2 shows that the changes are small in $`H^{p'}`$ for every real $`p'<p`$. We do not say that they are small in $`H^p`$.
3. $`p\ge3`$ is used in (57.7), where $`u_x`$ must be bounded by $`\|u\|_{p-1}`$, and for the continuity of $`g`$ for general $`F`$.
4. *Other equations* are not treated here. For the defocusing cubic NLS equation see Part 10C (`NOTE-PART-10C.md`).

### 58.2 Claims

*Claims.* Theorems 19, 20 and 21, Corollaries 19.1 and 21.1, and the Lemmas. No computer-assisted step.

*Tests (not needed for the proofs; the programs are in the folder `checks/part-10B-author`).* It was checked with exact arithmetic, for random trigonometric polynomials, that the functionals $`J_p`$, $`p=3,4,5`$, are constant along the Benjamin–Ono equation, and numerically that the quotient of the two sides of (57.7) stays bounded for functions with high frequencies. The equation (55.4) with $`f(x,u)=\cos x\,(1+\frac u2)+\frac12\sin(2x+1)\,u^2+\frac3{10}\sin u`$ was simulated for 16 initial values with the exact resonance $`\omega_1=0`$, up to the time $`2/\varepsilon`$. The largest value of $`\sum_{n\le12}n|I_n(u(t))-I_n(u(0))|`$ decreased from about $`0.48`$ for $`\varepsilon=0.08`$ to about $`0.14`$ for $`\varepsilon=0.01`$, for this sample roughly like $`\sqrt\varepsilon`$. (One of the auditors made a similar test with an own program and other data, see Section 9 of `AUDIT-PART-10B-1.md`.)

*Used from others.* The Birkhoff coordinates of the KdV equation (T. Kappeler and coauthors; quoted from [HK]) and of the Benjamin–Ono equation ([GK], [GKT]) with the properties (Z1) to (Z3); the analyticity of $`H^*`$ ([KMMT]); the form of the integrals of the KdV hierarchy ([HK], Remark 3.3); the Lax pair of the Benjamin–Ono equation in [GK]. Measures of the kind which are used in 56.2 (Young measures) are a standard tool.

### 58.3 Delicate steps

1. *Lemma 56.2(c).* The convergence $`I^j\to J`$ has no rate, so difference quotients over intervals of a fixed length in $`t`$ say nothing about $`J'`$. The formula for $`J'`$ comes from the integrated equation (56.2).
2. *Lemma 56.2(e)* is the step in which the resonances are treated. No resonance is excluded; for each $`k`$ only the times are excluded at which $`k\cdot\omega(J(\tau))`$ passes through $`0`$ with a derivative different from $`0`$.
3. *Closed gaps.* (H2) is needed only for $`h`$ with $`h_n=0`$ where $`J_n=0`$, by Lemma 56.2(d). The functions $`e_k`$ in 56.3 use only the coordinates with $`J_n>0`$. There may be infinitely many of them.
4. *The set $`ℬ_\rho`$.* The ball $`\{\|u\|_p\le\rho\}`$ is not invariant under the rotations of the Birkhoff coordinates. Therefore we use the union of the tori which meet the ball. It is compact in $`H^{p-1}`$, but we do not claim here that it is bounded in $`H^p`$.
5. *The order of the constants in 57.6* is $`R`$, $`M`$, $`R'`$, $`\varepsilon_0`$. $`M`$ does not depend on $`T_0`$.
6. *General $`F`$ in Theorem 20.* $`\nabla F(u)`$ is only in $`H^{-1}`$. The perturbation enters only through $`dF(u)[V_n(u)]`$, i.e. through the derivatives of $`F`$ along the rotations.

### References

* Part 10A (`NOTE-PART-10A.md`): Theorem 18 of this series. Parts 6 to 9 (`NOTE-PART-6.md` to `NOTE-PART-9.md`): Theorems 12 to 17.
* [AV] Z. Artstein, A. Vigodner, *Singularly perturbed ordinary differential equations with dynamic limits*, Proc. Roy. Soc. Edinburgh Sect. A 126 (1996), no. 3, 541–569, https://doi.org/10.1017/S0308210500022903. Not read, see 55.4, comment 6.
* [BG] D. Bambusi, P. Gérard, *A Nekhoroshev theorem for some perturbations of the Benjamin–Ono equation with initial data close to finite gap tori*, Math. Z. 307 (2024), no. 3, https://doi.org/10.1007/s00209-024-03539-z, arXiv:2312.02833v1. Read: abstract, Sections 1 and 2.
* [BK] A. Bounemoura, V. Kaloshin, *Generic fast diffusion for a class of non-convex Hamiltonians with two degrees of freedom*, arXiv:1304.3050v3. Read: 1.1.7.
* [Bo] A. Bounemoura, *Nekhoroshev estimates for finitely differentiable quasi-convex Hamiltonians*, J. Differential Equations 249 (2010), no. 11, 2905–2920, https://doi.org/10.1016/j.jde.2010.06.004, arXiv:1002.1804v2. Read: Section 1 and Theorem 2.1 of the arXiv version.
* [Bo2] A. Bounemoura, *An example of instability in high-dimensional Hamiltonian systems*, Int. Math. Res. Not. IMRN 2012, no. 3, 685–716, https://doi.org/10.1093/imrn/rnr043, arXiv:1006.2296v2. Read: Section 1 of the arXiv version.
* [BoK] J. Bourgain, V. Kaloshin, *On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), no. 1, 1–61, https://doi.org/10.1016/j.jfa.2004.09.006. Read: the abstract.
* [GK] P. Gérard, T. Kappeler, *On the integrability of the Benjamin–Ono equation on the torus*, Comm. Pure Appl. Math. 74 (2021), no. 8, 1685–1747, https://doi.org/10.1002/cpa.21896, arXiv:1905.01849v2. Read: Section 1, Section 2 up to Remark 2.1, Section 3 up to (3.13), Section 8, Appendix A.
* [GKT] P. Gérard, T. Kappeler, P. Topalov, *On the analyticity of the nonlinear Fourier transform of the Benjamin–Ono equation on* $`𝕋`$, arXiv:2109.08988v1. Read: Section 1.
* [Gr] G. Grammel, *On the relevance of resonances*, Nonlinearity 18 (2005), no. 3, 1121–1140, https://doi.org/10.1088/0951-7715/18/3/011. Not read, see 55.4, comment 6.
* [H] G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026). Read: Sections 1.2 to 1.5, 2.1 to 2.3, 6, 7.4 to 7.6 and Appendix A.
* [HK] G. Huang, S. Kuksin, *The KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2 (Nonlinearity 27 (2014), R61–R88). Read: Sections 1, 3, 4.1, 4.4 to 4.6.
* [K] S. B. Kuksin, *Fifteen years of KAM for PDE*, preprint, ETH Zürich 2002, https://doi.org/10.3929/ethz-a-004447062. Read: Example 4.2 and Problems 7.5, 7.6, in excerpts.
* [KK] E. Korotyaev, S. Kuksin, *KdV Hamiltonian as a function of actions*, J. Dyn. Control Syst. 22 (2016), 661–682, https://doi.org/10.1007/s10883-015-9289-0, arXiv:1110.4475v1. Read: Section 1 of the arXiv version.
* [KMMT] T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, *On the convexity of the KdV Hamiltonian*, Comm. Math. Phys. 346 (2016), 191–236, https://doi.org/10.1007/s00220-015-2563-x, arXiv:1502.05857v1. Read: Sections 1, 2, 4 and Corollary 5.7 of the arXiv version.
* [KMo] T. Kappeler, R. Montalto, *On the stability of periodic multi-solitons of the KdV equation*, Comm. Math. Phys. 385 (2021), 1871–1956, https://doi.org/10.1007/s00220-021-04089-9, arXiv:2009.02721v2. Read: the abstract.
