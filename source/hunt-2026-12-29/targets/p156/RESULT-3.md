*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` ([R1]) and `RESULT-2.md` ([R2]) in this folder; the sha256 values of [R1] and [R2] in the text belong to the versions before editorial corrections. Two other AI agents, who had no part in writing it, audited it: `AUDIT-RESULT-3-A.md` (Sections 0 to 4, with a second proof of the main part of Proposition KZ) and `AUDIT-RESULT-3-B.md` (Sections 5 to 11). They found no error in the proofs. Their remarks, on one lower bound for N₀, on the wording and on credits to the literature, are made in this version. It is not refereed, and no human has checked it. sha256 of the version that was audited: bb96d9aac3db02c5329fbf13d7555ceaa4204f158807380a11fe6305f8cbc5cb.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# P156, third part. The operators on ℤ<sup>2</sup> with two phases (the model of Bourgain, Goldstein and Schlag, Acta Math. 188 (2002))

[R1] denotes the first part, `RESULT.md` (sha256 `fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434`), [R2] the second part, `RESULT-2.md` (sha256 `dcb4515d82daebd112c6230e90d5aa9329ff699a9c55d1866a377d3e66565293`). In [R2] the lattice is ℤ. The present text treats a lattice with two dimensions. Lemmas of [R2] which concern functions and algebraic curves only are quoted with their full statements, and their proofs are not repeated. Everything that concerns the operators or the counting of integer points is proved here. A list is in 0.5.

## 0. Results

### 0.1 Setting

𝕋 = ℝ/ℤ, ‖t‖ is the distance of t ∈ ℝ to ℤ. Let ω<sub>1</sub>, ω<sub>2</sub> ∈ ℝ and
```math
T^n(x,y)=(x+n_1\omega_1,\;y+n_2\omega_2),\qquad n=(n_1,n_2)\inℤ^2,\ (x,y)\in𝕋^2 .\qquad(0.1)
```
We assume

* **(T)** there are c<sub>ω</sub> ∈ (0,½] and A ≥ 1 with $`\|k\omega_i\|\ge c_\omega|k|^{-A}`$ for i = 1, 2 and all integers k ≠ 0.

Every A is allowed, and there is no condition on the pair (ω<sub>1</sub> = ω<sub>2</sub> is allowed). Let v: 𝕋<sup>2</sup> → ℝ be real analytic and not constant, λ > 0, and
```math
(H(z)\psi)(n)=\sum_{|m_1-n_1|+|m_2-n_2|=1}\psi(m)+\lambda v(T^nz)\,\psi(n)\quad\text{on }\ell^2(ℤ^2),\qquad z\in𝕋^2 .
```
H<sub>Λ</sub>(z) is the restriction to a finite set Λ ⊂ ℤ<sup>2</sup> (Dirichlet conditions). For every z the normalized counting measures of the eigenvalues of $`H_{[0,L)^2}(z)`$ converge weakly, as L → ∞, to a probability measure 𝗇 which does not depend on z (see 10.2). The integrated density of states (IDS) is $`k(E)=𝗇((-\infty,E])`$.

### 0.2 The hypothesis on v

It is the same as in [R2, 0.2]. The function v is extended to a holomorphic function on a neighbourhood of ℝ<sup>2</sup> in ℂ<sup>2</sup>, and 𝒪<sub>z<sub>\*</sub></sub> is the ring of convergent power series at z<sub>\*</sub> in two complex variables.

**Definition.** *v is algebraic at the level e ∈ ℝ if there are a point z<sub>\*</sub> ∈ ℝ<sup>2</sup> with v(z<sub>\*</sub>) = e and a nonconstant polynomial Q ∈ ℂ[x,y] such that the germs of v−e and Q at z<sub>\*</sub> have a common factor in 𝒪<sub>z<sub>\*</sub></sub> which is not a unit. Otherwise v is non-algebraic at the level e. v satisfies* **(H)** *if it is non-algebraic at every level e ∈ ℝ.*

By [R2, Proposition 1] we have: *(i) a nonconstant trigonometric polynomial v is non-algebraic at the level e if and only if {v = e} ⊂ ℝ<sup>2</sup> contains no segment of positive length; (iii) if a nonconstant real analytic v on 𝕋<sup>2</sup> is not of the form u(ax + b y) with (a,b) ∈ ℤ<sup>2</sup> and a function u on 𝕋, then {v = e} contains a segment for finitely many e only.*

*Example.* $`v=\cos2\pi x+a\cos2\pi y+b\cos2\pi(x+y)`$ with ab ≠ 0 and pairwise different numbers 1, |a|, |b| is not constant on any segment, so it satisfies (H). Indeed, by [R2, Proposition 1(ii)] it suffices to consider lines $`\{(x_0+pt,y_0+qt)\}`$ with (p,q) ∈ ℤ<sup>2</sup> primitive. On such a line the three terms are functions of t with the frequencies $`|p|,|q|,|p+q|`$ and the amplitudes 1, |a|, |b|. If v is constant on the line, then the terms with any given frequency ≠ 0 must cancel each other; so no nonzero frequency occurs only once. If p, q, p+q ≠ 0, this forces $`|p|=|q|=|p+q|`$, which is impossible. If one of the three numbers is 0, then the other two frequencies are equal, and the amplitudes of these two terms would have to be equal, which is excluded. (v = f(x)+g(y) is not an interesting example here: then H(z) is the sum of two commuting operators, each of which acts in one coordinate only.)

### 0.3 Theorems

**Theorem 1Z.** *Let v: 𝕋<sup>2</sup> → ℝ be real analytic and not constant, let ω<sub>1</sub>, ω<sub>2</sub> satisfy (T), and let 𝒦 ⊂ ℝ be a compact set such that v is non-algebraic at every level e ∈ 𝒦. For every ε > 0 there is $`\lambda_0=\lambda_0(v,A,c_\omega,𝒦,\varepsilon)`$ such that for every λ ≥ λ<sub>0</sub> there is $`C=C(v,A,c_\omega,𝒦,\varepsilon,\lambda)`$ with*
```math
|k(E)-k(E')|\le C\exp\Big(-\Big(\log\frac1{|E-E'|}\Big)^{1-\varepsilon}\Big)\qquad\text{for all }E\in\lambda𝒦,\ E'\inℝ,\ 0<|E-E'|\le\tfrac12 .
```
*If v satisfies (H), then this holds for all E, E′ ∈ ℝ with $`0<|E-E'|\le\frac12`$, with $`\lambda_0=\lambda_0(v,A,c_\omega,\varepsilon)`$.*

**Corollary Z.** *Let v be a nonconstant real trigonometric polynomial on 𝕋<sup>2</sup> and let ω<sub>1</sub>, ω<sub>2</sub> satisfy (T).*

*(1) If v is not constant on any segment, then for every ε > 0 and $`\lambda\ge\lambda_0(v,A,c_\omega,\varepsilon)`$ the IDS has the modulus of continuity $`C\exp(-(\log\frac1h)^{1-\varepsilon})`$ on ℝ.*

*(2) If v is not of the form u(ax + b y), (a,b) ∈ ℤ<sup>2</sup>, then there is a finite set {e<sub>1</sub>,…,e<sub>J</sub>}, depending on v only, such that for all ε, ϱ > 0 and $`\lambda\ge\lambda_0(v,A,c_\omega,\varepsilon,\varrho)`$ the same modulus, with $`C=C(v,A,c_\omega,\varepsilon,\varrho,\lambda)`$, holds at all energies E = λe with $`\min_i|e-e_i|\ge\varrho`$ (for these E and all E′ ∈ ℝ, $`h=|E-E'|\le\frac12`$).*

For v that is not of the form f(x)+g(y) the best exponent known before is, as far as I know, 1/16−ε, for almost every (ω<sub>1</sub>,ω<sub>2</sub>), if v is not constant on any line segment (Liu; see 11.3). For trigonometric polynomials this hypothesis is the same as (H); for general real analytic v it is weaker than (H).

**Theorem 2Z.** *In the situation of Theorem 1Z, for λ ≥ λ<sub>0</sub> and all $`N\ge N_0(v,A,c_\omega,𝒦,\varepsilon)`$, uniformly in y ∈ 𝕋 and in E ∈ λ𝒦 ("good" is defined in 3.2):*

* *(large deviations) $`\mathrm{mes}\{x\in𝕋:\text{the box }[0,N)^2\text{ is not }(N,\tfrac14)\text{-good at }(x,y)\}\le\lambda^{-N^{1-\varepsilon}}`$;*
* *(counting) for every z ∈ 𝕋<sup>2</sup> at most N<sup>ε</sup> of the boxes j+[0,D)<sup>2</sup>, $`j\in[0,N]^2\capℤ^2`$, with $`D=D(N)=O((\log N)^6)`$, are not (D,1)-good at z.*

### 0.4 Idea of the proof

The scheme is that of [R1] and [R2]: at most N<sup>ε′</sup> bad boxes of polylogarithmic size in **every** box of size N give a large deviation estimate with an exponent 1−O(ε′) (Schur complement and an estimate of Cartan type in one variable), and the modulus of continuity follows; the bound for the number of bad boxes comes from the fact that no piece of the curve of bad points is close to an algebraic curve of bounded degree; and this fact is carried from scale to scale by the extension lemma (Proposition CZ), starting from the level curves of v (Lemma 13). Two things are different on ℤ<sup>2</sup>.

*Counting (Section 4).* T<sup>j</sup> z minus an integer vector is an affine function of the integer point $`a_j=(j_1,m_j,j_2,l_j)\inℤ^4`$. If many points T<sup>j</sup> z, j ∈ [0,N]<sup>2</sup>, lie near a curve x = ξ(s), s = y, then the points a<sub>j</sub> lie near a *three*-dimensional set, with the parameters j<sub>1</sub>, j<sub>2</sub>, s. We show in three steps that they lie on one, two and three "independent" hypersurfaces of bounded degree, so that the points T<sup>j</sup> z lie on an algebraic curve of bounded degree. The parametrizations of surfaces of high degree which one would expect here are avoided: for fixed s all functions in question are polynomials in $`j_1/N,j_2/N`$ of bounded degree, and it suffices to expand the determinants in the single variable s (Lemma 15Z).

*Regions (Section 1).* On ℤ the sets to be considered are intervals. On ℤ<sup>2</sup> a neighbourhood of the bad boxes can have a complicated shape. We fix a grid of mesh N<sup>1−4ε′</sup> in [0,N)<sup>2</sup> and use all unions of its cells. There are at most $`2^{N^{8\varepsilon'}}`$ of them, which is negligible. Locally, at a smaller scale D, such a union looks like a box that is cut by at most one vertical and one horizontal line; so it is again a union of cells of the grid of the scale D, if the box is placed suitably (Lemma L). This replaces the "elementary regions" of Bourgain, Goldstein and Schlag.

### 0.5 List of the parts: quoted, changed, new

| Here | In [R2] | Status |
|---|---|---|
| Section 1: regions, Lemma L | – (intervals) | **new** |
| Lemmas 1Z, 2Z | Lemmas 1, 2 | changed: regions in ℤ<sup>2</sup>, the walk in Lemma 2Z is projected to one coordinate |
| Lemmas 3Z, 4Z, 7Z | Lemmas 3, 4, 7 | changed: constants only |
| Lemmas 5, 8, 13, 14 | the same | quoted with statements (Section 2) |
| Lemma 14b, Lemma 15Z | (Lemmas 14, 15) | **new** |
| Proposition KZ, Lemma 16Z | Proposition K, Lemma 16 | **new** (Lemma 16Z: as Lemma 16) |
| Lemma 9Z | Lemma 9 | changed: Proposition KZ in place of K |
| Lemma 10Z, Proposition AZ | Lemma 10, Proposition A | changed: regions |
| Lemmas 11Z, 12Z, Proposition BZ | Lemmas 11, 12, Proposition B | changed: regions |
| Propositions CZ, DZ | Propositions C, D | changed: regions; T<sup>w</sup> is a translation, which makes Step 6 simpler |
| Proposition EZ | Proposition E | changed: Proposition KZ is applied to each region separately |
| Proposition FZ | Proposition F | unchanged |
| Lemma 17Z, end of the proof | Lemma 17, 10.2 | changed: boundary terms on ℤ<sup>2</sup> |

The letter Z marks the versions for ℤ<sup>2</sup>.

### 0.6 Conventions

log is the natural logarithm, λ ≥ e, and exponentials are written in base λ. For n ∈ ℤ<sup>2</sup> (or ℝ<sup>2</sup>) $`|n|=\max(|n_1|,|n_2|)`$; dist and diam in ℤ<sup>2</sup> refer to this norm. q ∼ q′ means that q, q′ ∈ ℤ<sup>2</sup> are neighbours: $`|q_1-q_1'|+|q_2-q_2'|=1`$. For a ≤ b in ℤ we write [a,b) for [a,b)∩ℤ if a subset of ℤ or ℤ<sup>2</sup> is meant; a *box* of side N is a set w+[0,N)<sup>2</sup>, w ∈ ℤ<sup>2</sup>. Δ is the hopping term, ‖Δ‖ ≤ 4. |Λ| is the number of elements of a finite set, |ℰ| is also the Lebesgue measure of ℰ ⊂ ℝ.

$`e_0=\|v\|_\infty+1`$; energies are E = λe with e ∈ 𝒦, and we assume $`𝒦\subset[-e_0,e_0]`$ (energies with |e| > e<sub>0</sub> are trivial, see 10.2). **All statements are uniform in e ∈ 𝒦.** Let ρ<sub>v</sub> > 0 be such that v is holomorphic on a neighbourhood of $`\{|\mathrm{Im}\,x|\le\rho_v,|\mathrm{Im}\,y|\le\rho_v\}/ℤ^2`$, and $`C_v:=\max(1,\sup(|v|+|\partial_xv|+|\partial_yv|))`$, the supremum over this set. For z = (x,y) ∈ ℂ<sup>2</sup> put |z| = |x|+|y|; T<sup>n</sup> z and H<sub>Λ</sub>(z) are defined by the same formulas for $`|\mathrm{Im}\,x|,|\mathrm{Im}\,y|\le\rho_v`$. (All complex points used below satisfy $`|\mathrm{Im}\,x|,|\mathrm{Im}\,y|\le\frac12\min(\rho_v,\rho_1)`$ with ρ<sub>1</sub> from Lemma 8.) ‖·‖ is the operator norm, ‖·‖<sub>2</sub> the Hilbert–Schmidt norm. $`G_\Lambda(z)=(H_\Lambda(z)-E)^{-1}`$; if E ∈ spec H<sub>Λ</sub>(z) we write $`\|G_\Lambda(z)\|=\|G_\Lambda(z)\|_2=\infty`$. For a polynomial Q ∈ ℂ[y,x] and $`z_0=(x_0,y_0)\inℂ^2`$, ‖Q‖<sub>z<sub>0</sub></sub> is the maximal modulus of the coefficients of $`Q(y_0+Y,x_0+X)`$ as a polynomial in (Y,X).

C, c denote positive constants that depend only on v, A, c<sub>ω</sub>, 𝒦, ε (and on the integers d<sub>1</sub>, d<sub>2</sub>, d, … below, which are functions of ε); they may change from line to line. "N large", "q large", "λ large" mean: larger than such a constant. They never depend on e, z, or on the scale under consideration, except in Section 8, where this is said.

## 1. Regions and linear algebra on ℤ<sup>2</sup>

### 1.1 Grids and regions [new]

Fix $`\varepsilon'\in(0,\frac1{120}]`$ (it is chosen in 3.1) and put $`g_N=\lceil N^{1-4\varepsilon'}\rceil`$ for integers N ≥ 2. For every N ≥ 2 fix integers
```math
0=t_0< t_1<\dots< t_k=N\quad\text{with}\quad g_N\le t_{i+1}-t_i\le2g_N,\qquad\text{so } k\le N/g_N\le N^{4\varepsilon'}
```
(write N = kg<sub>N</sub>+r, 0 ≤ r < g<sub>N</sub>; take k−1 intervals of length g<sub>N</sub> and one of length g<sub>N</sub>+r). The k<sup>2</sup> sets $`[t_i,t_{i+1})\times[t_j,t_{j+1})\subsetℤ^2`$ are called *N-cells*. ℛ<sub>N</sub> is the family of all nonempty unions of N-cells. So [0,N)<sup>2</sup> ∈ ℛ<sub>N</sub> and
```math
|ℛ_N|\le2^{N^{8\varepsilon'}}.\qquad(1.1)
```

A finite set Λ ⊂ ℤ<sup>2</sup> is called *g-granular* if there are integers a<sub>0</sub> < … < a<sub>μ</sub> and $`a_0'<\dots<a'_{\mu'}`$ with $`a_{i+1}-a_i\ge g`$, $`a'_{j+1}-a'_j\ge g`$ such that Λ is a union of sets $`[a_i,a_{i+1})\times[a_j',a_{j+1}')`$. The elements of ℛ<sub>N</sub> are g<sub>N</sub>-granular.

For Q ⊂ Λ ⊂ ℤ<sup>2</sup> let ∂<sub>Λ</sub> Q be the set of the *boundary pairs* of Q in Λ, i.e. of all (q,q′) with q ∈ Q, q′ ∈ Λ∖Q, q ∼ q′. Clearly |∂<sub>Λ</sub> Q| ≤ 4|Q|.

**Lemma L (local structure).** *Let D ≥ 4 with 8g<sub>D</sub> ≤ D, and let Λ ⊂ ℤ<sup>2</sup> be g-granular with g ≥ 2D. For every m ∈ Λ there are w ∈ ℤ<sup>2</sup> and Λ″ ∈ ℛ<sub>D</sub> such that m ∈ w+[0,D)<sup>2</sup> and the set*
```math
Q:=\Lambda\cap(w+[0,D)^2)
```
*is equal to w+Λ″. We have m ∈ Q, |∂<sub>Λ</sub> Q| ≤ 4D, and |m−q| ≥ D/4 for all (q,q′) ∈ ∂<sub>Λ</sub> Q.*

*Proof.* Let Λ be a union of cells of the grid (a<sub>i</sub>), (a<sub>j</sub>′). Let h = ⌊D/2⌋, and let $`0=t_0<\dots<t_k=D`$ be the grid of the scale D. We choose w<sub>1</sub>. The interval $`[m_1-h,m_1-h+D)`$ contains at most one of the numbers a<sub>i</sub>. If it contains none, let w<sub>1</sub> = m<sub>1</sub>−h. If it contains a<sub>i</sub>, then $`0\le a_i-(m_1-h)<D`$; let t<sub>j</sub> be the largest of the numbers t<sub>0</sub>, …, t<sub>k</sub> with $`t_j\le a_i-(m_1-h)`$ (so j < k), and let $`w_1=a_i-t_j`$. Then $`0\le w_1-(m_1-h)<2g_D`$. In both cases
```math
\tfrac D4\le h-2g_D+1\le m_1-w_1\le h,\qquad(w_1+D-1)-m_1\ge D-1-h\ge\tfrac D4,\qquad(1.2)
```
because $`h\ge\frac{D-1}2`$ and 2g<sub>D</sub> ≤ D/4. In particular $`m_1\in I_1:=[w_1,w_1+D)`$. In the first case I<sub>1</sub> contains none of the a<sub>i</sub>. In the second case $`a_i=w_1+t_j\in I_1`$, and no other a<sub>i′</sub> lies in I<sub>1</sub>, because $`|a_{i'}-a_i|\ge2D`$; here I<sub>1</sub> is the union of w<sub>1</sub>+[0,t<sub>j</sub>) (empty if j = 0) and w<sub>1</sub>+[t<sub>j</sub>,D). So in both cases I<sub>1</sub> is the union of at most two intervals, each of which is contained in one of the intervals (−∞,a<sub>0</sub>), $`[a_i,a_{i+1})`$, [a<sub>μ</sub>,∞), and each of which is w<sub>1</sub> plus a union of intervals $`[t_i,t_{i+1})`$. Choose w<sub>2</sub> in the same way for the second coordinate. Then the box w+[0,D)<sup>2</sup> is the union of at most four rectangles, each of which is w plus a union of D-cells and is contained in Λ or disjoint from Λ. So Q = w+Λ″ with Λ″ ∈ ℛ<sub>D</sub> (Q ≠ ∅ as m ∈ Q). If (q,q′) ∈ ∂<sub>Λ</sub> Q, then q′ ∉ w+[0,D)<sup>2</sup>; so q lies in the first or last column or row of the box, there are at most 4D such pairs, and $`|m-q|\ge\frac D4`$ by (1.2). □

**Lemma L′ (envelopes).** *Let Λ′ ∈ ℛ<sub>N</sub>, and let V ⊂ Λ′ be contained in the union of K N-cells. There are pairwise disjoint sets $`U_1,\dots,U_p\inℛ_N`$, U<sub>i</sub> ⊂ Λ′ (p ≥ 0), such that U<sub>1</sub>∪…∪U<sub>p</sub> contains V and all N-cells in Λ′ which have distance ≤ g<sub>N</sub> from V, dist(q′,V) > g<sub>N</sub> for all $`(q,q')\in\partial_{\Lambda'}U_i`$, i ≤ p, and $`\sum_i(\mathrm{diam}\,U_i+2)\le36Kg_N`$.*

*Proof.* Let 𝒲 be the set of all N-cells which are contained in Λ′ and have distance ≤ g<sub>N</sub> from V. Two cells are called adjacent if they contain points q, q′ with q ∼ q′; let U<sub>1</sub>, …, U<sub>p</sub> be the unions of the connected components of the graph defined in this way on 𝒲. If $`(q,q')\in\partial_{\Lambda'}U_i`$, then the cell of q′ is contained in Λ′ and does not belong to 𝒲 (otherwise it would be adjacent to a cell in U<sub>i</sub> and lie in the same component); so dist(q′,V) > g<sub>N</sub>. If $`m_1\in[t_i,t_{i+1})`$, then an interval $`[t_{i'},t_{i'+1})`$ with distance ≤ g<sub>N</sub> from m<sub>1</sub> has |i′−i| ≤ 1, because $`t_{i+2}-m_1>t_{i+2}-t_{i+1}\ge g_N`$ and $`m_1-(t_{i-1}-1)>t_i-t_{i-1}\ge g_N`$. So |𝒲| ≤ 9K. The diameter of a cell is ≤ 2g<sub>N</sub>−1, so a component with ν cells has diameter $`\le\nu(2g_N-1)+(\nu-1)`$, and $`\mathrm{diam}\,U_i+2\le\nu(2g_N+2)\le4\nu g_N`$. □

