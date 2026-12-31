# Part 5. The cubic Schrödinger equation on almost every flat torus: the resonances of order six cancel, and all small solutions are stable beyond the time $`\varepsilon^{-6}`$

*Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents, called the first and the second agent below, read earlier versions of it for the author, independently of each other, and checked all statements which are proved here, with their proofs. They found no gap in the last version. Several steps of the text are due to them (see 32.3); for the steps of one agent the check by the other one is the independent one. (Results which are quoted from Parts 1 to 4 and from the literature were in general used as given, and the completeness of the search in the literature was not checked.) After that three further AI agents, who had no part in writing the text, audited it, each of them one part. The first auditor examined the introduction, the statements in 26.1 and 26.2, and Sections 27 to 29 (`AUDIT-PART-5-A.md`). This auditor found no gap and no error in a proof; a statement on the dependence of the constants was missing in Lemma 28.1, and one sentence in 26.2 said more than is proved. The second auditor examined Sections 30.1 to 30.6, 30.8, 32.1, 32.2 and 32.4 (`AUDIT-PART-5-B.md`). This auditor took Sections 27 to 29 as given and found no gap and no false statement in this part; the findings concern the order of the constants in one place, the short text for the public page of the problem, and the wording. The third auditor examined Lemma 27.1, Sections 30.7 and 31, and the credits in 32.3 (`AUDIT-PART-5-C.md`). This auditor found no mathematical error and no gap; two corrections concern a source which was quoted for the case $`d=1`$, and sentences in 26.2, 27 and 32.3 which denied every connection of the cancellation with integrability. After the audits the findings were carried out. They concern the dependence of constants, credits and wording; at a few places of the proofs an explanation was added, and no step of a proof was changed. The author also restricted two sentences on novelty to nonlinear Schrödinger equations and added credits for modified energies (32.3). There is no independent second proof of the text as a whole, and no blind reconstruction was made. But the reports contain second derivations of several steps: the first and the third one of Lemma 27.1 (without angles, found independently of each other); the first one of Lemma 29.2 and of the critical case of Lemma 29.3; the second one of the estimate (30.3) and of Step 2 in 30.4; the third one of Lemma 31.1 and of the estimate (15.28) in 30.7. Line numbers in the audit reports refer to the audited version (136592 bytes, sha256 `e70b9aa8fdb8f4e7a732e5bb4b84ea3bc4c40e0343a0472c608affafbf60c7dc`), which was one file. Lemma 27.1, Proposition 27.2 and Theorem 11 are also proved in the paper `papers/p136-cubic-nls-flat-tori-all-small-data.pdf` (Lemmas 3.4 and 3.5, and Theorem 1 with $`\nu=3`$ there). The text is not refereed, and no human has checked it.*

(Continuation of Parts 1 to 4; it can be read with Part 4 beside it. Part 1 is `NOTE.md` with the list of corrections `CORRECTIONS.md`, Part 2 is `NOTE-PART-2.md`, Part 3 is `NOTE-PART-3.md`. "Part 4" means the text `NOTE-PART-4.md` with `NOTE-PART-4-2.md` and `NOTE-PART-4-3.md`, *The cubic Schrödinger equation on generic flat tori of dimension $`d\ge2`$: stability of all small solutions beyond the time $`\varepsilon^{-4}`$; and, on the circle, data $`\varepsilon v_0`$ with one fixed profile*. The sections have the numbers 26 to 32, the formulas the numbers (26.x) to (31.x). The main point, Lemma 27.1, can be read without the other parts.)

**One text in three files.** GitHub does not show more than a certain number of formulas in one page. Therefore this text is divided. The three files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| 26. Results | this file |
| 27. The resonances of order six cancel | this file |
| 28. Normal form for the low modes and resonances of order eight | [`NOTE-PART-5-2.md`](NOTE-PART-5-2.md) |
| 29. The norm of $`H^s`$ | [`NOTE-PART-5-2.md`](NOTE-PART-5-2.md) |
| 30. Proof of Theorem 11 (30.1 to 30.6) | [`NOTE-PART-5-2.md`](NOTE-PART-5-2.md) |
| 30.7 and 30.8: the power 6 is sharp in the class (26.1); the better power of the logarithm in Theorems 8(b) and 8′(b) | [`NOTE-PART-5-3.md`](NOTE-PART-5-3.md) |
| 31. Proofs of Propositions 26.1, 26.2 and of Corollary 26.3 | [`NOTE-PART-5-3.md`](NOTE-PART-5-3.md) |
| 32. What this settles, what remains open, and credits | this file |

**What is used from Part 4.**

| Part 4 | where it is used here |
|---|---|
| 19.1: the setting, (19.1), (19.2), the class $`𝒫(C_0)`$, the condition (DC) and its examples | everywhere |
| 19.2: the meaning of "the solution exists", and the dependence of the constants | 26.2 |
| 19.3: the conditions (A1), (A2) | Propositions 26.1 and 26.2, Corollary 26.3, Lemmas 31.1 and 31.2, and 30.8(ii) |
| 20.1: conventions, (20.1), (20.2), and the paragraph *Quartic monomials* with (20.3) | Sections 27 to 29, 30.6 |
| Lemma 20.2 (clusters; its proof uses Lemma 20.1) | the number $`\rho`$ in 28.1; Lemma 29.1 |
| 20.2: the weights with (20.4); Lemma 20.3 with (20.5); $`E_4`$ with the first formula in (20.7) | Section 29; (20.4) also in 30.3 to 30.5 |
| the proof of Lemma 20.4, in particular (20.9) | the proof of Lemma 29.4 |
| 20.3: the spaces with (20.11); Lemma 20.5 with its proof, (20.12), (20.14); the derivation of (20.15) and (20.16) | Lemma 28.1, 28.3; (20.14) also in Section 27 and in 30.6 |
| 20.6: the first paragraph (smooth data) and the last paragraph of the proof of (b) (approximation) | 30.2, 30.4, and the remark after Lemma 29.4 |
| the proof of Proposition 19.3 | only 30.7 |
| Proposition 19.1 | only quoted, in the introduction and in 32.2 |
| Proposition 19.3, the numbers $`N`$ and $`𝐁`$ in 20.3, (20.10), (20.13), (20.15), (20.16), Lemmas 20.4, 20.6, 20.9, the general step and the proof of (b) in 20.6, and 20.8 | only 30.8 |

Theorems 8 and 8′ themselves are not used in the proof of Theorem 11; their part (b) is improved in 30.8. Lemmas 20.6 and 20.7, Proposition 20.8, (20.17) to (20.21) and the general step in 20.6 concern the resonances of order six; their analogues for the order eight are proved here, by the same arguments. From Part 2 we use Lemma 8.2 with its proof and (8.5) (both in 30.1), and from Part 1 the construction in Lemma 2.1 (in 30.5). Only the example in 30.7 and the last sentence of 30.8 use more: the construction in Part 3 (the weights of Section 14 with (14.1), Corollary 7.1 with its proof, and 15.2 to 15.11, where (10.8) and Lemma 10.2 of Part 2 are used), and from Part 1 (1.1), (1.2), the proof of Lemma 1.1 and the estimate of the coefficients in 4.1.

**What is added.** Let $`𝕋^d`$ be a flat torus, i.e. $`-\Delta`$ has the eigenvalues $`\omega_n=\langle𝖦n,n\rangle`$, $`n\inℤ^d`$, with a positive definite matrix $`𝖦`$. For almost every $`𝖦`$ the resonances of order four of the cubic equation
```math
iu_t=-\Delta u+\lambda|u|^2u,\qquad\lambda\ne0,
```
are trivial. There are many non-trivial resonances of order six. We show that their coefficients in the normal form are zero, in every dimension $`d`$. The reason is an elementary identity for two triples of vectors with the same sum and the same second moments (Lemma 27.1), which can be checked by hand. For $`d=1`$ this is known, and it belongs to the integrability of the cubic equation (see [BFG], [JM], [SY] in 32.3); for $`d\ge2`$ we did not find it in the literature, but it can be reduced to the case $`d=1`$ (Remark 2 in Section 27). For $`d\ge2`$ the cancellation stops at the order eight (Proposition 26.1). We use this to show two things for the cubic equation with $`d\ge2`$. On tori without orthogonal frequencies (condition (A1)) a formal integral of motion with the main part $`\sum f(n)|u_n|^2`$ exists only if $`f`$ is a polynomial of degree at most two (Proposition 26.2). And on every flat torus the equation has no Birkhoff coordinates near $`0`$ which are tangent to the identity (Corollary 26.3).

