*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that knew only the statements of three claims, not `NOTE.md`: Claims 1 and 2 are Corollaries 1.1 and 1.2 of `NOTE.md` (there with another bound for the width of the strip), Claim 3 is Theorem 2 of `NOTE.md`. The coordinating AI agent read the text line by line and found no error. Theorems 1, 3 and 4 go beyond the three claims; a third AI agent audited the whole text in a hostile way and found it valid: `AUDIT-OF-INDEPENDENT-PROOF-1.md`. Its corrections, which concern only wording, credit and references in Sections 1 and 11, are made in the text. The text is unrefereed, and no human has checked it. sha256 of the original file: a35859fb70dbadfc49ac2e7eb6be1832e00e3467e34cb356bede30823d07446e; apart from these corrections only the title, one sentence on the files that were read, the way in which the formulas are written and the division into two files (for the display on GitHub) are changed. The programs are in the folder `checks` (names that begin with `proof1-`).*

# Long-time stability of all actions for small solutions of the perturbed cubic NLS on the circle

**One text in two files.** GitHub does not show more than a certain number of formulas in one page. Therefore this text is divided. The two files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| 1. Setting and results | this file |
| 2. Preliminaries | this file |
| 3. Hamiltonians whose coefficients are functions of the actions | this file |
| 4. First normal form | this file |
| 5. Geometry of resonances | this file |
| 6. Second normal form | [`INDEPENDENT-PROOF-1-2.md`](INDEPENDENT-PROOF-1-2.md) |
| 7. Data with a resonance gap; proof of Theorem 1 | [`INDEPENDENT-PROOF-1-2.md`](INDEPENDENT-PROOF-1-2.md) |
| 8. Proof of the corollaries | [`INDEPENDENT-PROOF-1-2.md`](INDEPENDENT-PROOF-1-2.md) |
| 9. Proof of Theorem 2 by compactness | [`INDEPENDENT-PROOF-1-2.md`](INDEPENDENT-PROOF-1-2.md) |
| 10. Re-centring: proof of Theorems 3 and 4 | [`INDEPENDENT-PROOF-1-2.md`](INDEPENDENT-PROOF-1-2.md) |
| 11. What this does and does not settle; attribution; delicate points | this file |

**Verdict: SOLVED-CLAIM.** Claims 1, 2 and 3 of the task are all true. Claim 1 holds with the explicit value $`a_0(M)=\log(108(M+6))`$ ($`M`$ an integer). Claim 3 holds in the stronger form with the weights $`\langle n\rangle^2`$ in the sum, and with a rate that is uniform in $`F\in P(C_0)`$. In addition I prove a result for analytic data in an *arbitrarily narrow* strip, for times $`\varepsilon^{-4}\exp(c\sqrt{\log(1/\varepsilon)})`$ (Theorem 4). The proofs are self-contained: they use only Picard–Lindelöf, Gronwall, Cauchy estimates, Young's inequality, the differentiability almost everywhere of Lipschitz functions, and Arzelà–Ascoli.

---

## 1. Setting and results

**Notation.** $`\langle n\rangle=(1+n^2)^{1/2}`$; $`\|u\|=\|u\|_1=(\sum_n\langle n\rangle^2|u_n|^2)^{1/2}`$ is the $`H^1`$ norm; $`|x|_p`$ is the norm of $`\ell^p`$; $`I_n=|u_n|^2`$; $`h_0(u)=\sum_n n^2|u_n|^2`$, $`L(u)=\sum_n|u_n|^2`$, so that $`\|u\|^2=h_0(u)+L(u)`$. The equations are $`i\dot u_n=\partial H/\partial\bar u_n`$ with
```math
H=h_0+\frac\lambda2\sum_{n_1+n_2=m_1+m_2}u_{n_1}u_{n_2}\bar u_{m_1}\bar u_{m_2}+F,\qquad \lambda\inℝ\setminus\{0\},\quad F\in P(C_0),
```
where $`P(C_0)`$ is the class of the task: $`F=\sum_{j\ge3}F_{2j}`$ is real valued, $`F_{2j}=\sum f_{n,m}u_{n_1}\cdots u_{n_j}\bar u_{m_1}\cdots\bar u_{m_j}`$ over $`n,m\inℤ^j`$ with $`\sum n_i=\sum m_i`$, and $`|f_{n,m}|\le C_0^j`$. We may assume $`C_0\ge1`$. Replacing $`f_{n,m}`$ by $`(f_{n,m}+\overline{f_{m,n}})/2`$ changes neither the real valued function $`F`$ nor the bound, so we also assume $`f_{m,n}=\overline{f_{n,m}}`$.

**The claims.** *Claim 1:* for every $`M`$ there is $`a_0(M)`$ such that for all $`a>a_0(M)`$, $`K_0`$, $`F\in P(C_0)`$ there are $`\delta>0`$, $`C`$, $`\varepsilon_0`$ with: if $`|u_n(0)|\le K_0\varepsilon e^{-a|n|}`$ for all $`n`$ and $`0<\varepsilon\le\varepsilon_0`$, then $`\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}`$ for $`|t|\le\varepsilon^{-M}`$. *Claim 2:* the same conclusion for every $`M`$, if $`u(0)=\varepsilon v`$ with $`v`$ in a bounded set of the space of entire functions ($`|v_n|\le K_ae^{-a|n|}`$ for every $`a>0`$). *Claim 3:* for every $`S`$, $`\sup\{\varepsilon^{-2}\sum_n|I_n(t)-I_n(0)|:\|u(0)\|\le\varepsilon,|t|\le S\varepsilon^{-4}\}\to0`$ as $`\varepsilon\to0`$.

**Theorem 1.** Let $`M\ge1`$ be an integer, $`R\ge1`$ and $`B:=108(M+6)`$. There are $`C\ge1`$ and $`\varepsilon_0\in(0,1)`$, depending only on $`M,R,\lambda,C_0`$, with the following property. Let $`F\in P(C_0)`$, $`0<\varepsilon\le\varepsilon_0`$, $`0<\tau<\frac14`$, and let $`A\subsetℤ`$ be a finite set with
```math
B^{\#A}\le\varepsilon^{-\frac14+\tau}. \qquad(1.1)
```
Let $`\|u(0)\|\le R\varepsilon`$. Then the solution is global, and for all $`|t|\le\varepsilon^{-M}`$:
```math
\text{(a) if }\sum_{n\notin A}|u_n(0)|^2\le\varepsilon^{2+\frac14},\text{ then }\sum_n|I_n(t)-I_n(0)|\le C(1+\#A)^{1/2}\,\varepsilon^{2+\tau}; \qquad(1.2)
```
```math
\text{(b) if }\sum_{n\notin A}\langle n\rangle^2|u_n(0)|^2\le\varepsilon^{2+\frac14},\text{ then }\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C(1+\#A)^{1/2}a_*\,\varepsilon^{2+\tau},\quad a_*:=\max_{n\in A\cup\{0\}}\langle n\rangle^2. \qquad(1.3)
```

