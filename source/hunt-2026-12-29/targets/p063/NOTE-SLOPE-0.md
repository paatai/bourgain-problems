*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Another AI agent audited this text in a hostile way (`AUDIT-SLOPE-0.md`: valid with minor fixes). The corrections F1 to F7 of the audit are made in the text. F8 concerns only letters with two meanings (the operator 𝒜 in Section 3.2 and the sets $`𝒜_n`$ in Section 4 have nothing to do with the set of slopes 𝒜; the measure λ of Proposition 5.2 is not a frequency; $`M'`$ in (5.2) is a constant of its own) and is not changed. A second proof of Theorem C, found by an AI agent that was given only the statement, is in `INDEPENDENT-PROOF-SLOPE-0.md`. The text is not refereed, and no human has checked it. The line numbers in the audits refer to the text without this heading (two lines less). sha256 of the audited version: ecefcdae22090b1ac28a59664caff11499408130493173a870b1cea3a7afffbe.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# P063, slope 0: on the set where α' = 0 the condition (∗)₀ is sufficient

This file continues `NOTE.md`, which is quoted as "v1" with its numbers (Section 5 of v1 is Section 4 there). Theorem C' and Theorem C are proved here without v1 (the step from $`(*)_0`$ to $`(**)_0`$ is proved in 1.3).
The corollaries in 1.2 use v1, Lemma 1.2 and, for C.2, v1, Corollary 1.4, which depends on v1, Theorem A and on Wang's paper.

## 1. Result

### 1.1 Setting

$`\alpha:ℝ\toℝ`$ is $`C^\infty`$ ($`C^2`$ is enough for Theorem C), $`\tau\in C_c^\infty(ℝ)`$, $`\tau\not\equiv0`$, $`e(t)=e^{2\pi it}`$, $`\hat F(\xi)=\int F(u)e(-\xi u)du`$, and $`\|\cdot\|`$ is the norm of
$`L^2(ℝ)`$. For bounded measurable ω with compact support
```math
T_\omega(f,g)(x)=\int f(x+\alpha(y))\,g(x+y)\,\omega(y)\,dy,\qquad\|T_\omega(f,g)\|\le\|\omega\|\,\|f\|\,\|g\| .\qquad(1.1)
```
ω has property (K) if $`\{T_\omega(f,g)|_{[0,1]}:\|f\|,\|g\|\le1\}`$ is relatively compact in $`L^2[0,1]`$, and property (D<sub>r</sub>), $`r=1,2`$, if for every compact interval Q
$`\sup\{\|T_\omega(f,g)\|_{L^r(Q)}:\|f\|,\|g\|\le1,\ \hat f=0\text{ on }(-N,N)\}\to0`$ as $`N\to\infty`$. For $`\omega=\tau`$, (K) is Bourgain's property. Let
```math
E_a=\{y:\tau(y)\ne0,\ \alpha'(y)=a\},\qquad𝒜=\{a:|E_a|>0\},
```
```math
(*)_a\quad\lim_{|m|\to\infty}\sup_{\lambda\inℝ}\Bigl|\int_{E_a}\tau(y)e\bigl(\lambda(\alpha(y)-y)+my\bigr)dy\Bigr|=0,\qquad (**)_a\quad\lim_{|\lambda|\to\infty}\sup_{\mu\inℝ}\Bigl|\int_{E_a}\tau(y)e\bigl(\lambda\alpha(y)+\mu y\bigr)dy\Bigr|=0,
```
```math
|\{y:\tau(y)\ne0,\ e^{c\alpha(y)}=Ae^{cy}+B\}|=0\quad\text{for all real }c,A,B\text{ with }cAB\ne0.\qquad(1.3)
```

### 1.2 Theorem C and its consequences

**Theorem C.** Let $`|E_0|>0`$ and let $`(*)_0`$ hold. Then, for $`\omega=\tau1_{E_0}`$,
```math
\sup\{\|T_\omega(f,g)\|_{L^2(ℝ)}:\ \|f\|,\|g\|\le1,\ \hat f=0\text{ on }(-N,N)\}\longrightarrow0\qquad(N\to\infty),
```
and the same holds with $`\hat g=0`$ on $`(-N,N)`$ instead of $`\hat f=0`$ on $`(-N,N)`$. Consequently $`\tau1_{E_0}`$ has (K), (D<sub>1</sub>) and (D<sub>2</sub>).

**Corollary C.1.** If $`|E_0|>0`$, then for the weight $`\tau1_{E_0}`$: (K) ⟺ (D<sub>1</sub>) ⟺ (D<sub>2</sub>) $`\iff(*)_0\iff(**)_0`$.

*Proof.* $`(*)_0\Leftrightarrow(**)_0`$ is v1, Lemma 1.1(ii). If $`\tau1_{E_0}`$ has (K) then $`(*)_0`$ holds, and if it has (D<sub>1</sub>) then $`(**)_0`$ holds (this is what the proof of v1, Lemma 1.2 shows). (D<sub>2</sub>) implies (D<sub>1</sub>) by
Cauchy–Schwarz on Q. The rest is Theorem C. □

**Corollary C.2.** If $`|E_1|=0`$, then for the weight τ
```math
\text{(K)}\iff(\mathrm D_1)\iff(\mathrm D_2)\iff\text{(1.3) and }(*)_a\text{ for every }a\in𝒜 .
```