*Small cells.* If 2D ≤ g<sub>N</sub>, we divide each of the intervals $`[t_i,t_{i+1})`$ of the grid of the scale N into intervals of lengths in [2D,4D] (once and for all, for every pair (N,D)). The products of two of these intervals are called *small cells*. Every union of small cells is 2D-granular. A box of side D meets at most four small cells, and a small cell has at most 16D<sup>2</sup> elements.

### 1.2 Resolvent identities

If Q ⊂ Λ are finite subsets of ℤ<sup>2</sup>, E ∉ spec H<sub>Q</sub> and (H<sub>Λ</sub>−E)ψ = f on Λ, then $`(H_Q-E)(\psi|_Q)=f|_Q-\sum_{(q,q')\in\partial_\Lambda Q}\psi(q')\delta_q`$, so
```math
\psi(m)=\sum_{n\in Q}G_Q(m,n)f(n)-\sum_{(q,q')\in\partial_\Lambda Q}G_Q(m,q)\psi(q')\qquad(m\in Q).\qquad(1.3)
```

**Lemma 1Z** [changed: R2, Lemma 1]**.** *Let β ∈ (0,1), γ ≥ ¼, D ≥ 4 with $`16De^{-D/16}\le1`$, and let Λ ⊂ ℤ<sup>2</sup> be finite. Suppose that every m ∈ Λ lies in a set Q ⊂ Λ with |∂<sub>Λ</sub> Q| ≤ 4D, $`\|G_Q\|\le2\lambda^{D^\beta}`$, and $`|m-q|\ge\frac D4`$, $`|G_Q(m,q)|\le2\lambda^{-\gamma|m-q|}`$ for all (q,q′) ∈ ∂<sub>Λ</sub> Q. Then E ∉ spec H<sub>Λ</sub> and $`\|G_\Lambda\|\le4|\Lambda|\lambda^{D^\beta}`$.*

*Proof.* Let (H<sub>Λ</sub>−E)ψ = f with f = 0 or f = δ<sub>n</sub>. By (1.3), $`|\psi(m)|\le2\lambda^{D^\beta}\|f\|_\infty+4D\cdot2\lambda^{-D/16}\|\psi\|_\infty\le2\lambda^{D^\beta}\|f\|_\infty+\frac12\|\psi\|_\infty`$. So $`\|\psi\|_\infty\le4\lambda^{D^\beta}\|f\|_\infty`$. With f = 0 this gives invertibility, with f = δ<sub>n</sub> it gives $`|G_\Lambda(m,n)|\le4\lambda^{D^\beta}`$, and $`\|G_\Lambda\|\le|\Lambda|\max|G_\Lambda(m,n)|`$. □

**Lemma 2Z (decay)** [changed: R2, Lemma 2]**.** *Let V ⊂ Λ ⊂ ℤ<sup>2</sup> be finite sets, $`U_1,\dots,U_p\subset\Lambda`$ pairwise disjoint (p ≥ 0), 1 ≤ D < ℓ, γ′ ∈ (0,1], h ≥ 1, $`\vartheta:=\frac h{\ell-D}<\gamma'`$. Assume*

*(i) for every m ∈ Λ with dist(m,V) ≥ D (for every m ∈ Λ if V = ∅; dist(·,∅) = ∞) there is Q ⊂ Λ with m ∈ Q, diam Q < D, E ∉ spec H<sub>Q</sub> and $`|\partial_\Lambda Q|\,|G_Q(m,q)|\le\lambda^{-\gamma'|m-q'|}`$ for all (q,q′) ∈ ∂<sub>Λ</sub> Q;*

*(ii) every m ∈ Λ with dist(m,V) < D lies in one of the U<sub>i</sub>; dist(q′,V) > ℓ for all $`(q,q')\in\partial_\Lambda U_i`$, i ≤ p; and $`4|U_i|\,\|G_{U_i}\|\le\lambda^h`$, ‖G<sub>Λ</sub>‖ ≤ λ<sup>h</sup>.*

*Then for all m, n ∈ Λ*
```math
|G_\Lambda(m,n)|\le\lambda^{-(\gamma'-\vartheta)|m-n|+𝒮+D+2h},\qquad𝒮:=\sum_{i\le p}(\mathrm{diam}\,U_i+2).
```

*Proof.* Fix n and put $`u(m)=|G_\Lambda(m,n)|\le\lambda^h`$. Let dist(m,V) ≥ D (or V = ∅) and n ∉ Q = Q(m). Then (1.3) with f = δ<sub>n</sub> gives $`u(m)\le\max\lambda^{-\gamma'|m-q'|}u(q')`$, the maximum over (q,q′) ∈ ∂<sub>Λ</sub> Q (u(m) = 0 if there are none): a *free step* from m to q′. Let dist(m,V) < D, m ∈ U<sub>i</sub>, n ∉ U<sub>i</sub>. Then (1.3) for U<sub>i</sub> gives $`u(m)\le|\partial_\Lambda U_i|\,\|G_{U_i}\|\max u(q')\le\lambda^h\max u(q')`$, the maximum over $`(q,q')\in\partial_\Lambda U_i`$: a *crossing* of U<sub>i</sub> from m to q′; here dist(q′,V) > ℓ. Start at m and follow the maxima. The walk stops at the first point m<sub>\*</sub> for which n ∈ Q(m<sub>\*</sub>), resp. n ∈ U<sub>i</sub> ∋ m<sub>\*</sub>. Let g be the sum of the lengths |m′−q′| of the free steps up to a certain time and ν the number of crossings. After a crossing the distance to V is > ℓ, before a crossing it is < D; so between two crossings the free steps have total length > ℓ−D. Hence (ν−1)(ℓ−D) ≤ g, i.e. νh ≤ h+ϑg, and at each time
```math
u(m)\le\lambda^{-\gamma'g+\nu h}u(\text{current point})\le\lambda^{-(\gamma'-\vartheta)g+h}\,\lambda^h .
```
If the walk does not stop (or meets an empty maximum), then u(m) = 0, because there are no two consecutive crossings and so g → ∞. Suppose that it stops at m<sub>\*</sub>. Choose the coordinate i<sub>0</sub> ∈ {1,2} with $`|m_{i_0}-n_{i_0}|=|m-n|`$ and project everything to this coordinate. The projections of the steps of the walk and of the segment from m<sub>\*</sub> to n cover the interval between m<sub>i<sub>0</sub></sub> and n<sub>i<sub>0</sub></sub>. The projection of a free step has length at most the length of the step. The projection of a crossing of U<sub>i</sub> is contained in the interval [min−1, max+1], where min, max are taken over the i<sub>0</sub>-th coordinates of the points of U<sub>i</sub>; its length is ≤ diam U<sub>i</sub> + 2, and it does not depend on how often U<sub>i</sub> is crossed. The segment from m<sub>\*</sub> to n has length < D, or m<sub>\*</sub>, n ∈ U<sub>i</sub> and its projection lies in the same interval of U<sub>i</sub>. So $`|m-n|\le g+𝒮+D`$. As 0 < γ′−ϑ ≤ 1, the claim follows. □

For V ⊂ Λ let R<sub>V</sub> be the coordinate projection onto ℓ<sup>2</sup>(V); operators on ℓ<sup>2</sup>(Λ∖V) are extended by 0. If V = Λ, then G<sub>Λ∖V</sub> := 0 and $`\det(H_{\Lambda\setminus V}-E):=1`$.

**Lemma 3Z (Schur complement)** [changed: R2, Lemma 3, constants]**.** *Let ∅ ≠ V ⊂ Λ, E ∉ spec H<sub>Λ∖V</sub>, G′ = G<sub>Λ∖V</sub>, g = max(1,‖G′‖). Let*
```math
S=R_V(H_\Lambda-E)R_V-R_V\Delta G'\Delta R_V,\qquad \varphi=\det S .
```
*(a) $`\det(H_\Lambda-E)=\det(H_{\Lambda\setminus V}-E)\,\varphi`$; so φ = 0 iff E ∈ spec H<sub>Λ</sub>. (b) $`\|S\|\le s_0:=\lambda(C_v+e_0)+4+16g`$, $`|\varphi|\le s_0^{|V|}`$. (c) If E ∉ spec H<sub>Λ</sub>, then $`|\varphi|\ge\|G_\Lambda\|^{-|V|}`$. (d) If ‖G<sub>Λ</sub>‖ ≥ 50g<sup>2</sup> (possibly = ∞), then $`|\varphi|\le50g^2|V|\,s_0^{|V|-1}\|G_\Lambda\|^{-1}`$.*

*Proof.* Block elimination gives (a), and $`R_VG_\Lambda R_V=S^{-1}`$ if φ ≠ 0; this gives (c), since $`|\varphi|^{-1}=|\det S^{-1}|\le\|S^{-1}\|^{|V|}`$. (b): ‖Δ‖ ≤ 4. (d): Let φ ≠ 0 (otherwise there is nothing to prove). The blocks of G<sub>Λ</sub> are S<sup>−1</sup>, −S<sup>−1</sup>BG′, −G′B<sup>𝖳</sup> S<sup>−1</sup>, $`G'+G'B^{𝖳}S^{-1}BG'`$ with $`B=R_V\Delta R_{\Lambda\setminus V}`$, ‖B‖ ≤ 4; so $`\|G_\Lambda\|\le g+(1+4g)^2\|S^{-1}\|\le25g^2(1+\|S^{-1}\|)`$. If ‖G<sub>Λ</sub>‖ ≥ 50g<sup>2</sup>, then ‖S<sup>−1</sup>‖ ≥ 1 and $`\|S^{-1}\|\ge\|G_\Lambda\|/(50g^2)`$. The entries of the adjugate of S are minors of size |V|−1, at most s<sub>0</sub><sup>|V|−1</sup> by Hadamard's inequality, so $`\|S^{-1}\|\le|V|s_0^{|V|-1}/|\varphi|`$. □

**Lemma 4Z (perturbation)** [changed: R2, Lemma 4]**.** *$`\|H_Q(z)-H_Q(z')\|\le\lambda C_v|z-z'|`$ for all finite Q ⊂ ℤ<sup>2</sup>. If M, M′ are matrices, M is invertible and $`\|M^{-1}\|\|M'-M\|\le\frac12`$, then M′ is invertible, $`\|M'^{-1}\|\le2\|M^{-1}\|`$ and $`\|M'^{-1}-M^{-1}\|_2\le2\|M^{-1}\|\,\|M^{-1}\|_2\,\|M'-M\|`$.*

*Proof.* $`T^nz-T^nz'=z-z'`$. The rest is the Neumann series and $`M'^{-1}-M^{-1}=-M'^{-1}(M'-M)M^{-1}`$. □

## 2. Analytic functions and algebraic curves

### 2.1 Lemmas quoted from [R2]

Their proofs are in [R2] at the places given; they do not involve any operator or any map T.

**Lemma 5** [R2, 2.1]**.** *Let K ≥ 100, a > 0, and let f be holomorphic in {|w−w<sub>1</sub>| < ρ} with |f| ≤ e<sup>a</sup> and $`|f(w_1)|\ge e^{-a}`$. Then for every t > 2a the set $`\{|w-w_1|\le\rho/K:|f(w)|\le e^{-t}\}`$ is contained in a union of at most $`\frac{4a}{\log K}`$ discs of radius $`\rho\exp\big(-\frac{(t-2a)\log K}{4a}\big)`$.*

From now on $`𝒦\subset[-e_0,e_0]`$ is a compact set of levels at which v is non-algebraic.

**Lemma 8 (roots)** [R2, 2.3]**.** *There are ρ<sub>1</sub> ∈ (0,ρ<sub>v</sub>), M ∈ ℕ, C<sub>R</sub> ≥ 1 depending on v, 𝒦 only such that for every e ∈ 𝒦 and every y ∈ ℝ the function v(·,y)−e has at most M zeros $`\zeta_1(e,y),\zeta_2(e,y),\dots`$ (with multiplicity) in $`\{|\mathrm{Im}\,x|\le\rho_1\}/ℤ`$, and*
```math
|v(x,y)-e|\ge C_R^{-1}\min\big(1,\min_i|x-\zeta_i(e,y)|^M\big)\quad\text{for }|\mathrm{Im}\,x|\le\rho_1/2
```
*(|·| is the distance in ℂ/ℤ, and the inner minimum is 1 if there are no zeros).*

**Lemma 13 (uniform finite intersection)** [R2, 2.3]**.** *Let d ∈ ℕ. There are η<sub>1</sub> ∈ (0,1) with $`\eta_1\le\frac12\min(\rho_v,\rho_1)`$, r<sub>1</sub> ∈ ℕ, C<sub>1</sub> ≥ 1, depending on v, 𝒦, d only, such that for all $`z_0=(x_0,y_0)\inℝ^2`$, all e ∈ 𝒦, all Q ∈ ℂ[y,x] with deg Q ≤ d, $`\|Q\|_{z_0}=1`$, and all δ ∈ (0,1] the set*
```math
\big\{y\inℝ:|y-y_0|\le\eta_1,\ \exists x\inℂ:\ |x-x_0|\le\eta_1,\ |v(x,y)-e|\le\delta,\ |Q(y,x)|\le\delta\big\}
```
*has measure at most $`C_1\delta^{1/r_1}`$.*

**Lemma 14 (branches)** [R2, 4.1]**.** *Let r̄ ∈ ℕ. Let P ∈ ℝ[s,w], P ≢ 0, deg P ≤ 𝒟 with 𝒟 ≥ 2, let I ⊂ ℝ be a bounded interval, B<sub>0</sub> ≥ 1, 0 < t<sub>0</sub> ≤ |I|. There are*

* *at most $`C(\bar r)𝒟^5(1+\log\frac{|I|}{t_0})`$ pairs (I′,ξ), where I′ ⊂ I is an interval with |I′| ≥ t<sub>0</sub>/4 and $`\xi:I'\to[-B_0,B_0]`$ is real analytic with*

  $`\displaystyle |\xi^{(r)}|\le C(\bar r)B_0|I'|^{-r}\ \text{ on }I'\quad(0\le r\le\bar r),\qquad P_0(s,\xi(s))=0\ \text{ on }I'\qquad(2.1)`$

  *for an irreducible factor P<sub>0</sub> ∈ ℝ[s,w] of P with deg<sub>w</sub> P<sub>0</sub> ≥ 1;*
* *a set I<sub>exc</sub> ⊂ I which is a union of at most C(r̄)𝒟<sup>5</sup> intervals of length ≤ t<sub>0</sub> (single points are allowed),*

*such that for every (s,w) with s ∈ I∖I<sub>exc</sub>, |w| ≤ B<sub>0</sub>, P(s,w) = 0 there is one of the pairs with s ∈ I′ and w = ξ(s).*

*Moreover, if P<sub>0</sub> ∈ ℝ[s,w] is irreducible, deg P<sub>0</sub> ≤ 𝒟, deg<sub>w</sub> P<sub>0</sub> ≥ 1, ξ is real analytic on an interval I′ with $`P_0(s,\xi(s))=0`$ on I′, and F ∈ ℝ[s,w] has degree ≤ 𝒟′, 𝒟′ ≥ 1, then either F(s,ξ(s)) = 0 for all s ∈ I′, or F(s,ξ(s)) has at most (𝒟+𝒟′)<sup>2</sup> zeros in I′.*

(In [R2] the last statement is formulated for ξ, P<sub>0</sub> as in (2.1); its proof uses only what is said here.)

### 2.2 Rational functions on a branch [new]

**Lemma 14b.** *Let r̄, m̄ ∈ ℕ and 𝒟 ≥ 2, B<sub>0</sub> ≥ 1. Let I′ be a bounded interval, ξ: I′ → ℝ real analytic, and P<sub>0</sub> ∈ ℝ[s,w] irreducible with deg P<sub>0</sub> ≤ 𝒟, deg<sub>w</sub> P<sub>0</sub> ≥ 1, $`P_0(s,\xi(s))=0`$ on I′. For 1 ≤ i ≤ m̄ let $`A_i,B_i\inℝ[s,w]`$ have degree ≤ 𝒟, $`B_i(s,\xi(s))\not\equiv0`$ on I′, and $`\phi_i(s)=\frac{A_i(s,\xi(s))}{B_i(s,\xi(s))}`$. Let 0 < t<sub>0</sub> ≤ |I′|. There are at most $`C𝒟^2(1+\log\frac{|I'|}{t_0})`$ intervals J ⊂ I′ with |J| ≥ t<sub>0</sub>/4 and a set I′<sub>exc</sub> ⊂ I′, a union of at most C𝒟<sup>2</sup> intervals of length ≤ t<sub>0</sub> (points are allowed), $`C=C(\bar r,\bar m)`$, such that*

* *on every J all ϕ<sub>i</sub> are analytic and $`|\phi_i^{(r)}|\le CB_0|J|^{-r}`$ for 0 ≤ r ≤ r̄, 1 ≤ i ≤ m̄;*
* *every $`s\in I'\setminus I'_{exc}`$ with $`|\phi_i(s)|\le B_0`$ for all i lies in one of the J.*

*Proof.* Let W = ∂<sub>w</sub> P<sub>0</sub>. As P<sub>0</sub> is irreducible, it does not divide W ≠ 0, so W(s,ξ(s)) ≢ 0 (last statement of Lemma 14 and its proof: P<sub>0</sub> and W have no common factor). For F ∈ ℝ[s,w] put $`ℒF=W\,\partial_sF-\partial_sP_0\,\partial_wF`$; then $`\frac d{ds}F(s,\xi(s))=\frac{ℒF}W(s,\xi(s))`$ where W ≠ 0, since $`\xi'=-\partial_sP_0/W`$. By induction on r there are $`V_{i,r}\inℝ[s,w]`$ of degree ≤ C(r)𝒟 with
```math
\phi_i^{(r)}(s)=\frac{V_{i,r}}{W^{2r}B_i^{r+1}}(s,\xi(s)):\qquad V_{i,0}=A_i,\quad V_{i,r+1}=W\,B_i\,ℒV_{i,r}-2r\,V_{i,r}B_i\,ℒW-(r+1)V_{i,r}W\,ℒB_i .
```
Remove from I′ its end points, the zeros of W(s,ξ(s)) and of B<sub>i</sub>(s,ξ(s)), and the zeros of those of the functions $`V_{i,r}(s,\xi(s))`$ (1 ≤ r ≤ r̄+1) and $`(A_i\mp B_0B_i)(s,\xi(s))`$ which do not vanish identically. By the last statement of Lemma 14 these are at most C𝒟<sup>2</sup> points. On each of the remaining open intervals I<sub>2</sub> and for each i we have |ϕ<sub>i</sub>| ≤ B<sub>0</sub> on I<sub>2</sub> or |ϕ<sub>i</sub>| > B<sub>0</sub> on I<sub>2</sub>, and each ϕ<sub>i</sub><sup>(r)</sup>, 1 ≤ r ≤ r̄+1, is everywhere positive, everywhere negative or identically zero. We keep the I<sub>2</sub> on which |ϕ<sub>i</sub>| ≤ B<sub>0</sub> for all i. There $`|\phi_i^{(r)}(s)|\le C_rB_0\,\mathrm{dist}(s,\partial I_2)^{-r}`$ for 0 ≤ r ≤ r̄; this is shown by induction on r as in the proof of Lemma 14: if it holds for r−1 and h = dist(s,∂I<sub>2</sub>), then $`|\phi_i^{(r)}|\ge|\phi_i^{(r)}(s)|`$ on [s,s+h/2] or on [s−h/2,s], because ϕ<sub>i</sub><sup>(r)</sup> is monotone and of constant sign, so $`\frac h2|\phi_i^{(r)}(s)|\le2C_{r-1}B_0(\frac h2)^{-(r-1)}`$.

Let I<sub>2</sub> = (α,α′) be one of these intervals and μ = α′−α. For k = 1, 2, … as long as $`2^{-k}\mu>t_0/2`$ take $`J=[\alpha+2^{-k-1}\mu,\alpha+2^{-k}\mu]`$ and $`J=[\alpha'-2^{-k}\mu,\alpha'-2^{-k-1}\mu]`$. Then $`\mathrm{dist}(\cdot,\partial I_2)\ge|J|=2^{-k-1}\mu\ge t_0/4`$ on J, which gives the estimate. The rest of I<sub>2</sub> consists of at most two intervals of length ≤ t<sub>0</sub>, or of one such interval; these and all removed points form I′<sub>exc</sub>. □

### 2.3 Determinants with one smooth parameter [new; R2, Lemma 15 with g = 1 is the case p = 1]

**Lemma 15Z.** *Let n<sub>0</sub>, p ∈ ℕ, let J be an interval, 0 < |J| < ∞, and let $`𝒞_{ab}\in C^{n_0}(J)`$, 1 ≤ a ≤ n<sub>0</sub>, 1 ≤ b ≤ p, with $`|𝒞_{ab}^{(r)}|\le A_a|J|^{-r}`$ on J for 0 ≤ r ≤ n<sub>0</sub>. Let $`s_1,\dots,s_{n_0}`$ lie in a subinterval of J of length ≤ ϱ|J|, 0 < ϱ ≤ 1, and let θ<sub>ib</sub> ∈ ℝ, |θ<sub>ib</sub>| ≤ 1 (1 ≤ i ≤ n<sub>0</sub>, 1 ≤ b ≤ p). Then*
```math
\Big|\det\Big(\sum_{b=1}^p𝒞_{ab}(s_i)\,\theta_{ib}\Big)_{a,i\le n_0}\Big|\le C(n_0,p)\Big(\prod_aA_a\Big)\varrho^{𝒢},\qquad𝒢=\sum_{i=0}^{n_0-1}\Big\lfloor\frac ip\Big\rfloor\ge n_0\Big(\frac{n_0}{2p}-1\Big).
```