By (1.1), $`\#A\le\log(1/\varepsilon)`$, so $`(1+\#A)^{1/2}`$ is only logarithmic. The theorem covers all small $`H^1`$ data with at most $`c(M)\log(1/\varepsilon)`$ active modes, wherever these modes are (in (b) at the price of the factor $`a_*`$) and however the energy is distributed among them.

**Corollary 1 (Claim 1).** Let $`M\ge1`$ be an integer, $`a>a_0(M):=\log(108(M+6))`$, $`K_0>0`$, $`F\in P(C_0)`$. There are $`\delta>0`$, $`C`$, $`\varepsilon_0>0`$, depending only on $`M,a,K_0,\lambda,C_0`$, such that $`|u_n(0)|\le K_0\varepsilon e^{-a|n|}`$ for all $`n`$ and $`0<\varepsilon\le\varepsilon_0`$ imply $`\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}`$ for all $`|t|\le\varepsilon^{-M}`$. (For real $`M`$ use the next integer.)

**Corollary 2 (Claim 2).** Let $`𝒱`$ be a set of sequences such that for every $`a>0`$ there is $`K_a`$ with $`|v_n|\le K_ae^{-a|n|}`$ for all $`v\in𝒱`$, $`n\inℤ`$. For $`u(0)=\varepsilon v`$, $`v\in𝒱`$, the conclusion of Corollary 1 holds for every $`M`$, with constants depending only on $`M,(K_a)_a,\lambda,C_0`$. Moreover there is $`T(\varepsilon)`$, with $`\varepsilon^MT(\varepsilon)\to\infty`$ for every $`M`$, such that $`\sup_{v\in𝒱}\sup_{|t|\le T(\varepsilon)}\varepsilon^{-2}\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\to0`$ as $`\varepsilon\to0`$.

**Theorem 2 (Claim 3, with weights).** For every $`F\in P(C_0)`$ and every $`S>0`$
```math
\sup\Big\{\varepsilon^{-2}\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\;:\;\|u(0)\|\le\varepsilon,\ |t|\le S\varepsilon^{-4}\Big\}\longrightarrow0\qquad(\varepsilon\to0).
```

**Theorem 3 (Claim 3 with a rate).** There are $`C,\varepsilon_0`$, depending only on $`\lambda,C_0`$, such that for all $`F\in P(C_0)`$, $`0<\varepsilon\le\varepsilon_0`$, $`\|u(0)\|\le\varepsilon`$ and $`t\inℝ`$
```math
\sum_n|I_n(t)-I_n(0)|\le C\varepsilon^2\,\frac{1+\varepsilon^4|t|}{\log(1/\varepsilon)},\qquad \sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2\,\frac{1+\varepsilon^4|t|}{(\log(1/\varepsilon))^{5/44}} .
```

**Theorem 4 (analytic data in an arbitrary strip).** Let $`a>0`$, $`K_0>0`$. There are $`c\in(0,1)`$, $`C`$, $`\varepsilon_0>0`$, depending only on $`a,K_0,\lambda,C_0`$, such that for all $`F\in P(C_0)`$, $`0<\varepsilon\le\varepsilon_0`$ and all data with $`|u_n(0)|\le K_0\varepsilon e^{-a|n|}`$, $`n\inℤ`$,
```math
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+c}\qquad\text{for all }|t|\le\varepsilon^{-4}\exp\!\big(c\,(\log\tfrac1\varepsilon)^{1/2}\big).
```

Theorem 3 implies Theorem 2. So Claim 3 is proved twice, by two different arguments that share the first normal form (Sections 2–4) and, for the weighted sums, the high-mode estimate 9B: a short one by compactness (Section 9), and a quantitative one (Section 10). Claims 1 and 2 need only Sections 2–8.

**Idea.** (a) A polynomial normal form removes the monomials that do not commute with $`h_0`$. What remains is $`h_0+\lambda\varepsilon^2(L^2-\frac12|J|_2^2)`$ plus terms of size $`\varepsilon^4`$ commuting with $`h_0`$; here $`J_n=\varepsilon^{-2}I_n`$, and, up to a common one and the integers $`n^2`$, the angles have the small frequencies $`\lambda\varepsilon^2J_n`$. (b) *For times $`\varepsilon^{-M}`$ only monomials of bounded degree matter*, so only resonances $`k\cdot J\approx0`$ with $`|k|_1\le2r(M)`$ matter. A greedy choice produces a subspace $`W`$ such that the datum is $`\delta`$-close to $`W^\perp`$ and $`K\delta`$-far from all resonances $`k\notin W`$. Because Gram determinants of integer vectors are $`\ge1`$, this costs only a factor $`\mathrm{const}^{\nu}`$ for $`\nu`$ active modes (Lemma 5.1), and not $`\nu^{\nu}`$ or $`\mathrm{const}^{\nu^2}`$; for $`\nu\le c(M)\log(1/\varepsilon)`$ this is a small power of $`1/\varepsilon`$. (c) A second normal form, with coefficients that are rational in $`J`$, removes all monomials with $`k\notin W`$. (d) Then the actions can move only along $`W`$, and definiteness of $`|J|_2^2`$ with conservation of energy confines them. For Claim 3, (b)–(d) are replaced by this argument: in the slow time $`s=\varepsilon^4t`$ the actions form a Lipschitz curve whose velocity is a combination of the resonances $`k`$ with $`k\cdot J(s)\approx0`$, while $`k\cdot J=0`$ on a set of times forces $`k\cdot J'=0`$ at almost all of these times; hence $`|J'|^2=0`$. For Theorems 3 and 4 the resonance analysis is applied only to the $`c\log(1/\varepsilon)`$ lowest modes; resonances that involve higher modes move the actions with a small speed $`\varepsilon^4\alpha`$ and almost orthogonally to $`J`$; on time intervals of length $`\sim\delta/(\varepsilon^4\alpha)`$ the actions move by at most $`4\delta`$, and one re-centres the normal form after each interval.

---

## 2. Preliminaries

