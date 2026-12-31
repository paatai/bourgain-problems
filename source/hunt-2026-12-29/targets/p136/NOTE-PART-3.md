# Part 3. In the class $`𝒫`$ the power $`\varepsilon^{-4}`$ cannot be improved for Sobolev data and for Gevrey data, and for data in a strip of width $`a`$ the best power tends to $`4`$ as $`a\to0`$

*Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents audited it, each of them one part: the first one Sections 14, 15.1 to 15.6, 15.11, 16 and 17, the second one Sections 15.7 to 15.10 and the table of exponents in Section 18. They found no error and no gap in the proofs. Their suggestions (credits, wording and explanations) are carried out here. The paper `papers/p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.pdf` contains the proof once more, with more details (Theorem 2 and Corollaries 2.1 and 2.2 there). Line numbers in the audit reports refer to the version before these changes (68020 bytes, sha256 `d6c18251a426b93ce8cd5b77414d1a01e9c9fdd086be165f5dd96e7d4d8b5a99`). The text is unrefereed, and no human has checked it.*

(Continuation of Parts 1 and 2. "Part 1" means the text `NOTE.md`, *Actions of small solutions of perturbed cubic NLS on the circle*, together with the list of corrections to it; "Correction S-9", "Correction T-6" and so on refer to this list. "Part 2" means its continuation, *Longer times for all small data, times beyond all powers for entire data, and, for the class $`𝒫`$ of perturbations, the sharp exponential rate for data in a strip*. The sections have the numbers 14 to 18, the formulas the numbers (14.x), (15.x). Used from Part 1: the class $`𝒫(C_0)`$ and the notation of Section 0, the bounds (1.1) and (1.2), the normal form map $`\Phi`$ (proof of Lemma 1.1 for $`F=0`$ and $`n_0=2`$, see Correction T-6), and the definition (4.4) of $`F`$ with the proof that $`F\in𝒫(C_0)`$. Used from Part 2: the slow system (10.8) and Lemma 10.2 (the Maupertuis–Jacobi principle); both are restated here. The rest is self-contained. A finite number of integer relations, listed in 15.2, is checked by the exact script `configB.py`.)

**One text in two files.** GitHub does not show more than a certain number of formulas in one page. Therefore this text is divided. The two files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| 14. Results | this file |
| 15. Proof of Theorem 7: 15.1 to 15.6 (idea, one cell, the perturbation, slow system, spectral gap, the polygon) | this file |
| 15. Proof of Theorem 7: 15.7 to 15.11 (the metric near an edge, the barrier, minimal curves, the chain of edges, conclusion) | [`NOTE-PART-3-2.md`](NOTE-PART-3-2.md) |
| 16. What this settles and what remains open | this file |
| 17. What is new and what is due to others | this file |
| 18. Exact claims, the computer-assisted part, and delicate steps | this file |

**What is added.** Theorem 4 and Corollary 4.1 of Part 2 give stability of the actions for all small data beyond the trivial time $`\varepsilon^{-4}`$: with a gain of a power of $`\log\frac1\varepsilon`$ for Sobolev data, $`\exp(c(\log\frac1\varepsilon)^{\beta/2})`$ for Gevrey data and $`\exp(c\sqrt{\log1/\varepsilon})`$ for data in a strip of any width. Theorems 1 to 6 do not decide whether some fixed power $`\varepsilon^{-M}`$ with $`M>4`$ is possible for Sobolev data, for Gevrey data, or for data in a strip of any width $`a>0`$ with one $`M`$ for all $`a`$ (compare Section 11, "Not settled", item 1 and the first half of item 3). The answer is no in the class $`𝒫`$: there is one perturbation $`F\in𝒫(C_0)`$ such that for Sobolev data the actions can change by $`c\,\varepsilon^2`$ in the time $`\varepsilon^{-4}(\log\frac1\varepsilon)^C`$, for Gevrey data in the time $`\varepsilon^{-4}\exp(C(\log\frac1\varepsilon)^\beta)`$, and for data in a strip of width $`a\le10^{-6}`$ in the time $`\varepsilon^{-4-71000a}`$. In particular $`\lim_{a\to0}M_c(a)=4`$. We do not know whether $`M_c(a)>4`$ for a given small $`a>0`$.

## 14. Results

A *weight* is a function $`\omega:ℤ\to[1,\infty)`$ with

* (W1) $`\omega(-n)=\omega(n)`$, $`\omega`$ is nondecreasing on $`n\ge0`$, and $`\omega(n)\ge\langle n\rangle`$;
* (W2) $`\omega(n_1+n_2+n_3)\le\omega(n_1)\omega(n_2)\omega(n_3)`$;
* (W3) $`\omega(n)\le K\,2^{|n|/176}`$ with some $`K\ge1`$.

Let $`|u|_\omega=\sum_n\omega(n)|u_n|`$; so $`\|u\|_1\le|u|_\omega`$. Examples: $`\omega(n)=2^{s/2}\langle n\rangle^s`$, $`s\ge1`$; $`\omega(n)=\sqrt2\langle n\rangle e^{a|n|^\beta}`$ with $`a>0`$, $`0<\beta<1`$; $`\omega(n)=\sqrt2\langle n\rangle e^{a|n|}`$ with $`0<a<\frac{\log2}{176}`$ (but for this weight the hypothesis $`\Omega(\varepsilon)\le\varepsilon^{-1/10^4}`$ of Theorem 7 holds for small $`\varepsilon`$ only if $`88a<10^{-4}`$). ((W2) follows from $`\langle n+n'\rangle\le\sqrt2\langle n\rangle\langle n'\rangle`$ and $`|n+n'|^\beta\le|n|^\beta+|n'|^\beta`$.) For $`0<\varepsilon<1`$ let
```math
\Omega(\varepsilon)=\log\tfrac1\varepsilon\cdot\omega\big(\lceil88\log\tfrac1\varepsilon\rceil\big).\qquad(14.1)
```

**Theorem 7.** *Let $`\lambda\ne0`$. There are $`C_0=C_0(\lambda)`$ and one function $`F\in𝒫(C_0)`$ with the following property. Let $`\omega`$ be a weight and $`K`$ the constant in (W3). There are $`C`$, depending only on $`K`$, and $`\varepsilon_0>0`$, depending only on $`K`$ and $`\lambda`$, such that for every $`0<\varepsilon\le\varepsilon_0`$ with $`\Omega(\varepsilon)\le\varepsilon^{-1/10^4}`$ there are a number*
```math
0< T\le\varepsilon^{-4}\,\Omega(\varepsilon)^{804}\qquad(14.2)
```
*and a solution $`u(t)`$, $`0\le t\le T`$, of the system with the Hamiltonian $`H_\lambda+F`$ with*
```math
\sup_{0\le t\le T}|u(t)|_\omega\le C\varepsilon\qquad\text{and}\qquad|u_{38}(T)|^2-|u_{38}(0)|^2\ge\tfrac1{13}\,\varepsilon^2 .\qquad(14.3)
```

The function $`F`$ is explicit: $`H_\lambda+F=(\Lambda+Z_4+P)\circ\Phi^{-1}`$ with the normal form map $`\Phi`$ of the cubic equation and a homogeneous function $`P`$ of degree $`6`$, an infinite sum of resonant monomials (formula (15.3)). It does not depend on $`\omega`$ and $`\varepsilon`$. Since $`C`$ and $`\varepsilon_0`$ depend on $`\omega`$ only through $`K`$, the weight may depend on $`\varepsilon`$.

**Corollary 7.1.** *Let $`F`$ be the function of Theorem 7. In each of the following three cases there are for every sufficiently small $`\varepsilon`$ a number $`T`$ and a solution $`u(t)`$, $`0\le t\le T`$, of the system with the Hamiltonian $`H_\lambda+F`$ such that $`|u_{38}(T)|^2-|u_{38}(0)|^2\ge\frac1{13}\varepsilon^2`$ and*

