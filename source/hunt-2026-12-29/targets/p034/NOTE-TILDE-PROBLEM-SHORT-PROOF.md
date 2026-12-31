*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). It contains a second, shorter proof of Theorem 1 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, the solution of the tilde problem: in every discrete abelian group a set Λ with A(Λ) = Ã(Λ) is a Sidon set. It does not answer the question of P034, whether every set Λ with A(Λ) = B_0(Λ) is a Sidon set, for any new group. The second proof is not independent of the first one: Section 7, Remark 1, lists the parts that both have in common, and an error in one of them would affect both. The proof was found by another AI agent (see "Origin" at the end). Three other AI agents, who had no part in finding the proof, checked it. Two of them read the first version of the text (`AUDIT-TILDE-PROBLEM-SHORT-PROOF-1.md`, `AUDIT-TILDE-PROBLEM-SHORT-PROOF-2.md`). Both verdicts are VALID WITH MINOR FIXES: no gap, and no proof had to be changed; the corrections were carried out, and Remarks 3 and 5 and the second paragraph of Remark 2 go back to these two agents. The third one, who had no part in writing the text either, but had audited a part of the first proof before (`AUDIT-TILDE-PROBLEM-ALL-GROUPS-C.md`), audited the whole text in a hostile way (`AUDIT-TILDE-PROBLEM-SHORT-PROOF-3.md`). The verdict of this third report is VALID WITH MINOR FIXES: every proof is correct; what it found in this text concerns the comparison with the first proof in Section 7, Remark 1, and one reference in Section 8. The report contains, written with knowledge of this text, second derivations of the critical steps, among them shorter versions of Steps 1 and 3 in the proof of Lemma 2 (4.1 and 4.2 there), and a third way to finish the proof (4.6 there). Changed after the third audit: two steps were added to the list of the common parts in Remark 1, a sentence there on Theorem 2 of the first note was corrected, and in Section 8 a date was corrected and a reference for Lemma 3 was added. There is no independent (blind) reconstruction. The text is not refereed, and no human has checked it. sha256 of the audited version: bbf6321b313a0d2556a032874c5bf35b10254e737093ed5594f52499e558543d.*

# Sets with $`A(\Lambda)=\tilde A(\Lambda)`$ are Sidon sets: a second, shorter proof

**Summary.** Let *G* be a compact abelian group with dual group Γ, and let $`\Lambda\subset\Gamma`$. Suppose that for every measure μ on *G* whose Fourier transform tends to 0 on Λ there is an integrable function *f* with $`\hat f=\hat\mu`$ on Λ. Then Λ is a Sidon set. This is Theorem 1 of the note `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` in the same folder, quoted here as [T]; it answers the "tilde problem" of the book of Graham and McGehee. We give a second proof, which is shorter. It uses neither quasi-independent sets nor a combinatorial entropy estimate. Instead we consider densities *V* on *G* with $`\|V\|_\infty\le e^t`$ and show that for $`t\ge1`$ the inequality $`|\hat V|\ge\frac12`$ holds for at most $`D\,t`$ elements of Λ, apart from finitely many fixed exceptions. The proof ends with a criterion of Pisier (Section 5); Section 6 contains a direct proof of this last step; it uses Rider's theorem, which is proved in [T], Section 9. This note does not answer the question of Pigno and Saeki, whether the weaker property $`A(\Lambda)=B_0(\Lambda)`$ implies that Λ is a Sidon set.

## 1. Statement and notation

*G* is a compact abelian group (Hausdorff, not necessarily metrizable) with normalised Haar measure $`dx`$, also written $`|\cdot|`$, and Γ is its discrete dual, written additively. For $`\gamma\in\Gamma`$ and $`x\in G`$ the value is $`\gamma(x)\in𝕋=\{|z|=1\}`$; so $`(\gamma+\gamma')(x)=\gamma(x)\gamma'(x)`$, $`(-\gamma)(x)=\overline{\gamma(x)}`$, and $`0\in\Gamma`$ is the trivial character. $`M(G)`$ is the space of complex regular Borel measures, and $`\hat\nu(\gamma)=\int\overline\gamma\,d\nu`$. For $`F\subset\Gamma`$, $`C_F`$ is the space of trigonometric polynomials $`p=\sum_{\gamma\in F}\hat p(\gamma)\gamma`$ (finite sums) with the supremum norm on *G*; for $`\nu\in M(G)`$ we have $`\int p\,d\nu=\sum_\gamma\hat p(\gamma)\hat\nu(-\gamma)`$. The number of elements of a finite set is also written $`|\cdot|`$. Logarithms are natural, and $`\mathrm i`$ is the imaginary unit. A set $`\Lambda\subset\Gamma`$ has the property

