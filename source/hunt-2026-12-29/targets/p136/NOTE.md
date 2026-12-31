*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). The audits `AUDIT-1.md` and `AUDIT-2.md` in this folder are about this text (sha256 of the original file: 1bde2bbd61562f0625e8d7171fa010f4d72efde262a2d5375d86897c72cface4; below this paragraph only the way in which the formulas are written, and the division into two files, are changed, for the display on GitHub). Read it together with `CORRECTIONS.md`: none of the corrections changes a theorem except where a statement becomes stronger. Section 5 describes the state of this first text. Since then item 3 of "Settled" has been improved (the rate $`e^a`$ is sharp, `NOTE-PART-2.md`, Corollary 6.1), and the question in item 2 of "Not settled" has been answered for the class $`𝒫`$: no power $`M>4`$ is admissible for all $`a>0`$ or for all Sobolev data (`NOTE-PART-3.md`), while for all $`H^1`$ data there is a rate (`NOTE-PART-2.md`, Theorem 4). The proof is unrefereed and has not been checked by a human.*

# Actions of small solutions of perturbed cubic NLS on the circle: stability for all entire data, instability for data in a fixed strip

**One text in two files.** GitHub does not show more than a certain number of formulas in one page. Therefore this text is divided. The two files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| 0. Setting and results | this file |
| 1. Preliminaries used for all theorems | this file |
| 2. Proof of Theorem 1 | this file |
| 3. Proof of Theorem 2 | this file |
| 4. Proof of Theorem 3 | [`NOTE-PART-1-2.md`](NOTE-PART-1-2.md) |
| 5. What this does and does not settle | this file |
| 6. What is new and what is due to others | this file |

**Problem.** Bourgain (1997) asked for a counterpart of the convex Nekhoroshev theorem for Hamiltonian PDE. Pöschel (Nonlinearity 12 (1999), Remark 3) proved one for data that are very close to finite dimensional subspaces and wrote: "It is an open question, however, whether the result extends to general analytic initial data." We study this question for the cubic NLS on the circle with a perturbation of higher order, for **all** small data of a class and **without external parameters**.

**Answer in short.** For general (possibly non-local) analytic Hamiltonian perturbations the answer is

* **no** for data analytic in a fixed strip: there is one real analytic, gauge and translation invariant perturbation $`F`$ of order six such that for every $`a>0`$ there are $`M=M(a)`$ and, for all small $`\varepsilon`$, data with $`|u_n(0)|\le C\varepsilon e^{-a|n|}`$ for which $`|u_4|^2`$ changes by at least $`\varepsilon^2/20`$ within a time $`\varepsilon^{-M}`$ (Theorem 3);
* **yes** for all entire data and all powers of $`1/\varepsilon`$, and for data in a strip of width $`a`$ up to times $`\varepsilon^{-M}`$ with $`M`$ growing like a constant times $`e^{a}`$ (Theorem 1). This holds for every perturbation in the class, in particular for all local analytic nonlinearities.

So in this class the exact borderline for "all powers of $`1/\varepsilon`$" lies between a fixed strip and entire functions, and the largest admissible $`M`$ for width $`a`$ is between $`c\,e^{a}`$ and $`C e^{20a}`$.
For local nonlinearities we do not know whether instability occurs; see the last sections.

---

## 0. Setting and results

### 0.1 Setting

$`u=(u_n)_{n\inℤ}`$ are the Fourier coefficients of $`u(x)=\sum u_ne^{inx}`$, $`\langle n\rangle^2=1+n^2`$, $`\|u\|_1^2=\sum\langle n\rangle^2|u_n|^2`$ (the norm of $`H^1(𝕋)`$). The equations of motion are $`i\dot u_n=\partial H/\partial\bar u_n`$ with

```math
H=H_\lambda+F,\qquad H_\lambda=\Lambda+\frac\lambda2\sum_{n_1+n_2=m_1+m_2}u_{n_1}u_{n_2}\bar u_{m_1}\bar u_{m_2},\qquad \Lambda=\sum_n n^2|u_n|^2,\qquad \lambda\inℝ\setminus\{0\}. \qquad(0.1)
```

For $`F=0`$ this is $`iu_t=-u_{xx}+\lambda|u|^2u`$.

**The class $`𝒫(C_0)`$ of perturbations.** $`F=\sum_{j\ge3}F_{2j}`$ is real valued,
```math
F_{2j}=\sum_{n,m\inℤ^j,\ \sum n_i=\sum m_i} f_{n,m}\,u_{n_1}\cdots u_{n_j}\bar u_{m_1}\cdots\bar u_{m_j},\qquad |f_{n,m}|\le C_0^{\,j}. \qquad(0.2)
```
These are the gauge and translation invariant analytic perturbations of order $`\ge6`$ with "bounded coefficients". $`H^1(𝕋)`$ is an algebra, hence $`X_F`$ is analytic from a ball of $`H^1`$ to $`H^1`$ and $`\|X_F(u)\|_1=O(\|u\|_1^5)`$. The class contains the local equations
```math
iu_t=-u_{xx}+\lambda|u|^2u+\varphi(|u|^2)u,\qquad \varphi(z)=\sum_{k\ge2}\varphi_kz^k \text{ real analytic near }0. \qquad(0.3)
```
$`F`$ is called *even* if $`f_{-n,-m}=f_{n,m}`$; then the odd functions (Dirichlet conditions on $`[0,\pi]`$) form an invariant space.

$`I_n=|u_n|^2`$ are the actions. Small means $`\|u(0)\|_1\le\varepsilon`$; then $`\sum\langle n\rangle^2 I_n(0)\le\varepsilon^2`$.

**What is trivial.** After one step of the normal form with respect to $`\Lambda`$ (whose divisors are integers) the actions move with speed $`O(\varepsilon^6)`$. So for every datum in $`H^1`$ they change by $`o(\varepsilon^2)`$ for $`|t|\ll\varepsilon^{-4}`$, and nothing about convexity is used. Everything beyond $`|t|\sim\varepsilon^{-4}`$ is non-trivial.

### 0.2 Stability