*Proof.* Taylor's formula at s<sub>1</sub>: $`𝒞_{ab}(s_i)=\sum_{0\le r<n_0}c_{abr}\sigma_i^r+ℛ_{abi}`$, $`\sigma_i=(s_i-s_1)/|J|`$, $`|c_{abr}|\le A_a`$, $`|ℛ_{abi}|\le A_a\varrho^{n_0}`$. So the row with the number a of the matrix is
```math
\sum_{b\le p}\sum_{r< n_0}c_{abr}\,(\theta_{ib}\sigma_i^r)_{i\le n_0}+O(pA_a\varrho^{n_0}).
```
Expand the determinant multilinearly in the rows. A term in which two rows contain the same pair (b,r) vanishes, because these rows are proportional. In every other term the rows without remainder contain different pairs (b,r). As every r occurs in at most p pairs, the product of the factors $`|\sigma_i|^r\le\varrho^r`$ of k such rows is $`\le\varrho^{\sum_{i<k}\lfloor i/p\rfloor}`$, and each of the other n<sub>0</sub>−k rows contributes ϱ<sup>n<sub>0</sub></sup>, where n<sub>0</sub> ≥ ⌊i/p⌋ for all i < n<sub>0</sub>. So every term is $`\le C\prod_aA_a\,\varrho^{𝒢}`$. Finally $`\lfloor\frac ip\rfloor\ge\frac{i-p+1}p`$ gives $`𝒢\ge\frac{n_0(n_0-1)}{2p}-\frac{n_0(p-1)}p\ge n_0(\frac{n_0}{2p}-1)`$. □

## 3. Parameters, good boxes, and the statements to be proved

### 3.1 Parameters [changed: R2, 3.1]

Fix v, ω<sub>1</sub>, ω<sub>2</sub> with (T) (with constants c<sub>ω</sub>, A), 𝒦, and ε ∈ (0,½]. Put
```math
\varepsilon'=\min\big(\tfrac\varepsilon{12},\tfrac1{120}\big),\quad\beta=1-6\varepsilon'\ (\ge\tfrac{19}{20}),\quad\sigma=1-9\varepsilon'\ (\ge\tfrac{37}{40}),\quad A_1=2A+4,
```
```math
\kappa=\varepsilon'/8,\qquad d_1=\lceil48/\kappa\rceil,\qquad d_2=d_3=\lceil100/\kappa\rceil,\qquad d=2d_2^3 .
```
For real q ≥ 1 and integers N ≥ 2 put
```math
b(q)=\lceil q^6\rceil,\quad q(N)=2A_1\log N,\quad D(N)=b(q(N)),\quad D_1(N)=\lceil(10D(N))^{1/\sigma}\rceil,\quad\Phi(q)=6D_1(b(q))\ (q>1),
```
```math
\gamma_N=\tfrac14(1+N^{-1/2})\in(\tfrac14,\tfrac12],\qquad\rho_N=\lambda^{-5D(N)-2}.
```
All these functions are nondecreasing in N, resp. q (except γ<sub>N</sub>, ρ<sub>N</sub>, which are nonincreasing), and $`D(N),D_1(N),\Phi(q)`$ are polylogarithmic in N, resp. in q. Let D<sub>\*</sub> be a constant, depending on ε′ only, such that for all D ≥ D<sub>\*</sub>
```math
8g_D\le D,\qquad D^\beta\le\tfrac14D,\qquad16De^{-D/16}\le1,\qquad D^{1/4}\ge16+4\log(8D).
```
Then for N large (recall λ ≥ e)
```math
D(N)\ge D_*,\quad D_1(N)\le N^{\varepsilon'/8},\quad g_N\ge2\sqrt N\ge2D_1(N),\quad N\le\lambda^{D(N)/40}.\qquad(3.1)
```

### 3.2 Good boxes [changed: regions; R2, 3.2]

Let s > 0. z is called *(N,s)-good* (at the energy E = λe) if for every Λ′ ∈ ℛ<sub>N</sub>

* (G1) $`\|G_{\Lambda'}(z)\|_2<s\lambda^{N^\beta}`$;
* (G2) $`|G_{\Lambda'}(z)(m,n)|<s\lambda^{-\gamma_N|m-n|}`$ for all m, n ∈ Λ′ with |m−n| ≥ N/10.

Otherwise z is *(N,s)-bad*. If (G1), (G2) hold for a single Λ′, we say that z is *(N,s)-good for Λ′*. Since H<sub>w+Λ′</sub>(z) is a translate of H<sub>Λ′</sub>(T<sup>w</sup> z), we say that *the box w+[0,N)<sup>2</sup> is (N,s)-good at z* if T<sup>w</sup> z is (N,s)-good; this gives the estimates for all sets w+Λ′, Λ′ ∈ ℛ<sub>N</sub>. The property is 1-periodic in Re x and Re y. An (N,s)-good point is (N,s′)-good for s′ ≥ s. At a good point E ∉ spec H<sub>Λ′</sub> for the finitely many Λ′ ∈ ℛ<sub>N</sub>, so these G<sub>Λ′</sub> are continuous nearby; as all inequalities are strict, the set of good points is open and the set of bad points is closed. In the same way the sets $`\{\|G_{\Lambda'}(z)\|_2\ge t\}`$ are closed.

**Lemma 7Z (stability)** [changed: R2, Lemma 7; no growth of T<sup>j</sup>]**.** *Let N and λ be large, s ∈ [¼,1], Λ′ ∈ ℛ<sub>N</sub>, and let z ∈ ℂ<sup>2</sup> with $`|\mathrm{Im}\,x|,|\mathrm{Im}\,y|\le\rho_v/2`$ be (N,s)-good for Λ′. If $`|z'-z|\le\lambda^{-5N}`$, then z′ is (N,2s)-good for Λ′. The same holds if z′ = z and v is replaced by a function ṽ with $`|\tilde v-v|\le\lambda^{-10N}`$ at the points T<sup>k</sup> z, k ∈ [0,N)<sup>2</sup> (in either direction: from v to ṽ and from ṽ to v).*

*Proof.* By Lemma 4Z the perturbation of the matrix has norm $`\le\lambda C_v\lambda^{-5N}\le\lambda^{-4N}`$, resp. ≤ λ<sup>1−10N</sup>, and $`\|G_{\Lambda'}\|_2\le\lambda^{N^\beta}\le\lambda^N`$. So the change of G<sub>Λ′</sub> has Hilbert–Schmidt norm $`\le2\lambda^{2N-4N}<\frac14\lambda^{-N}\le s\lambda^{-\gamma_N|m-n|}`$, and also < sλ<sup>N<sup>β</sup></sup>. □

*How Lemma L is used.* Let D ≥ D<sub>\*</sub>, let Λ be 2D-granular and m ∈ Λ, let w and $`Q=\Lambda\cap(w+[0,D)^2)=w+\Lambda''`$ be as in Lemma L, and suppose that the box w+[0,D)<sup>2</sup> is (D,2)-good at z. Then
```math
\|G_Q(z)\|\le2\lambda^{D^\beta},\qquad|m-q|\ge\tfrac D4,\quad|G_Q(z)(m,q)|\le2\lambda^{-\gamma_D|m-q|}\quad\text{for }(q,q')\in\partial_\Lambda Q,\qquad|\partial_\Lambda Q|\le4D.\qquad(3.2)
```
So Q is as required in Lemma 1Z with γ = γ<sub>D</sub>. Moreover $`|m-q'|\le|m-q|+1`$ and $`|m-q'|\ge\frac D4`$ (since q′ lies outside the box and q inside), hence by the choice of D<sub>\*</sub>
```math
|\partial_\Lambda Q|\,|G_Q(z)(m,q)|\le8D\,\lambda^{-\gamma_D(|m-q'|-1)}\le\lambda^{-(\gamma_D-D^{-3/4})|m-q'|},\qquad(3.3)
```
because $`D^{-3/4}|m-q'|\ge\frac14D^{1/4}\ge4+\log(8D)\ge\gamma_D+\log_\lambda(8D)`$. So Q is as required in condition (i) of Lemma 2Z with $`\gamma'=\gamma_D-D^{-3/4}`$.

### 3.3 The statements [as R2, 3.3, with the new notion of "good"]

Fix λ. For integers N ≥ 2 and real q ≥ 1 consider the following statements.

**C(N)**: *for all z ∈ ℝ<sup>2</sup> and e ∈ 𝒦:* $`\#\{j\in[0,N]^2:T^jz\text{ is }(D(N),1)\text{-bad}\}\le N^{\varepsilon'}`$ (here [0,N]<sup>2</sup> ⊂ ℤ<sup>2</sup>).

**LDT(N)**: *for all (x<sub>0</sub>,y) ∈ ℝ<sup>2</sup> and e ∈ 𝒦: the set $`\{x\inℂ:|x-x_0|\le\rho_N,\ (x,y)\text{ is }(N,\frac14)\text{-bad}\}`$ is contained in a union of finitely many discs with sum of radii ≤ λ<sup>−N<sup>σ</sup></sup>.*

A **q-datum** (at energy λe) is a triple (z<sub>0</sub>,ℰ,Q) with $`z_0=(x_0,y_0)\inℝ^2`$, ℰ ⊂ ℝ compact, Q ∈ ℂ[y,x], such that

* (D1) deg Q ≤ d and $`\|Q\|_{z_0}=1`$;
* (D2) $`|y-y_0|\le\lambda^{-q^{1/3}}`$ for y ∈ ℰ, and |ℰ| ≥ λ<sup>−q</sup>;
* (D3) for every y ∈ ℰ there is x ∈ ℂ with $`|x-x_0|\le\lambda^{-q^{1/3}}`$ such that (x,y) is (b(q),¼)-bad and $`|Q(y,x)|\le\lambda^{-q^3}`$.

**P(q)**: *there is no q-datum at any energy λe, e ∈ 𝒦.*

The proof consists of the following five propositions.

**Proposition AZ.** *There is $`a'=a'(v,A,c_\omega,𝒦,\varepsilon)>0`$ such that for λ large C(N) and LDT(N) hold for all large N ≤ λ<sup>a′</sup>.*

**Proposition BZ.** *For N, λ large: C(N) and LDT(D<sub>1</sub>(N)) imply LDT(N).*

**Proposition CZ (extension lemma).** *For q, λ large: Φ(q) < q, and C(b(q)), LDT(D<sub>1</sub>(b(q))) and P(Φ(q)) imply P(q).*

**Proposition DZ (base lemma).** *There is $`q_D=q_D(v,A,c_\omega,𝒦,\varepsilon)`$ such that for every q<sub>max</sub> ≥ q<sub>D</sub> there is λ<sub>D</sub>(q<sub>max</sub>) (depending also on v, A, c<sub>ω</sub>, 𝒦, ε) such that P(q) holds for all $`q\in[q_D,q_{\max}]`$ and $`\lambda\ge\lambda_D(q_{\max})`$.*

**Proposition EZ (counting).** *For N, λ large with N ≥ λ<sup>a′</sup>: LDT(D(N)) and P(q(N)) imply C(N).*

Section 10 combines them. The hypothesis on v is used in Lemmas 8 and 13 only, i.e. in Propositions AZ and DZ. The Diophantine condition (T) is used in Proposition KZ (separation of the points x+j<sub>1</sub>ω<sub>1</sub> and of the points y+j<sub>2</sub>ω<sub>2</sub>); in Section 10 we only need that ω<sub>1</sub>, ω<sub>2</sub> are irrational.

## 4. Counting visits of an orbit to a set: Proposition KZ [new]

### 4.1 Statement

Let $`\bar n=\binom{d_2+4}4`$ and C<sub>4</sub> = 8C(n̄) with the constant C(r̄) ≥ 1 of Lemma 14 for r̄ = n̄. For N ≥ 2 put
```math
𝒟=\lceil(\log N)^{60}\rceil,\qquad t_0=\tfrac12c_\omega N^{-A}.
```

**Proposition KZ.** *There are C<sub>3</sub> ≥ 1, depending on ε, A only, and N<sub>3</sub>, depending on ε, A, c<sub>ω</sub> only, such that the following holds for all N ≥ N<sub>3</sub>. Let 0 < δ<sub>1</sub> ≤ 1 and $`0<\delta\le(\delta_1/N)^{C_3}`$. Let 𝔅 ⊂ ℝ<sup>2</sup> be a set that is invariant under translations by ℤ<sup>2</sup>, and let P ∈ ℝ[s,w], deg P ≤ 𝒟, be such that*

* *(K1) for every $`(X,s)\in𝔅\cap[0,1)^2`$ the polynomial P(s,·) is not 0, and there is X″ ∈ ℝ with |X″−X| ≤ δ and P(s,X″) = 0;*
* *(K2) if I″ ⊂ [0,1] is an interval with |I″| ≥ 2t<sub>0</sub>, ξ: I″ → [−2,2] is real analytic, P(s,ξ(s)) = 0 and $`|\xi'(s)|\le C_4/t_0`$ for s ∈ I″, and if B ∈ ℝ[s,w] has degree ≤ d and maximal modulus of the coefficients equal to 1, then $`|B(s,\xi(s))|>2\delta_1`$ for some s ∈ I″.*

*Then $`\#\{j\in[0,N]^2:T^jz\in𝔅\}\le N^{\varepsilon'/2}`$ for every z ∈ ℝ<sup>2</sup>.*

The rest of this section is the proof. The constants C, c depend on ε, A, c<sub>ω</sub> only, and N is large. In exponents of N only constants occur which depend on ε and A. We may assume 𝔅 ≠ ∅; then P ≢ 0.

*Constants.* Let h = 2d<sub>1</sub>d<sub>2</sub>, $`C_6=d_3\bar n+1`$ and $`C_3=\max(A+1,\,2h+2+hC_6)`$. All the numbers $`𝖽,n_1,n_2,n_3`$ below are ≤ n̄. So $`C_3\ge C_6\ge\max(𝖽+1,\,d_1n_1+1,\,d_2n_2+1,\,d_3n_3+1)`$. This and C<sub>3</sub> ≥ A+1, $`C_3\ge2h+2+hC_6`$ is all that will be used.

### 4.2 Integer points

Let z = (x,y) and $`𝔑=\{j\in[0,N]^2:T^jz\in𝔅\}`$. If we add integers to x, y, ω<sub>1</sub>, ω<sub>2</sub>, then T<sup>j</sup> z changes by an element of ℤ<sup>2</sup> only. So we may assume $`x,y,\omega_1,\omega_2\in[0,1)`$. For $`j=(j_1,j_2)\in[0,N]^2`$ write
```math
X_j=x+j_1\omega_1-m_j\in[0,1),\qquad s_j=y+j_2\omega_2-l_j\in[0,1),\qquad m_j,l_j\inℤ,\qquad a_j=(j_1,m_j,j_2,l_j)\inℤ^4 .
```
Then |a<sub>j</sub>| ≤ N+1. X<sub>j</sub> depends on j<sub>1</sub> only and s<sub>j</sub> on j<sub>2</sub> only, and by (T)
```math
|X_i-X_j|\ge c_\omega N^{-A}=2t_0\ \text{ if }i_1\ne j_1,\qquad|s_i-s_j|\ge2t_0\ \text{ if }i_2\ne j_2.\qquad(4.1)
```
As C<sub>3</sub> ≥ A+1, we have $`\delta\le N^{-A-1}<t_0`$ for large N.

Let j ∈ 𝔑. By periodicity $`(X_j,s_j)\in𝔅\cap[0,1)^2`$. By (K1) there is X<sub>j</sub>″ with $`|X_j''-X_j|\le\delta`$, $`P(s_j,X_j'')=0`$. *For every s there are at most 𝒟 indices j ∈ 𝔑 with s<sub>j</sub> = s*: they have different j<sub>1</sub>, so by (4.1) the numbers X<sub>j</sub>″ are different zeros of P(s,·) ≠ 0. Apply Lemma 14 to P with I = [0,1], B<sub>0</sub> = 2, t<sub>0</sub> as above and r̄ = n̄. By (4.1) an interval of length ≤ t<sub>0</sub> contains at most one of the numbers s<sub>j</sub>. So s<sub>j</sub> ∈ I<sub>exc</sub> for at most C𝒟<sup>6</sup> of the j ∈ 𝔑, and there are at most C𝒟<sup>5</sup> log N pairs. If there are no pairs, then |𝔑| ≤ C𝒟<sup>6</sup> and we are done. Otherwise there is a pair (I′,ξ), with an irreducible factor P<sub>0</sub> of P, such that the set 𝔑<sub>1</sub> of all j ∈ 𝔑 with
```math
s_j\in I',\qquad|X_j-\xi(s_j)|\le\delta\qquad(4.2)
```
satisfies
```math
|𝔑|\le𝒟^7(1+|𝔑_1|).\qquad(4.3)
```
If i ≠ j are in 𝔑<sub>1</sub>, then s<sub>i</sub> ≠ s<sub>j</sub>, because s<sub>i</sub> = s<sub>j</sub> implies i<sub>2</sub> = j<sub>2</sub>, i<sub>1</sub> ≠ j<sub>1</sub> and $`2t_0\le|X_i-X_j|\le2\delta`$. So by (4.1)
```math
|s_i-s_j|\ge2t_0\qquad(i,j\in𝔑_1,\ i\ne j).\qquad(4.4)
```
We may assume |I′| ≥ t<sub>0</sub>, since otherwise |𝔑<sub>1</sub>| ≤ 1. The same remark applies to each of the smaller intervals below; it will not be repeated. By (2.1)
```math
|\xi^{(r)}|\le C|I'|^{-r}\quad\text{on }I'\qquad(0\le r\le\bar n).\qquad(4.5)
```

**Lemma 16Z** [as R2, Lemma 16]**.** *Let B ∈ ℝ[s,w] have degree ≤ d and maximal modulus of the coefficients equal to 1. Then $`\#\{j\in𝔑_1:|B(s_j,X_j)|\le\delta_1\}\le𝒟^3`$.*

*Proof.* For these j we have $`|B(s_j,\xi(s_j))|\le\delta_1+C\delta\le2\delta_1`$. By the last statement of Lemma 14, applied to F = B−2δ<sub>1</sub> and F = B+2δ<sub>1</sub>, the set $`\{s\in I':|B(s,\xi(s))|\le2\delta_1\}`$ is a union of at most $`2(𝒟+d)^2+1\le𝒟^3`$ intervals (or points); if B−2δ<sub>1</sub> or B+2δ<sub>1</sub> vanishes identically on the graph of ξ, it is I′ itself. If there were more than 𝒟<sup>3</sup> such j, one of these intervals, I″, would contain two different points s<sub>i</sub>, s<sub>j</sub>, so |I″| ≥ 2t<sub>0</sub> by (4.4). On I″ we have P(s,ξ(s)) = 0 and $`|\xi'|\le2C(\bar n)|I'|^{-1}\le C_4/t_0`$. This contradicts (K2). □

*Coordinates.* Let
```math
\Psi(u_1,u_2,s,w)=(u_1,\ x+u_1\omega_1-w,\ u_2,\ y+u_2\omega_2-s).
```
This is an affine isomorphism of ℝ<sup>4</sup>, and $`a_j=\Psi(j_1,j_2,s_j,X_j)`$. For $`B\inℂ[a]=ℂ[a_1,\dots,a_4]`$ put $`B^*=B\circ\Psi\inℂ[u_1,u_2,s,w]`$. The map B ↦ B<sup>\*</sup> is an isomorphism of rings that preserves the degree, and
```math
B^*(j_1,j_2,s_j,X_j)=B(a_j).\qquad(4.6)
```
For α ∈ ℕ<sub>0</sub><sup>4</sup> let μ<sub>α</sub>(a) = a<sup>α</sup>. We use the variables $`t=(t_1,t_2)=u/N`$ and put $`t_j=j/N\in[0,1]^2`$. Then
```math
\mu_\alpha^*(Nt,s,w)=\sum_{𝖻\inℕ_0^2,\,|𝖻|_1\le|\alpha|_1}c_{\alpha𝖻}(s,w)\,t^{𝖻},\qquad(4.7)
```
where |·|<sub>1</sub> is the sum of the components and $`c_{\alpha𝖻}\inℝ[s,w]`$ has degree ≤ |α|<sub>1</sub> and coefficients of modulus $`\le CN^{|\alpha|_1}`$ (for bounded |α|<sub>1</sub>).

*The idea.* For every fixed (s,w) the functions (4.7) belong to the space of polynomials of degree ≤ |α|<sub>1</sub> in the *two* variables t, while there are many more monomials in *four* variables. So determinants of monomials at many points a<sub>j</sub> are small if the s<sub>j</sub> lie in a short interval, by Lemma 15Z.

### 4.3 The first hypersurface

Divide I′ into at most 2N<sup>κ</sup> intervals of length ≤ |I′|N<sup>−κ</sup>. One of them contains s<sub>j</sub> for all j in a set 𝔑<sub>2</sub> ⊂ 𝔑<sub>1</sub> with $`|𝔑_2|\ge\frac12N^{-\kappa}|𝔑_1|`$. Let
```math
n_1=\binom{d_1+4}4,\qquad p_1=\binom{d_1+2}2,\qquad\frac{n_1}{2p_1}=\frac{(d_1+3)(d_1+4)}{24}.
```