As a consequence, the results of Part 4 on the stability of **all** small solutions hold with $`\varepsilon^{-6}`$ instead of $`\varepsilon^{-4}`$ (Theorem 11): on almost every flat torus of dimension $`d`$, for the cubic equation and for all perturbations of it in the class $`𝒫`$ which have no quintic term in the equation,

* small data in a Gevrey class or analytic in a strip lead to solutions with almost constant actions up to the time $`\varepsilon^{-6}\exp\big(c(\log\frac1\varepsilon)^{\beta/(2d)}\big)`$ ($`\beta=1`$ for analytic data);
* for all small data in $`H^s`$, $`s\ge s_0`$, the norm in $`H^s`$ remains $`\le C\varepsilon`$ up to the time $`c\,\varepsilon^{-6}(\log\frac1\varepsilon)^{s/(4d)}`$;
* for rapidly decaying data the time is $`\varepsilon^{-6-\delta}`$.

("Small solutions" and "small data" always mean: data of size $`\varepsilon`$ in the norm of the class, $`\varepsilon\le\varepsilon_0`$; the statements are uniform on the class.) The theorem includes local equations $`iu_t=-\Delta u+\lambda|u|^2u+\varphi(|u|^2)u`$ with $`\varphi(z)=O(z^3)`$, also for $`d=1`$. So for these equations a power larger than $`4`$ is possible for all small data in a Sobolev space.

"Almost every flat torus" means here: the condition (DC) of Part 4 holds. It excludes all tori with two orthogonal frequencies $`p,q\inℤ^d\setminus\{0\}`$, $`\langle𝖦p,q\rangle=0`$, for instance the square torus and all other rectangular tori with $`d\ge2`$. For these tori the time $`\varepsilon^{-2}`$ is optimal for the stability of the actions (Proposition 19.1).

There are three complements. *First,* for data in $`H^s`$ the power $`6`$ is sharp in the class of perturbations of the theorem, as far as the stability of the actions is concerned: there is a function $`F`$ without terms of degree six, which is not local, such that an action can change by $`c\,\varepsilon^2`$ within a time which is $`\varepsilon^{-6}`$ up to a power of $`\log\frac1\varepsilon`$ for Sobolev data, and $`\varepsilon^{-6-Ca}`$ for data in a strip of small width $`a`$ (Proposition 30.4). For the cubic equation itself with $`d\ge2`$ on tori with (DC) we do not know an upper bound for the time. *Second,* the theorem remains true if $`F`$ has terms of degree six whose resonant part depends only on the actions (Proposition 30.3). *Third,* the better power $`\frac s{4d}`$ of the logarithm is possible in Theorem 8(b) of Part 4, too (Proposition 30.5).

**What is trivial for $`d=1`$.** On the circle the cubic equation is integrable, and near $`0`$ it has Birkhoff coordinates: there is an analytic symplectic change of variables, tangent to the identity, after which its Hamiltonian is a function of the actions alone (Grébert and Kappeler in the defocusing case, Kappeler, Lohrmann, Topalov and Zung in the focusing case; see 32.3). This has the following consequences for $`d=1`$, in the spaces in which these coordinates are available.

* *$`F=0`$:* Theorem 11 contains nothing new. A much stronger statement is known: the actions $`|u_n|^2`$ change only by $`O(\varepsilon^3)`$ for all times.
* *The cancellation* of the resonances of order six is a part of the integrability, and it is known. For $`d=1`$ Lemma 27.1 has a proof of two lines (Remark 1 in Section 27).
* *$`F\ne0`$ without terms of degree six:* in the Birkhoff coordinates the actions move with the speed $`O(\varepsilon^8)`$. So the time $`c\,\varepsilon^{-6}`$ is elementary, and for $`d=1`$ only the gain beyond $`\varepsilon^{-6}`$ is new. (For data in a strip of width $`a>\log(12\sqrt5)`$ and for the data in Theorem 11(c) also this gain is contained in Part 1, with the weight $`\langle n\rangle^2`$: Corollaries 1.1 and 1.2 give the time $`\varepsilon^{-M}`$ with some $`M>6`$, for all $`F\in𝒫(C_0)`$.)

For $`d\ge2`$ there are no such coordinates, on any flat torus (Corollary 26.3; compare the result of Zakharov and Schulman for the equation in $`ℝ^d`$, see 32.3). For nonlinear Schrödinger equations with $`d\ge2`$, i.e. for the equations of Theorem 11, also the time $`c\,\varepsilon^{-6}`$ for all small data is new, to our knowledge. (For other equations there are earlier theorems of this kind, see 32.3.)

## 26. Results

### 26.1 The setting

We keep the setting of Section 19.1. So $`d\ge1`$, $`𝖦=(g_{ij})`$ is a real symmetric positive definite matrix, $`\omega_n=\langle𝖦n,n\rangle`$ for $`n\inℤ^d`$, and the equations are $`i\dot u_n=\partial H/\partial\bar u_n`$ with
```math
H=\Lambda+\frac\lambda2\sum_{n_1+n_2=m_1+m_2}u_{n_1}u_{n_2}\bar u_{m_1}\bar u_{m_2}+F,\qquad\Lambda=\sum_n\omega_n|u_n|^2,\qquad\lambda\inℝ\setminus\{0\}.
```
We assume the condition on the torus
```math
|\mathrm{tr}(𝖦S)|\ \ge\ \gamma\,|S|^{-\tau}\qquad\text{for all symmetric integer matrices }S\ne0,\qquad(DC)
```
with some $`\gamma>0`$, $`\tau\ge1`$. It is true for almost every $`𝖦`$, i.e. for almost every flat torus of dimension $`d`$, and for the explicit examples in 19.1; for $`d=1`$, $`𝖦=1`$ it is trivial. In this part **the perturbation has no terms of degree six**:
```math
F=\sum_{j\ge4}F_{2j}\in𝒫(C_0).\qquad(26.1)
```
The main example is $`F=0`$, i.e. the cubic equation $`iu_t=-\Delta u+\lambda|u|^2u`$ itself. Other examples are the local equations
```math
iu_t=-\Delta u+\lambda|u|^2u+\varphi(|u|^2)u,\qquad\varphi\text{ real analytic near }0,\quad\varphi(z)=O(z^3).
```

### 26.2 The theorem

**Theorem 11.** *Let $`d\ge1`$, let $`𝖦`$ satisfy (DC), $`\lambda\ne0`$, and let $`F\in𝒫(C_0)`$ have no terms of degree six, for instance $`F=0`$.*

*(a) (Gevrey and analytic data) Let $`a,K_0>0`$ and $`0<\beta\le d`$. There is $`c>0`$, and for every $`s\ge0`$ there are $`C_s,c_s,\varepsilon_s>0`$ such that for all $`0<\varepsilon\le\varepsilon_s`$ and **all** data with*
```math
|u_n(0)|\le K_0\,\varepsilon\,e^{-a|n|^\beta}\qquad(n\inℤ^d)\qquad(26.2)
```
*the solution exists for*
```math
|t|\ \le\ \varepsilon^{-6}\exp\Big(c\,\big(\log\tfrac1\varepsilon\big)^{\beta/(2d)}\Big),
```
*and for these times*
```math
\sum_{n\inℤ^d}\langle n\rangle^{2s}\,\big|\,|u_n(t)|^2-|u_n(0)|^2\,\big|\ \le\ C_s\,\varepsilon^2\exp\Big(-c_s\big(\log\tfrac1\varepsilon\big)^{\beta/d}\Big).\qquad(26.3)
```

*(b) (Sobolev data) There is $`s_0`$, depending only on $`d`$ and $`\tau`$, with the following property. Let $`s\ge s_0`$ and $`K_0>0`$. There are $`C,c,\varepsilon_0>0`$ such that for all $`0<\varepsilon\le\varepsilon_0`$ and **all** data with $`\|u(0)\|_s\le K_0\varepsilon`$ the solution exists for*
```math
|t|\ \le\ c\,\varepsilon^{-6}\big(\log\tfrac1\varepsilon\big)^{s/(4d)},
```
*and for these times*
```math
\|u(t)\|_s\le C\varepsilon,\qquad\sum_n\langle n\rangle^2\big||u_n(t)|^2-|u_n(0)|^2\big|\le C\varepsilon^2\big(\log\tfrac1\varepsilon\big)^{-2(s-1)/d}.\qquad(26.4)
```