**Theorem 1.** *Let $`N\ge1`$ be an integer, $`A=6\sqrt5\,N`$, and let $`H`$ be as above with $`F\in𝒫(C_0)`$. There are $`\varepsilon_0,c>0`$ and $`C`$, depending only on $`N,\lambda,C_0`$, such that the following holds for every $`u(0)`$ with $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$ and every integer $`L\ge1`$. Put*
```math
\kappa_L=\varepsilon^{-2}\Big(\sum_{|n|>L}I_n(0)^2\Big)^{1/2},\qquad \tau_L=\varepsilon^{-2}\sum_{|n|>L}\langle n\rangle^2I_n(0),\qquad r_0=\max\big(\kappa_L,\ C\varepsilon^{2/3}\big).
```
*If $`A^{2L+1}r_0\le c`$, then for all* $`|t|\le c\,r_0^{2N+2}\,\varepsilon^{-2N-4}`$
```math
\sum_n\langle n\rangle^2\,|I_n(t)-I_n(0)|\ \le\ C\varepsilon^2\big(L^{5/2}A^{2L+1}r_0+\tau_L+\varepsilon^2\big). \qquad(0.4)
```

**Corollary 1.1 (strip).** *Let $`|u_n(0)|\le K_0\,\varepsilon e^{-a|n|}`$ with $`a>\log(6\sqrt5N)`$. For every $`M<2N+4`$ there are $`\delta>0`$ and $`C`$ (depending on $`M,N,a,K_0,\lambda,C_0`$) with*
```math
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}\qquad\text{for }|t|\le\varepsilon^{-M},\ 0<\varepsilon\le\varepsilon_0 .
```

**Corollary 1.2 (all entire data, all powers).** *Let $`(K_a)_{a>0}`$ be any family of numbers. If $`|u_n(0)|\le K_a\,\varepsilon e^{-a|n|}`$ for all $`a>0`$ and $`n`$, then for every $`M`$ there are $`\delta>0`$, $`C`$, $`\varepsilon_0>0`$ with $`\sum\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}`$ for $`|t|\le\varepsilon^{-M}`$, $`\varepsilon\le\varepsilon_0`$.*

The condition in Corollary 1.2 describes exactly the bounded subsets of the space of entire functions (multiplied by $`\varepsilon`$); for example $`|u_n(0)|\le\varepsilon e^{-|n|g(|n|)}`$ with $`g\to\infty`$ arbitrarily slowly.

**Corollary 1.3 (odd data, Dirichlet conditions).** *If $`F`$ is even and $`u(0)`$ is odd, then Theorem 1 holds with $`A^{2L+1}`$ replaced by $`A^{L}`$, and Corollary 1.1 holds under the weaker condition $`a>\frac12\log(6\sqrt5N)`$.*

The next result needs no decay at all beyond $`H^1`$, but it only reaches the first non-trivial time scale.

**Theorem 2.** *Let $`F\in𝒫(C_0)`$, $`0\le s<2`$, $`S<\infty`$. Then*
```math
\sup_{\|u(0)\|_1\le\varepsilon}\ \sup_{|t|\le S\varepsilon^{-4}}\ \varepsilon^{-2}\sum_n\langle n\rangle^s|I_n(t)-I_n(0)|\ \longrightarrow\ 0\qquad(\varepsilon\to0).
```
*Consequently there is a function $`S(\varepsilon)\to\infty`$ such that this holds with $`S=S(\varepsilon)`$.*

### 0.3 Instability

**Theorem 3.** *Let $`\lambda\ne0`$. There are $`C_0`$ and one perturbation $`F\in𝒫(C_0)`$ with the following property. For every $`a>0`$ there are $`M,C,\varepsilon_0`$ such that for every $`0<\varepsilon\le\varepsilon_0`$ there is a solution $`u(t)`$ of the system with Hamiltonian $`H_\lambda+F`$ with*
```math
\sum_n|u_n(0)|\,e^{a|n|}\le C\varepsilon \qquad\text{and}\qquad \big||u_4(T)|^2-|u_4(0)|^2\big|\ge\tfrac1{20}\varepsilon^2\quad\text{for some }0< T\le\varepsilon^{-M}. \qquad(0.5)
```
*One can take $`M\le C_1e^{20a}`$ with an absolute constant $`C_1`$.*

The perturbation is explicit: $`H_\lambda+F=(\Lambda+Z_4+P)\circ\Phi^{-1}`$, where $`\Phi`$ is the standard normal form map of the cubic NLS, $`Z_4=\lambda(\sum I_n)^2-\frac\lambda2\sum I_n^2`$ and $`P`$ is a series of resonant monomials of degree $`\ge18`$ written down in (4.1)–(4.3).

Theorems 1 and 3 concern the same class of perturbations and the same class of data. Together they give, for the supremum $`M_c(a)`$ of all $`M`$ such that *for all $`F\in\bigcup_{C_0}𝒫(C_0)`$ and all data with $`\sum|u_n(0)|e^{a|n|}\le\varepsilon`$ one has* $`\sup_{|t|\le\varepsilon^{-M}}\sum\langle n\rangle^2|I_n(t)-I_n(0)|=o(\varepsilon^2)`$:
```math
c\,e^{a}\ \le\ M_c(a)\ \le\ C\,e^{20a}\qquad(a\ge a_0). \qquad(0.6)
```

**Conventions.** $`\{G,K\}=-i\sum_n(\partial_{u_n}G\,\partial_{\bar u_n}K-\partial_{\bar u_n}G\,\partial_{u_n}K)`$, so $`\dot G=\{G,H\}`$. With $`u_n=\sqrt{I_n}e^{-i\theta_n}`$ the equations are $`\dot\theta_n=\partial H/\partial I_n`$, $`\dot I_n=-\partial H/\partial\theta_n`$. $`ℳ=\sum|u_n|^2`$. For integer vectors $`k`$ with finite support $`|k|_1=\sum|k_n|`$, $`|k|=(\sum k_n^2)^{1/2}`$, and
```math
ℛ=\Big\{k\inℤ^{(ℤ)}:\ \sum k_n=\sum nk_n=\sum n^2k_n=0\Big\},\qquad ℛ_K=\{k\inℛ:|k|_1\le K\}.
```

---

## 1. Preliminaries used for all theorems

$`C`$ denotes constants depending only on $`N,\lambda,C_0`$ (and on $`S,s`$ in Section 3); they may change from line to line.

### 1.1 Polynomials with bounded coefficients

For $`d\ge1`$ let $`𝒫_d`$ be the space of all $`P(u)=\sum c(n,m)\,u_{n_1}\cdots u_{n_d}\bar u_{m_1}\cdots\bar u_{m_d}`$, the sum over $`(n,m)\inℤ^d\timesℤ^d`$ with $`\sum n_i=\sum m_i`$, and $`|P|:=\sup|c|<\infty`$. Symmetrizing in $`n`$ and in $`m`$ does not increase $`|P|`$.

