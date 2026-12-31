*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It solves the "tilde problem" for Sidon sets in every discrete abelian group, in particular for sets of integers, and it proves that every finite set of n nonzero elements in a set with A(Λ) = B_0(Λ) contains a quasi-independent set with at least c n^(1/2) elements. For groups of bounded exponent the question of P034 is answered in `NOTE-BOUNDED-EXPONENT.md`. For all other groups, in particular for sets of integers, the question stays open. The supplement `NOTE-TILDE-PROBLEM-LIMIT-OF-METHOD.md` contains an example on the limit of the method. Four other AI agents, who had no part in writing the text, audited the note and the supplement in a hostile way, each of them a part: Sections 1, 2 and 3 of the note (`AUDIT-TILDE-PROBLEM-ALL-GROUPS-A.md`); Sections 4 and 5 of the note (`AUDIT-TILDE-PROBLEM-ALL-GROUPS-B.md`); Sections 6 to 9 of the note (`AUDIT-TILDE-PROBLEM-ALL-GROUPS-C.md`); Sections 1, 10 and 11 of the note, the supplement, the logic of the whole and the literature (`AUDIT-TILDE-PROBLEM-ALL-GROUPS-D.md`). The verdicts are VALID (reports A, B and C) and VALID WITH MINOR FIXES (report D): no error and no gap in a theorem or a proof. The findings concern wording, credits and references, and one sentence on the limit of the method (Section 10 and the supplement), in which a condition was missing; they are corrected here. The critical steps have second derivations in the reports, written with knowledge of this text: Lemma 1, Lemma 4 and Proposition 5 (report A), Lemma 7 (d) and the three steps in the proof of Proposition 8 (report B), Section 7 and, as a complete proof, Proposition 9, the theorem of Pisier (report C); Lemma 1 (by Baire's theorem), two steps in the proof of Proposition 8 and the last step in the proof of Theorem 1 (report D). There is no independent (blind) reconstruction of the theorems. The text is not refereed, and no human has checked it. sha256 of the audited version: 34b2d7b72077e7e326ee5829f990dfc2e5ef1905df2dff6d57c0a61ab25c9a39.*

*Added on 31 December 2026: the paper [`papers/p034-tilde-problem-discrete-abelian-groups.pdf`](../../../../papers/p034-tilde-problem-discrete-abelian-groups.pdf) contains the results of this note and of its supplement with complete proofs, in part in another form. It also completes a credit: not only the duality and the choice of few characters, but also the convolution with a positive function of integral 1 whose transform has a small support is a step in the proof of Proposition 16 of Bourgain's preprint [B1] (Lemma 11 there); the kernel used here and the comparison of volumes are different. Two of the four agents that had audited the note audited the paper, too (`AUDIT-PAPER-TILDE-PROBLEM-1.md`, `AUDIT-PAPER-TILDE-PROBLEM-2.md`). The paper is not refereed, and no human has checked it.*

*Added on 31 December 2026: a second, shorter proof of Theorem 1, which is not independent of the one given here, is in `NOTE-TILDE-PROBLEM-SHORT-PROOF.md`; two credits in Section 11 were completed, to J. Bourgain (1985) for three steps in the proofs of Theorems 1 and 2 (one of them, the convolution, is named already in the paragraph before this one), and to L. Rodríguez-Piazza (1987) for a theorem that implies Proposition 5; no statement and no proof was changed.*

# Sets with $`A(\Lambda)=\tilde A(\Lambda)`$ are Sidon sets: a solution of the tilde problem for discrete abelian groups

**Summary.** Let *G* be a compact abelian group with discrete dual group Γ, and let $`\Lambda\subset\Gamma`$. Suppose that for every measure μ on *G* whose Fourier transform tends to 0 on Λ there is an integrable function *f* with $`\hat f=\hat\mu`$ on Λ. We show that then Λ is a Sidon set. For $`\Gamma=ℤ`$ this is a positive answer to the "tilde problem" as it is stated in the book of Graham and McGehee. For the weaker property $`A(\Lambda)=B_0(\Lambda)`$ of Pigno and Saeki we show that every finite subset *A* of $`\Lambda\setminus\{0\}`$ contains a quasi-independent set with at least $`c\,|A|^{1/2}`$ elements, where $`c>0`$ depends only on Λ. The problem of Pigno and Saeki, whether this property implies that Λ is a Sidon set, is not settled here; for this one would need a quasi-independent subset with at least $`c\,|A|`$ elements. The proofs compare the volume of the unit ball of a space of trigonometric polynomials with the volumes of convex sets which cover a linear image of it.

A special case, with a simpler proof (vector spaces over a prime field), is in the second note on this problem in this collection, `NOTE-TILDE-PROBLEM.md`. The present note is independent of it.

## 1. Definitions and results

*G* is a compact abelian group (Hausdorff, not necessarily metrizable) with normalised Haar measure $`dx`$, also written $`|\cdot|`$, and Γ is its discrete dual, written additively. For $`\gamma\in\Gamma`$ and $`x\in G`$ the value is $`\gamma(x)\in𝕋=\{|z|=1\}`$; so $`(\gamma+\gamma')(x)=\gamma(x)\gamma'(x)`$, $`(-\gamma)(x)=\overline{\gamma(x)}`$, and $`0\in\Gamma`$ is the trivial character. $`M(G)`$ is the space of complex regular Borel measures, and $`\hat\nu(\gamma)=\int\overline\gamma\,d\nu`$. For $`F\subset\Gamma`$, $`C_F`$ is the space of trigonometric polynomials $`p=\sum_{\gamma\in F}\hat p(\gamma)\gamma`$ (finite sums) with the supremum norm on *G*. For $`p\in C_\Gamma`$ and $`\nu\in M(G)`$ we have $`\int p\,d\nu=\sum_\gamma\hat p(\gamma)\hat\nu(-\gamma)`$. Logarithms are natural, and $`\mathrm i`$ is the imaginary unit. The number of elements of a finite set is also written $`|\cdot|`$. $`c_0(\Lambda)`$ is the space of all functions φ on Λ such that $`\{|\varphi|\ge\varepsilon\}`$ is finite for every $`\varepsilon>0`$.

We shall use the following well-known kernels. *For every finite set $`E\subset\Gamma`$ and every $`\varepsilon>0`$ there is a trigonometric polynomial $`k\ge0`$ with $`\int k\,dx=1`$, $`0\le\hat k\le1`$ and $`\hat k\ge1-\varepsilon`$ on $`E`$.* Indeed, the group generated by *E* is a finitely generated abelian group; so it contains a finite nonempty set *H* with $`|H\cap(H+\gamma)|\ge(1-\varepsilon)|H|`$ for all $`\gamma\in E`$. The polynomial $`k=|H|^{-1}|\sum_{\chi\in H}\chi|^2`$ has the coefficients $`\hat k(\gamma)=|H\cap(H+\gamma)|/|H|`$.

For $`\Lambda\subset\Gamma`$ let
```math
A(\Lambda)=\{\hat f|_\Lambda:f\in L^1(G)\},\qquad B_0(\Lambda)=\{\hat\mu|_\Lambda:\mu\in M(G),\ \hat\mu\in c_0(\Gamma)\},\qquad\tilde A(\Lambda)=\{\hat\mu|_\Lambda:\mu\in M(G)\}\cap c_0(\Lambda).
```
By the Riemann–Lebesgue lemma $`A(\Lambda)\subset B_0(\Lambda)\subset\tilde A(\Lambda)\subset c_0(\Lambda)`$. We consider two properties of Λ:

**(S)** $`A(\Lambda)=B_0(\Lambda)`$;  **(T)** $`A(\Lambda)=\tilde A(\Lambda)`$.

(T) implies (S).

*Remark on the definition of $`\tilde A(\Lambda)`$.* In the literature $`\tilde A(\Lambda)`$ is also defined in the following two ways; (i) is the definition in the book [GM], Chapter 12, and (ii) is used by Katznelson and McGehee [KM2] for compact sets. Both give the same space.

(i) $`\tilde A(\Lambda)`$ is the set of all $`\varphi\in c_0(\Lambda)`$ for which there is a constant *C* with $`|\sum_\gamma a_\gamma\varphi(\gamma)|\le C\|\sum_\gamma a_\gamma\gamma\|_\infty`$ for all finite sums over Λ. If $`\varphi=\hat\mu|_\Lambda`$, then $`|\sum a_\gamma\varphi(\gamma)|=|\int\sum a_\gamma\overline\gamma\,d\mu|\le\|\mu\|\,\|\sum a_\gamma\gamma\|_\infty`$. Conversely, by the theorems of Hahn–Banach and Riesz the inequality gives $`\nu\in M(G)`$ with $`\int\gamma\,d\nu=\varphi(\gamma)`$ for $`\gamma\in\Lambda`$, and $`\mu(E)=\nu(-E)`$ satisfies $`\hat\mu|_\Lambda=\varphi`$.

(ii) $`\tilde A(\Lambda)`$ is the set of all uniform limits on Λ of sequences that are bounded in the quotient norm $`\|\varphi\|_{A(\Lambda)}=\inf\{\|f\|_1:\hat f|_\Lambda=\varphi\}`$. Let $`\varphi=\hat\mu|_\Lambda\in c_0(\Lambda)`$. The set $`\{\varphi\ne0\}`$ is countable; so there is a sequence of trigonometric polynomials $`k_n\ge0`$, $`\int k_n=1`$, with $`\hat k_n\to1`$ at every point of this set. Put $`\varphi_n=(\mu*k_n)^\wedge|_\Lambda`$. Then $`\|\varphi_n\|_{A(\Lambda)}\le\|\mu\|`$, $`|\varphi_n|\le|\varphi|`$ and $`\varphi_n\to\varphi`$ pointwise. For $`\varepsilon>0`$ the set $`\{|\varphi|\ge\varepsilon\}`$ is finite, and off this set $`|\varphi_n-\varphi|\le2\varepsilon`$; so the convergence is uniform. Conversely, let $`\varphi_n\to\varphi`$ uniformly on Λ with $`\|\varphi_n\|_{A(\Lambda)}<M`$, and choose $`f_n\in L^1(G)`$ with $`\hat f_n|_\Lambda=\varphi_n`$ and $`\|f_n\|_1<M`$. A weak* cluster point μ of the measures $`f_n\,dx`$ satisfies $`\hat\mu|_\Lambda=\varphi`$, and $`\varphi\in c_0(\Lambda)`$ because $`\hat f_n|_\Lambda\in c_0(\Lambda)`$.

Λ is a **Sidon set** if there is *C* with $`\sum|a_\gamma|\le C\|\sum a_\gamma\gamma\|_\infty`$ for all finite sums over Λ; the smallest *C* is the Sidon constant. It is well known that Λ is a Sidon set if and only if $`A(\Lambda)=c_0(\Lambda)`$: the adjoint of $`L^1(G)\to c_0(\Lambda)`$, $`f\mapsto\hat f|_\Lambda`$, is $`\ell^1(\Lambda)\to L^\infty(G)`$, $`a\mapsto\sum a_\gamma\overline\gamma`$; the first map is onto if and only if the second one is bounded below. So every Sidon set has (T) and (S).

A finite set $`B\subset\Gamma`$ is **quasi-independent** if $`\sum_{b\in B}n_bb=0`$ with $`n_b\in\{-1,0,1\}`$ holds only for $`n=0`$. For a finite set $`A\subset\Gamma`$ let $`q(A)`$ be the largest number of elements of a quasi-independent subset of *A*. If $`A\not\subset\{0\}`$, then $`q(A)\ge1`$.

**Theorem 1.** Let Γ be an arbitrary discrete abelian group, and let $`\Lambda\subset\Gamma`$ have (T). Then Λ is a Sidon set.

So the sets with (T) are exactly the Sidon sets.

**Theorem 2.** Let Γ be an arbitrary discrete abelian group, and let $`\Lambda\subset\Gamma`$ have (S). There is a constant $`C=C(\Lambda)`$ such that
```math
|A|\le C\,q(A)^2\qquad\text{for all finite }A\subset\Lambda\setminus\{0\}.
```

By a theorem of Pisier Λ is a Sidon set if and only if there is a constant *C* with $`|A|\le C\,q(A)`$ for all finite $`A\subset\Lambda\setminus\{0\}`$. The implication "if" is Proposition 9 (the element 0 can be added by the argument in Step 3 of Section 7); only this one is used in the proof of Theorem 1. The implication "only if" follows from the proof of Lemma 4: let Λ have the Sidon constant $`C'\ge1`$ and let $`A\subset\Lambda\setminus\{0\}`$ be finite and nonempty. For every $`\varepsilon\in\{-1,1\}^A`$ there is, by the Hahn–Banach theorem, a measure $`\mu_\varepsilon`$ on *G* with $`\|\mu_\varepsilon\|\le C'`$ and $`\int\gamma\,d\mu_\varepsilon=\varepsilon_\gamma`$ for $`\gamma\in A`$; so parts (b), (c), (d) of that proof, with $`\vartheta=1`$ and $`w'=1/C'`$, give $`q(A)\ge c_1C'^{-2}|A|`$, where $`c_1`$ is the constant of Lemma 4 (in part (d) it is used that the characters are different from 0, and this is true here because $`0\notin A`$). Thus the exponent in Theorem 2 is 2, and for a proof that (S) implies the Sidon property the exponent 1 would be needed.

For a finite nonempty set $`A\subset\Gamma`$ let $`d(A)`$ be its arithmetical diameter in the sense of Bourgain, that is, the smallest *N* for which there is a linear map $`\Theta:C_A\to\ell_N^\infty`$ with $`\|p\|_\infty\le\|\Theta p\|\le2\|p\|_\infty`$ for all $`p\in C_A`$.

**Corollary 3.** Let $`\Lambda\subset\Gamma`$ have (S). There are constants $`c>0`$ and *C* which depend only on Λ such that the following holds.

(a) $`|\Lambda\cap W|\le C(1+\log|W|)^2`$ for every finite subgroup $`W\subset\Gamma`$.

(b) $`|\Lambda\cap P|\le C(1+\log L)^2`$ for every arithmetic progression $`P=\{a+jd:1\le j\le L\}`$, $`a,d\in\Gamma`$, $`L\ge1`$.

(c) $`\log d(A)\ge c\,|A|^{1/2}`$ for every finite $`A\subset\Lambda`$ with $`|A|\ge C`$.

For Sidon sets the exponent 2 in (a), (b) can be replaced by 1, and $`|A|^{1/2}`$ in (c) by $`|A|`$; this follows in the same way from $`|A|\le C\,q(A)`$. For sets with (S) Bourgain proved $`\log d(A)\ge\exp(c(\log|A|)^{1/2})`$ for large $`|A|`$; see Section 11.

*Plan.* Section 2 has quantitative forms of (S) and (T). Section 3 shows that *G* contains at most $`\exp(H(\eta)\,q(A))`$ points whose mutual distances in the pseudometric $`\rho_A(x,y)=(|A|^{-1}\sum_{\gamma\in A}|\gamma(x)-\gamma(y)|^2)^{1/2}`$ are at least η; here $`H(\eta)`$ depends only on η. Section 4 uses it to construct a kernel with large coefficients on most of *A* and with a small spectrum. Section 5 is the volume argument. The theorems are proved in Sections 6 and 7. Sections 8 and 9 contain proofs of the theorems of Pisier and Rider which are used at the end.

## 2. Quantitative forms of (S) and (T)

**Lemma 1.** Let Λ have (S) and put $`R=\Gamma`$, or let Λ have (T) and put $`R=-\Lambda\cup\{0\}`$. For every $`c>0`$ there are $`\delta\in(0,1)`$ and finite sets $`\Phi\subset\Lambda`$ and $`\Psi\subset\Gamma`$, $`\Psi\ne\emptyset`$, such that
```math
\Bigl|\int p\,d\nu\Bigr|\le c\|p\|_\infty
```
for every $`p\in C_F`$, $`F\subset\Lambda\setminus\Phi`$ finite, and every probability measure ν on *G* with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\in(R+\Psi)\setminus\{0\}`$.

In the case of (S) the condition on ν is $`|\hat\nu|\le\delta`$ on $`\Gamma\setminus\{0\}`$. For (S) a similar statement is Lemma 6 of Bourgain's preprint [B1], without proof there: in it Λ is divided into finitely many sets, and the inequality holds for each of them. Here it holds for one set $`\Lambda\setminus\Phi`$ with finite Φ. In this form the lemma for (S) is Lemma 1 of the first note [N]. The case of (T) is similar.

*Proof.* Suppose that the assertion fails for some *c*. Then $`c<1`$ (since $`|\int p\,d\nu|\le\|p\|_\infty`$), and for all $`\delta\in(0,1)`$ and all finite $`\Phi\subset\Lambda`$ and $`\emptyset\ne\Psi\subset\Gamma`$ there are a finite $`F\subset\Lambda\setminus\Phi`$, $`p\in C_F`$ with $`\|p\|_\infty\le1`$ and a probability measure ν with $`|\hat\nu|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$ and $`|\int p\,d\nu|>c`$. Let $`k\ge0`$ be one of the kernels of Section 1, with $`\hat k`$ so close to 1 on the finite set $`-F`$ that $`|\int p\,d(\nu*k)|>c`$. Since $`|\hat k|\le1`$, the coefficients of $`\nu*k`$ satisfy the same inequalities as those of ν. After multiplying *p* by a unimodular constant we have found: a trigonometric polynomial $`g\ge0`$ with $`\int g=1`$, $`|\hat g|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$ and $`\int pg\,dx>c`$.

We construct inductively trigonometric polynomials $`G_J\ge0`$ $`(J\ge0)`$, $`G_0=1`$, pairwise disjoint finite sets $`F_J\subset\Lambda`$ and $`p_J\in C_{F_J}`$ with $`\|p_J\|_\infty\le1`$ $`(J\ge1)`$. For a trigonometric polynomial *h* let $`\mathrm{spec}\,h=\{\chi:\hat h(\chi)\ne0\}`$. Let $`G_0,\dots,G_J`$ and $`F_i,p_i`$ $`(1\le i\le J)`$ be given, with $`\int G_J\ge\frac78`$. Put
```math
\delta_{J+1}=\frac{c\,2^{-J-4}}{\|\hat G_J\|_{\ell^1}\,m_J},\quad m_J=\max\bigl(\{1\}\cup\{1+\|\hat p_i\|_{\ell^1}:i\le J\}\bigr),\quad\Phi_{J+1}=F_1\cup\dots\cup F_J,\quad\Psi_{J+1}=-\,\mathrm{spec}\,G_J .
```
As $`\|\hat G_J\|_{\ell^1}\ge\hat G_J(0)\ge\frac78`$, we have $`\delta_{J+1}\in(0,1)`$ and $`\Psi_{J+1}\ne\emptyset`$. Choose $`F_{J+1},p,g`$ as above for $`\delta_{J+1},\Phi_{J+1},\Psi_{J+1}`$. For $`t\in G`$ let $`p_t(x)=p(x-t)`$ and $`g_t(x)=g(x-t)`$. Then
```math
\int_G\Bigl(\int G_Jp_tg_t\,dx\Bigr)dt=\int G_J\cdot\int pg\,dx>c\int G_J ,
```
so there is *t* with $`\mathrm{Re}\int G_Jp_tg_t\,dx\ge c\int G_J`$. Put $`G_{J+1}=G_Jg_t`$ and $`p_{J+1}=p_t\in C_{F_{J+1}}`$. For $`\chi\in R`$ we have, because of $`\hat g_t(0)=1`$,
```math
\hat G_{J+1}(\chi)-\hat G_J(\chi)=\sum_{\psi\in\mathrm{spec}\,G_J,\ \psi\ne\chi}\hat G_J(\psi)\,\hat g_t(\chi-\psi),
```
and all $`\chi-\psi`$ in this sum belong to $`(R+\Psi_{J+1})\setminus\{0\}`$. Since $`|\hat g_t|=|\hat g|`$,
```math
|\hat G_{J+1}(\chi)-\hat G_J(\chi)|\le\delta_{J+1}\|\hat G_J\|_{\ell^1}=c\,2^{-J-4}/m_J\qquad(\chi\in R).\qquad(2.1)
```
As $`0\in R`$, this gives $`|\hat G_{J+1}(0)-1|\le\sum_{i\ge0}c2^{-i-4}=c/8`$, so $`\int G_{J+1}\in[\frac78,\frac98]`$ and the construction can be continued.

By (2.1) $`\hat G_J`$ converges uniformly on *R*. Since the $`\hat G_J`$ have finite supports, the limit is in $`c_0(R)`$. Let $`\mu\ge0`$ be a weak* cluster point of the measures $`G_J\,dx`$. Then $`\hat\mu=\lim\hat G_J`$ on *R*; so $`\hat\mu|_R\in c_0(R)`$. For $`j\ge1`$ we have $`\mathrm{Re}\int p_jG_j\,dx\ge c\int G_{j-1}\ge\frac c2`$. For $`J\ge j`$, since $`-F_j\subset-\Lambda\subset R`$ and $`\|\hat p_j\|_{\ell^1}\le m_J`$, (2.1) gives
```math
\Bigl|\int p_jG_{J+1}\,dx-\int p_jG_J\,dx\Bigr|=\Bigl|\sum_{\gamma\in F_j}\hat p_j(\gamma)\bigl(\hat G_{J+1}(-\gamma)-\hat G_J(-\gamma)\bigr)\Bigr|\le c\,2^{-J-4} .
```
Therefore $`|\int p_j\,d\mu|\ge\frac c2-\frac c8>\frac c4`$ for all $`j\ge1`$.

The measure $`\tilde\mu(E)=\mu(-E)`$ satisfies $`\hat{\tilde\mu}(\gamma)=\hat\mu(-\gamma)=\int\gamma\,d\mu`$. If Λ has (S) and $`R=\Gamma`$, then $`\hat{\tilde\mu}\in c_0(\Gamma)`$. If Λ has (T) and $`R=-\Lambda\cup\{0\}`$, then $`\hat{\tilde\mu}|_\Lambda\in c_0(\Lambda)`$. In both cases there is $`f\in L^1(G)`$ with $`\hat f(\gamma)=\int\gamma\,d\mu`$ for all $`\gamma\in\Lambda`$. As $`p_j\in C_\Lambda`$, $`\int p_j\,d\mu=\sum_\gamma\hat p_j(\gamma)\hat f(\gamma)=\int f(x)p_j(-x)\,dx`$. Let *h* be a trigonometric polynomial with $`\|f-h\|_1<c/8`$. The sets $`F_j`$ are pairwise disjoint; so for large *j* the finite set $`\mathrm{spec}\,h`$ does not meet $`F_j`$, $`\int h(x)p_j(-x)\,dx=\sum_\gamma\hat p_j(\gamma)\hat h(\gamma)=0`$ and $`|\int p_j\,d\mu|\le\|f-h\|_1<c/8`$. This is a contradiction. □

## 3. Quasi-independent families and entropy

### 3.1 Notation

Some letters have more than one meaning in this note. $`B_0`$ is the constant of Khinchine's inequality in Lemma 4 and stands for the space $`B_0(\Lambda)`$ elsewhere; *T* is a family of characters in Section 3 and an operator in Section 5, *S* is a set of characters from Section 5 on, and (S) and (T) are the properties defined in Section 1; *k* is a kernel in Sections 1 and 2 and an integer later; *M* has different meanings in Sections 3.2, 5 and 7.

Let $`T=(\chi_i)_{i\in I}`$ be a finite family in Γ (repetitions are allowed). For $`n\in\{-1,0,1\}^I`$ let $`|n|=\sum_i|n_i|`$. A *relation* of *T* is an $`n\in\{-1,0,1\}^I`$ with $`\sum_in_i\chi_i=0`$. *T* is **quasi-independent** if $`n=0`$ is its only relation. The members of a quasi-independent family are different from each other and from 0. For a finite family *T* let
```math
q(T)=\max\{|J|:J\subset I,\ (\chi_i)_{i\in J}\text{ is quasi-independent}\}.
```
This number depends only on the set $`\{\chi_i\}`$: it is the number *q* of this finite set in the sense of Section 1, and it does not become smaller if the set is enlarged. If $`\chi\ne0`$, the family with the only member χ is quasi-independent; so $`q(T)\ge1`$ unless all $`\chi_i`$ are 0.

Γ may have torsion. An element $`\chi\ne0`$ with $`2\chi=0`$ may belong to a quasi-independent family; only the coefficients $`-1,0,1`$ are admitted, and for such χ the coefficients 1 and $`-1`$ have the same effect, but they are counted as different when relations are counted. A family which contains one character twice, or χ and $`-\chi`$ as two different members, is not quasi-independent.

For a nonempty finite family *T* let
```math
\rho_T(x,y)=\Bigl(\frac1{|I|}\sum_{i\in I}|\chi_i(x)-\chi_i(y)|^2\Bigr)^{1/2}\qquad(x,y\in G).
```
This is a continuous pseudometric on *G* which is invariant under translations. The aim of this section is the following estimate. It can be deduced from the entropy theorem of Mendelson and Vershynin (Theorem 1 in [MV]) and from Lemma 4 below, which goes back to arguments of Pisier and Bourgain. We give a complete proof; Lemmas 2 and 3 and the sampling in 3.5 follow [MV].

**Proposition 5.** For every $`\eta\in(0,1]`$ there is a constant $`H(\eta)`$ with the following property. Let *T* be a finite nonempty family of characters of a compact abelian group *G*, and let $`X\subset G`$ be such that $`\rho_T(x,y)\ge\eta`$ for all $`x\ne y`$ in *X*. Then $`|X|\le\exp(H(\eta)\,q(T))`$.

A shorter proof with random thresholds, which uses only Lemma 4 and the lemma of Sauer and Shelah, is in Section 7.3 of the report `AUDIT-TILDE-PROBLEM-ALL-GROUPS-A.md`.

**Corollary 6.** Let $`\eta\in(0,1]`$ and let *T* be a finite nonempty family of characters of *G*. The open set $`U=\{x\in G:\rho_T(x,0)<\eta\}`$ has Haar measure $`|U|\ge\exp(-H(\eta)\,q(T))`$.

*Proof of the corollary.* By the proposition the number of elements of such sets *X* is bounded. Let *X* be a maximal one. Then $`G=\bigcup_{x\in X}(x+U)`$, so $`1\le|X||U|`$. □ (Added on 31 December 2026: another proof of Corollary 6, with C log(2/η) in place of H(η), C an absolute constant, is in `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, Proposition 3 and Remark 3.)