**2A. Index sets and sums.** For nonnegative sequences on $`ℤ`$
```math
|a|_1\le2\|a\|,\qquad \|a^{1}*\cdots*a^{p}\|\le p\,2^{p-1}\|a^{1}\|\cdots\|a^{p}\|, \qquad(2.1)
```
because $`\sum\langle n\rangle^{-2}=\pi\coth\pi<4`$, $`\langle n_1+\dots+n_p\rangle\le\sum\langle n_i\rangle`$, and $`|b*a^2*\cdots*a^p|_2\le|b|_2|a^2|_1\cdots|a^p|_1`$. Let $`𝒵_j=\{(n,m)\inℤ^j\timesℤ^j:\sum n_i=\sum m_i\}`$ and for $`(n,m)\in𝒵_j`$
```math
v^{(n,m)}=\prod_{i=1}^jv_{n_i}\bar v_{m_i},\qquad k(n,m)=\sum_{i=1}^j(e_{n_i}-e_{m_i}),\qquad \Omega(n,m)=\sum_{i=1}^j(n_i^2-m_i^2)=\sum_l l^2k_l(n,m).
```
Then $`k(n,m)`$ is an integer vector, $`\sum_lk_l=0`$, $`|k|_2\le|k|_1\le2j`$, $`k(m,n)=-k(n,m)`$. Moreover
```math
\sum_{(n,m)\in𝒵_j}|v^{(n,m)}|\le(2\|v\|)^{2j}. \qquad(2.2)
```
For each position $`i`$ the sequence $`l\mapsto\sum_{(n,m)\in𝒵_j,\,m_i=l}|v^{(n,m)}/\bar v_{m_i}|`$ (the product without the factor $`\bar v_{m_i}`$) is a convolution of $`2j-1`$ sequences $`(|v_n|)_n`$ or $`(|v_{-n}|)_n`$, so by (2.1)
```math
\text{its norm }\|\cdot\|\text{ is}\le(2j-1)(2\|v\|)^{2j-2}\|v\|,\ \text{ and the same holds with }n_i\text{ instead of }m_i. \qquad(2.3)
```
By (2.3) and Cauchy–Schwarz
```math
\sum_{(n,m)\in𝒵_j}\sum_{i=1}^j(\langle n_i\rangle^2+\langle m_i\rangle^2)\,|v^{(n,m)}|\le4j^2(2\|v\|)^{2j}. \qquad(2.4)
```

**2B. Hamiltonian formalism.** For $`\Gamma\inℕ`$ let $`V_\Gamma=\{v:v_n=0\text{ for }|n|>\Gamma\}`$ and let $`\Pi_\Gamma`$ be the projection onto it. All functions on $`V_\Gamma`$ below are real valued and real analytic on open sets. Put $`X_G=(-i\,\partial G/\partial\bar v_l)_l`$; then $`i\dot v_l=\partial G/\partial\bar v_l`$ is $`\dot v=X_G(v)`$. Put
```math
\{\Psi,G\}:=d\Psi[X_G]=-i\sum_l\Big(\frac{\partial\Psi}{\partial v_l}\frac{\partial G}{\partial\bar v_l}-\frac{\partial\Psi}{\partial\bar v_l}\frac{\partial G}{\partial v_l}\Big),\qquad |\{\Psi,G\}(v)|\le2\|X_\Psi(v)\|\,\|X_G(v)\|, \qquad(2.5)
```
the inequality because $`d\Psi[\xi]=2\,\mathrm{Re}\sum_l\partial_{v_l}\Psi\,\xi_l`$. The second expression defines $`\{\Psi,G\}`$ also for complex valued functions such as monomials; it is complex bilinear, and $`\{\Psi,G\}=d\Psi[X_G]`$ holds for complex valued $`\Psi`$ and real valued $`G`$. Write $`J_l=J_l(v)=|v_l|^2`$. Then $`\{J_l,G\}=2\,\mathrm{Re}(\bar v_l(X_G)_l)`$, hence
```math
\sum_l\langle l\rangle^2|\{J_l,G\}(v)|\le2\|v\|\,\|X_G(v)\|. \qquad(2.6)
```
From the definition $`\{J_l,v^{(n,m)}\}=i\,k_l(n,m)v^{(n,m)}`$. So for $`C^1`$ functions $`g,\tilde g`$ of $`J`$
```math
\{g(J),v^{(n,m)}\}=i\,\big(k(n,m)\cdot\nabla g(J)\big)v^{(n,m)},\qquad \{g(J),\tilde g(J)\}=0. \qquad(2.7)
```
In particular $`\{h_0,v^{(n,m)}\}=i\Omega(n,m)v^{(n,m)}`$, $`\{L,v^{(n,m)}\}=0`$, $`\{|J|_2^2,v^{(n,m)}\}=2i(k(n,m)\cdot J)v^{(n,m)}`$. If $`\Phi`$ is symplectic with invertible differential, then $`X_{G\circ\Phi}(v)=D\Phi(v)^{-1}X_G(\Phi(v))`$; so if $`v(t)=\Phi(w(t))`$ with $`w`$ of class $`C^1`$, then $`\dot v=X_G(v)`$ if and only if $`\dot w=X_{G\circ\Phi}(w)`$.

**2C. Cauchy problem and truncation.** The truncated system is the Hamiltonian system of $`H|_{V_\Gamma}`$. It has the same form as the full one, all indices being restricted to $`[-\Gamma,\Gamma]`$.