*(c) (Rapidly decaying data) Let $`K_0>0`$, and let either $`\beta>d`$ and $`a>0`$, or $`\beta=d`$ and $`a>3^d\log(8\sqrt5)`$. For every $`s\ge0`$ there are $`\delta,C_s,\varepsilon_s>0`$, where $`\delta`$ depends only on $`d,\tau,s`$, such that for all $`0<\varepsilon\le\varepsilon_s`$ and **all** data with (26.2) the solution exists for $`|t|\le\varepsilon^{-6-\delta}`$, and for these times*
```math
\sum_n\langle n\rangle^{2s}\big||u_n(t)|^2-|u_n(0)|^2\big|\le C_s\,\varepsilon^{2+\delta}.\qquad(26.5)
```

*The constants depend on the same quantities as in Theorem 8.*

This is Theorem 8 with $`\varepsilon^{-6}`$ instead of $`\varepsilon^{-4}`$, in (b) with a better power of the logarithm, and in (c) with $`8\sqrt5`$ instead of $`6\sqrt5`$. (The better power is possible in Theorem 8(b), too, see Proposition 30.5.) "The solution exists" has the same meaning as there. For data which are analytic in a strip ($`\beta=1`$) and $`d=2`$ the time in (a) is $`\varepsilon^{-6}\exp\big(c(\log\frac1\varepsilon)^{1/4}\big)`$. The number $`s_0`$ in (b) is very large in our proof, see 28.1. For smaller $`s`$, namely for $`s>\sigma_2+\frac d2`$ with the number $`\sigma_2`$ of 28.1, we have only the time $`c\,\varepsilon^{-6}`$ (remark after Lemma 29.4).

*What is behind it.* Under (DC) the resonances of order four are trivial, and the terms of degree six in the normal form are the first ones which could change the actions. There are many non-trivial resonances of order six, for instance for $`d=2`$
```math
(3,1),\ (-1,2),\ (-2,-3)\ \longleftrightarrow\ (2,-1),\ (1,3),\ (-3,-2),\qquad(26.6)
```
and they are the reason for the time $`\varepsilon^{-4}`$ in Theorem 8 and in the literature (Section 32). But for the cubic equation their coefficients are zero (Proposition 27.2). Each coefficient is a sum of nine terms, one for each way to combine two quartic interactions, and this sum vanishes by an elementary identity (Lemma 27.1). For $`d=1`$ this is a consequence of the integrability of the cubic equation. For $`d\ge2`$ the equation itself is not integrable in this sense (see Corollary 26.3 and 32.3), but the identity can be reduced to the one for $`d=1`$ (Remark 2 in Section 27). The condition (DC) is needed here: it implies the equality of the second moments in (27.1). (For this only $`\mathrm{tr}(𝖦S)\ne0`$ for the integer matrices $`S\ne0`$ is used, not the lower bound.) On the larger set where only $`\sum n_i=\sum m_k`$ and $`\sum\omega_{n_i}=\sum\omega_{m_k}`$ hold, the sum does in general not vanish.

*The trivial time is $`\varepsilon^{-6}`$.* By the cancellation the actions move, in suitable variables, only with the speed $`O(\varepsilon^8)`$, as long as the norm of the solution in $`H^s`$, with a large $`s`$, is $`O(\varepsilon)`$; and this is so for $`|t|\le c\,\varepsilon^{-6}`$ (remark after Lemma 29.4). Theorem 11 says that the actions are stable, or in (b) that the norm remains bounded by $`C\varepsilon`$, for longer times. As in Theorem 8 the reason for the gain is the convexity of the quartic part of the normal form. For the cubic equation with $`d\ge2`$ the terms of order eight do contain non-trivial resonances with coefficients different from zero, by the first part of the following proposition. The second part shows that in Theorem 11 the condition (DC) cannot be replaced by the weaker conditions (A1), (A2) of 19.3 without a new idea.

*For the class (26.1) the power $`6`$ is sharp.* In 30.7 we construct a function $`F`$ without terms of degree six and small solutions for which an action changes by $`c\,\varepsilon^2`$ within the time $`\varepsilon^{-6}(\log\frac1\varepsilon)^{805(1+s)}`$ (data in $`H^s`$), $`\varepsilon^{-6}\exp(C(\log\frac1\varepsilon)^\beta)`$ (Gevrey data, $`\beta<1`$) or $`\varepsilon^{-6-142000a}`$ (data in a strip of small width $`a`$); see Proposition 30.4. So, for the stability of the actions and as a theorem on all $`F`$ in this class with a large $`C_0`$, part (b) of Theorem 11, and for $`\beta<1`$ also part (a), is not true with a larger power than $`6`$; and for data in a strip no time $`\varepsilon^{-6-\delta}`$, $`\delta>0`$, is possible for all widths $`a>0`$ (see the end of 30.7). (For the rapidly decaying data in (c) the power is larger than $`6`$, and for $`1<\beta\le d`$ we do not prove an upper bound.) This function $`F`$ is not local. For the cubic equation itself with $`d\ge2`$, and for local equations, on tori with (DC), we do not know an upper bound for the time of stability. In 30.6 we show that Theorem 11 remains true if $`F`$ has terms of degree six whose resonant part depends only on the actions.

**Proposition 26.1.** *Let $`e_1=(1,0,\dots,0)`$, $`e_2=(0,1,0,\dots,0)`$.*

*(i) Let $`d\ge2`$, let $`𝖦`$ satisfy (DC), and let $`F=0`$. The part $`h_2`$ of degree eight of the resonant normal form (see (28.2); here $`N\ge10`$) contains the monomial*
```math
z_0\,z_{2e_2}\,z_{e_1+e_2}^2\,\bar z_{e_2}^2\,\bar z_{e_1}\,\bar z_{e_1+2e_2}
```
*with the coefficient*
```math
8\lambda^3\,\frac{(g_{11}g_{22}-g_{12}^2)^2\,(g_{11}g_{22}+g_{12}^2)}{g_{11}\,g_{12}^2\,g_{22}\,(g_{11}^2-4g_{12}^2)\,(g_{12}^2-4g_{22}^2)}\ \ne\ 0 .
```

*(ii) Let $`d=2`$, $`𝖦=\begin{pmatrix}1&\sqrt2\\\sqrt2&3\end{pmatrix}`$ and $`F=0`$. This matrix satisfies (A1) and (A2), but not (DC). The part $`h_1`$ of degree six of the resonant normal form contains the resonant monomial $`z_{(0,-1)}z_{(0,0)}z_{(0,1)}\bar z_{(-2,0)}\bar z_{(1,0)}^2`$ with the coefficient $`3\lambda^2\ne0`$.*

In (i) the condition (DC) is needed only for the definition of $`h_2`$ in (28.2). The computation of the coefficient uses only (A1), see Lemma 31.2.

*Integrals of motion.* The coefficient in (i) has a consequence for the cubic equation itself. We consider formal sums of monomials $`v_{n_1}\cdots v_{n_j}\bar v_{m_1}\cdots\bar v_{m_j}`$ with $`\sum n_i=\sum m_i`$. The index which disappears in the bracket of two such monomials is determined by the other ones. So every coefficient of a bracket of two formal sums is a finite sum, and brackets of formal sums are well defined.

**Proposition 26.2 (formal integrals of motion).** *Let $`d\ge2`$, $`F=0`$ and $`f:ℤ^d\toℂ`$.*

*(i) Let $`\langle𝖦p,q\rangle\ne0`$ for all $`p,q\inℤ^d\setminus\{0\}`$; this is the condition (A1), and it follows from (DC). Suppose that there are formal sums $`Y_4,Y_6,Y_8`$ of the degrees $`4,6,8`$ such that for*
```math
Y=\sum_nf(n)|v_n|^2+Y_4+Y_6+Y_8
```
*the bracket $`\{Y,H\}`$ has no terms of the degrees $`4`$, $`6`$ and $`8`$. Then $`f`$ is a polynomial of degree at most two: there are a symmetric matrix $`𝖠\inℂ^{d\times d}`$, a vector $`b\inℂ^d`$ and a number $`c\inℂ`$ with*
```math
f(n)=\langle𝖠n,n\rangle+\langle b,n\rangle+c\qquad(n\inℤ^d).\qquad(26.7)
```

*(ii) Let (DC) hold. Then for every $`f`$ of the form (26.7) there is a formal series $`Y=\sum f(n)|v_n|^2+Y_4+Y_6+\dots`$ with $`\{Y,H\}=0`$.*