### 3.2 A splitting lemma

**Lemma 2.** Let *Y* be a bounded real random variable with variance $`\sigma^2`$ and let $`0<w<\sigma/\sqrt{24}`$. There are $`a\inℝ`$ and $`\beta\in(0,\frac12]`$ such that
```math
ℙ(Y\le a-w)\ge1-\beta\ \text{ and }\ ℙ(Y\ge a+w)\ge\beta/2,\qquad\text{or}\qquad ℙ(Y\ge a+w)\ge1-\beta\ \text{ and }\ ℙ(Y\le a-w)\ge\beta/2 .
```

*Proof.* Suppose that there are no such $`a,\beta`$. Let *M* be a median of *Y*, $`t_j=M+2wj`$ and $`\beta_j=ℙ(Y>t_j)`$ for $`j\ge0`$. Then $`\beta_0\le\frac12`$. If $`\beta_j>0`$, we use $`a=t_j+w`$ and $`\beta=\beta_j`$. As $`ℙ(Y\le a-w)=1-\beta_j`$, the first alternative must fail in its second part, so $`ℙ(Y\ge t_{j+1})<\beta_j/2`$. Hence $`\beta_{j+1}\le\beta_j/2`$ for all $`j\geq 0`$, and $`\beta_j\le2^{-j-1}`$. It follows that
```math
𝔼(Y-M)_+^2\le\sum_{j\ge0}\bigl(2w(j+1)\bigr)^2(\beta_j-\beta_{j+1})=4w^2\sum_{j\ge0}(2j+1)\beta_j\le4w^2\sum_{j\ge0}(2j+1)2^{-j-1}=12w^2
```
(only finitely many $`\beta_j`$ are different from 0). The second alternative for *Y* is the first one for $`-Y`$ and $`-a`$; so in the same way $`𝔼(Y-M)_-^2\le12w^2`$. Therefore $`\sigma^2\le𝔼(Y-M)^2\le24w^2`$, a contradiction. □

### 3.3 Shattered sets

Let $`ℱ`$ be a finite nonempty set of functions $`f:\{1,\dots,n\}\to[-1,1]`$ and $`w\in(0,1]`$. We consider pairs $`(I,h)`$ with $`I\subset\{1,\dots,n\}`$ and $`h:I\to wℤ\cap[-1,1]`$. The pair $`(I,h)`$ is *shattered* by $`ℱ`$ if for every $`\varepsilon\in\{-1,1\}^I`$ there is $`f\inℱ`$ with $`\varepsilon_i(f(i)-h(i))\ge w/2`$ for all $`i\in I`$. The pair with $`I=\emptyset`$ is always shattered.