*Claim 1: $`\det\big(\mu_\alpha(a_{j^{(i)}})\big)_{|\alpha|_1\le d_1,\,i\le n_1}=0`$ for all $`j^{(1)},\dots,j^{(n_1)}\in𝔑_2`$.* By (4.7), (4.2) for j ∈ 𝔑<sub>1</sub>
```math
\mu_\alpha(a_j)=\sum_{|𝖻|_1\le d_1}c_{\alpha𝖻}(s_j,X_j)\,t_j^{𝖻}=\sum_{|𝖻|_1\le d_1}c_{\alpha𝖻}(s_j,\xi(s_j))\,t_j^{𝖻}+O(N^{d_1}\delta).
```
By (4.5) the derivatives of order r ≤ n<sub>1</sub> of $`s\mapsto c_{\alpha𝖻}(s,\xi(s))`$ on I′ are $`\le CN^{|\alpha|_1}|I'|^{-r}`$. By Lemma 15Z with n<sub>0</sub> = n<sub>1</sub>, p = p<sub>1</sub>, J = I′, ϱ = N<sup>−κ</sup> the determinant is
```math
\le CN^{\sum|\alpha|_1-\kappa𝒢}+CN^{d_1n_1}\delta,\qquad𝒢\ge n_1\Big(\frac{(d_1+3)(d_1+4)}{24}-1\Big)\ge\frac{n_1d_1^2}{24}.
```
Here $`\sum|\alpha|_1\le d_1n_1`$ and $`\kappa𝒢\ge2d_1n_1`$, because κd<sub>1</sub> ≥ 48; and $`N^{d_1n_1}\delta\le N^{d_1n_1-C_3}\le N^{-1}`$. So for large N the determinant is an integer of modulus < 1. This proves Claim 1.

So the vectors $`(\mu_\alpha(a_j))_{|\alpha|_1\le d_1}`$, j ∈ 𝔑<sub>2</sub>, span a proper subspace of ℚ<sup>n<sub>1</sub></sup>, and there is 0 ≠ Π<sub>0</sub> ∈ ℚ[a] of degree ≤ d<sub>1</sub> with Π<sub>0</sub>(a<sub>j</sub>) = 0 for all j ∈ 𝔑<sub>2</sub>. We may assume 𝔑<sub>2</sub> ≠ ∅. One of the irreducible factors of Π<sub>0</sub> over ℚ, call it Π<sub>1</sub>, vanishes at a<sub>j</sub> for all j in a set 𝔑<sub>3</sub> ⊂ 𝔑<sub>2</sub> with
```math
|𝔑_3|\ge\frac{|𝔑_2|}{d_1}\ge\frac{|𝔑_1|}{2d_1N^\kappa}.\qquad(4.8)
```
Let $`e_1=\deg\Pi_1\in[1,d_1]`$. Choose a real constant c<sub>1</sub> ≠ 0 such that in
```math
f(t;s,w):=c_1\Pi_1^*(Nt,s,w)=\sum_{\gamma\inℕ_0^2,\,|\gamma|_1\le e_1}a_\gamma(s,w)\,t^\gamma,\qquad a_\gamma\inℝ[s,w],\ \deg a_\gamma\le e_1,
```
the largest modulus of all coefficients of all a<sub>γ</sub> is 1; let it be attained in a<sub>γ<sub>0</sub></sub>. By Lemma 16Z with B = a<sub>γ<sub>0</sub></sub> the set $`𝔑_4:=\{j\in𝔑_3:|a_{\gamma_0}(s_j,X_j)|>\delta_1\}`$ satisfies
```math
|𝔑_3|\le|𝔑_4|+𝒟^3.\qquad(4.9)
```
By (4.6) $`f(t_j;s_j,X_j)=0`$ for j ∈ 𝔑<sub>3</sub>.

### 4.4 The second hypersurface

*Reduction of monomials.* Let 𝒫<sub>k</sub> be the space of real polynomials of degree ≤ k in t = (t<sub>1</sub>,t<sub>2</sub>). Let $`𝖽=\dim𝒫_{d_2-e_1}=\binom{d_2-e_1+2}2`$. For every (s,w) let F(s,w) be the matrix with the rows 𝖻<sub>1</sub> ($`|𝖻_1|_1\le d_2-e_1`$) and the columns 𝖻 (|𝖻|<sub>1</sub> ≤ d<sub>2</sub>) whose row 𝖻<sub>1</sub> consists of the coefficients of $`t^{𝖻_1}f(t;s,w)\in𝒫_{d_2}`$. Its entries are 0 or one of the a<sub>γ</sub>(s,w). For a set ℐ of 𝖽 columns let 𝗆<sub>ℐ</sub> ∈ ℝ[s,w] be the corresponding 𝖽×𝖽 minor. It has degree ≤ C and coefficients ≤ C. *There is $`c_3=c_3(\varepsilon)\in(0,1]`$ with*
```math
\max_{ℐ}|𝗆_{ℐ}(s,w)|\ge c_3\max_\gamma|a_\gamma(s,w)|^{𝖽} .
```
Indeed, both sides are homogeneous of degree 𝖽 in the vector (a<sub>γ</sub>)<sub>γ</sub>; if max<sub>γ</sub> |a<sub>γ</sub>| = 1, then multiplication by f ≠ 0 is injective, so F has rank 𝖽 and the left side is positive; and it is a continuous function on the compact set $`\{\max_\gamma|a_\gamma|=1\}`$. (There are at most d<sub>1</sub> values of e<sub>1</sub>.)

For j ∈ 𝔑<sub>4</sub> let ℐ<sub>j</sub> be a set ℐ for which $`|𝗆_{ℐ}(s_j,X_j)|`$ is maximal. There is a set ℐ such that $`𝔑_4':=\{j\in𝔑_4:ℐ_j=ℐ\}`$ satisfies $`|𝔑_4|\le C|𝔑_4'|`$. Fix it, and let ℐ<sup>c</sup> be the set of the other columns,
```math
p_2:=\#ℐ^c=\binom{d_2+2}2-\binom{d_2-e_1+2}2=\sum_{i=0}^{e_1-1}(d_2-i+1).
```
For j ∈ 𝔑<sub>4</sub>′ we have $`|𝗆_{ℐ}(s_j,X_j)|\ge c_3\delta_1^{𝖽}`$, and $`\sum_{𝖻}F(s_j,X_j)_{𝖻_1𝖻}\,t_j^{𝖻}=t_j^{𝖻_1}f(t_j;s_j,X_j)=0`$ for all 𝖻<sub>1</sub>. By Cramer's rule
```math
t_j^{𝖻}=\sum_{𝖻'\inℐ^c}r_{𝖻𝖻'}(s_j,X_j)\,t_j^{𝖻'}\quad(𝖻\inℐ),\qquad r_{𝖻𝖻'}=\pm\frac{𝗆_{(ℐ\setminus\{𝖻\})\cup\{𝖻'\}}}{𝗆_{ℐ}},\qquad|r_{𝖻𝖻'}(s_j,X_j)|\le1 .
```
Inserting this into (4.7) we get for |α|<sub>1</sub> ≤ d<sub>2</sub> and j ∈ 𝔑<sub>4</sub>′
```math
\mu_\alpha(a_j)=\sum_{𝖻'\inℐ^c}\Big(c_{\alpha𝖻'}+\sum_{𝖻\inℐ}c_{\alpha𝖻}\,r_{𝖻𝖻'}\Big)(s_j,X_j)\;t_j^{𝖻'} .\qquad(4.10)
```

*Replacing X<sub>j</sub> by ξ(s<sub>j</sub>).* The values of 𝗆<sub>ℐ</sub> and of the other minors at (s<sub>j</sub>,X<sub>j</sub>) and at (s<sub>j</sub>,ξ(s<sub>j</sub>)) differ by at most Cδ. As C<sub>3</sub> ≥ 𝖽+1, we have $`C\delta\le\frac12c_3\delta_1^{𝖽}`$, so $`|𝗆_{ℐ}(s_j,\xi(s_j))|\ge\frac12c_3\delta_1^{𝖽}`$, and
```math
|r_{𝖻𝖻'}(s_j,\xi(s_j))-r_{𝖻𝖻'}(s_j,X_j)|\le C\delta\delta_1^{-𝖽}\le CN^{-C_3}\qquad(j\in𝔑_4').\qquad(4.11)
```
Hence the functions $`\phi_{𝖻𝖻'}(s):=r_{𝖻𝖻'}(s,\xi(s))`$ satisfy $`|\phi_{𝖻𝖻'}(s_j)|\le2`$ for j ∈ 𝔑<sub>4</sub>′. We may assume 𝔑<sub>4</sub>′ ≠ ∅; so $`𝗆_{ℐ}(s,\xi(s))\not\equiv0`$ on I′. Apply Lemma 14b to ξ, P<sub>0</sub>, I′ and the functions ϕ<sub>𝖻𝖻′</sub>, with r̄ = n̄, B<sub>0</sub> = 2 and the same t<sub>0</sub>. There are at most C𝒟<sup>2</sup> log N intervals J, and by (4.4) $`s_j\in I'_{exc}`$ for at most C𝒟<sup>2</sup> of the j ∈ 𝔑<sub>4</sub>′. So there is an interval J ⊂ I′, |J| ≥ t<sub>0</sub>/4, such that $`𝔑_5:=\{j\in𝔑_4':s_j\in J\}`$ satisfies
```math
|𝔑_4|\le𝒟^3(1+|𝔑_5|),\qquad(4.12)
```
and
```math
|\phi_{𝖻𝖻'}^{(k)}|\le C|J|^{-k},\qquad|\xi^{(k)}|\le C|J|^{-k}\qquad\text{on }J\quad(0\le k\le\bar n).\qquad(4.13)
```
(If there are no intervals J, then |𝔑<sub>4</sub>| ≤ C𝒟<sup>2</sup>, and (4.12) holds with 𝔑<sub>5</sub> = ∅; the proof is finished then.) Divide J into at most 2N<sup>κ</sup> intervals of length ≤ |J|N<sup>−κ</sup>; one of them contains s<sub>j</sub> for all j in a set 𝔑<sub>6</sub> ⊂ 𝔑<sub>5</sub> with
```math
|𝔑_6|\ge\tfrac12N^{-\kappa}|𝔑_5|.\qquad(4.14)
```

*The determinants.* The multiples of Π<sub>1</sub> in the space $`ℚ[a]_{\le d_2}`$ of polynomials of degree ≤ d<sub>2</sub> form a subspace of dimension $`\binom{d_2-e_1+4}4`$. Let 𝒜 be a set of multi-indices α, |α|<sub>1</sub> ≤ d<sub>2</sub>, such that the classes of the monomials μ<sub>α</sub>, α ∈ 𝒜, form a basis of the quotient space;
```math
n_2:=\#𝒜=\binom{d_2+4}4-\binom{d_2-e_1+4}4=\sum_{i=0}^{e_1-1}\binom{d_2-i+3}3\le\bar n .
```
For m ≥ 0 we have $`\binom{m+3}3=\frac{(m+3)(m+2)}6(m+1)\ge\frac{m^2}6(m+1)`$. As $`d_1\le\frac{48}\kappa+1\le\frac12d_2`$, all m = d<sub>2</sub>−i, i < e<sub>1</sub>, are ≥ ½d<sub>2</sub>. So
```math
n_2\ge\tfrac{d_2^2}{24}\,p_2.\qquad(4.15)
```

*Claim 2: $`\det\big(\mu_\alpha(a_{j^{(i)}})\big)_{\alpha\in𝒜,\,i\le n_2}=0`$ for all $`j^{(1)},\dots,j^{(n_2)}\in𝔑_6`$.* By (4.10), (4.11) and (4.2) for j ∈ 𝔑<sub>6</sub>
```math
\mu_\alpha(a_j)=\sum_{𝖻'\inℐ^c}𝒞_{\alpha𝖻'}(s_j)\,t_j^{𝖻'}+O(N^{d_2-C_3}),\qquad𝒞_{\alpha𝖻'}(s)=c_{\alpha𝖻'}(s,\xi(s))+\sum_{𝖻\inℐ}c_{\alpha𝖻}(s,\xi(s))\,\phi_{𝖻𝖻'}(s),
```
and $`|𝒞_{\alpha𝖻'}^{(k)}|\le CN^{|\alpha|_1}|J|^{-k}`$ on J for k ≤ n̄ by (4.13). By Lemma 15Z with n<sub>0</sub> = n<sub>2</sub>, p = p<sub>2</sub>, ϱ = N<sup>−κ</sup> the determinant is
```math
\le CN^{\sum_{𝒜}|\alpha|_1-\kappa𝒢}+CN^{d_2n_2-C_3},\qquad𝒢\ge n_2\Big(\frac{n_2}{2p_2}-1\Big)\ge n_2\Big(\frac{d_2^2}{48}-1\Big)
```
by (4.15). Here $`\sum_{𝒜}|\alpha|_1\le d_2n_2`$, and $`\kappa𝒢\ge n_2(\frac{100}{48}d_2-1)\ge2d_2n_2`$, because κd<sub>2</sub> ≥ 100 and d<sub>2</sub> ≥ 12; and $`d_2n_2-C_3\le-1`$. So for large N the determinant is an integer of modulus < 1. This proves Claim 2.

Hence there is a nonzero linear combination Π<sub>2</sub> ∈ ℚ[a] of the monomials μ<sub>α</sub>, α ∈ 𝒜, with Π<sub>2</sub>(a<sub>j</sub>) = 0 for all j ∈ 𝔑<sub>6</sub>; deg Π<sub>2</sub> ≤ d<sub>2</sub>. By the choice of 𝒜, Π<sub>1</sub> does not divide Π<sub>2</sub>. As Π<sub>1</sub> is irreducible over ℚ, Π<sub>1</sub> and Π<sub>2</sub> are coprime in ℚ[a], hence in ℂ[a] (a common factor exists if and only if the linear system $`\Pi_1U=\Pi_2U_2`$, deg U<sub>2</sub> < deg Π<sub>1</sub>, has a solution with U<sub>2</sub> ≠ 0, and this does not depend on the field).

### 4.5 The integer points as functions of s

Π<sub>1</sub><sup>\*</sup> and Π<sub>2</sub><sup>\*</sup> are coprime in $`ℝ[u_1,u_2,s,w]`$. For i ∈ {1,2} let i′ = 3−i and let $`R_i\inℝ[u_i,s,w]`$ be

* the resultant of $`\Pi_1^*,\Pi_2^*`$ with respect to u<sub>i′</sub>, if both polynomials have positive degree in u<sub>i′</sub>;
* otherwise one of the two polynomials which does not contain u<sub>i′</sub>.

Then R<sub>i</sub> ≠ 0 (Gauss' lemma), $`\deg R_i\le2d_1d_2`$ (Sylvester's determinant), and $`R_i(j_i,s_j,X_j)=0`$ for j ∈ 𝔑<sub>6</sub> by (4.6). Write
```math
R_i(u,s,w)=\sum_{k=0}^ha_{i,k}(s,w)u^k,\qquad\deg a_{i,k}\le h=2d_1d_2\le d,
```
where we multiply R<sub>i</sub> by a real constant such that the largest modulus of all coefficients of $`a_{i,0},\dots,a_{i,h}`$ is 1; let it be attained in a<sub>i,k<sub>i</sub></sub>. By Lemma 16Z the set 𝔑<sub>7</sub> of all j ∈ 𝔑<sub>6</sub> with $`|a_{i,k_i}(s_j,X_j)|>\delta_1`$ for i = 1 and i = 2 satisfies
```math
|𝔑_6|\le|𝔑_7|+2𝒟^3.\qquad(4.16)
```
Assume 𝔑<sub>7</sub> ≠ ∅. Let i ∈ {1,2}. Then R<sub>i</sub> contains the variable u<sub>i</sub>, since otherwise $`a_{i,k_i}=R_i`$ would vanish at all points (s<sub>j</sub>,X<sub>j</sub>), j ∈ 𝔑<sub>6</sub>. For j ∈ 𝔑<sub>7</sub> let $`F_j^{(i)}(u)=R_i(u,s_j,\xi(s_j))`$. As $`R_i(j_i,s_j,X_j)=0`$ and $`|\partial_wR_i|\le CN^h`$ for 0 ≤ u ≤ N, 0 ≤ s ≤ 1, |w| ≤ 2, we have $`|F_j^{(i)}(j_i)|\le\eta:=N^{h+1}\delta`$; and the coefficient of u<sup>k<sub>i</sub></sup> in F<sub>j</sub><sup>(i)</sup> is at least $`\delta_1-C\delta\ge\frac12\delta_1`$ in modulus. Put $`\delta_2=N^{-C_6}`$.

*There is $`u_j^{(i)}\in[j_i,j_i+\delta_2]`$ with $`|F_j^{(i)}(u_j^{(i)})|=2\eta`$.* Otherwise $`|F_j^{(i)}|<2\eta`$ on $`[j_i,j_i+\delta_2]`$. Then the coefficients of the polynomial $`\vartheta\mapsto F_j^{(i)}(j_i+\delta_2\vartheta)`$ of degree ≤ h are ≤ Cη (norms on a finite dimensional space are equivalent), so the coefficients of F<sub>j</sub><sup>(i)</sup> are
```math
\le C\eta\,\delta_2^{-h}(1+N)^h\le CN^{h+1+hC_6+h-C_3}\delta_1<\tfrac12\delta_1,
```
since $`C_3\ge2h+2+hC_6`$, a contradiction. In the same way 2η < ½δ<sub>1</sub>.

Let
```math
P^{(i)}=G_+G_-,\qquad G_\pm(s,u)=\mathrm{Res}_w\big(P_0(s,w),\,R_i(u,s,w)\mp2\eta\big)\inℝ[s,u]
```
(if deg<sub>w</sub> R<sub>i</sub> = 0, put G<sub>±</sub> = R<sub>i</sub>∓2η). $`G_\pm(s_j,u_j^{(i)})=0`$ for one of the signs, because w = ξ(s<sub>j</sub>) is a common zero. *G<sub>±</sub> ≢ 0:* P<sub>0</sub> is irreducible in ℝ[u,s,w] with positive degree in w. If G<sub>±</sub> ≡ 0, then P<sub>0</sub> divides R<sub>i</sub>∓2η, or R<sub>i</sub>∓2η = 0; in both cases $`R_i(u,s,\xi(s))=\pm2\eta`$ for all u ∈ ℝ, s ∈ I′, so $`|a_{i,k}(s,\xi(s))|\le2\eta`$ for all k and s ∈ I′, in contradiction to $`|a_{i,k_i}(s_j,\xi(s_j))|\ge\frac12\delta_1>2\eta`$ for j ∈ 𝔑<sub>7</sub>. The degree of P<sup>(i)</sup> is $`\le2(𝒟+h)^2\le𝒟^3`$.

Apply Lemma 14 to P<sup>(1)</sup> (with u in the role of w and 𝒟<sup>3</sup> in the role of 𝒟), I = J, B<sub>0</sub> = 2N, the same t<sub>0</sub> and r̄ = n̄. By (4.4) s<sub>j</sub> ∈ I<sub>exc</sub> for at most C𝒟<sup>15</sup> of the j ∈ 𝔑<sub>7</sub>, and there are at most C𝒟<sup>15</sup> log N pairs. (We may assume |J| ≥ t<sub>0</sub>, see the remark after (4.4); the same for J<sub>1</sub> below.) If there are no pairs, then $`|𝔑_7|\le C𝒟^{15}`$. Otherwise, since $`\nu_1(s_j)=u_j^{(1)}`$ for the j that belong to a pair (J<sub>1</sub>,ν<sub>1</sub>), there is a pair (J<sub>1</sub>,ν<sub>1</sub>), J<sub>1</sub> ⊂ J, such that $`𝔑_8:=\{j\in𝔑_7:s_j\in J_1,|j_1-\nu_1(s_j)|\le\delta_2\}`$ satisfies $`|𝔑_7|\le𝒟^{17}(1+|𝔑_8|)`$. Then apply Lemma 14 in the same way to P<sup>(2)</sup> and I = J<sub>1</sub>. We obtain a pair (J<sub>2</sub>,ν<sub>2</sub>), J<sub>2</sub> ⊂ J<sub>1</sub>, such that $`𝔑_9:=\{j\in𝔑_8:s_j\in J_2,|j_2-\nu_2(s_j)|\le\delta_2\}`$ satisfies
```math
|𝔑_7|\le𝒟^{35}(1+|𝔑_9|).\qquad(4.17)
```
(If at one of the two steps there are no pairs, (4.17) holds with 𝔑<sub>9</sub> = ∅, and the proof is finished.) On J<sub>2</sub> we have, since $`J_2\subset J_1\subset J\subset I'`$,
```math
|\nu_i^{(k)}|\le CN|J_2|^{-k}\ (i=1,2),\qquad|\xi^{(k)}|\le C|J_2|^{-k}\qquad(0\le k\le\bar n).\qquad(4.18)
```
Divide J<sub>2</sub> into at most 2N<sup>κ</sup> intervals of length $`\le|J_2|N^{-\kappa}`$; one of them contains s<sub>j</sub> for all j in a set 𝔑<sub>10</sub> ⊂ 𝔑<sub>9</sub> with
```math
|𝔑_{10}|\ge\tfrac12N^{-\kappa}|𝔑_9|.\qquad(4.19)
```

### 4.6 The third hypersurface and the end of the proof

We use two standard facts on (closed, not necessarily irreducible) algebraic subsets of ℂ<sup>n</sup>. The degree of an irreducible algebraic set W of dimension k is the number of points in the intersection with a generic affine subspace of dimension n−k; the degree of an arbitrary algebraic set is the sum of the degrees of its irreducible components.