**Corollary 26.3 (no Birkhoff coordinates for $`d\ge2`$).** *Let $`d\ge2`$, $`F=0`$, $`s>\frac d2`$, $`n_0\inℤ^d`$, and let $`𝖦`$ be an arbitrary positive definite matrix. There is no real analytic function $`Y`$ in a neighbourhood of $`0`$ in $`H^s(𝕋^d)`$ with*
```math
Y(u)=|u_{n_0}|^2+O(\|u\|_s^3)
```
*which is constant along all small solutions of the cubic equation whose data are trigonometric polynomials.*

So no action can be corrected to an analytic integral of motion. In particular there is no real analytic map $`\Psi`$ from a neighbourhood of $`0`$ in $`H^s`$ into $`H^s`$ with $`\Psi(u)=u+O(\|u\|_s^2)`$ such that the numbers $`|\Psi_n(u(t))|^2`$ are constant along the solutions: take $`Y=|\Psi_{n_0}|^2`$. This means that for $`d\ge2`$ the cubic equation has no Birkhoff coordinates near $`0`$ which are tangent to the identity, on any flat torus. For $`d=1`$ it has them (see the introduction). Report C (`AUDIT-PART-5-C.md`, item 5) contains two extensions of this corollary with short proofs.

*Remarks.* 1. The functions $`f=1`$, $`f(n)=n_j`$ and $`f(n)=\omega_n`$ belong to the mass, the momentum and the energy. For the other matrices $`𝖠`$ we only know formal series. They exist because by (DC) all resonances, of every order, satisfy $`\sum n_i\otimes n_i=\sum m_i\otimes m_i`$. 2. For $`d=1`$ the situation is different: there are integrals of motion with $`f(n)=n^k`$ for every $`k`$ (Zakharov and Shabat [ZSh]). 3. Proposition 26.2 is the analogue on the torus of a theorem of Zakharov and Schulman for the equation in $`ℝ^d`$, $`d\ge2`$ (see 32.3).

The proofs are in Section 31. They are by hand; the formula in Proposition 26.1(i) was also confirmed by two exact computations with different programs. None of these statements is used in the proof of Theorem 11.

## 27. The resonances of order six cancel

**Lemma 27.1.** *Let $`b`$ be a symmetric bilinear form on $`ℝ^d`$, and let $`n_1,n_2,n_3,m_1,m_2,m_3\inℝ^d`$ satisfy*
```math
\sum_in_i=\sum_km_k,\qquad\sum_in_i\otimes n_i=\sum_km_k\otimes m_k .\qquad(27.1)
```
*For $`\{i,j,c\}=\{1,2,3\}`$ and $`k\in\{1,2,3\}`$ put $`D_{c,k}=b(n_i-m_k,\,n_j-m_k)`$. If all nine numbers $`D_{c,k}`$ are different from $`0`$, then*
```math
\sum_{c=1}^3\sum_{k=1}^3\frac1{D_{c,k}}=0 .
```

*Proof.* The relations (27.1) and the numbers $`D_{c,k}`$ do not change if the same vector is subtracted from all six points. So we may assume $`\sum n_i=\sum m_k=0`$. We identify $`ℝ^2`$ with $`ℂ`$. Let $`\zeta=e^{2\pi i/3}`$.

*Step 1: a normal form of the configuration.* The only linear relation with real coefficients between $`\zeta,\zeta^2,\zeta^3=1`$ is that their sum vanishes. So there are real-linear maps $`T,T':ℂ\toℝ^d`$ with $`T\zeta^k=m_k`$ and $`T'\zeta^c=n_c`$ for $`c,k=1,2,3`$. Since $`\sum_k\zeta^k\otimes\zeta^k=\frac32\mathrm{Id}`$ on $`ℝ^2`$, the second relation in (27.1) says $`TT^t=T'T'^t`$. Hence $`|T^t\xi|=|T'^t\xi|`$ for all $`\xi\inℝ^d`$, so $`T^t\xi\mapsto T'^t\xi`$ is a well defined isometry between subspaces of $`ℝ^2`$. It extends to an orthogonal map $`V`$ of $`ℝ^2`$ with $`T'^t=VT^t`$, so $`T'=TU`$ with $`U=V^t\in O(2)`$. If $`U`$ is a rotation, $`Uz=e^{i\phi}z`$, then $`n_c=T(e^{i\phi}\zeta^c)`$. If $`U`$ is a reflection, $`Uz=e^{i\phi}\bar z`$, then $`n_c=T(e^{i\phi}\zeta^{-c})`$. In this case we renumber the $`n_c`$ ($`c\mapsto-c`$ modulo $`3`$), which does not change the sum in the claim. So in all cases, with indices modulo $`3`$,
```math
m_k=T\mu,\quad\mu=\zeta^k,\qquad n_c=T\nu,\quad\nu=e^{i\phi}\zeta^c .
```

*Step 2: the numbers $`D_{c,k}`$.* The function $`b(Tu,Tv)`$ is a symmetric real bilinear form on $`ℂ`$, so it has the form $`\mathrm{Re}(p\,u\bar v+q\,uv)`$ with $`p\inℝ`$, $`q\inℂ`$. Let $`c,k`$ be given and $`\mu,\nu`$ as above. The two other points are $`n_i=T(\nu\zeta)`$, $`n_j=T(\nu\bar\zeta)`$ (or conversely), and $`n_i+n_j=-n_c`$. Therefore
```math
D_{c,k}=b(n_i,n_j)-b(m_k,n_i+n_j)+b(m_k,m_k)=b(T(\nu\zeta),T(\nu\bar\zeta))+b(T\mu,T\nu)+b(T\mu,T\mu).
```
Since $`|\mu|=|\nu|=1`$, the three terms are $`\mathrm{Re}(p\zeta^2+q\nu^2)`$, $`\mathrm{Re}(p\mu\bar\nu+q\mu\nu)`$ and $`\mathrm{Re}(p+q\mu^2)`$. With $`\mathrm{Re}\,\zeta^2=-\frac12`$ and
```math
\nu^2+\mu\nu+\mu^2=\mu\nu\,(\nu\bar\mu+1+\mu\bar\nu)=\mu\nu\,(1+2\mathrm{Re}\,\mu\bar\nu)
```
we get
```math
D_{c,k}=\big(1+2\mathrm{Re}(\mu\bar\nu)\big)\Big(\frac p2+\mathrm{Re}(q\mu\nu)\Big).\qquad(27.2)
```

*Step 3: the sum.* Here $`\mu\nu=e^{i\phi}\zeta^{c+k}`$ depends only on $`c+k`$ modulo $`3`$, and $`\mu\bar\nu=e^{-i\phi}\zeta^{k-c}`$. We fix $`c+k`$ modulo $`3`$. Then $`k-c=(c+k)-2c`$ runs through all residues modulo $`3`$ when $`c`$ does. So the sum of $`1/D_{c,k}`$ over these three pairs is a constant times
```math
\sum_{j=0}^2\frac1{1+x_j},\qquad x_j=2\cos\Big(\frac{2\pi j}3-\phi\Big).
```
Since no $`D_{c,k}`$ vanishes, (27.2) shows that no $`1+x_j`$ vanishes. We have $`\sum x_j=0`$ and $`\sum x_j^2=6`$, so $`\sum_{i<j}x_ix_j=-3`$. Hence
```math
\sum_j\frac1{1+x_j}=\frac{3+2\sum_jx_j+\sum_{i< j}x_ix_j}{\prod_j(1+x_j)}=0 .
```
So already the three partial sums with fixed $`c+k`$ vanish. $`\square`$

*Example, for a check by hand.* Let $`b(\xi,\xi')=\langle𝖦\xi,\xi'\rangle`$ in dimension $`2`$, and take the sextuple (26.6): $`n_1=(3,1)`$, $`n_2=(-1,2)`$, $`n_3=(-2,-3)`$ and $`m_1=(2,-1)`$, $`m_2=(1,3)`$, $`m_3=(-3,-2)`$. Both sums are $`0`$, and both matrices in (27.1) are $`\begin{pmatrix}14&7\\7&14\end{pmatrix}`$. Put
```math
X=g_{11}+g_{12}-2g_{22},\qquad Y=2g_{11}-g_{12}-g_{22},\qquad Z=2g_{11}+5g_{12}+2g_{22}.
```
The nine numbers $`D_{c,k}`$ are

| | $`k=1`$ | $`k=2`$ | $`k=3`$ |
|---|---|---|---|
| $`c=1`$ | $`6Y`$ | $`3Z`$ | $`2X`$ |
| $`c=2`$ | $`-2Z`$ | $`-6X`$ | $`3Y`$ |
| $`c=3`$ | $`-3X`$ | $`-2Y`$ | $`6Z`$ |

