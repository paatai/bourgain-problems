# Part 2. Longer times for all small data, times beyond all powers for entire data, and, for the class $`𝒫`$ of perturbations, the sharp exponential rate for data in a strip

*Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents audited it, each of them one part: the first one Theorems 4 and 5 with their corollaries and Sections 8 and 9, the second one Theorem 6, Corollary 6.1 and Section 10. They found no error in the theorems and their proofs, and their corrections are carried out here. The remark on an independent proof in Section 12 and the references to Part 3 were added after the audits. Theorem 4 and Corollary 4.1 are also proved, in the same way but with more details, in the paper `papers/p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.pdf` (Theorem 1 and Corollary 1.1 there). Line numbers in the audit reports refer to the version before the corrections (115328 bytes, sha256 `8095373b7a70ff7352dc7d952d6891290f00a7a35e28a48f76721431489442df`). The text is unrefereed, and no human has checked it.*

(Continuation of Part 1. "Part 1" means the text `NOTE.md`, *Actions of small solutions of perturbed cubic NLS on the circle*, together with the list of corrections to it; "Correction S-4", "Correction T-1" and so on refer to this list. "Part 3" means the continuation of the present text, which contains Theorem 7. From Part 1 the notation, Section 1, Lemma 2.1 and formulas (2.2), (2.4) are used, and Correction S-4. The proof of Theorem 6 follows Section 4 of Part 1 and is written out completely. The sections of this part have the numbers 7 to 13, its formulas the numbers (7.x), (8.x), (9.x), (10.x); numbers (0.x), (1.x), (2.x), (4.x) refer to Part 1. Corollary 4.1 belongs to Theorem 4, not to Section 4 of Part 1.)

**One text in three files.** GitHub does not show more than a certain number of formulas in one page. Therefore this text is divided. The three files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| 7. Results | this file |
| 8. Proof of Theorem 4 | this file |
| 9. Proof of Theorem 5 | [`NOTE-PART-2-2.md`](NOTE-PART-2-2.md) |
| 10. Proof of Theorem 6: 10.1 to 10.4 (the blocks, linear algebra, the perturbation, the slow system) | [`NOTE-PART-2-2.md`](NOTE-PART-2-2.md) |
| 10. Proof of Theorem 6: 10.5 to 10.10 (reduction, the Jacobi metric, the minimal curves, conclusion) | [`NOTE-PART-2-3.md`](NOTE-PART-2-3.md) |
| 11. What this does and does not settle | this file |
| 12. What is new and what is due to others | this file |
| 13. References (what was read) | this file |

**What is added to Part 1.** In Part 1 stability beyond the trivial time $`\varepsilon^{-4}`$ was proved for all $`H^1`$ data only by a compactness argument, without a rate (Theorem 2), and up to powers $`\varepsilon^{-M}`$, $`M>4`$, only for wide strips (Theorem 1). Now:

* Theorem 4 gives explicit times beyond $`\varepsilon^{-4}`$ for **all** small data (the powers of the logarithm are to be read with a small constant factor): $`\varepsilon^{-4}(\log\frac1\varepsilon)^{3}`$ in $`H^1`$ for the $`\ell^2`$ norm of the change of the actions; for the norm with the weight $`\langle n\rangle^2`$ the times are $`\varepsilon^{-4}(\log\frac1\varepsilon)^{6/7}`$ in $`H^1`$, $`\varepsilon^{-4}(\log\frac1\varepsilon)^{s-1/2}`$ in $`H^s`$, $`\varepsilon^{-4}\exp(c(\log\frac1\varepsilon)^{\beta/2})`$ for Gevrey data, and $`\varepsilon^{-4}\exp(c\sqrt{\log1/\varepsilon})`$ for data in a strip of any width $`a>0`$.
* Theorem 5 is a version of Theorem 1 which is uniform in the number of normal form steps. It gives explicit times beyond all powers of $`1/\varepsilon`$ for all entire data.
* Theorem 6 is an instability theorem. It shows that the exponential rate in Theorem 1 is sharp for the class of perturbations considered: the largest admissible power $`M_c(a)`$ for data in a strip of width $`a`$ satisfies $`\lim_{a\to\infty}\frac1a\log M_c(a)=1`$. (Part 1 gave $`ce^a\le M_c(a)\le Ce^{20a}`$.)

Theorems 4 and 5 hold for every perturbation $`F`$ in the class $`𝒫(C_0)`$, in particular for all local analytic nonlinearities (0.3), without parameters and without exclusion of resonant data. The perturbation in Theorem 6 belongs to the same class but is not local.

## 7. Results

Let $`H=H_\lambda+F`$ with $`\lambda\ne0`$ and $`F\in𝒫(C_0)`$, as in (0.1), (0.2), and $`I_n=|u_n|^2`$.

**Theorem 4.** *(a) (All data in $`H^1`$, all times.) For every $`\delta\in(0,1)`$ there are $`C,\varepsilon_0>0`$, depending only on $`\delta,\lambda,C_0`$, such that for every solution with $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$ and **every*** $`t\inℝ`$
```math
\Big(\sum_n|I_n(t)-I_n(0)|^2\Big)^{1/2}\le C\varepsilon^2\Big(\frac{\varepsilon^4|t|}{(\log\frac1\varepsilon)^{3}}+\varepsilon^{1-\delta}\Big),\qquad(7.1)
```
```math
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2\Big(\frac{\varepsilon^4|t|}{(\log\frac1\varepsilon)^{6/7}}+\varepsilon^{1-\delta}\Big).\qquad(7.2)
```

*(b) (Dependence on the decay of the data.) There are $`c,C,\varepsilon_0>0`$, depending only on $`\lambda,C_0`$, such that the following holds for every solution with $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$. Put*
```math
w(x)=\varepsilon^{-2}\sum_{|n|>x}\langle n\rangle^2I_n(0)\in[0,1],\qquad \ell=\log\tfrac1\varepsilon .
```
*Then*
```math
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2\big(w(c\ell)+\varepsilon^{2/9}\big)\qquad\text{for}\qquad|t|\le\frac{c\,\varepsilon^{-4}\sqrt{\ell}}{w(c\sqrt\ell)+w(c\ell)^{1/2}+\varepsilon^{1/9}} .\qquad(7.3)
```

**Corollary 4.1.** *Let $`K_0\ge1`$ and $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$. The numbers $`c,\delta,C,\varepsilon_0>0`$ depend only on $`\lambda,C_0,K_0`$ and on $`a`$, $`\beta`$, $`s`$, respectively.*

1. *(Strip of any width.) If $`|u_n(0)|\le K_0\varepsilon e^{-a|n|}`$, $`a>0`$, then*
```math
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}\qquad\text{for}\qquad|t|\le\varepsilon^{-4}\exp\big(c\sqrt{\log\tfrac1\varepsilon}\big).
```
2. *(Gevrey data.) If $`|u_n(0)|\le K_0\varepsilon e^{-a|n|^\beta}`$, $`a>0`$, $`0<\beta<1`$, then*
```math
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2e^{-c(\log1/\varepsilon)^{\beta}}\qquad\text{for}\qquad|t|\le\varepsilon^{-4}\exp\big(c(\log\tfrac1\varepsilon)^{\beta/2}\big).
```
3. *(Sobolev data.) If $`\|u(0)\|_s\le K_0\varepsilon`$, $`s>1`$, then*
```math
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2(\log\tfrac1\varepsilon)^{-2(s-1)}\qquad\text{for}\qquad|t|\le c\,\varepsilon^{-4}(\log\tfrac1\varepsilon)^{s-\frac12}.
```

Part (a) contains Theorem 2, with the full weight $`\langle n\rangle^2`$ and with an explicit rate: every $`S(\varepsilon)=o((\log\frac1\varepsilon)^{6/7})`$ is admissible there. The estimate (7.1) has content for $`\varepsilon^{-3-\delta}\lesssim|t|\lesssim\varepsilon^{-4}(\log\frac1\varepsilon)^3`$. For shorter times the trivial bound $`C\varepsilon^2(\varepsilon^2+\varepsilon^4|t|)`$ is better, for longer times the trivial bound $`C\varepsilon^2`$, which follows from $`\|u(t)\|_1\le2\varepsilon`$. In this window (7.1) improves the trivial bounds for all data. The same holds for (7.2) with the exponent $`\frac67`$ instead of $`3`$. In 3. the estimate (7.1) gives a longer time if $`s<\frac72`$, but only for the $`\ell^2`$ norm of the change of the actions. For $`s<\frac{19}{14}`$ also (7.2) gives a longer time, with $`o(\varepsilon^2)`$ instead of the rate in 3.