* (F1) If W is irreducible and F ∈ ℂ[a] does not vanish identically on W, then all irreducible components of W∩{F = 0} have dimension dim W − 1, and $`\deg(W\cap\{F=0\})\le\deg W\cdot\deg F`$ (a case of Bezout's theorem; see 11.3).
* (F2) If Γ ⊂ ℂ<sup>4</sup> is irreducible of dimension ≤ 1 and π: ℂ<sup>4</sup> → ℂ<sup>2</sup> is linear and surjective, then π(Γ) is contained in the zero set of a nonzero polynomial of degree ≤ deg Γ.

*Proof of (F2).* If π(Γ) is a point, take a line through this point (deg Γ ≥ 1). Otherwise Γ is a curve and the closure Γ′ of π(Γ) is an irreducible plane curve, of degree D′ say, and Γ′∖π(Γ) is finite. A generic line ℓ ⊂ ℂ<sup>2</sup> meets Γ′ in D′ different points, all in π(Γ). π<sup>−1</sup>(ℓ) is a hyperplane that does not contain Γ, so by (F1) it meets Γ in at most deg Γ points. Hence D′ ≤ deg Γ. □

By (F1), applied to the irreducible components (over ℂ) of {Π<sub>1</sub> = 0}, on none of which Π<sub>2</sub> vanishes identically because Π<sub>1</sub>, Π<sub>2</sub> are coprime in ℂ[a], the set $`\{\Pi_1=\Pi_2=0\}\subsetℂ^4`$ is a finite union of irreducible algebraic sets of dimension 2 with sum of degrees ≤ d<sub>1</sub>d<sub>2</sub>. So there are at most d<sub>1</sub>d<sub>2</sub> of them, and one of them, W, contains a<sub>j</sub> for all j in a set 𝔑<sub>11</sub> ⊂ 𝔑<sub>10</sub> with
```math
|𝔑_{11}|\ge\frac{|𝔑_{10}|}{d_1d_2}.\qquad(4.20)
```

Let 𝒜<sub>3</sub> be a set of multi-indices α, |α|<sub>1</sub> ≤ d<sub>3</sub>, such that the restrictions μ<sub>α</sub>|<sub>W</sub>, α ∈ 𝒜<sub>3</sub>, form a basis of the space of the restrictions to W of all polynomials in ℂ[a] of degree ≤ d<sub>3</sub>. Since dim W = 2, two of the four coordinate functions are algebraically independent on W, and all monomials of degree ≤ d<sub>3</sub> in these two functions are linearly independent. So
```math
n_3:=\#𝒜_3\ge\binom{d_3+2}2,\qquad n_3\le\bar n .
```

*Claim 3: $`\det\big(\mu_\alpha(a_{j^{(i)}})\big)_{\alpha\in𝒜_3,\,i\le n_3}=0`$ for all $`j^{(1)},\dots,j^{(n_3)}\in𝔑_{11}`$.* For j ∈ 𝔑<sub>11</sub> we have $`a_j=\Psi(\nu_1(s_j),\nu_2(s_j),s_j,\xi(s_j))+O(\delta_2+\delta)`$. By (4.18) the functions $`𝒞_\alpha(s)=\mu_\alpha(\Psi(\nu_1(s),\nu_2(s),s,\xi(s)))`$ satisfy $`|𝒞_\alpha^{(k)}|\le CN^{|\alpha|_1}|J_2|^{-k}`$ on J<sub>2</sub> for k ≤ n̄. By Lemma 15Z with p = 1, n<sub>0</sub> = n<sub>3</sub>, ϱ = N<sup>−κ</sup> the determinant is
```math
\le CN^{\sum_{𝒜_3}|\alpha|_1-\kappa n_3(n_3-1)/2}+CN^{d_3n_3}(\delta_2+\delta).
```
Here $`\sum_{𝒜_3}|\alpha|_1\le d_3n_3`$ and $`\kappa\frac{n_3-1}2\ge\frac\kappa4(d_3^2+3d_3)\ge25d_3`$, and $`N^{d_3n_3}(\delta_2+\delta)\le2N^{d_3n_3-C_6}\le2N^{-1}`$. So for large N the determinant is an integer of modulus < 1. This proves Claim 3.

Hence there is a nonzero linear combination Π<sub>3</sub> ∈ ℚ[a] of the monomials μ<sub>α</sub>, α ∈ 𝒜<sub>3</sub>, with Π<sub>3</sub>(a<sub>j</sub>) = 0 for all j ∈ 𝔑<sub>11</sub>, and Π<sub>3</sub> does not vanish identically on W. By (F1) Y = W∩{Π<sub>3</sub> = 0} is a finite union of irreducible algebraic sets of dimension 1 with sum of degrees ≤ d<sub>1</sub>d<sub>2</sub>d<sub>3</sub>. In the coordinates $`(u_1,u_2,s,w)`$ (which are affine coordinates on ℂ<sup>4</sup> by means of Ψ) let $`\pi(u_1,u_2,s,w)=(s,w)`$. By (F2) there is a nonzero polynomial B<sub>3</sub> ∈ ℂ[s,w] of degree $`\le d_1d_2d_3\le d`$ which vanishes on π(Ψ<sup>−1</sup>(Y)) (Ψ is an affine isomorphism, so Ψ<sup>−1</sup> does not change degrees), in particular at the real points (s<sub>j</sub>,X<sub>j</sub>), j ∈ 𝔑<sub>11</sub>. The polynomials formed by the real parts and by the imaginary parts of the coefficients of B<sub>3</sub> vanish at these points too, and one of them is not 0. By Lemma 16Z, applied to this polynomial divided by a coefficient of maximal modulus,
```math
|𝔑_{11}|\le𝒟^3 .
```

Now collect (4.20), (4.19), (4.17), (4.16), (4.14), (4.12), (4.9), (4.8), (4.3). For large N:
```math
|𝔑_{10}|\le𝒟^4,\quad|𝔑_9|\le N^\kappa𝒟^5,\quad|𝔑_7|\le N^\kappa𝒟^{41},\quad|𝔑_6|\le N^\kappa𝒟^{42},\quad|𝔑_5|\le N^{2\kappa}𝒟^{43},
```
```math
|𝔑_4|\le N^{2\kappa}𝒟^{47},\quad|𝔑_3|\le N^{2\kappa}𝒟^{48},\quad|𝔑_1|\le N^{3\kappa}𝒟^{49},\quad|𝔑|\le N^{3\kappa}𝒟^{57}\le N^{4\kappa}=N^{\varepsilon'/2},
```
since 𝒟 is polylogarithmic in N and κ = ε′/8. (If one of the sets is empty, the estimates for the sets before it are also true.) This proves Proposition KZ. □

*Remarks.* 1. The proof uses that a<sub>j</sub> is an affine function of $`(j_1,j_2,s_j,X_j)`$, that for each coordinate the orbit points are separated by a power of N, and nothing else on ω<sub>1</sub>, ω<sub>2</sub>. The set 𝔅 enters through (K1), (K2) and the invariance under ℤ<sup>2</sup> only.

2. *The words "P(s,·) is not 0" in (K1) cannot be omitted* (in [R2, Proposition K] P ≢ 0 is enough). For $`𝔅=\{(X,s):s\in s_0+ℤ\}`$ and P = s−s<sub>0</sub> the rest of (K1) is trivial and (K2) is empty, but for z = (x,s<sub>0</sub>) there are N+1 visits.

3. *The degree d in (K2) has to grow with 1/ε.* Let $`\omega_1=\omega_2=\omega:=\sqrt2-1`$, z = 0, k ≥ 2. For j<sub>2</sub> ≥ 1 let $`s=j_2\omega-l\in[0,1)`$ and $`\bar s=-j_2(1+\sqrt2)-l`$ its conjugate; so $`|\bar s+2\sqrt2j_2|\le1`$. Then s<sup>k</sup> = p+q√2 with p, q ∈ ℤ, $`q=(s^k-\bar s^k)/(2\sqrt2)`$, and $`(-1)^{k+1}q\ge0`$. As √2 = 1+ω, we have $`(-1)^{k+1}s^k\equiv j_1\omega`$ modulo 1 with j<sub>1</sub> = |q|, and j<sub>1</sub> ≤ N if $`j_2\le c_kN^{1/k}`$. So the curve $`\{((-1)^{k+1}s^k,s):0\le s<1\}`$ (modulo ℤ<sup>2</sup>), which is algebraic of degree k, is visited at least $`c_kN^{1/k}-1`$ times. (These examples were found by an AI agent who checked an earlier version; I checked the identities for k ≤ 5, N ≤ 10<sup>6</sup> in exact arithmetic.)

## 5. The first scales; Proposition AZ

In this section Proposition KZ is applied to a neighbourhood of a level curve of v. Let C<sub>3</sub>, C<sub>4</sub> be the constants of Proposition KZ and $`\eta_1,r_1,C_1`$ those of Lemma 13 for d = 2d<sub>2</sub><sup>3</sup>. All of them depend on v, A, c<sub>ω</sub>, 𝒦, ε only.

**Lemma 9Z (resonant sites)** [changed: R2, Lemma 9]**.** *There are C<sub>\*</sub> ≥ 1 and N<sub>1</sub> depending on v, A, c<sub>ω</sub>, 𝒦, ε only such that*
```math
\#\{j\in[0,N]^2:|v(T^jz)-e|\le N^{-C_*}\}\le N^{\varepsilon'/2}\qquad\text{for all }N\ge N_1,\ z\inℝ^2,\ e\in𝒦 .
```

*Proof.* Put
```math
A_2=r_1(A+1),\quad C_*=M\big(C_3(A_2+1)+1\big),\quad\delta_0=N^{-C_*},\quad\delta_1=N^{-A_2},\quad\delta=3M(3C_R\delta_0)^{1/M},
```
$`𝔅=\{z\inℝ^2:|v(z)-e|\le\delta_0\}`$. Then $`\delta=CN^{-C_3(A_2+1)-1}\le(\delta_1/N)^{C_3}`$ for large N, and δ<sub>0</sub> ≤ δ<sub>1</sub>.

*The polynomial.* There is a real polynomial p(s,w) of degree ≤ C log(1/δ<sub>0</sub>) with $`|p(s,w)-v(w,s)|\le\delta_0`$ for real |s| ≤ 1, |w| ≤ 3. (Truncate the Fourier series of v at $`|n|\le C\log(1/\delta_0)`$; the rest is ≤ δ<sub>0</sub>/2 because $`|\hat v(n)|\le Ce^{-c|n|}`$. Replace the exponentials $`e^{2\pi i(n_1w+n_2s)}`$, whose arguments are $`\le\Theta=C\log(1/\delta_0)`$, by their Taylor polynomials of degree $`L=C'\log(1/\delta_0)`$; for L ≥ e<sup>2</sup>Θ the error is $`\le\Theta^{L+1}/(L+1)!\le(e\Theta/(L+1))^{L+1}\le e^{-L}`$. The result is real, because $`\hat v(-n)=\overline{\hat v(n)}`$.) Put
```math
P(s,w)=(p(s,w)-e)^2-4\delta_0^2 .
```
Its degree is ≤ C log N ≤ 𝒟.

*(K1).* Let $`(X,s)\in𝔅\cap[0,1)^2`$. Then $`|p(s,X)-e|\le2\delta_0`$, so P(s,X) ≤ 0. By Lemma 8 the X′ ∈ [X,X+δ] with $`|v(X',s)-e|\le3\delta_0`$ lie in at most M intervals of length $`2(3C_R\delta_0)^{1/M}`$ (for large N each zero modulo 1 gives at most one interval). So there is X′ ∈ [X,X+δ] with $`|v(X',s)-e|>3\delta_0`$, and so P(s,X′) > 0. Hence P(s,·) ≠ 0 has a zero in [X,X+δ].

*(K2).* Let I″, ξ be as in (K2) and suppose that B has degree ≤ d, maximal coefficient 1, and $`|B(s,\xi(s))|\le2\delta_1`$ on I″. As P(s,ξ(s)) = 0, we have $`|p(s,\xi(s))-e|=2\delta_0`$ and $`|v(\xi(s),s)-e|\le3\delta_0`$ on I″. Let $`\ell=\eta_1t_0/C_4`$. Choose y<sub>0</sub> with $`[y_0,y_0+\ell]\subset I''`$ and put x<sub>0</sub> = ξ(y<sub>0</sub>), $`z_0=(x_0,y_0)`$, $`Q(y,x)=B(y,x)/\|B\|_{z_0}`$. As |z<sub>0</sub>| ≤ 3, $`\|B\|_{z_0}\ge c`$. For $`y\in[y_0,y_0+\ell]`$ and x = ξ(y) we have $`|y-y_0|\le\eta_1`$, $`|x-x_0|\le\ell C_4/t_0=\eta_1`$, $`|v(x,y)-e|\le3\delta_0\le3\delta_1`$, $`|Q(y,x)|\le C\delta_1`$. So Lemma 13 (with Cδ<sub>1</sub> ≤ 1 in the role of δ, N large) gives $`\ell\le C_1(C\delta_1)^{1/r_1}\le CN^{-A-1}`$. But ℓ ≥ cN<sup>−A</sup>. This is a contradiction for large N.

So Proposition KZ applies and gives the claim. □

**Lemma 10Z** [changed: R2, Lemma 10; regions]**.** *Let $`0<c_0\le\frac1{16M}`$ and $`a_0=c_0/C_*`$; let b be large, b ≤ λ<sup>a<sub>0</sub></sup>, and $`\lambda\ge\lambda(v,A,c_\omega,𝒦,\varepsilon,c_0)`$. Let z<sub>0</sub> ∈ ℝ<sup>2</sup>, e ∈ 𝒦, and let V<sub>0</sub> be the set of all k ∈ [0,b)<sup>2</sup> with $`|v(T^kz_0)-e|\le\lambda^{-c_0}`$. Then $`|V_0|\le b^{\varepsilon'/2}`$. Let z ∈ ℂ<sup>2</sup> with $`|z-z_0|\le\lambda^{-2c_0}`$, and for Λ′ ∈ ℛ<sub>b</sub> let V = V<sub>0</sub>∩Λ′.*

*(a) $`|v(T^kz)-e|\ge\frac12\lambda^{-c_0}`$ for $`k\in[0,b)^2\setminus V_0`$, and $`\|G_{\Lambda'\setminus V}(z)\|\le4\lambda^{-1+c_0}\le1`$.*

*(b) If V ≠ ∅, then the matrix S of Lemma 3Z is $`S=\mathrm{diag}(\lambda(v(T^kz)-e))_{k\in V}+K`$ with ‖K‖ ≤ 5, and φ = φ<sub>Λ′</sub> = det S is holomorphic in $`\{|z-z_0|<\lambda^{-2c_0}\}`$ and satisfies |φ| ≤ λ<sup>2|V|</sup> there.*

*(c) If z is (b,¼)-bad, then $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}`$ for some Λ′ ∈ ℛ<sub>b</sub>. For every Λ′ ∈ ℛ<sub>b</sub> with $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}`$ (whether z is bad or not) we have V ≠ ∅ and $`|\varphi_{\Lambda'}(z)|\le\lambda^{-b^\beta/2}`$.*

*Proof.* $`\lambda^{-c_0}\le b^{-C_*}`$, so Lemma 9Z gives $`|V_0|\le b^{\varepsilon'/2}`$.

(a) $`T^kz-T^kz_0=z-z_0`$, so $`|v(T^kz)-e|\ge\lambda^{-c_0}-C_v\lambda^{-2c_0}\ge\frac12\lambda^{-c_0}`$. The operator H<sub>Λ′∖V</sub>−E is a diagonal matrix with entries of modulus $`\ge\frac12\lambda^{1-c_0}`$ plus a matrix of norm ≤ 4. (b) By (a) G<sub>Λ′∖V</sub>, and so S, is holomorphic. $`K=R_V\Delta R_V-R_V\Delta G_{\Lambda'\setminus V}\Delta R_V`$, $`\|K\|\le4+16\cdot4\lambda^{-1+c_0}\le5`$; $`\|S\|\le\lambda(C_v+e_0)+5\le\lambda^2`$.