* (1.1) Let $`\tilde u=\sum|u_n|e^{inx}`$. Then $`|P(u)|\le|P|\,\frac1{2\pi}\int|\tilde u|^{2d}dx\le C_d|P|\|u\|_1^{2d}`$, and $`|\partial_{\bar u_l}P|`$ is at most $`d|P|`$ times the $`l`$-th Fourier coefficient of $`\tilde u^d\bar{\tilde u}^{d-1}`$. Hence $`\|X_P(u)\|_1\le C_d|P|\|u\|_1^{2d-1}`$, because $`H^1(𝕋)`$ is an algebra. For $`|w|_a:=\sum|w_n|e^{a|n|}`$, $`a\ge0`$, we get in the same way $`|X_P(w)|_a\le d|P||w|_a^{2d-1}`$, since $`|l|\le\sum|n_i|+\sum|m_i|`$ for the remaining indices.
* (1.2) If $`P\in𝒫_d`$, $`P'\in𝒫_{d'}`$, then $`\{P,P'\}\in𝒫_{d+d'-1}`$ and $`|\{P,P'\}|\le2dd'|P||P'|`$: in $`\sum_l\partial_{u_l}P\,\partial_{\bar u_l}P'`$ the contracted index $`l`$ is determined by the other indices of its monomial (momentum).
* (1.3) For a monomial, $`\{u_{n_1}\cdots\bar u_{m_d},\Lambda\}=-i\big(\sum n_i^2-\sum m_i^2\big)u_{n_1}\cdots\bar u_{m_d}`$. A monomial is *resonant* if $`\sum n_i^2=\sum m_i^2`$.

With $`u_n=\sqrt{I_n}e^{-i\theta_n}`$ a monomial equals $`\prod\sqrt{I_{n_i}}\prod\sqrt{I_{m_i}}\;e^{i\kappa\cdot\theta}`$ with the *harmonic* $`\kappa=\sum_i(e_{m_i}-e_{n_i})`$, $`|\kappa|_1\le2d`$; for resonant monomials $`\kappa\inℛ`$. If $`f`$ has harmonic $`\kappa`$ (i.e. $`f=f_0(I)e^{i\kappa\cdot\theta}`$) and $`G=G(I)`$, then
```math
\{f,G\}=i\,(\kappa\cdot\partial_IG)\,f. \qquad(1.4)
```

### 1.2 Normal form of the linear flow

**Lemma 1.1.** *Let $`n_0\ge2`$, $`H=H_\lambda+F`$, $`F\in𝒫(C_0)`$. There is a real analytic symplectic map $`\Phi`$ from a ball of $`H^1`$ into $`H^1`$, commuting with gauge rotations and translations, with $`\|\Phi^{\pm1}(w)-w\|_1\le C\|w\|_1^3`$ and*
```math
H\circ\Phi=\Lambda+Z_4+Z_6+\dots+Z_{2n_0}+R,\qquad Z_4=\lambdaℳ^2-\frac\lambda2\sum_n|w_n|^4 .
```
*Here $`Z_{2j}\in𝒫_j`$ is real and contains only resonant monomials, and $`|R(w)|\le C\|w\|_1^{2n_0+2}`$, $`\|X_R(w)\|_1\le C\|w\|_1^{2n_0+1}`$. The constants depend on $`n_0,\lambda,C_0`$.*

*Proof.* This is the classical procedure; the divisors in (1.3) are integers. Suppose that $`H^{(j)}=\Lambda+Z_4+\dots+Z_{2j-2}+P_{2j}+O(2j+2)`$ with $`P_{2j}\in𝒫_j`$. Let $`\chi_j\in𝒫_j`$ have the coefficients $`ic/(\sum n_i^2-\sum m_i^2)`$ on the non-resonant monomials of $`P_{2j}`$ with coefficients $`c`$, and $`0`$ on the resonant ones. Then $`\chi_j`$ is real, $`|\chi_j|\le|P_{2j}|`$ and $`\{\Lambda,\chi_j\}=Z_{2j}-P_{2j}`$, where $`Z_{2j}`$ is the resonant part of $`P_{2j}`$. The time one map $`\Phi_j`$ of $`X_{\chi_j}`$ is analytic on a small ball of $`H^1`$, and $`\Phi_j(w)-w=O(\|w\|_1^{2j-1})`$ by (1.1). We have $`\Lambda\circ\Phi_j-\Lambda=\int_0^1(Z_{2j}-P_{2j})\circ\Phi_j^\tau d\tau`$, and $`X_{G\circ\Phi_j}=(D\Phi_j)^{-1}X_G\circ\Phi_j`$ for the other terms. So $`H^{(j)}\circ\Phi_j-\Lambda`$ has a vector field which is analytic from a ball of $`H^1`$ to $`H^1`$. Its Taylor series is given by the Lie series, whose terms are in the classes $`𝒫_l`$ by (1.2), and the terms of degree $`\le2j`$ are $`Z_4+\dots+Z_{2j}`$. After the steps $`j=2,\dots,n_0`$ the remainder $`R`$ has an analytic bounded vector field on a ball whose Taylor series starts with degree $`2n_0+1`$; this gives the estimates (Schwarz lemma). Finally $`n_1+n_2=m_1+m_2`$, $`n_1^2+n_2^2=m_1^2+m_2^2`$ imply $`\{n_1,n_2\}=\{m_1,m_2\}`$, and the resonant part of the quartic term is $`\frac\lambda2(2ℳ^2-\sum|w_n|^4)`$. $`\square`$

### 1.3 Scaling

Let $`\|u(0)\|_1\le\varepsilon`$ with $`\varepsilon`$ small. $`ℳ`$ and $`H`$ are conserved and $`|H-\Lambda|\le C\|u\|_1^4`$ near $`0`$. So $`\|u(t)\|_1^2\le\varepsilon^2+C(\varepsilon^4+\|u(t)\|_1^4)`$ as long as $`\|u(t)\|_1`$ is small, and by continuity $`\|u(t)\|_1\le2\varepsilon`$ for all $`t`$; in particular solutions are global.