*Proof.* v1, Corollary 1.4 (it uses Wang's paper) and Corollary C.1. □

So the slope 0 behaves like the slopes $`a\ne0,1`$ of v1, Theorem A, although the proof is different.

### 1.3 Reduction to a theorem on one set

**(E3) for all densities.** Let $`(*)_0`$ hold. Then $`(**)_0`$ holds (this is v1, Lemma 1.1(ii); proof: let $`w=\tau1_{E_0}`$ and $`b(\lambda,\mu)=\int w(y)e(\lambda\alpha(y)+\mu y)dy`$. The integral in $`(*)_0`$ is $`b(\lambda,m-\lambda)`$, so $`(*)_0`$ says that $`b(\lambda,\mu)\to0`$ as $`|\lambda+\mu|\to\infty`$. Suppose that $`|b(\lambda_j,\mu_j)|\ge\kappa>0`$ with $`|\lambda_j|\to\infty`$. Then $`\lambda_j+\mu_j`$ is bounded, so $`|\mu_j|/|\lambda_j|\to1`$. Put $`h_j=1/(2\mu_j)`$. Since $`e(\mu_j(y+h_j))=-e(\mu_jy)`$, we get $`2|b(\lambda_j,\mu_j)|\le\|w-w(\cdot+h_j)\|_1+2\pi|\lambda_j|\int|w(y)||\alpha(y)-\alpha(y-h_j)|dy`$. As $`\alpha'=0`$ where $`w\ne0`$ and $`\alpha\in C^2`$, the last term is $`O(|\lambda_j|h_j^2)\to0`$, a contradiction). Let $`b\in L^1(E_0)`$ and $`\kappa>0`$. Trigonometric polynomials (finite sums $`\sum c_ke(n_ky)`$, $`n_k\inℝ`$) are dense in
$`L^1(|\tau|1_{E_0}dy)`$, so there is one, q, with $`\int_{E_0}|b-q\tau|\le\kappa`$. Multiplication by $`e(n_ky)`$ only shifts μ; hence
$`\limsup_{|\lambda|\to\infty}\sup_\mu|\int_{E_0}b\,e(\lambda\alpha+\mu y)dy|\le\kappa`$. So
```math
\sup_{\mu\inℝ}\Bigl|\int_{E_0}b(y)e(\lambda\alpha(y)+\mu y)dy\Bigr|\to0\quad(|\lambda|\to\infty)\qquad\text{for every }b\in L^1(E_0).\qquad(1.4)
```

**One set.** Let $`C_2\ge1`$ be such that $`|\alpha''|\le2C_2`$ on the smallest interval that contains $`\mathrm{supp}\,\tau`$. As $`\alpha'=0`$ on $`E_0`$, $`|\alpha(y)-\alpha(y')|\le C_2|y-y'|^2`$ for $`y,y'\in E_0`$. We divide $`E_0`$
into finitely many Borel sets of diameter $`\le1/(4C_2)`$ and a null set. Let E be one of these sets with $`|E|>0`$ and $`\varphi=\alpha|_E`$. Then:

* (E1) $`E\subsetℝ`$ is a bounded Borel set, $`|E|>0`$, $`\varphi:E\toℝ`$ is a bounded Borel function;
* (E2) $`|\varphi(y)-\varphi(y')|\le C_2|y-y'|^2`$ for $`y,y'\in E`$, where $`C_2\ge1`$ and $`\mathrm{diam}\,E\le1/(4C_2)`$;
* (E3) $`\sup_{\mu\inℝ}|\int_Eb(y)e(\lambda\varphi(y)+\mu y)dy|\to0`$ as $`|\lambda|\to\infty`$, for every $`b\in L^1(E)`$.

*Only (E1)–(E3) will be used.* Put
```math
\Lambda(F,G,H)=\int_{ℝ}\int_EF(x+\varphi(y))\,G(x+y)\,H(x)\,dy\,dx .
```

**Theorem C'.** Let (E1)–(E3) hold. Then
```math
\delta_N:=\sup\{|\Lambda(F,G,H)|:\ \|F\|,\|G\|,\|H\|\le1,\ \hat F=0\text{ on }(-N,N)\}\longrightarrow0\qquad(N\to\infty).
```

**Theorem C' implies Theorem C.** *First statement.* It is enough to consider $`\omega1_E`$ for one of the sets E. Let $`\kappa>0`$ and let $`q=\sum c_ke(n_k\cdot)`$ be a trigonometric polynomial with $`\|(\omega-q)1_E\|\le\kappa`$. Since
$`e(n_ky)G(x+y)=e(-n_kx)\,[e(n_k\cdot)G](x+y)`$,
```math
\int\!\!\int_Ee(n_ky)F(x+\varphi(y))G(x+y)H(x)\,dy\,dx=\Lambda\bigl(F,\,e(n_k\cdot)G,\,e(-n_k\cdot)H\bigr),
```
and by (1.1) the supremum in Theorem C for $`\omega1_E`$ is at most $`\kappa+\sum_k|c_k|\delta_N`$. Let $`N\to\infty`$, then $`\kappa\to0`$.

*Second statement.* Let $`\|f\|,\|g\|\le1`$, $`\hat g=0`$ on $`(-N,N)`$, and $`L>0`$. Write $`f=f_1+f_2`$ with $`\hat f_1=1_{(-L,L)}\hat f`$. By the first statement $`\|T_\omega(f_2,g)\|\le\delta'_L`$ with $`\delta'_L\to0`$ as $`L\to\infty`$. Further
$`f_1(x+\alpha(y))=\sum_{m\ge0}\frac{\alpha(y)^m}{m!}f_1^{(m)}(x)`$ and $`\|f_1^{(m)}\|_\infty\le(2\pi L)^m(2L)^{1/2}`$, so
```math
T_\omega(f_1,g)=\sum_{m\ge0}\frac1{m!}f_1^{(m)}g_m,\qquad g_m(x)=\int\omega(y)\alpha(y)^mg(x+y)dy,\qquad\hat g_m(\eta)=\hat g(\eta)\int\omega(y)\alpha(y)^me(\eta y)dy .
```
By the Riemann–Lebesgue lemma $`\|g_m\|\to0`$ as $`N\to\infty`$, uniformly in g, for each m, and $`\|g_m\|\le\|\omega\|_1A^m`$ with $`A=\sup_{\mathrm{supp}\,\tau}|\alpha|`$. By dominated convergence $`\|T_\omega(f_1,g)\|\to0`$ as $`N\to\infty`$, uniformly in
$`f,g`$, for fixed L.

*(D<sub>1</sub>), (D<sub>2</sub>), (K).* (D<sub>2</sub>) is weaker than the first statement and (D<sub>1</sub>) follows from (D<sub>2</sub>). For (K) let $`P_N`$ be the projection onto the frequencies in $`[-N,N]`$. By both statements
$`\|T_\omega(f,g)-T_\omega(P_Nf,P_Ng)\|\le\epsilon_N`$ for $`\|f\|,\|g\|\le1`$, with $`\epsilon_N\to0`$. The functions $`T_\omega(P_Nf,P_Ng)`$ have norm $`\le\|\omega\|`$ and frequencies in $`[-2N,2N]`$ (see (2.1) below), so they are uniformly bounded and
equicontinuous, and their restrictions to $`[0,1]`$ form a relatively compact set. So the set in (K) is totally bounded. □

### 1.4 Notation and plan

From now on $`E,\varphi,C_2`$ are fixed with (E1)–(E3). Put $`\psi(y)=y-\varphi(y)`$. By (E2) $`|\varphi(y)-\varphi(y')|\le\frac14|y-y'|`$ on E, so ψ is increasing on E and
```math
\tfrac34|y-y'|\le|\psi(y)-\psi(y')|\le\tfrac54|y-y'|\qquad(y,y'\in E).\qquad(1.5)
```
Consequently the image under ψ of a measure $`b(y)1_E(y)dy`$ with $`|b|\le1`$ has a density bounded by $`4/3`$. C denotes constants that depend only on E and φ; other dependences are indicated. Let
$`C_1\ge1`$ be such that $`E\cup\varphi(E)\cup\psi(E)\subset[-C_1,C_1]`$. Let
```math
\varepsilon(L)=\sup_{|\lambda|\ge L}\Bigl|\int_Ee(\lambda\varphi(y))dy\Bigr| ;\qquad\varepsilon(L)\to0\ (L\to\infty)\text{ by (E3)}.
```
$`P_J`$ is the projection $`\widehat{P_JF}=1_J\hat F`$ (J an interval), and $`T(F,G)(x)=\int_EF(x+\varphi(y))G(x+y)dy`$, so $`\Lambda(F,G,H)=\int T(F,G)H`$.

*Plan.* If Theorem C' fails, a compactness argument (ultrapower) gives an extremal triple $`(F,G,H)`$ for the form on limits of functions F without heavy frequency windows of bounded length (Section 4). Three rules (Section 3) about
frequency windows of length R show that at every infinite scale R the three functions are either all sums of pieces with frequencies in single windows, or all without heavy windows; moreover this happens in the first form at a decreasing
sequence of scales $`R_1\gg R_2\gg\cdots`$, along which the pieces of F become small. In Section 5 the limit objects are described by measures on the Polish group 𝒦 of all chains of windows (neither compact nor locally compact in general; this is not used), and Section 6 (a lemma on
measures on $`\{p+j+r=0\}`$) shows that on a set $`Z\subsetℝ\times E`$ of positive measure there is a relation
```math
𝐩(x+\varphi(y))+𝐪(x+y)+𝐫(x)=0\qquad(1.6)
```
between 𝒦-valued functions. In Section 7 (E2) and (E3) are used to show that 𝐩 is constant on a set of positive measure. This contradicts the smallness of the pieces of F.

## 2. Ultrapowers and frequency windows

### 2.1 Ultrapowers

Fix a non-principal ultrafilter 𝒰 on ℕ. "For almost all i" means: for all i in some set of 𝒰. Let ℋ be the space of bounded sequences $`(F_i)`$ in $`L^2(ℝ)`$ modulo the sequences with
$`\lim_{𝒰}\|F_i\|=0`$. It is a Hilbert space with $`\langle[F_i],[V_i]\rangle=\lim_{𝒰}\int F_i\overline{V_i}`$. A bounded sequence of bounded operators on $`L^2(ℝ)`$ acts on ℋ, and by (1.1) Λ acts by
$`\Lambda([F_i],[G_i],[H_i])=\lim_{𝒰}\Lambda(F_i,G_i,H_i)`$, with values $`T(F,G)\inℋ`$ of T. We have
```math
|\Lambda(F,G,H)|\le|E|^{1/2}\|F\|\,\|G\|\,\|H\| .
```

$`{}^*ℝ`$ is the ordered field of real sequences modulo equality for almost all i; $`ℝ\subset{}^*ℝ`$ (constant sequences). $`x\in{}^*ℝ`$ is *finite* if $`|x|\le K`$ for a real K, *infinite* otherwise, and $`x\approx0`$ if $`|x|\le1/K`$ for all
real $`K>0`$. Functions, intervals etc. depending on i are treated as single objects; for example $`\|P_JF\|`$ for an interval $`J=[J_i]`$ is the norm of $`[P_{J_i}F_i]`$. For $`F=[F_i]`$ and $`0<R\in{}^*ℝ`$ let
```math
e_F(R)=\lim_{𝒰}\ \sup_{|J|=R_i}\|P_JF_i\| ,
```
which does not depend on the representative $`(F_i)`$ and is non-decreasing in R.

If $`\hat F`$ and $`\hat G`$ vanish outside intervals I and J, then $`\widehat{T(F,G)}`$ vanishes outside $`I+J`$, because for Schwartz functions
```math
T(F,G)(x)=\iint\hat F(\xi)\hat G(\eta)e((\xi+\eta)x)\Bigl(\int_Ee(\xi\varphi(y)+\eta y)dy\Bigr)d\xi\,d\eta .\qquad(2.1)
```
Also $`\int TH=\int\hat T(\xi)\hat H(-\xi)d\xi`$.

### 2.2 Windows at scale R

Let $`0<R\in{}^*ℝ`$, $`𝔬_R=\{x\in{}^*ℝ:|x|\le KR\text{ for some real }K\}`$ and $`\Gamma_R={}^*ℝ/𝔬_R`$. $`𝔬_R`$ is a convex subgroup, so $`mx\in𝔬_R`$ with an integer $`m\ne0`$ implies $`x\in𝔬_R`$: **$`\Gamma_R`$ is torsion-free.** For
$`p=\xi+𝔬_R\in\Gamma_R`$ and real $`K>0`$ let $`P_p^K=P_{[\xi-KR,\xi+KR]}`$ on ℋ, and let $`ℋ_p`$ be the closure of $`\bigcup_KP_p^Kℋ`$. This space does not depend on the representative ξ. If $`p\ne p'`$ the windows of p and $`p'`$ are
disjoint for all $`K,K'`$, so $`ℋ_p\perpℋ_{p'}`$. For $`F\inℋ`$ let $`F_p`$ be the orthogonal projection of F onto $`ℋ_p`$; as the projections $`P_p^K`$ increase with K, $`F_p=\lim_{K\to\infty}P^K_pF`$. Let $`𝒲_R`$ be the closed linear
span of all $`ℋ_p`$, $`p\in\Gamma_R`$, and
```math
F_{at}=\sum_{p\in\Gamma_R}F_p\ \text{ (projection onto }𝒲_R),\qquad F_{li}=F-F_{at} .
```
F is **atomic at R** if $`F\in𝒲_R`$ and **light at R** if $`F\perp𝒲_R`$, that is, if all $`F_p=0`$. From (2.1): if $`F\inℋ_p`$, $`G\inℋ_j`$, $`H\inℋ_r`$ then
```math
T(F,G)\inℋ_{p+j},\qquad\Lambda(F,G,H)=0\ \text{ if }p+j+r\ne0 .\qquad(2.2)
```
If $`R'\le R`$ then $`𝔬_{R'}\subset𝔬_R`$. Let $`\pi:\Gamma_{R'}\to\Gamma_R`$ be the natural homomorphism. Since $`\xi+[-KR',KR']\subset\xi+[-KR,KR]`$,
```math
ℋ_{p'}\subsetℋ_{\pi(p')}\ (p'\in\Gamma_{R'}),\qquad𝒲_{R'}\subset𝒲_R,\qquad F_p=\sum_{\pi(p')=p}F_{p'}\ \text{ for }F\in𝒲_{R'},\ p\in\Gamma_R .\qquad(2.3)
```

**Lemma 2.1.** (i) F is light at R if and only if $`e_F(R)=0`$. (ii) If F is light at R, it is light at $`KR`$ for every real K and at every $`R'\le R`$, and there is an infinite $`B\in{}^*ℝ`$ such that F is light at $`BR`$.
(iii) $`\|F_p\|\le\sup_{K\inℝ}e_F(KR)`$ for $`p\in\Gamma_R`$.

*Proof.* (iii) is clear from $`F_p=\lim_KP_p^KF`$. A window of length $`KR`$, K an integer, is a union of K intervals of length R, so $`e_F(KR)\le K^{1/2}e_F(R)`$. So $`e_F(R)=0`$ implies that F is light at R. If $`e_F(R)=s>0`$, choose
$`J_i`$ of length $`R_i`$ with $`\|P_{J_i}F_i\|\ge s/2`$ for almost all i; for the class p of the centres, $`\|F_p\|\ge\|P_p^1F\|\ge s/2`$. This proves (i) and the first part of (ii). For the last claim let $`e_i=\sup_{|J|=R_i}\|P_JF_i\|`$ and let $`B_i`$ be
the largest integer $`\le\min(i,1/e_i)`$ (so $`B_i\to\infty`$ along 𝒰); then $`\sup_{|J|=B_iR_i}\|P_JF_i\|\le B_i^{1/2}e_i\le e_i^{1/2}`$. □

**Lemma 2.2 (multipliers that respect windows).** Let $`R\in{}^*ℝ`$, $`R>0`$. The following operators map every $`ℋ_p`$, $`p\in\Gamma_R`$, into itself and commute with $`F\mapsto F_p`$, $`F\mapsto F_{at}`$, $`F\mapsto F_{li}`$: (a) multiplication by $`1_I`$, where $`I=[I_i]`$ is any
sequence of intervals; (b) translation by any $`h\in{}^*ℝ`$; (c) if $`R\ge1`$, multiplication by a (standard) function $`\theta\in C_c^\infty(ℝ)`$ and by $`e(\mu\cdot)`$, $`\mu\inℝ`$.

*Proof.* The adjoints are operators of the same kind, so it is enough to show that each $`ℋ_p`$ is mapped into itself. (b) is clear. (c): if $`\hat W`$ vanishes outside J, then $`\widehat{\theta W}=\hat\theta*\hat W`$ has outside $`J+[-K,K]`$ a norm at
most $`\|W\|\int_{|\eta|>K}|\hat\theta|`$, which is small for large real K. (a): Let $`W=e(\xi\cdot)w`$, $`\|w\|\le1`$, $`\hat w=0`$ outside $`[-KR,KR]`$; then $`\|w\|_\infty\le(2KR)^{1/2}`$. For real $`|h|\le1`$ and $`V=1_Iw`$
```math
\|V(\cdot+h/R)-V\|\le\|w(\cdot+h/R)-w\|+\|1_I(\cdot+h/R)-1_I\|\,\|w\|_\infty\le2\pi K|h|+(4K|h|)^{1/2}=:\rho(h).
```
So $`\int|\hat V(\zeta)|^2|e(\zeta h/R)-1|^2d\zeta\le\rho(h)^2`$. The mean over $`h\in(0,h_0)`$ of $`|e(\zeta h/R)-1|^2`$ is $`\ge1`$ if $`|\zeta|\ge R/h_0`$. So $`\int_{|\zeta|\ge R/h_0}|\hat V|^2\le\rho(h_0)^2`$, which tends to 0 as the real number $`h_0\to0`$. So
$`V\inℋ_0`$ and $`1_IW\inℋ_p`$. □

### 2.3 Bounded elements

We write $`|F|\le M`$ (M real) if $`F\inℋ`$ has a representative with $`\|F_i\|_\infty\le M`$ for all i; F is **bounded** if this holds for some real M. Let ℬ be the closure in ℋ of the set of bounded elements (a closed linear
subspace). Let $`\theta_M(z)=z`$ for $`|z|\le M`$, $`\theta_M(z)=Mz/|z|`$ for $`|z|>M`$. This is a contraction of ℂ, so $`\theta_M(F)=[\theta_M\circ F_i]`$ is well defined and continuous on ℋ. Since $`|F|\le M`$ if and only if $`\theta_M(F)=F`$, the set $`\{F:|F|\le M\}`$
is closed. Products of two bounded elements are defined in ℋ (and are bounded).

**Lemma 2.3.** Let $`R>0`$ and $`p,j\in\Gamma_R`$.
(i) If $`|F|\le M`$ then $`F_p`$ is a limit of elements $`V\in\bigcup_KP^K_pℋ`$ with $`|V|\le3M`$; in particular $`|F_p|\le3M`$. Hence $`F\inℬ`$ implies $`F_p,F_{at},F_{li}\inℬ`$; and every $`F\inℬ\cap𝒲_R`$ is a limit of finite sums of bounded elements of
$`\bigcup_{K,p}P_p^Kℋ`$.
(ii) If $`U\inℋ_p`$ and $`V\inℋ_j`$ are bounded, then $`UV\inℋ_{p+j}`$ and $`U\overline V\inℋ_{p-j}`$.
(iii) Let $`𝒮_0\subsetℋ`$ be a linear space of bounded elements with $`U\overline VW\in𝒮_0`$ for all $`U,V,W\in𝒮_0`$, and 𝒮 its closure. If $`|F|\le M`$, then the orthogonal projection of F onto 𝒮 is bounded by M.
(iv) If $`|F|\le M`$ then $`|F_{at}|\le M`$ and $`|F_{li}|\le2M`$.

*Proof.* (i) Let $`k\in L^1(ℝ)`$ with $`\hat k(\zeta)=2(1-|\zeta|/2)_+-(1-|\zeta|)_+`$. Then $`\|k\|_1\le3`$, $`0\le\hat k\le1`$, $`\hat k=1`$ on $`[-1,1]`$, $`\hat k=0`$ off $`[-2,2]`$. For $`p=\xi+𝔬_R`$ let $`k_K(x)=KRk(KRx)e(\xi x)`$. Then $`|F*k_K|\le3M`$, $`F*k_K\in P_p^{2K}ℋ`$, and
$`\|F*k_K-P^K_pF\|\le\|P_p^{2K}F-P^K_pF\|\to0`$ as $`K\to\infty`$. The other claims follow by linearity and continuity: if $`F\inℬ\cap𝒲_R`$, then $`F=\sum F_p`$, and if $`F'`$ is bounded and $`\|F-F'\|\le\epsilon`$ then $`\|F_p-F'_p\|\le\epsilon`$.

(ii) For $`U\in P_p^Kℋ`$, $`V\in P_j^{K'}ℋ`$ this is clear, since $`\widehat{UV}=\hat U*\hat V`$. In general approximate $`U,V`$ by elements of this kind with uniform bounds, using (i) (note $`U_p=U`$), and use $`\|UV-U'V'\|\le\|U-U'\|\,\|V\|_\infty+\|U'\|_\infty\|V-V'\|`$.

(iii) Let S be the projection. We claim $`\theta_M(S)\in𝒮`$. As $`\theta_M`$ is continuous it is enough to show $`\theta_M(V)\in𝒮`$ for $`V\in𝒮_0`$, $`|V|\le K`$. Now $`\theta_M(z)=z\rho(|z|^2)`$ with $`\rho(r)=\min(1,Mr^{-1/2})`$ continuous on $`[0,K^2]`$. Let polynomials
$`q_m\to\rho`$ uniformly on $`[0,K^2]`$. Then $`Vq_m(|V|^2)\in𝒮_0`$ and $`\|Vq_m(|V|^2)-\theta_M(V)\|\le\sup_{[0,K^2]}|q_m-\rho|\,\|V\|\to0`$. This proves the claim. Since $`F=\theta_M(F)`$, $`|F-\theta_M(S)|\le|F-S|`$ pointwise, so $`\|F-\theta_M(S)\|\le\|F-S\|`$. As S is
the unique nearest point of 𝒮 to F, $`\theta_M(S)=S`$.

(iv) Let $`𝒮_0`$ be the linear span of the bounded elements of $`\bigcup_{K,p}P_p^Kℋ`$. It satisfies the hypothesis of (iii). By (i) $`F_{at}\in𝒮`$, and $`F-F_{at}\perp𝒲_R\supset𝒮`$. So $`F_{at}`$ is the projection of F onto 𝒮. □

## 3. Bounds and three rules

### 3.1 Bounds

With $`z=x+y`$, respectively $`u=x+\varphi(y)`$, in place of x,
```math
\Lambda(F,G,H)=\int G(z)\int_EF(z-\psi(y))H(z-y)\,dy\,dz=\int F(u)\int_EG(u+\psi(y))H(u-\varphi(y))\,dy\,du .\qquad(3.1)
```
By Cauchy–Schwarz and (1.5), for $`F,H\in L^2(ℝ)`$ and every z
```math
\Bigl|\int_EF(z-\psi(y))H(z-y)\,dy\Bigr|\le(4/3)^{1/2}\|F\|\,\|H\| .\qquad(3.2)
```
For $`f\in L^1\cap L^2`$ and $`S_\pm f(x)=\int_Ef(x\pm\varphi(y))dy`$ we have $`\widehat{S_\pm f}(\xi)=\hat f(\xi)\int_Ee(\pm\xi\varphi(y))dy`$. The last factor is $`\le\varepsilon(L)`$ for $`|\xi|\ge L`$ and $`\le|E|`$ always, and $`|\hat f|\le\|f\|_1`$. So
```math
\|S_\pm f\|\le\varepsilon(L)\|f\|+|E|(2L)^{1/2}\|f\|_1\qquad(L>0).\qquad(3.3)
```

**Lemma 3.1 (bounded distance from an infinite frequency).** Let $`R=1`$ and $`0\ne p\in\Gamma_1`$. Then $`\Lambda(F_p,G,H)=0`$ for all $`F,G,H\inℋ`$.

*Proof.* We may assume $`F_p=e(\xi\cdot)f`$ with $`\|f\|\le1`$, $`\hat f=0`$ outside $`[-K,K]`$, K real, where ξ is infinite because $`p\ne0`$; let also $`\|G\|,\|H\|\le1`$. Since $`\|f^{(m)}\|_\infty\le(2\pi K)^m(2K)^{1/2}`$ we have
$`f(x+\varphi(y))=\sum_m\varphi(y)^mf^{(m)}(x)/m!`$ and
```math
\Lambda(F_p,G,H)=\sum_{m\ge0}\frac1{m!}\int e(\xi x)f^{(m)}(x)H(x)\,G_m(x)\,dx,\qquad G_m(x)=\int_E\varphi(y)^me(\xi\varphi(y))G(x+y)\,dy .
```
$`G_m`$ arises from G by the multiplier $`\eta\mapsto\int_E\varphi(y)^me(\xi\varphi(y)+\eta y)dy`$, so $`\|G_m\|\approx0`$ by (E3), and $`\|G_m\|\le|E|C_1^m`$. So the sum has terms $`\approx0`$ and a summable real majorant
$`(2\pi KC_1)^m(2K)^{1/2}|E|/m!`$; hence it is $`\approx0`$. □

**Lemma 3.2.** Let $`k\in L^2(ℝ)`$ be supported in an interval of length l, $`\check k(\eta)=\int k(v)e(\eta v)dv`$. If the intervals J form a partition of ℝ into intervals of length $`1/l`$, then
$`\sum_J\sup_J|\check k|^2\le C_0l\|k\|^2`$ with an absolute constant $`C_0`$.

*Proof.* By translation and dilation let k be supported in $`[0,1]`$, $`l=1`$. On an interval J of length 1, $`\sup_J|\check k|^2\le\int_J|\check k|^2+2\int_J|\check k||\check k'|\le2\int_J|\check k|^2+\int_J|\check k'|^2`$. Sum over J and use
$`\int|\check k'|^2=\int|2\pi vk(v)|^2dv\le4\pi^2\|k\|^2`$. □

### 3.2 The rules

In Lemmas 3.3–3.5 $`R\in{}^*ℝ`$ is **infinite**.

**Lemma 3.3 (Rule 1).** Let $`F\inℬ`$ be atomic at R, and let $`G\inℋ`$ satisfy $`\inf\{e_G(R/A):A\ge1\text{ real}\}=0`$ (for example, let G be light at R). Then $`T(F,G)=0`$.

*Proof.* By Lemma 2.3(i) and continuity we may assume $`|F|\le M`$ and $`F=e(\xi\cdot)f`$ with $`\hat f=0`$ outside $`[-KR,KR]`$, $`K,M`$ real. Then $`|f|\le M`$ and, by Bernstein's inequality, $`\|f'\|_\infty\le2\pi KRM`$. Let $`\|G\|\le1`$. Fix a
real $`A\ge1`$ and put $`l=A/R\approx0`$. Let $`Y_n=[nl,(n+1)l)`$, let 𝒩 be the set of those n with $`E\cap Y_n\ne\emptyset`$; $`\#𝒩\le C/l`$. For $`n\in𝒩`$ choose $`y_n\in E\cap Y_n`$. By (E2), for $`y\in E\cap Y_n`$,
```math
|f(x+\varphi(y))-f(x+\varphi(y_n))|\le2\pi KRM\,C_2l^2\approx0 .
```
Hence, up to an element of ℋ of norm 0,
```math
T(F,G)(x)=e(\xi x)\sum_{n\in𝒩}f(x+\varphi(y_n))\,Q_nG(x),\qquad Q_nG(x)=\int_{E\cap Y_n}e(\xi\varphi(y))G(x+y)\,dy .
```
$`Q_n`$ is the multiplier with symbol $`m_n(\eta)=\int_{E\cap Y_n}e(\xi\varphi(y)+\eta y)dy`$. By Cauchy–Schwarz in n and Lemma 3.2, with J running through a partition of ℝ into intervals of length $`1/l=R/A`$,
```math
\|T(F,G)\|^2\le M^2\frac Cl\int|\hat G(\eta)|^2\sum_n|m_n(\eta)|^2d\eta\le M^2\frac Cl\Bigl(\sup_J\|P_JG\|^2\Bigr)\sum_n\sum_J\sup_J|m_n|^2\le C M^2\,e_G(R/A)^2,
```
because $`\sum_n\sum_J\sup_J|m_n|^2\le\sum_nC_0l|E\cap Y_n|\le C_0l|E|`$. As C does not depend on A, the hypothesis gives $`T(F,G)=0`$. □

**Lemma 3.4 (Rule 2).** Let $`F\inℬ`$ be light at R and let $`G\inℬ`$ be atomic at R. Then $`T(F,G)=0`$.

*Proof.* *Reductions.* Let V be bounded with $`\|F-V\|\le\epsilon`$. Then $`\|F-V_{li}\|=\|(F-V)_{li}\|\le\epsilon`$ and $`V_{li}`$ is light at R and bounded by Lemma 2.3(iv). So we may assume that F is bounded. By Lemma 2.3(i) we may assume that G is
bounded and $`G=e(\nu\cdot)g`$ with $`\hat g=0`$ outside $`[-KR,KR]`$, K real. So let $`|F|,|G|\le M`$ with $`M\ge1`$, $`\|F\|,\|G\|\le1`$; then $`|g|\le M`$, $`\|g'\|_\infty\le2\pi KRM`$. By Lemma 2.1(ii) there is an infinite B such that F is light at $`BR`$. Let $`l=1/(BR)`$; so
$`lR\approx0`$ and
```math
e:=\sup_{|J|=1/l}\|P_JF\|\approx0 .\qquad(3.4)
```

*Step 1.* Let $`E_t=E\cap(E-t)`$, $`s(y,t)=\varphi(y+t)-\varphi(y)`$ for $`y\in E_t`$, and $`D_sF(u)=F(u)\overline{F(u+s)}`$. We square $`T(F,G)(x)`$, write the second variable as $`y+t`$, and use $`v=x+y`$ instead of x. As
$`x+\varphi(y)=v-\psi(y)`$, $`x+\varphi(y+t)=v-\psi(y)+s(y,t)`$ and $`G(v)\overline{G(v+t)}=e(-\nu t)g(v)\overline{g(v+t)}`$,
```math
\|T(F,G)\|^2=\int_{|t|\le2C_1}e(-\nu t)\int g(v)\overline{g(v+t)}\,S_t(v)\,dv\,dt,\qquad S_t(v)=\int_{E_t}D_{s(y,t)}F(v-\psi(y))\,dy .
```
(All integrals converge absolutely, since $`F,G`$ are bounded and in $`L^2`$.) Here $`\|S_t\|_1\le|E|\|F\|^2\le|E|`$. Let $`𝒜S(v)=\frac1l\int_0^lS(v+w)dw`$. Moving the mean to the other factor we see that
```math
\Bigl|\int g(v)\overline{g(v+t)}\,(S_t-𝒜S_t)(v)\,dv\Bigr|\le\|S_t\|_1\sup_{v,\ 0\le w\le l}\bigl|g(v)\overline{g(v+t)}-g(v-w)\overline{g(v-w+t)}\bigr|\le C M^2KRl\approx0 .
```
So, by Cauchy–Schwarz in $`(t,v)`$, and because $`\int_{|t|\le2C_1}\int|g(v)g(v+t)|^2dvdt\le4C_1M^2`$,
```math
\|T(F,G)\|^4\le C M^2\int_{|t|\le2C_1}\|𝒜S_t\|^2dt+o,\qquad o\approx0 .\qquad(3.5)
```

*Step 2.* The operator 𝒜 is a multiplier with $`|\text{symbol}(\zeta)|^2=\bigl(\frac{\sin\pi l\zeta}{\pi l\zeta}\bigr)^2\le\hat\kappa(\zeta):=\frac2{1+\pi^2l^2\zeta^2}`$, and $`\hat\kappa`$ is the Fourier transform of $`\kappa(\sigma)=\frac2le^{-2|\sigma|/l}`$. Further
$`\hat S_t(\zeta)=\int_{E_t}e(-\zeta\psi(y))\,\widehat{D_{s(y,t)}F}(\zeta)\,dy`$. By Cauchy–Schwarz in y and Parseval
```math
\|𝒜S_t\|^2\le|E|\int_{E_t}\int\hat\kappa(\zeta)|\widehat{D_{s(y,t)}F}(\zeta)|^2d\zeta\,dy=|E|\int_{E_t}\int\kappa(\sigma)\int D_sF(u)\overline{D_sF(u+\sigma)}\,du\,d\sigma\,dy\quad(s=s(y,t)).
```
Now $`D_sF(u)\overline{D_sF(u+\sigma)}=D_\sigma F(u)\overline{D_\sigma F(u+s)}`$, and $`\int D_\sigma F(u)\overline{D_\sigma F(u+s)}du=\int|\widehat{D_\sigma F}(\zeta)|^2e(-\zeta s)d\zeta`$. Since
```math
\int_{|t|\le2C_1}\int_{E_t}e(-\zeta s(y,t))\,dy\,dt=\int_E\int_Ee(\zeta\varphi(y)-\zeta\varphi(y'))\,dy\,dy'=\Bigl|\int_Ee(\zeta\varphi(y))dy\Bigr|^2,
```
we obtain
```math
\int_{|t|\le2C_1}\|𝒜S_t\|^2dt\le|E|\int\kappa(\sigma)\int|\widehat{D_\sigma F}(\zeta)|^2\Bigl|\int_Ee(\zeta\varphi)\Bigr|^2d\zeta\,d\sigma .\qquad(3.6)
```

*Step 3.* Let $`L\ge1`$ be real. We have $`\int\kappa=2`$ and $`\|D_\sigma F\|^2\le M^2`$. So the part $`|\zeta|\ge L`$ of (3.6) is $`\le2|E|M^2\varepsilon(L)^2`$. For $`|\zeta|\le L`$ the last factor in (3.6) is $`\le|E|^2`$, and by Parseval
$`\widehat{D_\sigma F}(\zeta)=\int g_\zeta(k)e(-k\sigma)dk`$ with $`g_\zeta(k)=\hat F(k+\zeta)\overline{\hat F(k)}`$, $`\|g_\zeta\|_1\le1`$. Therefore
```math
\int\kappa(\sigma)|\widehat{D_\sigma F}(\zeta)|^2d\sigma=\iint g_\zeta(k)\overline{g_\zeta(k')}\hat\kappa(k-k')\,dk\,dk'\le\sup_{k'}\int|g_\zeta(k)|\hat\kappa(k-k')dk\le C\sup_{|J|=1/l}\int_J|g_\zeta|\le Ce^2
```
with e from (3.4) (split the k-axis into intervals of length $`1/l`$ around $`k'`$; the suprema of $`\hat\kappa`$ on them are summable with an absolute bound). Altogether $`\|T(F,G)\|^4\le C M^4(\varepsilon(L)^2+Le^2)+o`$ with $`o\approx0`$, $`e\approx0`$, that is,
$`\|T(F,G)\|^4\le C M^4\varepsilon(L)^2`$ for every real L. By (E3) $`T(F,G)=0`$. □

**Lemma 3.5 (Rule 3).** Let $`F\inℋ`$ be light at R and let $`H\inℬ`$ be atomic at R. Then $`\Lambda(F,G,H)=0`$ for all $`G\inℋ`$.

*Proof.* By Lemma 2.3(i) let $`|H|\le M`$ and $`H=e(\rho\cdot)h`$, $`\hat h=0`$ outside $`[-KR,KR]`$, so $`\|h'\|_\infty\le2\pi KRM`$. Let $`\|F\|,\|G\|\le1`$, $`l=1/R`$, and let $`Y_n,𝒩,y_n`$ be as in the proof of Lemma 3.3 (for this l). For
$`y\in E\cap Y_n`$ we have $`|h(u-\varphi(y))-h(u-\varphi(y_n))|\le2\pi KRMC_2l^2\approx0`$. By the second formula in (3.1), up to an infinitesimal error,
```math
\Lambda(F,G,H)=\sum_{n\in𝒩}\int F(u)e(\rho u)\,h(u-\varphi(y_n))\,A_nG(u)\,du,\qquad A_nG(u)=\int_{E\cap Y_n}e(-\rho\varphi(y))G(u+\psi(y))\,dy .
```
$`A_n`$ is the multiplier with symbol $`m_n(\eta)=\int_{E\cap Y_n}e(-\rho\varphi(y)+\eta\psi(y))dy=\check k_n(\eta)`$, where $`k_n`$ is the density of the image of $`e(-\rho\varphi)1_{E\cap Y_n}dy`$ under ψ. By (1.5) $`|k_n|\le4/3`$ and $`k_n`$ is supported in an interval of
length $`\le\frac54l`$. So Lemma 3.2 gives $`\sum_J\sup_J|m_n|^2\le Cl\|k_n\|^2\le Cl^2`$ for a partition of ℝ into intervals J of length $`R=1/l`$ (Lemma 3.2 holds, with another absolute constant and the same proof, if k is supported in an interval of length $`\frac54l`$ and the intervals J have length $`1/l`$). The function $`h(\cdot-\varphi(y_n))A_nP_JG`$ has frequencies in $`J+[-KR,KR]`$, so only the part of F with frequencies in an
interval $`J^\sharp`$ of length $`(2K+1)R`$ contributes to its integral against $`F e(\rho\cdot)`$. Hence
```math
|\Lambda(F,G,H)|\le\sum_J\sum_n\|P_{J^\sharp}F\|\,M\,\|A_nP_JG\|+o\le M\,e_F((2K+1)R)\sum_J\|P_JG\|\sum_n\sup_J|m_n|+o,\qquad o\approx0 .
```
By Cauchy–Schwarz first in n ($`\#𝒩\le C/l`$), then in J, the double sum is $`\le(C/l)^{1/2}\bigl(\sum_n\sum_J\sup_J|m_n|^2\bigr)^{1/2}\|G\|\le C`$. By Lemma 2.1 $`e_F((2K+1)R)=0`$. □

## 4. An extremal triple

**From now on suppose that Theorem C' is false.** Then there are $`\kappa_0>0`$, $`N_i\to\infty`$ and $`F_i,G_i,H_i`$ in the unit ball of $`L^2(ℝ)`$ with $`\hat F_i=0`$ on $`(-N_i,N_i)`$ and $`|\Lambda(F_i,G_i,H_i)|\ge\kappa_0`$. Let $`ℒ\subsetℋ`$ be the space of the
elements that are light at $`R=1`$, and
```math
m_*=\sup\{|\Lambda(F,G,H)|:\ F\inℒ,\ G,H\inℋ,\ \|F\|,\|G\|,\|H\|\le1\} .
```

**Lemma 4.1.** $`m_*>0`$, and the supremum is attained.

*Proof.* Let $`F=[F_i]`$, $`G=[G_i]`$, $`H=[H_i]`$. At $`R=1`$ we have $`F_0=0`$, since $`P_0^KF=0`$ for all real K. By Lemma 3.1 $`\Lambda(F_p,G,H)=0`$ for $`p\ne0`$. So $`|\Lambda(F_{li},G,H)|=|\Lambda(F,G,H)|\ge\kappa_0`$, and $`m_*\ge\kappa_0`$.

For $`n\inℕ`$ let $`(F^{(n)},G^{(n)},H^{(n)})`$ be admissible with $`|\Lambda|\ge m_*-1/n`$, and fix representatives in the unit ball. There are $`𝒜_1\supset𝒜_2\supset\cdots`$ in 𝒰, $`𝒜_n\subset[n,\infty)`$, such that for $`i\in𝒜_n`$: $`|\Lambda(F^{(n)}_i,G_i^{(n)},H_i^{(n)})|\ge m_*-2/n`$
and $`\sup_{|J|=1}\|P_JF_i^{(n)}\|\le1/n`$. For $`i\in𝒜_n\setminus𝒜_{n+1}`$ let $`(F_i,G_i,H_i)=(F_i^{(n)},G_i^{(n)},H_i^{(n)})`$. For $`i\in𝒜_n`$ the new triple satisfies the two inequalities with some $`n'\ge n`$ in place of n. So $`F=[F_i]\inℒ`$ and $`|\Lambda(F,G,H)|\ge m_*`$. □

We fix a maximizing triple $`(F,G,H)`$. Then $`\|F\|=\|G\|=\|H\|=1`$, and we may assume $`\Lambda(F,G,H)=m_*`$.

**Lemma 4.2.** G is bounded, and $`F,H\inℬ`$.

*Proof.* *G.* Let $`Q(z)=\int_EF(z-\psi(y))H(z-y)dy`$. By (3.1) $`\Lambda(F,G',H)=\int G'Q`$ for all $`G'\inℋ`$. So $`\|Q\|\le m_*`$, and $`\int GQ=m_*`$ with $`\|G\|=1`$ gives $`\overline G=Q/m_*`$. By (3.2) $`|G|\le2/m_*`$.

*H.* In the same way $`\overline H=T(F,G)/m_*`$. For real K let $`F''=F1_{\{|F|>K\}}`$ and $`F'=F-F''`$. Then $`|T(F',G)|\le K|E|\,2/m_*`$, and $`\|F''\|_1\le\|F\|^2/K`$, so by (3.3)
```math
\|T(F'',G)\|\le\frac2{m_*}\|S_+|F''|\|\le\frac2{m_*}\bigl(\varepsilon(L)+|E|(2L)^{1/2}/K\bigr).
```
Letting $`K\to\infty`$ and then $`L\to\infty`$ we see that $`T(F,G)`$ is a limit of bounded elements, so $`H\inℬ`$.

*F.* Let $`S(u)=\int_EG(u+\psi(y))H(u-\varphi(y))dy`$. As before, with $`S_-`$, and since G is bounded, $`S\inℬ`$. For $`F'\inℒ`$, $`\Lambda(F',G,H)=\langle F',\overline S\rangle=\langle F',(\overline S)_{li}\rangle`$ with the light part at $`R=1`$. So $`\|(\overline S)_{li}\|\le m_*`$ and
$`\langle F,(\overline S)_{li}\rangle=m_*`$, hence $`F=(\overline S)_{li}/m_*`$, which is in ℬ by Lemma 2.3(i). □

**Lemma 4.3 (dichotomy).** For every infinite $`R\in{}^*ℝ`$ either $`F,G,H`$ are all atomic at R or $`F,G,H`$ are all light at R.

*Proof.* Decompose $`F=F_{at}+F_{li}`$ etc. at the scale R; all parts are in ℬ. In the expansion of $`\Lambda(F,G,H)`$ into 8 terms the following vanish: the terms with $`F_{at},G_{li}`$ by Rule 1; the terms with $`F_{li},G_{at}`$ by Rule 2; the term
$`(F_{li},G_{li},H_{at})`$ by Rule 3; the term $`(F_{at},G_{at},H_{li})`$ because $`T(F_{at},G_{at})\in𝒲_R`$ by (2.2) and $`\overline{H_{li}}\perp𝒲_R`$. So
```math
m_*=\Lambda(F_{at},G_{at},H_{at})+\Lambda(F_{li},G_{li},H_{li}).
```
$`F_{at},F_{li}\inℒ`$, since $`\|P_JP_p^KF\|\le\|P_JF\|`$. Let $`a,b,c`$ be the norms of $`F_{at},G_{at},H_{at}`$ and $`a',b',c'`$ those of the light parts; $`a^2+a'^2=1`$ etc. By the definition of $`m_*`$, $`1\le abc+a'b'c'\le\max(c,c')(ab+a'b')\le\max(c,c')`$. So $`\{c,c'\}=\{0,1\}`$, and by
symmetry $`\{a,a'\}=\{b,b'\}=\{0,1\}`$. As $`abc+a'b'c'\ge1`$, either $`a=b=c=1`$ or $`a'=b'=c'=1`$. □

**Lemma 4.4 (a decreasing sequence of atomic scales).** There are infinite $`R_1\ge R_2\ge R_3\ge\cdots`$ in $`{}^*ℝ`$ such that $`F,G,H`$ are atomic at every $`R_n`$, and $`\|F_p\|^2\le\frac1{n+1}`$ for all $`p\in\Gamma_{R_n}`$.

*Proof.* Let 𝔄 be the set of the infinite R at which $`F,G,H`$ are atomic.

(a) *If $`R\in𝔄`$, there is $`R'\in𝔄`$ with $`R'/R\approx0`$.* Since $`\Lambda(F,G,H)\ne0`$, Rule 1 shows that there is a real $`s>0`$ with $`e_G(R/A)\ge s`$ for all real $`A\ge1`$. Let $`A_i`$ be the largest integer $`m\le\min(i,R_i^{1/2})`$ with
$`\sup_{|J|=R_i/m}\|P_JG_i\|\ge s/2`$. For each $`m\inℕ`$ the integer m satisfies these conditions for almost all i, so $`A=[A_i]`$ is defined and infinite. $`R'=R/A\ge R^{1/2}`$ is infinite and $`e_G(R')\ge s/2`$. So G is not light at $`R'`$, and by Lemma 4.3 $`R'\in𝔄`$.

(b) *For $`n\ge1`$ there is $`r_n\in𝔄`$ with $`e_F(r_n)^2=\frac1{n+1}`$.* The function $`\rho\mapsto\sup_{|J|=\rho}\|P_JF_i\|^2`$ is continuous and non-decreasing on $`(0,\infty)`$ with limits 0 and $`\|F_i\|^2`$ at 0 and ∞. So there is $`r_{n,i}`$ where it has the value $`\frac1{n+1}`$ (for almost all i). As
F is light at every real K (Lemma 2.1), $`r_n`$ is infinite, and F is not light at $`r_n`$. By Lemma 4.3 $`r_n\in𝔄`$.

(c) Put $`R_0=r_1`$, and given $`R_{n-1}\in𝔄`$ choose by (a) $`R_n\in𝔄`$ with $`R_n/\min(R_{n-1},r_n)\approx0`$. For $`p\in\Gamma_{R_n}`$, Lemma 2.1(iii) gives $`\|F_p\|\le\sup_{K\inℝ}e_F(KR_n)\le e_F(r_n)=(n+1)^{-1/2}`$. □

Fix this sequence. Write $`\Gamma_n=\Gamma_{R_n}`$ and $`\pi_n:\Gamma_{n+1}\to\Gamma_n`$ for the natural homomorphisms. A **chain** is a sequence $`\omega=(\omega_n)`$ with $`\omega_n\in\Gamma_n`$ and $`\pi_n(\omega_{n+1})=\omega_n`$.

**Lemma 4.5.** If Theorem C' is false, there are infinite $`R_1\ge R_2\ge\cdots`$ in $`{}^*ℝ`$, a real $`M\ge1`$, and $`F,G,H\inℋ`$ (not the same as above) such that

* (P1) $`|F|,|G|,|H|\le M`$, and $`F,G,H`$ have representatives supported in $`[-M,M]`$;
* (P2) $`F,G,H`$ are atomic at every $`R_n`$;
* (P3) $`\lim_{n\to\infty}\|F_{\omega_n}\|=0`$ for every chain ω;
* (P4) $`\Lambda(F,G,H)\ne0`$.

*Proof.* Start with the maximizing triple and the scales of Lemma 4.4. By (2.3) the spaces $`𝒲_{R_n}`$ decrease with n; let $`P_\infty`$ be the projection onto $`𝒲_\infty=\bigcap_n𝒲_{R_n}`$. If $`|V|\le M'`$, then the projections of V onto $`𝒲_{R_n}`$ are bounded by $`M'`$ (Lemma 2.3(iv)) and
converge to $`P_\infty V`$, so $`|P_\infty V|\le M'`$. For a chain ω let $`ℋ_\omega=\bigcap_nℋ_{\omega_n}`$ (a decreasing intersection by (2.3)), let $`𝒮_0`$ be the linear span of the bounded elements of all $`ℋ_\omega`$, 𝒮 its closure and $`P_*`$ the projection onto 𝒮. By Lemma
2.3(ii), $`U\overline VW\inℋ_{\omega-\omega'+\omega''}`$ if $`U,V,W`$ are bounded elements of $`ℋ_\omega,ℋ_{\omega'},ℋ_{\omega''}`$. So Lemma 2.3(iii) applies: $`|V|\le M'`$ implies $`|P_*V|\le M'`$. Clearly $`𝒮\subset𝒲_\infty`$.

*Bounded functions.* Let $`\epsilon>0`$, and let $`F',H'`$ be bounded elements with $`\|F-F'\|,\|H-H'\|\le\epsilon`$. Put $`F''=P_\infty F'-P_*F'`$ and $`H''=P_\infty H'`$. These are bounded. We have $`P_\infty F=F`$, $`P_\infty H=H`$, and $`P_*F=0`$, because for $`W\inℋ_\omega`$
$`|\langle F,W\rangle|=|\langle F_{\omega_n},W\rangle|\le(n+1)^{-1/2}\|W\|`$ for all n. As $`P_\infty-P_*`$ is a projection, $`\|F-F''\|\le\epsilon`$, and $`\|H-H''\|\le\epsilon`$. So $`\Lambda(F'',G,H'')\ne0`$ if ϵ is small. $`F'',G,H''`$ satisfy (P2). (P3) for $`F''`$: let ω be a chain; $`F''_{\omega_n}`$ converges to the
projection V of $`F''`$ onto $`ℋ_\omega`$, and V is bounded by Lemma 2.3(i) and closedness. So $`V\in𝒮_0`$, and $`\|V\|^2=\langle F'',V\rangle=0`$ since $`F''\perp𝒮`$.

*Bounded supports.* Write again $`F,G,H`$ for $`F'',G,H''`$ and let $`c=\frac12|\Lambda(F,G,H)|`$. For $`k\inℤ`$ let $`I_k=[k,k+1)`$, $`I_k^*=[k-C_1,k+1+C_1]`$. Then $`\Lambda(F_i,G_i,H_i)=\sum_k\Lambda(F_i1_{I_k^*},G_i1_{I_k^*},H_i1_{I_k})`$, and the k-th term is at most $`|E|^{1/2}f_kg_kh_k`$ with
$`f_k=\|F_i1_{I_k^*}\|`$, $`g_k=\|G_i1_{I^*_k}\|`$, $`h_k=\|H_i1_{I_k}\|`$, whose squares have sums bounded by a real number. The k with $`f_k\le\kappa_1`$ contribute together at most $`c/2`$ if the real number $`\kappa_1>0`$ is small, and the number of the other k is at most a real number K. So for
almost all i there is $`k_i`$ with $`|\Lambda(F_i1_{I_{k_i}^*},G_i1_{I_{k_i}^*},H_i1_{I_{k_i}})|\ge c/(2K)`$. Translate these three functions by $`-k_i`$; this does not change Λ. The new functions satisfy (P1) and (P4), and by Lemma 2.2(a),(b) also (P2) and (P3), since cut-off and translation commute with
$`F\mapsto F_p`$. □

## 5. Measures on chains of windows

Suppose that Theorem C' is false and fix $`R_1\ge R_2\ge\cdots`$, M and $`F,G,H`$ as in Lemma 4.5.

### 5.1 The group 𝒦

For each n the set of $`p\in\Gamma_n`$ for which one of $`F_p,G_p,H_p`$ is $`\ne0`$ is countable. Let $`\Gamma'_n`$ be the subgroup of $`\Gamma_n`$ generated by the images in $`\Gamma_n`$ of these sets for all levels $`m\ge n`$. $`\Gamma'_n`$ is countable and torsion-free, contains all $`p\in\Gamma_n`$
with $`F_p\ne0`$, $`G_p\neq0`$ or $`H_p\ne0`$, and $`\pi_n(\Gamma'_{n+1})\subset\Gamma'_n`$. Let
```math
𝒦=\{\omega=(\omega_n)\in\textstyle\prod_n\Gamma'_n:\ \pi_n(\omega_{n+1})=\omega_n\text{ for all }n\},\qquad[p]=\{\omega\in𝒦:\omega_n=p\}\ (p\in\Gamma_n'),\qquad𝒵=\{(p,j,r)\in𝒦^3:p+j+r=0\}.
```
With the discrete topologies on the $`\Gamma'_n`$, 𝒦 is a closed subgroup of the product, so it is a Polish group, and the sets $`[p]`$ are a countable basis of its topology.

### 5.2 Weak limits

Let $`A=[A_i]`$ be bounded, $`|A|\le M'`$. There is $`A_*\in L^\infty(ℝ)`$ with $`\lim_{𝒰}\int A_i\theta=\int A_*\theta`$ for all $`\theta\in L^1(ℝ)`$ (for a representative bounded by $`M'`$; $`A_*`$ depends only on A, as one sees with $`\theta\in L^1\cap L^2`$). If
$`A\inℋ_q`$ for some $`0\ne q\in\Gamma_n`$ then $`A_*=0`$, because a function $`\theta\in C_c^\infty(ℝ)`$ lies in the space $`ℋ_0`$ at scale $`R_n`$, so that $`\int A\theta=\langle A,\overline\theta\rangle=0`$.

**Lemma 5.1.** Let $`A,B`$ be bounded elements with representatives supported in $`[-M,M]`$ and $`\theta\in C_c(ℝ^2)`$. Then
```math
\text{(a)}\ \lim_{𝒰}\int\!\!\int_E\theta(x,y)A_i(x+y)B_i(x)\,dy\,dx=\int\!\!\int_E\theta(x,y)A_*(x+y)B_*(x)\,dy\,dx,
```
and the same holds (b) with $`A(x+\varphi(y))B(x+y)`$, (c) with $`A(x+\varphi(y))B(x)`$ in place of $`A(x+y)B(x)`$.

*Proof.* The integrals are bounded by a constant times $`\|\theta\|_\infty`$, for θ supported in a fixed compact set, so we may assume $`\theta(x,y)=\theta_1(x)\theta_2(y)`$ with continuous $`\theta_1,\theta_2`$ of compact support. If one of $`A,B`$ is a fixed function (constant sequence), then,
after a change of the variable x depending on y, the integral has the form $`\int B_i(x)b(x)dx`$ or $`\int A_i(x)b(x)dx`$ with a fixed $`b\in L^1`$, and the claim is clear. So by bilinearity we may replace $`A,B`$ by $`A-A_*`$, $`B-B_*`$, that is, we may assume $`A_*=B_*=0`$, and we have to show that the limit is 0.

(a) $`V_i(x)=\int_E\theta_2(y)A_i(x+y)dy=\int A_i(z)\,(1_E\theta_2)(z-x)dz`$ tends to 0 for each x, and the $`V_i`$ are equicontinuous, because translation is continuous in $`L^1`$. So $`V_i\to0`$ uniformly on compact sets (along 𝒰), and $`\int\theta_1B_iV_i\to0`$.

(b) With $`u=x+\varphi(y)`$ the integral is $`\int A_i(u)\int_E\theta_1(u-\varphi(y))\theta_2(y)B_i(u+\psi(y))dy\,du`$. Divide E into finitely many Borel sets $`E_k`$ on which φ varies so little that $`\theta_1(u-\varphi(y))`$ may be replaced by $`\theta_1(u-c_k)`$ with a small error. By (1.5)
$`\int_{E_k}\theta_2(y)B_i(u+\psi(y))dy=\int B_i(u+v)b_k(v)dv`$ with fixed $`b_k\in L^1`$; as in (a) this tends to 0 uniformly on compact sets.

(c) Let $`V_i(x)=\int_E\theta_2(y)A_i(x+\varphi(y))dy`$. Then $`\hat V_i(\xi)=\hat A_i(\xi)b(\xi)`$ with $`b(\xi)=\int_E\theta_2(y)e(\xi\varphi(y))dy`$, and $`b(\xi)\to0`$ as $`|\xi|\to\infty`$ **by (E3)**. The $`\hat A_i`$ are equicontinuous and tend to 0 at each point, so uniformly on every $`[-L,L]`$. Hence
$`\lim_{𝒰}\|V_i\|\le\sup_{|\xi|\ge L}|b(\xi)|\lim_{𝒰}\|A_i\|`$ for every L, so $`\|V_i\|\to0`$ and $`\int\theta_1B_iV_i\to0`$. □

### 5.3 The measures α<sub>u</sub>, β<sub>u</sub>, γ<sub>u</sub>

By Lemma 2.3(i) $`|F_p|\le3M`$, and since $`F=1_{[-M,M]}F`$, Lemma 2.2(a) gives $`F_p=1_{[-M,M]}F_p`$; the same for G, H. For $`p\in\Gamma'_n`$ let
```math
f_p=(|F_p|^2)_*,\quad g_p=(|G_p|^2)_*,\quad h_p=(|H_p|^2)_*\qquad(\ge0,\text{ supported in }[-M,M]),\qquad\int f_p=\|F_p\|^2 .
```
For $`0\le\theta\in C_c^\infty`$ we have $`\theta F_{p'}\inℋ_{p'}`$ by Lemma 2.2(c). So for $`p\in\Gamma_n'`$, using (P2) and (2.3),
$`\int\theta f_p=\langle\theta F_p,F_p\rangle=\sum_{\pi_n(p')=p}\langle\theta F_{p'},F_{p'}\rangle=\sum_{\pi_n(p')=p}\int\theta f_{p'}`$; in the same way $`\sum_{p\in\Gamma'_1}\int\theta f_p=\int\theta\,(|F|^2)_*`$. Hence, for all u outside a null set,
```math
f_p(u)=\sum_{p'\in\Gamma'_{n+1},\ \pi_n(p')=p}f_{p'}(u)\quad(n\ge1,\ p\in\Gamma'_n),\qquad\sum_{p\in\Gamma'_1}f_p(u)\le M^2 .
```
By Kolmogorov's extension theorem there is for these u a unique finite Borel measure $`\alpha_u`$ on 𝒦 with $`\alpha_u([p])=f_p(u)`$ for all n, $`p\in\Gamma'_n`$; for the other u put $`\alpha_u=0`$. $`u\mapsto\alpha_u(B)`$ is measurable for every Borel set B. Define $`\beta_u`$, $`\gamma_u`$ in the same way from G, H.
For every $`\omega\in𝒦`$, by (P3),
```math
\int\alpha_u(\{\omega\})\,du=\lim_n\int f_{\omega_n}(u)\,du=\lim_n\|F_{\omega_n}\|^2=0 .\qquad(5.1)
```

### 5.4 The measure λ

Let $`X=ℝ\times E\times𝒵`$, with points $`(x,y,p,j,r)`$. Let $`m_1,m_2,m_3`$ be the finite Borel measures on X given by
```math
\int\Theta\,dm_1=\int\!\!\int_E\iint\Theta(x,y,-j-r,j,r)\,\beta_{x+y}(dj)\gamma_x(dr)\,dy\,dx,
```
```math
\int\Theta\,dm_2=\int\!\!\int_E\iint\Theta(x,y,p,j,-p-j)\,\alpha_{x+\varphi(y)}(dp)\beta_{x+y}(dj)\,dy\,dx,
```
```math
\int\Theta\,dm_3=\int\!\!\int_E\iint\Theta(x,y,p,-p-r,r)\,\alpha_{x+\varphi(y)}(dp)\gamma_x(dr)\,dy\,dx .
```

**Proposition 5.2.** There is a complex Borel measure λ on X with $`\lambda(X)=\Lambda(F,G,H)\ne0`$ that is absolutely continuous with respect to each of $`m_1,m_2,m_3`$.

*Proof.* For $`\theta\in C_c(ℝ^2)`$ and $`U,V,W\inℋ`$ let $`\lambda(\theta;U,V,W)=\lim_{𝒰}\int\int_E\theta(x,y)U_i(x+\varphi(y))V_i(x+y)W_i(x)dydx`$. This is trilinear in $`U,V,W`$ and bounded by $`\|\theta\|_\infty|E|^{1/2}\|U\|\|V\|\|W\|`$.
If $`U\inℋ_p`$, $`V\inℋ_j`$, $`W\inℋ_r`$, with $`p,j,r\in\Gamma_n`$, $`p+j+r\ne0`$, then $`\lambda(\theta;U,V,W)=0`$: by the Stone–Weierstrass theorem θ is on $`ℝ\times[-C_1,C_1]`$ a uniform limit of finite sums of functions $`\theta_1(x)e(\mu y)`$, $`\theta_1\in C_c^\infty(ℝ)`$, $`\mu\inℝ`$, and for
$`\theta=\theta_1(x)e(\mu y)`$ $`\lambda(\theta;U,V,W)=\Lambda(U,\,e(\mu\cdot)V,\,e(-\mu\cdot)\theta_1W)=0`$ by Lemma 2.2(c) and (2.2).

Let $`𝒯_n`$ be the set of $`\sigma=(p,j,r)\in(\Gamma'_n)^3`$ with $`p+j+r=0`$. For $`\theta\in C_c(ℝ^2)`$, $`\sigma\in𝒯_n`$ put $`\lambda(\theta,\sigma)=\lambda(\theta;F_p,G_j,H_r)`$, and let $`1_\sigma`$ be the indicator function of $`\{(p',j',r')\in𝒵:(p'_n,j'_n,r'_n)=\sigma\}`$.

*Claim.* Let $`S\subset𝒯_n`$ be finite, $`\theta_\sigma\in C_c(ℝ^2)`$, $`\Theta=\sum_{\sigma\in S}\theta_\sigma1_\sigma`$. Then
```math
\Bigl|\sum_{\sigma\in S}\lambda(\theta_\sigma,\sigma)\Bigr|^2\le|E|M'\int|\Theta|^2dm_\kappa\qquad(\kappa=1,2,3),\quad M'=\max(\|F\|,\|G\|,\|H\|)^2 .\qquad(5.2)
```
We prove this for $`\kappa=2`$. Put $`\theta_\sigma=0`$ for $`\sigma\notin S`$ and $`V_r(x,y)=\sum_p\theta_{(p,-p-r,r)}(x,y)F_p(x+\varphi(y))G_{-p-r}(x+y)`$. Then
```math
\Bigl|\sum_\sigma\lambda(\theta_\sigma,\sigma)\Bigr|^2=\Bigl|\lim_{𝒰}\sum_r\int\!\!\int_EH_r(x)V_r(x,y)\,dy\,dx\Bigr|^2\le|E|\sum_r\|H_r\|^2\cdot\sum_r\lim_{𝒰}\int\!\!\int_E|V_r|^2dy\,dx .
```
Expand $`|V_r|^2`$ into terms with $`F_p\overline{F_{p'}}(x+\varphi(y))\,G_{-p-r}\overline{G_{-p'-r}}(x+y)`$ and use Lemma 5.1(b). For $`p\ne p'`$, $`F_p\overline{F_{p'}}\inℋ_{p-p'}`$ by Lemma 2.3(ii), so its weak limit is 0. There remains
$`\sum_{p}\int\int_E|\theta_{(p,-p-r,r)}|^2f_p(x+\varphi(y))g_{-p-r}(x+y)dydx`$, and the sum over r is $`\int|\Theta|^2dm_2`$. For $`\kappa=1`$ fix p instead of r and use Lemma 5.1(a) for the products $`G_j\overline{G_{j'}}(x+y)H_{-p-j}\overline{H_{-p-j'}}(x)`$; for $`\kappa=3`$ fix j and use Lemma 5.1(c) for
$`F_p\overline{F_{p'}}(x+\varphi(y))H_{-p-j}\overline{H_{-p'-j}}(x)`$. This proves the claim.

*Definition of λ.* Let 𝒱 be the linear span of all functions $`\theta1_\sigma`$, $`\theta\in C_c(ℝ^2)`$, $`\sigma\in𝒯_n`$, $`n\inℕ`$. If $`n\le N`$ and $`\sigma=(p,j,r)\in𝒯_n`$, then $`1_\sigma`$ is the sum of the $`1_{\sigma'}`$ over the $`\sigma'\in𝒯_N`$ that are mapped to σ, and
```math
\lambda(\theta,\sigma)=\sum_{\sigma'\mapsto\sigma}\lambda(\theta,\sigma')\quad\text{(unconditional convergence)}.\qquad(5.3)
```
Indeed the series converges unconditionally by (5.2). Let $`P,J,Q`$ be finite sets of elements of $`\Gamma'_N`$ over $`p,j,r`$. By trilinearity and the vanishing for $`p'+j'+r'\ne0`$ the partial sum over $`\sigma'\in𝒯_N\cap(P\times J\times Q)`$ is
$`\lambda(\theta;\sum_PF_{p'},\sum_JG_{j'},\sum_QH_{r'})`$, which tends to $`\lambda(\theta;F_p,G_j,H_r)`$ as $`P,J,Q`$ increase, by (2.3) and (P2). So there is a well defined linear functional λ on 𝒱 with $`\lambda(\theta1_\sigma)=\lambda(\theta,\sigma)`$, which can be computed at any sufficiently high level (this is well defined: if $`\sum_k\theta_k1_{\sigma_k}=0`$ on X, write the sum at a common high level N. For $`\sigma'\in𝒯_N`$ with $`1_{\sigma'}\ne0`$ the sum of the corresponding $`\theta_k`$ vanishes on $`ℝ\times E`$. If $`1_{\sigma'}=0`$, then $`\lambda(\theta,\sigma')=0`$ by (5.2). So $`\sum_k\lambda(\theta_k,\sigma_k)=0`$ by (5.3)), and
$`|\lambda(\Theta)|^2\le|E|M'\int|\Theta|^2dm_\kappa`$ for $`\Theta\in𝒱`$, $`\kappa=1,2,3`$. ($`\Theta\in𝒱`$ is at a high level N a possibly infinite sum $`\sum\theta_\sigma1_\sigma`$; apply (5.2) to finite partial sums, which converge to Θ in $`L^2(m_\kappa)`$.)

By the Riesz representation theorem there is $`D\in L^2(m_1)`$ with $`\lambda(\Theta)=\int\Theta D\,dm_1`$, $`\Theta\in𝒱`$. Denote the complex measure $`D\,m_1`$ also by λ. 𝒱 is an algebra of bounded functions, closed under complex conjugation, that generates the Borel sets of X and contains a
sequence increasing to 1. So 𝒱 is dense in $`L^2`$ of the finite measure $`|\lambda|+m_\kappa`$, and $`|\int\Theta d\lambda|^2\le|E|M'\int|\Theta|^2dm_\kappa`$ holds for all bounded Borel functions Θ. Hence λ is absolutely continuous with respect to $`m_\kappa`$.

*Total mass.* λ is carried by $`\{|x|\le M\}`$, since $`\gamma_x=0`$ for almost all $`|x|>M`$. Let $`\theta\in C_c(ℝ^2)`$ be 1 on $`[-M,M]\times[-C_1,C_1]`$. Then $`\lambda(X)=\int\theta d\lambda=\lim\sum_{\sigma\in S}\lambda(\theta,\sigma)`$ for finite $`S\uparrow𝒯_1`$, and as before this limit is
$`\lambda(\theta;F,G,H)=\Lambda(F,G,H)`$. □

**Fibres.** For $`(x,y)\inℝ\times E`$ let $`\sigma_{x,y}`$ be the image of $`|D(x,y,-j-r,j,r)|\,\beta_{x+y}(dj)\gamma_x(dr)`$ in 𝒵, so $`|\lambda|=\int\int_E\sigma_{x,y}dydx`$. Since $`|\lambda|=D_2m_2=D_3m_3`$ with Borel functions $`D_2,D_3\ge0`$, and 𝒵 has a countable generating algebra of Borel sets, the uniqueness of
disintegrations shows: *for almost every $`(x,y)\inℝ\times E`$ the measure $`\sigma_{x,y}`$ is absolutely continuous with respect to the images in 𝒵 of*
```math
\alpha_{x+\varphi(y)}\times\beta_{x+y},\qquad\beta_{x+y}\times\gamma_x,\qquad\alpha_{x+\varphi(y)}\times\gamma_x\qquad(5.4)
```
*under $`(p,j)\mapsto(p,j,-p-j)`$, $`(j,r)\mapsto(-j-r,j,r)`$, $`(p,r)\mapsto(p,-p-r,r)`$.* And $`\{(x,y):\sigma_{x,y}\ne0\}`$ has positive measure, as $`\lambda\ne0`$.

## 6. Reduction to point functions

**Lemma 6.1.** Let $`\alpha,\beta,\gamma`$ be finite Borel measures on 𝒦 and let σ be a finite Borel measure on 𝒵 that is absolutely continuous with respect to the images in 𝒵 of $`\alpha\times\beta`$, $`\beta\times\gamma`$ and $`\alpha\times\gamma`$ (as in (5.4)). Then $`\alpha(\{p\})>0`$, $`\beta(\{j\})>0`$ and
$`\gamma(\{r\})>0`$ for σ-almost every $`(p,j,r)`$.

*Proof.* The hypotheses are symmetric in the three coordinates, so it is enough to consider p. Let $`\alpha_c`$ be the restriction of α to the complement of its (countable) set of atoms. Suppose that $`\sigma(\{(p,j,r):\alpha(\{p\})=0\})>0`$. Replace σ by its restriction to this set and α by $`\alpha_c`$; the
hypotheses remain true. So we may assume that α has no atoms and $`\sigma\ne0`$, and we look for a contradiction.

*Localization.* We identify σ with measures on $`𝒦^2`$ by means of two of the three coordinates; it has densities $`f_{12}`$ with respect to $`\alpha\times\beta`$, $`f_{23}`$ with respect to $`\beta\times\gamma`$, $`f_{13}`$ with respect to $`\alpha\times\gamma`$. The partitions of $`𝒦^2`$ into the sets $`[p]\times[j]`$,
$`p,j\in\Gamma'_n`$, are increasing in n and generate the Borel sets. By the martingale convergence theorem, for σ-almost every $`(p^0,j^0,r^0)\in𝒵`$: $`0<c:=f_{12}(p^0,j^0)<\infty`$, all sets $`[p^0_n]\times[j^0_n]`$ have positive $`\alpha\times\beta`$-measure, and the mean of $`|f_{12}-c|`$ over $`[p_n^0]\times[j_n^0]`$
with respect to $`\alpha\times\beta`$ tends to 0; and similarly for $`f_{23}`$, $`f_{13}`$. Fix such a point and put $`A_n=[p^0_n]`$, $`B_n=[j^0_n]`$, $`C_n=[r^0_n]`$. Let $`\sigma_n`$ be the restriction of σ to $`𝒵\cap(A_n\times B_n\times C_n)`$, divided by its mass. If two coordinates of a point of 𝒵 are in the corresponding sets
$`A_n,B_n,C_n`$, so is the third. So the image of $`\sigma_n`$ under $`(p,j,r)\mapsto(p,j)`$ is the normalized restriction of $`f_{12}\,\alpha\times\beta`$ to $`A_n\times B_n`$. Let $`\alpha_n,\beta_n,\gamma_n`$ be the normalized restrictions of $`\alpha,\beta,\gamma`$ to $`A_n,B_n,C_n`$. Then the variation norm of the difference between this image and $`\alpha_n\times\beta_n`$ is at
most $`2\,\mathrm{mean}|f_{12}-c|/\mathrm{mean}f_{12}\to0`$. The same holds for the other two pairs. We fix n such that all three variation norms are at most $`\epsilon:=1/100`$.

*Fourier analysis.* Let $`m>n`$ and let Δ be the kernel of $`\Gamma'_m\to\Gamma'_n`$, a countable torsion-free group with the discrete topology; let $`\hat\Delta`$ be its (compact) dual group. For $`\chi\in\hat\Delta`$ let
```math
a(\chi)=\int\chi(p_m-p^0_m)\,\alpha_n(dp),\qquad b(\chi)=\int\chi(j_m-j^0_m)\,\beta_n(dj),\qquad c(\chi)=\int\chi(r_m-r^0_m)\,\gamma_n(dr) .
```
For $`(p,j,r)\in𝒵\cap(A_n\times B_n\times C_n)`$ the elements $`p_m-p^0_m`$, $`j_m-j^0_m`$, $`r_m-r_m^0`$ of Δ have sum 0, so $`\chi(p_m-p_m^0)=\overline{\chi(j_m-j_m^0)\chi(r_m-r_m^0)}`$. Integrate this with respect to $`\sigma_n`$. The left side gives $`a(\chi)`$ up to ϵ, the right side gives
$`\overline{b(\chi)c(\chi)}`$ up to ϵ. So $`|a|\le|b||c|+2\epsilon`$, and by symmetry $`|b|\le|a||c|+2\epsilon`$, $`|c|\le|a||b|+2\epsilon`$. Inserting the second inequality into the first and into the third,
```math
|a|(1-|c|^2)\le4\epsilon,\qquad|c|(1-|a|^2)\le4\epsilon .
```
If $`|a(\chi)|\ge\frac12`$, then $`|c|^2\ge1-8\epsilon`$, so $`|c|\ge\frac12`$ and $`|a|^2\ge1-8\epsilon=0.92`$. So the continuous function $`|a|`$ on $`\hat\Delta`$ omits the values in $`[\frac12,0.95]`$. Since Δ is torsion-free, $`\hat\Delta`$ is connected; and $`|a(1)|=1`$. Hence $`|a(\chi)|^2\ge0.92`$ for all χ. With
$`w_d=\alpha_n(\{p:p_m-p_m^0=d\})`$, $`d\in\Delta`$, we have $`a(\chi)=\sum_dw_d\chi(d)`$, and integration over $`\hat\Delta`$ gives $`0.92\le\int|a|^2=\sum_dw_d^2\le\max_dw_d`$.

So for every $`m>n`$ there is a (unique) $`p^{(m)}\in\Gamma'_m`$ with $`\alpha_n([p^{(m)}])\ge0.92`$. By uniqueness these elements form a chain $`\omega\in𝒦`$, and $`\alpha_n(\{\omega\})=\lim_m\alpha_n([p^{(m)}])\ge0.92`$. So α has an atom, a contradiction. □

**Measurable selection of atoms.** For $`q\in\Gamma'_n`$ and real $`s>0`$ the measure $`\alpha_u`$ has an atom of mass $`\ge s`$ in $`[q]`$ if and only if for every $`m\ge n`$ there is $`q'\in\Gamma'_m`$ over q with $`\alpha_u([q'])\ge s`$: for each m there are only finitely many such $`q'`$, so by König's lemma there is a
chain of them, and its limit is an atom of mass $`\ge s`$. So the set $`D_{q,s}`$ of these u is measurable. Fix enumerations of the $`\Gamma'_m`$. For $`u\in D_{q,s}`$ let $`𝐩_{q,s}(u)`$ be the lexicographically first among the finitely many atoms of $`\alpha_u`$ in $`[q]`$ of mass $`\ge s`$. Then
$`𝐩_{q,s}:D_{q,s}\to𝒦`$ is measurable, because its m-th component is determined by the conditions $`u\in D_{q',s}`$, $`q'\in\Gamma'_m`$. Every atom ω of $`\alpha_u`$ is one of the $`𝐩_{q,1/k}(u)`$: take k with $`\alpha_u(\{\omega\})\ge1/k`$ and $`q=\omega_n`$ with n so large that $`[q]`$ contains no
other atom of mass $`\ge1/k`$. So the atoms of $`\alpha_u`$ are the values at u of countably many measurable functions with measurable domains. The same holds for $`\beta_u`$ and $`\gamma_u`$.

**Corollary 6.2.** There are measurable sets $`D_1,D_2,D_3\subsetℝ`$, measurable functions $`𝐩:D_1\to𝒦`$, $`𝐪:D_2\to𝒦`$, $`𝐫:D_3\to𝒦`$ and a measurable set $`Z\subsetℝ\times E`$ with $`|Z|>0`$ such that for all $`(x,y)\in Z`$
```math
x+\varphi(y)\in D_1,\quad x+y\in D_2,\quad x\in D_3,\qquad𝐩(x+\varphi(y))+𝐪(x+y)+𝐫(x)=0 .\qquad(6.1)
```
Moreover $`|\{u\in D_1:𝐩(u)=\omega\}|=0`$ for every $`\omega\in𝒦`$.

*Proof.* By (5.4) and Lemma 6.1, for almost all $`(x,y)`$ in a set of positive measure there are atoms $`p,j,r`$ of $`\alpha_{x+\varphi(y)}`$, $`\beta_{x+y}`$, $`\gamma_x`$ with $`p+j+r=0`$. By the preceding paragraph this set is covered, up to a null set, by countably many sets Z as in (6.1), with 𝐩 one of the countably many
functions for α, etc. One of them has positive measure. (All sets are measurable, since inverse images of null sets under $`(x,y)\mapsto x+\varphi(y)`$, $`x+y`$, x are null sets.) If $`𝐩(u)=\omega`$ then $`\alpha_u(\{\omega\})>0`$; so the last claim follows from (5.1). □

## 7. The functional equation on a set of positive measure

**Proposition 7.1.** Let $`Z\subsetℝ\times E`$ be measurable, $`|Z|>0`$. There is $`c>0`$, depending only on $`Z,E,\varphi`$, such that the following holds. Let Γ be a countable abelian group, let $`D\subsetℝ`$ be measurable and let $`p,q,r:ℝ\to\Gamma`$ be measurable
functions (that is, their level sets are measurable) such that
```math
x+\varphi(y)\in D\quad\text{and}\quad p(x+\varphi(y))+q(x+y)+r(x)=0\qquad\text{for all }(x,y)\in Z.\qquad(7.1)
```
Then there is $`k\in\Gamma`$ with $`|\{u\in D:|u|\le1/c,\ p(u)=k\}|\ge c`$.

The point is that c does not depend on $`\Gamma,p,q,r`$. (For a single triple the claim without uniformity is trivial, since Γ is countable.) We need a lemma on almost additive functions.

**Lemma 7.2.** Let Γ be a countable abelian group, $`g:ℝ\to\Gamma`$ measurable, $`t_1>0`$, $`0<\delta_2\le\frac1{20}`$, and let the set
$`𝒩=\{(h,h')\in(-t_1,t_1)^2:g(h+h')\ne g(h)+g(h')\}`$ have measure $`\le\delta_2t_1^2`$. Then $`|\{h:|h|<\frac{t_1}2,\ g(h)\ne0\}|\le3\delta_2t_1`$.

*Proof.* Let $`I=(-\frac{t_1}2,\frac{t_1}2)`$ and $`h\in I`$. For $`h',h''\in I`$ outside a set of measure $`\le2\delta_2t_1^2`$ we have $`(h+h',h'')\notin𝒩`$ and $`(h+h'',h')\notin𝒩`$, hence $`g(h+h')+g(h'')=g(h+h'+h'')=g(h+h'')+g(h')`$, that is,
$`g(h+h')-g(h')=g(h+h'')-g(h'')`$. So if $`w_k`$ is the measure of $`\{h'\in I:g(h+h')-g(h')=k\}`$ divided by $`t_1`$, then $`\sum_kw_k^2\ge1-2\delta_2`$ and $`\max_kw_k\ge1-2\delta_2`$. Hence for every $`h\in I`$ there is a unique $`k(h)\in\Gamma`$ with
```math
g(h+h')-g(h')=k(h)\quad\text{for all }h'\in I\text{ outside a set of measure}\le2\delta_2t_1 .\qquad(7.2)
```
*k is additive:* let $`h_1,h_2,h_1+h_2\in I`$. The set of $`h'\in I`$ with $`h_2+h'\in I`$ has measure $`\ge t_1/2>6\delta_2t_1`$. So there is such an $`h'`$ for which (7.2) can be used three times in
```math
k(h_1+h_2)=g(h_1+h_2+h')-g(h')=[g(h_1+(h_2+h'))-g(h_2+h')]+[g(h_2+h')-g(h')]=k(h_1)+k(h_2).
```
*$`k(h)=0`$ for small $`|h|`$:* since g is measurable with countably many values, $`|\{h'\in I:g(h+h')\ne g(h')\}|\to0`$ as $`h\to0`$ (finitely many level sets cover $`(-t_1,t_1)`$ up to a set of small measure, and translation is continuous in $`L^1`$); if this measure is $`<t_1/2`$, then $`k(h)=0`$ by (7.2).
*Hence $`k=0`$ on I:* for $`h\in I`$ choose N so large that $`k(h/N)=0`$; by additivity $`k(jh/N)=k((j-1)h/N)+k(h/N)`$, $`j=2,\dots,N`$, so $`k(h)=0`$.

So for each $`h\in I`$, $`g(h+h')=g(h')`$ for $`h'\in I`$ outside a set of measure $`\le2\delta_2t_1`$; and $`g(h+h')=g(h)+g(h')`$ for $`(h,h')\in I^2\setminus𝒩`$. Both hold for $`(h,h')\in I^2`$ outside a set of measure $`\le3\delta_2t_1^2`$, and then $`g(h)=0`$. □

*Proof of Proposition 7.1.* Put $`\delta=10^{-14}`$, $`\eta=10^{-3}`$.

**The box.** Let $`(x_0,y_0)\in Z`$ be a density point of Z. Replace Z by $`Z-(x_0,y_0)`$, E by $`E-y_0`$, φ by $`\varphi(y_0+\cdot)-\varphi(y_0)`$, p by $`p(x_0+\varphi(y_0)+\cdot)`$ and D by $`D-x_0-\varphi(y_0)`$, q by $`q(x_0+y_0+\cdot)`$, r by $`r(x_0+\cdot)`$. Then (7.1), (E1)–(E3) and (1.5) remain
true. So we may assume that $`(0,0)`$ is a point of Z and a density point of Z, $`0\in E`$ and $`\varphi(0)=0`$. Choose $`l\in(0,1)`$ with
```math
C_2l\le\delta,\qquad|𝔅\setminus Z|\le\delta l^2\ \text{ for }\ 𝔅=(-4l,4l)\times(-l,l).
```
Let $`E'=E\cap(-l,l)`$. As $`Z\subsetℝ\times E`$, $`|(-l,l)\setminus E'|\le\delta l`$. For $`y\in E'`$: $`|\varphi(y)|\le C_2y^2\le\delta l`$ and $`|\psi(y)-y|\le\delta l`$. By (E3) there is $`L_0\ge1`$ with
```math
\Bigl|\int_{E'}e(\xi\varphi(y))dy\Bigr|\le\delta l\quad\text{for }|\xi|\ge L_0;\qquad\text{let }\kappa=\min(\delta l,\delta/L_0).\qquad(7.3)
```
$`l,L_0,\kappa`$ depend only on $`Z,E,\varphi`$. For $`\tau>0`$ consider the statement
```math
\mathrm H(\tau):\quad|\{u\in(-2l,2l):p(u+s)\ne p(u)\}|\le\eta l\quad\text{for all real }s\text{ with }|s|\le\tau .
```
As in the proof of Lemma 7.2, the measure in $`\mathrm H(\tau)`$ tends to 0 as $`s\to0`$. So $`\mathrm H(\tau)`$ holds for some $`\tau>0`$, which may depend on p. The main point is the following.

**Claim.** If $`\mathrm H(\tau)`$ holds and $`t_1=\min\bigl((\tau/C_2)^{1/2},\kappa/2\bigr)`$, then $`\mathrm H(t_1/2)`$ holds.

**The Claim implies the proposition.** Let $`\tau_*`$ be the supremum of all τ with $`\mathrm H(\tau)`$ and $`c_*=\min(\kappa/16,1/(16C_2))`$. If $`\tau_*<c_*`$, apply the Claim with some $`\tau\in(\tau_*/2,\tau_*)`$: $`\mathrm H(t_1/2)`$ holds, and $`\frac12(\tau/C_2)^{1/2}>(\tau_*/(8C_2))^{1/2}>\tau_*`$ and
$`\kappa/4>\tau_*`$, so $`t_1/2>\tau_*`$, a contradiction. So $`\mathrm H(\tau)`$ holds for all $`\tau<c_*`$. If $`u\in(-2l,2l)\setminus D`$, then $`(u-\varphi(y),y)\notin Z`$ for all $`y\in E'`$; so $`|(-2l,2l)\setminus D|\,|E'|\le|𝔅\setminus Z|`$ and $`|(-2l,2l)\setminus D|\le\delta l`$. Hence the set of
$`(u,s)\in(-2l,2l)\times(0,c_*)`$ with $`u\notin D`$ or $`u+s\notin D`$ or $`p(u+s)\ne p(u)`$ has measure at most $`(\delta l+(\delta l+c_*)+\eta l)c_*\le2\eta lc_*`$. So there is $`u\in(-2l,2l)\cap D`$ such that $`u+s\in D`$, $`p(u+s)=p(u)`$ for all $`s\in(0,c_*)`$ outside a set of measure $`\le c_*/2`$. With $`k=p(u)`$
we get $`|\{u'\in D:|u'|\le3l,p(u')=k\}|\ge c_*/2`$. After undoing the translation we have the proposition with a constant c that depends on $`c_*,x_0,E,\varphi`$ only.

**Proof of the Claim.** Let $`\mathrm H(\tau)`$ hold. For a function g let $`\Delta_hg(u)=g(u+h)-g(u)`$. Note $`t_1\le\kappa/2\le\delta l/2`$.

*Step 1. For $`|t|\le t_1`$: $`|\{z\in(-3.01l,3.01l):q(z+t)\ne q(z)\}|\le0.3l`$.* Let $`|z|<2.9l`$ and let $`Y_z`$ be the set of $`y\in E'`$ with $`y+t\in E'`$ and $`|z-\psi(y)|<2l`$. It contains all $`y\in E'`$ with $`y+t\in E'`$ and $`|z-y|<2l-\delta l`$. The interval $`\{y:|y|<l,|z-y|<2l-\delta l\}`$ has length at least
$`3l-2.9l-\delta l`$, and $`|\{y\in(-l,l):y\notin E'\text{ or }y+t\notin E'\}|\le2\delta l+|t|\le3\delta l`$. So $`|Y_z|\ge0.05l`$. For $`y\in Y_z`$ let $`x=z-y`$, $`u=x+\varphi(y)=z-\psi(y)\in(-2l,2l)`$, $`s=\varphi(y+t)-\varphi(y)`$; then $`|x|<4l`$ and, by (E2), $`|s|\le C_2t^2\le\tau`$. If $`(x,y)\in Z`$ and
$`(x,y+t)\in Z`$, then by (7.1)
```math
p(u+s)+q(z+t)=-r(x)=p(u)+q(z).
```
So if $`q(z+t)\ne q(z)`$, then every $`y\in Y_z`$ satisfies $`(z-y,y)\notin Z`$ or $`(z-y,y+t)\notin Z`$ or $`p(u+s)\ne p(u)`$. The set of all pairs $`(z,y)`$ with this last property ($`|z|<2.9l`$, $`y\in Y_z`$) has by $`\mathrm H(\tau)`$, applied for each fixed y, measure at most $`2\delta l^2+2l\cdot\eta l`$. So
$`|\{z:|z|<2.9l,\ q(z+t)\ne q(z)\}|\le(2\delta+2\eta)l^2/(0.05l)\le0.05l`$, and the claim of Step 1 follows, since $`0.22l+0.05l\le0.3l`$.

*Step 2. For $`|h|\le t_1`$ and $`|v|\le\kappa`$: $`|\{u:u,u+v\in(-2l,2l),\ \Delta_hp(u+v)\ne\Delta_hp(u)\}|\le200\delta l`$.* Let $`a=\Delta_hp`$, $`b=\Delta_hq`$, $`c=\Delta_hr`$. By (7.1)
```math
a(x+\varphi(y))+b(x+y)+c(x)=0\qquad\text{if }(x,y)\in Z\text{ and }(x+h,y)\in Z.\qquad(7.4)
```
Let $`\zeta:\Gamma\to\{-1,1\}`$ be any function and
```math
m(u)=\int_{E'}\zeta\bigl(c(u-\varphi(y))\bigr)dy .
```
Let $`|u|<2l`$, $`y\in E'`$, $`x=u-\varphi(y)`$. Then $`|x|<3l`$ and $`x+y=u+\psi(y)\in(-3.01l,3.01l)`$. If (7.4) holds at $`(x,y)`$ and $`b(u+\psi(y))=0`$, then $`\zeta(c(x))=\zeta(-a(u))`$. By Step 1 and (1.5) $`|\{y\in E':b(u+\psi(y))\ne0\}|\le\frac43\cdot0.3l=0.4l`$. Let $`f(u)`$ be the measure of the set of $`y\in E'`$ for which
$`(x,y)\notin Z`$ or $`(x+h,y)\notin Z`$. As $`(u,y)\mapsto(u-\varphi(y),y)`$ preserves the measure, $`\int_{-2l}^{2l}f\le2\delta l^2`$, so $`f(u)\le0.05l`$ outside a set $`𝒩_1\subset(-2l,2l)`$ of measure $`\le40\delta l`$. Hence
```math
\zeta(-a(u))\,m(u)\ge|E'|-2(0.4l+0.05l)\ge l\qquad(u\in(-2l,2l)\setminus𝒩_1).\qquad(7.5)
```
On the other hand m is nearly constant on intervals of length κ: let $`\tilde c=\zeta(c)1_{(-3l,3l)}`$ and $`\tilde m(u)=\int_{E'}\tilde c(u-\varphi(y))dy`$, so $`\tilde m=m`$ on $`(-2l,2l)`$, and $`\hat{\tilde m}(\xi)=\hat{\tilde c}(\xi)\int_{E'}e(-\xi\varphi(y))dy`$. The last factor is $`\le\delta l`$ for $`|\xi|\ge L_0`$ and
$`\le2l`$ always, and $`|e(\xi v)-1|\le2\pi L_0\kappa\le2\pi\delta`$ for $`|\xi|\le L_0`$, $`|v|\le\kappa`$. As $`\|\tilde c\|^2\le6l`$,
```math
\|\tilde m(\cdot+v)-\tilde m\|^2=\int|e(\xi v)-1|^2|\hat{\tilde m}(\xi)|^2d\xi\le\bigl(4\delta^2l^2+16\pi^2\delta^2l^2\bigr)6l\le1000\,\delta^2l^3\qquad(|v|\le\kappa).
```
If $`u,u+v\in(-2l,2l)\setminus𝒩_1`$ and $`\zeta(-a(u+v))\ne\zeta(-a(u))`$, then $`|\tilde m(u+v)-\tilde m(u)|\ge2l`$ by (7.5). So
```math
|\{u:u,u+v\in(-2l,2l),\ \zeta(-a(u+v))\ne\zeta(-a(u))\}|\le80\delta l+250\delta^2l\le100\delta l .
```
Take the mean over all $`\zeta\in\{-1,1\}^\Gamma`$ (independent random signs): if $`a(u+v)\ne a(u)`$, then $`\zeta(-a(u+v))\ne\zeta(-a(u))`$ has probability $`\frac12`$. This gives Step 2.

*Step 3. Conclusion.* Let $`g_u(h)=p(u+h)-p(u)`$. Then
```math
g_u(h+h')-g_u(h)-g_u(h')=\Delta_{h'}p(u+h)-\Delta_{h'}p(u).
```
For $`|h|,|h'|<t_1`$, by Step 2 (with $`h'`$ and h in the roles of h and v), this is 0 for all $`u\in I':=(-2l+\kappa,2l-\kappa)`$ outside a set of measure $`\le200\delta l`$. By Fubini, for all $`u\in I'`$ outside a set of measure $`\le4t_1^2\cdot200\delta l/(\delta^{1/2}t_1^2)=800\delta^{1/2}l`$, the
function $`g=g_u`$ satisfies the hypothesis of Lemma 7.2 with $`\delta_2=\delta^{1/2}=10^{-7}`$, and then $`|\{h:|h|<\frac{t_1}2,\ p(u+h)\ne p(u)\}|\le3\delta^{1/2}t_1`$. Therefore
```math
|\{(u,h):u\in I',\ |h|<\tfrac{t_1}2,\ p(u+h)\ne p(u)\}|\le800\delta^{1/2}l\,t_1+4l\cdot3\delta^{1/2}t_1\le900\,\delta^{1/2}lt_1 .
```
Let $`|s|\le t_1/2`$ and $`u,u+s\in I'`$ with $`p(u+s)\ne p(u)`$. For every h with $`|h|<\frac{t_1}2`$ and $`|h-s|<\frac{t_1}2`$ we have $`p(u+h)\ne p(u)`$ or $`p((u+s)+(h-s))\ne p(u+s)`$. These h form an interval of length $`\ge t_1/2`$. Integrating over u and h we get
$`\frac{t_1}2|\{u\in I':u+s\in I',\ p(u+s)\ne p(u)\}|\le2\cdot900\delta^{1/2}lt_1`$. The $`u\in(-2l,2l)`$ with $`u\notin I'`$ or $`u+s\notin I'`$ have measure at most $`2\kappa+|s|\le3\delta l`$. So
```math
|\{u\in(-2l,2l):p(u+s)\ne p(u)\}|\le3600\,\delta^{1/2}l+3\delta l\le\eta l,
```
and $`\mathrm H(t_1/2)`$ holds. □

*Remark.* The proof uses the smallness $`|\varphi(y+t)-\varphi(y)|\le C_2t^2`$ in Step 1, where it transfers the invariance of p under shifts of size τ to invariance of q under the much larger shifts of size $`(\tau/C_2)^{1/2}`$, and (E3) in Step 2, where it brings back the information from q to p without loss.

## 8. End of the proof of Theorem C'

Let $`Z,D_1,𝐩,𝐪,𝐫`$ be as in Corollary 6.2, and let $`c>0`$ be the constant of Proposition 7.1 for this Z. Fix n and apply Proposition 7.1 with $`\Gamma=\Gamma'_n`$, $`D=D_1`$ and the n-th components of $`𝐩,𝐪,𝐫`$, extended by 0 to ℝ. So the set
```math
𝒢_n=\{k\in\Gamma'_n:\ |\{u\in D_1:|u|\le1/c,\ 𝐩(u)_n=k\}|\ge c\}
```
is not empty. It has at most $`2/c^2`$ elements, and $`\pi_n(𝒢_{n+1})\subset𝒢_n`$. By König's lemma there is $`\omega\in𝒦`$ with $`\omega_n\in𝒢_n`$ for all n. The sets $`\{u\in D_1:|u|\le1/c,\ 𝐩(u)_n=\omega_n\}`$ decrease with n, have measure $`\ge c`$, and their intersection is contained in $`\{u\in D_1:𝐩(u)=\omega\}`$.
So $`|\{u\in D_1:𝐩(u)=\omega\}|\ge c>0`$, which contradicts the last statement of Corollary 6.2. This proves Theorem C', and with 1.3 Theorem C. $`\blacksquare`$

## 9. What this does and does not settle

*Settled.* For the slope 0 the condition $`(*)_0`$ (equivalently $`(**)_0`$) is necessary and sufficient for each of (K), (D<sub>1</sub>), (D<sub>2</sub>) of the weight $`\tau1_{E_0}`$ (Corollary C.1). With v1, Theorem A, and Wang's results used in v1 this gives, conditionally on v1, Theorem A and on Wang's preprint, the complete answer to the question of the sheet for all smooth maps
with $`|\{\tau\ne0,\ \alpha'=1\}|=0`$ (Corollary C.2). No rate of decay is obtained: the proof is by contradiction and uses compactness. The slope 1 is treated in the companion text `NOTE-SLOPE-1.md`; the present text proves nothing about it.

*Only (E1)–(E3) are used for Theorem C'.* In particular φ need not be the restriction of a smooth function with vanishing higher derivatives on E; the quadratic flatness (E2) is enough. For the example $`\varphi(y)=y^2`$ on an interval (E2) fails, and that case is of a different nature (Bourgain's theorem).

*What is new here and what is not.* Theorem C, Corollaries C.1, C.2, Rules 1–3, the extremal argument at all scales, the use of measures on chains of windows, Lemma 6.1 and Proposition 7.1 are new as far as I know (I have not found them in the literature on this question: Wang's paper Hexagon 2612.09441v1 and this project's
earlier paper contain no sufficient condition for the slope 0 that is explicit). Standard tools: ultrapowers, Bernstein's inequality, the large sieve type Lemma 3.2, van der Corput/Cauchy–Schwarz (Lemma 3.4 is a variant of v1, Proposition 2.3), the Stone–Weierstrass, Riesz, Kolmogorov and martingale convergence
theorems, disintegration of measures, connectedness of the dual group of a discrete torsion-free abelian group, König's lemma. From v1 only the necessity statements (v1, Lemmas 1.1, 1.2) and, for Corollary C.2, v1, Corollary 1.4 are used. v1, Corollary 1.4 depends on v1, Theorem A and on Wang's Theorems 1.1 and 1.2 (an unrefereed source). For a proof of the statements for all smooth maps without Wang's results see `AUDIT-SLOPE-1.md`, Section 4.