**Lemma 3.** Let $`\eta\in(0,1]`$ and suppose that $`\frac1n\sum_i|f(i)-f'(i)|^2\ge\eta^2/2`$ for all $`f\ne f'`$ in $`ℱ`$. Let $`w=\eta/16`$. Then at least $`|ℱ|^{1/2}`$ pairs $`(I,h)`$ are shattered by $`ℱ`$.

*Proof.* Let $`s(ℱ)`$ be the number of shattered pairs. We use induction on $`|ℱ|`$; note that the hypothesis is inherited by nonempty subsets of $`ℱ`$. The case $`|ℱ|=1`$ is clear. Let $`|ℱ|\ge2`$ and let $`f,f'`$ be independent and uniformly distributed on $`ℱ`$. Then
```math
\frac1n\sum_{i=1}^n2\,\mathrm{Var}f(i)=𝔼\,\frac1n\sum_{i=1}^n|f(i)-f'(i)|^2\ge\Bigl(1-\frac1{|ℱ|}\Bigr)\frac{\eta^2}2\ge\frac{\eta^2}4 .
```
So there is an index *i* with $`\mathrm{Var}f(i)\ge\eta^2/8>24w^2`$. Apply Lemma 2 to $`Y=f(i)`$; let $`a,\beta`$ be the numbers obtained. Since $`ℙ(Y\le a-w)>0`$ and $`ℙ(Y\ge a+w)>0`$, we have $`a\in[-1+w,1-w]`$, and there is $`b\in wℤ\cap[-1,1]`$ with $`|a-b|\le w/2`$. Let
```math
ℱ_-=\{f\inℱ:f(i)\le b-w/2\}\supset\{f:f(i)\le a-w\},\qquadℱ_+=\{f\inℱ:f(i)\ge b+w/2\}\supset\{f:f(i)\ge a+w\}.
```
One of these disjoint sets has at least $`(1-\beta)|ℱ|`$ elements and the other one at least $`\frac\beta2|ℱ|`$. Both are nonempty, so both are proper subsets of $`ℱ`$. By the induction hypothesis
```math
s(ℱ_-)+s(ℱ_+)\ge\bigl(\sqrt{1-\beta}+\sqrt{\beta/2}\bigr)|ℱ|^{1/2}\ge|ℱ|^{1/2},
```
because the function in the bracket is concave on $`[0,\frac12]`$ and has the values 1 at 0 and $`\frac{1+\sqrt2}2`$ at $`\frac12`$.

It remains to show $`s(ℱ)\ge s(ℱ_-)+s(ℱ_+)`$. Pairs shattered by $`ℱ_-`$ or by $`ℱ_+`$ are shattered by $`ℱ`$. Let $`(I,h)`$ be shattered by both. Then $`i\notin I`$: otherwise there would be $`f\inℱ_-`$ with $`h(i)+\frac w2\le f(i)\le b-\frac w2`$ and $`f\inℱ_+`$ with $`b+\frac w2\le f(i)\le h(i)-\frac w2`$, so $`h(i)\le b-w`$ and $`h(i)\ge b+w`$. The pair $`(I\cup\{i\},h')`$, where $`h'=h`$ on *I* and $`h'(i)=b`$, is shattered by $`ℱ`$, but neither by $`ℱ_-`$ nor by $`ℱ_+`$, since $`f(i)<b+\frac w2`$ for $`f\inℱ_-`$ and $`f(i)>b-\frac w2`$ for $`f\inℱ_+`$. Different pairs $`(I,h)`$ give different pairs $`(I\cup\{i\},h')`$. So for every pair which is counted twice in $`s(ℱ_-)+s(ℱ_+)`$ there is one additional pair shattered by $`ℱ`$. □

### 3.4 Shattered families contain large quasi-independent families

**Lemma 4.** There is an absolute constant $`c_1>0`$ with the following property. Let $`(\chi_i)_{i\in J}`$ be a finite nonempty family in Γ, $`u\in\{1,-\mathrm i\}`$, $`h_i\inℝ`$ and $`w'\in(0,1]`$, and suppose that for every $`\varepsilon\in\{-1,1\}^J`$ there is $`x\in G`$ with
```math
\varepsilon_i\bigl(\mathrm{Re}(u\chi_i(x))-h_i\bigr)\ge w'\qquad\text{for all }i\in J .
```
Then the family has a quasi-independent subfamily with at least $`c_1w'^2|J|`$ members.

*Proof.* Let $`r_i=\mathrm{Re}(u\chi_i)`$; this is $`\mathrm{Re}\,\chi_i`$, an even function on *G*, if $`u=1`$, and $`\mathrm{Im}\,\chi_i`$, an odd function, if $`u=-\mathrm i`$.

*(a) Measures.* Let $`a\inℝ^J`$, let $`\varepsilon_i\in\{-1,1\}`$ with $`\varepsilon_ia_i=|a_i|`$, and let $`x,x'`$ be the points that belong to ε and to $`-\varepsilon`$. Then $`\sum_ia_ir_i(x)-\sum_ia_ir_i(x')=\sum_i|a_i|\bigl(\varepsilon_i(r_i(x)-h_i)-\varepsilon_i(r_i(x')-h_i)\bigr)\ge2w'\sum_i|a_i|`$. So
```math
\Bigl\|\sum_ia_ir_i\Bigr\|_\infty\ge w'\sum_i|a_i|\qquad(a\inℝ^J).
```
By the Hahn–Banach theorem in the space of real continuous functions on *G*, for every $`\varepsilon\in\{-1,1\}^J`$ there is a real measure μ on *G* with $`\|\mu\|\le1/w'`$ and $`\int r_i\,d\mu=\varepsilon_i`$ for $`i\in J`$. Let $`\mu^\vee(E)=\mu(-E)`$ and $`\mu_\varepsilon=\frac12(\mu+\mu^\vee)`$ if $`u=1`$, $`\mu_\varepsilon=\frac12(\mu-\mu^\vee)`$ if $`u=-\mathrm i`$. Then $`\|\mu_\varepsilon\|\le1/w'`$ and still $`\int r_i\,d\mu_\varepsilon=\varepsilon_i`$, while the integral of $`\mathrm{Im}\,\chi_i`$ (if $`u=1`$), respectively of $`\mathrm{Re}\,\chi_i`$ (if $`u=-\mathrm i`$), with respect to $`\mu_\varepsilon`$ is 0. So, with $`\vartheta=1`$ if $`u=1`$ and $`\vartheta=\mathrm i`$ if $`u=-\mathrm i`$,
```math
\int\chi_i\,d\mu_\varepsilon=\vartheta\,\varepsilon_i\qquad(i\in J).
```

*(b) Moments.* Let $`a\inℂ^J`$ and $`p\ge1`$. For every ε we have $`\vartheta\sum_ia_i\chi_i(x)=\int\sum_i\varepsilon_ia_i\chi_i(x+y)\,d\mu_\varepsilon(y)`$, so $`\|\sum_ia_i\chi_i\|_{L^p(G)}\le\frac1{w'}\|\sum_i\varepsilon_ia_i\chi_i\|_{L^p(G)}`$. Taking the mean value of the *p*-th powers over ε and using Khinchine's inequality at every point *x* (for complex coefficients apply it to the real and to the imaginary parts) we get
```math
\Bigl\|\sum_{i\in J}a_i\chi_i\Bigr\|_{L^p(G)}\le\frac{B_0}{w'}\sqrt p\,\Bigl(\sum_{i\in J}|a_i|^2\Bigr)^{1/2}\qquad(p\ge1)
```
with an absolute constant $`B_0\ge1`$.

*(c) Number of relations.* Let $`v=|J|`$ and let $`R_\ell`$ be the number of relations *n* of the family with $`|n|=\ell`$, $`\ell\ge1`$. Let $`Q=\sum_{i\in J}(\chi_i+\overline{\chi_i})`$. Expanding $`Q^\ell`$ we get a sum of characters $`s_1\chi_{i_1}+\dots+s_\ell\chi_{i_\ell}`$, $`s_j\in\{-1,1\}`$, $`i_j\in J`$; its integral is the number of those which are 0. Each relation *n* with $`|n|=\ell`$ occurs $`\ell!`$ times (with $`i_1,\dots,i_\ell`$ different from each other). By (b)
```math
\ell!\,R_\ell\le\int Q^\ell dx\le\|Q\|_{L^\ell}^\ell\le\Bigl(\frac{2B_0}{w'}\sqrt{\ell v}\Bigr)^\ell,\qquad\text{so}\qquad R_\ell\le\Bigl(B_1\sqrt{v/\ell}\Bigr)^\ell,\quad B_1=\frac{2eB_0}{w'} .
```