1. *(Sobolev data, $`s\ge1`$) $`\sum_n\langle n\rangle^s|u_n(0)|\le C\varepsilon`$ and $`0<T\le\varepsilon^{-4}(\log\frac1\varepsilon)^{805(1+s)}`$;*
2. *(Gevrey data, $`0<\beta<1`$, $`a>0`$) $`\sum_n|u_n(0)|e^{a|n|^\beta}\le C\varepsilon`$ and $`0<T\le\varepsilon^{-4}\exp\big(C'(\log\frac1\varepsilon)^\beta\big)`$;*
3. *(Data in a narrow strip, $`0<a\le10^{-6}`$) $`\sum_n|u_n(0)|e^{a|n|}\le C\varepsilon`$ and $`0<T\le\varepsilon^{-4-71000\,a}`$.*

*Here $`C,C'`$ depend only on $`s`$, on $`(a,\beta)`$ and on $`a`$, respectively, the bound for $`\varepsilon`$ also on $`\lambda`$; and $`|u(t)|_\omega\le C\varepsilon`$ on $`[0,T]`$ with the corresponding weight $`\omega`$ of the examples above.*

*Proof.* 1. $`\omega=2^{s/2}\langle n\rangle^s`$ gives $`\Omega(\varepsilon)\le C_s(\log\frac1\varepsilon)^{1+s}`$. 2. $`\omega=\sqrt2\langle n\rangle e^{a|n|^\beta}`$ gives $`\Omega(\varepsilon)\le C(\log\frac1\varepsilon)^2\exp(a(89\log\frac1\varepsilon)^\beta)`$. 3. $`\omega=\sqrt2\langle n\rangle e^{a|n|}`$ gives $`\Omega(\varepsilon)\le C(\log\frac1\varepsilon)^2\varepsilon^{-88a}`$; this is $`\le\varepsilon^{-1/10^4}`$ for small $`\varepsilon`$, since $`88\cdot10^{-6}<10^{-4}`$, and $`\Omega(\varepsilon)^{804}\le\varepsilon^{-71000a}`$ for small $`\varepsilon`$, since $`804\cdot88=70752<71000`$. $`\square`$

Let $`M_c(a)`$ be the number of Part 1 (see (0.6) and Correction S-9): the supremum of all $`M`$ such that for all $`F\in\bigcup_{C_0}𝒫(C_0)`$ and all data with $`\sum|u_n(0)|e^{a|n|}\le\varepsilon`$ one has $`\sup_{|t|\le\varepsilon^{-M}}\sum\langle n\rangle^2|I_n(t)-I_n(0)|=o(\varepsilon^2)`$.

**Corollary 7.2.** *$`4\le M_c(a)\le4+71000\,a`$ for $`0<a\le10^{-6}`$, and therefore $`\displaystyle\lim_{a\to0}M_c(a)=4`$.*

*Proof.* $`M_c(a)\ge4`$ is trivial, since $`M_c(a)`$ is a supremum: $`\sum|u_n(0)|e^{a|n|}\le\varepsilon`$ implies $`\|u(0)\|_1\le C(a)\varepsilon`$, and one step of the normal form gives $`\sum\langle n\rangle^2|I_n(t)-I_n(0)|\le C(\varepsilon^4+\varepsilon^6|t|)`$, which is $`o(\varepsilon^2)`$ for $`|t|\le\varepsilon^{-M}`$, $`M<4`$. (By Theorem 2 with $`s=2`$, Corrections S-9 and S-11, also $`M=4`$ is admissible.) For the upper bound apply 3. of Corollary 7.1 with $`\varepsilon/C`$ instead of $`\varepsilon`$: the data satisfy $`\sum|u_n(0)|e^{a|n|}\le\varepsilon`$, the action of the mode $`38`$ changes by at least $`\varepsilon^2/(13C^2)`$, and $`T\le(C/\varepsilon)^{4+71000a}\le\varepsilon^{-4-71000a-\delta}`$ for every $`\delta>0`$ and small $`\varepsilon`$. $`\square`$

Together with Corollary 6.1: $`M_c(a)\to4`$ as $`a\to0`$, and $`\log M_c(a)/a\to1`$ as $`a\to\infty`$.

*Comparison with Theorem 4.* Fix $`C_0`$, at least as large as the constant of Theorem 7. We say that the actions are *stable up to the time* $`T(\varepsilon)`$ on a class of data if $`\sup_{|t|\le T(\varepsilon)}\sum\langle n\rangle^2|I_n(t)-I_n(0)|=o(\varepsilon^2)`$, uniformly on the class and for all $`F\in𝒫(C_0)`$. For the class $`\|u(0)\|_s\le K_0\varepsilon`$, $`s>1`$, this holds for $`T(\varepsilon)=c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{s-1/2}`$ with a small $`c>0`$ (Corollary 4.1, with $`K_0\varepsilon`$ instead of $`\varepsilon`$), and it does not hold for $`T(\varepsilon)=\varepsilon^{-4}(\log\frac1\varepsilon)^{805(1+s)}`$ (Theorem 7 with $`\varepsilon/C`$ instead of $`\varepsilon`$; the constants are absorbed since $`804<805`$). So both bounds are $`\varepsilon^{-4}`$ times a power of the logarithm whose exponent grows linearly with $`s`$. For Gevrey data the lower and the upper bound for the logarithm of the gain are $`(\log\frac1\varepsilon)^{\beta/2}`$ and $`(\log\frac1\varepsilon)^\beta`$, for data in a strip $`\sqrt{\log1/\varepsilon}`$ and $`Ca\log\frac1\varepsilon`$, up to constants. The numbers $`804`$, $`88`$, $`176`$, $`10^{-4}`$ are not optimized. The bound $`\varepsilon_0`$ is not made explicit. It is extremely small: since $`\Omega(\varepsilon)\ge88(\log\frac1\varepsilon)^2`$ by (W1), the hypothesis $`\Omega(\varepsilon)\le\varepsilon^{-1/10^4}`$ alone excludes all $`\varepsilon`$ with $`1\le\log\frac1\varepsilon\le10^5`$. As in Theorems 3 and 6, the perturbation is translation and gauge invariant and explicit but not local, the profile $`u(0)/\varepsilon`$ depends on $`\varepsilon`$, and what is refuted is stability uniformly on the class of data.

---

## 15. Proof of Theorem 7

$`C,c>0`$ denote absolute constants, which may change from line to line; $`c_2,c_3,\dots`$ and $`C_3,C_4,\dots`$ are fixed absolute constants (and $`C_0`$ is the constant of the class $`𝒫(C_0)`$). "For small $`\varepsilon`$" means: for $`\varepsilon\le\varepsilon_0`$, where $`\varepsilon_0`$ depends only on $`\lambda`$ and $`K`$. Some letters are used for two objects, which are distinguished by the place or by their indices: $`\gamma,\gamma_j`$ (patterns, up to 15.6) and $`\gamma,\gamma_i,\hat\gamma`$ (curves, from 15.7 on); $`w,w_j,w_k(p)`$ (numbers and coefficients) and $`w(t),w_\nu`$ (a solution in the normal form coordinates); $`\omega`$ (the weight) and $`\omega_f,\omega_{i,j}`$; $`\eta`$ (a number in the proofs of Lemmas 15.1 and 15.4, a function in the proof of Lemma 15.5); $`E`$ (a set of modes) and $`\mathsf E`$ (the energy); $`x`$ (a number in 15.6, otherwise a point of $`ℍ`$). A prime is a derivative in $`\gamma',Q',p'`$ and in $`x'=\partial_p\mathsf H`$, and a label elsewhere.

### 15.1 Idea