The second result concerns wide strips and entire data. It is a version of Theorem 1 in which no constant depends on the number $`N`$ of normal form steps; so $`N`$ may tend to infinity with $`1/\varepsilon`$. The price is a shorter time and a stronger lower bound for $`r_0`$: for fixed $`N`$ Theorem 1 is better. (For $`N=1`$ the time $`\varepsilon^{-3}`$ is trivial; the theorem goes beyond $`\varepsilon^{-4}`$ for $`N\ge3`$.)

**Theorem 5.** *There are $`C,\varepsilon_0>0`$, depending only on $`\lambda,C_0`$, with the following property. Let $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$. Let $`N`$ be an integer with $`1\le N\le\varepsilon^{-1/30}`$, put $`A=6\sqrt5N`$, let $`𝒥\subsetℤ`$ be a finite set with $`s\ge1`$ elements, and let $`r_0`$ be a number with*
```math
r_0\ge\varepsilon^{1/3},\qquad r_0\ge\varepsilon^{-2}\Big(\sum_{n\notin𝒥}I_n(0)^2\Big)^{1/2},\qquad A^sr_0\le\tfrac12 .\qquad(7.4)
```
*Then for all* $`|t|\le\varepsilon^{-N-2}`$
```math
\Big(\sum_n|I_n(t)-I_n(0)|^2\Big)^{1/2}\le6\,\varepsilon^2A^sr_0,\qquad\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2\big(w_{𝒥}A^sr_0+\tau_{𝒥}+\varepsilon^2\big),\qquad(7.5)
```
*where $`w_{𝒥}=\big(\sum_{n\in𝒥}\langle n\rangle^4\big)^{1/2}`$ and $`\tau_{𝒥}=\varepsilon^{-2}\sum_{n\notin𝒥}\langle n\rangle^2I_n(0)`$.*

**Corollary 5.1 (entire data: times beyond all powers).** *Let $`g_0>0`$, $`K_0\ge1`$, $`\delta\in(0,1)`$, and $`L_0=\max(5,\lceil1/\delta\rceil)`$. There is $`\varepsilon_0>0`$, depending only on $`\delta,g_0,K_0,\lambda,C_0`$, such that the following holds for every nondecreasing function $`g:[0,\infty)\to[g_0,\infty)`$. Let $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$ and*
```math
|u_n(0)|\le K_0\,\varepsilon\,e^{-|n|g(|n|)}\quad(n\inℤ),\qquad L=L_g(\varepsilon):=\max\big\{l\inℕ:\ 2l\,g(l)<\tfrac13\log\tfrac1\varepsilon\big\}\ \ge L_0 ,\qquad N=\Big\lfloor\tfrac1{14}e^{(1-\delta)g(L_g(\varepsilon))}\Big\rfloor\ge1 .
```
*Then*
```math
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le\varepsilon^{2+\delta/8}\qquad\text{for}\qquad|t|\le\varepsilon^{-N-2}.\qquad(7.6)
```

The condition $`L_g(\varepsilon)\ge L_0`$ means $`\varepsilon<\exp(-6L_0g(L_0))`$; so this condition depends on $`g`$ only through $`g(L_0)`$. The condition $`N\ge1`$ means $`g(L_g(\varepsilon))\ge(\log14)/(1-\delta)`$. If $`g(x)\to\infty`$, then $`N\to\infty`$ as $`\varepsilon\to0`$, so the time in (7.6) is longer than every power of $`1/\varepsilon`$.

*The corollary contains Corollary 1.2.* Let $`|u_n(0)|\le K_a\varepsilon e^{-a|n|}`$ for all $`a>0`$. Then $`\|u(0)\|_1\le C_*\varepsilon`$ with $`C_*=C_*(K_1)\ge1`$. We replace $`\varepsilon`$ by $`C_*\varepsilon`$, so that $`\|u(0)\|_1\le\varepsilon`$; this changes only constants, because $`M`$ in Corollary 1.2 is arbitrary and $`N\to\infty`$. Put $`\varphi(m)=\min\{m^2,\sup_{a>0}(am-\log K_a)\}`$ for $`m\ge1`$, fix $`g_0>0`$, and let $`g(x)=\max\{g_0,\inf_{m\ge\max(x,1)}\varphi(m)/m\}`$, $`K_0=\max(1,K_{g_0})`$. Then $`g`$ is nondecreasing, $`|u_n(0)|\le K_0\varepsilon e^{-|n|g(|n|)}`$, and $`g\to\infty`$, because $`\varphi(m)/m\ge\min(m,a-\frac1m\log K_a)`$ for every $`a`$.

*Examples* (for small $`\varepsilon`$ and $`\|u(0)\|_1\le\varepsilon`$; $`\delta>0`$ is arbitrary, $`c>0`$ depends on the other parameters):

* $`g\equiv a`$, i.e. $`|u_n(0)|\le K_0\varepsilon e^{-a|n|}`$, with $`e^{(1-\delta)a}\ge14`$: $`|t|\le\varepsilon^{-2-\lfloor e^{(1-\delta)a}/14\rfloor}`$, with one $`\varepsilon_0`$ for all these $`a<\log(1/\varepsilon)/(6L_0)`$. (For one fixed $`a`$ Corollary 1.1 gives a larger power; new is the uniformity in $`a`$.)
* $`|u_n(0)|\le\varepsilon(e+|n|)^{-b|n|}`$, $`b>0`$: $`|t|\le\exp\big((\log\frac1\varepsilon)^{1+(1-\delta)b}\big)`$.
* $`|u_n(0)|\le\varepsilon e^{-|n|^{1+\beta}}`$, $`\beta>0`$: $`|t|\le\exp\exp\big(c(\log\frac1\varepsilon)^{\beta/(1+\beta)}\big)`$.

The third example is the periodic analogue of Corollary 1.4 of Bambusi [B] (there the weighted norm of the data is only bounded, not small; see the remark in 9.6). New are the functions $`g`$ with $`g(k)=o(\log k)`$, and the second example for small $`b`$. (Remark 1.8 of [B] needs $`g(k)/\log k\to\infty`$. For Dirichlet conditions Theorem 1.1 of [B] can be applied directly to the second example if $`b`$ is large, with $`𝒥=\{1,\dots,n\}`$: for $`b>8`$ if $`\|u(0)\|_1`$ is comparable to $`\varepsilon`$ (then $`2b\,n\log n\approx\log\frac1\varepsilon`$), and for $`b>24`$ without this assumption (then $`\frac{2b}3n\log n\approx\log\frac1{\|u(0)\|_1}`$). It also gives a time $`\exp((\log\frac1\varepsilon)^{1+\mu})`$ with some $`\mu>0`$.)

**Corollary 5.2 (data near a subspace of finite dimension).** *For every $`s\ge1`$ there are $`C,\varepsilon_0>0`$, depending only on $`s,\lambda,C_0`$, such that for every $`𝒥\subsetℤ`$ with $`s`$ elements and all data with $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$,* $`\big(\sum_{n\notin𝒥}I_n(0)^2\big)^{1/2}\le\varepsilon^{7/3}`$
```math
\Big(\sum_n|I_n(t)-I_n(0)|^2\Big)^{1/2}\le C\varepsilon^{2+3/10}\qquad\text{for}\qquad|t|\le\exp\big(\varepsilon^{-1/(30s)}\big).
```

Corollary 5.2 is the known type of result (Bambusi, Pöschel); it is stated here only to show that Theorem 5 connects the finite dimensional theorem of Nekhoroshev, with a stability exponent proportional to $`1/s`$, with the powers $`\varepsilon^{-ce^a}`$ which are natural for data in a strip. The numbers $`\frac13,\frac1{30},\frac18,\frac29`$ are not optimized.

The third result concerns the instability for data in a strip and improves Theorem 3. Let $`M_c(a)`$ be the number defined before (0.6): the supremum of all $`M`$ such that for all $`F\in\bigcup_{C_0}𝒫(C_0)`$ and all data with $`\sum|u_n(0)|e^{a|n|}\le\varepsilon`$ the actions change by $`o(\varepsilon^2)`$ up to $`|t|\le\varepsilon^{-M}`$. Part 1 gives $`c\,e^a\le M_c(a)\le Ce^{20a}`$.