Fix $`N\ge0`$ and apply Lemma 1.1 with $`n_0=N+3`$. Write $`u=\Phi(\varepsilon v)`$, $`\eta=\varepsilon^2`$, $`J_n=|v_n|^2`$. Then $`\|v(t)\|_1\le3`$ for all $`t`$, and $`v`$ satisfies the Hamiltonian equations with
```math
\varepsilon^{-2}(H\circ\Phi)(\varepsilon v)=\Lambda(v)+\eta\,h(v)+\eta^{N+3}R_\varepsilon(v),\qquad h=h_0+\sum_{j=1}^{N+1}\eta^jh_j,\quad h_0=\lambdaℳ^2-\frac\lambda2\sum_nJ_n^2, \qquad(1.5)
```
$`h_j=Z_{2j+4}\in𝒫_{j+2}`$ resonant, and $`|R_\varepsilon|+\|X_{R_\varepsilon}\|_1\le C`$ on $`\{\|v\|_1\le4\}`$. Moreover
```math
\sum\langle n\rangle^2\big|\varepsilon^{-2}|u_n|^2-|v_n|^2\big|\le\varepsilon^{-2}\|u-\varepsilon v\|_1\big(\|u\|_1+\|\varepsilon v\|_1\big)\le C\varepsilon^2. \qquad(1.6)
```

*Differentiation along solutions.* Let $`G`$ be a $`C^1`$ function on an open subset of $`H^1`$ that is invariant under $`v_n\mapsto e^{-in^2\tau}v_n`$. Then along solutions
```math
\tfrac{d}{dt}G(v(t))=\{G,\ \eta h+\eta^{N+3}R_\varepsilon\}(v(t)), \qquad(1.7)
```
because $`w_n(t)=e^{in^2t}v_n(t)`$ is $`C^1`$ in $`H^1`$ and $`G(v(t))=G(w(t))`$. (For data in $`H^3`$ everything is classical; the general case follows by density.) The same holds for $`G=\Lambda`$, which is $`C^1`$ on $`H^1`$. Since $`h`$ is resonant, $`\{\Lambda,h\}=0`$, and so
```math
|\Lambda(v(t))-\Lambda(v(0))|\le C|t|\eta^{N+3}. \qquad(1.8)
```
From (1.8) and the conservation of (1.5) we get $`|h(v(t))-h(v(0))|\le C(1+|t|)\eta^{N+2}`$. As $`ℳ`$ is conserved exactly and $`|h_j|\le C`$, this gives with $`|J|^2=\sum J_n^2`$
```math
\big||J(t)|^2-|J(0)|^2\big|\le C\big(\eta+|t|\eta^{N+2}\big). \qquad(1.9)
```
This is the only place where convexity enters: $`h_0`$ is, up to a function of the conserved mass, a definite quadratic form in the actions.

---

## 2. Proof of Theorem 1

Let $`K=6N`$ and $`A=\sqrt5K`$. The set $`ℛ_K`$ is infinite, but only the restrictions of its elements to $`[-L,L]`$ will matter.

### 2.1 A geometric lemma

**Lemma 2.1.** *Let $`J\in\ell^2(ℤ)`$ be real, $`L\ge1`$ and $`r_0>0`$ with $`r_0^2\ge\sum_{|n|>L}J_n^2`$. There are $`J^*\inℝ^{ℤ}`$ supported in $`[-L,L]`$ and $`r\in[r_0,A^{2L+1}r_0]`$ such that $`|J-J^*|\le r`$, $`|J^*|\le|J|`$, and for every* $`k\inℛ_K`$
```math
\text{either}\quad k\cdot J^*=0\quad\text{or}\quad|k\cdot J^*|>2Kr .
```

*Proof.* We construct $`J^{(i)}`$ supported in $`[-L,L]`$, numbers $`r_i`$ and subspaces $`S_i\subsetℝ^{[-L,L]}`$ with $`\dim S_i=i`$, $`J^{(i)}\perp S_i`$ and $`|J-J^{(i)}|\le r_i`$. Start with $`J^{(0)}=J1_{[-L,L]}`$, $`S_0=0`$ and $`r_0`$. Given step $`i`$, stop if the alternative holds for $`(J^{(i)},r_i)`$. Otherwise there is $`k\inℛ_K`$ with $`0<|k\cdot J^{(i)}|\le2Kr_i`$. Let $`k'`$ be the restriction of $`k`$ to $`[-L,L]`$, so $`k'\cdot J^{(i)}=k\cdot J^{(i)}\ne0`$; hence $`k'\notin S_i`$, as $`J^{(i)}\perp S_i`$. Let $`k''\neq0`$ be the component of $`k'`$ orthogonal to $`S_i`$, $`d_{i+1}=|k''|\le|k|_1\le K`$, and
```math
S_{i+1}=S_i\oplusℝk'',\qquad J^{(i+1)}=J^{(i)}-\frac{k''\cdot J^{(i)}}{|k''|^2}k'' .
```
Then $`J^{(i+1)}\perp S_{i+1}`$, and $`k''\cdot J^{(i)}=k'\cdot J^{(i)}`$ gives $`|J^{(i+1)}-J^{(i)}|\le2Kr_i/d_{i+1}`$. The vectors $`J-J^{(0)}`$, $`J^{(1)}-J^{(0)}`$, $`J^{(2)}-J^{(1)},\dots`$ are pairwise orthogonal. So we may take $`r_{i+1}^2=r_i^2(1+4K^2/d_{i+1}^2)\le5K^2r_i^2/d_{i+1}^2`$. Consequently $`r_i\le(\sqrt5K)^ir_0/(d_1\cdots d_i)`$. The product $`d_1\cdots d_i`$ is the square root of the Gram determinant of $`i`$ linearly independent integer vectors, so it is $`\ge1`$. The construction stops after at most $`2L+1`$ steps. $`\square`$

### 2.2 The rational class

Fix $`v(0)`$, and put $`J(0)=(|v_n(0)|^2)`$. By (1.6), $`(\sum_{|n|>L}J_n(0)^2)^{1/2}\le\kappa_L+C\varepsilon^2\le2r_0`$. Apply Lemma 2.1 to $`J(0)`$ with $`2r_0`$; we obtain $`J^*`$ and $`r`$ with $`2r_0\le r\le2A^{2L+1}r_0`$. We assume $`r\le1`$; this is the condition $`A^{2L+1}r_0\le c`$. Let
```math
𝒰=\big\{v\in H^1:\ \|v\|_1<4,\ |J(v)-J^*|<\tfrac32r\big\},\qquad ℛ^*=\{k\inℛ_K:k\cdot J^*\ne0\}.
```
For $`v\in𝒰`$ and $`k\inℛ^*`$ we have
```math
|k\cdot J(v)|\ \ge\ 2Kr-K\cdot\tfrac32r=\tfrac12Kr. \qquad(2.1)
```