*Lemma 2.1.* There is $`\varepsilon_*>0`$, depending only on $`\lambda,C_0`$, such that for $`\|u(0)\|\le\eta\le\varepsilon_*`$:
(a) for every $`\Gamma`$ the truncated system with datum $`\Pi_\Gamma u(0)`$ has a global solution $`u^\Gamma`$, and $`\|u^\Gamma(t)\|\le2\eta`$ for all $`t`$;
(b) the full system has a unique solution $`u\in C(ℝ;H^1)`$ (in the sense of Duhamel's formula), $`\|u(t)\|\le2\eta`$, and $`\sup_{|t|\le T}\|u(t)-u^\Gamma(t)\|\to0`$ as $`\Gamma\to\infty`$ for every $`T`$.

*Proof.* Let $`f(u)=\partial(H-h_0)/\partial\bar u`$. By (2.2), (2.3) and multilinearity there are $`r_0,\Lambda>0`$ (depending on $`\lambda,C_0`$) with $`|(H-h_0)(u)|\le \Lambda\|u\|^4`$, $`\|f(u)\|\le \Lambda\|u\|^3`$, $`\|f(u)-f(u')\|\le \Lambda\|u-u'\|`$ for $`\|u\|,\|u'\|\le r_0`$. Let $`3\eta\le r_0`$, $`17\Lambda\eta^2<3`$.
(a) The truncated system is the ODE $`i\dot u_n=n^2u_n+(\Pi_\Gamma f(u))_n`$ on $`V_\Gamma`$. $`H`$ and $`L`$ are conserved, and $`\|u\|^2=L+h_0`$; hence $`\|u^\Gamma(t)\|^2\le\|u^\Gamma(0)\|^2+\Lambda\|u^\Gamma(0)\|^4+\Lambda\|u^\Gamma(t)\|^4`$ as long as $`\|u^\Gamma(t)\|\le r_0`$. At a first time with $`\|u^\Gamma(t)\|=2\eta`$ we would get $`4\eta^2\le\eta^2+17\Lambda\eta^4`$, which is impossible.
(b) Let $`u\in C([-T,T];H^1)`$ be a solution with $`\|u\|\le3\eta`$, and $`U(t)=\mathrm{diag}(e^{-in^2t})`$, an isometry. Then $`u(t)-u^\Gamma(t)=U(t)(1-\Pi_\Gamma)u(0)-i\int_0^tU(t-s)\big[(1-\Pi_\Gamma)f(u(s))+\Pi_\Gamma(f(u(s))-f(u^\Gamma(s)))\big]ds`$. The set $`\{f(u(s)):|s|\le T\}`$ is compact in $`H^1`$, so $`\sup_s\|(1-\Pi_\Gamma)f(u(s))\|\to0`$, and Gronwall gives $`u^\Gamma\to u`$ uniformly on $`[-T,T]`$. Hence $`\|u\|\le2\eta`$ on $`[-T,T]`$. By the contraction principle, from every point of norm $`\le2\eta`$ there starts a solution of norm $`\le3\eta`$ on a time interval whose length depends only on $`\eta,\Lambda`$; so $`u`$ extends to all times. If $`\tilde u`$ is another solution with the same datum, then by Gronwall $`\tilde u=u`$ on every interval around $`0`$ on which $`\|\tilde u\|\le r_0`$; as $`\|u\|\le2\eta<r_0`$, the set of times $`t`$ such that $`\tilde u=u`$ on $`[0,t]`$ is open and closed. $`\square`$

Consequently **it suffices to prove the estimates of Theorems 1–4 for truncated solutions, with constants independent of $`\Gamma`$**: the hypotheses pass to $`\Pi_\Gamma u(0)`$, and for fixed $`t`$ we can let $`\Gamma\to\infty`$ because $`\sum\langle n\rangle^2\big||u_n|^2-|u^\Gamma_n|^2\big|\le\|u-u^\Gamma\|(\|u\|+\|u^\Gamma\|)`$. *From now on $`\Gamma`$ is fixed, all indices are in $`[-\Gamma,\Gamma]`$, $`ℝ^{2\Gamma+1}`$ carries the Euclidean norm $`|\cdot|_2`$, and no constant depends on $`\Gamma`$.*

**2D. Scaling.** $`v=u/\varepsilon`$ solves the Hamiltonian system on $`V_\Gamma`$ with Hamiltonian $`\varepsilon^{-2}H(\varepsilon v)`$, that is
```math
ℋ=h_0+\varepsilon^2T_4+\sum_{j\ge3}\varepsilon^{2j-2}F_{2j},\qquad T_4=\frac\lambda2\sum_{n_1+n_2=m_1+m_2}v_{n_1}v_{n_2}\bar v_{m_1}\bar v_{m_2}. \qquad(2.8)
```
If $`\|u(0)\|\le R\varepsilon\le\varepsilon_*`$, then $`\|v(t)\|\le2R`$ for all $`t`$. By (2.2), for $`\|v\|\le5R`$ and $`\varepsilon`$ small (depending on $`R,\lambda,C_0`$),
```math
|ℋ(v)-h_0(v)|\le C(R,\lambda,C_0)\,\varepsilon^2. \qquad(2.9)
```

---

## 3. Hamiltonians whose coefficients are functions of the actions

Fix $`J^0\inℝ^{2\Gamma+1}`$ and let $`B_\rho=\{J\inℂ^{2\Gamma+1}:|J-J^0|_2<\rho\}`$. For $`j\ge2`$ let $`𝒫_j(\rho)`$ be the set of families $`(f_{n,m})`$, indexed by the $`(n,m)\in𝒵_j`$ with entries in $`[-\Gamma,\Gamma]`$, of bounded holomorphic functions on $`B_\rho`$ which are *real*: $`f_{m,n}(J)=\overline{f_{n,m}(\bar J)}`$. Put $`[F]_\rho=\sup_{(n,m)}\sup_{B_\rho}|f_{n,m}|`$. The family defines the real valued function
```math
F(v)=\sum_{(n,m)}f_{n,m}(J(v))\,v^{(n,m)}\qquad\text{on }\{v\in V_\Gamma:|J(v)-J^0|_2<\rho\}.
```
The same letter denotes the family and the function; norms, degrees and splittings always refer to the family that is given by the construction (a function may have several families). If a real valued function is given by a family that is bounded by $`c`$ but not real, then it is also given by the family $`\frac12(f_{n,m}(J)+\overline{f_{m,n}(\bar J)})`$, which is real and bounded by $`c`$; we always pass to it. Families with constant coefficients are called *constant*; for them $`\rho`$ plays no role. For finite sums $`F=\sum_jF_j`$, $`F_j\in𝒫_j(\rho)`$, put $`[F]_\rho=\sum_j[F_j]_\rho`$. "$`F`$ contains only monomials with a property" means that $`f_{n,m}=0`$ for all other $`(n,m)`$. Since $`k(m,n)=-k(n,m)`$, the part of a real family with $`\Omega(n,m)=0`$, or with $`k(n,m)`$ in a given subspace, is a real family.

**Lemma 3.1.** Let $`F=\sum_{2\le j\le D}F_j`$, $`F_j\in𝒫_j(\rho)`$, $`0<\sigma<\rho`$, $`\sigma\le1`$, $`v\in V_\Gamma`$, $`\|v\|\le R_*`$. With $`C=C(D,R_*)`$:
(a) if $`|J(v)-J^0|_2<\rho`$, then $`|F(v)|\le C[F]_\rho`$ and $`\sum_l\langle l\rangle^2|\{J_l,F\}(v)|\le C[F]_\rho`$;
(b) if $`|J(v)-J^0|_2<\rho-\sigma`$, then $`\|X_F(v)\|\le C\sigma^{-1}[F]_\rho`$;
(c) if $`|J(v)-J^0|_2<\rho-\sigma`$, then $`\|DX_F(v)\|\le C\sigma^{-2}[F]_\rho`$ (operator norm with respect to $`\|\cdot\|`$).
For constant families (b) and (c) hold for all $`\|v\|\le R_*`$ with $`\sigma=1`$.

*Proof.* (a) The first bound is (2.2). By (2.7) $`\{J_l,F\}=\sum i\,k_l(n,m)f_{n,m}(J)v^{(n,m)}`$, and $`\sum_l\langle l\rangle^2|k_l(n,m)|\le\sum_i(\langle n_i\rangle^2+\langle m_i\rangle^2)`$; use (2.4).
(b) $`i(X_F)_l=\sum f_{n,m}(J)\,\partial v^{(n,m)}/\partial\bar v_l+v_l\sum(\partial f_{n,m}/\partial J_l)(J)\,v^{(n,m)}`$. By (2.3) the first sum has norm $`\le\sum_j[F_j]_\rho\,j(2j-1)(2R_*)^{2j-1}`$. By Cauchy's estimate $`|\partial f_{n,m}/\partial J_l|\le[F_j]_\rho/\sigma`$, so by (2.2) the second term is at most $`|v_l|\,\sigma^{-1}\sum_j[F_j]_\rho(2R_*)^{2j}`$.
(c) Differentiate in a direction $`\xi`$, $`\|\xi\|=1`$. Then $`dJ[\xi]_l=2\,\mathrm{Re}(\bar v_l\xi_l)`$, $`|dJ[\xi]|_2\le2R_*`$. By Cauchy's estimates, on $`B_{\rho-\sigma}`$ we have $`|\nabla f\cdot\eta|\le\sigma^{-1}|\eta|_2[f]_\rho`$ and $`|\partial_{J_l}(\nabla f\cdot\eta)|\le4\sigma^{-2}|\eta|_2[f]_\rho`$. The product rule gives terms of the five kinds $`f\,D_\xi(\partial v^{(n,m)}/\partial\bar v_l)`$, $`(\nabla f\cdot dJ[\xi])\,\partial v^{(n,m)}/\partial\bar v_l`$, $`(\partial_{J_l}f)\xi_lv^{(n,m)}`$, $`(\partial_{J_l}f)v_lD_\xi v^{(n,m)}`$, $`\partial_{J_l}(\nabla f\cdot dJ[\xi])\,v_lv^{(n,m)}`$. They are estimated as in (b), with one factor $`v`$ in the convolutions replaced by $`\xi`$ where necessary; the worst factor is $`\sigma^{-2}`$. $`\square`$

**Lemma 3.2.** Let $`F\in𝒫_i(\rho)`$, $`G\in𝒫_j(\rho)`$, $`0<\sigma<\rho`$. Then $`\{F,G\}=\Theta_1+\Theta_2`$ with $`\Theta_1\in𝒫_{i+j-1}(\rho)`$, $`\Theta_2\in𝒫_{i+j}(\rho-\sigma)`$ and
```math
[\Theta_1]_\rho\le2ij\,[F]_\rho[G]_\rho,\qquad[\Theta_2]_{\rho-\sigma}\le2(i+j)\sigma^{-1}[F]_\rho[G]_\rho .
```
If $`F,G`$ are constant, then $`\Theta_2=0`$ and $`\Theta_1`$ is constant. If $`F,G`$ contain only monomials with $`\Omega=0`$, so do $`\Theta_1,\Theta_2`$.

*Proof.* By the product rule and (2.7), $`\{F,G\}=\Theta_1+\Theta_2`$ with
```math
\Theta_1=\sum f_{n,m}g_{n',m'}\{v^{(n,m)},v^{(n',m')}\},\qquad \Theta_2=\sum\big[-if_{n,m}\,(k(n,m)\cdot\nabla g_{n',m'})+ig_{n',m'}\,(k(n',m')\cdot\nabla f_{n,m})\big]v^{(n,m)}v^{(n',m')} .
```
In $`\Theta_2`$ the coefficient at $`((n,n'),(m,m'))`$ is the square bracket, and $`|k\cdot\nabla g|\le|k|_2[G]_\rho/\sigma`$ on $`B_{\rho-\sigma}`$ by Cauchy's estimate, with $`|k(n,m)|_2\le2i`$, $`|k(n',m')|_2\le2j`$. In $`\Theta_1`$, $`\{v^{(n,m)},v^{(n',m')}\}`$ is $`-i`$ times the sum over the pairs $`(p,q)`$ with $`n_p=m'_q`$ of the monomial obtained from $`v^{(n,m)}v^{(n',m')}`$ by deleting $`v_{n_p}`$ and $`\bar v_{m'_q}`$, plus $`i`$ times the sum over the pairs with $`m_p=n'_q`$ of the monomial obtained by deleting $`\bar v_{m_p}`$ and $`v_{n'_q}`$. The remaining index lies in $`𝒵_{i+j-1}`$. For fixed $`(p,q)`$ and a fixed remaining index, $`(n,m)`$ and $`(n',m')`$ are determined, because the deleted value is $`n_p=\sum_im_i-\sum_{i\ne p}n_i`$ by momentum conservation (and similarly in the second case). So each coefficient of $`\Theta_1`$ is a sum of at most $`2ij`$ products $`\pm if_{n,m}g_{n',m'}`$. $`\Theta_1`$ and $`\Theta_2`$ are real valued since $`\overline{\{v^{(n,m)},v^{(n',m')}\}}=\{v^{(m,n)},v^{(m',n')}\}`$. Finally, in all cases the vector $`k`$ of the resulting monomial is $`k(n,m)+k(n',m')`$, so $`\Omega`$ is additive too. $`\square`$

**Lemma 3.3 (Lie transforms).** Let $`U\subset V_\Gamma`$ be open, $`\chi:U\toℝ`$ real analytic, $`U',U''\subset U`$ open, such that for $`v\in U'`$ the solution $`\Phi^s_\chi(v)`$ of $`\dot z=X_\chi(z)`$, $`z(0)=v`$, exists and lies in $`U''`$ for $`|s|\le1`$, and let $`\|DX_\chi\|\le\frac14`$ on $`U''`$. Then $`\Phi^s_\chi:U'\to U''`$ ($`|s|\le1`$) is symplectic and real analytic, $`\|D\Phi^s_\chi-1\|\le\frac12`$, $`\|(D\Phi^s_\chi)^{-1}\|\le2`$, and for real analytic $`\Psi`$ on $`U`$, with $`\mathrm{ad}_\chi\Psi:=\{\Psi,\chi\}`$,
```math
\|X_{\Psi\circ\Phi^s_\chi}(v)\|\le2\,\|X_\Psi(\Phi^s_\chi(v))\|, \qquad(3.1)
```
```math
\Psi\circ\Phi^1_\chi=\sum_{i=0}^{i_0}\frac1{i!}\,\mathrm{ad}^i_\chi\Psi+\frac1{i_0!}\int_0^1(1-s)^{i_0}\,(\mathrm{ad}_\chi^{i_0+1}\Psi)\circ\Phi^s_\chi\,ds\qquad(i_0\ge0). \qquad(3.2)
```

*Proof.* The variational equation gives $`\|D\Phi^s_\chi-1\|\le e^{1/4}-1<\frac12`$. (3.1) follows from $`X_{\Psi\circ\Phi}=(D\Phi)^{-1}X_\Psi\circ\Phi`$. (3.2) is Taylor's formula, because $`\frac d{ds}\Psi\circ\Phi^s_\chi=\{\Psi,\chi\}\circ\Phi^s_\chi`$. $`\square`$

---

## 4. First normal form: removal of $`\Omega\ne0`$

**Proposition 4.1.** Let $`p\ge3`$ be an integer and $`R\ge1`$. There are $`C_1\ge1`$, $`\varepsilon_1>0`$, depending only on $`p,R,\lambda,C_0`$, such that for $`0<\varepsilon\le\varepsilon_1`$ there are symplectic real analytic maps $`\Phi_1,\Phi_1^-:\{\|y\|<4R\}\to\{\|y\|<5R\}`$ with $`\|\Phi_1(y)-y\|\le C_1\varepsilon^2`$, $`\|\Phi_1^-(y)-y\|\le C_1\varepsilon^2`$, $`\Phi_1(\Phi_1^-(v))=v`$ for $`\|v\|<3R`$, and on $`\{\|y\|<4R\}`$
```math
ℋ\circ\Phi_1=h_0+h_2+\sum_{j=3}^p\varepsilon^{2j-2}Z_j+ℛ_1,\qquad h_2:=\lambda\varepsilon^2\big(L^2-\tfrac12|J|_2^2\big), \qquad(4.1)
```
where the $`Z_j\in𝒫_j`$ are constant families with $`[Z_j]\le C_1`$ that contain only monomials with $`\Omega=0`$, and $`\|X_{ℛ_1}(y)\|\le C_1\varepsilon^{2p}`$.

*Proof.* $`C`$ denotes constants depending only on $`p,R,\lambda,C_0`$. Let $`r_q=5R-(q-2)R/(p-1)`$ and $`ℬ_q=\{\|y\|<r_q\}`$, $`2\le q\le p+1`$; so $`r_2=5R`$, $`r_{p+1}=4R`$. We construct $`\Phi^{(q)}:ℬ_q\toℬ_2`$ with
```math
ℋ\circ\Phi^{(q)}=h_0+\sum_{2\le j< q}\varepsilon^{2j-2}Z_j+\sum_{q\le j\le p}\varepsilon^{2j-2}Y^{(q)}_j+ℛ^{(q)}, \qquad(4.2)
```
where $`Z_j,Y_j^{(q)}\in𝒫_j`$ are constant and bounded by $`C`$, $`\Omega=0`$ in $`Z_j`$, and $`\|X_{ℛ^{(q)}}\|\le C\varepsilon^{2p}`$ on $`ℬ_q`$. For $`q=2`$ take $`\Phi^{(2)}=\mathrm{id}`$, $`Y^{(2)}_2=T_4`$, $`Y_j^{(2)}=F_{2j}`$, $`ℛ^{(2)}=\sum_{j>p}\varepsilon^{2j-2}F_{2j}`$; by (2.3) $`\|X_{ℛ^{(2)}}\|\le\sum_{j>p}\varepsilon^{2j-2}C_0^j\,2j^2(10R)^{2j-1}\le C\varepsilon^{2p}`$ for small $`\varepsilon`$.

*Step $`q\to q+1`$, $`2\le q\le p`$.* Let $`Z_q`$ be the part of $`Y_q^{(q)}`$ with $`\Omega=0`$, and let $`\chi_q\in𝒫_q`$ have the coefficients $`i\varepsilon^{2q-2}(Y^{(q)}_q)_{n,m}/\Omega(n,m)`$ if $`\Omega(n,m)\neq0`$, and $`0`$ otherwise (a real family). As $`|\Omega|\ge1`$, $`[\chi_q]\le C\varepsilon^{2q-2}`$; by (2.7) $`\{h_0,\chi_q\}=-\varepsilon^{2q-2}(Y_q^{(q)}-Z_q)`$. By Lemma 3.1 $`\|X_{\chi_q}\|,\|DX_{\chi_q}\|\le C\varepsilon^2`$ on $`ℬ_2`$. So for small $`\varepsilon`$ Lemma 3.3 applies with $`U'=ℬ_{q+1}`$, $`U=U''=ℬ_q`$. Let $`Y`$ be the sum of the two sums in (4.2) and apply (3.2) with $`i_0=p`$ to $`\Psi=h_0+Y`$, where $`\mathrm{ad}^i_{\chi_q}h_0=-\varepsilon^{2q-2}\mathrm{ad}^{i-1}_{\chi_q}(Y_q^{(q)}-Z_q)`$ for $`i\ge1`$. By Lemma 3.2, $`\mathrm{ad}_{\chi_q}`$ maps $`\varepsilon^{2j-2}\times`$(constant family in $`𝒫_j`$ bounded by $`c`$) to $`\varepsilon^{2j'-2}\times`$(constant family in $`𝒫_{j'}`$ bounded by $`Cc`$), $`j'=j+q-1`$. So every term of (3.2) has the form $`\varepsilon^{2j'-2}\times`$(constant family in $`𝒫_{j'}`$ bounded by $`C`$). The terms $`\mathrm{ad}^i_{\chi_q}Y`$, $`i\ge1`$, have only $`j'\ge2+(q-1)=q+1`$, and $`\mathrm{ad}^{i-1}_{\chi_q}(Y_q^{(q)}-Z_q)`$, $`i\ge2`$, has $`j'\ge q+(q-1)\ge q+1`$. Hence the terms with $`j'<q`$ are unchanged, the term with $`j'=q`$ is $`Y_q^{(q)}-(Y_q^{(q)}-Z_q)=Z_q`$, and the terms with $`q<j'\le p`$ define $`Y_{j'}^{(q+1)}`$. The finitely many terms with $`j'>p`$ have vector fields $`\le C\varepsilon^{2p}`$. In the integral, $`\mathrm{ad}^{p+1}_{\chi_q}(h_0+Y)`$ contains only terms with $`j'>p`$, so by (3.1) its vector field is $`\le C\varepsilon^{2p}`$, and so is that of $`ℛ^{(q)}\circ\Phi^1_{\chi_q}`$. This is (4.2) for $`q+1`$, with $`\Phi^{(q+1)}=\Phi^{(q)}\circ\Phi^1_{\chi_q}`$.

Let $`\Phi_1=\Phi^1_{\chi_2}\circ\cdots\circ\Phi^1_{\chi_p}`$ and $`\Phi_1^-=\Phi^{-1}_{\chi_p}\circ\cdots\circ\Phi^{-1}_{\chi_2}`$. The $`\chi_q`$ are polynomials with $`\|X_{\chi_q}\|\le C\varepsilon^2`$ on $`ℬ_2`$, so each factor moves the points of $`\{\|y\|<\frac92R\}`$ by at most $`C\varepsilon^2`$. Hence for small $`\varepsilon`$ both maps are defined on $`\{\|y\|<4R\}`$ with values in $`\{\|y\|<5R\}`$, and for $`\|v\|<3R`$ all intermediate points stay in $`\{\|y\|<4R\}`$, whence $`\Phi_1(\Phi_1^-(v))=v`$ by the group property.

Finally we compute $`Z_2`$: $`n_1+n_2=m_1+m_2`$ and $`n_1^2+n_2^2=m_1^2+m_2^2`$ imply $`\{n_1,n_2\}=\{m_1,m_2\}`$. So the part of $`T_4`$ with $`\Omega=0`$ is $`\frac\lambda2\big(2\sum_{a\ne b}J_aJ_b+\sum_aJ_a^2\big)=\frac\lambda2(2L^2-|J|_2^2)`$, that is $`\varepsilon^2Z_2=h_2`$. $`\square`$

---

## 5. Geometry of resonances, with a loss that is only exponential in the number of modes

For a subspace $`W`$ of $`ℝ^{2\Gamma+1}`$ let $`P_W`$ be the orthogonal projection onto $`W`$.

**Lemma 5.1.** Let $`r,K\ge1`$ be integers, $`A\subsetℤ`$ a finite set, $`J^0\inℝ^{2\Gamma+1}`$, $`W_0=\mathrm{span}\{e_n:|n|\le\Gamma,\ n\notin A\}`$, $`\delta_0>0`$, $`|P_{W_0}J^0|_2\le\delta_0`$. There are a subspace $`W\supset W_0`$ and a number $`\delta`$ with
```math
\delta_0\le\delta\le(K+4r)^{\#A}\delta_0
```
such that (i) $`|P_WJ^0|_2\le\delta`$, and (ii) $`|k\cdot J^0|\ge K\delta`$ for every $`k\inℤ^{2\Gamma+1}\setminus W`$ with $`|k|_1\le2r`$.

*Proof.* Let $`W_{j-1}\supset W_0`$ and $`\delta_{j-1}`$ with $`|P_{W_{j-1}}J^0|_2\le\delta_{j-1}`$ be constructed. If (ii) holds for $`W_{j-1},\delta_{j-1}`$, stop. Otherwise choose $`k_j\inℤ^{2\Gamma+1}\setminus W_{j-1}`$ with $`|k_j|_1\le2r`$ and $`|k_j\cdot J^0|<K\delta_{j-1}`$, and put
```math
W_j=W_{j-1}+ℝk_j,\qquad k_j'=k_j-P_{W_{j-1}}k_j\ne0,\qquad\delta_j=\frac{K+4r}{|k_j'|_2}\,\delta_{j-1}.
```
Since $`|k_j'|_2\le|k_j|_2\le2r`$, we have $`\delta_j\ge\delta_{j-1}`$. As $`k_j'\cdot J^0=k_j\cdot J^0-k_j\cdot P_{W_{j-1}}J^0`$, $`|k_j'\cdot J^0|\le(K+2r)\delta_{j-1}`$, and
```math
|P_{W_j}J^0|_2\le|P_{W_{j-1}}J^0|_2+\frac{|k_j'\cdot J^0|}{|k_j'|_2}\le\delta_{j-1}\Big(1+\frac{K+2r}{|k_j'|_2}\Big)\le\delta_{j-1}\frac{K+4r}{|k_j'|_2}=\delta_j,
```
because $`1\le2r/|k_j'|_2`$. As $`\dim W_j/W_0=j`$, the procedure stops after $`s\le\#A`$ steps (if $`W_s`$ is the whole space, (ii) is empty). Let $`W=W_s`$, $`\delta=\delta_s=(K+4r)^s\delta_0/\prod_{j\le s}|k_j'|_2`$.

Let $`\kappa_j=k_j-P_{W_0}k_j`$, that is, $`k_j`$ with the entries at $`n\notin A`$ replaced by $`0`$; this is an integer vector. $`W_{j-1}`$ is the orthogonal sum of $`W_0`$ and $`\mathrm{span}(\kappa_1,\dots,\kappa_{j-1})`$, so $`k_j'`$ is the component of $`\kappa_j`$ orthogonal to $`\kappa_1,\dots,\kappa_{j-1}`$ (Gram–Schmidt), and
```math
\prod_{j=1}^s|k_j'|_2^2=\det\big(\kappa_i\cdot\kappa_j\big)_{1\le i,j\le s}.
```
This is the Gram determinant of linearly independent integer vectors, hence a positive integer, hence $`\ge1`$. So $`\delta\le(K+4r)^s\delta_0\le(K+4r)^{\#A}\delta_0`$. $`\square`$

---

*Sections 6 to 10 (second normal form, and the proofs of the theorems and of the corollaries) are in [`INDEPENDENT-PROOF-1-2.md`](INDEPENDENT-PROOF-1-2.md).*

---

## 11. What this does and does not settle; attribution; delicate points

**Settled.** Claims 1, 2 and 3 exactly as stated, for the whole class $`P(C_0)`$ (hence also for local $`F`$). Claim 1 with $`a_0(M)=\log(108(M+6))`$: data of strip width $`a`$ have almost constant actions for times $`\varepsilon^{-M}`$ with $`M`$ up to about $`e^a/108`$, and $`\delta=\frac{a-a_0}{16(a+a_0)}`$. For bounded sets of entire data the time is longer than every power of $`1/\varepsilon`$. For analytic data in an arbitrary strip Theorem 4 gives a time longer than $`\varepsilon^{-4}(\log\frac1\varepsilon)^m`$ for every $`m`$, with a variation of the actions $`O(\varepsilon^{2+c})`$. There are no external parameters and no genericity condition on the data. Theorems 2 and 3 assume only smallness in $`H^1`$; Theorem 1 assumes in addition that all but $`c(M)\log(1/\varepsilon)`$ modes carry little energy. Remark 3 of Pöschel's paper asks whether his theorem, which holds for exponentially long times, extends to general analytic data. Theorems 1 and 4 give a partial answer, for shorter times: stability for $`|t|\le\varepsilon^{-M}`$ if the strip is wide enough, $`a>a_0(M)`$, and for $`|t|\le\varepsilon^{-4}\exp(c(\log\frac1\varepsilon)^{1/2})`$ in every strip. (Dirichlet conditions on $`[0,\pi]`$ correspond to odd data; for local $`F`$ the odd functions form an invariant subspace, and the mass term is removed by a gauge transformation.) Exponentially long times are not reached. Proposition 7.1 gives more: *every* small $`H^1`$ datum whose actions have a resonance gap at some scale $`\delta\in[\varepsilon^{1/4},1]`$ is stable at that scale for times $`\varepsilon^{-M}`$.

**Not settled.** (1) General analytic data in a narrow strip, $`a\le a_0(M)`$, for times $`\varepsilon^{-M}`$, $`M>4`$. There are two obstacles. The method of Theorem 1, as formulated, stops at $`a\sim\log M`$: for $`J^0_n\approx\varrho^{-|n|}`$ with an integer $`\varrho\le r`$, i.e. $`a=\frac12\log\varrho`$, the vectors $`e_n-\varrho e_{n+1}`$ ($`n\ge0`$) and the small actions force $`W`$ to contain all $`e_n`$, $`n\ge0`$, and there is no gap below scale $`1`$. The method of Theorem 4 stops when $`\varepsilon^4t`$ reaches $`\exp(a\sqrt N/r)`$, $`N\sim\log(1/\varepsilon)`$, because resonant monomials with exactly two high modes could then transport the tail of the solution. Neither is a counterexample to stability. For general $`F\in P(C_0)`$, however, stability for all $`M`$ in a fixed strip is false: there is $`F`$ in the class such that for every $`a>0`$ some data $`|u_n(0)|\le C\varepsilon e^{-a|n|}`$ have an action that changes by $`c\varepsilon^2`$ within the time $`\varepsilon^{-M(a)}`$ (Theorem 3 of `NOTE.md`; `INDEPENDENT-PROOF-2.md`). Theorems 1 and 4 show $`M(a)\ge\max(4,e^a/108-7)`$. Open are the true size of $`M(a)`$, whether some $`M>4`$ is admissible for every $`a>0`$, and local $`F`$. (2) Exponentially long times. (3) Higher Sobolev or analytic norms of the solution. (4) Dimension $`\ge2`$.

**Due to others.** The scheme "resonant normal form, convexity, conservation of energy" is that of Nekhoroshev's theorem in its convex version (Benettin–Gallavotti, Lochak, Pöschel). Lemma 5.1 is a pointwise version of the geometric lemma of J. Pöschel (Math. Z. 213 (1993), 187–216; I read it only in the exposition of A. Delshams, *Geometric tools for global instability of Hamiltonian systems*, lecture notes, January 2026, Section 1.3.4, Lemma 1.7): there, too, the resonance zones are weighted by the volume of the lattice and the zones grow by a factor $`\mathrm{const}\cdot K`$ per dimension, $`K`$ being the order of the resonances. The fourth order Birkhoff normal form of the cubic NLS, which contains only the terms $`|u_i|^2|u_j|^2`$, is due to S. Kuksin and J. Pöschel (Ann. of Math. 143 (1996), 149–179, for Dirichlet conditions; quoted in Pöschel 1999, Lemma 2.2). D. Bambusi observed that it is convex on level sets of $`L`$ and used this to prove long-time stability (Math. Z. 230 (1999), read as mp_arc 98-153: Theorem 1.1 for data near finitely many modes; Corollary 1.4 and Remark 1.8 for classes of entire functions with $`\sum e^{kg(k)}|u_k|^2<\infty`$, $`g(k)/\log k\to\infty`$); J. Pöschel simplified the proof (Nonlinearity 12 (1999), 1587–1600, read: Theorem 1.1, Remark 3, Section 2). They approximate by periodic orbits with Dirichlet's theorem, which for $`n`$ modes brings in constants $`\sqrt n`$ and exponents $`1/(2n)`$, so one needs $`n\log n\lesssim\log(1/\varepsilon)`$. Normal forms with coefficients rational in the actions for NLS on the circle without parameters are due to Bernier, Faou and Grébert (arXiv:1812.11414, only the abstract read here), who use them for generic data in high Sobolev regularity. J. Bourgain's survey (Ergodic Theory Dynam. Systems 24 (2004), 1331–1357) was not accessible to me or to the auditor; it should be checked before the results are called new. Other related work, from the audit: J. Bourgain, J. Anal. Math. 80 (2000), 1–35 (long-time stability of many random small data; modulation of the frequencies by the quartic term, "recentered actions"); D. Bambusi, P. Gérard, arXiv:2312.02833 (exponentially long stability near $`N`$-gap states of the perturbed Benjamin–Ono equation); J. Bernier, N. Camps, arXiv:2402.04122v2 (most data in high regularity; Section 1.2.1 says that the work of Bourgain and Kaloshin "strongly suggests" that stability of every small solution does not extend to infinite dimension); G. Huang, arXiv:2610.34601v3 (actions of perturbed KdV near compact families of finite-gap tori, times $`T_0/\varepsilon`$; it quotes earlier work of S. Kuksin and of T. Kappeler and S. Kuksin, where the increment of the actions is split into a vector in a resonance space and a remainder and then bounded by a quadratic energy estimate, which is the closest precedent for the mechanism on the averaging time scale); J. Bernier, M. Procesi, arXiv:2610.26044v1 (full-dimensional tori for NLS on the circle without parameters); R. Feola, J. E. Massetti, arXiv:2303.07459 (bounds for Sobolev norms).

**New, as far as I know.** The observation that for polynomial times only resonances of bounded order matter in the convex setting of NLS, so that the geometry costs only $`\mathrm{const}^\nu`$ for $`\nu`$ modes and $`\nu\sim c\log(1/\varepsilon)`$ active modes are allowed (for polynomial times Theorem 1(a) allows $`c(M)\log\frac1\varepsilon`$ active modes, with constants that do not depend on their position, and a tail of relative size $`\varepsilon^{1/4}`$; Bambusi's Theorem 1.1, whose constants are explicit in $`\sum_{i\in𝒥}i^2`$, allows about $`\log\frac1\varepsilon/\log\log\frac1\varepsilon`$ lowest modes and a tail of relative size $`\varepsilon`$, but gives exponentially long times; neither statement contains the other); a rational normal form near a resonant block $`W`$ of infinite dimension, combined with convexity, with estimates uniform in the number of modes; the compactness proof of Theorem 2; the re-centring argument of Section 10 with Theorems 3 and 4.

**Relation to known instability.** For general analytic perturbations of size $`\epsilon`$ of quasi-convex systems with $`n\sim\log(1/\epsilon)`$ degrees of freedom there are orbits that drift in a time about $`\epsilon^{-1}`$ (Bourgain–Kaloshin, J. Funct. Anal. 229 (2005), quoted from the introduction of A. Bounemoura, arXiv:1006.2296). This does not contradict Theorem 1: such perturbations contain harmonics of order $`\sim n`$ of size $`\epsilon^{\mathrm{const}}`$, while here a monomial of degree $`2j`$ carries the factor $`\varepsilon^{2j-2}`$, and $`\#A\le c(M)\log(1/\varepsilon)`$ with small $`c(M)`$.

**Delicate points for the referee.** (i) Lemma 5.1: $`\prod|k_j'|_2^2`$ is the Gram determinant of the *truncated* integer vectors $`\kappa_j`$. (ii) Section 6 uses $`\delta\ge\varepsilon^{1/4}`$ three times: the gain per step is $`C\varepsilon/\delta^2\le C\varepsilon^{1/2}`$; $`\|DX_\chi\|\le C\varepsilon^2/\delta^3`$ is small, so remainders can be transported; $`J`$ moves by $`C\varepsilon^2/\delta\ll\delta`$. (iii) In Section 6 the resonant set $`𝒦`$ need not come from a subspace. The weights $`\varepsilon^{-j/3}`$ are used only to keep the order of the resonances linear in $`M`$; without them the proof is the same with a larger $`a_0(M)`$. (iv) In (B) of Section 7 not only the full Hamiltonian but $`h_2+Z`$ alone is almost conserved, because $`Z`$ commutes with $`h_0`$. (v) In Section 9 the velocity is a combination of exactly those $`k`$ for which $`k\cdot𝒥(s)=0`$, and (9.3) is applied to the same $`k`$. (vi) In Proposition 10.2 the high resonant monomials are not removed; what is used is that their total effect $`\Delta_h`$ on a time interval of length $`c_1\delta/(\varepsilon^4\alpha)`$ is at most $`Cc_1\delta`$, *and* that it is almost orthogonal to $`J`$, $`|J(w(0))\cdot\Delta_h|\le Cc_1\delta^2`$, because only high $`k`$ with $`|k\cdot J^0|<K\delta`$ occur.

**Checks made.** Exact computer algebra: the signs in (2.7), the identity $`\{h_2,\chi\}=-P^\#`$, the resonant part of $`T_4`$, the bracket formula and the count $`2ij`$ of Lemma 3.2 for a random example; exact rational arithmetic for Lemma 5.1 on random examples; enumeration of all resonant sextuples with entries of modulus $`\le26`$ for the claim in 9B, and of resonant index sets of degree $`6,8,10`$ in smaller ranges for Lemma 10.1; and a numerical integration of the flow of $`\chi`$ for five modes, which gives the remainder $`O(\varepsilon^6)`$ of the first step of Section 6 with $`h_0,L`$ conserved. These are only sanity checks; the proofs do not depend on them. In addition a second agent, which was given only this text, refereed it line by line (with its own computer checks) and found no error; its suggestions for the wording are included.

**Independence.** Of the project's working files I opened only the statement of the claims and the general rules. In the public repository I read the sheet P136 and its table entries, as they were before the results of 30 December were added. I did not look for other notes of the project on this question.