**Theorem 6 (the exponential rate of Theorem 1 is sharp in the class $`𝒫`$).** *Let $`\lambda\ne0`$ and $`\delta\in(0,1)`$. There are a number $`C_0`$ and one function $`F\in𝒫(C_0)`$, depending only on $`\lambda`$ and $`\delta`$, and numbers $`C_1,c_1>0`$ and $`\nu_1\inℕ`$, depending only on $`\delta`$, with the following property. For every $`a>0`$ there are $`M\le C_1e^{(1+\delta)a}`$, $`C(a)`$ and $`\varepsilon_0(a)>0`$ (the last two may also depend on $`\delta`$ and $`\lambda`$) such that for every $`0<\varepsilon\le\varepsilon_0(a)`$ there is a solution $`u(t)`$ of the system with the Hamiltonian $`H_\lambda+F`$ with*
```math
\sum_n|u_n(0)|\,e^{a|n|}\le C(a)\,\varepsilon\qquad\text{and}\qquad|u_{\nu_1}(T)|^2-|u_{\nu_1}(0)|^2\ge c_1\varepsilon^2\quad\text{for some }0< T\le\varepsilon^{-M}.\qquad(7.7)
```

**Corollary 6.1.** *$`\displaystyle\frac{e^a}{3\sqrt5}\le M_c(a)\le C_\delta\,e^{(1+\delta)a}`$ for all $`a>0`$ and $`\delta\in(0,1)`$, and therefore $`\displaystyle\lim_{a\to\infty}\frac{\log M_c(a)}a=1`$.*

The lower bound is Theorem 1 (with Correction S-9): if $`e^a>6\sqrt5`$, let $`N\ge1`$ be the largest integer with $`6\sqrt5N<e^a`$; then $`M_c(a)\ge2N+4\ge e^a/(3\sqrt5)`$. If $`e^a\le6\sqrt5`$, the bound is trivial: after one step of the normal form the actions move with speed $`O(\varepsilon^6)`$, so every $`M<4`$ is admissible, and $`4>2\ge e^a/(3\sqrt5)`$. For the upper bound we apply Theorem 6 with $`\varepsilon/C(a)`$ instead of $`\varepsilon`$: then $`\sum|u_n(0)|e^{a|n|}\le\varepsilon`$, the change of the action is $`\ge c_1C(a)^{-2}\varepsilon^2`$, and $`T\le(C(a)/\varepsilon)^M\le\varepsilon^{-M-\delta'}`$ for every $`\delta'>0`$ and small $`\varepsilon`$. So no $`M'>M`$ is admissible.

As in Theorem 3, the perturbation is explicit but not local, the profile $`u(0)/\varepsilon`$ depends on $`\varepsilon`$ (about $`(2r+11)m`$ modes are excited, $`m\sim\log\frac1\varepsilon`$, $`r=\lceil9/\delta\rceil`$), and what is refuted is stability *uniformly on the class of data*. See Corrections T-1 and T-14.

---

## 8. Proof of Theorem 4

### 8.1 Setting

We use Section 1 of Part 1 with $`N=1`$: $`u=\Phi(\varepsilon v)`$, $`\eta=\varepsilon^2`$, $`J_n=|v_n|^2`$, $`\|v(t)\|_1\le3`$ for all $`t\inℝ`$, Hamiltonian
```math
\Lambda+\eta h+\eta^4R_\varepsilon,\qquad h=h_0+\eta h_1+\eta^2h_2,\qquad h_0=\lambdaℳ^2-\tfrac\lambda2\sum J_n^2 ,
```
$`h_1=Z_6\in𝒫_3`$, $`h_2=Z_8\in𝒫_4`$ resonant, $`|R_\varepsilon|+\|X_{R_\varepsilon}\|_1\le C`$ on $`\{\|v\|_1\le4\}`$. The proof of (1.9), applied between two times $`s,t`$, gives
```math
\big||J(t)|^2-|J(s)|^2\big|\le C(\eta+|t-s|\eta^3). \qquad(8.1)
```
Constants $`C,C_1,\dots`$ depend only on $`\lambda,C_0`$, unless something else is said. $`|\cdot|`$ is the norm of $`\ell^2(ℤ)`$. We take $`t\ge0`$; the case $`t\le0`$ is the same.

**The harmonics of $`h_1`$.** Let $`\kappa\ne0`$ be a harmonic of a resonant monomial $`v_{n_1}v_{n_2}v_{n_3}\bar v_{m_1}\bar v_{m_2}\bar v_{m_3}`$. Then no $`n_i`$ equals an $`m_j`$: otherwise the other four indices satisfy $`n+n'=m+m'`$, $`n^2+n'^2=m^2+m'^2`$, so $`\{n,n'\}=\{m,m'\}`$ and $`\kappa=0`$. Hence $`|\kappa|_1=6`$, and $`\kappa`$ determines the monomial up to the order of the factors. So $`h_1=h_1^0(J)+\sum_{\kappa\inℛ_6\setminus0}h_1^\kappa`$, where $`h_1^\kappa`$ is a constant (bounded by $`C`$) times one monomial. Its six indices are called *the indices of* $`\kappa`$ (with multiplicity). We always order them such that $`|q_1|\ge|q_2|\ge\dots\ge|q_6|`$. For $`x\ge0`$ and $`L\ge1`$ let
```math
m_x(v)=\sum_{|n|>x}|v_n|^2,\qquad\theta_L(v)=\sum_{\kappa\inℛ_6\setminus0,\ |q_1|>L}|h_1^\kappa(v)| .
```

**Lemma 8.1 (high harmonics).** *(i) Let $`\kappa\inℛ_6\setminus0`$ and $`x=|q_1|`$. Then $`x\ge1`$, and either $`|q_3|\ge x/8`$, or $`|q_2|>x/2`$ and $`|q_4|>0.24\sqrt x`$.*

*(ii) For $`\|v\|_1\le3`$ and all $`L\ge1`$,* $`B\ge1`$
```math
\theta_L(v)\le C\Big(m_{L/2}(v)\,m_{\sqrt L/5}(v)+m_{L/8}(v)^{3/2}\Big)\le CL^{-3},\qquad\sum_{\kappa:\ |q_1|>B}\langle q_1\rangle^2|h_1^\kappa(v)|\le\frac CB .\qquad(8.2)
```

*Proof.* (i) We have $`\sum\pm q_i=0`$ and $`\sum\pm q_i^2=0`$ with the same three signs $`+`$ and three signs $`-`$. Let $`b=|q_3|<x/8`$. If $`q_1,q_2`$ had the same sign in these relations, then $`x^2\le q_1^2+q_2^2\le3b^2<x^2`$, a contradiction. So the signs are opposite, and $`\alpha=q_1-q_2`$, $`\beta=q_1^2-q_2^2`$ satisfy $`|\alpha|\le4b<x/2`$, $`|\beta|\le2b^2`$, and $`\alpha\ne0`$ because no index cancels. In particular $`|q_2|>x/2`$. From $`2q_1=\alpha+\beta/\alpha`$ we get $`2x\le|\alpha|+2b^2/|\alpha|`$. With $`|\alpha|<x/2`$ this gives $`|\alpha|<4b^2/(3x)<b/6`$, and with $`|\alpha|\ge1`$ it gives $`b^2>\frac34x`$. Finally $`b\le|\alpha|+|q_4|+|q_5|+|q_6|\le\frac b6+3|q_4|`$, so $`|q_4|\ge\frac5{18}b>0.24\sqrt x`$.

(ii) *If four of the six indices and all signs are fixed, there are at most two possibilities for the other two $`(p,q)`$:* if $`p,q`$ have opposite signs, then $`p-q\neq0`$ and $`p^2-q^2`$ are given; if they have equal signs, $`p+q`$ and $`p^2+q^2`$ are given. We also use $`\sum_n|v_n|\le C\|v\|_1\le C`$ and $`|h_1^\kappa|\le C\prod|v_{q_i}|`$.

First let $`|q_3|\ge x/8`$. For $`|q_1|>L`$ all of $`|q_1|,|q_2|,|q_3|`$ are $`>L/8`$. For fixed $`q_4,q_5,q_6`$ (and signs) each of $`q_1,q_2,q_3`$ determines the other two up to two possibilities. So the sum of $`|v_{q_1}v_{q_2}v_{q_3}|`$ over these triples is at most $`\sup_{|n|>L/8}|v_n|\cdot\frac12\sum(|v_{q_1}|^2+|v_{q_2}|^2)\le2m_{L/8}^{1/2}m_{L/8}`$. Then we sum over $`q_4,q_5,q_6`$.

Now let $`|q_2|>x/2`$ and $`|q_4|>0.24\sqrt x`$, so that for $`|q_1|>L`$ we have $`|q_1|,|q_2|>L/2`$ and $`|q_3|,|q_4|>\sqrt L/5`$. For fixed $`q_5,q_6`$ the pair $`(q_1,q_2)`$ determines $`(q_3,q_4)`$ up to two possibilities, and conversely. By the Cauchy–Schwarz inequality the sum of $`|v_{q_1}v_{q_2}|\,|v_{q_3}v_{q_4}|`$ over these quadruples is at most $`2m_{L/2}\,m_{\sqrt L/5}`$. Then we sum over $`q_5,q_6`$. This proves the first inequality in (8.2), and the second one follows from $`m_x\le9x^{-2}`$.