For instance $`D_{3,1}=\langle𝖦(1,2),(-3,3)\rangle=-3g_{11}-3g_{12}+6g_{22}`$. Each of the letters $`X,Y,Z`$ belongs to one value of $`c+k`$ modulo $`3`$, as in Step 3, and the sum of the inverses is
```math
\frac1X\Big(\frac12-\frac16-\frac13\Big)+\frac1Y\Big(\frac16+\frac13-\frac12\Big)+\frac1Z\Big(\frac13-\frac12+\frac16\Big)=0
```
for every $`𝖦`$ with $`X,Y,Z\ne0`$; under (DC) this is so.

*Remark 1 (dimension one).* For $`d=1`$ and $`b(\xi,\xi')=\xi\xi'`$ the lemma is known, and it has a proof of two lines (compare [SY, Theorem 5.1]). By (27.1) the polynomials $`\prod_i(x-n_i)`$ and $`\prod_k(x-m_k)`$ have the same coefficients of $`x^2`$ and $`x`$, so they differ by a constant $`c_0`$, and $`(m_k-n_c)D_{c,k}=\prod_i(m_k-n_i)=c_0`$. Hence $`\sum_{c,k}1/D_{c,k}=c_0^{-1}\sum_{c,k}(m_k-n_c)=0`$. In the same way the sum over any three pairs $`(c,k)`$ with different $`c`$ and different $`k`$ is $`0`$. This cancellation belongs to the integrability of the cubic equation on the circle. That the terms of degree six of the normal form depend only on the actions for $`d=1`$ is stated in [BFG] (footnote 6, in the proof of Theorem 7.1), without the computation. As an identity with three terms, i.e. for one of the partial sums of Step 3, the cancellation is written in [JM, Remark 5]; [JM, Theorem 2] is the analogous statement for the normal form of every order, outside of lower dimensional subvarieties of the resonance surface.

*Remark 2 (dimension $`d\ge2`$).* The lemma does not follow directly from the case $`d=1`$, because the sum is not linear in $`b`$. But it can be reduced to this case. In (27.2) the first factor does not depend on $`b`$, and the second one depends, for given $`b`$, only on $`c+k`$ modulo $`3`$. So it is enough that the three partial sums vanish for one $`b`$ for which no $`D_{c,k}`$ is $`0`$, for instance for $`b(x,y)=\xi(x)\xi(y)`$ with a linear form $`\xi`$ such that $`\xi(n_i)\ne\xi(m_k)`$ for all $`i,k`$. (There is such a $`\xi`$, because $`n_i\ne m_k`$ if all $`D_{c,k}\ne0`$.) This is the case $`d=1`$ for the numbers $`\xi(n_i)`$, $`\xi(m_k)`$, where Remark 1 gives the claim. (The reduction is due to the third auditor, `AUDIT-PART-5-C.md`, finding 2.) Both relations (27.1) are needed: if only $`\sum\omega_{n_i}=\sum\omega_{m_k}`$ is assumed instead of the second one, the sum does in general not vanish (Proposition 26.1(ii)). Geometrically, (27.1) says that $`n_1,n_2,n_3`$ and $`m_1,m_2,m_3`$ are images of two regular triangles with the same circumscribed circle under one affine map.

*Remark 3 (a second proof).* The first and the third auditor found, independently of each other, a second proof of Lemma 27.1 which uses no angles (`AUDIT-PART-5-A.md`, Section 4, and `AUDIT-PART-5-C.md`, Section 3).

*The coefficients.* Let $`H_4=\frac\lambda2\sum v_{n_1}v_{n_2}\bar v_{m_1}\bar v_{m_2}`$ as in (20.1), and let $`\chi_2`$ be as in (20.14), but now first without the restriction to a finite set of indices:
```math
\chi_2=\frac\lambda2\sum_{\text{non-trivial}}\frac i\Omega\,v_{n_1}v_{n_2}\bar v_{m_1}\bar v_{m_2}.
```
For $`n_1+n_2=m+l`$ we have (see 20.1, with $`p=n_1-m`$, $`q=n_1-l=m-n_2`$)
```math
\Omega(n_1,n_2;m,l)=\omega_{n_1}+\omega_{n_2}-\omega_m-\omega_l=-2\,\langle𝖦(n_1-m),n_2-m\rangle .\qquad(27.3)
```

**Proposition 27.2.** *Suppose that $`\langle𝖦p,q\rangle\ne0`$ for all $`p,q\inℤ^d\setminus\{0\}`$; this follows from (DC). Let $`n,m\in(ℤ^d)^3`$ satisfy (27.1), and suppose that no $`n_i`$ is equal to an $`m_k`$. Then the monomial $`v_{n_1}v_{n_2}v_{n_3}\bar v_{m_1}\bar v_{m_2}\bar v_{m_3}`$ has the coefficient $`0`$ in $`\frac12\{H_4,\chi_2\}`$.*

*Proof.* From $`\partial_{v_l}H_4=\lambda\sum_{l+n=m_1+m_2}v_n\bar v_{m_1}\bar v_{m_2}`$ and the analogous formulas for the other derivatives we get
```math
\{H_4,\chi_2\}=-i\sum_l\big(\partial_{v_l}H_4\,\partial_{\bar v_l}\chi_2-\partial_{\bar v_l}H_4\,\partial_{v_l}\chi_2\big)=\lambda^2\sum_{(n,m)}\Big(\frac1{\Omega(n_1,n_2;m_1,l)}-\frac1{\Omega(l,n_3;m_2,m_3)}\Big)v_{n_1}v_{n_2}v_{n_3}\bar v_{m_1}\bar v_{m_2}\bar v_{m_3}.\qquad(27.4)
```
The sum is over all ordered sextuples with $`\sum n_i=\sum m_i`$, $`l=n_1+n_2-m_1=m_2+m_3-n_3`$, and $`1/\Omega`$ has to be replaced by $`0`$ for a trivial quadruple. For the given sextuple and for all its permutations both quadruples are non-trivial: a trivial one would give $`m_1\in\{n_1,n_2\}`$ or $`n_3\in\{m_2,m_3\}`$. By (27.1) the sum of the two divisors is $`\sum\omega_{n_i}-\sum\omega_{m_i}=0`$. So the bracket is $`2/\Omega(n_1,n_2;m_1,l)=-1/\langle𝖦(n_1-m_1),n_2-m_1\rangle`$. The coefficient of the monomial in $`\frac12\{H_4,\chi_2\}`$ is the sum over the different ordered sextuples which give this monomial. Among the $`36`$ permutations each pair $`(c,k)`$ (the index $`n_c`$ which plays the role of $`n_3`$, and the index $`m_k`$ which plays the role of $`m_1`$) occurs $`4`$ times; if some of the indices are equal, each different ordered sextuple is counted equally often. So the coefficient is a positive multiple of
```math
-\frac{\lambda^2}2\sum_{c,k}\frac1{D_{c,k}}\qquad\text{with }b(\xi,\xi')=\langle𝖦\xi,\xi'\rangle .
```
All $`D_{c,k}`$ are different from $`0`$ by the hypothesis, and Lemma 27.1 gives the claim. $`\square`$

If a resonant monomial of degree six has a common index $`n_i=m_k`$, then under (DC) the other four indices satisfy the two relations (27.1) too, so they form a trivial quadruple (see 20.1), and the monomial is a function of the actions. So under (DC) all resonant terms of degree six of the cubic equation are functions of the actions. If $`F`$ has a term $`F_6`$ of degree six, the resonant terms of degree six which depend on the phases are therefore exactly those of $`F_6`$. For a local equation with $`\varphi(z)=\mu z^2+O(z^3)`$ and $`\mu\ne0`$ all of them have coefficients different from $`0`$.

---

*Sections 28, 29 and 30.1 to 30.6 (proof of Theorem 11, and Proposition 30.3) are in [`NOTE-PART-5-2.md`](NOTE-PART-5-2.md). Sections 30.7, 30.8 and 31 (Propositions 30.4 and 30.5, and the proofs of Propositions 26.1, 26.2 and of Corollary 26.3) are in [`NOTE-PART-5-3.md`](NOTE-PART-5-3.md).*

## 32. What this settles, what remains open, and credits

### 32.1 Settled