After the scaling $`I=\varepsilon^2J`$ the resonant system with a perturbation of degree $`6`$ is a mechanical system $`\frac12|p|^2+\varepsilon^2V(p,x)`$ on a torus of dimension $`\sim m`$, in which slow time $`\varepsilon^{-2}`$ corresponds to the trivial time $`\varepsilon^{-4}`$. We use cells $`\mathsf C_0,\dots,\mathsf C_m`$ of $`44`$ modes, with actions of size $`\max(2^{-j},\rho)`$ in $`\mathsf C_j`$, where $`m\sim\log\frac1\varepsilon`$ and $`\rho`$ is a small number adapted to the weight ($`\rho`$ is a negative power of $`\log\frac1\varepsilon`$ for Sobolev data). So all resonant sextic terms have the strength $`\varepsilon^2`$ up to powers of $`\rho`$. The potential $`V`$ is chosen such that it is maximal exactly on a network of straight lines which contains, near every lattice point, a line in each of the directions $`v(1,\theta(x))`$, $`x\in2^{-m}ℤ\cap[0,\frac12]`$, where $`\theta_0=x`$ and $`\theta_{j+1}=\min(\theta_j,2^{-j}-\theta_j)`$. This is possible with resonances of *bounded* order because the tent map is computed step by step, one step in each cell: the potential $`\cos A+\cos B-\frac12\cos(A+B)-\frac12\cos(A-B)=1-(1-\cos A)(1-\cos B)`$ is maximal if and only if $`A\in2\piℤ`$ or $`B\in2\piℤ`$. Two consecutive directions differ only by $`O(\sqrt m\,2^{-m})`$ with $`2^{-m}\sim\varepsilon`$ up to powers of $`\rho`$. An orbit which follows a line of the network with the momentum $`\mu_iv_i`$ can therefore turn into the next direction near a lattice point: the gain by cutting the corner is $`\lesssim2^{-m}`$, and the cost of leaving the network near the corner is $`\gtrsim\varepsilon`$ up to powers of $`\rho`$; $`m`$ is chosen such that $`2^{-m}`$ is smaller than this cost by a power of $`\rho`$. After $`2^{m-1}`$ turns, i.e. after the slow time $`\sim4^m\sim\varepsilon^{-2}`$, the momentum has changed by a quantity of order one. The proof is a minimization of the Jacobi length as in Section 10, but no pendulum and no exponentially small coupling is used.

### 15.2 One cell: a finite list of facts

Let $`d_0=44`$ and $`\mathsf C_j=\{44j,44j+1,\dots,44j+43\}`$, $`j\ge0`$. In the cell $`\mathsf C_j`$ the modes $`44j+n`$ with

* $`n\in\{9,11,19,21,23\}`$ are called *weak*, those with $`n\in\{33,39\}`$ *switch modes*, and the other $`37`$ modes *regular*.

We write $`𝟏_{r,j},𝟏_{w,j},𝟏_{s,j}`$ for the indicator functions of the regular, weak and switch modes of $`\mathsf C_j`$, and $`𝟏_{odd}`$ for the indicator function of the odd integers. $`e_n`$ is the unit vector at $`n`$. The *patterns* of the cell $`\mathsf C_0`$ are
```math
\begin{aligned}\alpha&=-e_{24}+2e_{25}-2e_{27}+e_{28},&\beta&=-e_4+2e_5-2e_7+e_8,\\\gamma&=-e_{37}+2e_{38}-2e_{40}+e_{41},&\zeta&=e_{14}-2e_{15}+2e_{17}-e_{18},\end{aligned}
```
and $`\alpha_j,\beta_j,\gamma_j,\zeta_j`$ are their translates by $`44j`$. An integer vector $`k`$ with finite support is *resonant* ($`k\inℛ`$) if $`\sum k_n=\sum nk_n=\sum n^2k_n=0`$; a *sextic* is a resonant $`k`$ with $`|k|_1=6`$. We call $`k`$ *neutral* if $`k\perp𝟏_{r,j},𝟏_{w,j},𝟏_{s,j}`$ for all $`j`$. Consider the following sextics:

| vector | products with $`(\alpha_0,\beta_0,\gamma_0,\zeta_0)`$ | with $`(\alpha_1,\beta_1,\gamma_1,\zeta_1)`$ |
|---|---|---|
| $`L^1=-e_2+e_8+e_{14}-e_{24}-e_{38}+e_{42}`$ | $`(1,1,-2,1)`$ | $`0`$ |
| $`L^2=e_{35}-e_{37}-e_{68}+e_{76}+e_{81}-e_{87}`$ | $`(0,0,1,0)`$ | $`(1,0,-1,0)`$ |
| $`L^3=e_0-e_{14}-e_{15}+e_{36}+e_{59}-e_{66}`$ | $`(0,0,0,1)`$ | $`(0,0,0,-2)`$ |
| $`S^0=e_0-e_3-e_{20}+e_{29}+e_{33}-e_{39}`$ | $`(0,0,0,0)`$ | $`0`$ |
| $`S^1=e_{24}-e_{27}-e_{28}+e_{33}+e_{37}-e_{39}`$ | $`(0,0,-1,0)`$ | $`0`$ |
| $`k^A=e_{20}-2e_{21}+2e_{23}-e_{24}`$ | $`(1,0,0,0)`$ | $`0`$ |
| $`k^B=e_8-2e_9+2e_{11}-e_{12}`$ | $`(0,1,0,0)`$ | $`0`$ |
| $`k^P=-e_4+e_9+e_{11}-e_{21}-e_{23}+e_{28}`$ | $`(1,1,0,0)`$ | $`0`$ |
| $`k^M=e_4-2e_9+2e_{19}-e_{24}`$ | $`(1,-1,0,0)`$ | $`0`$ |

Let $`𝒦_0`$ be the (finite) set of all neutral sextics $`k`$ with support in $`\mathsf C_0\cup \mathsf C_1`$ which contain no switch mode, satisfy $`\sum_{n\text{ weak}}|k_n|\le2`$, and are orthogonal to the eight patterns of $`\mathsf C_0`$ and $`\mathsf C_1`$. So $`k\in𝒦_0`$ contains either no weak mode or exactly one pair $`e_n-e_{n'}`$ of weak modes of one cell.

* (C1) The patterns consist of regular modes, have disjoint supports and $`|\cdot|^2=10`$, and are orthogonal to $`1,n,n^2,𝟏_{odd}`$.
* (C2) The nine functions $`𝟏_{r,0},𝟏_{w,0},𝟏_{odd},n,n^2,\alpha,\beta,\gamma,\zeta`$ are linearly independent on the $`42`$ regular and weak modes of $`\mathsf C_0`$.
* (C3) On the $`84`$ regular and weak modes of $`\mathsf C_0\cup \mathsf C_1`$ the common null space of all $`k\in𝒦_0`$ is spanned by the $`15`$ functions $`𝟏_{r,j},𝟏_{w,j},\alpha_j,\beta_j,\gamma_j,\zeta_j`$ ($`j=0,1`$), $`𝟏_{odd},n,n^2`$. (I.e. $`𝒦_0`$ has rank $`69`$.)
* (C4) The nine vectors in the table are neutral sextics with the products given there. $`L^1,L^2,L^3`$ contain only regular modes. $`S^0,S^1`$ contain, besides $`e_{33}-e_{39}`$, only regular modes.
* (C5) Each of $`k^A,k^B,k^P,k^M`$ contains weak modes with $`\sum_{n\text{ weak}}|k_n|=4`$ and exactly two regular modes, one with the coefficient $`1`$ and one with $`-1`$. These regular modes are $`20,24`$; $`8,12`$; $`28,4`$; $`4,24`$. The modes $`20`$ and $`12`$ belong to no pattern; the others belong to $`\alpha`$ or $`\beta`$, and there the patterns have the values $`\pm1`$.
* (C6) $`|k|^2\le10`$ for all sextics in $`\mathsf C_0\cup \mathsf C_1`$. Every sextic is orthogonal to $`𝟏_{odd}`$.