For the last claim let $`c_n=\langle n\rangle|v_n|`$, $`\sum c_n^2\le9`$. Since $`\langle q_1\rangle\le C\langle q_2\rangle`$ in both cases, $`\langle q_1\rangle^2|v_{q_1}v_{q_2}|\le Cc_{q_1}c_{q_2}`$. In the first case $`\sup_{|n|>B/8}|v_n|\le C/B`$, and $`\sum c_{q_1}c_{q_2}\le C`$ over the triples as above. In the second case the sum of $`c_{q_1}c_{q_2}|v_{q_3}v_{q_4}|`$ over the quadruples is at most $`2\sum c_n^2\cdot m_{\sqrt B/5}\le C/B`$. $`\square`$

*Remark.* For general $`F\in𝒫(C_0)`$ the exponent $`3`$ is optimal for a bound of $`\theta_L`$ by a power of $`L`$ which is uniform on the ball of $`H^1`$: the sextuples $`(-x,0,0)\leftrightarrow(-(x-1),-(p+1),p)`$ with $`x=p^2+p+1`$ are resonant, and there are $`F`$ for which their coefficients in $`h_1`$ are bounded below. (For $`F=0`$ all $`h_1^\kappa`$ vanish.) In the first case of (i), $`|q_3|\ge x/8`$, also $`b:=|q_4|\ge x/48`$; this is used only in a comment in Section 11. *Proof:* if $`q_1,q_2,q_3`$ have the same sign in the relations, then $`x^2\le3b^2`$. Otherwise the relations have the form $`p=q+q'+s`$, $`p^2=q^2+q'^2+\beta`$ with $`\{p,q,q'\}=\{q_1,q_2,q_3\}`$, $`|s|\le3b`$ and $`|\beta|\le2b^2`$, so $`|(q+s)(q'+s)|=\frac12|\beta+s^2|\le\frac{11}2b^2`$. If $`b<x/48`$, both factors have modulus at least $`\frac x8-\frac x{16}=\frac x{16}`$, and therefore $`b\ge x/38`$, a contradiction.

### 8.2 The geometric lemma and the iteration

**Lemma 8.2 (a point adapted to $`J`$).** *Let $`A=6\sqrt5`$. Let $`J\in\ell^2(ℤ)`$ be real, $`L\ge1`$ an integer, $`r_0>0`$. There are $`J^*\in\ell^2(ℤ)`$ with $`J^*_n=J_n`$ for $`|n|>L`$, $`|J^*|\le|J|`$, and $`r\in[r_0,A^{2L+1}r_0]`$ such that $`|J-J^*|\le r`$ and for every $`\kappa\inℛ_6`$ with support in* $`[-L,L]`$
```math
\text{either}\quad\kappa\cdot J^*=0\quad\text{or}\quad|\kappa\cdot J^*|>12r .
```

*Proof.* This is Lemma 2.1; now all vectors $`\kappa`$ are supported in $`[-L,L]`$ and we start with $`J^{(0)}=J`$. In detail: we construct $`J^{(i)}`$, $`r^{(i)}`$ and subspaces $`S_i\subsetℝ^{[-L,L]}`$, $`\dim S_i=i`$, $`J^{(i)}\perp S_i`$, $`|J-J^{(i)}|\le r^{(i)}`$, starting with $`J^{(0)}=J`$, $`S_0=0`$, $`r^{(0)}=r_0`$. If the alternative fails for $`(J^{(i)},r^{(i)})`$, there is $`\kappa\inℛ_6`$ supported in $`[-L,L]`$ with $`0<|\kappa\cdot J^{(i)}|\le12r^{(i)}`$. Then $`\kappa\notin S_i`$. Let $`\kappa''\ne0`$ be the component of $`\kappa`$ orthogonal to $`S_i`$, $`d_{i+1}=|\kappa''|\le6`$, $`S_{i+1}=S_i\oplusℝ\kappa''`$, $`J^{(i+1)}=J^{(i)}-|\kappa''|^{-2}(\kappa''\cdot J^{(i)})\kappa''`$. As $`\kappa''\cdot J^{(i)}=\kappa\cdot J^{(i)}`$, we get $`|J^{(i+1)}-J^{(i)}|\le12r^{(i)}/d_{i+1}`$. The differences $`J^{(i+1)}-J^{(i)}`$ are pairwise orthogonal, so $`(r^{(i+1)})^2:=(r^{(i)})^2(1+144/d_{i+1}^2)\le180\,(r^{(i)})^2/d_{i+1}^2`$ is admissible. Thus $`r^{(i)}\le A^ir_0/(d_1\cdots d_i)`$ with $`A^2=180`$, and $`d_1\cdots d_i\ge1`$ as the square root of a Gram determinant of $`i`$ linearly independent integer vectors. Since $`\dim S_i=i`$, the construction stops after at most $`2L+1`$ steps, and $`|J^{(i)}|\le|J|`$, since $`J^{(i)}`$ is the orthogonal projection of $`J`$ onto $`S_i^\perp`$. $`\square`$

**Proposition 8.3.** *There are $`C_1,C_2\ge1`$ and $`\varepsilon_0>0`$ such that for every solution with $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$, every integer $`L\ge1`$, every $`r_0\ge C_1\eta^{1/2}`$ with $`A^{2L+1}r_0\le1`$ and all* $`t\ge0`$
```math
|J(t)-J(0)|\ \le\ C_2\int_0^t\Big(\eta^2\,\theta_L(v(\tau))+\frac{\eta^3}{r_0^2}\Big)d\tau+3A^{2L+1}r_0 . \qquad(8.3)
```

*Proof.* *One step.* Let $`s\ge0`$, and let $`J^*,r`$ be given by Lemma 8.2 for $`J=J(v(s))`$. Put
```math
𝒰=\{v\in H^1:\|v\|_1<4,\ |J(v)-J^*|<\tfrac32r\},\qquad𝒩=\{\kappa\inℛ_6:|\kappa\cdot J^*|>12r\}.
```
($`𝒩`$ also contains $`\kappa`$ with indices outside $`[-L,L]`$.) For $`\kappa\in𝒩`$ and $`v\in𝒰`$ we have $`|\kappa\cdot(J(v)-J^*)|\le6\cdot\frac32r<\frac34|\kappa\cdot J^*|`$, hence
```math
|\kappa\cdot J(v)|\ge\tfrac14|\kappa\cdot J^*|\ge3r,\qquad\rho_\kappa(v):=\frac{\kappa\cdot J^*}{\kappa\cdot J(v)}\in[\tfrac47,4]. \qquad(8.4)
```
Let $`Q(v)=J^*\cdot J(v)=\sum_nJ^*_nJ_n`$ and $`Q_1=-\frac1\lambda\sum_{\kappa\in𝒩}\rho_\kappa h_1^\kappa`$. By (2.4), $`\{h_1^\kappa,h_0\}=-i\lambda(\kappa\cdot J)h_1^\kappa`$ and $`\{Q,h_1^\kappa\}=-i(\kappa\cdot J^*)h_1^\kappa`$, while $`h_0,Q,\rho_\kappa`$ are functions of $`J`$ and commute. So
```math
\{Q,h_1\}+\{Q_1,h_0\}=-i\sum_{\kappa\inℛ_6\setminus𝒩}(\kappa\cdot J^*)\,h_1^\kappa=:ℰ_{\rm high}(v). \qquad(8.5)
```
In $`ℰ_{\rm high}`$ the harmonic $`\kappa=0`$ and the harmonics supported in $`[-L,L]`$ do not occur, because $`\kappa\cdot J^*=0`$ for them (for $`\kappa\ne0`$ by Lemma 8.2). For the others $`|\kappa\cdot J^*|\le12r`$. Hence
```math
|ℰ_{\rm high}(v)|\le12\,r\,\theta_L(v). \qquad(8.6)
```
Next, $`|Q_1|\le C`$ by (1.1), since the coefficients of the monomials are bounded. The derivative of the coefficient is $`\partial_{\bar v_l}\rho_\kappa=-\rho_\kappa\kappa_lv_l/(\kappa\cdot J)`$, bounded by $`C|\kappa_lv_l|/r`$; with the estimate (2.2) we get $`\|X_{Q_1}\|_1\le C/r`$ (note $`r\le1`$). $`Q_1`$ is real analytic on $`𝒰`$ and invariant under the flow of $`\Lambda`$ (Correction S-4 in CORRECTIONS.md applies, with $`𝒩`$ and (8.4) instead of $`ℛ^*`$ and (2.1)). Also $`\|X_Q\|_1\le C`$. By (1.7), along the solution, as long as it is in $`𝒰`$,
```math
\frac d{dt}(Q+\eta Q_1)=\eta^2ℰ_{\rm high}+\eta^3\big(\{Q,h_2\}+\{Q_1,h_1\}\big)+\eta^4\{Q_1,h_2\}+\eta^4\{Q+\eta Q_1,R_\varepsilon\}=\eta^2ℰ_{\rm high}+O(\eta^3/r).
```
Together with (8.1) and $`|J-J^*|^2=|J|^2-2Q+|J^*|^2`$ we obtain, as long as $`v(\tau)\in𝒰`$ for $`s\le\tau\le t`$,
```math
|J(t)-J^*|^2\le r^2+C_3\eta+C_3\frac{\eta^3(t-s)}r+24\,r\,\eta^2\int_s^t\theta_L(v(\tau))d\tau. \qquad(8.7)
```
We may assume $`C_3\ge1`$. Put $`\omega=24\eta^2\theta_L(v)+C_3\eta^3r_0^{-2}`$; along the solution this is a continuous function of the time, because by (8.2), applied with large $`L`$, the series $`\theta_L`$ converges uniformly on $`\{\|v\|_1\le3\}`$. As $`1\ge r\ge r_0`$, the last two terms of (8.7) are at most $`r\int_s^t\omega`$. Let $`C_1=2C_3^{1/2}`$, so that $`C_3\eta\le\frac14r_0^2\le\frac14r^2`$. As long as $`\int_s^t\omega\le\frac r2`$, (8.7) gives $`|J(t)-J^*|^2\le\frac74r^2<\frac94r^2`$. By continuity the solution stays in $`𝒰`$ during this time, and
```math
|J(t)-J(s)|\le|J(t)-J^*|+|J^*-J(s)|\le\tfrac52r. \qquad(8.8)
```