(c) Suppose $`\|G_{\Lambda''}(z)\|_2<\frac18\lambda^{b^\beta}`$ for all Λ″ ∈ ℛ<sub>b</sub>. Then (G1) holds with s = ¼. Let Λ′ ∈ ℛ<sub>b</sub>. V = V<sub>0</sub>∩Λ′ is contained in at most b<sup>ε′/2</sup> b-cells; let U<sub>1</sub>, …, U<sub>p</sub> be as in Lemma L′ (with N = b). Apply Lemma 2Z with Λ = Λ′, V, U<sub>i</sub>, D = 1, ℓ = g<sub>b</sub>, h = 2b<sup>β</sup>, γ′ = 1−2c<sub>0</sub>. Condition (i) holds with Q = {m} for m ∈ Λ′∖V: $`4|v(T^mz)-e|^{-1}\lambda^{-1}\le8\lambda^{-1+c_0}\le\lambda^{-(1-2c_0)}`$. Condition (ii) holds by Lemma L′ and because $`4|U_i|\,\|G_{U_i}\|\le\frac12b^2\lambda^{b^\beta}\le\lambda^h`$. Here $`\vartheta=\frac{2b^\beta}{g_b-1}\le4b^{-2\varepsilon'}`$ and $`𝒮+D+2h\le36b^{\varepsilon'/2}g_b+1+4b^\beta\le Cb^{1-3\varepsilon'}`$. So for |m−n| ≥ b/10 we get $`|G_{\Lambda'}(m,n)|\le\lambda^{-(1-2c_0-Cb^{-2\varepsilon'})|m-n|}<\frac14\lambda^{-\gamma_b|m-n|}`$, as $`1-2c_0\ge\frac78`$ and γ<sub>b</sub> ≤ ½. So z is (b,¼)-good. This proves the first claim. Now let $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}`$; then $`\|G_{\Lambda'}(z)\|\ge\lambda^{b^\beta}/(8b)`$, so V ≠ ∅ by (a), and Lemma 3Z(d) with g = 1, s<sub>0</sub> ≤ λ<sup>2</sup> gives $`|\varphi|\le50\,b\,\lambda^{2b^{\varepsilon'/2}}\,8b\,\lambda^{-b^\beta}\le\lambda^{-b^\beta/2}`$, as b is large. □

**Proof of Proposition AZ** [changed: R2, Section 5]**.** Let $`c_0=\frac1{16M}`$, $`a_0=c_0/C_*`$, a′ = a<sub>0</sub>/2, N ≤ λ<sup>a′</sup>, N and λ large; then $`2N\le\lambda^{a_0}`$, i.e. $`\lambda^{-c_0}\le(2N)^{-C_*}`$.

*C(N).* Let D = D(N). If $`|v(T^kz)-e|>\lambda^{-c_0}`$ for all k in a box w+[0,D)<sup>2</sup>, then this box is (D,1)-good: for Λ′ ∈ ℛ<sub>D</sub> the Neumann series gives $`|G_{w+\Lambda'}(m,n)|\le(4\lambda^{-1+c_0})^{|m-n|+1}`$ (the diagonal part has entries of modulus $`\ge\lambda^{1-c_0}`$, there are at most 4<sup>k</sup> paths with k steps from m to n, and none if k < |m−n|), and $`4\lambda^{-1+c_0}\le\lambda^{-3/4}`$; so also $`\|G_{w+\Lambda'}\|_2\le D^2\lambda^{-3/4}<\lambda^{D^\beta}`$. So every bad box j+[0,D)<sup>2</sup>, j ∈ [0,N]<sup>2</sup>, contains one of the sites k ∈ [0,2N]<sup>2</sup> with $`|v(T^kz)-e|\le\lambda^{-c_0}`$. By Lemma 9Z there are at most (2N)<sup>ε′/2</sup> such sites, and each of them lies in D<sup>2</sup> boxes. So there are at most $`D(N)^2(2N)^{\varepsilon'/2}\le N^{\varepsilon'}`$ such j.

*LDT(N).* Fix (x<sub>0</sub>,y) ∈ ℝ<sup>2</sup> and apply Lemma 10Z with b = N, z<sub>0</sub> = (x<sub>0</sub>,y) and points (x,y) with the same y. Let $`\varrho=C_R^{1/M}\lambda^{-4c_0}`$. For k ∈ V<sub>0</sub> the x near x<sub>0</sub> for which x+k<sub>1</sub>ω<sub>1</sub> has distance < ϱ from a zero of $`v(\cdot,y+k_2\omega_2)-e`$ lie in at most M discs of radius ϱ. These at most MN<sup>ε′/2</sup> discs do not cover $`\{|x-x_0|\le\lambda^{-3c_0}\}`$, since $`MN^{\varepsilon'/2}\varrho^2<\lambda^{-6c_0}`$ (as N ≤ λ<sup>c<sub>0</sub></sup>). So there is x<sub>1</sub> with $`|x_1-x_0|\le\lambda^{-3c_0}`$ and, by Lemma 8, $`|v(T^k(x_1,y))-e|\ge\lambda^{-4Mc_0}=\lambda^{-1/4}`$ for all k ∈ V<sub>0</sub>. For every Λ′ ∈ ℛ<sub>N</sub> with V ≠ ∅ the smallest singular value of S at x<sub>1</sub> is $`\ge\lambda^{3/4}-5\ge1`$, so $`|\varphi_{\Lambda'}(x_1,y)|\ge1`$. By Lemma 5, applied to φ<sub>Λ′</sub>(·,y) with w<sub>1</sub> = x<sub>1</sub>, $`\rho=\frac12\lambda^{-2c_0}`$, $`K=\lambda^{c_0/2}\ge100`$, $`a=2N^{\varepsilon'/2}\log\lambda`$, $`t=\frac12N^\beta\log\lambda>2a`$ (the disc |x−x<sub>1</sub>| < ρ lies in $`|x-x_0|<\lambda^{-2c_0}`$), the set of x with $`|x-x_1|\le\frac12\lambda^{-2.5c_0}`$ and $`|\varphi_{\Lambda'}(x,y)|\le\lambda^{-N^\beta/2}`$ is covered by at most $`\frac{16}{c_0}N^{\varepsilon'/2}`$ discs of radius $`\le\lambda^{-cN^{\beta-\varepsilon'/2}}`$, c = c<sub>0</sub>/64. The disc $`|x-x_1|\le\frac12\lambda^{-2.5c_0}`$ contains $`\{|x-x_0|\le\rho_N\}`$, because $`\lambda^{-3c_0}+\rho_N\le\frac12\lambda^{-2.5c_0}`$. By Lemma 10Z(c) the x with $`|x-x_0|\le\rho_N`$ for which (x,y) is (N,¼)-bad lie in the union of these sets over all Λ′ ∈ ℛ<sub>N</sub>. By (1.1) the sum of all radii is $`\le2^{N^{8\varepsilon'}}\cdot\frac{16}{c_0}N^{\varepsilon'/2}\lambda^{-cN^{\beta-\varepsilon'/2}}\le\lambda^{-N^\sigma}`$, because $`8\varepsilon'<\sigma<\beta-\varepsilon'/2`$ and N is large. □

## 6. The structure near a real centre; Proposition BZ

**Lemma 11Z** [changed: R2, Lemma 11; regions]**.** *Let N, λ be large and suppose that C(N) holds. Let z<sub>0</sub> ∈ ℝ<sup>2</sup>, e ∈ 𝒦, D = D(N). For every Λ′ ∈ ℛ<sub>N</sub> there is a set V = V(Λ′) ⊂ Λ′ (depending on z<sub>0</sub>, e), a union of at most 16N<sup>ε′</sup> small cells (for the pair (N,D), see 1.1), so $`|V|\le256N^{\varepsilon'}D^2`$, such that the following holds for all z ∈ ℂ<sup>2</sup> with $`|z-z_0|\le\lambda^{-5D}`$.*

*(a) $`\|G_{\Lambda'\setminus V}(z)\|\le\lambda^D`$. If V ≠ ∅, then φ<sub>Λ′</sub>(z) = det S (Lemma 3Z) is holomorphic in $`\{|z-z_0|<\lambda^{-5D}\}`$ and $`|\varphi_{\Lambda'}|\le\lambda^{2D|V|}`$ there.*

*(b) If z is (N,¼)-bad, then there is Λ′ ∈ ℛ<sub>N</sub> with $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}`$. For every Λ′ ∈ ℛ<sub>N</sub> with $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}`$ (whether z is bad or not) we have V(Λ′) ≠ ∅ and $`|\varphi_{\Lambda'}(z)|\le\lambda^{-N^\beta/2}`$.*

*(c) Let D ≤ D<sub>2</sub> ≤ √N. If all boxes w+[0,D<sub>2</sub>)<sup>2</sup>, $`w\in[-D_2,N]^2`$, are (D<sub>2</sub>,2)-good at z, then $`\|G_{\Lambda'}(z)\|\le\lambda^{D_2}`$ and, if V ≠ ∅, $`|\varphi_{\Lambda'}(z)|\ge\lambda^{-D_2|V|}`$ for every Λ′ ∈ ℛ<sub>N</sub>.*

*Proof.* Let 𝒥 be the set of all j ∈ [−D,N]<sup>2</sup> for which T<sup>j</sup> z<sub>0</sub> is (D,1)-bad. As [−D,N]<sup>2</sup> is contained in the union of the four sets w+[0,N]<sup>2</sup>, w ∈ {−D,0}<sup>2</sup>, C(N), applied at the points T<sup>w</sup> z<sub>0</sub>, gives |𝒥| ≤ 4N<sup>ε′</sup>. Let V(Λ′) be the union of all small cells which are contained in Λ′ and meet one of the boxes j+[0,D)<sup>2</sup>, j ∈ 𝒥. A box of side D meets at most four small cells, and a small cell has at most 16D<sup>2</sup> elements. This gives the bounds for V. Note that Λ′ is a union of small cells and that

(6.1) *if m ∈ Λ′∖V and w ∈ ℤ<sup>2</sup>, m ∈ w+[0,D)<sup>2</sup>, then T<sup>w</sup> z is (D,2)-good.*

Indeed, w ∈ [−D,N]<sup>2</sup>; if T<sup>w</sup> z<sub>0</sub> were (D,1)-bad, then w ∈ 𝒥 and the small cell of m would be contained in V. So T<sup>w</sup> z<sub>0</sub> is (D,1)-good, and $`|T^wz-T^wz_0|=|z-z_0|\le\lambda^{-5D}`$; use Lemma 7Z.

(a) Λ′∖V is a union of small cells, so it is 2D-granular. By Lemma L, (6.1) and (3.2) every m ∈ Λ′∖V lies in a set Q as required in Lemma 1Z (with γ = γ<sub>D</sub>). So $`\|G_{\Lambda'\setminus V}(z)\|\le4N^2\lambda^{D^\beta}\le\lambda^D`$ by (3.1) and the choice of D<sub>\*</sub>. Hence S is holomorphic in z, and by Lemma 3Z(b) $`\|S\|\le\lambda(C_v+e_0)+4+16\lambda^D\le\lambda^{2D}`$.

(b) Suppose $`\|G_{\Lambda''}(z)\|_2<\frac18\lambda^{N^\beta}`$ for all Λ″ ∈ ℛ<sub>N</sub>. Then (G1) holds with s = ¼. Let Λ′ ∈ ℛ<sub>N</sub>. V = V(Λ′) is contained in at most 16N<sup>ε′</sup> N-cells, because every small cell lies in an N-cell. Let U<sub>1</sub>, …, U<sub>p</sub> be as in Lemma L′. We apply Lemma 2Z with Λ = Λ′, V, U<sub>i</sub>, D, ℓ = g<sub>N</sub>, h = 2N<sup>β</sup>, $`\gamma'=\gamma_D-D^{-3/4}`$. Condition (i): Λ′ is g<sub>N</sub>-granular and g<sub>N</sub> ≥ 2D. Let m ∈ Λ′∖V and let $`Q=\Lambda'\cap(w+[0,D)^2)`$ be the set of Lemma L. By (6.1) T<sup>w</sup> z is (D,2)-good, so (3.3) is condition (i). Condition (ii): $`\{m\in\Lambda':\mathrm{dist}(m,V)<D\}`$ is contained in the union of the U<sub>i</sub>, because by construction this union contains all N-cells in Λ′ with distance ≤ g<sub>N</sub> from V; the rest is Lemma L′ and $`4|U_i|\,\|G_{U_i}\|\le\frac12N^2\lambda^{N^\beta}\le\lambda^h`$. Here
```math
\vartheta=\frac{2N^\beta}{g_N-D}\le4N^{-2\varepsilon'},\qquad𝒮+D+2h\le36\cdot16N^{\varepsilon'}g_N+D+4N^\beta\le CN^{1-3\varepsilon'}.
```
So Lemma 2Z gives for m, n ∈ Λ′, |m−n| ≥ N/10
```math
|G_{\Lambda'}(m,n)|\le\lambda^{-(\gamma_D-D^{-3/4}-CN^{-2\varepsilon'})|m-n|}.
```
Since D = D(N) is polylogarithmic in N and ≥ D<sub>\*</sub>, $`\gamma_D-\gamma_N-D^{-3/4}-CN^{-2\varepsilon'}\ge\frac14D^{-1/2}-D^{-3/4}-CN^{-2\varepsilon'}\ge\frac18D^{-1/2}`$ (with another C, because $`\gamma_N=\frac14+\frac14N^{-1/2}`$), and $`\frac18D^{-1/2}\frac N{10}>\log_\lambda4`$. So (G2) holds with s = ¼, and z is (N,¼)-good. This proves the first claim.

Now let $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}`$, so $`\|G_{\Lambda'}(z)\|\ge\lambda^{N^\beta}/(8N)>50\lambda^{2D}`$. By (a) V ≠ ∅. Lemma 3Z(d) with g ≤ λ<sup>D</sup> gives $`|\varphi_{\Lambda'}|\le50\lambda^{2D}|V|\lambda^{2D|V|}8N\lambda^{-N^\beta}\le\lambda^{-N^\beta/2}`$, because $`D|V|\le256N^{\varepsilon'}D^3`$ and N is large.

(c) By (3.1) $`g_N\ge2\sqrt N\ge2D_2`$. So every m ∈ Λ′ lies in a set $`Q=\Lambda'\cap(w+[0,D_2)^2)`$ as in Lemma L (at the scale D<sub>2</sub>), with $`w\in[-D_2,N]^2`$. By (3.2) and Lemma 1Z $`\|G_{\Lambda'}(z)\|\le4N^2\lambda^{D_2^\beta}\le\lambda^{D_2}`$; then use Lemma 3Z(c). □

**Lemma 12Z** [changed: R2, Lemma 12]**.** *Let N, λ be large, D = D(N), D<sub>1</sub> = D<sub>1</sub>(N), and suppose that LDT(D<sub>1</sub>) holds. Let $`z_0=(x_0,y_0)\inℝ^2`$. The set of all x ∈ ℂ, $`|x-x_0|\le\lambda^{-5D-1}`$, for which at least one of the boxes w+[0,D<sub>1</sub>)<sup>2</sup>, $`w\in[-D_1,N]^2`$, is (D<sub>1</sub>,¼)-bad at (x,y<sub>0</sub>) is contained in a union of discs with sum of radii ≤ λ<sup>−9D</sup>.*

*Proof.* $`T^w(x,y_0)=(x+w_1\omega_1,y_0+w_2\omega_2)`$. So for each w the set in question is a translate of a set as in LDT(D<sub>1</sub>), as long as $`|x-x_0|\le\rho_{D_1}`$; and $`\rho_{D_1}=\lambda^{-5D(D_1)-2}\ge\lambda^{-5D-1}`$ since $`D(D_1(N))\le D(N)-1`$ for large N. There are at most 4N<sup>2</sup> points w, so the sum of all radii is $`\le4N^2\lambda^{-D_1^\sigma}\le4N^2\lambda^{-10D}\le\lambda^{-9D}`$. □

**Proof of Proposition BZ** [changed: R2, Section 6]**.** Let (x<sub>0</sub>,y) ∈ ℝ<sup>2</sup>, z<sub>0</sub> = (x<sub>0</sub>,y), D = D(N), D<sub>1</sub> = D<sub>1</sub>(N). By Lemma 12Z, since $`\lambda^{-9D}<\lambda^{-5D-3}`$, there is x<sub>1</sub> with $`|x_1-x_0|\le\lambda^{-5D-3}`$ such that all boxes w+[0,D<sub>1</sub>)<sup>2</sup>, $`w\in[-D_1,N]^2`$, are (D<sub>1</sub>,¼)-good at (x<sub>1</sub>,y). By Lemma 11Z(c) with $`D_2=D_1\le\sqrt N`$, $`|\varphi_{\Lambda'}(x_1,y)|\ge\lambda^{-D_1|V(\Lambda')|}`$ for all Λ′ ∈ ℛ<sub>N</sub> with V(Λ′) ≠ ∅. Put $`H=512N^{\varepsilon'}D^2D_1`$; then $`\lambda^{-H}\le|\varphi_{\Lambda'}(x_1,y)|`$ and $`|\varphi_{\Lambda'}(\cdot,y)|\le\lambda^H`$ on $`|x-x_0|<\lambda^{-5D}`$. Apply Lemma 5 to φ<sub>Λ′</sub>(·,y) with w<sub>1</sub> = x<sub>1</sub>, $`\rho=\frac12\lambda^{-5D}`$, K = λ ≥ 100, a = H log λ, $`t=\frac12N^\beta\log\lambda`$ (> 2a, see below): the set of x with $`|x-x_1|\le\frac12\lambda^{-5D-1}`$ and $`|\varphi_{\Lambda'}(x,y)|\le\lambda^{-N^\beta/2}`$ is covered by at most 4H discs of radius $`\le\lambda^{-(\frac12N^\beta-2H)/(4H)}`$. For large N we have $`H\le\frac1{40}N^{2\varepsilon'}`$, because D and D<sub>1</sub> are polylogarithmic in N; so $`(\frac12N^\beta-2H)/(4H)\ge N^{\beta-2\varepsilon'}=N^{\sigma+\varepsilon'}`$. The x with $`|x-x_0|\le\rho_N=\lambda^{-5D-2}`$ satisfy $`|x-x_1|\le\frac12\lambda^{-5D-1}`$, and by Lemma 11Z(b) those for which (x,y) is (N,¼)-bad lie in the union of these sets over all Λ′ ∈ ℛ<sub>N</sub>. By (1.1) the sum of the radii is $`\le2^{N^{8\varepsilon'}}\cdot4H\lambda^{-N^{\sigma+\varepsilon'}}\le\lambda^{-N^\sigma}`$ for large N, since 8ε′ < σ. □

## 7. The extension lemma: proof of Proposition CZ [changed: R2, Section 7]

Let q be large, b = b(q), D = D(b), D<sub>1</sub> = D<sub>1</sub>(b), $`q'=\Phi(q)=6D_1`$, b′ = b(q′). Since D, D<sub>1</sub>, q′, b′ are polylogarithmic in q, we have for large q: q′ < q, D<sub>\*</sub> ≤ b′ ≤ √b (so g<sub>b</sub> ≥ 2b′ by (3.1)), and
```math
5D+3\le5D_1+2\le q^{1/3},\qquad(6D_1)^{1/3}\le5D.\qquad(7.1)
```
(The last inequality holds since $`D_1\le(10D)^{40/37}+1`$.) Suppose C(b) and LDT(D<sub>1</sub>) hold and that there is a q-datum (z<sub>0</sub>,ℰ,Q), $`z_0=(x_0,y_0)`$, at the energy λe. We construct a q′-datum at the same energy.

**Step 1.** We use Lemma 11Z with N = b and centre z<sub>0</sub>. All points (x,y) in (D3) satisfy $`|z-z_0|\le2\lambda^{-q^{1/3}}\le\lambda^{-5D}`$. So by Lemma 11Z(b) each y ∈ ℰ belongs to one of the sets
```math
ℰ_{\Lambda'}=\{y\inℰ:\exists x\inℂ,\ |x-x_0|\le\lambda^{-q^{1/3}},\ \|G_{\Lambda'}(x,y)\|_2\ge\tfrac18\lambda^{b^\beta},\ |Q(y,x)|\le\lambda^{-q^3}\},\qquad\Lambda'\inℛ_b.
```
They are compact (projections of compact sets, see 3.2), and there are at most $`2^{b^{8\varepsilon'}}`$ of them, where $`b^{8\varepsilon'}\le(2q^6)^{1/15}\le2q^{2/5}`$. So for large q there is Λ′ with $`|ℰ_{\Lambda'}|\ge2^{-2q^{2/5}}\lambda^{-q}\ge\lambda^{-\frac32q}`$. Fix it and put ℰ<sub>1</sub> = ℰ<sub>Λ′</sub>, V = V(Λ′), φ = φ<sub>Λ′</sub>. Then V ≠ ∅.

**Step 2 (zeros of φ).** Let $`\rho'=\frac12\lambda^{-5D}`$. In $`\{|x-x_0|<\rho',|y-y_0|<\rho'\}`$ φ is holomorphic and $`|\varphi|\le\lambda^{2D|V|}`$. The set of radii r for which the circle |x−x<sub>0</sub>| = r meets a disc of radius r′ has measure ≤ 2r′. So by Lemma 12Z (with N = b; note $`\frac{\rho'}{4\lambda}=\frac18\lambda^{-5D-1}`$ and $`2\lambda^{-9D}<\frac{\rho'}{8\lambda}`$) there is $`r_x\in[\frac{\rho'}{8\lambda},\frac{\rho'}{4\lambda}]`$ such that all boxes w+[0,D<sub>1</sub>)<sup>2</sup>, $`w\in[-D_1,b]^2`$, are (D<sub>1</sub>,¼)-good at (x,y<sub>0</sub>) whenever $`|x-x_0|=r_x`$. Put $`r_y=\lambda^{-5D_1}`$. By Lemma 7Z these boxes are (D<sub>1</sub>,½)-good at (x,y) for $`|x-x_0|=r_x`$, $`|y-y_0|\le r_y`$, y ∈ ℂ. As $`r_x+r_y\le\lambda^{-5D}`$ and D ≤ D<sub>1</sub> ≤ √b, Lemma 11Z(c) gives
```math
|\varphi(x,y)|\ge\lambda^{-D_1|V|}\qquad(|x-x_0|=r_x,\ |y-y_0|\le r_y).\qquad(7.2)
```
Therefore the number n of zeros of φ(·,y) in $`\{|x-x_0|<r_x\}`$ (with multiplicity) does not depend on y, $`|y-y_0|\le r_y`$. Let $`\zeta_1(y),\dots,\zeta_n(y)`$ be these zeros. The power sums $`\sum_i(\zeta_i(y)-x_0)^k=\frac1{2\pi i}\oint_{|x-x_0|=r_x}(x-x_0)^k\frac{\partial_x\varphi}{\varphi}dx`$ are holomorphic in y, and so are all symmetric polynomials of the ζ<sub>i</sub>(y). Jensen's formula in the disc of radius ρ′/2 around a point x<sub>1</sub> with $`|x_1-x_0|=r_x`$ gives $`n\log\frac{\rho'/2}{2r_x}\le(2D|V|+D_1|V|)\log\lambda`$; as $`\frac{\rho'}{4r_x}\ge\lambda`$ and 2D ≤ D<sub>1</sub>,
```math
n\le2D_1|V|\le512\,b^{\varepsilon'}D^2D_1\le q^{1/4}\qquad(7.3)
```
for large q, because $`b^{\varepsilon'}\le(2q^6)^{1/120}\le2q^{1/20}`$. In particular
```math
R(y):=\prod_{i=1}^nQ(y,\zeta_i(y))\quad\text{is holomorphic in }|y-y_0|< r_y,\qquad|R(y)|\le c_d^{\,n},\ c_d=(d+1)^2 .
```

**Step 3 (R is small on ℰ<sub>1</sub>).** Let y ∈ ℰ<sub>1</sub> and let x be as in the definition of ℰ<sub>Λ′</sub>. By (7.1), and as D<sub>1</sub> ≥ 10D, $`|x-x_0|<r_x`$ and $`|y-y_0|<r_y`$. By Lemma 11Z(b) $`|\varphi(x,y)|\le\lambda^{-b^\beta/2}`$. Let B(·) be the Blaschke product of the disc $`|x-x_0|<r_x`$ with the zeros ζ<sub>i</sub>(y). φ(·,y)/B has no zeros in the disc and modulus $`\ge\lambda^{-D_1|V|}`$ on the circle, hence also in the disc. So
```math
\lambda^{-b^\beta/2}\ge|\varphi(x,y)|\ge\lambda^{-D_1|V|}\prod_{i=1}^n\frac{|x-\zeta_i(y)|}{2r_x}.
```
Consequently n ≥ 1 and there is i with $`|x-\zeta_i(y)|\le2r_x\lambda^{-(b^\beta/2-D_1|V|)/n}\le\lambda^{-b^\beta/(4n)}\le\lambda^{-q^4}`$, since b<sup>β</sup> ≥ q<sup>5.7</sup>. Then $`|Q(y,\zeta_i(y))|\le\lambda^{-q^3}+C\lambda^{-q^4}`$ and, by (7.3),
```math
|R(y)|\le c_d^{\,n}(1+C)\lambda^{-q^3}\le\lambda^{-q^3/2}\qquad(y\inℰ_1).
```

**Step 4 (extension).** *Claim: $`|R(y)|\le\lambda^{-q^2/20}`$ for all y ∈ ℂ with $`|y-y_0|\le\frac{r_y}{4\lambda}`$.* Suppose $`|R(y_1)|>\lambda^{-q^2/20}`$ for such a y<sub>1</sub>. Apply Lemma 5 to R with w<sub>1</sub> = y<sub>1</sub>, ρ = r<sub>y</sub>/2, K = λ, $`a=\frac{q^2}{20}\log\lambda`$ (note $`c_d^{\,n}\le\lambda^{q^2/20}`$), $`t=\frac{q^3}2\log\lambda>2a`$. The set ℰ<sub>1</sub> is contained in $`\{|y-y_1|\le\frac{r_y}{2\lambda}\}`$ by (7.1). So it is covered by at most q<sup>2</sup>/5 discs of radius $`\le\lambda^{-(\frac{q^3}2-\frac{q^2}{10})/(\frac{q^2}5)}=\lambda^{-\frac52q+\frac12}`$, and $`|ℰ_1|\le\frac{2q^2}5\lambda^{-\frac52q+\frac12}<\lambda^{-\frac32q}`$ for large q, a contradiction.

**Step 5 (descent to a smaller box).** Let $`J=\{y\inℝ:|y-y_0|\le\frac{r_y}{4\lambda}\}`$. For y ∈ J there is i with $`|Q(y,\zeta_i(y))|\le\lambda^{-q^2/(20n)}\le\lambda^{-q^{3/2}}`$. Since $`\varphi(\zeta_i(y),y)=0`$, $`E\in\mathrm{spec}\,H_{\Lambda'}(\zeta_i(y),y)`$ by Lemma 3Z(a). Λ′ is g<sub>b</sub>-granular and g<sub>b</sub> ≥ 2b′. So by Lemma L (at the scale b′), (3.2) and Lemma 1Z not all boxes w+[0,b′)<sup>2</sup>, w ∈ [−b′,b]<sup>2</sup>, are (b′,2)-good at (ζ<sub>i</sub>(y),y). So J is the union of the at most 4b<sup>2</sup> compact sets
```math
J_w=\{y\in J:\exists x\inℂ,\ |x-x_0|\le r_x,\ |Q(y,x)|\le\lambda^{-q^{3/2}},\ T^w(x,y)\text{ is }(b',\tfrac14)\text{-bad}\},\quad w\in[-b',b]^2,
```
and there is w with $`|J_w|\ge|J|/(4b^2)`$.

**Step 6 (the new datum).** Let $`z_0'=(x_0',y_0')=T^wz_0\inℝ^2`$, $`ℰ'=J_w+w_2\omega_2`$, and $`Q'(y',x')=Q(y'-w_2\omega_2,x'-w_1\omega_1)`$. As T<sup>w</sup> is a translation, $`Q'(y_0'+Y,x_0'+X)=Q(y_0+Y,x_0+X)`$, so $`\|Q'\|_{z_0'}=\|Q\|_{z_0}=1`$, and (D1) holds for Q′. We have $`|ℰ'|\ge\frac{r_y}{8\lambda b^2}\ge\lambda^{-6D_1}=\lambda^{-q'}`$ by (3.1), and for y′ ∈ ℰ′ by (7.1) $`|y'-y_0'|\le r_y\le\lambda^{-q'^{1/3}}`$; this is (D2). If $`y'=y+w_2\omega_2\inℰ'`$, take x from the definition of J<sub>w</sub> and $`x'=x+w_1\omega_1`$. Then $`(x',y')=T^w(x,y)`$ is (b(q′),¼)-bad, $`|x'-x_0'|=|x-x_0|\le r_x\le\lambda^{-5D}\le\lambda^{-q'^{1/3}}`$ by (7.1), and $`|Q'(y',x')|=|Q(y,x)|\le\lambda^{-q^{3/2}}\le\lambda^{-q'^3}`$ for large q, because q′ is polylogarithmic in q. So (z<sub>0</sub>′,ℰ′,Q′) is a q′-datum. This contradicts P(q′) and proves Proposition CZ. □

## 8. The base lemma: proof of Proposition DZ [changed: R2, Section 8]

In this section q stays in a bounded interval [q<sub>D</sub>,q<sub>max</sub>], so b = b(q) is bounded, and λ → ∞. "λ large" means here: larger than a constant that depends on v, A, c<sub>ω</sub>, 𝒦, ε **and** q<sub>max</sub>. All constants C, c are independent of q<sub>max</sub>. In particular $`2^{b^2}\le\lambda^{c_0}`$ for any constant c<sub>0</sub> > 0 fixed below.

Let $`\eta_1,r_1,C_1`$ be the constants of Lemma 13 for d = 2d<sub>2</sub><sup>3</sup>, and $`c_0=\frac1{20Mr_1}`$. So
```math
c_0\le\tfrac1{16M},\qquad5Mc_0\le\tfrac14,\qquad8Mc_0\le\tfrac1{2r_1}.\qquad(8.1)
```
Let $`q\in[q_D,q_{\max}]`$, b = b(q), and suppose that (z<sub>0</sub>,ℰ,Q), $`z_0=(x_0,y_0)`$, is a q-datum at the energy λe, e ∈ 𝒦. We derive a contradiction if q<sub>D</sub> is large (depending on v, A, c<sub>ω</sub>, 𝒦, ε) and λ is large.

**Step 1.** We apply Lemma 10Z with z<sub>0</sub>, b, c<sub>0</sub> (if q<sub>D</sub> is large, then b ≥ b(q<sub>D</sub>) is as large as Lemma 10Z requires, and b ≤ λ<sup>a<sub>0</sub></sup> for large λ). The points z = (x,y) in (D3) satisfy $`|z-z_0|\le2\lambda^{-q^{1/3}}\le\lambda^{-2c_0}`$. As in Section 7, Step 1, but with Lemma 10Z(c) in place of Lemma 11Z(b), there are Λ′ ∈ ℛ<sub>b</sub> with V = V<sub>0</sub>∩Λ′ ≠ ∅, and a compact set ℰ<sub>1</sub> ⊂ ℰ with $`|ℰ_1|\ge|ℛ_b|^{-1}\lambda^{-q}\ge\lambda^{-q-1}`$ such that for every y ∈ ℰ<sub>1</sub> there is x with $`|x-x_0|\le\lambda^{-q^{1/3}}`$, $`|\varphi(x,y)|\le\lambda^{-b^\beta/2}`$ and $`|Q(y,x)|\le\lambda^{-q^3}`$; here φ = φ<sub>Λ′</sub> is as in Lemma 10Z(b), and |V| ≤ b<sup>ε′/2</sup>.

**Step 2 (the circle).** For k ∈ V the x near x<sub>0</sub> for which x+k<sub>1</sub>ω<sub>1</sub> has distance $`<\lambda^{-4c_0}`$ from a zero of $`v(\cdot,y_0+k_2\omega_2)-e`$ lie in at most M discs of radius λ<sup>−4c<sub>0</sub></sup> (Lemma 8). There are at most Mb<sup>2</sup> such discs, and the circles around x<sub>0</sub> meeting them have radii in a set of measure $`\le2Mb^2\lambda^{-4c_0}<\frac12\lambda^{-3c_0}`$; so there is $`r_x\in[\frac12\lambda^{-3c_0},\lambda^{-3c_0}]`$ such that the circle $`|x-x_0|=r_x`$ meets none of them (as r<sub>x</sub> < ½, the disc $`|x-x_0|\le r_x`$ is embedded in ℂ/ℤ). Put $`r_y=\lambda^{-5Mc_0}`$. All z = (x,y) ∈ ℂ<sup>2</sup> with $`|x-x_0|\le r_x`$, $`|y-y_0|\le r_y`$ satisfy $`|z-z_0|<\lambda^{-2c_0}`$, so Lemma 10Z applies. For $`|x-x_0|=r_x`$, $`|y-y_0|\le r_y`$ and k ∈ V Lemma 8, applied at T<sup>k</sup>(x,y<sub>0</sub>), gives
```math
|v(T^k(x,y))-e|\ge C_R^{-1}\lambda^{-4Mc_0}-C_v\lambda^{-5Mc_0}\ge\lambda^{-5Mc_0}\ge\lambda^{-1/4}.
```
So for 0 ≤ θ ≤ 1 the matrix $`\mathrm{diag}(\lambda(v(T^k(x,y))-e))_{k\in V}+\theta K`$ has smallest singular value $`\ge\lambda^{3/4}-5\ge1`$. Hence |φ| ≥ 1 for $`|x-x_0|=r_x`$, $`|y-y_0|\le r_y`$; the number n of zeros of φ(·,y) in $`|x-x_0|<r_x`$ does not depend on y, and it is the same as for θ = 0, y = y<sub>0</sub>:
```math
n=\sum_{k\in V}\#\{|x-x_0|< r_x:v(x+k_1\omega_1,y_0+k_2\omega_2)=e\}\le M|V|\le Mb^{\varepsilon'/2}\le q^{1/4}\qquad(8.2)
```
(with multiplicity; $`b^{\varepsilon'/2}\le(2q^6)^{1/240}`$ and q<sub>D</sub> is large). Let $`\zeta_1(y),\dots,\zeta_n(y)`$ be the zeros of φ(·,y) in $`|x-x_0|<r_x`$. As in Section 7, $`R(y)=\prod_{i\le n}Q(y,\zeta_i(y))`$ is holomorphic in $`|y-y_0|<r_y`$, and $`|R|\le(d+1)^{2n}\le\lambda`$.

**Step 3 (R is small on ℰ<sub>1</sub>).** Let y ∈ ℰ<sub>1</sub> and x as in Step 1; $`|x-x_0|<r_x`$, $`|y-y_0|<r_y`$. As in Section 7, Step 3 (now |φ| ≥ 1 on the circle), $`\lambda^{-b^\beta/2}\ge\prod_i\frac{|x-\zeta_i(y)|}{2r_x}`$. So n ≥ 1 and $`|x-\zeta_i(y)|\le\lambda^{-b^\beta/(2n)}\le\lambda^{-q^4}`$ for some i, as b<sup>β</sup> ≥ q<sup>5.7</sup>. Hence $`|R(y)|\le(d+1)^{2n}(1+C)\lambda^{-q^3}\le\lambda^{-q^3/2}`$ on ℰ<sub>1</sub>.

**Step 4 (extension).** *Claim: $`|R(y)|\le\lambda^{-q}`$ for y ∈ ℂ, $`|y-y_0|\le\frac14r_y\lambda^{-c_0}`$.* Suppose $`|R(y_1)|>\lambda^{-q}`$ for such a y<sub>1</sub>. Apply Lemma 5 to R with w<sub>1</sub> = y<sub>1</sub>, ρ = r<sub>y</sub>/2, $`K=\lambda^{c_0}\ge100`$, a = q log λ, $`t=\frac12q^3\log\lambda>2a`$. By (D2) ℰ<sub>1</sub> lies in $`\{|y-y_0|\le\lambda^{-q^{1/3}}\}\subset\{|y-y_1|\le\frac12r_y\lambda^{-c_0}\}`$, because $`5Mc_0+c_0<1<q^{1/3}`$. So
```math
\lambda^{-q-1}\le|ℰ_1|\le\frac{8q}{c_0}\lambda^{-(\frac12q^3-2q)\frac{c_0}{4q}}=\frac{8q}{c_0}\lambda^{-(\frac{q^2}8-\frac12)c_0} .
```
If q<sub>D</sub> is large, then $`(\frac{q^2}8-\frac12)c_0\ge3q`$ for all q ≥ q<sub>D</sub>, and this is a contradiction for large λ.

**Step 5 (a level curve of v would be almost algebraic).** Let $`I_0=\{y\inℝ:|y-y_0|\le\frac14r_y\lambda^{-c_0}\}`$; $`|I_0|\ge\lambda^{-7Mc_0}`$. By the claim n ≥ 1 (for n = 0 we would have R ≡ 1), by (8.2) n ≤ q<sup>1/4</sup>, and for every y ∈ I<sub>0</sub> there is x (one of the ζ<sub>i</sub>(y)) with
```math
|x-x_0|\le r_x,\qquad\varphi(x,y)=0,\qquad|Q(y,x)|\le\lambda^{-q/n}\le\lambda^{-2}.
```
As φ(x,y) = 0, the matrix S is singular, so by Lemma 10Z(b) $`\lambda|v(T^k(x,y))-e|\le\|K\|\le5`$ for some k ∈ V. So I<sub>0</sub> is the union of the at most b<sup>2</sup> compact sets
```math
I_{0,k}=\{y\in I_0:\exists x\inℂ,\ |x-x_0|\le r_x,\ |Q(y,x)|\le\lambda^{-2},\ |v(T^k(x,y))-e|\le5/\lambda\},\quad k\in V,
```
and there is k with $`|I_{0,k}|\ge|I_0|/b^2\ge\lambda^{-8Mc_0}`$. Fix it, and let $`z_0'=(x_0',y_0')=T^kz_0`$ and $`Q'(y',x')=Q(y'-k_2\omega_2,x'-k_1\omega_1)`$ as in Section 7, Step 6; so deg Q′ ≤ d, $`\|Q'\|_{z_0'}=1`$. For y ∈ I<sub>0,k</sub>, x as in the definition and $`(x',y')=T^k(x,y)`$ we have
```math
|y'-y_0'|\le r_y\le\eta_1,\quad|x'-x_0'|\le r_x\le\eta_1,\quad|v(x',y')-e|\le\tfrac5\lambda,\quad|Q'(y',x')|\le\lambda^{-2}\le\tfrac5\lambda .
```
By Lemma 13 with δ = 5/λ
```math
\lambda^{-8Mc_0}\le|I_{0,k}|\le C_1(5/\lambda)^{1/r_1}.
```
By (8.1) $`\lambda^{-8Mc_0}\ge\lambda^{-1/(2r_1)}`$. This is a contradiction for large λ. So there is no q-datum, and Proposition DZ is proved. □

## 9. The other scales: proof of Proposition EZ [changed: R2, Section 9]

Let N, λ be large, N ≥ λ<sup>a′</sup>, $`q=q(N)=2A_1\log N`$, D = D(N) = b(q), and assume LDT(D) and P(q). Then
```math
\log\lambda\le\tfrac1{a'}\log N,\qquad N\le\lambda^q,\qquad D^\sigma\ge q^{6\sigma}\ge q^{5.5}.\qquad(9.1)
```
Let e ∈ 𝒦. *We apply Proposition KZ separately for every Λ″ ∈ ℛ<sub>D</sub>*, with
```math
𝔅=𝔅_{\Lambda''}=\{z\inℝ^2:z\text{ is not }(D,1)\text{-good for }\Lambda''\},\qquad\delta=\lambda^{-\frac12D^\sigma},\qquad\delta_1=\lambda^{-2q^3}.
```
𝔅 is invariant under ℤ<sup>2</sup>. By (9.1) $`(\delta_1/N)^{C_3}\ge\lambda^{-C_3(2q^3+q)}\ge\delta`$. We may assume $`\omega_1,\omega_2\in[0,1)`$ (adding integers to ω<sub>1</sub>, ω<sub>2</sub> does not change v∘T<sup>k</sup>).

*Polynomial approximation.* Since v is analytic, $`|\hat v(n)|\le Ce^{-c|n|}`$, n ∈ ℤ<sup>2</sup>. Truncate the Fourier series of v at |n| ≤ C<sub>2</sub>D log λ and replace the exponentials $`e^{2\pi i(n_1t+n_2t')}`$ by Taylor polynomials of degree $`\lceil C_2'D^2\log\lambda\rceil`$ in n<sub>1</sub>t+n<sub>2</sub>t′. For suitable constants C<sub>2</sub>, C<sub>2</sub>′ this gives a real polynomial ṽ of degree ≤ CD<sup>2</sup> log λ with $`|\tilde v(t,t')-v(t,t')|\le\lambda^{-10D}`$ for real |t|, |t′| ≤ D+2: the omitted terms of the series are $`\le C\lambda^{-cC_2D}`$, the arguments of the exponentials are ≤ Θ := CD<sup>2</sup> log λ, and the error of the Taylor polynomials was estimated in the proof of Lemma 9Z. For |s| ≤ 1, |X| ≤ 2, k ∈ [0,D)<sup>2</sup> we have $`|X+k_1\omega_1|\le D+2`$ and $`|s+k_2\omega_2|\le D+2`$.

The conditions that (X,s) is (D,½)-good for Λ″, for the potential ṽ, are finitely many inequalities P<sub>i</sub>(s,X) > 0 with real polynomials P<sub>i</sub>: with $`𝖬=\lambda\,\mathrm{diag}(\tilde v(X+k_1\omega_1,\,s+k_2\omega_2))_{k\in\Lambda''}+R_{\Lambda''}\Delta R_{\Lambda''}-E`$ they are
```math
\tfrac14\lambda^{2D^\beta}(\det𝖬)^2-\|\mathrm{adj}\,𝖬\|_2^2>0,\qquad\tfrac14\lambda^{-2\gamma_D|m-n|}(\det𝖬)^2-(\mathrm{adj}\,𝖬)_{mn}^2>0
```
for m, n ∈ Λ″, |m−n| ≥ D/10. (If det 𝖬 = 0, the first inequality fails.) There are at most 1+D<sup>4</sup> of them, of degree ≤ CD<sup>4</sup> log λ. Let P = ∏<sub>i</sub> P<sub>i</sub>. By (9.1) $`\deg P\le CD^8\log\lambda\le C(\log N)^{49}\le𝒟=\lceil(\log N)^{60}\rceil`$. By Lemma 7Z, for |s| ≤ 1, |X| ≤ 2:
```math
\begin{aligned}&(X,s)\in𝔅_{\Lambda''}\ \Rightarrow\ P_i(s,X)\le0\text{ for some }i;\\&P_i(s,X)\le0\text{ for some }i\ \Rightarrow\ (X,s)\text{ is }(D,\tfrac14)\text{-bad}.\end{aligned}\qquad(9.2)
```
By LDT(D), covering [−2,2] by at most 4ρ<sub>D</sub><sup>−1</sup> discs of radius ρ<sub>D</sub> with real centres, for every real s
```math
|\{X\in[-2,2]:(X,s)\text{ is }(D,\tfrac14)\text{-bad}\}|\le4\lambda^{5D(D)+2}\cdot2\lambda^{-D^\sigma}<\delta,\qquad(9.3)
```
where D(D) is the function D(·) of 3.1 at the integer D; it is polylogarithmic in D, so $`5D(D)+2+\log_\lambda8<\frac12D^\sigma`$.

*(K1).* Let $`(X,s)\in𝔅_{\Lambda''}\cap[0,1)^2`$. By (9.2) P<sub>i</sub>(s,X) ≤ 0 for some i. By (9.3) and (9.2) there is X′ ∈ [X,X+δ] with P<sub>i′</sub>(s,X′) > 0 for all i′. So P(s,·) ≠ 0, and P<sub>i</sub>(s,·), hence P(s,·), has a zero in [X,X+δ].

*(K2).* Let I″, ξ be as in (K2) and suppose that B has degree ≤ d, maximal coefficient 1, and $`|B(s,\xi(s))|\le2\delta_1`$ on I″. For every s ∈ I″ we have P(s,ξ(s)) = 0, so by (9.2) (ξ(s),s) is (D,¼)-bad. Let $`\ell_1=N^{-2A-2}\lambda^{-q^{1/3}}`$; for N large ℓ<sub>1</sub> ≤ t<sub>0</sub>. Take y<sub>0</sub> with $`ℰ:=[y_0,y_0+\ell_1]\subset I''`$, x<sub>0</sub> = ξ(y<sub>0</sub>), $`z_0=(x_0,y_0)`$ and $`Q(y,x)=B(y,x)/\|B\|_{z_0}`$. We claim that (z<sub>0</sub>,ℰ,Q) is a q-datum. (D1) is clear; moreover $`\|B\|_{z_0}\ge c`$, because |z<sub>0</sub>| ≤ 3. (D2): $`\ell_1\le\lambda^{-q^{1/3}}`$, and $`\ell_1\ge\lambda^{-(2A+2)\log N-q^{1/3}}\ge\lambda^{-q}`$, because $`(2A+2)\log N\le\frac q2`$ (A<sub>1</sub> = 2A+4, λ ≥ e) and $`q^{1/3}\le\frac q2`$. (D3): let y ∈ ℰ and x = ξ(y). Then (x,y) is (b(q),¼)-bad; $`|x-x_0|\le\ell_1C_4/t_0\le\lambda^{-q^{1/3}}`$; and $`|Q(y,x)|\le C\delta_1\le\lambda^{-q^3}`$. This contradicts P(q).

So Proposition KZ applies: $`\#\{j\in[0,N]^2:T^jz\in𝔅_{\Lambda''}\}\le N^{\varepsilon'/2}`$ for all z ∈ ℝ<sup>2</sup> and all Λ″ ∈ ℛ<sub>D</sub>. A point is (D,1)-bad if and only if it lies in one of the sets 𝔅<sub>Λ″</sub>. By (1.1) and $`D^{8\varepsilon'}\le(2q^6)^{1/15}\le C(\log N)^{2/5}`$
```math
\#\{j\in[0,N]^2:T^jz\text{ is }(D,1)\text{-bad}\}\le2^{D^{8\varepsilon'}}N^{\varepsilon'/2}\le N^{\varepsilon'}
```
for large N. This is C(N). □

## 10. End of the proof of Theorems 1Z and 2Z

### 10.1 The induction

**Proposition FZ** [unchanged: R2, 10.1]**.** *There are N<sub>0</sub>, λ<sub>0</sub> depending on v, A, c<sub>ω</sub>, 𝒦, ε only such that C(N) and LDT(N) hold for all N ≥ N<sub>0</sub> and λ ≥ λ<sub>0</sub>.*

*Proof.* Let N<sub>0</sub> be larger than the thresholds for N in Propositions AZ, BZ, EZ. Choose q<sub>\*</sub> ≥ q<sub>D</sub> so large that Proposition CZ holds for all q ≥ q<sub>\*</sub> and that
```math
D_1(b(q_*))\ge N_0,\qquad\Phi(q_*)\ge q_D .
```
Take $`\lambda_0\ge\lambda_D(q_*)`$ so large that Propositions AZ, BZ, CZ, EZ apply for λ ≥ λ<sub>0</sub>, and that for N > λ<sub>0</sub><sup>a′</sup> we have q(N) ≥ q<sub>\*</sub>, D(N) < N and D<sub>1</sub>(N) < N. For q ≥ q<sub>\*</sub> we have $`D_1(b(q))\le\Phi(q)<q\le b(q)`$. So for N > λ<sub>0</sub><sup>a′</sup> we have $`N>D(N)=b(q(N))\ge b(q_*)\ge D_1(b(q_*))\ge N_0`$; in particular $`\lambda_0^{a'}\ge N_0`$. Let λ ≥ λ<sub>0</sub>. We prove C(N) and LDT(N) by induction on N ≥ N<sub>0</sub>. For N ≤ λ<sup>a′</sup> this is Proposition AZ. Let N > λ<sup>a′</sup> and suppose C(N′), LDT(N′) for all N<sub>0</sub> ≤ N′ < N.

*P(q(N)) holds.* Put $`q_0=q(N)\ge q_*`$ and $`q_{i+1}=\Phi(q_i)`$ as long as q<sub>i</sub> ≥ q<sub>\*</sub>. As Φ(q) < q and Φ has integer values, there is a first index i<sub>\*</sub> ≥ 1 with $`q_{i_*}<q_*`$, and $`q_{i_*}=\Phi(q_{i_*-1})\ge\Phi(q_*)\ge q_D`$. So P(q<sub>i<sub>\*</sub></sub>) holds by Proposition DZ with q<sub>max</sub> = q<sub>\*</sub>. For i < i<sub>\*</sub> we have $`N_0\le D_1(b(q_*))\le D_1(b(q_i))\le b(q_i)\le b(q_0)=D(N)<N`$. So C(b(q<sub>i</sub>)) and LDT(D<sub>1</sub>(b(q<sub>i</sub>))) hold by the induction hypothesis, and Proposition CZ gives successively P(q<sub>i<sub>\*</sub>−1</sub>), …, P(q<sub>0</sub>).

Since N<sub>0</sub> ≤ D(N) < N, LDT(D(N)) holds, and Proposition EZ gives C(N). Since $`N_0\le D_1(N)<N`$, LDT(D<sub>1</sub>(N)) holds, and Proposition BZ gives LDT(N). □

*Proof of Theorem 2Z.* By Proposition FZ, C(N) and LDT(N) hold for N ≥ N<sub>0</sub>, λ ≥ λ<sub>0</sub>. The parameters β, σ, γ<sub>N</sub> were defined for ε ≤ ½; for ε > ½ the word "good" is meant with the parameters of ε = ½, and the theorem for ε follows from the theorem for ½. So let ε ≤ ½. The counting statement is C(N). For real y cover [0,1] by at most ρ<sub>N</sub><sup>−1</sup> intervals of length 2ρ<sub>N</sub>; by LDT(N) (the trace of a disc on ℝ has length at most twice the radius)
```math
\mathrm{mes}\{x\in𝕋:(x,y)\text{ is }(N,\tfrac14)\text{-bad}\}\le2\rho_N^{-1}\lambda^{-N^\sigma}=2\lambda^{5D(N)+2-N^\sigma}\le\lambda^{-N^\sigma/2}\le\lambda^{-N^{1-\varepsilon}}\qquad(10.1)
```
for N ≥ N<sub>0</sub> (increase N<sub>0</sub> if necessary), since $`\sigma=1-9\varepsilon'>1-\varepsilon`$. (If $`𝒦\not\subset[-e_0,e_0]`$, note that for |e| > e<sub>0</sub> all |v−e| ≥ 1, and for large λ all boxes are good by the Neumann series, as in the proof of Proposition AZ.) □

### 10.2 The integrated density of states [changed: R2, 10.2]

*Equidistribution.* For every z ∈ 𝕋<sup>2</sup>, $`L^{-2}\sum_{j\in[0,L)^2}f(T^jz)\to\int_{𝕋^2}f`$ for all f ∈ C(𝕋<sup>2</sup>). It suffices to take $`f(x,y)=e^{2\pi i(ax+by)}`$, $`(a,b)\inℤ^2\setminus\{0\}`$; then the sum is $`f(z)\sum_{j_1<L}e^{2\pi iaj_1\omega_1}\sum_{j_2<L}e^{2\pi ibj_2\omega_2}`$, and one of the two factors is bounded, because ω<sub>1</sub>, ω<sub>2</sub> are irrational. Hence $`\limsup_LL^{-2}\#\{j\in[0,L)^2:T^jz\inℱ\}\le\mathrm{mes}\,ℱ`$ for closed ℱ ⊂ 𝕋<sup>2</sup>.

*Existence of the IDS.* Let 𝗇<sub>L,z</sub> be the normalized counting measure of the eigenvalues of $`H_{[0,L)^2}(z)`$. For a polynomial f, $`\int f\,d𝗇_{L,z}=L^{-2}\sum_{j\in[0,L)^2}\langle\delta_0,f(H(T^jz))\delta_0\rangle+O_f(\frac1L)`$, and $`z\mapsto\langle\delta_0,f(H(z))\delta_0\rangle`$ is continuous on 𝕋<sup>2</sup>. So 𝗇<sub>L,z</sub> converges weakly to a probability measure 𝗇 independent of z.

We increase N<sub>0</sub> once more, if necessary, so that (10.1) holds and N<sub>0</sub> ≥ 115. Then $`64N^2\lambda^{-N/8}\le\frac12`$ for all N ≥ N<sub>0</sub> and λ ≥ e. λ<sub>0</sub> is not changed.

**Lemma 17Z** [changed: R2, Lemma 17; boundary terms]**.** *Let λ ≥ λ<sub>0</sub>, N ≥ N<sub>0</sub>, E ∈ λ𝒦 and $`J_N=(E-\lambda^{-4N},E+\lambda^{-4N})`$. Then $`𝗇(J_N)\le2\lambda^{-N^\sigma/2}`$.*

*Proof.* Fix z ∈ ℝ<sup>2</sup> and L > N, and let ψ run through an orthonormal basis of eigenvectors of $`H_{[0,L)^2}(z)`$, with eigenvalues E<sub>ψ</sub>. For m ∈ [0,L)<sup>2</sup> let $`Q_m=w(m)+[0,N)^2`$, $`w(m)=m-(\lfloor\frac N2\rfloor,\lfloor\frac N2\rfloor)`$, and let ℳ be the set of those m for which Q<sub>m</sub> is not contained in [0,L)<sup>2</sup> or T<sup>w(m)</sup> z is (N,¼)-bad (at the energy E). Let E<sub>ψ</sub> ∈ J<sub>N</sub> and m ∈ [0,L)<sup>2</sup>∖ℳ. As $`|E_\psi-E|\le\lambda^{-4N}`$ and $`\|(H_{Q_m}(z)-E)^{-1}\|\le\lambda^{N^\beta}`$, Lemma 4Z shows that E<sub>ψ</sub> is not an eigenvalue of H<sub>Q<sub>m</sub></sub>(z) and that $`\|(H_{Q_m}(z)-E_\psi)^{-1}-(H_{Q_m}(z)-E)^{-1}\|_2\le2\lambda^{2N^\beta-4N}\le\lambda^{-N}`$. For the boundary pairs (q,q′) of Q<sub>m</sub> in [0,L)<sup>2</sup> we have $`|m-q|\ge\frac N2-1\ge\frac N4`$, so $`|(H_{Q_m}(z)-E_\psi)^{-1}(m,q)|\le2\lambda^{-N/16}`$ by (G2). There are at most 4N boundary pairs, so (1.3) with f = 0 and the Cauchy–Schwarz inequality give
```math
|\psi(m)|^2\le16N\lambda^{-N/8}\sum_{(q,q')\in\partial Q_m}|\psi(q')|^2 .
```
A given q′ occurs here for at most 4N values of m: there are four choices of q ∼ q′, and then q lies in the first or last column (or row) of Q<sub>m</sub> which is next to q′, so one coordinate of m is determined and there are at most N possibilities for the other one. So $`\sum_{m\notinℳ}|\psi(m)|^2\le64N^2\lambda^{-N/8}\le\frac12`$, i.e. $`\sum_{m\inℳ}|\psi(m)|^2\ge\frac12`$. Summing over all ψ with E<sub>ψ</sub> ∈ J<sub>N</sub> and using $`\sum_\psi|\psi(m)|^2=1`$ we get
```math
\tfrac12\#\{\psi:E_\psi\in J_N\}\le|ℳ|\le2NL+\#\{w\in[0,L)^2:T^wz\text{ is }(N,\tfrac14)\text{-bad}\}.
```
Divide by L<sup>2</sup> and let L → ∞. The set of bad points is closed (see 3.2) and has measure $`\le\lambda^{-N^\sigma/2}`$ in 𝕋<sup>2</sup> by (10.1) and Fubini. So by equidistribution $`𝗇(J_N)\le\liminf_L𝗇_{L,z}(J_N)\le2\lambda^{-N^\sigma/2}`$. □

*Proof of Theorem 1Z.* The case ε > ½ follows from ε = ½. All spectra lie in $`[-\lambda\|v\|_\infty-4,\lambda\|v\|_\infty+4]`$. We may assume λ<sub>0</sub> ≥ 5; then this interval is contained in $`(-\lambda e_0+\frac12,\lambda e_0-\frac12)`$.

Let E ∈ λ𝒦, E′ ∈ ℝ, $`0<h=|E-E'|\le\frac12`$. If |E| > λe<sub>0</sub>, then the interval between E and E′ contains no point of the spectra, and k(E) = k(E′). So let |E| ≤ λe<sub>0</sub>; we may replace 𝒦 by $`𝒦\cap[-e_0,e_0]`$. If $`2h\le\lambda^{-4N_0}`$, let N ≥ N<sub>0</sub> be maximal with 2h ≤ λ<sup>−4N</sup>. Then $`N+1>\frac{\log(1/(2h))}{4\log\lambda}`$, the interval between E and E′ (including both end points) lies in J<sub>N</sub>, and by Lemma 17Z $`|k(E')-k(E)|\le𝗇(J_N)\le2\lambda^{-N^\sigma/2}\le2\exp(-c_\lambda(\log\frac1h)^\sigma)\le C\exp(-(\log\frac1h)^{1-\varepsilon})`$, since σ > 1−ε. For $`2h>\lambda^{-4N_0}`$ the inequality holds with a suitable C.

If v satisfies (H), take $`𝒦=[-e_0,e_0]`$. The inequality is symmetric in E, E′, so it is proved if one of the two energies belongs to λ𝒦. If neither does, then the interval between them contains no point of the spectra, because $`|E-E'|\le\frac12<2\lambda e_0`$, and k(E) = k(E′). □

*Proof of Corollary Z.* (1) By [R2, Proposition 1(i)] v satisfies (H). (2) By [R2, Proposition 1(iii),(i)] v is non-algebraic at all levels except finitely many, e<sub>1</sub>, …, e<sub>J</sub>. Apply Theorem 1Z with $`𝒦=\{e\in[-e_0,e_0]:\min_i|e-e_i|\ge\varrho\}`$. For |e| > e<sub>0</sub> there is nothing to prove, as above. □

## 11. Scope, sources, novelty, numerical tests

### 11.1 What this does and does not settle

*Settled.* For the operators of 0.1 on ℓ<sup>2</sup>(ℤ<sup>2</sup>), for any two Diophantine numbers ω<sub>1</sub>, ω<sub>2</sub> (any exponent A, no joint condition), and for every real analytic v on 𝕋<sup>2</sup> that satisfies (H): the IDS has the modulus of continuity $`C\exp(-(\log\frac1h)^{1-\varepsilon})`$ for $`\lambda\ge\lambda_0(v,A,c_\omega,\varepsilon)`$, and at every energy the large deviation estimate for the Green's functions of boxes of side N holds with the exponent 1−ε. For trigonometric polynomials (H) means: v is not constant on any segment. For all other trigonometric polynomials that are not of the form u(ax + b y) the same is proved at all energies λe with e at a distance ≥ ϱ from a finite set.

*Not settled.*

1. *Energies near a level at which v is constant on a segment.* The segment lies on a line {ax + b y = c} with (a,b) ∈ ℤ<sup>2</sup> primitive ([R2, Proposition 1(ii)]). If ab = 0, e.g. v(x,0) = e<sub>\*</sub> for all x, then for z = (x,0) and E = λe<sub>\*</sub> a whole row of sites is resonant. If no other site near this row is resonant, then for fixed even D and λ → ∞ the Green's function of a box [0,D)<sup>2</sup> on this row tends to that of the free Laplacian on [0,D), which does not decay; for odd D the free Laplacian on [0,D) has the eigenvalue 0, and the Green's function is at least of the order λ on the row. In both cases all boxes of side D along the row are bad for large λ, and the counting statement C(N) is false for the first scales. Such energies need another method. If ab ≠ 0, one would need a Diophantine condition on the pair (ω<sub>1</sub>,ω<sub>2</sub>) (for ω<sub>1</sub> = ω<sub>2</sub> and a = −b a whole diagonal of sites is resonant) and second order perturbation theory as in the supplement to [R2]; I have not carried this out.
2. *Real analytic v which are equal to a constant on a branch, at a real point, of an irreducible complex algebraic curve that is not a real line*, as in [R2, 11.1].
3. *Potentials v = u(ax + b y).* Then $`v(T^nz)=u(X+n_1a\omega_1+n_2b\omega_2)`$, X = ax + b y, is a potential with one phase, and every level set of v consists of lines. This is a different model; see 11.3.
4. *Lattices ℤ<sup>d</sup> and tori 𝕋<sup>b</sup> of higher dimension.* Proposition KZ is a statement about curves in 𝕋<sup>2</sup>.
5. *Localization.* Theorem 2Z is a statement at a fixed energy. Nothing is claimed about eigenfunctions.
6. *Hölder continuity, and λ<sub>0</sub> independent of ε*: as in [R1, 11.1].
7. The constants are not effective: Lemmas 8 and 13 use compactness.

### 11.2 What is new and what is due to others

Papers are quoted by the numbers of 11.3.

*Due to others.*

* The model, the first large deviation estimate for it and Anderson localization: Bourgain, Goldstein and Schlag [2]. Regularity of the IDS of this model: Schlag (Comm. Math. Phys. 223 (2001), 47–65) and Bourgain (GAFA 17 (2007), 682–706); I know these two papers only through other sources, see 11.3. Explicit exponents: Liu [1].
* The scheme "a sublinear bound for the number of bad boxes in every box ⇒ large deviation estimate (Schur complement and an estimate of Cartan type) ⇒ modulus of continuity": [2], Schlag, Bourgain; Liu [1] in general and with explicit exponents (there a bound N<sup>1−δ</sup> for the number of bad boxes gives the exponent δ<sup>2</sup>−ε for the model considered here). In [2] and [1] "elementary regions" are used where the present text uses the class ℛ<sub>N</sub>; the property of regions that is proved in Lemma L replaces the "width" in [1, Section 2].
* Bounds for the number of orbit points T<sup>n</sup> z, n ∈ [0,N]<sup>2</sup>, near a curve: [2, Lemma 3.3] gives N<sup>1−δ<sub>0</sub></sup> for semialgebraic sets with small sections, under an arithmetic condition on (ω<sub>1</sub>,ω<sub>2</sub>) that excludes a set of measure ≤ N<sup>−c</sup> at the scale N; the proof considers triangles of small diameter and small area with vertices in the orbit. Bourgain and Kachkovskiy [3, Theorem 5.1] prove the bound N<sup>3/4+3δ</sup> for ω<sub>1</sub> = ω<sub>2</sub> = ω with $`\|k\omega\|\ge c|k|^{-1-\delta}`$ and semialgebraic sets that contain no long segment. Liu [1, Lemma 8.10] uses this for two Diophantine numbers; it is the source of his exponent 1/16. It is the direct predecessor of Proposition KZ.
* The determinant method: Bombieri and Pila; versions with several parameters and with auxiliary hypersurfaces that are successively independent: Pila, Pila and Wilkie, Heath-Brown, Marmon and others. I know it from [4].
* From [R1], [R2]: the structure of the whole proof, Lemmas 5–14, the integer points and the exact vanishing of a resultant at the orbit points, the extension lemma, the hypothesis (H) (whose origin is described in [R2, 11.2]).
* Another AI agent of this project proposed to treat this model, with the remark that the orbit points near a curve are again integer points near a curve on a torus.

*New, to my knowledge.* (i) Theorems 1Z, 2Z and Corollary Z. (ii) Proposition KZ: a two-parameter orbit visits a set which is close to a curve, but nowhere close to an algebraic curve of bounded degree, at most N<sup>ε′/2</sup> times. Its proof uses three "independent" hypersurfaces in ℤ<sup>4</sup>, and all determinants are expanded in one variable only (Lemma 15Z), so that no parametrization of surfaces is needed. (iii) The use of all unions of cells of one grid at each scale, with the envelopes of Lemma L′, in place of elementary regions of many shapes. (iv) The combination with [R2]: the base lemma and the extension lemma for regions in ℤ<sup>2</sup>.

### 11.3 Sources read, and the previous state of the art

*The model of this text.* "Exponent s" means the modulus of continuity $`\exp(-c(\log\frac1h)^s)`$.

[1] W. Liu, *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*, Anal. PDE 15 (2022), no. 8, 2061–2108 (published version read; in arXiv:2007.00578v1 the numbers are those in brackets). Theorem 3.28 [3.21]: if v is not constant on any line segment and $`\|k\omega_i\|\ge\tau|k|^{-\kappa}`$, i = 1, 2, with 1 ≤ κ < 13/12, then for $`\lambda>\lambda_0(\varepsilon,\kappa,\tau,v)`$ the IDS has the exponent $`(\frac{13}4-3\kappa)^2-\varepsilon`$. Corollary 3.29 [3.22]: 1/16−ε for almost every (ω<sub>1</sub>,ω<sub>2</sub>), λ > λ<sub>0</sub>(ε,ω,v). The introduction (p. 2063) says that no explicit exponent was known for lattices of dimension > 1.
[2] J. Bourgain, M. Goldstein, W. Schlag, *Anderson localization for Schrödinger operators on ℤ<sup>2</sup> with quasi-periodic potential*, Acta Math. 188 (2002), 41–86 (read: introduction, Section 3, Section 4 up to Proposition 4.6, Theorem 6.2). Hypothesis (4.2): v is not constant on any horizontal and on any vertical line. Proposition 4.6: for every (ω<sub>1</sub>,ω<sub>2</sub>) in a set of full measure and λ ≥ λ<sub>0</sub>(v,ω), a large deviation estimate exp(−N<sup>ϱ</sup>) with some ϱ ∈ (0,1) which is not specified. Theorem 6.2: localization outside a set of (ω<sub>1</sub>,ω<sub>2</sub>) of small measure. No statement on the IDS.
* Schlag, Comm. Math. Phys. 223 (2001): not openly available. According to the abstract and to the introductions of L. Ge, J. You, X. Zhao (arXiv:2009.08004v1) and H. Cao, Y. Shi, Z. Zhang (arXiv:2603.07180v2) it proves for this model a modulus of continuity with some exponent s ∈ (0,1); no source that I have seen gives its value. The same holds for Bourgain, GAFA 17 (2007).
[3] J. Bourgain, I. Kachkovskiy, *Anderson localization for two interacting quasiperiodic particles*, GAFA 29 (2019), 3–43; arXiv:1811.09692v2 read (main results; an auditor of this text also read Theorem 5.1 with its proof). Theorem 2.2 and Remark 2.4(2): localization for ω<sub>1</sub> = ω<sub>2</sub> and v not constant on any segment. No statement on the IDS.
* For potentials with *one* phase on ℤ<sup>d</sup>, v(θ+n·ω), exponents 1−ε ([1, Theorem 3.16]) and Hölder continuity (Ge, You and Zhao; Cao, Shi and Zhang, papers quoted above) are known. They do not concern the model of this text.
* S. Jitomirskaya, W. Liu, Y. Shi, *Anderson localization for multi-frequency quasi-periodic operators on ℤ<sup>d</sup>*, GAFA 30 (2020), 457–481; arXiv:1908.03805v1 (added after the audits, read by an auditor). It contains the model of this text (Example 0 with d = 2) and proves, for frequencies outside a set of small measure, a large deviation estimate with an exponent in (0,1) that is not specified (Theorem 4.1) and localization (Theorem 1.1), if v is not constant on any horizontal and on any vertical line. No statement on the IDS.

*Comparison.* For separable potentials f(x)+g(y) the operator is a sum of two commuting one-dimensional ones and the IDS is the convolution of the two one-dimensional IDS; so it is Hölder continuous for large λ, because k<sub>f</sub> is (Lyapunov exponents are positive at all energies for large λ by Sorets and Spencer, and positivity implies Hölder continuity: Goldstein and Schlag, Ann. of Math. 154 (2001), for strongly Diophantine frequencies; R. Han, W. Schlag, arXiv:2511.07607v2, Theorem 1.1, for all Diophantine ones). Apart from this case I found no exponent larger than 1/16 for a potential on ℤ<sup>2</sup> that depends on both phases (searches in arXiv, zbMATH Open, Hexagon and with a web search engine on 30 December 2026). Theorem 1Z improves the exponent to 1−ε and holds for all Diophantine ω<sub>1</sub>, ω<sub>2</sub>, not only for exponents κ < 13/12 or almost all ω. For trigonometric polynomials the hypothesis on v is the same as in [1]; for general real analytic v it is stronger. The threshold λ<sub>0</sub> depends on ε in [1] too. Theorem 3.28 of [1] also allows, in place of the hopping term, self-adjoint long-range hopping with exponentially decaying coefficients; here only nearest-neighbour hopping is treated.

*Methods.* [4] T. F. Bloom, J. D. Lichtman, *The Bombieri–Pila determinant method*, arXiv:2312.12890v3; Essential Number Theory 4 (2025), 327–348.
[5] For (F1) in 4.6: J. S. Milne, *Algebraic Geometry*, version 6.10 (11 November 2024), on the author's page, Theorem 3.42, p. 76 (all components of W∩{F = 0} have codimension 1 in W); J. Heintz, *Definability and fast quantifier elimination in algebraically closed fields*, Theor. Comput. Sci. 24 (1983), 239–277, Theorem 1, p. 251 (Bezout's inequality $`\deg(V\cap W)\le\deg V\cdot\deg W`$), read in L. M. Pardo, D. Sebastián, arXiv:2012.15296v2, Definition 3, Proposition 2.9 vi) and Theorem 2.14.