*(d) A random subfamily.* Let $`\tau=1/(64B_1^2)`$. If $`\tau v<8`$, we use only that some $`\chi_i`$ is different from 0 (since $`r_i`$ is not constant); so there is a quasi-independent subfamily with one member, and $`1>\tau v/8`$. Let $`\tau v\ge8`$. Let $`J_1`$ be a random subset of *J* which contains each *i* with probability τ, independently. The expected number of relations *n* with $`|n|=\ell`$ and support in $`J_1`$ is $`\tau^\ell R_\ell\le(\tau B_1\sqrt{v/\ell})^\ell`$, and this is at most $`4^{-\ell}`$ if $`\ell\ge16\tau^2B_1^2v=\tau v/4`$. So with probability at least $`1-\sum_{\ell\ge1}4^{-\ell}=\frac23`$ there is no relation with support in $`J_1`$ and with $`|n|\ge\tau v/4`$. By Chebyshev's inequality $`ℙ(|J_1|<\tau v/2)\le4/(\tau v)\le\frac12`$. As $`\frac23+\frac12>1`$, we can fix $`J_1`$ with $`|J_1|\ge\tau v/2`$ and without relations with $`|n|\ge\tau v/4`$. Let *n* be a relation with support in $`J_1`$ for which $`|n|`$ is maximal, and let $`J_2`$ be $`J_1`$ without the support of *n*. If $`n'`$ is a relation with support in $`J_2`$, then $`n+n'`$ is a relation with support in $`J_1`$ and $`|n+n'|=|n|+|n'|`$; so $`n'=0`$. Hence $`(\chi_i)_{i\in J_2}`$ is quasi-independent, and $`|J_2|\ge\tau v/2-\tau v/4=\tau v/4`$.

In all cases there is a quasi-independent subfamily with at least $`\tau v/8=\frac{w'^2v}{2048\,e^2B_0^2}`$ members. □

### 3.5 Proof of Proposition 5

*First step: an estimate that depends on $`|T|`$.* Let $`T=(\chi_1,\dots,\chi_k)`$, and let $`X\subset G`$ be finite with $`\rho_T(x,y)\ge\eta`$ for $`x\ne y`$ in *X*, $`N=|X|\ge2`$. For $`x\in X`$ let $`f_x`$ be the function on $`\{1,\dots,2k\}`$ with $`f_x(i)=\mathrm{Re}\,\chi_i(x)`$ and $`f_x(k+i)=\mathrm{Im}\,\chi_i(x)`$ for $`1\le i\le k`$. Then $`\frac1{2k}\sum_i|f_x(i)-f_y(i)|^2=\frac12\rho_T(x,y)^2\ge\eta^2/2`$ for $`x\ne y`$. By Lemma 3 with $`n=2k`$ and $`w=\eta/16`$ at least $`N^{1/2}`$ pairs $`(I,h)`$ are shattered by $`\{f_x\}`$. Let *v* be the maximum of $`|I|`$ for the shattered pairs; since $`N^{1/2}>1`$ and only one pair has $`I=\emptyset`$, $`v\ge1`$. The number of the values admitted for $`h(i)`$ is at most $`\frac2w+1\le33/\eta`$. So
```math
N^{1/2}\le\sum_{i=0}^v\binom{2k}i\Bigl(\frac{33}\eta\Bigr)^i\le\Bigl(\frac{33}\eta\Bigr)^v\Bigl(\frac{2ek}v\Bigr)^v,\qquad\log N\le2v\log\frac{66\,e\,k}{\eta\,v} .\qquad(3.1)
```
Let $`(I,h)`$ be a shattered pair with $`|I|=v`$. At least $`v/2`$ elements of *I* belong to $`\{1,\dots,k\}`$, or at least $`v/2`$ belong to $`\{k+1,\dots,2k\}`$. In the first case Lemma 4 can be applied with $`u=1`$, in the second case with $`u=-\mathrm i`$, to a subfamily of *T* with at least $`v/2`$ members and with $`w'=w/2=\eta/32`$. Hence
```math
v\le2\cdot\frac{q(T)}{c_1w'^2}=C_2\,\eta^{-2}q(T),\qquad C_2=2048/c_1 .\qquad(3.2)
```

*Second step: sampling.* Let *T* be a finite nonempty family, let *X* be a finite set with $`\rho_T(x,y)\ge\eta`$ for $`x\ne y`$ in *X* and let $`N=|X|\ge2`$. Let $`k=\lceil64\eta^{-4}\log N\rceil`$, and let $`T'=(\chi_1',\dots,\chi_k')`$ be a random family whose members are chosen independently and uniformly among the members of *T*. For $`x\ne y`$ in *X*, $`\rho_{T'}(x,y)^2`$ is the mean of *k* independent random variables with values in $`[0,4]`$ and with expectation $`\rho_T(x,y)^2\ge\eta^2`$. By Hoeffding's inequality
```math
ℙ\bigl(\rho_{T'}(x,y)^2<\eta^2/2\bigr)\le\exp\Bigl(-\frac{2k(\eta^2/2)^2}{16}\Bigr)=\exp(-k\eta^4/32)\le N^{-2}.
```
There are fewer than $`N^2/2`$ pairs. So we can fix $`T'`$ such that $`\rho_{T'}(x,y)\ge\eta/\sqrt2`$ for all $`x\ne y`$ in *X*. Clearly $`q(T')\le q(T)`$. By (3.1) and (3.2), applied to $`T'`$ and $`\eta/\sqrt2`$, there is an integer *v* with $`1\le v\le2C_2\eta^{-2}q(T)`$ and
```math
\log N\le2v\log\frac{66\sqrt2\,e\,k}{\eta\,v},\qquad k\le66\,\eta^{-4}\log N
```
(for the last inequality use $`N\ge2`$). So $`z=(\log N)/v`$ satisfies $`z\le2\log(C_3\eta^{-5}z)`$ with an absolute constant $`C_3`$, and hence $`z\le C_4(\eta)`$. This gives $`\log N\le H(\eta)\,q(T)`$ with $`H(\eta)=2C_2C_4(\eta)\eta^{-2}`$ for every finite *X* with the property in Proposition 5 and with at least two elements. So *X* cannot be infinite, and the proposition is proved. □

## 4. A kernel with a small spectrum

**Lemma 7.** Let $`A\subset\Gamma\setminus\{0\}`$ be finite and nonempty and let $`m\ge q(A)`$ be an integer. Let
```math
U=\{x\in G:\rho_A(x,0)<\tfrac14\},\qquad d\kappa=\frac1{|U|}1_U\,dx .
```
Then κ is a probability measure on *G* with the following properties.

(a) $`|U|\ge e^{-Cm}`$ with an absolute constant $`C\ge1`$.

(b) $`\hat\kappa`$ is real, $`\hat\kappa(-\gamma)=\hat\kappa(\gamma)`$, and the set $`A_1=\{\gamma\in A:\hat\kappa(\gamma)\ge\frac12\}`$ has at least $`\frac{15}{16}|A|`$ elements.

(c) For $`\delta\in(0,1)`$ the set $`S_\delta=\{\chi\in\Gamma\setminus\{0\}:|\hat\kappa(\chi)|>\delta\}`$ has at most $`\delta^{-2}|U|^{-1}`$ elements.

(d) Let $`\delta\in(0,1)`$, $`\psi\in\Gamma`$, and let $`B\subset\Gamma`$ be a finite quasi-independent set with $`|\hat\kappa(\psi-b)|>\delta`$ for all $`b\in B`$. Then $`|B|\le8\delta^{-2}\log(2/|U|)`$.

For $`\psi=0`$ (d) is a theorem of Chang.

*Proof.* (a) is Corollary 6 for $`\eta=\frac14`$, with $`C=\max(1,H(\frac14))`$, because $`q(A)\le m`$. (b) As $`|\gamma(-x)-1|=|\gamma(x)-1|`$, we have $`U=-U`$, so $`\hat\kappa`$ is real and even. Since $`|\gamma(x)-1|^2=2-2\,\mathrm{Re}\,\gamma(x)`$,
```math
\frac1{|A|}\sum_{\gamma\in A}(1-\hat\kappa(\gamma))=\int\frac1{2|A|}\sum_{\gamma\in A}|\gamma(x)-1|^2d\kappa(x)\le\frac1{32} .
```
Each $`\gamma\in A\setminus A_1`$ contributes more than $`\frac1{2|A|}`$ to the left side; so $`|A\setminus A_1|\le|A|/16`$. (c) By Plancherel's theorem $`\delta^2|S_\delta|\le\int(1_U/|U|)^2dx=1/|U|`$.

(d) Let $`B\ne\emptyset`$. Choose $`\theta_b\in𝕋`$ with $`\theta_b\hat\kappa(\psi-b)=|\hat\kappa(\psi-b)|`$ and put $`F=\sum_{b\in B}\theta_bb`$. As $`\hat\kappa(\psi-b)=\int\overline\psi\,b\,d\kappa`$,
```math
\delta|B|<\sum_{b\in B}|\hat\kappa(\psi-b)|=\int\overline\psi F\,d\kappa\le\int|F|\,d\kappa .
```
For $`t\ge0`$ and $`\zeta\in𝕋`$ we have $`e^{t\,\mathrm{Re}(\zeta b(x))}\le\cosh t\,(1+\tanh(t)\,\mathrm{Re}(\zeta b(x)))`$, by convexity of $`s\mapsto e^{ts}`$ on $`[-1,1]`$. Since *B* is quasi-independent, $`\int\prod_{b\in B}(1+\tanh(t)\,\mathrm{Re}(\zeta_bb))\,dx=1`$ for all $`\zeta_b\in𝕋`$: expanding the product we get the characters $`\sum_bn_bb`$, $`n\in\{-1,0,1\}^B`$, and only $`n=0`$ contributes to the integral. Hence
```math
\int e^{t\,\mathrm{Re}(\zeta F)}dx\le(\cosh t)^{|B|}\le e^{t^2|B|/2}\qquad(\zeta\in𝕋,\ t\ge0).
```
For $`\lambda>0`$, $`e^{\lambda|F|}\le e^{\lambda|\mathrm{Re}F|+\lambda|\mathrm{Im}F|}\le\frac12\bigl(e^{2\lambda|\mathrm{Re}F|}+e^{2\lambda|\mathrm{Im}F|}\bigr)\le\frac12\sum_{j=0}^3e^{2\lambda\mathrm{Re}(\mathrm i^jF)}`$, so $`\int e^{\lambda|F|}dx\le2e^{2\lambda^2|B|}`$. By Jensen's inequality
```math
e^{\lambda\delta|B|}\le\int e^{\lambda|F|}d\kappa\le\frac1{|U|}\int e^{\lambda|F|}dx\le\frac2{|U|}e^{2\lambda^2|B|} .
```
With $`\lambda=\delta/4`$ this gives $`\delta^2|B|/8\le\log(2/|U|)`$. □

## 5. The volume argument

We fix the number $`c_*=e^{-2}/(3\sqrt2)`$.

**Proposition 8.** For every $`\delta\in(0,1)`$ there is a constant $`C_\delta`$, which depends only on δ (not on Γ), with the following property. Let $`A_1,S\subset\Gamma\setminus\{0\}`$ be finite, and let κ be a probability measure on *G* with $`|\hat\kappa(-\gamma)|\ge\frac12`$ for all $`\gamma\in A_1`$. Suppose that
```math
\Bigl|\int p\,d(\sigma*\kappa)\Bigr|\le c_*\|p\|_\infty\qquad\text{for all }p\in C_{A_1}\text{ and all probability measures }\sigma\text{ on }G\text{ with }|\hat\sigma|\le\delta\text{ on }S.\qquad(5.1)
```
Then $`|A_1|\le2k\log\bigl(e(1+4|S|/k)\bigr)`$ for every integer $`k\ge C_\delta(1+q(S))`$.

*Proof.* We may assume $`n:=|A_1|\ge1`$. For $`p\in C_{A_1}`$ let
```math
Tp(x)=\int p(x+y)\,d\kappa(y)=\sum_{\gamma\in A_1}\hat p(\gamma)\,\hat\kappa(-\gamma)\,\gamma(x).
```
So $`Tp\in C_{A_1}`$, and $`\int Tp\,d\sigma=\int p\,d(\sigma*\kappa)`$ for $`\sigma\in M(G)`$.

*Step 1 (duality). For every $`p\in C_{A_1}`$ with $`\|p\|_\infty\le1`$ there is $`g=\sum_{\chi\in S}a_\chi\overline\chi`$ with $`\mathrm{Re}\,Tp\le2c_*+\mathrm{Re}\,g`$ on $`G`$ and $`\sum_\chi|a_\chi|\le2c_*/\delta`$.* Let Δ be the set of all probability measures on *G* with the weak* topology; it is convex and compact. For $`\sigma\in\Delta`$ and $`a\inℂ^S`$ let $`g_a=\sum_{\chi\in S}a_\chi\overline\chi`$ and
```math
L(\sigma,a)=\int\mathrm{Re}\,Tp\,d\sigma+\sum_{\chi\in S}\bigl(\delta|a_\chi|-\mathrm{Re}(a_\chi\hat\sigma(\chi))\bigr)=\int\bigl(\mathrm{Re}\,Tp-\mathrm{Re}\,g_a\bigr)d\sigma+\delta\sum_{\chi\in S}|a_\chi| .
```
*L* is affine and continuous in σ, and convex and continuous in *a*. By Sion's minimax theorem $`\inf_a\max_\sigma L=\max_\sigma\inf_aL`$. If $`|\hat\sigma|\le\delta`$ on *S*, then $`\inf_aL(\sigma,a)=L(\sigma,0)=\mathrm{Re}\int p\,d(\sigma*\kappa)\le c_*`$ by (5.1); otherwise $`\inf_aL(\sigma,a)=-\infty`$. So there is *a* with
```math
\lambda+\delta\sum_\chi|a_\chi|\le2c_*,\qquad\lambda=\max_\sigma\int(\mathrm{Re}\,Tp-\mathrm{Re}\,g_a)\,d\sigma=\max_G(\mathrm{Re}\,Tp-\mathrm{Re}\,g_a).
```
Since $`0\notin A_1`$ and $`0\notin S`$, $`\int Tp\,dx=\int g_a\,dx=0`$; so $`\lambda\ge0`$, and both assertions follow with $`g=g_a`$.

*Step 2 (discretisation).* Let $`\beta=2\sqrt2\,c_*/\delta`$, and let $`𝒵`$ be the finite set consisting of the function 0 and of the functions $`\beta\,\mathrm i^j\overline\chi`$ $`(\chi\in S,\ 0\le j\le3)`$. For an integer $`k\ge1`$ let $`𝒢`$ be the set of all functions $`\frac1k(z_1+\dots+z_k)`$ with $`z_1,\dots,z_k\in𝒵`$. Such a function is determined by a multiset of *k* elements of $`𝒵`$; so
```math
|𝒢|\le\binom{4|S|+k}k\le\Bigl(\frac{e(4|S|+k)}k\Bigr)^k ,\qquad\log|𝒢|\le k\log\bigl(e(1+4|S|/k)\bigr).\qquad(5.2)
```
We claim that $`C_\delta`$ can be chosen such that for $`k\ge C_\delta(1+q(S))`$ the following holds: *for every $`p\in C_{A_1}`$ with $`\|p\|_\infty\le1`$ there is $`g'\in𝒢`$ with $`\mathrm{Re}\,Tp\le3c_*+\mathrm{Re}\,g'`$ on $`G`$.*

Let $`g=\sum a_\chi\overline\chi`$ be as in Step 1. Write $`a_\chi=\sum_{j=0}^3\mathrm i^jb_{\chi j}`$, where the $`b_{\chi j}\ge0`$ are the positive and negative parts of the real and the imaginary part; then $`\sum_{\chi,j}b_{\chi j}\le\sqrt2\sum_\chi|a_\chi|\le\beta`$. Let $`Z`$ be a random element of $`𝒵`$ which is $`\beta\,\mathrm i^j\overline\chi`$ with probability $`b_{\chi j}/\beta`$, and 0 with the remaining probability. Its expectation is $`g`$. Let $`Z_1,\dots,Z_k`$ be independent copies of $`Z`$ and $`g'=\frac1k\sum_lZ_l\in𝒢`$. Let $`\varepsilon_1,\dots,\varepsilon_k`$ be independent random signs which are also independent of the $`Z_l`$. By the usual symmetrisation (all random variables have finitely many values)
```math
𝔼\|g'-g\|_\infty\le2\,𝔼\Bigl\|\frac1k\sum_{l=1}^k\varepsilon_lZ_l\Bigr\|_\infty .\qquad(5.3)
```
Fix the values of the $`Z_l`$, and let $`𝒯`$ be the family of the characters $`\chi_l\in S`$ with $`Z_l=\beta u_l\overline{\chi_l}\ne0`$, $`u_l\in\{1,\mathrm i,-1,-\mathrm i\}`$ (a character may occur several times). If $`𝒯`$ is empty, the sum in (5.3) is 0. Otherwise let $`k_1\le k`$ be the number of its members; we have $`q(𝒯)\le q(S)`$. Let $`\eta=\delta/18`$ and let $`X\subset G`$ be a maximal set with $`\rho_{𝒯}(x,y)\ge\eta`$ for $`x\ne y`$ in *X*. By Proposition 5 $`|X|\le\exp(H(\eta)\,q(S))`$. For every $`x\in G`$ there is $`x'\in X`$ with $`\rho_{𝒯}(x,x')<\eta`$, and by the Cauchy–Schwarz inequality
```math
\Bigl|\frac1k\sum_l\varepsilon_lu_l\overline{\chi_l}(x)-\frac1k\sum_l\varepsilon_lu_l\overline{\chi_l}(x')\Bigr|\le\frac1k\sum_l|\chi_l(x)-\chi_l(x')|\le\rho_{𝒯}(x,x')<\eta .
```
For fixed $`x'`$, Hoeffding's inequality for the real and for the imaginary part gives $`ℙ(|\frac1k\sum_l\varepsilon_lu_l\overline{\chi_l}(x')|\ge\eta)\le4e^{-k\eta^2/4}`$. As the average is at most 1 in modulus,
```math
𝔼_\varepsilon\Bigl\|\frac1k\sum_l\varepsilon_lZ_l\Bigr\|_\infty\le\beta\bigl(\eta+\eta+4|X|e^{-k\eta^2/4}\bigr)\le3\beta\eta ,\qquad\text{if }\ k\ge\frac4{\eta^2}\Bigl(H(\eta)\,q(S)+\log\frac4\eta\Bigr).
```
The last condition is satisfied for $`k\ge C_\delta(1+q(S))`$ with $`C_\delta=\frac4{\eta^2}\max\{H(\eta),\log\frac4\eta\}`$, a number which depends only on δ. Then by (5.3) $`𝔼\|g'-g\|_\infty\le6\beta\eta=\frac{2\sqrt2}3c_*<c_*`$. So there is $`g'\in𝒢`$ with $`\|g'-g\|_\infty\le c_*`$, and $`\mathrm{Re}\,Tp\le2c_*+\mathrm{Re}\,g\le3c_*+\mathrm{Re}\,g'`$.

*Step 3 (volume).* Identify $`C_{A_1}`$ with $`ℂ^{A_1}=ℝ^{2n}`$ by means of the coefficients, and let $`\mathrm{vol}`$ be Lebesgue measure. The set $`ℬ=\{p\in C_{A_1}:\|p\|_\infty\le1\}`$ is compact, convex and a neighbourhood of 0, so $`0<\mathrm{vol}\,ℬ<\infty`$. For continuous functions $`g_0,\dots,g_3`$ on *G* let
```math
K(g_0,g_1,g_2,g_3)=\{h\in C_{A_1}:\ \mathrm{Re}(\mathrm i^jh)\le3c_*+\mathrm{Re}\,g_j\ \text{ on }G,\ j=0,1,2,3\} .
```
This set is closed and convex, and it is bounded, since $`|\mathrm{Re}\,h|,|\mathrm{Im}\,h|\le3c_*+\max_j\|g_j\|_\infty`$ on *G* for its elements *h*. So it is compact, and its volume is defined and finite. Applying the claim of Step 2 to $`p,\mathrm ip,-p,-\mathrm ip`$ and using $`T(\mathrm i^jp)=\mathrm i^jTp`$ we see that $`Tℬ\subset\bigcup K(g_0,\dots,g_3)`$, the union being taken over all $`(g_0,\dots,g_3)\in𝒢^4`$. As a real-linear map of $`ℂ^{A_1}`$, *T* is diagonal and multiplies volumes by $`\prod_{\gamma\in A_1}|\hat\kappa(-\gamma)|^2\ge4^{-n}`$. Hence
```math
4^{-n}\,\mathrm{vol}\,ℬ\le\mathrm{vol}\,Tℬ\le|𝒢|^4\max_{g_0,\dots,g_3\in𝒢}\mathrm{vol}\,K(g_0,\dots,g_3).\qquad(5.4)
```
Let $`K_0=K(0,0,0,0)`$. If $`h\in K_0`$, then $`|\mathrm{Re}\,h|\le3c_*`$ and $`|\mathrm{Im}\,h|\le3c_*`$ on *G*, so $`\|h\|_\infty\le3\sqrt2\,c_*=e^{-2}`$. Therefore
```math
\mathrm{vol}\,K_0\le e^{-4n}\,\mathrm{vol}\,ℬ .\qquad(5.5)
```
We claim that
```math
\mathrm{vol}\,K(g_0,\dots,g_3)\le\mathrm{vol}\,K_0\qquad\text{for all }g_0,\dots,g_3\in𝒢.\qquad(5.6)
```
Let $`K=K(g_0,\dots,g_3)\ne\emptyset`$, and let $`\varepsilon>0`$. There are $`M\ge1`$ and $`y_1,\dots,y_M\in G`$ with $`|\frac1M\sum_l\chi(y_l)|\le\varepsilon`$ for all $`\chi\in S`$: if the $`y_l`$ are independent with distribution $`dx`$, then $`𝔼|\frac1M\sum_l\chi(y_l)|^2=\frac1M`$ for each $`\chi\in S`$, because $`\chi\ne0`$; so $`𝔼\sum_{\chi\in S}|\frac1M\sum_l\chi(y_l)|^2=|S|/M\le\varepsilon^2`$ if *M* is large. For $`y\in G`$ and a function *h* on *G* let $`\tau_yh(x)=h(x-y)`$. On $`C_{A_1}`$ the map $`\tau_y`$ multiplies the coefficient of $`\gamma`$ by $`\overline{\gamma(y)}`$; so it is an orthogonal map of $`ℝ^{2n}`$ and preserves volumes. Let $`\overline K`$ be the set of all $`\frac1M\sum_lh_l`$ with $`h_l\in\tau_{y_l}K`$. By the Brunn–Minkowski inequality
```math
(\mathrm{vol}\,\overline K)^{1/(2n)}\ge\frac1M\sum_{l=1}^M(\mathrm{vol}\,\tau_{y_l}K)^{1/(2n)}=(\mathrm{vol}\,K)^{1/(2n)} .
```
If $`h=\frac1M\sum_lh_l`$ with $`h_l\in\tau_{y_l}K`$, then $`\mathrm{Re}(\mathrm i^jh)\le3c_*+\mathrm{Re}\,\frac1M\sum_l\tau_{y_l}g_j`$. Every $`g_j\in𝒢`$ has the form $`\sum_{\chi\in S}b_\chi\overline\chi`$ with $`\sum|b_\chi|\le\beta`$, and $`\frac1M\sum_l\tau_{y_l}g_j=\sum_\chi b_\chi\overline\chi\cdot\frac1M\sum_l\chi(y_l)`$ is at most $`\beta\varepsilon`$ in modulus. So
```math
\overline K\subset\{h\in C_{A_1}:\mathrm{Re}(\mathrm i^jh)\le3c_*+\beta\varepsilon,\ 0\le j\le3\}=\Bigl(1+\frac{\beta\varepsilon}{3c_*}\Bigr)K_0 ,
```
and $`\mathrm{vol}\,K\le(1+\frac{\beta\varepsilon}{3c_*})^{2n}\mathrm{vol}\,K_0`$. For $`\varepsilon\to0`$ we get (5.6). (In other words: by the Brunn–Minkowski inequality $`(\mathrm{vol}\,K(g_0,\dots,g_3))^{1/(2n)}`$ is a concave function of $`(g_0,\dots,g_3)`$ on the convex set where $`K(g_0,\dots,g_3)\ne\emptyset`$, and it does not change if all $`g_j`$ are translated by the same $`y`$. So its value at $`(g_0,\dots,g_3)`$ is not larger than its value at the mean of all translates, and this mean is $`(0,0,0,0)`$ because $`0\notin S`$. A complete proof in this form, without random points, is in Section 7.3 of the report `AUDIT-TILDE-PROBLEM-ALL-GROUPS-B.md`.)

From (5.4), (5.5) and (5.6) we get $`4^{-n}\le|𝒢|^4e^{-4n}`$, i.e. $`(4-\log4)n\le4\log|𝒢|`$. As $`4-\log4=2.61\ldots>2`$, $`n\le2\log|𝒢|`$, and (5.2) gives the assertion. □

## 6. Proof of Theorem 2 and Corollary 3

Let Λ have (S), and let $`\delta\in(0,1)`$ and Φ be as in Lemma 1 for $`R=\Gamma`$ and $`c=c_*`$. Let first $`A\subset\Lambda\setminus(\Phi\cup\{0\})`$ be finite and nonempty, and $`m=q(A)\ge1`$. Let $`U,\kappa,A_1,S_\delta`$ be as in Lemma 7. We apply Proposition 8 to $`A_1`$ and $`S=S_\delta`$. If σ is a probability measure with $`|\hat\sigma|\le\delta`$ on $`S_\delta`$, then $`\nu=\sigma*\kappa`$ is a probability measure with $`|\hat\nu|=|\hat\sigma||\hat\kappa|\le\delta`$ on $`\Gamma\setminus\{0\}`$; so (5.1) holds by Lemma 1. The hypothesis $`|\hat\kappa(-\gamma)|\ge\frac12`$ $`(\gamma\in A_1)`$ holds because $`\hat\kappa`$ is even. By Lemma 7 (a), (c), and (d) with $`\psi=0`$
```math
|S_\delta|\le\delta^{-2}e^{Cm},\qquad q(S_\delta)\le8\delta^{-2}\log(2/|U|)\le8\delta^{-2}(1+Cm).
```
So there is an integer *k* with $`C_\delta(1+q(S_\delta))\le k\le C'_\delta m`$, and Proposition 8 gives
```math
|A|\le\tfrac{16}{15}|A_1|\le4k\log\bigl(e(1+4|S_\delta|)\bigr)\le C''_\delta m^2=C''_\delta\,q(A)^2 .
```
For an arbitrary finite nonempty $`A\subset\Lambda\setminus\{0\}`$ we get $`|A|\le|\Phi|+C''_\delta q(A)^2\le(|\Phi|+C''_\delta)\,q(A)^2`$, since $`q(A)\ge1`$. This proves Theorem 2.