For $`d\ge1`$, $`q\ge0`$ let $`ℱ(d,q)`$ be the space of finite sums of functions on $`𝒰`$ of the form
```math
G(v)=\sum_{(n,m)}c(n,m)\,\frac{v_{n_1}\cdots v_{n_d}\bar v_{m_1}\cdots\bar v_{m_d}}{\prod_{i=1}^{q}k^{(i)}(n,m)\cdot J(v)},\qquad \sup|c|<\infty,\quad k^{(i)}(n,m)\inℛ^*,
```
where the sum is over $`(n,m)\inℤ^d\timesℤ^d`$ with $`\sum n_i=\sum m_i`$ and $`\sum n_i^2=\sum m_i^2`$. All constructions below use a number of operations which depends on $`N`$ only, and "bounded" refers to bounds of the coefficients by constants $`C`$.

* (2.2) For $`G\inℱ(d,q)`$ with bounded coefficients: $`|G|\le Cr^{-q}`$ and $`\|X_G\|_1\le Cr^{-q}`$ if $`q=0`$, $`\|X_G\|_1\le Cr^{-q-1}`$ if $`q\ge1`$. The derivative of the monomials is estimated by (1.1). The derivative of a denominator gives $`-k^{(i)}_l v_l/(k^{(i)}\cdot J)`$ times the corresponding term, and $`\big(\sum_l\langle l\rangle^2|k_l^{(i)}v_l|^2\big)^{1/2}\le K\|v\|_1`$, so that the sum over $`(n,m)`$ converges in $`H^1`$.
* (2.3) $`\{ℱ(d,q),ℱ(d',q')\}\subsetℱ(d+d'-1,q+q')+ℱ(d+d',q+q'+1)`$; the second term is absent if $`q=q'=0`$. Indeed, if both derivatives fall on monomials we argue as in (1.2): the contracted index is determined by momentum, so the denominators are functions of the new multi-index, and the resonance relation is preserved. If one derivative falls on a denominator $`k\cdot J`$ of $`G`$ and the other one on a monomial of $`G'`$, we get the product of the two terms, divided by $`k\cdot J`$, times $`\pm\sum_lk_l(\#\{i:n'_i=l\}-\#\{i:m'_i=l\})`$, which is bounded by $`2Kd'`$. The terms where both derivatives fall on denominators cancel, since functions of $`J`$ commute.

All elements of $`ℱ(d,q)`$ are invariant under the flow of $`\Lambda`$. By (1.4), if $`f`$ has harmonic $`\kappa`$,
```math
\{f,h_0\}=-i\lambda(\kappa\cdot J)f\quad(\kappa\inℛ),\qquad \{f,Q\}=i(\kappa\cdot J^*)f,\qquad Q:=J^*\cdot J(v)=\sum_nJ^*_nJ_n. \qquad(2.4)
```

For $`j\ge1`$ let $`𝔉_j`$ be the sum of the $`ℱ(d,q)`$ with $`d\le3j`$, $`q\le2(j-1)`$, and $`𝔛_j`$ the sum of those with $`d\le3j`$, $`q\le2j-1`$. From (2.3):
```math
\{𝔛_i,𝔉_j\}\subset𝔉_{i+j},\qquad\{𝔛_i,𝔛_j\}\subset𝔛_{i+j}, \qquad(2.5)
```
because $`(2i-1)+2(j-1)+1=2(i+j-1)`$ and $`(2i-1)+(2j-1)+1=2(i+j)-1`$. Also $`h_j\inℱ(j+2,0)\subset𝔉_j`$ for $`j\ge1`$.

### 2.3 An approximate integral

**Lemma 2.2.** *There are $`Q_j\in𝔛_j`$, $`1\le j\le N`$, with bounded coefficients, such that $`\widetilde Q=Q+\sum_{j=1}^N\eta^jQ_j`$ satisfies on $`𝒰`$, if $`\eta\le r^2`$,*
```math
|\widetilde Q-Q|\le C\eta/r,\qquad |\{\widetilde Q,h\}|\le C\eta^{N+1}r^{-2N},\qquad |\{\widetilde Q,R_\varepsilon\}|\le C .
```

*Proof.* We work with formal power series in $`\eta`$. Let $`\mathrm{ad}_\chi G=\{G,\chi\}`$. We construct $`\chi_j\in𝔛_j`$, $`j=1,\dots,N`$, such that
```math
e^{\eta^N\mathrm{ad}_{\chi_N}}\cdots e^{\eta\,\mathrm{ad}_{\chi_1}}h=h_0+\sum_{j=1}^N\eta^jY_j+O(\eta^{N+1}),\qquad Y_j\in𝔉_j,\quad \{Y_j,Q\}=0. \qquad(2.6)
```
Suppose this is achieved up to order $`j-1`$, and let $`G_j\in𝔉_j`$ be the coefficient of $`\eta^j`$ at this stage. Its terms have harmonics $`\kappa\inℛ`$ with $`|\kappa|_1\le2\cdot3j\le K`$. Let $`Y_j`$ consist of the terms with $`\kappa\cdot J^*=0`$; then $`\{Y_j,Q\}=0`$ by (2.4). For the others $`\kappa\inℛ^*`$, and we put $`\chi_j=\sum_\kappa\frac{i}{\lambda\,\kappa\cdot J}G_{j,\kappa}\in𝔛_j`$. By (2.4) $`\{h_0,\chi_j\}=i\lambda\sum(\kappa\cdot J)\chi_{j,\kappa}=Y_j-G_j`$. By (2.5) all new terms of order $`\eta^i`$, $`i>j`$, are in $`𝔉_i`$: for the brackets of $`\chi_j`$ with $`h_0`$ note that $`\{h_0,\chi_j\}=Y_j-G_j\in𝔉_j`$. This proves (2.6).

Let $`T`$ be the product of exponentials in (2.6), an automorphism of the Poisson algebra of formal power series. Since $`\{Q,h_0\}=0`$, we have $`\{Q,Th\}=O(\eta^{N+1})`$, hence $`\{T^{-1}Q,h\}=O(\eta^{N+1})`$ formally. Here $`T^{-1}Q=Q+\sum_{j\ge1}\eta^jQ_j`$ with $`Q_j\in𝔛_j`$: by (2.4) $`\{Q,\chi_j\}`$ is obtained from $`\chi_j`$ by multiplying the coefficients with $`-i\kappa\cdot J^*`$, which is bounded, and then we use (2.5). Let $`\widetilde Q`$ be the truncation at order $`N`$. In $`\{\widetilde Q,h\}`$ the coefficients of $`\eta^i`$ with $`i\le N`$ are the same as in $`\{T^{-1}Q,h\}`$, so they vanish. The remaining terms are $`\eta^{i}\{Q_j,h_{i-j}\}`$ with $`N+1\le i\le2N+1`$, $`0\le j\le N`$ (with $`Q_0=Q`$) and $`i-j\ge1`$. They are in $`𝔉_i`$ for $`j\ge1`$, bounded by $`C\eta^ir^{-2(i-1)}\le C\eta^{N+1}r^{-2N}`$; for $`j=0`$ they are bounded by $`C\eta^{N+1}`$. Next $`|\eta^jQ_j|\le C\eta^jr^{-(2j-1)}\le C\eta/r`$. Finally $`\|X_{\eta^jQ_j}\|_1\le C\eta^jr^{-2j}\le C`$, which gives the last claim. $`\square`$