### 11.4 Numerical tests (not part of the proof)

* `checks/part-3/visits3.py`: for $`v=\cos2\pi x+a\cos2\pi y+b\cos2\pi(x+y)`$ with three pairs (a,b) and three pairs (ω<sub>1</sub>,ω<sub>2</sub>), one of them with ω<sub>1</sub> = ω<sub>2</sub>, and N ∈ {30,100,300}, start points and levels were chosen such that three visits $`v(T^{n_i}z)=e`$, n<sub>i</sub> ∈ [0,N]<sup>2</sup>, are forced (there are three parameters x, y, e). In 41925 solved cases the total number of n ∈ [0,N]<sup>2</sup> with $`|v(T^nz)-e|\le N^{-2}`$ was at most 9, with N<sup>−3</sup> at most 5, with N<sup>−4</sup> at most 4 (the last threshold is $`\max(N^{-4},10^{-10})`$). This is consistent with Lemma 9Z.
* Before the audits two other AI agents checked all proofs of Sections 0–10; their remarks on the wording and on the order of the constants are worked in. Their tests with small parameters (Lemma L in 5·10<sup>5</sup> positions; the walk of Lemma 2Z; the recursion and the covering in Lemma 14b; the exponent 𝒢 in Lemma 15Z, which is attained for random data; the determinants of Claims 1 and 2 for small degrees; the resultants R<sub>i</sub> in all cases; the dimension n<sub>3</sub> and the degree of B<sub>3</sub> for several surfaces; all inequalities between the exponents and between $`\kappa,d_1,d_2,d_3`$ in exact arithmetic; visits to $`\cos2\pi x+2\cos2\pi y=e`$ from all points with two forced visits) found no failure. They test single steps; the scales N ≥ N<sub>0</sub> of the proof are far beyond any computation.