**(T)** if for every $`\mu\in M(G)`$ with $`\hat\mu|_\Lambda\in c_0(\Lambda)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on Λ.

Here $`c_0(\Lambda)`$ is the space of all functions φ on Λ for which $`\{|\varphi|\ge\varepsilon\}`$ is finite for every $`\varepsilon>0`$. With $`A(\Lambda)=\{\hat f|_\Lambda:f\in L^1(G)\}`$ and $`\tilde A(\Lambda)=\{\hat\mu|_\Lambda:\mu\in M(G)\}\cap c_0(\Lambda)`$, (T) is the property $`A(\Lambda)=\tilde A(\Lambda)`$; see [T], Section 1, for other definitions of $`\tilde A(\Lambda)`$. Λ is a **Sidon set** if there is *C* with $`\sum|a_\gamma|\le C\|\sum a_\gamma\gamma\|_\infty`$ for all finite sums over Λ; the smallest *C* is the Sidon constant.

**Theorem.** Let Γ be an arbitrary discrete abelian group, and let $`\Lambda\subset\Gamma`$ have (T). Then Λ is a Sidon set.

A **density** is a function $`V\in L^\infty(G)`$ with $`V\ge0`$ and $`\int V\,dx=1`$. Then $`|\hat V|\le1`$ and $`|\hat V(-\chi)|=|\hat V(\chi)|`$. By Parseval's identity and $`\|V\|_2^2\le\|V\|_\infty`$ we have
```math
|\{\chi\in\Gamma:|\hat V(\chi)|\ge\eta\}|\le\eta^{-2}\|V\|_\infty\qquad(\eta>0).\qquad(1.1)
```
For a finite nonempty set $`𝒜\subset\Gamma`$ let
```math
\rho_{𝒜}(x,y)=\Bigl(\frac1{|𝒜|}\sum_{\chi\in𝒜}|\chi(x)-\chi(y)|^2\Bigr)^{1/2}\qquad(x,y\in G).
```
This is a continuous pseudometric on *G* which is invariant under translations. Note that $`1-\mathrm{Re}\,\chi(x)=\frac12|\chi(x)-1|^2`$.

*Plan.* Section 2 contains a quantitative form of (T): the inequality $`|\int p\,d\nu|\le c\|p\|_\infty`$ for all *p* with spectrum in Λ outside a finite set and all probability measures ν whose Fourier coefficients are small on finitely many translates of $`-\Lambda\cup\{0\}`$, except at the trivial character. Section 3 deduces from an inequality of this kind, by a comparison of volumes, that for a density *V* with $`\|V\|_\infty\le e^t`$, $`t\ge1`$, there are at most $`C\,t\log(2+|S'|/t)`$ elements of Λ with $`|\hat V|\ge\frac12`$, apart from finitely many fixed exceptions; here $`S'`$ is the set of those characters in the translates at which $`\hat V`$ is not small. In Section 4 the number of elements of $`S'`$ is estimated by means of the same quantity for another density $`V'`$ with $`\|V'\|_\infty\le e^{Ct}`$. It enters only through its logarithm; so, together with a preliminary bound of the order $`t^2`$, this gives the bound $`D\,t`$.

## 2. A quantitative form of (T)

**Lemma 1.** Let Λ have (T) and put $`R=-\Lambda\cup\{0\}`$. For every $`c>0`$ there are $`\delta\in(0,1)`$ and finite sets $`\Phi\subset\Lambda`$ and $`\Psi\subset\Gamma`$, $`\Psi\ne\emptyset`$, such that
```math
\Bigl|\int p\,d\nu\Bigr|\le c\|p\|_\infty
```
for every $`p\in C_F`$, $`F\subset\Lambda\setminus\Phi`$ finite, and every probability measure ν on *G* with $`|\hat\nu|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$.

This is Lemma 1 of [T] in the case of (T). We repeat the proof.

*Proof.* Suppose that the assertion fails for some *c*. Then $`c<1`$, and for all $`\delta\in(0,1)`$ and all finite $`\Phi\subset\Lambda`$ and $`\emptyset\ne\Psi\subset\Gamma`$ there are a finite $`F\subset\Lambda\setminus\Phi`$, $`p\in C_F`$ with $`\|p\|_\infty\le1`$ and a probability measure ν with $`|\hat\nu|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$ and $`|\int p\,d\nu|>c`$. There are trigonometric polynomials $`k\ge0`$ with $`\int k\,dx=1`$, $`0\le\hat k\le1`$ and with $`\hat k`$ arbitrarily close to 1 on a given finite set (Fejér kernels; see [T], Section 1). Replacing ν by $`\nu*k`$ and multiplying *p* by a unimodular constant we find: a trigonometric polynomial $`g\ge0`$ with $`\int g\,dx=1`$, $`|\hat g|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$ and $`\int pg\,dx>c`$.

We construct trigonometric polynomials $`G_J\ge0`$ $`(J\ge0)`$, $`G_0=1`$, pairwise disjoint finite sets $`F_J\subset\Lambda`$ and $`p_J\in C_{F_J}`$ with $`\|p_J\|_\infty\le1`$ $`(J\ge1)`$. For a trigonometric polynomial *h* let $`\mathrm{spec}\,h=\{\chi:\hat h(\chi)\ne0\}`$. Let $`G_0,\dots,G_J`$ and $`F_i,p_i`$ $`(1\le i\le J)`$ be given, with $`\int G_J\,dx\ge\frac78`$. Let $`m_J`$ be the maximum of 1 and of the numbers $`\|\hat p_i\|_{\ell^1}`$, $`1\le i\le J`$, and put
```math
\delta_{J+1}=\frac{c\,2^{-J-4}}{\|\hat G_J\|_{\ell^1}\,m_J},\qquad\Phi_{J+1}=F_1\cup\dots\cup F_J,\qquad\Psi_{J+1}=-\,\mathrm{spec}\,G_J .
```
As $`\|\hat G_J\|_{\ell^1}\ge\hat G_J(0)\ge\frac78`$, we have $`\delta_{J+1}\in(0,1)`$ and $`\Psi_{J+1}\ne\emptyset`$. Choose $`F_{J+1},p,g`$ as above for $`\delta_{J+1},\Phi_{J+1},\Psi_{J+1}`$. For $`u\in G`$ let $`p_u(x)=p(x-u)`$ and $`g_u(x)=g(x-u)`$. Then
```math
\int_G\Bigl(\int G_Jp_ug_u\,dx\Bigr)du=\int G_J\,dx\cdot\int pg\,dx>c\int G_J\,dx ,
```
so there is *u* with $`\mathrm{Re}\int G_Jp_ug_u\,dx\ge c\int G_J\,dx`$. Put $`G_{J+1}=G_Jg_u`$ and $`p_{J+1}=p_u\in C_{F_{J+1}}`$. For $`\chi\in R`$ we have, because of $`\hat g_u(0)=1`$,
```math
\hat G_{J+1}(\chi)-\hat G_J(\chi)=\sum_{\psi\in\mathrm{spec}\,G_J,\ \psi\ne\chi}\hat G_J(\psi)\,\hat g_u(\chi-\psi),
```
and all $`\chi-\psi`$ in this sum belong to $`(R+\Psi_{J+1})\setminus\{0\}`$. Since $`|\hat g_u|=|\hat g|`$,
```math
|\hat G_{J+1}(\chi)-\hat G_J(\chi)|\le\delta_{J+1}\|\hat G_J\|_{\ell^1}=c\,2^{-J-4}/m_J\qquad(\chi\in R).\qquad(2.1)
```
As $`0\in R`$, this gives $`|\hat G_{J+1}(0)-1|\le\sum_{i\ge0}c\,2^{-i-4}=c/8`$; so $`\int G_{J+1}\,dx\ge\frac78`$, and the construction can be continued. The integrals $`\int G_J\,dx`$ are at most $`\frac98`$.

By (2.1) $`\hat G_J`$ converges uniformly on *R*. The $`\hat G_J`$ have finite supports; so the limit is in $`c_0(R)`$. Let $`\mu\ge0`$ be a weak* cluster point of the measures $`G_J\,dx`$. Then $`\hat\mu=\lim\hat G_J`$ on *R*, and $`\hat\mu|_R\in c_0(R)`$. For $`j\ge1`$ we have $`\mathrm{Re}\int p_jG_j\,dx\ge c\int G_{j-1}\,dx\ge\frac{7c}8`$. For $`J\ge j`$ we have $`-F_j\subset R`$ and $`\|\hat p_j\|_{\ell^1}\le m_J`$; so by (2.1)
```math
\Bigl|\int p_jG_{J+1}\,dx-\int p_jG_J\,dx\Bigr|=\Bigl|\sum_{\gamma\in F_j}\hat p_j(\gamma)\bigl(\hat G_{J+1}(-\gamma)-\hat G_J(-\gamma)\bigr)\Bigr|\le c\,2^{-J-4} .
```
Therefore $`|\int p_j\,d\mu|\ge\frac{7c}8-\frac c8>\frac c4`$ for all $`j\ge1`$.

The measure $`\tilde\mu(E)=\mu(-E)`$ satisfies $`\hat{\tilde\mu}(\gamma)=\hat\mu(-\gamma)=\int\gamma\,d\mu`$; so $`\hat{\tilde\mu}|_\Lambda\in c_0(\Lambda)`$. By (T) there is $`f\in L^1(G)`$ with $`\hat f(\gamma)=\int\gamma\,d\mu`$ for all $`\gamma\in\Lambda`$. As $`p_j\in C_\Lambda`$, $`\int p_j\,d\mu=\sum_\gamma\hat p_j(\gamma)\hat f(\gamma)=\int f(x)p_j(-x)\,dx`$. Let *h* be a trigonometric polynomial with $`\|f-h\|_1<c/8`$. The sets $`F_j`$ are pairwise disjoint; so for large *j* the finite set $`\mathrm{spec}\,h`$ does not meet $`F_j`$, $`\int h(x)p_j(-x)\,dx=\sum_\gamma\hat p_j(\gamma)\hat h(\gamma)=0`$ and $`|\int p_j\,d\mu|\le\|f-h\|_1<c/8`$. This is a contradiction. □

## 3. The volume argument

We fix the number $`c_1=e^{-2}/(10\sqrt2)`$.

**Lemma 2.** Let $`\delta\in(0,1)`$, $`t\ge0`$ and $`S\subset\Gamma\setminus\{0\}`$; the set *S* may be infinite. Let *V* be a density with $`\|V\|_\infty\le e^t`$, and let $`A\subset\Gamma\setminus\{0\}`$ be a finite set with $`|\hat V|\ge\frac12`$ on *A*. Suppose that
```math
\Bigl|\int p\,d\nu\Bigr|\le c_1\|p\|_\infty\qquad\text{for all }p\in C_A\text{ and all probability measures }\nu\text{ on }G\text{ with }|\hat\nu|\le\delta\text{ on }S.\qquad(3.1)
```
Let $`S'=\{\chi\in S:|\hat V(\chi)|>\delta/2\}`$; by (1.1) this set is finite. Then
```math
|A|\le k\log\bigl(e(1+4|S'|/k)\bigr)\qquad\text{for every integer }k\ge16\,\delta^{-2}\bigl(t+\log(6/\delta)\bigr).
```

*Proof.* We may assume $`n:=|A|\ge1`$. In Steps 1 to 3 let $`p\in C_A`$ with $`\|p\|_\infty\le1`$ be given.

*Step 1 (duality). There are a finite set $`S_0\subset S`$ and $`a\inℂ^{S_0}`$ such that $`g=\sum_{\chi\in S_0}a_\chi\overline\chi`$ satisfies*
```math
\mathrm{Re}\,p\le2c_1+\mathrm{Re}\,g\quad\text{on }G,\qquad\sum_\chi|a_\chi|\le2c_1/\delta.\qquad(3.2)
```
Let Δ be the set of all probability measures on *G* with the weak* topology; it is convex and compact. By (3.1) there is no $`\nu\in\Delta`$ with $`\mathrm{Re}\int p\,d\nu\ge2c_1`$ and $`|\hat\nu|\le\delta`$ on *S*. These conditions define closed subsets of Δ; so by compactness there is a finite set $`S_0\subset S`$ such that $`\mathrm{Re}\int p\,d\nu<2c_1`$ for all $`\nu\in\Delta`$ with $`|\hat\nu|\le\delta`$ on $`S_0`$. For $`\nu\in\Delta`$ and $`a\inℂ^{S_0}`$ let $`g_a=\sum_{\chi\in S_0}a_\chi\overline\chi`$ and
```math
L(\nu,a)=\int(\mathrm{Re}\,p-\mathrm{Re}\,g_a)\,d\nu+\delta\sum_{\chi\in S_0}|a_\chi|=\mathrm{Re}\int p\,d\nu+\sum_{\chi\in S_0}\bigl(\delta|a_\chi|-\mathrm{Re}(a_\chi\hat\nu(\chi))\bigr).
```
*L* is affine and continuous in ν, and convex and continuous in *a*. By Sion's minimax theorem $`\inf_a\max_\nu L=\max_\nu\inf_aL`$. If $`|\hat\nu|\le\delta`$ on $`S_0`$, then $`\inf_aL(\nu,a)=L(\nu,0)=\mathrm{Re}\int p\,d\nu<2c_1`$; otherwise $`\inf_aL(\nu,a)=-\infty`$. So there is *a* with
```math
\max_G(\mathrm{Re}\,p-\mathrm{Re}\,g_a)+\delta\sum_\chi|a_\chi|=\max_\nu L(\nu,a)\le2c_1 .
```
Since $`0\notin A`$ and $`0\notin S`$, $`\int p\,dx=\int g_a\,dx=0`$; so the maximum over *G* is at least 0, and (3.2) follows with $`g=g_a`$.

*Step 2 (smoothing).* For a trigonometric polynomial *h* let $`(h*V)(x)=\int h(x-y)V(y)\,dy`$; then $`(h*V)^\wedge=\hat h\,\hat V`$. Let $`Tp=p*V`$. Since $`V\ge0`$ and $`\int V\,dx=1`$, (3.2) gives $`\mathrm{Re}\,Tp\le2c_1+\mathrm{Re}(g*V)`$. In $`g*V=\sum_\chi a_\chi\hat V(-\chi)\overline\chi`$ the terms with $`\chi\notin S'`$ contribute at most $`\frac{2c_1}\delta\cdot\frac\delta2=c_1`$. Let $`g_{S'}`$ be the sum of the terms $`a_\chi\overline\chi`$ of *g* with $`\chi\in S'`$. Then
```math
\mathrm{Re}\,Tp\le3c_1+\mathrm{Re}(g_{S'}*V)\quad\text{on }G.\qquad(3.3)
```

*Step 3 (discretisation).* Let $`\beta=2\sqrt2\,c_1/\delta`$, and let $`𝒵`$ be the finite set consisting of the function 0 and of the functions $`\beta\,\mathrm i^j\overline\chi`$ $`(\chi\in S',\ 0\le j\le3)`$. Let $`𝒢`$ be the set of all functions $`\frac1k(z_1+\dots+z_k)`$ with $`z_1,\dots,z_k\in𝒵`$. Such a function is determined by a multiset of *k* elements of $`𝒵`$; so
```math
|𝒢|\le\binom{4|S'|+k}k\le\Bigl(\frac{e(4|S'|+k)}k\Bigr)^k,\qquad\log|𝒢|\le k\log\bigl(e(1+4|S'|/k)\bigr).\qquad(3.4)
```
The sets $`𝒵`$ and $`𝒢`$ depend only on $`S'`$, δ and *k*, but not on *p*. We claim: *there is $`g'\in𝒢`$ with*
```math
\mathrm{Re}\,Tp\le5c_1+\mathrm{Re}(g'*V)\quad\text{on }G.\qquad(3.5)
```
Write $`a_\chi=\sum_{j=0}^3\mathrm i^jb_{\chi j}`$, where the $`b_{\chi j}\ge0`$ are the positive and negative parts of the real and the imaginary part; then $`\sum_{\chi,j}b_{\chi j}\le\sqrt2\sum_\chi|a_\chi|\le\beta`$. Let $`Z`$ be a random element of $`𝒵`$ which is $`\beta\,\mathrm i^j\overline\chi`$ with probability $`b_{\chi j}/\beta`$ $`(\chi\in S_0\cap S')`$, and 0 with the remaining probability. Its expectation is $`g_{S'}`$. Let $`Z_1,\dots,Z_k`$ be independent copies of $`Z`$ and $`g'=\frac1k\sum_lZ_l\in𝒢`$. For fixed $`x\in G`$ the numbers $`\mathrm{Re}\,Z_l(x)`$ are in $`[-\beta,\beta]`$; so by Hoeffding's inequality
```math
ℙ\bigl(\mathrm{Re}(g_{S'}-g')(x)>c_1\bigr)\le e^{-kc_1^2/(2\beta^2)}=e^{-k\delta^2/16}.
```
By Fubini's theorem there is a value $`g'\in𝒢`$ for which the set $`E=\{x\in G:\mathrm{Re}(g_{S'}-g')(x)>c_1\}`$ has measure $`|E|\le e^{-k\delta^2/16}`$. Since $`|g_{S'}-g'|\le2\beta`$ and $`V\le e^t`$, we have on all of *G*
```math
\mathrm{Re}\bigl((g_{S'}-g')*V\bigr)\le c_1+2\beta\,e^t|E|\le c_1+2\beta\,e^{t-k\delta^2/16}\le c_1+2\beta\cdot\frac\delta6<2c_1 .
```
Together with (3.3) this is (3.5).

*Step 4 (volume).* Identify $`C_A`$ with $`ℂ^A=ℝ^{2n}`$ by means of the coefficients, and let $`\mathrm{vol}`$ be Lebesgue measure. The set $`ℬ=\{p\in C_A:\|p\|_\infty\le1\}`$ is compact, convex and a neighbourhood of 0, so $`0<\mathrm{vol}\,ℬ<\infty`$. For $`g_0,\dots,g_3\in𝒢`$ let
```math
K(g_0,g_1,g_2,g_3)=\{h\in C_A:\ \mathrm{Re}(\mathrm i^jh)\le5c_1+\mathrm{Re}(g_j*V)\ \text{ on }G,\ j=0,1,2,3\} .
```
This set is compact and convex. Applying Step 3 to $`p,\mathrm ip,-p,-\mathrm ip`$ and using $`T(\mathrm i^jp)=\mathrm i^jTp`$ we see that $`Tℬ\subset\bigcup K(g_0,\dots,g_3)`$, the union being taken over all $`(g_0,\dots,g_3)\in𝒢^4`$. As a real-linear map of $`ℂ^A`$, *T* is diagonal and multiplies volumes by $`\prod_{\gamma\in A}|\hat V(\gamma)|^2\ge4^{-n}`$. Hence
```math
4^{-n}\,\mathrm{vol}\,ℬ\le|𝒢|^4\max_{g_0,\dots,g_3\in𝒢}\mathrm{vol}\,K(g_0,\dots,g_3).\qquad(3.6)
```
Let $`K_0=K(0,0,0,0)`$. If $`h\in K_0`$, then $`|\mathrm{Re}\,h|\le5c_1`$ and $`|\mathrm{Im}\,h|\le5c_1`$ on *G*, so $`\|h\|_\infty\le5\sqrt2\,c_1=\frac12e^{-2}`$. Therefore $`\mathrm{vol}\,K_0\le4^{-n}e^{-4n}\,\mathrm{vol}\,ℬ`$. We claim that
```math
\mathrm{vol}\,K(g_0,\dots,g_3)\le\mathrm{vol}\,K_0\qquad\text{for all }g_0,\dots,g_3\in𝒢.\qquad(3.7)
```
Then (3.6) gives $`4^{-n}\le|𝒢|^4\,4^{-n}e^{-4n}`$, i.e. $`n\le\log|𝒢|`$, and the assertion follows from (3.4).

*Proof of (3.7).* Let $`K=K(g_0,\dots,g_3)\ne\emptyset`$, and let $`\varepsilon>0`$. There are $`M\ge1`$ and $`y_1,\dots,y_M\in G`$ with $`|\frac1M\sum_l\chi(y_l)|\le\varepsilon`$ for all $`\chi\in S'`$: if the $`y_l`$ are independent with distribution $`dx`$, then $`𝔼|\frac1M\sum_l\chi(y_l)|^2=\frac1M`$ for each $`\chi\in S'`$, because $`\chi\ne0`$. For $`y\in G`$ and a function *h* on *G* let $`\tau_yh(x)=h(x-y)`$. On $`C_A`$ the map $`\tau_y`$ multiplies the coefficient of $`\gamma`$ by $`\overline{\gamma(y)}`$; so it is an orthogonal map of $`ℝ^{2n}`$ and preserves volumes. Let $`\overline K`$ be the set of all $`\frac1M\sum_lh_l`$ with $`h_l\in\tau_{y_l}K`$. By the Brunn–Minkowski inequality $`\mathrm{vol}\,\overline K\ge\mathrm{vol}\,K`$. If $`h=\frac1M\sum_lh_l`$ with $`h_l\in\tau_{y_l}K`$, then $`\mathrm{Re}(\mathrm i^jh)\le5c_1+\mathrm{Re}\,\frac1M\sum_l\tau_{y_l}(g_j*V)`$. Every $`g_j*V`$ has the form $`\sum_{\chi\in S'}b_\chi\overline\chi`$ with $`\sum|b_\chi|\le\beta`$, and $`\frac1M\sum_l\tau_{y_l}(g_j*V)=\sum_\chi b_\chi\overline\chi\cdot\frac1M\sum_l\chi(y_l)`$ is at most $`\beta\varepsilon`$ in modulus. So
```math
\overline K\subset\{h\in C_A:\mathrm{Re}(\mathrm i^jh)\le5c_1+\beta\varepsilon,\ 0\le j\le3\}=\Bigl(1+\frac{\beta\varepsilon}{5c_1}\Bigr)K_0 ,
```
and $`\mathrm{vol}\,K\le(1+\frac{\beta\varepsilon}{5c_1})^{2n}\,\mathrm{vol}\,K_0`$. For $`\varepsilon\to0`$ we get (3.7). □

## 4. Linear growth

**Lemma 3.** There is an absolute constant $`C_0`$ with the following property. Let *V* be a density with $`\|V\|_\infty\le e^t`$, $`t\ge0`$, let $`\eta,\rho\in(0,1]`$, and let $`𝒜\subset\Gamma`$ be finite and nonempty with $`|\hat V|\ge\eta`$ on $`𝒜`$. Then *G* is the union of at most $`\exp(C_0t/(\eta\rho)^2)`$ balls $`\{x\in G:\rho_{𝒜}(x,y)\le\rho\}`$.

*Proof.* Let $`\zeta_\chi`$ $`(\chi\in𝒜)`$ be independent complex Gaussian variables whose real and imaginary parts are independent and have the distribution $`N(0,1)`$. Let $`f=\mathrm{Re}\sum_{\chi\in𝒜}\zeta_\chi\chi`$, and for $`y\in G`$ let $`Y_y=\int V(x-y)f(x)\,dx`$. Since $`\int V(x-y)\chi(x)\,dx=\chi(y)\,\overline{\hat V(\chi)}`$,
```math
𝔼|Y_y-Y_{y'}|^2=\sum_{\chi\in𝒜}|\hat V(\chi)|^2|\chi(y)-\chi(y')|^2\ge\eta^2|𝒜|\,\rho_{𝒜}(y,y')^2 .
```

*Upper bound.* For $`\lambda>0`$ we have $`\int V(x-y)f(x)\,dx\le\frac1\lambda\bigl(\int V\log V\,dx+\log\int e^{\lambda f}\,dx\bigr)`$ by Jensen's inequality, and $`\int V\log V\,dx\le t`$. For every *x* the variable $`f(x)`$ has the distribution $`N(0,|𝒜|)`$; so $`𝔼\log\int e^{\lambda f}\,dx\le\log\int𝔼\,e^{\lambda f(x)}\,dx=\lambda^2|𝒜|/2`$. Hence $`𝔼\sup_yY_y\le\frac t\lambda+\frac{\lambda|𝒜|}2`$ for all $`\lambda>0`$, i.e. $`𝔼\sup_yY_y\le(2t|𝒜|)^{1/2}`$.

*Lower bound.* Let $`y_1,\dots,y_N\in G`$ satisfy $`\rho_{𝒜}(y_i,y_j)>\rho`$ for $`i\ne j`$. By Sudakov's inequality $`𝔼\max_iY_{y_i}\ge\kappa_0\,\eta\rho\,(|𝒜|\log N)^{1/2}`$ with an absolute constant $`\kappa_0>0`$. So $`\log N\le2t/(\kappa_0\eta\rho)^2`$. If *N* is maximal, the balls of radius ρ with the centres $`y_i`$ cover *G*. □

**Proposition 4.** Let Λ have (T), let $`\delta,\Phi,\Psi`$ be as in Lemma 1 for $`c=c_1`$, and put $`\Lambda'=\Lambda\setminus(\Phi\cup\{0\})`$. There is $`D\ge1`$, depending only on $`\delta`$, $`|\Phi|`$ and $`|\Psi|`$, such that
```math
|\{\lambda\in\Lambda':|\hat V(\lambda)|\ge\tfrac12\}|\le D\,t\qquad\text{for all }t\ge1\text{ and all densities }V\text{ with }\|V\|_\infty\le e^t.
```

*Proof.* Let $`F(t)`$ be the maximum of the left side over all these *V*. By (1.1) $`F(t)\le4e^t<\infty`$. The constants $`C_2,C_3,C_4\ge2`$ below depend only on $`\delta`$.

*Step 1.* Let $`t\ge1`$, let *V* be a density with $`\|V\|_\infty\le e^t`$ for which the maximum $`F(t)`$ is attained, and $`A=\{\lambda\in\Lambda':|\hat V(\lambda)|\ge\frac12\}`$. Let $`S=((-\Lambda\cup\{0\})+\Psi)\setminus\{0\}`$. By Lemma 1 the hypothesis (3.1) is satisfied. Let *k* be the smallest integer with $`k\ge16\,\delta^{-2}(t+\log(6/\delta))`$; then $`t\le k\le C_2t`$, and Lemma 2 gives
```math
F(t)\le C_2t\,\log\bigl(e(1+4|S'|/t)\bigr),\qquad S'=\{\chi\in S:|\hat V(\chi)|>\delta/2\}.\qquad(4.1)
```
By (1.1) $`|S'|\le4\delta^{-2}e^t`$. So we have the preliminary bound
```math
F(t)\le C_4t^2\qquad(t\ge1).\qquad(4.2)
```

*Step 2. We have $`|S'|\le|\Psi|\bigl(\frac43F(C_3t)+|\Phi|+1\bigr)`$.* For $`\psi\in\Psi`$ let $`L_\psi=\{\lambda\in\Lambda':|\hat V(\lambda-\psi)|>\delta/2\}`$. Every element of $`S'`$ has the form $`\psi-\lambda`$ with $`\psi\in\Psi`$ and $`\lambda\in\Lambda'\cup\Phi\cup\{0\}`$, and $`|\hat V(\psi-\lambda)|=|\hat V(\lambda-\psi)|`$. So it is enough to show $`|L_\psi|\le\frac43F(C_3t)`$ for every $`\psi\in\Psi`$.

Let $`L=L_\psi\ne\emptyset`$ and $`𝒜=\{\lambda-\psi:\lambda\in L\}`$; by (1.1) these sets are finite. By Lemma 3 with $`\eta=\delta/2`$ and $`\rho=\frac18`$, *G* is the union of at most $`\exp(256\,C_0\,\delta^{-2}t)`$ balls of $`\rho_{𝒜}`$-radius $`\frac18`$. *G* is also the union of 26 Borel sets on each of which $`\psi`$ varies by at most $`\frac14`$. So the intersection of one of the balls with one of these sets has measure at least $`e^{-C_3t}`$, where $`C_3=256\,C_0\,\delta^{-2}+4`$. Translating it by one of its points we see that the set
```math
U=\{x\in G:\ \rho_{𝒜}(x,0)\le\tfrac14,\ |\psi(x)-1|\le\tfrac14\}
```
has measure $`|U|\ge e^{-C_3t}`$. Let $`V'=1_U/|U|`$; so $`\|V'\|_\infty\le e^{C_3t}`$. For $`x\in U`$ and $`\lambda\in L`$ we have $`\lambda(x)-1=\bigl((\lambda-\psi)(x)-1\bigr)\psi(x)+\psi(x)-1`$; so the mean of $`|\lambda(x)-1|^2`$ over $`\lambda\in L`$ is at most $`\frac2{16}+\frac2{16}=\frac14`$, and the mean of $`1-\mathrm{Re}\,\lambda(x)`$ is at most $`\frac18`$. Hence the mean of $`1-\mathrm{Re}\int\lambda V'\,dx`$ over $`\lambda\in L`$ is at most $`\frac18`$, and $`|\hat V'(\lambda)|\ge\mathrm{Re}\int\lambda V'\,dx\ge\frac12`$ for at least $`\frac34|L|`$ elements λ of *L*. So $`\frac34|L|\le F(C_3t)`$.

*Step 3.* Put $`a=C_3`$ and choose $`D\ge1`$ such that
```math
z>C_2\log\Bigl(e\Bigl(1+4|\Psi|\bigl(\tfrac43a^3z+|\Phi|+1\bigr)\Bigr)\Bigr)\qquad\text{for all }z>D .\qquad(4.3)
```
Suppose that $`F(t_0)>D\,t_0`$ for some $`t_0\ge1`$, and let $`t_i=a^it_0`$. We claim that there is $`i\ge0`$ with $`F(t_i)>D\,t_i`$ and $`F(at_i)\le a^3F(t_i)`$. Otherwise $`F(t_i)>D\,t_i`$ always implies $`F(t_{i+1})>a^3F(t_i)>D\,t_{i+1}`$; so by induction $`F(t_i)\ge a^{3i}F(t_0)`$ for all *i*, while $`F(t_i)\le C_4a^{2i}t_0^2`$ by (4.2). This is impossible for large *i*. For $`t=t_i`$ as in the claim and $`z=F(t)/t>D`$, (4.1) and Step 2 give
```math
z\le C_2\log\Bigl(e\Bigl(1+4|\Psi|\bigl(\tfrac43a^3z+|\Phi|+1\bigr)\Bigr)\Bigr),
```
in contradiction to (4.3). □

**Corollary 5.** Let $`\Lambda'`$ and *D* be as in Proposition 4, and let $`A\subset\Lambda'`$ be finite and nonempty.

(a) $`|\{x\in G:\mathrm{Re}\,\gamma(x)\ge\frac12\text{ for all }\gamma\in A\}|\le(\frac23)^{|A|/D}`$.

(b) If $`|A|\ge2D`$, then $`|\{x\in G:\rho_A(x,0)\le\frac12\}|\le\exp\bigl(-\frac{3|A|}{4D}\bigr)`$.

*Proof.* (a) Let *U* be this set; we may assume $`|U|>0`$. For $`V=1_U/|U|`$ we have $`|\hat V(\gamma)|\ge\mathrm{Re}\int\gamma V\,dx\ge\frac12`$ for $`\gamma\in A`$. So $`|A|\le D\max(1,\log(1/|U|))`$ by Proposition 4. If $`|A|>D`$, then $`|U|\le e^{-|A|/D}`$. If $`|A|\le D`$, take $`\gamma\in A`$; since $`\gamma\ne0`$, $`0=\int\mathrm{Re}\,\gamma\,dx\ge\frac12|U|-(1-|U|)`$, i.e. $`|U|\le\frac23\le(\frac23)^{|A|/D}`$.

(b) Let *U* be this set. It is a neighbourhood of 0, so $`|U|>0`$. Let $`V=1_U/|U|`$. For $`x\in U`$ the mean of $`1-\mathrm{Re}\,\gamma(x)`$ over $`\gamma\in A`$ is at most $`\frac18`$; so, as in Step 2 above, $`|\hat V(\gamma)|\ge\frac12`$ for at least $`\frac34|A|`$ elements of *A*. Hence $`\frac34|A|\le D\max(1,\log(1/|U|))`$. As $`\frac34|A|>D`$, the maximum is $`\log(1/|U|)`$. □

## 5. End of the proof

**Theorem P** (Pisier [P], Proposition, implication (v) ⇒ (i)). *Let $`\Lambda'\subset\Gamma\setminus\{0\}`$, and suppose that there are $`\alpha>0`$ and $`\varrho<1`$ such that*
```math
|\{x\in G:\mathrm{Re}\,\gamma(x)>\varrho\text{ for all }\gamma\in A\}|\le2^{-\alpha|A|}\qquad\text{for all finite }A\subset\Lambda'.
```
*Then $`\Lambda'`$ is a Sidon set.*

*Proof of the Theorem.* Let Λ have (T), and let $`\Lambda'`$ and *D* be as in Proposition 4. By Corollary 5 (a) the condition in Theorem P is satisfied with $`\varrho=\frac12`$ and $`2^{-\alpha}=(\frac23)^{1/D}`$. So $`\Lambda'`$ is a Sidon set. $`\Lambda\setminus\Lambda'`$ is finite, and if $`\Lambda''`$ is a Sidon set with constant $`C''`$ and $`\gamma_0\in\Gamma\setminus\Lambda''`$, then $`\Lambda''\cup\{\gamma_0\}`$ is a Sidon set: for $`h=a\gamma_0+\sum_{\gamma\in\Lambda''}a_\gamma\gamma`$ we have $`|a|=|\int h\,\overline{\gamma_0}\,dx|\le\|h\|_\infty`$, so $`\sum_{\Lambda''}|a_\gamma|\le C''\|h-a\gamma_0\|_\infty\le2C''\|h\|_\infty`$. By induction Λ is a Sidon set. □

## 6. The last step without Theorem P

Let $`\Lambda'`$ and *D* be as in Proposition 4. We prove directly that $`\Lambda'`$ is a Sidon set, with a constant which depends only on *D*. From Section 4 only Corollary 5 (b) is used.

**Lemma 6.** There is $`\theta\in(0,1]`$, depending only on *D*, with the following property. Let $`B\subset\Lambda'`$ be a finite set with $`N\ge2D`$ elements, $`b>0`$, $`\frac b2\le c_\gamma\le b`$ for $`\gamma\in B`$, and let $`W\subset G`$ be a Borel set with $`|W|\ge e^{-3N/(8D)}`$. Let $`\omega=(\omega_\gamma)_{\gamma\in B}`$ be uniformly distributed on $`𝕋^B`$. Then
```math
𝔼\,\sup_{x\in W}\mathrm{Re}\sum_{\gamma\in B}\omega_\gamma c_\gamma\gamma(x)\ge\theta\,bN .
```

*Proof.* Let $`x_1,\dots,x_K`$ be a maximal system of points of *W* with $`\rho_B(x_i,x_j)>\frac12`$ for $`i\ne j`$; it is finite, because *G* is compact and $`\rho_B`$ is continuous. *W* is covered by the balls of $`\rho_B`$-radius $`\frac12`$ with these centres; so $`|W|\le K\,e^{-3N/(4D)}`$ by Corollary 5 (b), and $`\log K\ge3N/(8D)`$. Let $`\zeta_\gamma`$ $`(\gamma\in B)`$ be complex Gaussian variables as in the proof of Lemma 3, and $`X_x=\mathrm{Re}\sum_{\gamma\in B}\zeta_\gamma c_\gamma\gamma(x)`$. For $`i\ne j`$ we have $`𝔼|X_{x_i}-X_{x_j}|^2=\sum_\gamma c_\gamma^2|\gamma(x_i)-\gamma(x_j)|^2\ge\frac{b^2}4\cdot\frac N4`$; so by Sudakov's inequality
```math
𝔼\sup_{x\in W}X_x\ge\kappa_0\,\frac{b\sqrt N}4\Bigl(\frac{3N}{8D}\Bigr)^{1/2}=2\theta_1bN
```
with a number $`\theta_1>0`$ which depends only on *D*. We may write $`\zeta_\gamma=|\zeta_\gamma|\,\omega_\gamma`$, where the $`\omega_\gamma`$ are uniformly distributed on $`𝕋`$ and all $`|\zeta_\gamma|,\omega_\gamma`$ are independent. For $`s\in[0,\infty)^B`$ let $`H(s)=𝔼_\omega\sup_{x\in W}\mathrm{Re}\sum_\gamma s_\gamma\omega_\gamma c_\gamma\gamma(x)`$; this formula defines a convex function of $`s\inℝ^B`$, which is even in each variable, because $`-\omega_\gamma`$ has the same distribution as $`\omega_\gamma`$. So *H* is nondecreasing in each variable on $`[0,\infty)^B`$. Choose $`M\ge1`$, depending only on *D*, with $`𝔼\bigl[|\zeta_\gamma|1_{\{|\zeta_\gamma|>M\}}\bigr]\le\theta_1`$. Splitting $`|\zeta_\gamma|`$ into the parts where $`|\zeta_\gamma|\le M`$ and where $`|\zeta_\gamma|>M`$ we get
```math
2\theta_1bN\le𝔼\,H\bigl((|\zeta_\gamma|)_\gamma\bigr)\le H(M,\dots,M)+\sum_{\gamma\in B}c_\gamma\,𝔼\bigl[|\zeta_\gamma|1_{\{|\zeta_\gamma|>M\}}\bigr]\le M\,H(1,\dots,1)+\theta_1bN .
```
So $`H(1,\dots,1)\ge\theta bN`$ with $`\theta=\theta_1/M`$. We may take $`\kappa_0\le1`$; then $`\theta\le\theta_1<1`$. □

We show that there is a constant $`C_5\ge1`$, depending only on *D*, with
```math
\sum_{\gamma\in A}|c_\gamma|\le C_5\,𝔼\Bigl\|\sum_{\gamma\in A}\omega_\gamma c_\gamma\gamma\Bigr\|_\infty\qquad\text{for all finite }A\subset\Lambda'\text{ and all }(c_\gamma)\inℂ^A,\qquad(6.1)
```
where ω is uniformly distributed on $`𝕋^A`$. By Rider's theorem in the form of Theorem R in [T], Section 9, the Sidon constant of each finite $`A\subset\Lambda'`$ is then at most $`4C_5^4`$. So $`\Lambda'`$ is a Sidon set.

*Proof of (6.1).* The argument is that of [T], Section 8, with Lemma 6 in place of Lemma 10 there. Let $`ℰ`$ be the expectation in (6.1). The distribution of $`(\omega_\gamma c_\gamma)_\gamma`$ depends only on the numbers $`|c_\gamma|`$; so we may assume $`c_\gamma>0`$ for all $`\gamma\in A`$, $`A\ne\emptyset`$.

*Choice of levels.* For $`l\inℤ`$ let $`A_l=\{\gamma\in A:2^{-l-1}<c_\gamma\le2^{-l}\}`$, and let $`l_0`$ be the smallest *l* with $`A_l\ne\emptyset`$. Let $`r\ge2`$ be a number which depends only on *D* and will be fixed below. Let $`l_1`$ be the smallest *l* with $`|A_l|\ge2D`$, let $`l_2`$ be the smallest $`l>l_1`$ with $`|A_l|\ge r|A_{l_1}|`$, let $`l_3`$ be the smallest $`l>l_2`$ with $`|A_l|\ge r|A_{l_2}|`$, and so on; let $`l_1<\dots<l_s`$ be the levels found in this way ($`s\ge0`$). Put $`b_j=2^{-l_j}`$, $`Q_j=A_{l_j}`$ and $`n_j=|Q_j|`$. For $`l<l_1`$ (for all *l*, if $`s=0`$) we have $`|A_l|<2D`$, and for $`l_j<l<l_{j+1}`$ (for $`l>l_s`$, if $`j=s`$) we have $`|A_l|<rn_j`$. Therefore
```math
\sum_{\gamma\in A}c_\gamma\le\sum_l2^{-l}|A_l|\le4D\cdot2^{-l_0}+(1+r)\sum_{j=1}^sb_jn_j .
```
There is $`\gamma\in A`$ with $`c_\gamma>2^{-l_0-1}`$, and $`\|\sum\omega_\gamma c_\gamma\gamma\|_\infty\ge\max_\gamma c_\gamma`$. So $`2^{-l_0}\le2\,ℰ`$. It remains to show
```math
\sum_{j=1}^sb_jn_j\le\frac5{4\theta}\,ℰ;\qquad(6.2)
```
then (6.1) holds with $`C_5=8D+\frac{5(1+r)}{4\theta}`$. Here $`n_1\ge2D`$ and $`n_{j+1}\ge rn_j`$.

*Small neighbourhoods.* Let $`\varepsilon=\theta/10`$, $`W_1=G`$, and for $`2\le j\le s`$ let
```math
W_j=\bigl\{v\in G:\ |\gamma(v)-1|\le2^{i-j}\varepsilon\ \text{ for all }\gamma\in Q_i,\ 1\le i< j\bigr\} .
```
For $`1\le i<j`$ divide $`𝕋`$ into $`a_{ij}=\lceil7\cdot2^{j-i}/\varepsilon\rceil`$ arcs of equal length $`2\pi/a_{ij}\le2^{i-j}\varepsilon`$. So *G* is the union of $`\prod_{i<j}a_{ij}^{n_i}`$ Borel sets *Y* such that $`|\gamma(x)-\gamma(y)|\le2^{i-j}\varepsilon`$ for $`x,y\in Y`$, $`\gamma\in Q_i`$, $`i<j`$. One of these sets has measure at least $`\prod_{i<j}a_{ij}^{-n_i}`$, and $`Y-y\subset W_j`$ for $`y\in Y`$. Since $`n_i\le r^{-(j-i)}n_j`$ and $`\log a_{ij}\le\log(8/\varepsilon)+(j-i)`$,
```math
\log\frac1{|W_j|}\le\sum_{i< j}n_i\log a_{ij}\le n_j\sum_{m\ge1}r^{-m}\bigl(\log(8/\varepsilon)+m\bigr)\le\frac{3n_j}{8D},
```
if *r* is large enough, depending only on *D*. This fixes *r*.

*Finite sets.* Let $`p_j(\omega,x)=\sum_{\gamma\in Q_j}\omega_\gamma c_\gamma\gamma(x)`$. By Lemma 6 $`𝔼\sup_{x\in W_j}\mathrm{Re}\,p_j(\omega,x)\ge\theta b_jn_j`$. The image of $`W_j`$ under $`x\mapsto(\gamma(x))_{\gamma\in Q_j}`$ is totally bounded; so there is a finite set $`W_j'\subset W_j`$ such that for every $`x\in W_j`$ there is $`x'\in W_j'`$ with $`|\gamma(x)-\gamma(x')|\le\varepsilon`$ for all $`\gamma\in Q_j`$, and then $`|p_j(\omega,x)-p_j(\omega,x')|\le\varepsilon b_jn_j`$ for all ω. Hence
```math
𝔼\max_{v\in W_j'}\mathrm{Re}\,p_j(\omega,v)\ge(\theta-\varepsilon)\,b_jn_j .\qquad(6.3)
```

*A chain of points.* The random vectors $`\omega^{(j)}=(\omega_\gamma)_{\gamma\in Q_j}`$, $`1\le j\le s`$, are independent. We define random points $`x_0=0`$ and $`x_j=x_{j-1}+v_j`$ $`(1\le j\le s)`$, where $`v_j`$ is the first point *v* of $`W_j'`$, in a fixed enumeration, for which $`\mathrm{Re}\,p_j(\omega,x_{j-1}+v)`$ is maximal. So $`x_j`$ has only finitely many values and is a Borel function of $`\omega^{(1)},\dots,\omega^{(j)}`$. For a fixed value *z* of $`x_{j-1}`$, $`p_j(\omega,z+v)=\sum_{\gamma\in Q_j}\omega_\gamma\gamma(z)\,c_\gamma\gamma(v)`$, and $`(\omega_\gamma\gamma(z))_{\gamma\in Q_j}`$ has the same distribution as $`\omega^{(j)}`$. As $`x_{j-1}`$ and $`\omega^{(j)}`$ are independent, (6.3) gives $`𝔼\,\mathrm{Re}\,p_j(\omega,x_j)\ge(\theta-\varepsilon)\,b_jn_j`$. For $`\gamma\in Q_j`$ we have $`|\gamma(x_s)-\gamma(x_j)|=|\gamma(v_{j+1}+\dots+v_s)-1|\le\sum_{i=j+1}^s|\gamma(v_i)-1|\le\sum_{i>j}2^{j-i}\varepsilon\le\varepsilon`$, because $`v_i\in W_i`$. So $`|p_j(\omega,x_s)-p_j(\omega,x_j)|\le\varepsilon b_jn_j`$, and
```math
𝔼\,\sup_{x\in G}\mathrm{Re}\sum_{j=1}^sp_j(\omega,x)\ge\sum_{j=1}^s𝔼\,\mathrm{Re}\,p_j(\omega,x_s)\ge(\theta-2\varepsilon)\sum_{j=1}^sb_jn_j=\frac{4\theta}5\sum_{j=1}^sb_jn_j .
```
Finally, integrating inside the norm over the variables $`\omega_\gamma`$ with $`\gamma\in A\setminus\bigcup_jQ_j`$ we see that $`ℰ\ge𝔼\|\sum_jp_j(\omega,\cdot)\|_\infty`$. This proves (6.2). □

## 7. Remarks

1. *Comparison with the first proof.* The following parts are common to both proofs: Lemma 1; in the proof of Lemma 2 the duality (Step 1), the convolution with a probability measure which has large coefficients on *A*, the finite set $`𝒢`$ with the count (3.4) and the random choice of $`g'`$ (first half of Step 3), and the comparison of volumes (Step 4); the count (1.1); the passage from a covering by balls to the measure of a ball with the centre 0; the averaging argument which shows that the normalised indicator function of a ball of $`\rho_{𝒜}`$ has large coefficients at most elements of $`𝒜`$; the count of the elements of $`S'`$ by means of the translates of Λ (first lines of Step 2) and the recursion (Step 3) in the proof of Proposition 4; and the passage from $`\Lambda'`$ to Λ. An error there would affect both proofs. Section 6 also has the choice of the levels, the small neighbourhoods, the chain of points and Rider's theorem in common with [T]; in [T] they serve to prove a known theorem of Pisier, of which Bourgain gave another proof (see [T], Section 8). The rest is different. In [T] the growth of Λ is measured by the largest number $`q(A)`$ of elements of a quasi-independent subset of *A*, and the combination *g* of Step 1 is approximated uniformly on *G* (Proposition 8 there), which needs the entropy estimate of [T], Section 3. Here the growth is measured by *t*, and *g* is approximated only up to a set of small measure, which does no harm because of the convolution with *V*. So quasi-independent sets do not occur, and Sections 3, 4 and 8 of [T] are not needed for the Theorem. Theorem 2 of [T] is needed in neither proof: (4.2) follows from (4.1) and (1.1) in the same way as (7.1) of [T] follows from (7.2) there and the trivial bound $`f(m)\le3^m`$, see Remark 5 in Section 7 of [T]. In the proof of the Theorem we use from [T] only the kernels of Section 1 and, if Section 6 replaces Theorem P, Theorem R of Section 9.

2. *The property (S).* Λ has the property (S) of Pigno and Saeki, $`A(\Lambda)=B_0(\Lambda)`$, if for every $`\mu\in M(G)`$ with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on Λ. *If Λ has (S), there is a constant $`C=C(\Lambda)`$ with*
```math
|A|\le C\Bigl(1+\log\frac1{|\{x\in G:\rho_A(x,0)\le\frac12\}|}\Bigr)^2\qquad\text{for all finite nonempty }A\subset\Lambda\setminus\{0\}.\qquad(7.1)
```
Indeed, by Lemma 1 of [T] there are $`\delta\in(0,1)`$ and a finite set $`\Phi\subset\Lambda`$ such that (3.1) holds for $`S=\Gamma\setminus\{0\}`$ and all finite sets in $`\Lambda\setminus\Phi`$ in place of *A*. If $`|A|<2|\Phi|`$, the estimate holds with $`C=2|\Phi|`$. Otherwise $`A'=A\setminus\Phi`$ has at least $`|A|/2`$ elements. Let *U* be the set in (7.1), $`t=\log(1/|U|)`$ and $`V=1_U/|U|`$. For $`x\in U`$ the mean of $`1-\mathrm{Re}\,\gamma(x)`$ over $`\gamma\in A'`$ is at most $`\frac14`$; so $`|\hat V|\ge\frac12`$ on a set $`A_1\subset A'`$ with $`|A_1|\ge|A'|/2`$. By (1.1) $`|S'|\le4\delta^{-2}e^t`$, and Lemma 2 gives $`|A_1|\le C(\delta)(1+t)^2`$. — By Corollary 6 of [T] the logarithm in (7.1) is at most a multiple of $`q(A)`$ (this also follows from a theorem of L. Rodríguez-Piazza of 1987 and Sudakov's inequality; the theorem is quoted and proved in `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`, same folder, Theorem 2); so (7.1) contains the estimate $`|A|\le C\,q(A)^2`$ of [T], Theorem 2. For sets with (S) Step 2 in the proof of Proposition 4 is not available: $`S'`$ can have about $`e^t`$ elements, and only those of them which belong to finitely many translates of $`-\Lambda\cup\{0\}`$ are controlled by the growth of Λ. For sets with (T) the exponent in (7.1) is 1: use Proposition 4 in place of Lemma 2 in this proof. Therefore the exponent 2 can be replaced by 1 for all sets with (S) if and only if all these sets are Sidon sets. For if (7.1) holds for Λ with the exponent 1 and a constant $`C\ge1`$, then Corollary 5 (b) holds with $`\Lambda\setminus\{0\}`$ in place of $`\Lambda'`$ and $`D=\frac32C`$: if $`|A|\ge2D=3C`$, then $`\log(1/|U|)\ge\frac{|A|}C-1\ge\frac{2|A|}{3C}\ge\frac{3|A|}{4D}`$; and Section 6 uses nothing else. This note does not answer the question whether this is so.

   Lemma 2 alone, with $`S=\Gamma\setminus\{0\}`$, does not give an estimate $`|A|\le C\,q(A)`$ for all sets with (S), whatever densities with $`|\hat V|\ge\frac12`$ on at least half of *A* are used. This is shown by the example in the file `NOTE-TILDE-PROBLEM-LIMIT-OF-METHOD.md` (same folder). There Λ is a Sidon set in the dual of the Cantor group, and for all large *m* it contains a set $`A_m`$ with $`|A_m|=2^{16}m`$ and $`q(A_m)=m`$, which spans a group $`W`$ with $`2^m`$ elements. Let *V* be a density with $`\|V\|_\infty\le e^t`$ and with $`|\hat V|\ge\frac12`$ on at least half of $`A_m`$, and let $`0<\delta\le c_1`$ (the δ of Lemma 1 of [T] for $`c=c_1`$ has this property; take $`p=\gamma\in\Lambda\setminus\Phi`$ and $`\nu=(1-\delta)\,dx+\delta\cdot(\text{unit mass at }0)`$ there). In Section 3 of that file take $`d\kappa=V\,dx`$. The set $`U'`$ there consists of at most 64 cosets of $`W^\perp`$, each of which has Haar measure $`2^{-m}`$, and $`\int_{U'}V\,dx\ge\frac13`$; so $`e^t\ge2^m/192`$. By (3) there, with $`\frac\delta2`$ in place of δ, $`|\hat V(\chi)|>\frac\delta2`$ holds for at least $`(\frac1{576}-\frac{\delta^2}4)2^m-1`$ characters $`\chi\ne0`$. The bound in Lemma 2 increases with *k* and with $`|S'|`$, and $`k\ge16\,\delta^{-2}t`$ there; so for $`S=\Gamma\setminus\{0\}`$ and large *m* it is at least $`c(\delta)m^2=c(\delta)\,q(A_m)^2`$ for every admissible *k*, with some $`c(\delta)>0`$. This is a statement on the method; it does not say that the exponent 2 in (7.1) is sharp for sets with (S).

3. *The converse.* Every Sidon set has (T). So by Proposition 4 (the finite set Φ is absorbed in *D*, because $`t\ge1`$), Corollary 5 (b) and Section 6 a set $`\Lambda\subset\Gamma\setminus\{0\}`$ is a Sidon set if and only if there is *D* with $`|\{\lambda\in\Lambda:|\hat V(\lambda)|\ge\frac12\}|\le D\,t`$ for all $`t\ge1`$ and all densities *V* with $`\|V\|_\infty\le e^t`$. The necessity of this condition also follows directly from Rudin's inequality $`\|p\|_q\le BC\sqrt q\,\|p\|_2`$ $`(q\ge2)`$ for polynomials *p* with spectrum in a set with the Sidon constant *C*, where *B* is an absolute constant. By Corollary 5 (a) the condition implies the one in Theorem P; so its sufficiency also follows from Pisier's theorem, and we do not claim that this characterisation is new.

4. *A finite form.* *For every $`\delta\in(0,1)`$ there is a constant $`C(\delta)`$ such that the following holds for all discrete abelian groups Γ. Let $`E\subset\Gamma\setminus\{0\}`$ be finite, and suppose that $`|\int p\,d\nu|\le c_1\|p\|_\infty`$ for all $`p\in C_E`$ and all probability measures ν on $`G`$ with $`|\hat\nu|\le\delta`$ on $`-E`$. Then the Sidon constant of $`E`$ is at most $`C(\delta)`$.* For the proof take $`\Lambda=\Lambda'=E`$, $`\Phi=\emptyset`$ and $`\Psi=\{0\}`$ in Section 4; the hypothesis replaces Lemma 1, and in Step 3 the trivial bound $`F(t)\le|E|`$ can be used in place of (4.2). So *D* depends only on $`\delta`$, and Section 6 gives the assertion. This is Remark 4 in Section 7 of [T], with the smaller constant $`c_1`$ in place of $`c_*=e^{-2}/(3\sqrt2)`$; so the hypothesis is stronger here, and the statement is contained in that remark.

5. *Theorem P.* The argument of Section 6 also proves Theorem P in the form in which it is quoted in Section 5. Let α and ϱ be as there. Choose $`\tau\in(0,\frac12]`$ such that every finite set *A* has at most $`2^{\alpha|A|/4}`$ subsets with at most $`\tau|A|`$ elements, and $`\eta\in(0,\frac12]`$ with $`\eta^2\le2\tau(1-\varrho)`$. If $`\rho_A(x,0)\le\eta`$, then $`\mathrm{Re}\,\gamma(x)\le\varrho`$ holds for at most $`\tau|A|`$ elements γ of *A*, because $`\sum_{\gamma\in A}(1-\mathrm{Re}\,\gamma(x))=\frac12|A|\,\rho_A(x,0)^2`$. So for all finite nonempty $`A\subset\Lambda'`$
```math
|\{x\in G:\rho_A(x,0)\le\eta\}|\le2^{\alpha|A|/4}\cdot2^{-\alpha|A|/2}=2^{-\alpha|A|/4} .
```
This can be used in Section 6 in place of Corollary 5 (b), with the radius η in place of $`\frac12`$ in the proof of Lemma 6 and with other constants.

## 8. Sources

* [T] `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (same folder), written on 30 December 2026, with additions of 31 December 2026. The history of the problem, the sources for it, and the attribution of the arguments that are common to both proofs (Bourgain, Pisier, Rider, Drury and others) are given there in Sections 10 and 11.
* [B1] J. Bourgain, *Subspaces of $`\ell_N^\infty`$, arithmetical diameter and Sidon sets*, preprint IHES/M/85/11, February 1985 (published in Lecture Notes in Mathematics 1153 (1985), 96–127). We read the preprint as text in the index of a search engine, in which the formulas are partly garbled. Three steps of the proof of Lemma 2 have a counterpart in his proof of Proposition 16, an estimate of the arithmetical diameter for sets with (S): the separation argument (here Step 1); the convolution with a positive function of integral 1 (Lemma 11 there; here Step 2), whose Fourier transform has a small support there, while here it has few large values; and the replacement of a combination of characters by one with few characters (Lemma 12 there, by Maurey's method, which is explained in Proposition 11 there; here Step 3). Proposition 11 there also contains a comparison of volumes in its simplest form, by an entropy argument for the unit ball of a finite-dimensional space.
* [P] G. Pisier, *Arithmetic characterizations of Sidon sets*, Bull. Amer. Math. Soc. (N.S.) 8 (1983), 87–89, https://doi.org/10.1090/S0273-0979-1983-15092-9. Theorem P is the implication (v) ⇒ (i) of the Proposition on p. 88. It is stated there without proof; according to the announcement the proof is in his paper *Conditions d'entropie et caractérisations arithmétiques des ensembles de Sidon*, in: Topics in modern harmonic analysis, Proc. Semin., Torino and Milano 1982, Vol. II (1983), 911–944, Zbl 0539.43004. The review of this paper in zbMATH Open, by B. B. Wells, also says that condition (v) is equivalent to the Sidon property. We read the review, and the announcement as text in the index of a search engine; the two papers themselves were not available to us. Section 6 makes the present note independent of Theorem P, and by Remark 5 the argument of that section also proves Theorem P.
* Used as well known: the minimax theorem of Sion, the inequalities of Hoeffding, Jensen, Brunn–Minkowski and Sudakov, and Maurey's empirical method (Step 3 in the proof of Lemma 2); in Remark 3 also Rudin's inequality. Lemma 3 is a simple consequence of Sudakov's inequality; we do not claim that it is new. (Added after the audit: the third auditor remarks that it is close to the $`L^2`$-almost-periodicity of convolutions of E. Croot and O. Sisask, *A probabilistic technique for finding almost-periods of convolutions*, arXiv:1003.2978v2, Corollary 1.2 for sets in finite groups and Section 9.1 for functions; a proof of Lemma 3 for $`t\ge1`$ by their sampling argument is in Section 4.4 of `AUDIT-TILDE-PROBLEM-SHORT-PROOF-3.md`.)

*Origin.* The proof in Sections 3 to 5 was found on 31 December 2026 (UTC) by an AI agent (Grok Bot using Grok Build) that was checking an earlier text with a proof for vector spaces over $`𝔽_2`$. It knew this text and a draft of its continuation (vector spaces over $`𝔽_p`$, with a kernel in the comparison of volumes), but, according to its own statement, not the proof for general groups. These texts work in finite subgroups of Γ. From them it took the quantitative form of (T), the duality, the random choice, the convolution with a probability measure and the comparison of volumes. New in comparison with them are the densities in place of finite subgroups, the approximation outside a small set (Step 3 in the proof of Lemma 2), Lemma 3, and the passage from the level $`\frac\delta2`$ to the level $`\frac12`$ (Step 2 in the proof of Proposition 4). The same agent added Section 6 after it had read the proof for general groups, from which the levels, the small neighbourhoods, the chain of points and Rider's theorem are taken. Two other AI agents, who had no part in finding this proof, checked every step. They found no gap and asked for small corrections of the text, which were made. Remark 3 and the second paragraph of Remark 2 are due to one of them, Remark 5 to the other. The text is unrefereed, and no human has checked it.

No computer calculation is used in the proofs.