*Many steps.* Let $`s_0=0`$, and given $`s_i`$ let $`r_i`$ be the number $`r`$ of the step which starts at $`s=s_i`$, and $`s_{i+1}>s_i`$ the time with $`\int_{s_i}^{s_{i+1}}\omega=\frac12r_i`$; it exists, because $`\omega\ge C_3\eta^3r_0^{-2}>0`$. Since $`\omega`$ is bounded and $`r_i\ge r_0`$, there are only finitely many $`s_i`$ in $`[0,t]`$; let $`s_m`$ be the last one. (8.8) gives
```math
|J(t)-J(0)|\le\sum_{i< m}\tfrac52r_i+\tfrac52r_m\le5\int_0^{t}\omega\,d\tau+\tfrac52A^{2L+1}r_0.
```
This is (8.3) with $`C_2=\max(120,5C_3)`$. $`\square`$

*Remark.* The point of the proof is that the force of a high harmonic $`\kappa\notin𝒩`$ enters (8.7) only with the factor $`\kappa\cdot J^*`$, $`|\kappa\cdot J^*|\le12r`$; the part with the factor $`\kappa\cdot J`$ is absorbed by the conservation of the energy (8.1). So in the sum over the steps the factor $`A^{2L+1}`$ does not multiply this force.

### 8.3 Proof of Theorem 4(a)

In this proof $`C`$ may depend on $`\delta`$. Let $`\delta'\in(0,1)`$, $`L=\lfloor\delta'\log(1/\eta)/(8\log A)\rfloor-1`$ and $`r_0=C_1\eta^{1/2}L^{3/2}`$. Then $`A^{2L+1}\le\eta^{-\delta'/4}`$ and $`A^{2L+1}r_0\le C\eta^{1/2-\delta'/4}(\log\frac1\eta)^{3/2}\le C\eta^{(1-\delta')/2}`$. For small $`\varepsilon`$ the hypotheses $`L\ge1`$, $`r_0\ge C_1\eta^{1/2}`$ and $`A^{2L+1}r_0\le1`$ of Proposition 8.3 hold. By (8.2), $`\eta^2\theta_L+\eta^3r_0^{-2}\le C\eta^2L^{-3}`$ for all times. So (8.3) gives
```math
|J(t)-J(0)|\le C\frac{\eta^2t}{(\log\frac1\eta)^3}+C\eta^{(1-\delta')/2}.\qquad(8.9)
```
By (1.6), i.e. $`\sum\langle n\rangle^2|\varepsilon^{-2}|u_n|^2-J_n|\le C\varepsilon^2`$ at the times $`0`$ and $`t`$, (8.9) with $`\delta'=\delta`$ gives (7.1).

*The weighted norm.* Since $`\{J_n,h_0\}=0`$, (1.7) gives $`\frac d{dt}J_n=\eta^2\{J_n,h_1\}+\eta^3\{J_n,h_2\}+\eta^4\{J_n,R_\varepsilon\}`$. For every $`G`$ with $`\|X_G(v)\|_1\le C`$ we have $`\sum_n\langle n\rangle^2|\{J_n,G\}(v)|\le2\|v\|_1\|X_G(v)\|_1\le C`$. Further $`|\{J_n,h_1\}|\le\sum_\kappa|\kappa_n||h_1^\kappa|`$, and $`\kappa_n\ne0`$ implies $`|n|\le|q_1|`$. So (8.2) gives $`\sum_{|n|>B}\langle n\rangle^2|\{J_n,h_1\}(v)|\le6\sum_{|q_1|>B}\langle q_1\rangle^2|h_1^\kappa(v)|\le C/B`$ and
```math
\sum_{|n|>B}\langle n\rangle^2|J_n(t)-J_n(0)|\le C\eta^2t\,(B^{-1}+\eta)\qquad(B\ge1).
```
For $`|n|\le B`$ we use $`\sum_{|n|\le B}\langle n\rangle^2|J_n(t)-J_n(0)|\le CB^{5/2}|J(t)-J(0)|`$ and (8.9) with some $`\delta'<\delta`$. With $`B=(\log\frac1\eta)^{6/7}`$, i.e. $`B^{5/2}(\log\frac1\eta)^{-3}=B^{-1}`$, we obtain
```math
\sum_n\langle n\rangle^2|J_n(t)-J_n(0)|\le C\frac{\eta^2t}{(\log\frac1\eta)^{6/7}}+C\eta^{(1-\delta)/2}
```
for small $`\varepsilon`$, and (7.2) follows with (1.6). $`\square`$

### 8.4 Proof of Theorem 4(b)

Let $`L=\lfloor\log(1/\eta)/(16\log A)\rfloor-1`$ and $`r_0=\eta^{1/4}`$. Then $`A^{2L+1}r_0\le\eta^{1/8}`$, and for small $`\varepsilon`$ Proposition 8.3 can be applied; moreover $`L\ge25`$. With $`D(t)=\sup_{0\le\tau\le t}|J(\tau)-J(0)|`$ we get
```math
D(t)\le C_2\eta^2\int_0^t\theta_L(v(\tau))d\tau+C_2\eta^{5/2}t+3\eta^{1/8}.\qquad(8.10)
```

*The tails.* Put $`P=w(L/8)+\eta^{1/9}`$ and $`S=w(\sqrt L/5)+P^{1/2}`$; so $`\eta^{1/9}\le P\le2`$ and $`P\le2S`$. By (1.6) $`\sum_{|n|>x}\langle n\rangle^2J_n(0)\le w(x)+C\eta`$. Hence $`m_{L/8}(v(0))\le CL^{-2}P`$ and $`m_{\sqrt L/5}(v(0))\le CL^{-1}S`$. The mass $`ℳ(v)=\sum J_n`$ is conserved exactly. Therefore, for $`0\le\tau\le t`$ and $`x\ge1`$,
```math
m_x(v(\tau))=m_x(v(0))-\sum_{|n|\le x}\big(J_n(\tau)-J_n(0)\big)\le m_x(v(0))+(2x+1)^{1/2}D(t).\qquad(8.11)
```
Let $`t`$ be such that $`D(t)\le4L^{-5/2}P`$. Then (8.11) gives $`m_{L/8}(v(\tau))\le CL^{-2}P`$ and $`m_{\sqrt L/5}(v(\tau))\le C(L^{-1}S+L^{1/4}L^{-5/2}P)\le CL^{-1}S`$, and with (8.2)
```math
\theta_L(v(\tau))\le Cm_{L/8}\big(m_{\sqrt L/5}+m_{L/8}^{1/2}\big)\le C_4L^{-3}PS\qquad(0\le\tau\le t).
```
Let also $`t\le t_1:=(C_2C_4)^{-1}\eta^{-2}L^{1/2}S^{-1}`$. Then the first term on the right side of (8.10) is at most $`L^{-5/2}P`$. The second one is at most $`C\eta^{1/2}L^{1/2}S^{-1}\le C\eta^{1/2-1/18}L^{1/2}`$, since $`S\ge\eta^{1/18}`$, and the third one is $`3\eta^{1/8}`$. As $`P\ge\eta^{1/9}`$, the last two terms are together at most $`L^{-5/2}P`$ for small $`\varepsilon`$. So $`D(t)\le2L^{-5/2}P`$. Since $`D`$ is continuous and $`D(0)=0`$, we have proved
```math
|J(t)-J(0)|\le2L^{-5/2}P\qquad\text{for all }0\le t\le t_1.
```