### 2.4 Confinement

Let $`T_*`$ be the largest time such that $`v(t)\in𝒰`$ for $`|t|<T_*`$. For these times (1.7) and Lemma 2.2 give
```math
|Q(t)-Q(0)|\le2C\frac\eta r+C|t|\big(\eta\cdot\eta^{N+1}r^{-2N}+\eta^{N+3}\big)\le C'\Big(\frac\eta r+|t|\eta^{N+2}r^{-2N}\Big).
```
With (1.9) we obtain
```math
|J(t)-J^*|^2=|J(t)|^2-2Q(t)+|J^*|^2\le|J(0)-J^*|^2+C''\Big(\eta+\frac\eta r+|t|\eta^{N+2}r^{-2N}\Big). \qquad(2.7)
```
Here $`|J(0)-J^*|^2\le r^2`$. Since $`r\ge2r_0\ge2C\varepsilon^{2/3}=2C\eta^{1/3}`$ with a large constant $`C`$, we have $`\eta\le r^2`$ and $`C''(\eta+\eta/r)\le\frac14r^2`$. If $`|t|\le c\,r_0^{2N+2}\eta^{-N-2}`$ with $`c`$ small, then also $`C''|t|\eta^{N+2}r^{-2N}\le\frac14r^2`$. So $`|J(t)-J^*|^2\le\frac32r^2<\frac94r^2`$, and by continuity $`T_*\ge c\,r_0^{2N+2}\eta^{-N-2}=c\,r_0^{2N+2}\varepsilon^{-2N-4}`$.

### 2.5 The weighted sum

For these times $`|J(t)-J(0)|\le\frac52r`$, hence $`\sum_{|n|\le L}\langle n\rangle^2|J_n(t)-J_n(0)|\le CL^{5/2}r`$. By (1.8), $`|\Lambda(v(t))-\Lambda(v(0))|\le C|t|\eta^{N+3}\le C\eta`$, and $`ℳ(v)`$ is conserved. Hence
```math
\sum_{|n|>L}\langle n\rangle^2J_n(t)\le\sum_{|n|>L}\langle n\rangle^2J_n(0)+C\eta+CL^{5/2}r,
```
and the sum over all $`n`$ of $`\langle n\rangle^2|J_n(t)-J_n(0)|`$ is at most $`2\sum_{|n|>L}\langle n\rangle^2J_n(0)+C\eta+CL^{5/2}r`$. With (1.6) at the times $`0`$ and $`t`$, and $`r\le2A^{2L+1}r_0`$, we get (0.4). Theorem 1 is proved. $`\square`$

### 2.6 Corollaries

*Corollary 1.1.* We may assume $`M>4`$. (Replace $`\varepsilon`$ by a multiple of $`\varepsilon`$, so that $`\|u(0)\|_1\le\varepsilon`$.) Let $`\vartheta\in(0,\frac23)`$ and $`L=\lceil\vartheta\log(1/\varepsilon)/(2a)\rceil`$. Then $`\kappa_L\le Ce^{-2aL}\le C\varepsilon^\vartheta`$ and $`\tau_L\le CL^2e^{-2aL}\le C\varepsilon^{\vartheta}\log^2(1/\varepsilon)`$. We apply Theorem 1 with $`r_0`$ replaced by the larger number $`C\varepsilon^\vartheta`$; the proof allows this, since only the lower bounds $`r_0\ge\kappa_L`$, $`r_0\ge C\varepsilon^{2/3}`$ were used. Now $`A^{2L+1}r_0\le C\varepsilon^{\vartheta(1-\log A/a)}`$, a positive power of $`\varepsilon`$ because $`a>\log A`$. The time is $`c\,\varepsilon^{-(2N+4)+(2N+2)\vartheta}\ge\varepsilon^{-M}`$ if $`\vartheta`$ is small and $`\varepsilon\le\varepsilon_0`$. $`\square`$

*Corollary 1.2.* Given $`M`$, take $`N`$ with $`M<2N+4`$, then $`a>\log(6\sqrt5N)`$, and apply Corollary 1.1. $`\square`$

*Corollary 1.3.* For odd $`u`$ also $`w=\Phi^{-1}(u)`$ is odd, since for even $`F`$ all generating functions $`\chi_j`$ are even. Then $`J_{-n}=J_n`$, $`J_0=0`$, and $`k\cdot J=\sum_{n\ge1}k^s_nJ_n`$ with the integer vector $`k^s_n=k_n+k_{-n}`$, $`|k^s|\le|k|_1\le K`$. We use Lemma 2.1 in $`\ell^2(\{1,2,\dots\})`$ with the vectors $`k^s`$ instead of $`k`$; there are at most $`L`$ steps, and $`r\le A^Lr_0`$. The symmetric extension of $`J^*`$ to $`ℤ`$ is then used in $`Q`$; as $`|J|^2_{\ell^2(ℤ)}=2|J|^2_{\ell^2(ℕ)}`$, the rest of the proof is unchanged. The condition becomes $`\vartheta(1-\frac{\log A}{2a})>0`$. $`\square`$

---

## 3. Proof of Theorem 2

We use the setting of 1.3 with $`N=0`$, so $`h=h_0+\eta h_1`$, $`h_1=Z_6\in𝒫_3`$, and the remainder in (1.5) is $`\eta^3R_\varepsilon`$. For a sequence $`x=(x_n)`$ let $`|x|_{(s)}=\sum\langle n\rangle^s|x_n|`$.

Suppose that the first claim is false. Then there are $`\delta>0`$, $`\varepsilon_j\to0`$, solutions $`u^j`$ with $`\|u^j(0)\|_1\le\varepsilon_j`$ and times $`|t_j|\le S\varepsilon_j^{-4}`$ with $`|I(u^j(t_j))-I(u^j(0))|_{(s)}\ge\delta\varepsilon_j^2`$. Let $`v^j`$ be the corresponding solutions of (1.5) with $`\eta_j=\varepsilon_j^2`$, and put
```math
x^j(\sigma)=J(v^j(t)),\qquad \sigma=\eta_j^2t\in[-S,S].
```