(C1), (C4), (C5) are checked by hand in a few minutes. The first claim of (C6) holds for every sextic: the positive and the negative part of $`k`$ have the size $`3`$, and if a coefficient were $`\pm3`$, at the mode $`n`$, then the other part would consist of three modes $`m_1,m_2,m_3`$ (with multiplicity) with $`\sum m_i=3n`$ and $`\sum m_i^2=3n^2`$, so $`\sum(m_i-n)^2=0`$ and $`k=0`$; hence each part contributes at most $`4+1`$ to $`|k|^2`$. The last claim of (C6): $`n^2\equiv𝟏_{odd}(n)`$ mod $`4`$, so $`k\cdot𝟏_{odd}\equiv0`$ mod $`4`$; and $`|k\cdot𝟏_{odd}|\le3`$, since $`k`$ has positive part and negative part of size $`3`$. (C2) and (C3) are statements on the rank of integer matrices ($`|𝒦_0|=353`$ up to sign). The script `configB.py` verifies all facts in integer arithmetic: the $`15`$ functions in (C3) are independent and orthogonal to $`𝒦_0`$, and the rank modulo a prime number, which is a lower bound for the rank, is $`69=84-15`$.

### 15.3 The perturbation

For an integer vector $`k`$ let $`\tau^jk`$ be its translate by $`44j`$. For $`k\inℛ`$ let $`z_k(w)=\prod_{k_\nu>0}\bar w_\nu^{k_\nu}\prod_{k_\nu<0}w_\nu^{-k_\nu}=\prod_\nu I_\nu^{|k_\nu|/2}e^{ik\cdot\theta}`$ as in Section 4.1. Let
```math
𝒦^\infty=\bigcup_{j\ge0}\tau^j\big(𝒦_0\cup\{L^1,L^2,L^3,S^0,S^1\}\big)\ \text{(one representative of each pair }\pm k),\qquad k^X_j=\tau^jk^X\ (X=A,B,P,M),\qquad(15.1)
```
```math
g_k=-1\ (k\in𝒦^\infty),\qquad g_{k^A_j}=g_{k^B_j}=-1,\qquad g_{k^P_j}=g_{k^M_j}=\tfrac12\qquad(j\ge0).\qquad(15.2)
```
Let $`𝒦`$ be the set of all these $`k`$ and
```math
P(w)=\lambda\sum_{k\in𝒦}g_k\,\mathrm{Re}\,z_k(w).\qquad(15.3)
```
$`P`$ is real and homogeneous of degree $`6`$, contains only resonant monomials (in particular with zero momentum), and different $`k`$ belong to different monomials; so its coefficients are bounded by $`|\lambda|`$. As in (4.4) (see Correction T-6) let $`\Phi`$ be the time one map of the real function $`\chi\in𝒫_2`$ with $`H_\lambda\circ\Phi=\Lambda+Z_4+R_6`$, and
```math
H=(\Lambda+Z_4+P)\circ\Phi^{-1}=H_\lambda+F,\qquad F=(P-R_6)\circ\Phi^{-1}\in𝒫(C_0),\quad C_0=C_0(\lambda).\qquad(15.4)
```
The proof of $`F\in𝒫(C_0)`$ in 4.1 uses only that $`P`$ is real, gauge and translation invariant, starts with degree $`\ge6`$ and has coefficients $`\le C^l`$ in degree $`2l`$. If $`w(t)`$ is a solution for $`\Lambda+Z_4+P`$, small in $`H^1`$, then $`u=\Phi(w)`$ is a solution for $`H_\lambda+F`$.

### 15.4 Parameters and slow system

*Parameters.* Let $`\omega`$ be a weight and let $`\varepsilon`$ be small with $`\Omega=\Omega(\varepsilon)\le\varepsilon^{-1/10^4}`$. Put
```math
\ell=\log\tfrac1\varepsilon,\quad\rho=\Omega^{-2},\quad\Lambda_*=\Omega^2\ell,\quad g=\Lambda_*^{-100},\quad w=g^2\rho^3\varepsilon^2,\quad L_1=w^{-1/2},\qquad(15.5)
```
and let $`m`$ be the integer with $`1\le2^m\,w^{1/2}\Lambda_*^{-32}<2`$. (For small $`\varepsilon`$ we have $`m\ge1`$, because $`2^m\ge w^{-1/2}\ge\varepsilon^{-1}`$.) Finally let
```math
\omega_f=w^{1/2}\Lambda_*^{40},\qquad e=w\Lambda_*^{-64}.\qquad(15.6)
```
($`\omega_f`$ separates fast and slow phases, $`e`$ is a bound for error terms.) Since $`\ell\le\Omega`$, we have $`\rho^{-1}\le\Lambda_*`$ and $`\ell^3\le\Lambda_*\le\Omega^3`$, hence $`\Lambda_*^{300}\le\varepsilon^{-9/100}`$. We shall use without comment that for small $`\varepsilon`$
```math
w^{1/2}\le\varepsilon,\quad\varepsilon^2\le w\Lambda_*^{203},\quad\varepsilon\Lambda_*^{300}\le\varepsilon^{9/10},\quad m+1\le2\ell,\quad C(m+1)^2\le\Lambda_*\ \text{ for every absolute constant }C.\qquad(15.7)
```
Indeed $`2^m<2w^{-1/2}\Lambda_*^{32}\le2\varepsilon^{-1}\Lambda_*^{134}\le2\varepsilon^{-1.05}`$, so $`m+1\le2+1.52\,\ell\le2\ell`$, and $`C(m+1)^2\le4C\ell^2\le\ell^3`$. (In the last inequality of (15.7) $`\varepsilon`$ has to be small depending on $`C`$; it is used for finitely many constants.)

*Reference actions.* Let $`E`$ consist of all regular and weak modes of $`\mathsf C_0,\dots,\mathsf C_m`$ and of the two switch modes of $`\mathsf C_m`$. For $`\nu\in E`$ let
```math
J^0_\nu=\rho_j:=\max(2^{-j},\rho)\ (\nu\in \mathsf C_j\text{ regular}),\quad J^0_\nu=g\rho_j\ (\nu\in \mathsf C_j\text{ weak}),\quad J_\nu^0=\rho_m\ (\nu\in \mathsf C_m\text{ switch mode}).\qquad(15.8)
```
So $`J_\nu^0\ge g\rho\ge\Lambda_*^{-101}`$ for all $`\nu\in E`$, and $`\frac12\le\rho_{j+1}/\rho_j\le1`$.

*Active harmonics.* All $`k\in𝒦`$ are neutral. So if the support of $`k`$ is not contained in $`E`$, then $`k`$ contains at least two modes outside $`E`$, counted with multiplicity (its part in some class of modes of a cell which is disjoint from $`E`$ is not zero and has the sum $`0`$). Hence the space $`\{w_\nu=0\ \forall\nu\notin E\}`$ is invariant for $`\Lambda+Z_4+P`$, and on it $`P`$ contains only the harmonics with support in $`E`$, the *active* ones. They are:

* the *permanent* harmonics $`𝒦_{per}`$: the elements of $`\tau^j𝒦_0`$, $`j\ge0`$, with support in $`E`$ (one representative of each pair $`\pm k`$, as in (15.1)); $`L^1_j=\tau^jL^1`$, $`0\le j\le m`$; $`L^2_j=\tau^{j-1}L^2`$ and $`L^3_j=\tau^{j-1}L^3`$ (in $`\mathsf C_{j-1}\cup \mathsf C_j`$), $`1\le j\le m`$; and $`S^0_m=\tau^mS^0`$, $`S^1_m=\tau^mS^1`$;
* the *tent harmonics* $`k^A_j,k^B_j,k^P_j,k^M_j`$, $`0\le j\le m`$.

Every mode belongs to at most $`C`$ active harmonics.