1. *Dimension $`d\ge2`$, the cubic equation itself.* On almost every flat torus the actions of all small solutions of $`iu_t=-\Delta u+\lambda|u|^2u`$ in a Gevrey class or analytic in a strip are stable for longer times than $`\varepsilon^{-6}`$, and for all small data in $`H^s`$, $`s\ge s_0`$, the norm in $`H^s`$ remains $`\le C\varepsilon`$ for longer times than $`\varepsilon^{-6}`$ (Theorem 11). In Theorem 8 the times were longer than $`\varepsilon^{-4}`$.
2. *A partial answer for local equations.* In the list of open questions of Part 2 we asked whether for local equations some power larger than $`4`$ is possible for all small data in a Sobolev space, or with analytic data. For $`d=1`$, and for almost every flat torus in every dimension, this is so if the local nonlinearity has no quintic term: $`\varphi(z)=O(z^3)`$ in $`iu_t=-\Delta u+\lambda|u|^2u+\varphi(|u|^2)u`$. Then the power $`6`$ is possible, and the time is even longer than $`\varepsilon^{-6}`$. For $`d=1`$ and $`F=0`$ the equation is integrable, and much more is known; for $`d=1`$ and $`F\ne0`$ see the remark "What is trivial" in 32.2.
3. *The power $`6`$ is sharp in the class (26.1), for the stability of the actions.* There is a function $`F`$ without terms of degree six for which an action changes by $`c\,\varepsilon^2`$ in the time $`\varepsilon^{-6}(\log\frac1\varepsilon)^{805(1+s)}`$, for data of size $`\varepsilon`$ in $`H^s`$; similarly for Gevrey classes with $`\beta<1`$ and for data in narrow strips (Proposition 30.4). So on tori with (DC), for data in $`H^s`$, $`s\ge s_0`$, the longest time of stability of the actions which is possible for all $`F`$ in this class (with a large $`C_0`$) lies between $`c\,\varepsilon^{-6}(\log\frac1\varepsilon)^{s/(4d)}`$ and $`\varepsilon^{-6}(\log\frac1\varepsilon)^{805(1+s)}`$. This $`F`$ is not local.
4. *No Birkhoff coordinates for $`d\ge2`$.* The condition (DC) cannot be replaced by (A1) and (A2) in the main step of the proof (Proposition 26.1(ii)), and for $`d\ge2`$ the cancellation stops at the order eight (Proposition 26.1(i)). For $`d\ge2`$ no action can be corrected to an analytic integral of motion of the cubic equation, on any flat torus (Corollary 26.3), and under (A1) the only formal integrals with a quadratic main part $`\sum f(n)|v_n|^2`$ are those with a polynomial $`f`$ of degree $`\le2`$ (Proposition 26.2). For $`d=1`$ there are Birkhoff coordinates (see the introduction).
5. *A slightly larger class.* Theorem 11 remains true if $`F_6`$ contains only non-resonant monomials and functions of the actions (Proposition 30.3).
6. *An improvement of Part 4.* In Theorem 8(b) the power of the logarithm can be $`\frac s{4d}`$ instead of a small number $`\varrho(d)`$, and similarly in Theorem 8′(b) (Proposition 30.5).

### 32.2 Not settled

1. *Equations with a quintic term*, for instance $`\varphi(z)=\mu z^2`$, $`\mu\ne0`$. Then the resonant terms of degree six are present, and we have only Theorems 8 and 8′, with the better power of the logarithm of Proposition 30.5, and for $`d=1`$ also the stability theorems of Parts 1 and 2 and, for one fixed profile, Theorems 9 and 9′.
2. *Longer times for the cubic equation and for local equations.* The function $`F`$ of Proposition 30.4 is not local. For the cubic equation itself with $`d\ge2`$, and for local equations, on tori with (DC), we do not know any upper bound for the time of stability. (On tori with two orthogonal frequencies there is one, already for the cubic equation: $`\varepsilon^{-2}`$, Proposition 19.1.) So for these equations we do not claim that $`6`$ is the best power, and we do not know whether every power of $`\frac1\varepsilon`$ is possible for data in a Gevrey class or in a strip.
3. *The norm.* Proposition 30.4 is about the actions. On its orbits the norm in $`H^s`$ remains $`\le C\varepsilon`$. On tori with (DC) we do not know an upper bound for the time up to which $`\|u(t)\|_s\le C\varepsilon`$ is true for all small data. (For the square torus there is one, see Section 24 of Part 4, paragraph *Growth and exchange of energy*.)
4. *Consequences of the non-zero coefficients of order eight.* For the cubic equation with $`d\ge2`$ on tori with (DC) we do not prove that the actions of a solution really change by $`c\,\varepsilon^2`$ at some time. Proposition 26.2 is about integrals with the main part $`\sum f(n)|v_n|^2`$; we do not prove anything about integrability in another sense.
5. *Tori with (A1), (A2) but without (DC),* and tori with (A1) only.
6. *Constants.* The numbers $`s_0`$, $`c`$, $`\delta`$ and all thresholds for $`\varepsilon`$ are not computed, and the exponents are not optimized. In (b) the change of the single actions is estimated only with the weight $`\langle n\rangle^2`$.

*What is trivial.* As soon as one knows that the resonant terms of degree six depend only on the actions, the times $`c\,\varepsilon^{-6}`$ for data in $`H^s`$ follow, for large $`s`$, by the method of 20.2 (see the remark after Lemma 29.4). So the points of Theorem 11 are the cancellation and the time beyond $`\varepsilon^{-6}`$. For $`d=1`$ the cancellation is a part of a known and much stronger fact: the cubic equation has Birkhoff coordinates near $`0`$, in which its Hamiltonian is a function of the actions (see [BSt] for the defocusing case and for the earlier work of Kappeler and his coauthors on both cases). In these coordinates the actions move with the speed $`O(\varepsilon^{2q+2})`$ if $`F`$ has only terms of degree $`\ge2q+2`$. So for the local equations on the circle with $`\varphi(z)=O(z^q)`$ the time $`c\,\varepsilon^{-2q}`$ is elementary, for every $`q`$, in all Sobolev spaces in which these coordinates are available. (In this part we did not study longer times for $`q\ge4`$.) For $`d=1`$ the content of Theorem 11 is therefore only the time beyond $`\varepsilon^{-6}`$. For $`d\ge2`$ there are no such coordinates (Corollary 26.3), and by Proposition 26.1(i) the method of this part does not give the power $`8`$ even if $`F=0`$.

### 32.3 Credits

All credits of Section 24 apply also here: the convex Nekhoroshev mechanism, the clusters of Bourgain and of Berti and Maspero [BM], the condition (DC) of Bambusi, Feola and Montalto [BFM], and the work of Bernier and Camps [BC] on the equation without parameters on these tori. In addition:

* *Dimension one.* For $`d=1`$ the cubic equation is integrable (Zakharov and Shabat [ZSh]), and the vanishing of the coefficients of the non-trivial resonances of order six is known. K. Jin and X. Ma [JM, Theorem 2] prove for the cubic equation on the circle that the coefficients of the normal form of *every* order vanish on the resonance surface outside of lower dimensional subvarieties; for the order six they write the identity with three terms [JM, Remark 5], and for this order they refer to V. E. Zakharov, A. V. Odesskii, M. Cisternino and M. Onorato (Theor. Math. Phys. 180 (2014), 759–764); that paper computes the five-wave scattering matrix of real equations with the nonlinearity $`uu_x`$, not the six-wave amplitude of the cubic Schrödinger equation. The vanishing of this six-wave amplitude in dimension one was stated before as the result of a computation: by J. Laurie, U. Bortolozzo, S. Nazarenko and S. Residori (Phys. Rep. 514 (2012), 121–175, Appendix D, with computer algebra) and by A. I. Dyachenko, D. I. Kachulin and V. E. Zakharov (preprint, November 2012, end of Section 2); compare also J. Laurie, V. S. L'vov, S. Nazarenko and O. Rudenko (arXiv:0911.1733v2, Appendix B.1) for the local induction approximation. Behind the vanishing is a criterion of Zakharov and Schulman [ZS, Theorem 3.1]: if a wave system has an additional integral of motion with the quadratic main part $`\int f(k)|a_k|^2dk`$, then on each resonant manifold either the scattering amplitude vanishes at the generic points, or $`\sum f(n_i)=\sum f(m_k)`$. Sutherland and Yim [SY, Theorem 5.1] compute the amplitude $`3\to3`$ for a family of one-dimensional equations, as a sum over the nine channels, and find when it vanishes. For the cubic equation their proof is very short: for $`d=1`$ the inverse of each of the nine denominators is a constant times the difference $`m_k-n_c`$ of two of the six modes, and these nine differences add up to $`0`$. J. Bernier, E. Faou and B. Grébert compute the part of degree six which depends on the actions, (30.10), and note that the other resonant terms of degree six vanish [BFG, Lemma 7.2 and footnote 6]. In Section 8.1 of Part 2 it was noted that for $`F=0`$ all $`h_1^\kappa`$ vanish.
* *Dimension $`d\ge2`$: the equation is not integrable in this sense.* For the cubic equation in $`ℝ^d`$, $`d\ge2`$, the criterion gives the opposite result: there is no additional integral of motion with a quadratic main part and with sufficiently regular kernels [ZS, Section 4, after (4.2)]. The reason is that for $`d\ge2`$ a quadratic dispersion law of any signature is non-degenerate with respect to the process $`2\to2`$ [ZS, Section 3, Lemma 1 and (3.44)], while the amplitude of this process is a constant; so the equation "cannot possess any additional integral of motion with quadratic main part" [ZS, after (4.2)]. Proposition 26.2 is the analogue on the torus. Its method, a comparison of the terms of the same degree and a functional equation for $`f`$ on the resonant manifold, is that of [ZS]; for the process $`3\to3`$ in dimension one it is written out in [SY, Sections 4 and 5.4]. In $`ℝ^d`$ the resonances of order four are sufficient. On a torus with (A1) these are trivial, and with (DC) those of order six have the coefficient $`0`$, so one has to go to the order eight. [ZS, Section 6] discusses periodic boundary conditions on the level of formal series; we did not find there a statement about the cubic equation on a torus with $`d\ge2`$. So for $`d\ge2`$ the cancellation does not come from additional integrals of motion of the equation in dimension $`d`$. (The identity itself follows from the one for $`d=1`$, see Remark 2 in Section 27.) The cancellation takes place on the set (27.1), which is smaller than the resonant manifold $`\sum n_i=\sum m_k`$, $`\sum\omega_{n_i}=\sum\omega_{m_k}`$; on the whole resonant manifold the sum of Lemma 27.1 is in general not $`0`$ (Proposition 26.1(ii)). The condition (DC) implies that on $`ℤ^d`$ the two sets are the same.
* *Dimension $`d\ge2`$: resonances of order six.* They are mentioned as the obstacle to longer times: N. Camps writes in his survey [Ca], after the first step of the normal form on Diophantine tori, that "it is a priori not possible to gain another order due to potential resonances of degree 6". Bernier and Camps [BC, Section 1.3.1] discuss the part of the terms of order six which depends only on the actions. We did not find the statement that the other resonant terms of order six vanish for the cubic equation on a torus with (DC), or an equivalent identity, in the literature. (This is based on about $`40`$ further queries on arXiv, and on the papers in Section 24; such a search can miss papers. The identity of Lemma 27.1 is elementary, and it may be known in another context, for instance for scattering amplitudes.) On irrational rectangular tori of dimension two, where (A1) and (DC) fail, Staffilani and Wilson [SW, Remark 8] say that the term of order six of the normal form is "similar to the order six term for the Hamiltonian for the quintic NLSE", and that this, together with a result of Haus and Procesi for the quintic equation, "suggests that the expected cascading of energy, if at all present in this model, is driven by higher order effects". This does not contradict Lemma 27.1: on these tori there are resonances of order six which do not satisfy the second relation in (27.1), and for them the sum in the lemma is in general not $`0`$.
* *Theorem 11.* [BC, Theorem 1.3] gives the time $`\varepsilon^{-r}`$ for every $`r`$, for **most** small data in $`H^s`$. Theorem 11 is about **all** small data. For nonlinear Schrödinger equations without parameters in dimension $`d\ge2`$ we found no earlier theorem for all small data near $`0`$ with longer times than $`\varepsilon^{-4}`$, except Theorem 8. For other equations such theorems are known; in them, as here, the metric is the only parameter. Bambusi, Feola and Montalto prove the stability of all small data up to the time $`c\,\varepsilon^{-r}`$, for every $`r`$ and for almost every metric, for a beam equation and for the quantum hydrodynamical system [BFM, Theorem 5.7 and Corollary 5.8, Theorem 5.13 and Corollary 5.14]. Bernier, Feola, Grébert and Iandoli prove it for the beam equation $`\psi_{tt}+\Delta^2\psi+\psi+f(\psi)=0`$ on almost every rectangular torus up to the time $`\varepsilon^{-a+\delta}`$, where for example $`a=6`$ if $`d=2`$ and $`f`$ is quadratic [BFGI, Theorem 1]. The difference is in the linear frequencies: for these equations they have no non-trivial exact resonances for almost every metric, while the frequencies $`\langle𝖦n,n\rangle`$ of the Schrödinger equation have non-trivial resonances of order six for every metric.
* *Modified energies on irrational tori.* Modified energies have been used before for the long time existence of small solutions on irrational tori, in combination with a normal form: by Bernier, Feola, Grébert and Iandoli for the beam equation [BFGI, Sections 1.2 and 4], and by Feola, Iandoli and Murgante for the quantum hydrodynamical system [FIM, Theorem 1.1 and Section 4]. In [BFGI, Remark 1.2] it is said that the iteration of this method "brings up terms that, when we apply a Birkhoff procedure, turn out to be zero", and that the authors could not prove the cancellation directly in the modified energy. Lemma 29.2 is a direct cancellation of this kind, for the resonant terms of the cubic Schrödinger equation. What we did not find elsewhere is the combination used here: weights which are constant on clusters, the cut-off $`x_\Theta`$, and the cancellation of the resonant terms for arbitrary weights.

New in this part, to our knowledge: Lemma 27.1 and Proposition 27.2 for $`d\ge2`$ (the identity can be reduced to the known case $`d=1`$); the observation that the same identity removes the resonant terms from the modified energy, for arbitrary weights (Lemma 29.2), and the estimate for the correction of degree six (Lemma 29.3); Theorem 11; Propositions 26.1 and 26.2 and Corollary 26.3; Propositions 30.3 to 30.5. Several of these points are due to the two AI agents which checked this text. The second one found the treatment of the modes of intermediate size (Step 2 in 30.4), which gives the exponent $`\frac s{4d}`$, and Proposition 30.5; the proof of Proposition 30.4 without terms of degree six (an earlier version of this text had it only for the class $`𝒫_*(C_0)`$); and Proposition 26.2 and Corollary 26.3 without assumptions on the symmetry of the coordinates. The first one noted that (DC) is not needed for the absence of Birkhoff coordinates, and found the proof that the function $`F`$ of Proposition 30.4 is not local for $`d=1`$.

*Additional references.*

* [BFG] J. Bernier, E. Faou, B. Grébert, *Rational normal forms and stability of small solutions to nonlinear Schrödinger equations*, Ann. PDE 6 (2020), article 14; arXiv:1812.11414v1. Read: Sections 1, 2, 3.3 and 7.1.
* [Ca] N. Camps, *Stability results for the nonlinear Schrödinger equation on Diophantine tori*, Journées Équations aux dérivées partielles (2024), Talk no. 3, 15 p., doi:10.5802/jedp.684. Read: completely, without the details of the proofs.
* [JM] K. Jin, X. Ma, *Cancellations of resonances and long time dynamics of cubic Schrödinger equation on* $`𝕋`$, arXiv:1910.06875v1. Read: Section 1, and Theorem 2 with its remarks.
* [ZS] V. E. Zakharov, E. I. Schulman, *On additional motion invariants of classical Hamiltonian wave systems*, Physica D 29 (1988), 283–320. Read: Section 1, Section 2 up to (2.20), Section 3 up to Theorem 3.1, Section 4 up to (4.3), and Section 6. (Lemma 1 in Section 3 was read by the third auditor.)
* [SY] A. J. Sutherland, S. C. Yim, *Six-wave resonances in Hamiltonian Dysthe equations: integrability obstruction and narrowband Euler matching*, arXiv:2609.23175v2. Read: Sections 1, 3, 4 and 5. (A preprint of 2026.)
* [BSt] D. Bambusi, L. Stolovitch, *Convergence to normal forms of integrable PDEs*, arXiv:1903.11375v1. Read: abstract, Sections 1 and 2. It quotes, for the defocusing equation, B. Grébert, T. Kappeler, *The defocusing NLS equation and its normal form*, EMS 2014, and for the focusing equation near $`0`$, T. Kappeler, P. Lohrmann, P. Topalov, N. T. Zung, *Birkhoff coordinates for the focusing NLS equation*, Comm. Math. Phys. 285 (2009), 1087–1107 (both not read).
* [BFGI] J. Bernier, R. Feola, B. Grébert, F. Iandoli, *Long-time existence for semi-linear beam equations on irrational tori*, arXiv:2011.02345v1. Read: abstract, Section 1 (with Theorem 1 and Remark 1.2), and the beginning of Section 4.
* [FIM] R. Feola, F. Iandoli, F. Murgante, *Long-time stability of the quantum hydrodynamic system on irrational tori*, arXiv:2105.07243v1. Read: abstract, Theorem 1.1, the description of the method in Section 1, and the beginning of Section 4.
* [BFM] is the reference of Part 4 (arXiv:2208.00413v1). Read for this part: Section 5.2 up to Corollary 5.8, and Theorem 5.13 with Corollary 5.14.
* [SW] is a reference of Part 4 (arXiv:1806.01635v2). Read for this part: Remark 8.
* [ZSh] V. E. Zakharov, A. B. Shabat, *Exact theory of two-dimensional self-focusing and one-dimensional self-modulation of waves in nonlinear media*, Soviet Physics JETP 34 (1972), 62–69. The integrals of motion are in Section 8, see the recurrence (35). The paper treats the line and one sign of the nonlinearity; but the densities are polynomials with an algebraic recurrence, so the same identities hold on the circle and for both signs. Added after the audits; Section 8 was read by the third auditor.
* What is said in the paragraph on dimension one about the papers of Zakharov, Odesskii, Cisternino and Onorato, of Laurie and his coauthors, and of Dyachenko, Kachulin and Zakharov was corrected or added after the audits. The third auditor read the quoted places (`AUDIT-PART-5-C.md`, finding 1, with links); the author did not read these papers.