*Proof of Corollary 3.* Let *B* be a quasi-independent set with $`m`$ elements. The $`2^m`$ sums $`\sum_{b\in Q}b`$, $`Q\subset B`$, are different from each other, because the difference of two of them is $`\sum_bn_bb`$ with $`n\in\{-1,0,1\}^B`$, $`n\ne0`$. If $`B\subset W`$, this gives $`2^m\le|W|`$. If $`B\subset P=\{a+jd:1\le j\le L\}`$, the sums with $`|Q|=s\ge1`$ belong to $`\{sa+jd:s\le j\le sL\}`$; so $`2^m\le1+m\cdot mL`$, and $`m\le C(1+\log L)`$. Now (a) and (b) follow from Theorem 2 for $`A=\Lambda\cap W\setminus\{0\}`$ and $`A=\Lambda\cap P\setminus\{0\}`$; the element 0 adds at most 1.

(c) A quasi-independent set *B* is a Sidon set whose Sidon constant is at most an absolute constant $`C_1\ge1`$ (Proposition 9 below with $`D=1`$; a direct argument with Riesz products in Part 6, Step C, of the report `AUDIT-TILDE-PROBLEM-ALL-GROUPS-C.md` gives $`C_1=16`$). We may assume $`A\not\subset\{0\}`$. Let $`B\subset A`$ be quasi-independent with $`|B|=q(A)=:m`$, let $`N=d(A)`$, and let $`\Theta:C_A\to\ell^\infty_N`$ be a linear map with $`\|p\|_\infty\le\|\Theta p\|\le2\|p\|_\infty`$. For $`c\inℂ^B`$ let $`\varphi_i(c)`$ be the *i*-th coordinate of $`C_1\Theta(\sum_bc_bb)`$. Since $`\frac1{C_1}\sum_b|c_b|\le\|\sum_bc_bb\|_\infty\le\sum_b|c_b|`$, we have
```math
\sum_b|c_b|\le\max_{1\le i\le N}|\varphi_i(c)|\le2C_1\sum_b|c_b|\qquad(c\inℂ^B).
```
So $`\varphi_i`$ is a linear functional whose coefficients are at most $`2C_1`$ in modulus. For random signs $`c\in\{-1,1\}^B`$ and fixed *i*, Hoeffding's inequality for the real and the imaginary part gives $`ℙ(|\varphi_i(c)|\ge m)\le4\exp(-m/(16C_1^2))`$. Since $`\max_i|\varphi_i(c)|\ge m`$ for all $`c\in\{-1,1\}^B`$, we get $`4N\ge\exp(m/(16C_1^2))`$. So $`\log d(A)\ge q(A)/(16C_1^2)-\log4`$. By Theorem 2 $`q(A)\ge q(A\setminus\{0\})\ge(C(\Lambda)^{-1}(|A|-1))^{1/2}`$, and the assertion follows. □

## 7. Proof of Theorem 1

Let Λ have (T). Then Λ has (S), too. Let $`\delta\in(0,1)`$, Φ and $`\Psi`$ be as in Lemma 1 for $`R=-\Lambda\cup\{0\}`$ and $`c=c_*`$. Put $`\Lambda'=\Lambda\setminus(\Phi\cup\{0\})`$. If $`\Lambda'=\emptyset`$, then Λ is finite and therefore a Sidon set. So let $`\Lambda'\ne\emptyset`$. For integers $`m\ge1`$ let
```math
f(m)=\sup\{|A|:A\subset\Lambda'\text{ finite},\ q(A)\le m\} .
```
By Theorem 2 there is a constant $`D_2`$ with
```math
f(m)\le D_2m^2<\infty\qquad(m\ge1).\qquad(7.1)
```
Clearly *f* is nondecreasing, and $`f(m)\ge1`$.

*Step 1. There are an integer $`M\ge2`$ and a constant $`D_3`$ such that*
```math
f(m)\le D_3\,m\log\Bigl(2+\frac{f(Mm)}m\Bigr)\qquad\text{for all }m\ge1.\qquad(7.2)
```
Let *C* be the constant of Lemma 7 (a) and $`M\ge2`$ an integer with $`M\ge8\delta^{-2}(C+1)`$. Let $`m\ge1`$, let $`A\subset\Lambda'`$ be finite and nonempty with $`q(A)\le m`$, and let $`U,\kappa,A_1,S_\delta`$ be as in Lemma 7. By Lemma 7 (a) $`8\delta^{-2}\log(2/|U|)\le8\delta^{-2}(1+Cm)\le Mm`$. Let
```math
S=\bigl((-\Lambda\cup\{0\})+\Psi\bigr)\cap S_\delta .
```
This is a finite set and $`0\notin S`$. If σ is a probability measure with $`|\hat\sigma|\le\delta`$ on *S*, then $`\nu=\sigma*\kappa`$ satisfies $`|\hat\nu|=|\hat\sigma||\hat\kappa|\le\delta`$ on $`((-\Lambda\cup\{0\})+\Psi)\setminus\{0\}`$: on *S* because of σ, and outside $`S_\delta`$ because of κ. So (5.1) holds by Lemma 1, and Proposition 8 can be applied to $`A_1`$ and *S*. By Lemma 7 (d) with $`\psi=0`$ (recall that $`\hat\kappa`$ is even) $`q(S)\le q(S_\delta)\le Mm`$. For $`\psi\in\Psi`$ let
```math
\Lambda'_\psi=\{\lambda\in\Lambda':|\hat\kappa(\psi-\lambda)|>\delta\} .
```
This set is finite, because $`\psi-\lambda\in S_\delta\cup\{0\}`$ for its elements, and by Lemma 7 (d) $`q(\Lambda'_\psi)\le Mm`$. So $`|\Lambda'_\psi|\le f(Mm)`$. Every element of *S* has the form $`\psi-\lambda`$ with $`\psi\in\Psi`$ and $`\lambda\in\Lambda'_\psi\cup\Phi\cup\{0\}`$. Hence
```math
|S|\le|\Psi|\bigl(f(Mm)+|\Phi|+1\bigr).
```
Choose an integer *k* with $`C_\delta(1+Mm)\le k\le C'm`$ and $`k\ge m`$, where $`C'`$ depends only on $`\delta`$. Proposition 8 gives
```math
|A|\le\tfrac{16}{15}|A_1|\le4k\log\bigl(e(1+4|S|/k)\bigr)\le4C'm\log\Bigl(e+4e|\Psi|\Bigl(\frac{f(Mm)}m+|\Phi|+1\Bigr)\Bigr)\le D_3m\log\Bigl(2+\frac{f(Mm)}m\Bigr),
```
where $`k\le C'm`$ was used in front of the logarithm and $`k\ge m`$ inside it, and $`D_3`$ depends only on $`\delta,|\Phi|`$ and $`|\Psi|`$. This proves (7.2).

*Step 2. There is a constant $`D`$ with $`f(m)\le Dm`$ for all $`m\ge1`$.* Choose $`D\ge1`$ such that $`z>D_3\log(2+M^3z)`$ for all $`z>D`$; so $`D`$ depends only on $`\delta,|\Phi|`$ and $`|\Psi|`$. Suppose that $`f(m_0)>Dm_0`$ for some $`m_0`$, and let $`m_i=M^im_0`$. We claim that there is $`i\ge0`$ with
```math
f(m_i)>Dm_i\qquad\text{and}\qquad f(Mm_i)\le M^3f(m_i).\qquad(7.3)
```
Otherwise $`f(m_i)>Dm_i`$ always implies $`f(m_{i+1})>M^3f(m_i)>M^3Dm_i\ge Dm_{i+1}`$; so by induction $`f(m_i)\ge M^{3i}f(m_0)`$ for all *i*, while $`f(m_i)\le D_2M^{2i}m_0^2`$ by (7.1). This is impossible for large *i*. For $`m=m_i`$ as in (7.3) and $`z=f(m)/m>D`$ (7.2) gives $`z\le D_3\log(2+M^3z)`$, in contradiction to the choice of $`D`$.