*Slow system.* As in (10.8) put $`I_\nu=\varepsilon^2J_\nu`$, $`\sigma=-\lambda\varepsilon^2t`$, $`\vartheta_\nu=\theta_\nu+\frac{\nu^2+2\lambdaℳ}{\lambda\varepsilon^2}\sigma`$, where $`ℳ=\sum I_\nu`$ is constant. Since $`\partial_{I_\nu}(\Lambda+Z_4)=\nu^2+2\lambdaℳ-\lambda I_\nu`$ and $`k\cdot\vartheta=k\cdot\theta`$ for $`k\inℛ`$, the equations are
```math
\frac{d\vartheta}{d\sigma}=\frac{\partial\mathsf H}{\partial J},\quad\frac{dJ}{d\sigma}=-\frac{\partial\mathsf H}{\partial\vartheta},\qquad\mathsf H=\tfrac12|J|^2-\frac P{\lambda\varepsilon^4}=\tfrac12|J|^2-\varepsilon^2\sum_{k}g_k\prod_\nu J_\nu^{|k_\nu|/2}\cos(k\cdot\vartheta),\qquad(15.9)
```
with the sum over the active harmonics. Let
```math
𝒩=\mathrm{span}\,\{𝟏_{r,j},𝟏_{w,j}\,(0\le j\le m),\ 𝟏_{s,m},\ 𝟏_{odd},\ n,\ n^2\}\subsetℝ^E,\qquadℍ=𝒩^\perp\subsetℝ^E .
```
By neutrality, resonance and (C6) all active $`k`$ are in $`ℍ`$, and $`J^0\in𝒩`$. So $`J^0+ℍ`$ is invariant. We write $`J=J^0+p`$ with $`p\inℍ`$, and $`x\inℍ`$ for the orthogonal projection of $`\vartheta`$.

*Truncation.* Let $`\Upsilon\in C^\infty(ℝ)`$ have values in $`[\frac14,4]`$ and bounded derivatives, with $`\Upsilon(r)=r`$ on $`[\frac12,2]`$. For active $`k`$ let
```math
w_k(p)=-g_k\,\varepsilon^2\prod_\nu\Big(J^0_\nu\,\Upsilon\big(1+\tfrac{p_\nu}{J_\nu^0}\big)\Big)^{|k_\nu|/2},\qquad\mathsf H(p,x)=\tfrac12|p|^2+\sum_kw_k(p)\cos(k\cdot x)\quad\text{on }ℍ\timesℍ.\qquad(15.10)
```
As long as $`\frac12\le J_\nu/J_\nu^0\le2`$ for all $`\nu\in E`$, the equations $`x'=\partial_p\mathsf H`$, $`p'=-\partial_x\mathsf H`$ are the projection of (15.9) (up to the constant $`\frac12|J^0|^2`$ in $`\mathsf H`$). We shall see that this holds for the orbit which we construct. $`w_k>0`$ for the permanent harmonics and for $`k^A_j,k^B_j`$, and $`w_k<0`$ for $`k^P_j,k_j^M`$.

*Size of the coefficients.* Let $`W_k=\varepsilon^2\prod_\nu(J_\nu^0)^{|k_\nu|/2}`$ for $`k\in𝒦_{per}`$ and $`w_j=\varepsilon^2g^2\rho_j^3`$ for $`0\le j\le m`$. The sum of the exponents $`\frac{|k_\nu|}2`$ is $`3`$; a permanent harmonic contains the factor $`g`$ with the exponent $`0`$ or $`1`$, a tent harmonic with the exponent $`2`$ (by (C5)). Hence
```math
W_k\ge\varepsilon^2g\rho^3=\frac wg\quad(k\in𝒦_{per}),\qquad w\le w_j\le w\Lambda_*^3 ,\qquad(15.11)
```
$`c\,W_k\le w_k(p)\le C\,W_k`$ for permanent $`k`$ and $`c\,w_j\le|w_k(p)|\le C\,w_j`$ for the tent harmonics of $`\mathsf C_j`$. Each derivative with respect to a component $`p_\nu`$ gives a factor $`\le C/J_\nu^0`$. As the modes of one $`k`$ lie in one cell or in two neighbouring cells, and $`k`$ contains weak modes with the total exponent $`0`$, $`1`$ or $`2`$, we get
```math
|\partial_pw_k|\le C\varepsilon^2,\qquad|\partial_pw_k|\le\frac C{g\rho}|w_k|,\qquad|\partial_p^2w_k|\le\frac{C\varepsilon^2}g .\qquad(15.12)
```
Since every mode belongs to at most $`C`$ active harmonics, (15.7) gives for small $`\varepsilon`$
```math
\big|\mathsf H-\tfrac12|p|^2\big|+|\partial_p\mathsf H-p|+|\partial_p^2\mathsf H-\mathrm{Id}|+|\partial_x\mathsf H|\le\varepsilon^{3/2}.\qquad(15.13)
```

### 15.5 The free directions and the spectral gap

For $`z\inℝ`$ and $`y=(y_0,\dots,y_m)\inℝ^{m+1}`$ put $`y_{m+1}:=0`$ and let $`v(z,y)\inℝ^E`$ be the vector which vanishes on the weak modes and on the switch modes, and
```math
v(z,y)|_{\mathsf C_j}=a_j\alpha_j+b_j\beta_j+y_{j+1}\gamma_j+2^{-j}z\,\zeta_j,\qquad a_j=y_{j+1}-y_j,\quad b_j=y_{j+1}+y_j-2^{-j}z\qquad(0\le j\le m).\qquad(15.14)
```
Let $`V_1=\{v(z,y)\}`$. By (C1) $`V_1\subsetℍ`$ and
```math
|v(z,y)|^2=10\sum_{j=0}^m\big(a_j^2+b_j^2+y_{j+1}^2+4^{-j}z^2\big);\qquad(15.15)
```
in particular $`\dim V_1=m+2`$. Let $`V_2=ℍ\ominus V_1`$, so $`ℍ=V_1\oplus V_2`$ orthogonally. We write
```math
x=v(z,y)+Q,\qquad z=z(x),\ y=y(x),\ Q=Q(x)\in V_2 .
```
By (15.15) $`|z(x)|\le|x|`$ and $`|Q(x)|\le|x|`$.

*Products.* By (C4) and (15.14) we have for all $`v=v(z,y)`$
```math
k\cdot v=0\quad\text{for all }k\in𝒦_{per},\qquad\text{i.e. }𝒦_{per}\subset V_2:\qquad(15.16)
```
this is clear for $`k\in\tau^j𝒦_0`$ and $`k=S^0_m`$; $`L^1_j\cdot v=a_j+b_j-2y_{j+1}+2^{-j}z=0`$; $`L^2_j\cdot v=y_j+a_j-y_{j+1}=0`$; $`L^3_j\cdot v=2^{-(j-1)}z-2\cdot2^{-j}z=0`$; $`S^1_m\cdot v=-y_{m+1}=0`$. For the tent harmonics
```math
k^A_j\cdot v=a_j,\qquad k^B_j\cdot v=b_j,\qquad k^P_j\cdot v=a_j+b_j,\qquad k_j^M\cdot v=a_j-b_j .\qquad(15.17)
```

**Lemma 15.1.** *$`\sum_{k\in𝒦_{per}}(k\cdot Q)^2\ge c\,(m+1)^{-4}|Q|^2`$ for all $`Q\in V_2`$.*

*Proof.* Let $`Q\inℝ^E`$ be arbitrary and $`\eta^2=\sum_{k\in𝒦_{per}}(k\cdot Q)^2`$. We show that there are $`a\in𝒩`$ and $`v\in V_1`$ with
```math
|Q-a-v|\le C(m+1)^2\eta .\qquad(15.18)
```
For $`Q\in V_2`$, which is orthogonal to $`𝒩`$ and $`V_1`$, this gives $`|Q|\le|Q-a-v|\le C(m+1)^2\eta`$.