**Step 1 (compactness).** Decompose $`h_1=\sum_\kappa h_1^\kappa`$ into harmonics $`\kappa\inℛ`$, $`|\kappa|_1\le6`$. For $`\|v\|_1\le3`$
```math
\sum_\kappa\Big(\sum_n\langle n\rangle|\kappa_n|\Big)|h_1^\kappa(v)|\le C, \qquad(3.1)
```
because the left side is bounded by $`C\sum_{(n,m)}\langle n_1\rangle|v_{n_1}v_{n_2}v_{n_3}v_{m_1}v_{m_2}v_{m_3}|`$ (sum over $`n_1+n_2+n_3=m_1+m_2+m_3`$) $`\le C\|\langle\cdot\rangle v\|_{\ell^2}\,\|v\|_{\ell^2}\|v\|_{\ell^1}^4`$. As $`\{J_n,h_0\}=0`$ and $`\{J_n,h_1^\kappa\}=-i\kappa_nh_1^\kappa`$, (1.7) gives
```math
\frac{dx^j}{d\sigma}=\sum_\kappa g^j_\kappa(\sigma)\,\kappa+\eta_j\{J,R_{\varepsilon_j}\},\qquad g_\kappa^j=-ih_1^\kappa(v^j). \qquad(3.2)
```
The last term is $`O(\eta_j)`$ in $`|\cdot|_{(1)}`$. By (3.1) the functions $`x^j:[-S,S]\to\ell^1`$ are Lipschitz with a common constant in the norm $`|\cdot|_{(1)}`$, and $`|x^j(\sigma)|_{(2)}\le9`$. The set $`\{|x|_{(2)}\le9\}`$ is relatively compact for the norm $`|\cdot|_{(s)}`$, $`s<2`$. By interpolation between $`|\cdot|_{(1)}`$ and $`|\cdot|_{(2)}`$ the $`x^j`$ are equicontinuous in $`|\cdot|_{(s)}`$. By Arzelà–Ascoli a subsequence converges uniformly on $`[-S,S]`$ in $`|\cdot|_{(s)}`$ to a function $`x`$, which is Lipschitz with respect to $`|\cdot|_{(1)}`$. In particular it is differentiable a.e. with values in $`\ell^1`$ (each component is Lipschitz, and (3.3) below gives the derivative).

**Step 2 (limit equation).** Only countably many $`\kappa`$ occur, and $`|g_\kappa^j|\le C`$. Passing to a subsequence, $`g^j_\kappa\rightharpoonup\xi_\kappa`$ weakly-$`*`$ in $`L^\infty(-S,S)`$ for every $`\kappa`$. The tails are uniformly small: by (3.1) the sum over the $`\kappa`$ whose support is not contained in $`[-B,B]`$ of $`|\kappa|_1|g_\kappa^j|`$ is at most $`C/B`$, and only finitely many $`\kappa`$ remain for given $`B`$. So we can pass to the limit in the integrated form of (3.2):
```math
x(\sigma_2)-x(\sigma_1)=\int_{\sigma_1}^{\sigma_2}\sum_\kappa\xi_\kappa(\sigma)\kappa\,d\sigma,\qquad\text{i.e. } x'(\sigma)=\sum_\kappa\xi_\kappa(\sigma)\,\kappa\ \text{ for a.e. }\sigma, \qquad(3.3)
```
with $`\sum_\kappa|\kappa|_1|\xi_\kappa(\sigma)|\le C`$ for a.e. $`\sigma`$.

**Step 3 (non-resonant harmonics average out).** By (1.7) and (1.4) along $`v^j`$
```math
\frac{d}{d\sigma}h_1^\kappa=\eta_j^{-2}\{h_1^\kappa,\eta_jh_0+\eta_j^2h_1+\eta_j^3R_{\varepsilon_j}\}=-\frac{i\lambda}{\eta_j}(\kappa\cdot x^j)\,h_1^\kappa+O(1).
```
Multiply by $`\eta_j\phi`$, $`\phi\in C_c^1(-S,S)`$, and integrate: $`\int\phi\,(\kappa\cdot x^j)\,h_1^\kappa(v^j)\,d\sigma=O(\eta_j)`$. As $`\kappa\cdot x^j\to\kappa\cdot x`$ uniformly, $`\int\phi\,(\kappa\cdot x)\,\xi_\kappa\,d\sigma=0`$ for all $`\phi`$. Hence
```math
\xi_\kappa(\sigma)=0\quad\text{for a.e. }\sigma\text{ with }\kappa\cdot x(\sigma)\ne0. \qquad(3.4)
```

**Step 4 (convexity).** The function $`\kappa\cdot x(\sigma)`$ is Lipschitz, so its derivative $`\kappa\cdot x'(\sigma)`$ vanishes for almost every $`\sigma`$ in the set $`\{\kappa\cdot x=0\}`$. The set of $`\kappa`$ is countable. So for almost every $`\sigma`$ we have, for all $`\kappa`$ simultaneously: $`\xi_\kappa(\sigma)=0`$ or $`\kappa\cdot x'(\sigma)=0`$. Therefore, by (3.3),
```math
|x'(\sigma)|_{\ell^2}^2=\sum_\kappa\xi_\kappa(\sigma)\ \kappa\cdot x'(\sigma)=0\qquad\text{for a.e. }\sigma,
```
and $`x`$ is constant. Then $`|x^j(\sigma_j)-x^j(0)|_{(s)}\to0`$ for $`\sigma_j=\eta_j^2t_j`$, and with (1.6) we get a contradiction. This proves the first claim.

For the second claim let $`\omega(S,\varepsilon)`$ be the left side of the first claim. For every integer $`p`$ there is $`\varepsilon_p`$, decreasing in $`p`$ and tending to $`0`$, with $`\omega(p,\varepsilon)\le1/p`$ for $`\varepsilon\le\varepsilon_p`$; put $`S(\varepsilon)=p`$ for $`\varepsilon_{p+1}<\varepsilon\le\varepsilon_p`$. $`\square`$

*Remark.* For data $`u(0)=\varepsilon v_0`$ with $`v_0`$ in a fixed compact subset of $`H^1`$ one can take $`s=2`$. The low modes are controlled by the theorem, and the sum over $`|n|>B`$ is controlled by the conservation of $`ℳ`$ and (1.8) as in 2.5.

---