*Step 3.* By Step 2 $`|A|\le D\,q(A)`$ for every finite nonempty $`A\subset\Lambda'`$: each such *A* contains a quasi-independent set with at least $`|A|/D`$ elements. By the theorem of Pisier (Proposition 9 in Section 8) $`\Lambda'`$ is a Sidon set. $`\Lambda\setminus\Lambda'`$ is finite, and if $`\Lambda''`$ is a Sidon set with constant $`C''`$ and $`\gamma_0\in\Gamma\setminus\Lambda''`$, then $`\Lambda''\cup\{\gamma_0\}`$ is a Sidon set: for $`h=a\gamma_0+\sum_{\gamma\in\Lambda''}a_\gamma\gamma`$ we have $`|a|=|\int h\overline{\gamma_0}\,dx|\le\|h\|_\infty`$, so $`\sum_{\Lambda''}|a_\gamma|\le C''\|h-a\gamma_0\|_\infty\le2C''\|h\|_\infty`$. By induction Λ is a Sidon set. □

*Remarks.* 1. Subsets of Sidon sets are Sidon sets; so by Theorem 1 property (T) passes from Λ to all its subsets. This is not obvious from the definition.

2. The proof is quantitative: the Sidon constant of $`\Lambda\setminus(\Phi\cup\{0\})`$ has a bound which depends only on the numbers $`\delta,|\Phi|,|\Psi|`$ of Lemma 1. Theorem 2 is used only in (7.1), to exclude that $`f(m_i)`$ grows like $`M^{3i}`$; that *f* is finite is clear, since $`f(m)\le3^m`$ (see Remark 5).

3. The hypotheses (S) and (T) are used only in the proof of Lemma 1, and there only for one positive measure. So Theorem 1 holds if $`\hat\mu|_\Lambda\in A(\Lambda)`$ for all positive measures μ on *G* with $`\hat\mu|_\Lambda\in c_0(\Lambda)`$, and Theorem 2 holds if $`\hat\mu|_\Lambda\in A(\Lambda)`$ for all positive μ with $`\hat\mu\in c_0(\Gamma)`$. (The first condition implies the second one, so (7.1) can be used. The second condition is equivalent to (S): if $`\hat\mu\in c_0(\Gamma)`$, then $`(h\mu)^\wedge\in c_0(\Gamma)`$ for all trigonometric polynomials *h*, hence for all $`h\in L^1(|\mu|)`$, and this can be applied to the positive and the negative parts of $`\mathrm{Re}\,\mu`$ and $`\mathrm{Im}\,\mu`$.)

4. (A finite form.) *For every $`\delta\in(0,1)`$ there is a constant $`C(\delta)`$ such that the following holds for all discrete abelian groups Γ. Let $`E\subset\Gamma\setminus\{0\}`$ be finite and nonempty, and suppose that $`|\int p\,d\nu|\le c_*\|p\|_\infty`$ for all $`p\in C_E`$ and all probability measures ν on $`G`$ with $`|\hat\nu|\le\delta`$ on $`-E`$. Then the Sidon constant of $`E`$ is at most $`C(\delta)`$.* Conversely, if *E* has the Sidon constant *C*, then $`|\int p\,d\nu|\le\sum_\gamma|\hat p(\gamma)||\hat\nu(-\gamma)|\le\delta C\|p\|_\infty`$ for these ν, and the hypothesis is satisfied for $`\delta=c_*/(1+C)`$. For the proof repeat Steps 1 and 2 with $`\Lambda=\Lambda'=E`$, $`\Phi=\emptyset`$, $`\Psi=\{0\}`$; the hypothesis replaces Lemma 1, because $`((-E\cup\{0\})+\{0\})\setminus\{0\}=-E`$, and (7.1) can be replaced by $`f(m)\le|E|`$, since Step 2 uses only that $`f(m_i)M^{-3i}\to0`$ for $`i\to\infty`$. So $`|A|\le D\,q(A)`$ for all nonempty $`A\subset E`$, where $`D`$ depends only on $`\delta`$, and Proposition 9 gives the assertion.

5. (Found by an auditor; report `AUDIT-TILDE-PROBLEM-ALL-GROUPS-C.md`, Parts 4 and 9.) Theorem 1 does not need Theorem 2. Step 1 does not use (7.1), and $`f(m)\le3^m`$ is trivial: if $`B\subset A`$ is quasi-independent with $`q(A)`$ elements, then every element of *A* is a sum $`\sum_{b\in B}n_bb`$ with $`n_b\in\{-1,0,1\}`$. So (7.2) gives $`f(m)\le D_3m\log(2+3^{Mm})\le2D_3M(\log3)\,m^2`$, and this is (7.1) with another constant.

## 8. A theorem of Pisier

**Proposition 9** (Pisier). Let $`\Lambda'\subset\Gamma\setminus\{0\}`$ and $`D\ge1`$, and suppose that every finite nonempty set $`A\subset\Lambda'`$ contains a quasi-independent set with at least $`|A|/D`$ elements. Then $`\Lambda'`$ is a Sidon set, and its Sidon constant is at most $`C D^4`$ with an absolute constant *C*.

Another proof is in Bourgain's paper [B2] (the implications (3) $`\Rightarrow`$ (4) $`\Rightarrow`$ (1) of the theorem in Section 2 there). We include a proof, so that the present note can be read without other sources. It reduces the assertion to Rider's theorem (Theorem R in Section 9).

**Lemma 10.** Let $`B\subset\Gamma`$ be a quasi-independent set with $`N\ge512`$ elements, $`b>0`$, $`\frac b2\le c_g\le b`$ for $`g\in B`$, and let $`V\subset G`$ be a Borel set with $`|V|\ge e^{-N/512}`$. Let $`\omega=(\omega_g)_{g\in B}`$ be uniformly distributed on $`𝕋^B`$. Then
```math
𝔼\,\sup_{x\in V}\mathrm{Re}\sum_{g\in B}\omega_gc_gg(x)\ge\frac{bN}8 .
```

*Proof.* We may assume $`b=1`$. Let $`p(\omega,x)=\sum_g\omega_gc_gg(x)`$, let $`F(\omega)`$ be the supremum in question and
```math
W(\omega)=\frac1{|V|}\int_V\prod_{g\in B}\bigl(1+\mathrm{Re}(\omega_gg(x))\bigr)dx\ge0 .
```
For $`\zeta,\zeta'\in𝕋`$ we have $`𝔼\,\mathrm{Re}(\omega_g\zeta)=0`$ and $`𝔼\,\mathrm{Re}(\omega_g\zeta)\mathrm{Re}(\omega_g\zeta')=\frac12\mathrm{Re}(\zeta\overline{\zeta'})`$. Therefore $`𝔼W=1`$ and
```math
𝔼[FW]\ge\frac1{|V|}\int_V𝔼\Bigl[\mathrm{Re}\,p(\omega,x)\prod_{g\in B}\bigl(1+\mathrm{Re}(\omega_gg(x))\bigr)\Bigr]dx=\frac12\sum_{g\in B}c_g\ge\frac N4 ,
```
```math
𝔼W^2=\frac1{|V|^2}\int_V\int_V\prod_{g\in B}\bigl(1+\tfrac12\mathrm{Re}\,g(x-y)\bigr)dx\,dy\le\frac1{|V|}\int_G\prod_{g\in B}\bigl(1+\tfrac12\mathrm{Re}\,g(x)\bigr)dx=\frac1{|V|} ,
```
the last equation because *B* is quasi-independent. *F* is a Lipschitz function of ω, and if one coordinate $`\omega_g`$ is changed, $`F`$ changes by at most $`2c_g\le2`$. So by McDiarmid's inequality $`ℙ(F-𝔼F\ge s)\le e^{-s^2/(2N)}`$ for $`s\ge0`$. With $`s_0=N/16`$ we get, by the Cauchy–Schwarz inequality,
```math
𝔼[FW]\le𝔼F+s_0+\int_{s_0}^\infty𝔼\bigl[W1_{\{F-𝔼F>s\}}\bigr]ds\le𝔼F+\frac N{16}+|V|^{-1/2}\int_{s_0}^\infty e^{-s^2/(4N)}ds .
```
The last integral is at most $`\frac{2N}{s_0}e^{-s_0^2/(4N)}=32\,e^{-N/1024}`$, and $`|V|^{-1/2}\le e^{N/1024}`$. So $`𝔼F\ge\frac N4-\frac N{16}-32\ge\frac N8`$. □

*Proof of Proposition 9.* Let $`A\subset\Lambda'`$ be finite and nonempty and $`(c_g)\inℂ^A`$, and let $`\omega`$ be uniformly distributed on $`𝕋^A`$. We show
```math
\sum_{g\in A}|c_g|\le C_5D\ 𝔼\Bigl\|\sum_{g\in A}\omega_gc_gg\Bigr\|_\infty\qquad(8.1)
```
with an absolute constant $`C_5\ge1`$. By Theorem R with $`\varrho=1/(C_5D)`$ the Sidon constant of *A* is then at most $`4(C_5D)^4`$, and the proposition follows. Let $`ℰ`$ be the expectation in (8.1). The distribution of $`(\omega_gc_g)_g`$ depends only on the numbers $`|c_g|`$; so we may assume $`c_g\ge0`$, and further $`c_g>0`$, removing the other $`g`$ from *A*.

*Choice of levels.* For $`l\inℤ`$ let $`A_l=\{g\in A:2^{-l-1}<c_g\le2^{-l}\}`$, let $`B_l\subset A_l`$ be a quasi-independent set with $`N_l:=|B_l|\ge|A_l|/D`$ (with $`B_l=\emptyset`$ if $`A_l=\emptyset`$), and let $`l_0`$ be the smallest $`l`$ with $`A_l\ne\emptyset`$. Then
```math
\sum_{g\in A}c_g\le\sum_l2^{-l}|A_l|\le D\sum_l2^{-l}N_l .\qquad(8.2)
```
Let $`r\ge2`$ be an absolute constant which will be fixed below. Let $`l_1`$ be the smallest $`l`$ with $`N_l\ge512`$, let $`l_2`$ be the smallest $`l>l_1`$ with $`N_l\ge rN_{l_1}`$, let $`l_3`$ be the smallest $`l>l_2`$ with $`N_l\ge rN_{l_2}`$, and so on; let $`l_1<\dots<l_s`$ be the levels found in this way ($`s\ge0`$). For $`l<l_1`$ (for all $`l`$, if $`s=0`$) we have $`N_l<512`$, and for $`l_j<l<l_{j+1}`$ (for $`l>l_s`$, if $`j=s`$) we have $`N_l<rN_{l_j}`$. Therefore
```math
\sum_l2^{-l}N_l\le1024\cdot2^{-l_0}+(1+r)\sum_{j=1}^s2^{-l_j}N_{l_j}.\qquad(8.3)
```
There is $`g\in A`$ with $`c_g>2^{-l_0-1}`$, and $`\|\sum\omega_gc_gg\|_\infty\ge\max_gc_g`$. So $`2^{-l_0}\le2\,ℰ`$. It remains to show
```math
\sum_{j=1}^sb_jn_j\le10\,ℰ,\qquad b_j=2^{-l_j},\ Q_j=B_{l_j},\ n_j=|Q_j| ;\qquad(8.4)
```
by (8.2) and (8.3) we get then (8.1) with $`C_5=2048+10(1+r)`$. Here $`Q_1,\dots,Q_s`$ are pairwise disjoint quasi-independent sets, $`\frac{b_j}2\le c_g\le b_j`$ for $`g\in Q_j`$, $`n_1\ge512`$ and $`n_{j+1}\ge rn_j`$.

*Small neighbourhoods.* Let $`V_1=G`$, and for $`2\le j\le s`$ let
```math
V_j=\bigl\{v\in G:\ |g(v)-1|\le2^{i-j}/100\ \text{ for all }g\in Q_i,\ 1\le i< j\bigr\} .
```
For $`1\le i<j`$ divide $`𝕋`$ into $`a_{ij}=\lceil700\cdot2^{j-i}\rceil`$ arcs of equal length $`2\pi/a_{ij}\le2^{i-j}/100`$. So *G* is the union of $`\prod_{i<j}a_{ij}^{n_i}`$ Borel sets *Y* such that $`|g(x)-g(y)|\le2^{i-j}/100`$ for $`x,y\in Y`$, $`g\in Q_i`$, $`i<j`$. One of these sets has measure at least $`\prod_{i<j}a_{ij}^{-n_i}`$, and $`Y-y\subset V_j`$ for $`y\in Y`$. Since $`n_i\le r^{-(j-i)}n_j`$ and $`\log a_{ij}\le7+(j-i)`$,
```math
\log\frac1{|V_j|}\le\sum_{i< j}n_i\log a_{ij}\le n_j\sum_{t\ge1}r^{-t}(7+t)\le\frac{n_j}{512},
```
if the absolute constant $`r`$ is large enough; for example $`r=5000`$ will do, since the sum is $`\frac7{r-1}+\frac r{(r-1)^2}`$. This fixes $`r`$.

*Finite sets.* Let $`p_j(\omega,x)=\sum_{g\in Q_j}\omega_gc_gg(x)`$. By Lemma 10 $`𝔼\sup_{x\in V_j}\mathrm{Re}\,p_j(\omega,x)\ge b_jn_j/8`$. The image of $`V_j`$ under $`x\mapsto(g(x))_{g\in Q_j}\in𝕋^{Q_j}`$ is totally bounded; so there is a finite set $`V_j'\subset V_j`$ such that for every $`x\in V_j`$ there is $`x'\in V_j'`$ with $`|g(x)-g(x')|\le\frac1{100}`$ for all $`g\in Q_j`$, and then $`|p_j(\omega,x)-p_j(\omega,x')|\le b_jn_j/100`$ for all $`\omega`$. Hence
```math
𝔼\max_{v\in V_j'}\mathrm{Re}\,p_j(\omega,v)\ge\Bigl(\frac18-\frac1{100}\Bigr)b_jn_j .\qquad(8.5)
```