*The weighted sum.* It follows that $`\sum_{|n|\le L/8}\langle n\rangle^2|J_n(t)-J_n(0)|\le CL^{5/2}D(t)\le CP`$. By (1.8) with $`N=1`$, $`|\Lambda(v(t))-\Lambda(v(0))|\le C\eta^4t\le C\eta`$, and $`ℳ`$ is conserved. So
```math
\sum_{|n|>L/8}\langle n\rangle^2J_n(t)\le\sum_{|n|>L/8}\langle n\rangle^2J_n(0)+C\eta+CP\le CP,
```
and altogether $`\sum_n\langle n\rangle^2|J_n(t)-J_n(0)|\le CP`$ for $`0\le t\le t_1`$. By (1.6) the same estimate holds for $`\varepsilon^{-2}I_n`$. Finally $`L\ge c'\log\frac1\varepsilon`$, so that $`L/8\ge c\ell`$ and $`\sqrt L/5\ge c\sqrt\ell`$ for a small absolute constant $`c`$; since $`w`$ is nonincreasing, $`P\le w(c\ell)+\varepsilon^{2/9}`$ and $`S\le w(c\sqrt\ell)+w(c\ell)^{1/2}+\varepsilon^{1/9}`$. This is (7.3). $`\square`$

*Proof of Corollary 4.1.* If $`|u_n(0)|\le K_0\varepsilon e^{-a|n|^\beta}`$ with $`0<\beta\le1`$, then $`w(x)\le C e^{-a x^\beta}`$ for $`x\ge0`$, with $`C`$ depending on $`a,\beta,K_0`$. For $`\beta=1`$ the denominator in (7.3) is at most $`Ce^{-c'\sqrt\ell}`$ and $`w(c\ell)\le C\varepsilon^{ac}`$. For $`\beta<1`$ the denominator is at most $`Ce^{-c'\ell^{\beta/2}}`$ and $`w(c\ell)\le Ce^{-c'\ell^\beta}`$. If $`\|u(0)\|_s\le K_0\varepsilon`$, then $`w(x)\le K_0^2x^{-2(s-1)}`$, so the denominator is at most $`C\ell^{-(s-1)}`$. The claims follow after a small change of the constants. $`\square`$

---

*Section 9 (proof of Theorem 5) and Sections 10.1 to 10.4 are in [`NOTE-PART-2-2.md`](NOTE-PART-2-2.md), Sections 10.5 to 10.10 (end of the proof of Theorem 6) in [`NOTE-PART-2-3.md`](NOTE-PART-2-3.md).*

---

## 11. What this does and does not settle

**Settled** (all small data of the class in question, no parameters, no exclusion of resonant data; items 1 to 3 for every $`F`$ in the class $`𝒫(C_0)`$, in particular for all local analytic nonlinearities $`\varphi(|u|^2)u`$ of (0.3)):

1. The trivial time $`\varepsilon^{-4}`$ is not the true time scale, for any data. For $`H^1`$ data the actions need at least the time $`c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{3}`$ to change by an amount comparable to $`\varepsilon^2`$ in $`\ell^2`$, and at least $`c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{6/7}`$ in the norm $`\sum\langle n\rangle^2|\cdot|`$ (Theorem 4(a), a quantitative version of Theorem 2). The estimates (7.1) and (7.2) say more than the trivial bounds for $`\varepsilon^{-3-\delta}\lesssim|t|\lesssim\varepsilon^{-4}(\log\frac1\varepsilon)^3`$ and for $`\varepsilon^{-3-\delta}\lesssim|t|\lesssim\varepsilon^{-4}(\log\frac1\varepsilon)^{6/7}`$, respectively; see the text after Corollary 4.1.
2. For data in $`H^s`$ the power of the logarithm grows with $`s`$. For Gevrey data and for data analytic in a strip of any width $`a>0`$ the gain over $`\varepsilon^{-4}`$ is larger than every power of $`\log\frac1\varepsilon`$ (Theorem 4(b), Corollary 4.1).
3. For entire data the time of stability is longer than all powers of $`1/\varepsilon`$, with an explicit rate given by the decay (Corollary 5.1). This goes beyond Theorem 1, and it holds in particular for all local nonlinearities.
4. For data in a strip of width $`a`$ the power $`M_c(a)`$ of $`\frac1\varepsilon`$, up to which stability holds uniformly for the class of data and for all perturbations of the class $`𝒫`$, grows exponentially with the exact rate $`1`$: $`\log M_c(a)=a(1+o(1))`$ as $`a\to\infty`$ (Theorem 1 and Theorem 6). So the statement of Theorem 1 cannot be improved in its exponential rate as long as only the properties of the class $`𝒫`$ are used.

**Not settled.**

1. *A fixed power $`M>4`$ for all strips, for Gevrey data or for Sobolev data.* The times in Corollary 4.1 are shorter than $`\varepsilon^{-4-\delta}`$ for every $`\delta>0`$. In the class $`𝒫`$ no $`M>4`$ is admissible for every $`a>0`$, none for Gevrey data and none for Sobolev data; this is proved in Part 3 (Theorem 7, Corollaries 7.1 and 7.2). For local nonlinearities the question is open. (For $`\varphi(z)=O(z^3)`$ in (0.3), i.e. without a quintic term, the power $`6`$ is possible for all these data: see now `NOTE-PART-5.md`, Theorem 11. With a quintic term the question remains open.) In terms of the number $`M_c(a)`$ of Part 1, Theorem 4 does not improve the bound $`M_c(a)\ge4`$ (Correction S-9) for narrow strips. This is the statement which now replaces item 2 of "Not settled" in Section 5 of Part 1: *for $`a\le\log(6\sqrt5)`$ and for data in $`H^s`$ we can prove stability only for the times of Theorem 4, not up to $`\varepsilon^{-M}`$ for any $`M>4`$.*

   The obstacle in our proof is the interaction of the tail with the geometric part. The number of modes which Lemma 8.2 can treat is at most a small multiple of $`\log\frac1\varepsilon`$, since each dimension costs a constant factor. For small $`a`$ there are many more modes with $`J_n\ge\varepsilon`$, and by Lemma 8.1 the only general bound for the relative speed with which they exchange mass (the speed divided by $`|v_{q_1}v_{q_2}|`$) is of the form $`\eta^2|v_{q_3}v_{q_4}|`$ with $`|q_3|\ge|q_4|\gtrsim\sqrt{|q_1|}`$ (in the first case of Lemma 8.1(i) even with $`|q_4|\ge|q_1|/48`$, see the remark after the lemma). Part 3 shows that this obstacle is real in the class $`𝒫`$: there solutions are constructed in which the number of excited modes is proportional to $`\log\frac1\varepsilon`$ and one action changes by $`c\,\varepsilon^2`$ within the time $`\varepsilon^{-4}`$ times a factor which depends on the decay of the data (Theorem 7).
2. *Local nonlinearities.* Theorems 1, 2, 4 and 5 hold for them. Whether the instability of Theorems 3 and 6 occurs for a local nonlinearity remains open. The perturbation in Theorem 6 is an explicit series of resonant monomials (10.6), composed with the normal form map of the cubic NLS; it is translation and gauge invariant, but not local.
3. *Narrow strips.* Theorem 6 says nothing new for small $`a`$: it only gives an upper bound for $`M_c(a)`$ which does not depend on $`a`$ for $`a\le1`$. By Corollary 7.2 in Part 3 $`4\le M_c(a)\le4+71000\,a`$ for $`0<a\le10^{-6}`$; we do not know whether $`M_c(a)>4`$ for small $`a`$. *A fixed analytic profile.* The unstable data of Theorem 6 depend on $`\varepsilon`$ not only through a factor (Correction T-1). (For data $`\varepsilon v_0`$ with one fixed profile $`v_0`$ see now `NOTE-PART-4-3.md`, Theorems 9 and 9′.)
4. The exponents $`3`$, $`\frac67`$, $`s-\frac12`$, $`\frac\beta2`$ of $`\log\frac1\varepsilon`$, the numbers $`\frac13`$, $`\frac1{30}`$ and the constants are not claimed to be optimal. Only the weight $`\langle n\rangle^2`$ is considered, no higher Sobolev or analytic norms.