*Section 4 (proof of Theorem 3) is in [`NOTE-PART-1-2.md`](NOTE-PART-1-2.md).*

---

## 5. What this does and does not settle

**Settled (for the class $`𝒫`$ of gauge and translation invariant analytic perturbations of order six with bounded coefficients, no parameters, no exclusion of resonant data):**

1. For all bounded sets of entire data and every $`M`$ the actions are stable in the norm $`\sum\langle n\rangle^2|\cdot|`$ up to $`|t|\le\varepsilon^{-M}`$ (form (a) of the question).
2. For data analytic in a fixed strip this is false for general perturbations, even for one single low mode, hence also in the weak topology mentioned by Bourgain (form (b) of the question).
3. For a strip of width $`a`$ the largest admissible power lies between $`c\,e^a`$ and $`Ce^{20a}`$ ($`a\ge a_0`$).
4. For all $`H^1`$ data the actions do not change to leading order up to $`|t|\le S\varepsilon^{-4}`$, for every fixed $`S`$.

**Not settled:**

1. *Local nonlinearities.* The perturbation in Theorem 3 is non-local. For the equations (0.3), i.e. for Pöschel's original equation, Theorems 1 and 2 apply, but we do not prove instability for data in a fixed strip. So for local equations the question whether every power is admissible for a *fixed* strip remains open. Theorem 3 shows that a positive answer could not be based only on analyticity, the gauge and translation invariance, the size of the perturbation and convexity, i.e. on the ingredients of the known proofs.
2. *Narrow strips and Sobolev data beyond $`\varepsilon^{-4}`$.* For $`a\le\log(6\sqrt5)`$ and for data in $`H^s`$ we only have Theorem 2, that is, times $`S\varepsilon^{-4}`$ (and a non-quantitative $`S(\varepsilon)\to\infty`$). We do not know whether some power $`M>4`$ is admissible for every $`a>0`$. By Theorem 3 there is an absolute constant $`M_0`$ such that no $`M\ge M_0`$ is admissible for all $`a>0`$.
3. The constants in the exponents are not optimized. The unstable solutions of Theorem 3 are special; nothing is said about generic data.
4. The norms: Theorem 1 controls $`\sum\langle n\rangle^2|I_n(t)-I_n(0)|`$; stronger (analytic or high Sobolev) norms are not considered.

**What is trivial.** Times $`|t|\ll\varepsilon^{-4}`$, by the size of the perturbation after one normal form step. For $`F=0`$ (cubic NLS) the actions are almost constant for all times by integrability.

## 6. What is new and what is due to others

*Due to others.*
* The question is Bourgain's; Pöschel formulated it for general analytic data (Remark 3 in [P]).
* Exponentially long stability for data close to finite dimensional subspaces: Bambusi [B], Pöschel [P] (following Niederman and Lochak). Bambusi's Remark 1.8 in [B] states stability for longer times than any power of $`1/\varepsilon`$ for data with weights $`e^{kg(k)}`$ where $`g(k)/\log k\to\infty`$; Theorem 1 covers all entire data ($`g\to\infty`$ arbitrarily slowly) and, with a finite power, data in fixed wide strips.
* For *generic* small data stability for all power times is known: rational normal forms, Bernier–Faou–Grébert [BFG]. The rational functions of the class $`ℱ(d,q)`$ in Section 2.2 are of the same type; here they are used near an arbitrary, possibly completely resonant, action, and only to construct one approximate integral $`J^*\cdot J`$.
* That the energy (convexity) and the approximate conservation of the linear form $`J^*\cdot J`$ confine the actions is the classical mechanism of the convex Nekhoroshev theorem. The iterative projection in Lemma 2.1 is a variant of the usual geometry of resonances.
* Instability of quasi-convex systems with $`d\sim\log(1/\varepsilon)`$ degrees of freedom: Bourgain and Kaloshin, J. Funct. Anal. 229 (2005), 1–61. We could read only the abstract. Bernier–Camps [BC] and Camps [C] remark that this work strongly suggests that a Nekhoroshev theorem for all data fails in infinite dimension. Theorem 3 confirms this for perturbations of the cubic NLS and shows how it depends on the decay of the data.
* Arnold diffusion by minimization of the Jacobi length between sections and the use of a cheap, slowly varying coupling are standard ideas in finite dimension; we have given complete proofs.

*New, to our knowledge.* Theorem 1 with its corollaries (all entire data for all powers; the relation between the power $`M`$ and the width of the strip; no smallness of tails required), Theorem 2 with its compactness proof, Theorem 3 and Corollary 4.9, and the conclusion (0.6).

*Search.* On 30 December 2026 we searched arXiv, OpenAlex, Hexagon and the web for results on this question (Zenodo did not answer automatic queries on that day). We found results for generic data or with external parameters, and results near finite dimensional tori, but none which decides the question for all analytic data.

## References (what was read)

* [P] J. Pöschel, *On Nekhoroshev estimates for a nonlinear Schrödinger equation and a theorem by Bambusi*, Nonlinearity 12 (1999), 1587–1600, doi:10.1088/0951-7715/12/6/310. Read: complete text; used: Theorem 1.1, Remark 3, Assumptions A and B, Lemma 3.4 (only for comparison).
* [B] D. Bambusi, *Nekhoroshev theorem for small amplitude solutions in nonlinear Schrödinger equations*, preprint mp_arc 98-153 (March 1998), published in Math. Z. 230 (1999), 345–387. Read: the preprint; used: Theorem 1.1, Corollary 1.4, Remarks 1.5 and 1.8 (only for comparison).
* [BFG] J. Bernier, E. Faou, B. Grébert, *Rational normal forms and stability of small solutions to nonlinear Schrödinger equations*, arXiv:1812.11414. Read: abstract, introduction and statements.
* [BC] J. Bernier, N. Camps, *Long time stability for cubic nonlinear Schrödinger equations on non-rectangular flat tori*, arXiv:2402.04122 (v2, June 2025). Read: introduction and remarks.
* [C] N. Camps, *Stability results for the nonlinear Schrödinger equation on Diophantine tori*, Journées EDP 2024, doi:10.5802/jedp.684. Read: the remarks on Nekhoroshev's theorem.
* J. Bourgain, V. Kaloshin, *On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), 1–61, doi:10.1016/j.jfa.2004.09.006. Read: abstract only.

No theorem of these papers is used in the proofs. The proofs use only standard facts: $`H^1(𝕋)`$ is an algebra, local existence for semilinear equations, Arzelà–Ascoli, and the Maupertuis–Jacobi principle for a smooth, uniformly convex energy surface.