### 32.4 Exact claims and delicate steps

*Claims.* Theorem 11, Lemma 27.1, Propositions 26.1 and 26.2, Corollary 26.3, Proposition 27.2, Lemma 29.2, Propositions 30.3 to 30.5, Lemmas 31.1 and 31.2. All proofs in this part are by hand. Only Proposition 30.4 and the last sentence of 30.8 depend on a program: they use the construction of Part 3, where some facts about integer matrices, (C1) to (C6), are checked by an exact computation (`configB.py` of Part 3; the first agent confirmed them with an independent exact program, `check_part3_C.py`).

*What is used from the other parts:* see the table at the beginning.

*Tests.* The following scripts are not a part of the proofs. They are in `checks/part-5`: those of the author in this folder itself, those of the first agent (names which begin with `check_p5`, `check_p6`, `check_v5`, and `check_part3_C.py`) in the folder `first-agent`, those of the second agent (names which begin with `p5`) in the folder `second-agent`. The programs of the three auditors are in `checks/part-5-audit-a`, `checks/part-5-audit-b` and `checks/part-5-audit-c`. The computations are exact (rational numbers, rational functions or numbers in $`ℚ(\sqrt2)`$), where nothing else is said.

* `check_example.py`: the example after Lemma 27.1.
* `check_identity.py`: Lemma 27.1 for $`927`$ random rational configurations, $`d=1,\dots,4`$, rotations and reflections.
* `check_E6.py`: Lemma 29.2 with arbitrary weights for all non-trivial resonant sextuples with $`|n_i|\le3`$ in $`d=2`$, and the identity (29.3) on a finite set of modes.
* `check_order8.py`: coefficients of order eight, by the brackets and by a recursion for tree diagrams.
* `formula8.py`: the formula in Proposition 26.1(i), from the iterated brackets, by computer algebra.
* `p5v2_grid.py` (with `p5_order8.py`): a second computation of this formula from the iterated brackets, by interpolation (Section 31).
* `check_lemma311.py` (with `p5_order8.py`): Lemma 31.1 against the iterated brackets, for $`95`$ random octets in $`d=1,2,3`$ with $`\nu`$ between $`1`$ and $`36`$.
* `check_chains.py`: the tables, the partial sums and $`S_1,S_2`$ in the proof of Lemma 31.2.
* `check_v5_lemma31.py`, `p5v3_lemma31.py`: the same two checks, written independently by the first and by the second agent; Lemma 31.1 for $`220`$ and for $`361`$ octets, also with different second moments.
* `p5v2_octets.py`: the coefficient in Lemma 31.2, from the iterated brackets, for $`119`$ random $`(𝖦,o,p,q)`$ in $`d=2,3,4`$.
* `check_slow6.py`: formula (30.10) for all resonant monomials of degree six with modes in $`\{-3,\dots,6\}`$, and the constants in (30.12).
* `p5v2_slow.py`: the reduction to the slow system (30.12), by numerical integration in floating point arithmetic.
* `check_actions.cpp`: numerical integration in floating point arithmetic of the cubic system with the $`15`$ modes which belong to the example (26.6), the six modes of the sextuple and the nine inner modes $`l=n_i+n_j-m_k`$, with $`\varepsilon=0.05`$ and $`\kappa\cdot J=0`$ at the time $`0`$. The averaged actions change by less than $`0.01\,\varepsilon^3`$. If one of the nine inner modes is removed, they change by $`0.27\,\varepsilon^3`$ to $`0.83\,\varepsilon^3`$, in agreement (up to $`3\%`$) with the pendulum which belongs to the missing term $`1/D_{c,k}`$.

*Delicate steps.*

1. *Lemma 27.1* needs both relations (27.1). The renumbering in the case of a reflection only permutes the nine terms.
2. *The truncation.* In the system for $`|n|\le N`$ the inner index $`l`$ must also be in $`B_N`$. So the cancellation is complete only for monomials whose indices are $`\le N/3`$. The other monomials, $`h_1^\sharp`$, contain at least two indices $`>N/15`$, and they are negligible, because $`s`$ is large (28.4).
3. *(28.4)* contains $`h_1^0`$, a function of the actions with coefficients which are possibly large (a power of $`N`$). It has no influence on the conservation laws used, because it commutes with $`Q=J^*\cdot J`$, and $`\{Q_1,h_1^0\}`$ is one order smaller.
4. *Lemma 29.2* is used for arbitrary real weights. The case of a common index needs the map $`\iota`$, not Lemma 27.1.
5. *$`E_6`$ contains all non-resonant monomials,* also those with a small divisor $`\Omega`$, because at the order $`\eta^2`$ nothing may be left. This is different from Section 20, where the monomials with $`|\Omega|<\frac12x^\rho`$ were estimated directly. The price is the estimate (29.5), where two or three small divisors occur; it is true because the weights are constant on clusters, and because of the algebraic form (29.4) of the coefficients.
6. *Case C2 in Lemma 29.3:* the same alternative of the dichotomy holds for both quadruples. Without this the product $`\frac1{\Omega_1\Omega_2}`$ could not be estimated.
7. *Harmonics of $`h_2`$ with six indices* are monomials times functions of the actions; only the harmonic matters for the brackets with functions of the actions.
8. *Step 2 in 30.4.* The function $`W_b`$ is a function of the variables $`z`$, not of $`v`$. In these variables only exact resonances occur, so Lemma 28.2 can be used, and no clusters are needed. The factor $`|q_1|^{2s+M}`$ is distributed as $`|q_1|^s|q_2|^s|q_3|^{2M}`$.
9. *Proposition 30.4.* The mass is constant on the affine space $`J^0+ℍ`$, and the derivative of the factor $`ℳ`$ is orthogonal to $`ℍ`$; so $`ℳP`$ acts like a multiple of $`P`$. The term $`Z_6`$ changes the function $`\frac12|p|^2`$ by $`O(\varepsilon_1)`$, which is much more than the size $`\varepsilon_1^2`$ of the resonant terms. This is harmless only because $`p_i`$ is defined by the exact energy surface $`\{h_i=𝖤\}`$, so that $`h_i(p_i)=𝖤`$ and $`\nabla h_i(p_i)=\mu_iv_i`$ are exact, and because (15.28) can be proved without (15.27) (item 4 in Step 3 of 30.7). All parameters of Part 3 are taken for $`\varepsilon_1=\varepsilon^2`$.
10. *Proposition 26.2.* Only (A1) is used in (i): then $`Z_4`$ is a function of the actions, but $`Z_6`$ may depend on the phases. The octets have no common index, so the brackets with $`Y_4'`$ and $`Z_4`$ do not contain them.
11. *Lemma 31.1.* A chain gives the same contribution for a trivial and for a non-trivial middle quadruple; here the numbers $`\frac13`$ and $`\frac16`$ of the two iterated brackets matter. The factor $`\frac1\nu`$ is needed, because the octets of Lemma 31.2 have two pairs of equal indices.