*Windows.* For $`0\le j\le m-1`$ let $`\eta_j^2`$ be the sum of $`(k\cdot Q)^2`$ over $`k\in\tau^j𝒦_0`$. Then $`\sum_j\eta_j^2\le4\eta^2`$, since every $`k`$ belongs to at most two of the sets $`\tau^j𝒦_0`$, and $`𝒦_0`$ contains with $`k`$ also $`-k`$. By (C3), translated by $`44j`$, there is a function
```math
u_j=\sum_{i=j,j+1}\big(o_{j,i}𝟏_{r,i}+o'_{j,i}𝟏_{w,i}+a_{j,i}\alpha_i+b_{j,i}\beta_i+c_{j,i}\gamma_i+d_{j,i}\zeta_i\big)+h_j𝟏_{odd}+l_jn_j+q_jn_j^2,\qquad n_j:=n-44j,
```
with $`|Q-u_j|\le C\eta_j`$ on the regular and weak modes of $`\mathsf C_j\cup \mathsf C_{j+1}`$. (The space spanned by the $`15`$ functions is invariant under the translation by $`44j`$, because $`44`$ is even; so $`C`$ does not depend on $`j`$.) On $`\mathsf C_{j+1}`$ this gives $`|u_j-u_{j+1}|\le C(\eta_j+\eta_{j+1})`$. Since $`n_j=n_{j+1}+44`$, (C2) implies
```math
|h_{j+1}-h_j|+|q_{j+1}-q_j|+|l_{j+1}-l_j-88q_j|\le C(\eta_j+\eta_{j+1})\qquad(0\le j\le m-2).
```
Hence $`|h_j-h_0|+|q_j-q_0|\le C(m+1)^{1/2}\eta`$ and, by summation of $`l_{i+1}-l_i-88q_0`$, $`|l_j-l_0-88jq_0|\le C(m+1)^{3/2}\eta`$. Let $`a^{(0)}=h_0𝟏_{odd}+l_0n+q_0n^2`$. As $`l_0n+q_0n^2=q_0n_j^2+(l_0+88jq_0)n_j+\text{const}_j`$, we get for every cell $`\mathsf C_j`$, $`0\le j\le m`$ (from the window $`j`$ if $`j<m`$, and from the window $`m-1`$ if $`j=m`$), numbers $`o_j,o_j',c_j^\alpha,c_j^\beta,c_j^\gamma,c_j^\zeta`$ with
```math
\big|Q-a^{(0)}-o_j𝟏_{r,j}-o_j'𝟏_{w,j}-c_j^\alpha\alpha_j-c_j^\beta\beta_j-c_j^\gamma\gamma_j-c_j^\zeta\zeta_j\big|\le C\delta,\quad\delta:=(m+1)^{3/2}\eta,\quad\text{on the regular and weak modes of }\mathsf C_j.\qquad(15.19)
```

*Locks.* All $`k\in𝒦_{per}`$ are orthogonal to $`a^{(0)},𝟏_{r,j},𝟏_{w,j}`$, and $`|k\cdot Q|\le\eta`$. So (C4) and (15.19) give
```math
|c_j^\alpha+c_j^\beta-2c_j^\gamma+c_j^\zeta|\le C\delta\ (0\le j\le m),\quad|c_{j-1}^\gamma+c^\alpha_j-c_j^\gamma|\le C\delta,\quad|c^\zeta_{j-1}-2c_j^\zeta|\le C\delta\ (1\le j\le m).\qquad(15.20)
```
*Switch modes.* Let $`s_1,s_2`$ be the switch modes $`33,39`$ of $`\mathsf C_m`$ and $`t_i=(Q-a^{(0)})_{s_i}`$. Since $`S^0_m\perp a^{(0)}`$, (15.19) gives $`|t_1-t_2|\le|S^0_m\cdot Q|+C\delta\le C\delta`$, and then $`S_m^1`$ gives $`|c_m^\gamma|\le C\delta`$. Let $`o_s=t_1`$, so that $`Q-a^{(0)}-o_s𝟏_{s,m}`$ is $`\le C\delta`$ on $`\{s_1,s_2\}`$.

*End.* Let $`z=c_0^\zeta`$, $`y_{j+1}=c_j^\gamma`$ for $`0\le j\le m-1`$, $`y_{m+1}=0`$ and $`y_0=y_1-c_0^\alpha`$. From (15.20) and $`|c_m^\gamma|\le C\delta`$ we get, with $`a_j,b_j`$ as in (15.14), $`|c_j^\zeta-2^{-j}z|\le C\delta`$, $`|c_j^\alpha-a_j|\le C\delta`$, then $`|c_j^\beta-b_j|\le C\delta`$, and $`|c_j^\gamma-y_{j+1}|\le C\delta`$. So $`Q-a^{(0)}-\sum_j(o_j𝟏_{r,j}+o_j'𝟏_{w,j})-o_s𝟏_{s,m}-v(z,y)`$ is bounded by $`C\delta`$ on each of the $`m+1`$ cells, and its norm is $`\le C(m+1)^{1/2}\delta`$. This is (15.18). $`\square`$

*The operator $`𝒮`$.* By (15.16) $`\langle𝒮Q_1,Q_2\rangle=\sum_{k\in𝒦_{per}}W_k(k\cdot Q_1)(k\cdot Q_2)`$ defines a symmetric operator on $`V_2`$. By (15.11), Lemma 15.1 and (15.7)
```math
\lambda_*\le𝒮\le C\varepsilon^2,\qquad\lambda_*:=\Lambda_*^{-2}\frac wg=w\Lambda_*^{98},\qquad L_1\sqrt{\lambda_*}=\Lambda_*^{49}.\qquad(15.21)
```
Let $`\mathsf N(Q)=\langle𝒮^{1/2}Q,Q\rangle`$. Then
```math
\sqrt{\lambda_*}\,|Q|^2\le \mathsf N(Q),\qquad\sqrt{\lambda_*}\,\mathsf N(Q)\le\langle𝒮Q,Q\rangle;\qquad \mathsf N(Q)\le w^{1/2}\ \Rightarrow\ |Q|\le\Lambda_*^{-49/2}\le\Lambda_*^{-24}.\qquad(15.22)
```

### 15.6 Directions and the polygon

For $`x\in[0,\frac12]`$ let $`\theta_0(x)=x`$ and $`\theta_{j+1}(x)=\min(\theta_j(x),2^{-j}-\theta_j(x))`$, $`j\ge0`$. By induction $`0\le\theta_j\le2^{-j}`$, and each $`\theta_j`$ is a $`1`$-Lipschitz function of $`x`$ with $`\theta_j(2^{-m}ℤ)\subset2^{-m}ℤ`$ for $`j\le m+1`$. If $`x\in2^{-m}ℤ`$, then $`\theta_m\in\{0,2^{-m}\}`$ and so $`\theta_{m+1}=0`$. Let
```math
x_i=i\,2^{-m},\quad0\le i\le N:=2^{m-1},\qquad v_i=v\big(1,(\theta_0(x_i),\dots,\theta_m(x_i))\big)\in V_1,\qquad\hat n_i=\frac{v_i}{|v_i|}.\qquad(15.23)
```
Fix $`i`$, write $`\theta_j=\theta_j(x_i)`$, and let $`\varsigma_j=k^A_j`$ if $`\theta_j\le2^{-j-1}`$ and $`\varsigma_j=k_j^B`$ otherwise. Let $`\varsigma_j'`$ be the other one of the two vectors $`k_j^A,k_j^B`$. Let $`\beta_{i,j}=|2^{-j}-2\theta_j|`$. By (15.14) and (15.17), in the first case $`a_j=0`$, $`b_j=2\theta_j-2^{-j}`$, in the second case $`b_j=0`$, $`a_j=2^{-j}-2\theta_j`$. Hence
```math
\varsigma_j\cdot v_i=0,\qquad|\varsigma_j'\cdot v_i|=|k^P_j\cdot v_i|=|k^M_j\cdot v_i|=\beta_{i,j},\qquad\{|a_j|,|b_j|\}=\{0,\beta_{i,j}\},\qquad\beta_{i,j}\le2^{-j}.\qquad(15.24)
```
Further properties:

* (D1) $`2^mv_i`$ has integer components. $`10\le|v_i|^2\le30`$, by (15.15), $`\beta_{i,j}\le2^{-j}`$ and $`\theta_{j+1}\le2^{-j-1}`$.
* (D2) $`|v_i-v_{i-1}|\le C(m+1)^{1/2}2^{-m}`$, because $`\theta_j`$ is $`1`$-Lipschitz.
* (D3) On the regular modes of $`\mathsf C_j`$ the components of $`v_i`$ are at most $`2\cdot2^{-j}`$ in modulus; they vanish on the regular modes outside the patterns, on the weak modes and on the switch modes. By (C5) the components of $`v_i`$ at the modes of $`k_j^A,k^B_j,k^P_j,k^M_j`$ are at most $`\beta_{i,j}`$ in modulus.
* (D4) The component of $`v_i`$ at the mode $`38`$ (where $`\gamma=2`$) is $`2\theta_1(x_i)`$; it is $`0`$ for $`i=0`$ and $`1`$ for $`i=N`$.

*The polygon.* Let $`\mathsf g_0=0`$ and $`\mathsf g_{i+1}=\mathsf g_i+2\pi2^mv_i`$ for $`0\le i\le N`$. By (D1)
```math
\mathsf g_i\in V_1,\qquad k\cdot\mathsf g_i\in2\piℤ\ \text{ for all active }k,\qquad z(\mathsf g_i)=2\pi i2^m,\qquad|\mathsf g_{i+1}-\mathsf g_i|=2\pi2^m|v_i|\ge4L_1 .\qquad(15.25)
```

*Sections 15.7 to 15.11 (end of the proof of Theorem 7) are in [`NOTE-PART-3-2.md`](NOTE-PART-3-2.md).*

---

## 16. What this settles and what remains open

**Settled in the class $`𝒫`$** (gauge and translation invariant analytic perturbations of order six with bounded coefficients; statements which are uniform on classes of small data, without parameters and without exclusion of resonant data):

1. *The question of a fixed power* $`M>4`$ (Section 11 of Part 2, "Not settled", item 1 and the first half of item 3). No $`M>4`$ is admissible for all strips at the same time, none for Gevrey data and none for Sobolev data. For data with $`\sum\langle n\rangle^s|u_n(0)|\lesssim\varepsilon`$, $`s>1`$, the actions are stable up to the time $`c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{s-1/2}`$ (Corollary 4.1), and in general not up to the time $`\varepsilon^{-4}(\log\frac1\varepsilon)^{805(1+s)}`$ (Corollary 7.1). In this sense a gain by a power of the logarithm, as in Theorem 4, is of the right form for Sobolev data; the right power is not known.
2. *The picture for data in a strip.* $`M_c(a)\to4`$ as $`a\to0`$ (Corollary 7.2), $`\log M_c(a)/a\to1`$ as $`a\to\infty`$ (Corollary 6.1), and all powers are admissible for entire data (Theorems 1 and 5).

**Not settled.**

1. *Local nonlinearities.* The perturbation of Theorem 7 is not local. For the equations (0.3) the stability results of Parts 1 and 2 hold, but we do not know whether they are close to optimal.
2. *The exact size of the gain.* For Sobolev data the exponents $`s-\frac12`$ and $`805(1+s)`$ of the logarithm are far apart. For Gevrey data there remains the gap between $`(\log\frac1\varepsilon)^{\beta/2}`$ and $`(\log\frac1\varepsilon)^\beta`$ in the exponent, for narrow strips the gap between $`\varepsilon^{-4}\exp(c\sqrt{\log1/\varepsilon})`$ and $`\varepsilon^{-4-Ca}`$. In particular we do not know whether $`M_c(a)>4`$ for every $`a>0`$. (For $`e^a>6\sqrt5`$ this follows from Theorem 1.)
3. *A fixed profile.* The unstable data depend on $`\varepsilon`$ not only through a factor. (For data $`\varepsilon v_0`$ with one fixed profile $`v_0`$ see now `NOTE-PART-4-3.md`, Theorems 9 and 9′.)

**What is trivial.** Changes of the actions by $`o(\varepsilon^2)`$ for times $`\ll\varepsilon^{-4}`$. Also the inequality $`M_c(a)\ge4`$ is trivial. The point of Theorem 7 is that the trivial time is optimal up to the factor $`\Omega(\varepsilon)^{804}`$. This factor is $`\varepsilon^{-o(1)}`$ for Sobolev data and for Gevrey data, and at most $`\varepsilon^{-71000a}`$ for data in a strip of width $`a\le10^{-6}`$ (for small $`\varepsilon`$).

*Without the cubic term* ($`\lambda=0`$) the trivial time is reached by a local equation and with four modes: for $`iu_t+u_{xx}=\pm\nu|u|^4u`$ on the circle B. Grébert and L. Thomann (Ann. Inst. H. Poincaré C Anal. Non Linéaire 29 (2012), 455–477; arXiv:1111.6827v1, Theorem 1.3) construct solutions in which the actions of four modes change by a fixed amount within a time of order $`\nu^{-1}`$; for data of size $`\varepsilon`$ this is the time $`\varepsilon^{-4}`$. For $`\lambda\ne0`$ the quartic part $`Z_4`$, a definite quadratic form in the actions up to a function of the mass, stops this simple exchange. Theorem 7 says that for the class $`𝒫`$ and uniformly over the data this gains at most the factor $`\Omega(\varepsilon)^{804}`$.

## 17. What is new and what is due to others

*Due to others:* the question, the normal form, and the general variational method (Maupertuis–Jacobi principle, minimization of the length over a chain of sections, comparison of the gain at a corner with a barrier), which is standard for instability in finite dimension. The sources of the method are named in Section 12 of Part 2, and Section 13 there says what was read. For Theorem 7 the following works are the closest ones.

* *Geodesics and sections.* V. Kaloshin, M. Levi, M. Saprykina (Comm. Pure Appl. Math. 67 (2014), 748–775; arXiv:1104.0580v1, Section 2.2) treat a lattice of pendula in this way: orbits as geodesics of the Jacobi metric, a broken geodesic with corners in prescribed sections, an interior minimum of its length. V. Kaloshin and M. Levi (Bull. Amer. Math. Soc. 45 (2008), 409–427) use an action functional and a barrier function. Both papers name U. Bessi (Nonlinear Anal. 26 (1996), 1115–1135) and J. Mather as the origin of the variational approach. M. Berti, L. Biasco and P. Bolle (J. Math. Pures Appl. 82 (2003), 613–664) obtain the optimal diffusion time for a priori unstable systems.
* *Geodesics along a network of lines.* Metrics which are small along a network of straight lines, and geodesics which change from one of these lines to another one, go back to an example of G. A. Hedlund (Ann. of Math. 33 (1932), 719–739; not read). See V. Bangert (Ergodic Theory Dynam. Systems 10 (1990), 263–286; read: Section 5) for the minimal geodesics of such metrics on the three-dimensional torus, and M. Levi (ibid. 17 (1997), 187–203; read: the abstract) for the shadowing property of the geodesic flow of such a metric.
* *Many degrees of freedom.* J. Bourgain and V. Kaloshin (J. Funct. Anal. 229 (2005), 1–61; known to us through its abstract and through Section 1 of A. Bounemoura, Int. Math. Res. Not. IMRN 2012, no. 3, 685–716, arXiv:1006.2296v2) gave examples of perturbations of size $`\varepsilon`$ of quasi-convex integrable systems without long-time stability as soon as the dimension is as large as $`\log\frac1\varepsilon`$. In these examples the time of drift is even linear in $`\frac1\varepsilon`$, or $`\varepsilon^{-1-c}`$ for every $`c>0`$ in one of the analytic examples. So in finite dimension it was known that the trivial time is optimal up to such factors when there are about $`\log\frac1\varepsilon`$ degrees of freedom. Theorem 7 is a statement of this kind for one fixed perturbation of the cubic NLS in the class $`𝒫`$, with about $`\log\frac1\varepsilon`$ excited modes and the trivial time $`\varepsilon^{-4}`$. It fits the expectation, quoted in Section 12 of Part 2, that long-time stability for all small data should not extend to infinite dimension. See also J. Bourgain, J. Anal. Math. 80 (2000), 1–35, and Ergodic Theory Dynam. Systems 24 (2004), 1331–1357 (both not read), and, for smaller perturbations and polynomial times, the paper of Bounemoura.
* *Hamiltonian PDEs with constructed frequencies.* B. Yu and Y. Li (arXiv:2610.29307v1, October 2026; see also Section 12 of Part 2) prove stability times for Gevrey and logarithmic ultra-differentiable data and construct two fixed analytic non-local Hamiltonian equations on the circle with solutions of finite support whose norm is amplified, along a sequence $`\varepsilon_n\to0`$, in a time with a logarithm of the same order. There the linear frequencies are non-resonant and are constructed together with the nonlinear terms, and the times are beyond all powers of $`\frac1\varepsilon`$; here the linear and the quartic part are those of the cubic NLS, and the time is close to the trivial time $`\varepsilon^{-4}`$.