**What is trivial.** Times $`|t|\ll\varepsilon^{-4}`$: after one step of the normal form with respect to $`\Lambda`$ the actions move with speed $`O(\varepsilon^6)`$ (Section 0.1).

## 12. What is new and what is due to others

*Due to others.* The question (Bourgain; Pöschel, Remark 3 in [P]); the normal form with respect to $`\Lambda`$; the mechanism that convexity (the energy) and an approximate integral $`J^*\cdot J`$ confine the actions near resonant points (Lochak, Niederman, Pöschel); exponentially long times near finite dimensional subspaces (Bambusi [B], Pöschel [P]) and times beyond all powers for data with $`\sum_ke^{\beta k^\alpha}|u_k|^2<\infty`$, $`\alpha>1`$ ([B], Corollary 1.4, Dirichlet conditions; Remark 1.8 there says that an analogue could be proved for the weights $`e^{kg(k)}`$ with $`g(k)/\log k\to\infty`$); optimizing the number of normal form steps as a function of $`\varepsilon`$ (Nekhoroshev); rational normal forms (Bernier–Faou–Grébert [BFG]) as an algebraic tool. For Theorem 6, as for Theorem 3, the variational method is not new, and instability in the presence of about $`\log\frac1\varepsilon`$ degrees of freedom was known in finite dimension:

* *Drifting orbits by minimization of an action.* This approach goes back to Bessi [Be1], [Be2] and Mather; for this attribution we follow [KL, p. 410] and [KLS, p. 4]. K. Zhang [Z] extended Bessi's result for three and four degrees of freedom to every larger number (quoted from [ZZ, Section 1]). Berti, Biasco and Bolle [BBB] find a drifting orbit as a local minimum of an action functional, with the optimal time for a priori unstable systems.
* *Geodesics and sections.* The scheme of 10.6 to 10.9 is that of Kaloshin, Levi and Saprykina [KLS, Section 2.2], who treat a lattice of pendula: the orbits on an energy surface are geodesics of the Jacobi metric; the length of a broken geodesic is minimized while its corners vary in prescribed sections; and "such an interior minimum corresponds to a true geodesic". Kaloshin and Levi [KL] had used an action functional and a barrier function in a similar way. In fixed finite dimension Yu and Li [YL3, Section 4.4], who follow Bessi and K. Zhang, round the end points of the pieces to a lattice, minimize over small balls around the lattice points, and exclude a minimum on the boundary of a ball by moving the end point to its centre; compare Step 1 of 10.9. The integer vectors $`Ke_i-e_{i+1}`$ in [YL3, Lemma 4.1] should be compared with the vectors $`B\eta_{j+1}-\eta_j`$ in 10.2.
* *A small coupling which depends on slow phases,* so that its effect is not exponentially small, is used by Berti and Bolle [BB, Section 1].
* *Many degrees of freedom.* Bourgain and Kaloshin [BK] give examples of perturbations of size $`\varepsilon`$ of quasi-convex systems without long-time stability "already when the dimension $`2d`$ of phase space becomes as large as $`\log1/\varepsilon`$". According to [Bm, Section 1] the actions drift there within a time of order $`\varepsilon^{-1}`$, or $`\varepsilon^{-1-c}`$ for every $`c>0`$ in one of the analytic examples. Bounemoura [Bm, Theorem 2.1] treats smaller perturbations; the time of drift is then a power of $`\frac1\varepsilon`$ whose exponent is proportional to the number of degrees of freedom. According to its review, the paper [Bou1] of Bourgain ends with an example of instability in a space of large finite dimension. For infinitely many weakly coupled pendula Giuliani and Guardia [GG] construct orbits which transfer energy along a prescribed path; they use Arnold's original approach and obtain no estimate of the time.

We could not read the full text of [BK] and [Bou1]. Therefore we do not claim that the mechanism is new, only the results which are listed below.

*Close results* (see also Correction S-13). The following results on perturbed integrable equations reach or exceed the time (size of the perturbation)$`^{-1}`$.

* Huang [Hu]: KdV with a Hamiltonian perturbation of size $`\varepsilon`$, data at a small distance $`r_0`$ from finite gap tori, which may be resonant. The actions change by $`O(r_0^2+\varepsilon^{2\delta})`$, $`\delta<\frac14`$, up to the time $`T_0/\varepsilon`$, and by $`O(\varepsilon^{2\delta})`$ up to the time $`c\,\varepsilon^{-1}\log\frac1\varepsilon`$ if $`r_0\le C\varepsilon^\kappa`$ with some $`\kappa>\delta`$. A uniform bound for a higher Sobolev norm along the solution is assumed.
* Kuksin [Ku, Theorem 2], as quoted in [Hu]: KdV, data with $`I_j=0`$ for $`j>n`$ and small $`L^2`$ norm. The actions change by $`o(1)`$ up to the time $`\varepsilon^{-1}`$, and also up to $`\varepsilon^{-a}`$ with some $`a>1`$.
* Kappeler and Montalto [KM]: KdV, data at distance at most $`\varepsilon`$ from finite gap tori whose frequencies satisfy Diophantine and Melnikov conditions; stability of the torus for times of order $`\varepsilon^{-2}`$.
* Bambusi and Gérard [BaG]: Benjamin–Ono equation with perturbations whose vector field is analytic on the energy space, data close to finite gap tori, which may be resonant; exponentially long times.

In these results the data are close to finite dimensional tori. For all data the question was regarded as open or as doubtful. Huang and Kuksin [HK, Problem 4.18] ask for a long-time stability result for perturbed KdV "that holds for all 'smooth' initial data". (See now `NOTE-PART-6.md` and `NOTE-PART-8.md` for analytic perturbations which are not local and for which such a result fails for times $`\varepsilon^{-1-b}`$, and `NOTE-PART-10B.md` for stability with a change $`o(1)`$ up to times $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$.) In the introduction of [BCGW] a result "valid for any small initial condition" is called desirable and the approach by convexity "very tempting", but the article of Bourgain and Kaloshin is called "not very optimistic about its success in high dimension, let alone infinite dimension". According to [BC], after Theorem 1.3, that article "strongly suggests that such a result should not extend to the infinite dimensional setting". Theorem 4 is compatible with these remarks, because for data in $`H^1`$ its gain over the trivial time is only a power of $`\log\frac1\varepsilon`$; and in the class $`𝒫`$ stability for times beyond all powers does fail for data in a strip (Theorems 3 and 6). None of the papers named in this paragraph contains Theorem 4 or Corollary 5.1.

*New, to our knowledge.* 

* Theorem 4: for *all* $`H^1`$ data an explicit time beyond $`\varepsilon^{-4}`$. The proof is an iteration in time over changing resonant points $`J^*`$. In it the energy absorbs the part of the force of a high harmonic $`\kappa`$ which is proportional to $`\kappa\cdot J`$, and the rest is controlled by an arithmetic property of the resonant sextuples (Lemma 8.1). Corollary 4.1: gains which are larger than every power of $`\log\frac1\varepsilon`$ for Gevrey data and for data in strips of arbitrary width.
* Theorem 5 and Corollary 5.1: uniformity in the number of steps for all small data, and explicit times beyond all powers for all entire data. New compared with [B] are the functions $`g`$ with $`g(k)=o(\log k)`$, and one statement which shows how the time depends on $`g`$. (The data in Corollary 1.4 of [B] are the entire functions of finite order, see Remark 1.5 there; Theorem 1.1 and Remark 1.8 there reach $`g(k)\ge C\log k`$ with a large constant $`C`$.) For periodic boundary conditions [B] states, after Remark 1.3, that the technique applies, with the actions of the Zakharov–Shabat system; here the actions are $`|u_n|^2`$.

* Theorem 6 and Corollary 6.1: for the class $`𝒫`$, the exact exponential rate of the stability power for data in a strip. The variational mechanism itself is not new, see above. New compared with Theorem 3 of Part 1 are the two chains of resonances (one with the loss of a factor $`B`$ per mode on both sides of the axis, one with a single mode per block), and the observation that the second free direction may be much larger than the data allow, if the orbit starts with a component of size $`\kappa^{2r-1}`$ in it.