*A chain of points.* The random vectors $`\omega^{(j)}=(\omega_g)_{g\in Q_j}`$, $`1\le j\le s`$, are independent. We define random points $`x_0=0`$ and $`x_j=x_{j-1}+v_j`$ $`(1\le j\le s)`$, where $`v_j`$ is the first point *v* of $`V_j'`$, in a fixed enumeration, for which $`\mathrm{Re}\,p_j(\omega,x_{j-1}+v)`$ is maximal. So $`x_j`$ has only finitely many values and is a Borel function of $`\omega^{(1)},\dots,\omega^{(j)}`$. For a fixed value $`z`$ of $`x_{j-1}`$, $`p_j(\omega,z+v)=\sum_{g\in Q_j}\omega_gg(z)\,c_gg(v)`$, and $`(\omega_gg(z))_{g\in Q_j}`$ has the same distribution as $`\omega^{(j)}`$. As $`x_{j-1}`$ and $`\omega^{(j)}`$ are independent, (8.5) gives
```math
𝔼\,\mathrm{Re}\,p_j(\omega,x_j)\ge\Bigl(\frac18-\frac1{100}\Bigr)b_jn_j .
```
For $`g\in Q_j`$ we have $`|g(x_s)-g(x_j)|=|g(v_{j+1}+\dots+v_s)-1|\le\sum_{t=j+1}^s|g(v_t)-1|\le\sum_{t>j}2^{j-t}/100\le\frac1{100}`$, because $`v_t\in V_t`$. So $`|p_j(\omega,x_s)-p_j(\omega,x_j)|\le b_jn_j/100`$, and
```math
𝔼\,\sup_{x\in G}\mathrm{Re}\sum_{j=1}^sp_j(\omega,x)\ge\sum_{j=1}^s𝔼\,\mathrm{Re}\,p_j(\omega,x_s)\ge\Bigl(\frac18-\frac2{100}\Bigr)\sum_{j=1}^sb_jn_j\ge\frac1{10}\sum_{j=1}^sb_jn_j .
```
Finally, integrating inside the norm over the variables $`\omega_g`$ with $`g\in A\setminus\bigcup_jQ_j`$ we see that $`ℰ\ge𝔼\|\sum_jp_j(\omega,\cdot)\|_\infty`$. This proves (8.4). □

## 9. A theorem of Rider

The following is Rider's theorem (Sidon in the sense of random signs implies Sidon), for independent random coefficients that are uniformly distributed on $`𝕋`$. The proof is repeated from the first note [N], Section 6; the idea (averaging over *G* and a Riesz product in the auxiliary group) is the well-known one of Drury and Rider.

**Theorem R.** Let $`A\subset\Gamma\setminus\{0\}`$ be finite, $`\varrho\in(0,1]`$ and suppose
```math
\int_{𝕋^A}\Bigl\|\sum_{g\in A}\omega_gc_g\,g\Bigr\|_\infty d\omega\ \ge\ \varrho\sum_{g\in A}|c_g|\qquad\text{for all }(c_g)\inℂ^A.\qquad(9.1)
```
Then $`\sum|c_g|\le4\varrho^{-4}\|\sum c_gg\|_\infty`$ for all $`(c_g)\inℂ^A`$.

*Proof.* Let $`\Omega=𝕋^A`$, $`\omega^m=\prod_g\omega_g^{m_g}`$ for $`m\inℤ^A`$, and for $`F\in C(\Omega\times G)`$ let $`|||F|||=\int_\Omega\sup_{x\in G}|F(\omega,x)|\,d\omega\le\|F\|_\infty`$. Let $`F_g(\omega,x)=\overline{\omega_g}g(x)`$. By (9.1) (and $`\omega\mapsto\overline\omega`$) the functional $`\sum c_gF_g\mapsto\varrho\sum c_g`$ on the span of the $`F_g`$ is bounded by $`|||\cdot|||`$. By the Hahn–Banach theorem there is a linear functional $`L_0`$ on $`C(\Omega\times G)`$ with $`|L_0(F)|\le|||F|||`$ and $`L_0(F_g)=\varrho`$ for $`g\in A`$. For $`t\in G`$ let $`\tau_t(\omega,x)=((g(t)\omega_g)_g,x+t)`$. Then $`|||F\circ\tau_t|||=|||F|||`$, $`F_g\circ\tau_t=F_g`$, and $`t\mapsto F\circ\tau_t`$ is continuous in the uniform norm. So $`L(F)=\int_GL_0(F\circ\tau_t)\,dt`$ satisfies
```math
|L(F)|\le|||F|||,\qquad L(F_g)=\varrho\ (g\in A),\qquad L(F\circ\tau_t)=L(F).
```
Put $`\varphi_\chi(m)=L(\overline{\omega^m}\chi(x))`$ for $`\chi\in\Gamma`$, $`m\inℤ^A`$. Composition with $`\tau_t`$ multiplies $`\overline{\omega^m}\chi(x)`$ by $`(\chi-\sum_gm_gg)(t)`$. Therefore
```math
\varphi_\chi(m)=0\ \text{ unless }\ \sum_gm_gg=\chi;\qquad\varphi_g(e_g)=\varrho\ (g\in A);\qquad\sum_m|\varphi_\chi(m)|^2\le1 .\qquad(9.2)
```
($`e_g`$ is the unit vector. The last inequality follows from $`|\sum_ma_m\varphi_\chi(m)|\le\int_\Omega|\sum_ma_m\overline{\omega^m}|\,d\omega\le(\sum|a_m|^2)^{1/2}`$ for finite sequences $`(a_m)`$.)

Let $`0<\theta\le\frac12`$ and for $`b\in𝕋^A`$ let $`R_b(\omega)=\prod_{g\in A}(1+2\theta\,\mathrm{Re}(b_g\omega_g))\ge0`$, $`\int R_b=1`$, and $`K_b=\frac12(R_b-\mathrm iR_{\mathrm ib})`$, where $`(\mathrm ib)_g=\mathrm ib_g`$. Then $`\|K_b\|_{L^1(\Omega)}\le1`$ and $`K_b=\sum_{m\in\{-1,0,1\}^A}k_b(m)\omega^m`$ with $`k_b(m)=\frac12\theta^{|m|}b^m(1-\mathrm i\cdot\mathrm i^{\sum m_g})`$, $`|m|=\sum|m_g|`$; so
```math
k_b(e_g)=\theta b_g,\qquad k_b(-e_g)=0,\qquad|k_b(m)|\le\theta^2\ \text{ if }|m|\ge2 .
```
*L* is given by a measure φ on $`\Omega\times G`$ with $`\|\varphi\|\le1`$. For $`h\in C(G)`$ put
```math
\lambda_b(h)=\iint h(x+x')\,K_b(\overline{\omega\omega'})\,d\varphi(\omega,x)\,d\varphi(\omega',x').
```
For fixed $`(\omega',x')`$ the inner integral is *L* applied to a function $`F`$ with $`|||F|||\le\|h\|_\infty\|K_b\|_{L^1}`$. So $`|\lambda_b(h)|\le\|h\|_\infty`$. For $`h=g\in A`$ we get $`\lambda_b(g)=\sum_mk_b(m)\varphi_g(m)^2`$. Here only $`m`$ with $`\sum_{g'}m_{g'}g'=g`$ occur. Since $`g\ne0`$, $`m\ne0`$. If $`|m|=1`$, then $`m=e_g`$, or $`m=-e_{g'}`$ with $`g'=-g`$, and in the second case $`k_b(m)=0`$. Hence by (9.2)
```math
|\lambda_b(g)-\theta\varrho^2b_g|\le\theta^2\qquad(g\in A).
```
Given $`(c_g)`$ choose $`b_g\in𝕋`$ with $`b_gc_g=|c_g|`$, and $`\theta=\varrho^2/2`$. Then
```math
\Bigl\|\sum c_gg\Bigr\|_\infty\ge\Bigl|\lambda_b\Bigl(\sum c_gg\Bigr)\Bigr|\ge(\theta\varrho^2-\theta^2)\sum|c_g|=\tfrac14\varrho^4\sum|c_g|.\qquad\square
```

## 10. What this does and does not settle

*Settled.* Theorem 1 answers the tilde problem for all discrete abelian groups. In the book of Graham and McGehee [GM] (Chapter 13, "Unsolved problems", Section 13.8, "Questions on subsets *E* of the integer group"; p. 409 according to [B1]) it is stated for $`\Gamma=ℤ`$: it is not known whether

> "$`A(E)=C_0(E)`$ whenever $`A(E)=\tilde A(E)`$; that is the 'tilde problem' (see Chapter 12). Perhaps $`A(E)=C_0(E)`$ whenever $`A(E)=B_0(E)`$."

Here $`C_0(E)`$ is our $`c_0(E)`$, and $`A(E)=C_0(E)`$ means that *E* is a Sidon set. So the first question has a positive answer, for $`ℤ`$ and for every other Γ. Blei [Bl] had asked the question in 1974 for every discrete abelian group Γ: "Can we have a non-Sidon set $`E\subset\Gamma`$, and $`\tilde A(E)=A(E)`$?" The answer is no. (For countable compact subsets of the real line, with Helson sets in place of Sidon sets, the corresponding question is older; it is due to Katznelson and McGehee [KM1], 1968. It is not treated here.)

*Not settled.* The second question of the quotation is the problem of Pigno and Saeki [PS]: does (S) imply that Λ is a Sidon set? This note does not answer it. For groups of bounded exponent, for example for the dual of the Cantor group, see `NOTE-BOUNDED-EXPONENT.md` in the same folder, where it is proved that (S) implies the Sidon property for all groups of bounded exponent. For $`\Gamma=ℤ`$ and for all other groups with elements of unbounded order the question stays open; we know no solution of it. If all elements of Λ are sums of *r* different elements of one dissociate set, for a fixed *r*, the answer is yes in every group Γ, by a theorem of Bourgain; see [B1] in Section 11. (The spaces $`B_0(\Lambda)`$ and $`\tilde A(\Lambda)`$ can be different, by a result of Katznelson and McGehee (C. R. Acad. Sci. Paris Sér. A 280 (1975), 31–32; not read); a proof for all infinite compact abelian groups is in the book of Host, Méla and Parreau, Astérisque 135–136 (1986), pp. 191–192 (read by one of the auditors); see [N], Section 9. By Theorem 1 the problem of Pigno and Saeki is equivalent to the question whether (S) implies $`B_0(\Lambda)=\tilde A(\Lambda)`$.) By Proposition 9 one would have to improve $`|A|\le C\,q(A)^2`$ in Theorem 2 to $`|A|\le C\,q(A)`$.

The difference between the two problems appears at one place of the proof. In Proposition 8 the set *S* consists of those characters of the spectrum $`S_\delta`$ of the kernel κ on which the coefficients of the test measures σ have to be small, and $`|A|`$ is estimated by a multiple of $`q(A)\log(2+|S|/q(A))`$. Under (T) only those elements of $`S_\delta`$ matter which belong to finitely many translates of $`-\Lambda\cup\{0\}`$. Their number is again controlled by the growth of Λ, and it enters only through its logarithm; this closes the argument. Under (S) all elements of $`S_\delta`$ matter, and for the kernel of Lemma 7 we know only $`|S_\delta|\le\delta^{-2}\exp(C\,q(A))`$, with the constant *C* of Lemma 7 (a).

*The limit of the method for (S).* One could try to replace the kernel of Lemma 7 by a better one. An example in the separate file `NOTE-TILDE-PROBLEM-LIMIT-OF-METHOD.md` shows that a linear estimate for (S) cannot be obtained in this way from Proposition 8 alone: there are Sidon sets, in the dual of the Cantor group, with finite subsets *A* for which the argument of Section 6 gives at best a quadratic estimate, whatever probability measure κ with $`|\hat\kappa|\ge\frac12`$ on at least half of *A* is used. (This is a statement on the method; it does not say that Theorem 2 is sharp.) The proofs above do not use this file.

## 11. Sources, and what is due to others

The following sources were read for this note, at the places indicated.