*New, to our knowledge:* Theorem 7 and its corollaries. The main points of the proof are (i) resonances of bounded order (sextics) in a chain of $`\sim\log\frac1\varepsilon`$ cells whose potential is maximal exactly on a network of lines, in which the directions are given by an iterated tent map, so that more than $`\frac1\varepsilon`$ directions ($`2^{m-1}+1`$) are available with a loss of only powers of $`\rho`$ in all forces (that geodesics can follow a network of lines is not new, see above; new is the way in which the network is produced); (ii) the identity (15.31), which realizes one step of the tent map by four sextics, together with the choice of the tent harmonics such that the four amplitudes agree at the corners; (iii) the use of weak modes, by which the forces that fix the network are stronger than the forces of the tents by a large power of $`\Lambda_*`$, although all coefficients of the perturbation are of order one; this is the reason why one perturbation $`F`$ works for all $`\varepsilon`$ and all weights.

## 18. Exact claims, the computer-assisted part, and delicate steps

*Claims.* Theorem 7, Corollary 7.1, Corollary 7.2. The proof of Theorem 7 uses from Part 1: Section 0, (1.1), (1.2), the construction of $`\Phi`$ in the proof of Lemma 1.1 (Correction T-6), and the definition (4.4) with the proof of $`F\in𝒫(C_0)`$ in 4.1. It uses from Part 2 only the slow variables of (10.8) and Lemma 10.2 (both restated, in 15.4 and 15.7). It does not use Theorems 1 to 6; these theorems and their corollaries are quoted only for comparison (introduction, Sections 14 and 16). The lower bound in Corollary 7.2 needs one step of the normal form.

*Computer-assisted part.* (C1)–(C6) in 15.2; `configB.py` (standard library, integer arithmetic, a few seconds with the argument `fast`; without it, it also prints a floating point illustration of Lemma 15.1 and of (15.24)). Everything else is by hand. The script `illustration_network.py` (numpy and scipy) is not used in the proof. It minimizes the Jacobi length numerically in the reduced model on $`V_1`$ ($`Q=0`$, equal and constant coefficients) for small $`m`$ and shows the orbit which turns from each direction $`v_i`$ into the next one near $`\mathsf g_i`$.

*Delicate steps.*

1. *Only one property of the harmonics which are not supported in $`E`$ is used:* by neutrality such a harmonic contains at least two modes outside $`E`$, counted with multiplicity (15.4). In particular $`S^0,S^1`$ act only in the last cell, because only there the switch modes are excited; this is what gives $`y_{m+1}=0`$.
2. *Exponents of* $`g`$ (15.11): $`0`$ or $`1`$ for the permanent harmonics, exactly $`2`$ for the four tent harmonics. The bounds (15.12) for the derivatives with respect to the small actions of the weak modes.
3. *Lemma 15.1:* the summation over the windows (the linear terms $`l_j`$ must be compared after the shift by $`44`$), and the end of the chain ($`S^0_m,S^1_m`$).
4. *(15.24) and (15.32):* for every direction one of the phases $`A,B`$ is constant along the edge, and the other three phases of the level have the same speed $`\beta_{i,j}`$. For slow levels the four amplitudes must agree up to $`O(\varepsilon^{1/2})`$; this holds because the components of $`v_i`$ at all modes of the tent harmonics are bounded by $`\beta_{i,j}`$ (D3). For fast levels no agreement is needed, since the three oscillating terms are removed by $`\chi_i`$.
5. *Lemma 15.2:* the error terms linear in $`|Q|`$ (the phases of $`k^P_j`$ and $`k^M_j`$ are $`A\pm B`$ only up to $`O(|Q|)`$) are absorbed by $`\lambda_*|Q|^2`$. Here $`g\ll1`$, i.e. $`\lambda_*\gg w`$, is needed. The same is used for the confinement $`|Q|<\frac14`$ in Lemma 15.6(a), and in (15.22), which makes $`Q`$ small on $`𝒢`$ (Lemmas 15.4 and 15.5).
6. *Lemma 15.4:* the deviation from the straight line is controlled by $`ℐ`$ itself; the argument from $`y_{m+1}=0`$ down to $`y_0`$; (15.38) covers all speeds $`b'`$, so that no lower bound for the speed of the slow phases is needed.
7. *Step 1 in 15.10:* all bad corners of one block are replaced at the same time. If only $`\xi_{i_0}`$ were replaced, the upper bound for the new sum would contain $`E_+(\xi_{i_0\pm1})`$ of bad neighbours, which can be as large as $`C_6w^{1/2}(\Lambda_*^4/100+1)`$. This is much more than the barrier $`w^{1/2}\Lambda_*^{-3}`$ at $`i_0`$. The bound (15.28) for $`|p_i-p_{i-1}|`$ holds although $`h_i`$ and $`h_{i-1}`$ contain different terms.
8. *Uniformity:* all constants are absolute; $`\varepsilon_0`$ depends only on $`K`$ and $`\lambda`$. The choice of the exponents is summarized here:

| quantity | size | used for |
|---|---|---|
| $`g`$ | $`\Lambda_*^{-100}`$ | stiffness of $`Q`$: $`\lambda_*=w\Lambda_*^{98}`$ |
| $`2^{-m}`$ | $`\sim w^{1/2}\Lambda_*^{-32}`$ | corner gain $`\le2w^{1/2}\Lambda_*^{-31}`$ |
| $`\omega_f`$ | $`w^{1/2}\Lambda_*^{40}`$ | $`\lvert\chi_i\rvert\le w^{1/2}\Lambda_*^{-36}`$, $`\lvert\nabla\chi_i\rvert^2\le w\Lambda_*^{-73}`$ |
| $`e`$ | $`w\Lambda_*^{-64}`$ | $`e\,2^m\le2w^{1/2}\Lambda_*^{-32}`$ |
| $`c_4\,\cdot`$ barrier on $`\partial𝒢`$ | $`\ge w^{1/2}\Lambda_*^{-3}`$ | against $`E_+`$ of the two good neighbours $`\le2w^{1/2}\Lambda_*^{-7}`$ |
| $`c_4\,\cdot`$ barrier outside $`𝒢'`$ | $`\ge w^{1/2}\Lambda_*^{-27}`$ | against all other errors per corner $`\le10\,w^{1/2}\Lambda_*^{-30}`$ |