*Two comparisons for Theorem 6.* (i) B. Yu and Y. Li [YL2] construct two fixed analytic non-local Hamiltonian equations on the circle with solutions of finite support whose Gevrey or logarithmic norm is amplified, along a sequence $`\varepsilon_n\to0`$, on the time scale on which all small solutions are stable. There the linear frequencies are non-resonant, and the transfer is explicitly integrable in exactly invariant finite modules. Here the frequencies are $`n^2`$, the data are analytic in a strip, the statement concerns one action and every small $`\varepsilon`$, and the orbit comes from a minimization. Neither result contains the other. (ii) For exponentially decaying data and independently variable frequencies Bourgain [Bou2, (2.14)], as quoted in [YL2, Section 1.1] and [BCGW, p. 4], suggests the time $`\exp(c\,\ell^2/\log\ell)`$, $`\ell=\log\frac1\varepsilon`$, which is longer than every power of $`\frac1\varepsilon`$. Theorems 3 and 6 show that with the frequencies $`n^2`$ no such time holds for every perturbation in $`𝒫`$ and uniformly for all data of a fixed strip. The settings are different, so there is no contradiction.

For fixed $`N`$ Theorem 5 is weaker than Theorem 1. Corollary 5.2 is of the type of the known theorems in [B] and [P].

*An independent proof.* Another AI agent, which knew only the statements of Part 1, found independently a part of Theorem 4 (Theorems 3 and 4 in the text `INDEPENDENT-PROOF-1.md`, which belongs to Part 1): for all data in $`H^1`$ the bounds $`C\varepsilon^2(1+\varepsilon^4|t|)/\log\frac1\varepsilon`$ for $`\sum_n|I_n(t)-I_n(0)|`$ and $`C\varepsilon^2(1+\varepsilon^4|t|)/(\log\frac1\varepsilon)^{5/44}`$ for $`\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|`$, and item 1 of Corollary 4.1. There, too, the resonant point is changed in the course of time. Theorem 4(a) gives larger exponents: $`\frac67`$ instead of $`\frac5{44}`$ by (7.2), and $`\frac{12}5`$ instead of $`1`$ by (7.1). For the latter apply the Cauchy–Schwarz inequality to the sum over $`|n|\le N_1=\lceil(\log\frac1\varepsilon)^{6/5}\rceil`$ and use $`\sum_{|n|>N_1}(I_n(t)+I_n(0))\le5\varepsilon^2N_1^{-2}`$.

## 13. References (what was read)

See the list in Part 1. For comparison the following papers are used here.

* [P] J. Pöschel, *On Nekhoroshev estimates for a nonlinear Schrödinger equation and a theorem by Bambusi*, Nonlinearity 12 (1999), 1587–1600, doi:10.1088/0951-7715/12/6/310.
* [B] D. Bambusi, *Nekhoroshev theorem for small amplitude solutions in nonlinear Schrödinger equations*, preprint mp_arc 98-153 (March 1998); Math. Z. 230 (1999), 345–387. Read: the preprint (Theorem 1.1, the text after Remark 1.3, Corollary 1.4 and Remarks 1.5 and 1.8 are quoted from it).
* [BFG] J. Bernier, E. Faou, B. Grébert, *Rational normal forms and stability of small solutions to nonlinear Schrödinger equations*, arXiv:1812.11414. Read: abstract, introduction and statements.
* [Hu] G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026). Read: abstract, Sections 1.1 to 1.3, Theorem 6.2.
* [Ku] S. B. Kuksin, *Three theorems on perturbed KdV*, in: W. Craig (ed.), Hamiltonian Dynamical Systems and Applications, Springer, 2008, 85–92, doi:10.1007/978-1-4020-6964-2_5. Not read; quoted from Section 1.3 of [Hu].
* [HK] G. Huang, S. Kuksin, *KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2. Read: Section 4.6.
* [KM] T. Kappeler, R. Montalto, *On the stability of periodic multi-solitons of the KdV equation*, arXiv:2009.02721v2, doi:10.1007/s00220-021-04089-9. Read: abstract and the informal statement of the results in Section 1; for the conditions on the frequencies see also Section 1.3 of [Hu].
* [BaG] D. Bambusi, P. Gérard, *A Nekhoroshev theorem for some perturbations of the Benjamin–Ono equation with initial data close to finite gap tori*, arXiv:2312.02833v1. Read: abstract, introduction and Theorem 2.2.
* [BCGW] J. Bernier, N. Camps, B. Grébert, Z. Wang, *Exponential stability of solutions to the Schrödinger–Poisson equation*, arXiv:2310.16476v2. Read: abstract and introduction.
* [BC] J. Bernier, N. Camps, see the list in Part 1; arXiv:2402.04122v2, doi:10.5802/jep.300.

On instability and on the variational method:

* [Be1] U. Bessi, *An approach to Arnold's diffusion through the calculus of variations*, Nonlinear Anal. 26 (1996), 1115–1135, doi:10.1016/0362-546X(94)00270-R. [Be2] U. Bessi, *Arnold's example with three rotators*, Nonlinearity 10 (1997), 763–781, doi:10.1088/0951-7715/10/3/010. Not read; quoted from [KL], [KLS], [ZZ] and [YL3].
* [Z] K. Zhang, *Speed of Arnold diffusion for analytic Hamiltonian systems*, Invent. Math. 186 (2011), 255–290, doi:10.1007/s00222-011-0319-6. Not read; quoted from [ZZ].
* [ZZ] J. Zhang, K. Zhang, *Improved stability for analytic quasi-convex nearly integrable systems and optimal speed of Arnold diffusion*, Nonlinearity 30 (2017), 2918–2929; arXiv:1701.06026v1 (21 January 2017). Read: Section 1 and the statement of Theorem 2.1.
* [BBB] M. Berti, L. Biasco, P. Bolle, *Drift in phase space: a new variational mechanism with optimal diffusion time*, J. Math. Pures Appl. 82 (2003), 613–664; arXiv:math/0205307v1 (29 May 2002). Read: Sections 1 and 2.
* [BB] M. Berti, P. Bolle, *Fast Arnold diffusion in systems with three time scales*, Discrete Contin. Dyn. Syst. 8 (2002), 795–811; arXiv:math/0103065v1 (10 March 2001). Read: the introduction.
* [KL] V. Kaloshin, M. Levi, *An example of Arnold diffusion for near-integrable Hamiltonians*, Bull. Amer. Math. Soc. 45 (2008), 409–427, doi:10.1090/S0273-0979-08-01211-1. Read: p. 409–415. See also V. Kaloshin, M. Levi, *Geometry of Arnold diffusion*, SIAM Rev. 50 (2008), 702–720, doi:10.1137/070703235; read: the abstract.
* [KLS] V. Kaloshin, M. Levi, M. Saprykina, *Arnold diffusion in a pendulum lattice*, Comm. Pure Appl. Math. 67 (2014), 748–775; arXiv:1104.0580v1 (4 April 2011). Read: Sections 1 and 2.
* [YL3] B. Yu, Y. Li, *The optimal Nekhoroshev time exponent $`\frac{n-1}{2n(n-2)}`$ at the classical radius*, arXiv:2612.23816v1 (15 December 2026). Read: Section 1, the beginning of Section 4, Lemma 4.1, Section 4.4.
* [YL2] B. Yu, Y. Li, *Effective stability and sharp logarithmic time scales for Hamiltonian PDEs on the circle*, arXiv:2610.29307v1 (21 October 2026). Read: abstract, Sections 1, 2, 3.1, 9.1, 9.3 and 11, Lemma 8.1, Theorem 9.1.
* [BK] J. Bourgain, V. Kaloshin, *On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), 1–61, doi:10.1016/j.jfa.2004.09.006. Read: the abstract only.
* [Bou1] J. Bourgain, *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35, doi:10.1007/BF02791532. Not read; we use the review Zbl 0964.35143.
* [Bou2] J. Bourgain, *Remarks on stability and diffusion in high-dimensional Hamiltonian systems and partial differential equations*, Ergodic Theory Dynam. Systems 24 (2004), 1331–1357, doi:10.1017/S0143385703000750. Read: the abstract only; formula (2.14) is quoted from [YL2] and [BCGW].
* [Bm] A. Bounemoura, *An example of instability in high-dimensional Hamiltonian systems*, Int. Math. Res. Not. IMRN 2012, no. 3, 685–716; arXiv:1006.2296v2 (8 November 2010). Read: Sections 1 and 2 and the beginning of Section 3.
* [GG] F. Giuliani, M. Guardia, *Arnold diffusion in Hamiltonian systems on infinite lattices*, Comm. Pure Appl. Math. 77 (2024), 3333–3426; arXiv:2204.10602v1 (22 April 2022). Read: Section 1.

No theorem of these papers is used in the proofs.