* [N] The first note on this problem in this collection: `NOTE-SETS-WITH-PROPERTY-S.md` (in the same folder), 30 December 2026. Lemma 1 for (S) is Lemma 1 there, and Theorem R is Theorem R there. The second note, `NOTE-TILDE-PROBLEM.md` (same folder), contains Lemma 1 for (T) (Lemma 1 there) and, with simpler proofs, Theorem 1 for vector spaces over $`𝔽_p`$ (Theorem 1 there) and Corollary 3 (a) (Theorem 2 there).
* [PS] L. Pigno and S. Saeki, *Fourier–Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83–91, Remark (1) on p. 91: "We do not know whether or not property (α) characterizes Sidon sets if G is compact." Property (α) is (S). Quoted after [N]; one of the auditors compared it with pp. 90 and 91 in the scan https://gdz.sub.uni-goettingen.de/id/PPN266833020_0141. The property was introduced in the announcement L. Pigno and S. Saeki, *Measures whose transforms vanish at infinity*, Bull. Amer. Math. Soc. 79 (1973), 800–801, https://doi.org/10.1090/S0002-9904-1973-13323-3, where the sets with (S) are called "Riesz sets of type 0" (read by this auditor in the index of a search engine).
* [B1] J. Bourgain, *Subspaces of $`\ell_N^\infty`$, arithmetical diameter and Sidon sets*, preprint IHES/M/85/11, February 1985 (published in Lecture Notes in Mathematics 1153 (1985), 96–127); the preprint is at https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_85_11/M_85_11_web.pdf. Only the preprint was read, in the text form contained in the index of a search engine, in which the displayed formulas are partly garbled; the file itself was not available to us. The following is taken from there.
  - Section 6: the problem of Pigno and Saeki, and the remark that a positive answer to it would solve the tilde problem. Lemma 6 there is a quantitative form of (S), without proof, with a finite partition of Λ instead of a finite exceptional set.
  - Definition 1 (arithmetical diameter) and Proposition 16: if Λ has (S), then $`\log d(\Lambda_0)\ge\exp(c(\log|\Lambda_0|)^{1/2})`$ for all finite $`\Lambda_0\subset\Lambda`$ with $`|\Lambda_0|`$ large enough. Corollary 3 (c) contains this and improves it to $`c\,|\Lambda_0|^{1/2}`$, for all groups. In the proof he uses that $`\log d(\Lambda_0)`$ is at least of the order $`q(\Lambda_0)`$.
  - Proposition 14, together with Lemma 6 and Drury's theorem on finite unions: if Λ has (S) and *D* is dissociate, then $`\Lambda\cap D^r`$ is a Sidon set for every *r*, where $`D^r`$ is the set of the products (here: of the sums) of *r* elements of *D*. We read this for words with different letters, see [N], Section 8. According to the review Zbl 0565.43006 (see below) this is the partial answer given in the paper of 1984. So Theorem 1 was known for the subsets of $`D^r`$, and there (S) is sufficient. Theorem 2 does not contain this.
  - Three parts of the proof of Theorems 1 and 2 are also steps of his proof of Proposition 16: the duality (here Step 1 of Proposition 8); the convolution with a positive function of integral 1 whose Fourier transform has a small support (Lemma 11 there; here the kernel of Lemma 7, which has few large coefficients); and the replacement of a combination of characters by one with few characters (Lemma 12 there, by Maurey's method, which is explained in Proposition 11 there). Proposition 11 there also contains a comparison of volumes in its simplest form, by an entropy argument for the unit ball of a finite-dimensional space. The comparison of volumes in Step 3 was not found in the sources read; the argument is of the type of Anderson's theorem on symmetric convex sets (T. W. Anderson, Proc. Amer. Math. Soc. 6 (1955), 170–176; not read), with the translations of *G* in place of the reflection at 0.
  - Theorem 4: the equivalence of the Sidon property with the existence of proportional quasi-independent subsets, attributed there to Pisier. Corollary 6 there is Rider's theorem.
* [B2] J. Bourgain, *Sidon sets and Riesz products*, Ann. Inst. Fourier 35 (1985), no. 1, 137–148 (open access, https://doi.org/10.5802/aif.1003). Read: Sections 1 and 2. The theorem in Section 2 is the equivalence of (1) the Sidon property, (2) $`\|\sum a_\gamma\gamma\|_p\le C\sqrt p\,(\sum|a_\gamma|^2)^{1/2}`$ for $`p>1`$, (3) the existence of proportional quasi-independent subsets, and (4) a weighted form of (3). According to this paper (1) $`\Rightarrow`$ (2) is due to Rudin, and (2) $`\Rightarrow`$ (1) and (1) $`\Rightarrow`$ (3) are due to Pisier. So Proposition 9 is known; in [B2] the implication (3) $`\Rightarrow`$ (4) is proved, and (4) $`\Rightarrow`$ (1) is the standard argument with Riesz products. Lemma 1 there is (2) $`\Rightarrow`$ (3); its method (a random subset without long relations, then removal of a relation of maximal length) is used in part (d) of the proof of Lemma 4 above. The proof of Proposition 9 in Section 8 (a chain of neighbourhoods) is different from the one in [B2]; it is a direct version of known lower estimates for random Fourier series, and we do not claim that it is new.
* If Γ is a vector space over a prime field $`𝔽_p`$, Proposition 9 (with a Sidon constant that depends on $`D`$ and *p*) is older than Pisier's theorem. A quasi-independent subset of a subspace of dimension $`d`$ has at most $`d\log_2p`$ elements; so the hypothesis gives $`|A|\le D\log_2p\cdot\dim\mathrm{span}\,A`$, and by the theorem of Rado and Horn $`\Lambda'`$ is a finite union of linearly independent sets. Such sets are Sidon sets, and finite unions of Sidon sets are Sidon sets (Drury 1970). That conversely every Sidon set in $`\Gamma\setminus\{0\}`$ is a finite union of independent sets was proved by M.-P. Malliavin-Brameret and P. Malliavin, C. R. Acad. Sci. Paris 264 (1967), 192–193 (quoted after [B1], Proposition 2; not read). That the Sidon sets of $`(ℤ/pℤ)^{(ℕ)}`$ are characterised by $`|\Lambda\cap W|\le K\dim W`$ for all finite subspaces $`W\ne\{0\}`$ is stated by M. Déchamps-Gondim, *Sur les compacts associés aux ensembles lacunaires, les ensembles de Sidon et quelques problèmes ouverts*, Publ. Math. d'Orsay 84-01 (1984), exposé 7, Section 6, pp. 22–23 (read in the index of a search engine; the volume belongs to the digital library of the mathematics library in Orsay, https://bibliotheque.imo.universite-paris-saclay.fr/bibliotheques-numeriques/publications/seminaires/, which answered with an error on 31 December 2026). See also G. Benke, *Arithmetic structure and lacunary Fourier series*, Proc. Amer. Math. Soc. 34 (1972), 128–132, for groups in which all elements have the same prime order (not read for this note).
* [MV] S. Mendelson and R. Vershynin, *Entropy and the combinatorial dimension*, arXiv:math/0203275v3, 25 September 2002; published in Invent. Math. 152 (2003), 37–55. Read: Section 1 and the proof of Theorem 1 in Section 2 of the arXiv version. Lemma 2 above is a variant of Lemma 5 there, Lemma 3 of Propositions 8 and 10 there, and the sampling is Lemma 13 there.
* L. Rodríguez-Piazza, *Caractérisation des ensembles $`p`$-Sidon p.s.*, C. R. Acad. Sci. Paris Sér. I 305 (1987), 237–240; not read, quoted after P. Lefèvre, D. Li, H. Queffélec, L. Rodríguez-Piazza, *Thin sets of integers in harmonic analysis and $`p`$-stable random Fourier series*, arXiv:0902.2625v1, Theorem 3.4. There is an absolute constant $`K`$ such that the mean value of $`\|\sum_{\gamma\in A}c_\gamma Z_\gamma\gamma\|_\infty`$ is at most $`(K\,q(A)\sum_{\gamma\in A}|c_\gamma|^2)^{1/2}`$ for every finite nonempty set $`A\subset\Gamma\setminus\{0\}`$ and all complex $`c_\gamma`$, where the $`Z_\gamma`$ are independent standard complex Gaussian variables. With Sudakov's inequality this gives Proposition 5, even with $`H(\eta)=C\eta^{-2}`$. In the proof of Theorem 3.5 there, which extends the theorem to $`p`$-stable variables, a function $`P`$ with $`\|P\|_1=1`$, $`\hat P\ge1/(4e)`$ on $`A`$ and $`\log_2\|P\|_\infty\le5e\,q(A)`$ is used (p. 13, quoted from the thesis of L. Rodríguez-Piazza, Sevilla 1991, Lema 1.2); it is a relative of the kernel of Lemma 7. We do not use this theorem. For equal coefficients it is proved in `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md` (same folder), Theorem 2 and Lemma 2.1 (b).
* [GM] C. C. Graham and O. C. McGehee, *Essays in commutative harmonic analysis*, Springer 1979. Read: Chapter 13 (https://doi.org/10.1007/978-1-4612-9976-9_13), as text in the index of a search engine (the tilde sign and some formulas are lost there, and the quotation above is restored from the context), the table of contents, and the abstract of Chapter 12, "Tilde Algebras" (pp. 362–401), on the publisher's page, https://doi.org/10.1007/978-1-4612-9976-9_12. The abstract contains the definition of $`\tilde A(E)`$ for closed subsets *E* of a locally compact abelian group: the class of all $`f\in C_0(E)`$ for which $`\sup\{|\langle f,\mu\rangle|/\|\mu\|_{PM}:0\ne\mu\in M(E)\}`$ is finite. If the group is discrete, then $`M(E)=\ell^1(E)`$ and $`\|\mu\|_{PM}`$ is the supremum norm of $`\sum_\gamma\mu(\{\gamma\})\gamma`$ on *G*; by continuity it is enough to consider finite sums, and this is definition (i) in Section 1. The text of Chapter 12 was not available to us, in particular not Section 12.2, which has the title "Subsets of Discrete Groups". According to Ramsey's manuscript (see below) the sets with $`A(E)=\tilde A(E)`$ are "those sets for which $`A(E)=B(E)\cap c_0(E)`$ [4, p. 364]", where [4] is [GM] and $`B(E)=\{\hat\mu|_E:\mu\in M(G)\}`$; this is property (T).
* [KM1] Y. Katznelson and C. McGehee, *Measures and pseudomeasures on compact subsets of the line*, Math. Scand. 23 (1968), 57–68 (open access, https://doi.org/10.7146/math.scand.a-10897). Read: Section 1, Theorem I and Section 5. For compact sets $`E\subsetℝ`$ the space $`\tilde A(E)`$ is introduced there by duality (there it is denoted by $`B(E)`$; this is not the space $`B(E)`$ of the item [GM]), and the authors ask for which sets $`A(E)=\tilde A(E)`$. They prove that $`A(E)\ne\tilde A(E)`$ if *E* is countable, has only finitely many accumulation points and is not a Helson set, and they ask whether this holds for all countable sets that are not Helson sets.
* [KM2] Y. Katznelson and C. McGehee, *Some Banach algebras associated with quotients of* $`L^1(R)`$, Indiana Univ. Math. J. 21 (1971/72), 419–436. Read: the introduction, with the definition of the same space by uniform limits of bounded sequences.
* [Bl] R. C. Blei, *Some thin sets in discrete abelian groups*, Trans. Amer. Math. Soc. 193 (1974), 55–65, https://doi.org/10.1090/S0002-9947-1974-0340980-5. Read: the abstract and the introduction, in the index of a search engine. The definition $`\tilde A(E)=c_0(E)\cap B(E)`$, with $`B(E)=\{\hat\mu|_E:\mu\in M(G)\}`$, and the question quoted in Section 10 are there. Let $`𝒫`$ be the class of all $`F\subset\Gamma`$ such that $`(\Delta+F)\cap F`$ is finite for every finite $`\Delta\subset\Gamma\setminus\{0\}`$. Blei proves that *E* is a Sidon set if all its subsets in the class $`𝒫`$ are Sidon sets (Theorem A (i) there, for metrizable *G*; the general case follows, because a set that is not a Sidon set contains a countable subset that is not a Sidon set), and that a set $`E\in𝒫`$ with $`\tilde A(E)=A(E)`$ is a Sidon set. So Theorem 1 for $`\Lambda\in𝒫`$ is due to Blei, and also the following hereditary form for all discrete abelian groups: if every subset of Λ has (T), then Λ is a Sidon set. (That (T) is inherited by subsets is not obvious from the definition; so Theorem 1 does not follow from these two statements.)
* L. T. Ramsey, *Comparisons of Sidon and $`I_0`$ sets*, manuscript, 23 May 1995, https://www.math.hawaii.edu/~ramsey/grow1pub.pdf (published in Colloq. Math. 70 (1996), 103–132, https://doi.org/10.4064/cm-70-1-103-132): "Whether $`A=\tilde A`$ sets are $`F_\sigma`$ in $`2^\Gamma`$ is not known. Equally unknown is the status of sets *E* such that $`A(E)=B_0(E)`$." He adds: "If it could be proved that they are not $`F_\sigma`$ in $`2^\Gamma`$, then questions (1) and (1$`'`$) of [4, p. 369] would have negative answers"; here [4] is [GM]. By Proposition 3 there the class of Sidon sets is an $`F_\sigma`$ in $`2^\Gamma`$. So by Theorem 1 the class of sets with (T) is an $`F_\sigma`$, too. We have found no later source on the tilde problem, but the search was limited to open sources; the Open Problem Index (p. 249) of the book of C. C. Graham and K. E. Hare, *Interpolation and Sidon Sets for Compact Groups* (Springer 2013), lists neither the tilde problem nor the problem of Pigno and Saeki; the main text of the book was not available to us.
* S. Hartman, review Zbl 0565.43006 (zbMATH Open) of J. Bourgain, *Some properties of sets satisfying* $`A(E)=B_0(E)`$, Bull. Soc. Math. Belg. Sér. B 36 (1984), 171–191. According to the review the paper contains the estimate $`d(F)\ge\exp\exp c(\log|F|)^{1/2}`$ for finite subsets $`F`$, of sufficiently large cardinality, of sets with (S), if *G* is of bounded order; it adds: "The author claims that, with some irrelevant complication, the proof works also for $`G=𝕋`$." This is the estimate of Proposition 16 of [B1], and Corollary 3 (c) improves it for all groups. The paper itself was not available to us.
* Review Zbl 0625.43006 (zbMATH Open) of J. Bourgain, *A density condition for analyticity of the restriction algebra*, Lecture Notes in Mathematics 1267 (1987), 151–156. According to the review he proves for groups *G* of bounded order: either only analytic functions operate on $`A(\Lambda)`$, or there is $`c>0`$ such that every subset of Λ with $`n\ge2`$ elements contains a dissociate set with at least $`n^c`$ elements. Theorem 2 is a statement of a similar kind (with $`c\,n^{1/2}`$) under the different hypothesis (S), for all *G*. A. Uyar, *The Sidon–analyticity dichotomy on the integers*, preprint, 28 December 2026, https://doi.org/10.5281/zenodo.25705883 (not refereed; see P059 in this collection), treats the dichotomy problem for subsets of ℤ. It does not mention the tilde problem or (S); one of the auditors read its statements and saw no way to deduce one result from the other.
* Used as well known: the minimax theorem of Sion, the inequalities of Hoeffding, McDiarmid and Khinchine, symmetrisation, Maurey's empirical method, the Brunn–Minkowski inequality and the Hahn–Banach theorem.
* Theorems that are proved above and due to others; the papers were not read: M.-C. Chang, *A polynomial bound in Freiman's theorem*, Duke Math. J. 113 (2002), 399–419, for Lemma 7 (d) with $`\psi=0`$; D. Rider, *Randomly continuous functions and Sidon sets*, Duke Math. J. 42 (1975), 759–764, for Theorem R; S. W. Drury, *Sur les ensembles de Sidon*, C. R. Acad. Sci. Paris 271 (1970), 162–163, for the method of its proof; G. Pisier, *De nouvelles caractérisations des ensembles de Sidon*, Adv. in Math. Suppl. Stud. 7B (1981), 685–726, for Proposition 9. The criterion, in both directions, is Theorem 2 on p. 89 of G. Pisier, *Arithmetic characterizations of Sidon sets*, Bull. Amer. Math. Soc. (N.S.) 8 (1983), 87–89, https://doi.org/10.1090/S0273-0979-1983-15092-9; the direction that is used here is derived there from Theorem 2.3 of the paper of 1981 (read by one of the auditors). An open source for Pisier's proof and for Theorem R in the form used here is the thesis of X. Yang, *Sidon and Kronecker-like sets in compact abelian groups*, University of Waterloo, 2019, https://hdl.handle.net/10012/14746 (Section 2.3 and Theorem 2.2.19; read by one of the auditors in the index of a search engine).

No computer calculation is used in the proofs.
