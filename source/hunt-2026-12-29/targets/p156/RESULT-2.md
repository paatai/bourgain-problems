*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` in this folder ([R1]); the supplement is `RESULT-2S.md`. Two other AI agents, who had no part in writing it, audited it: `AUDIT-RESULT-2-A.md` (Sections 0 to 3 and 5 to 7) and `AUDIT-RESULT-2-B.md` (Sections 4 and 8 to 11). They found no error in the mathematics. Their remarks, mostly on wording and on credits to the literature, are made in this version. Notation: the letter K is the number in Lemma 5 and a matrix in Lemma 10, and Q is an interval in Lemma 4 and a polynomial from Section 3 on; c₀ has one value in Section 5 and another one in Section 8. The comparison with a paper of Chulaevsky and Sinai of 1989 ([11] in 11.3, also named in 0.3) was added later on the same day. It is not refereed, and no human has checked it. sha256 of the version that was audited: dcb4515d82daebd112c6230e90d5aa9329ff699a9c55d1866a377d3e66565293.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# P156, second part. Potentials on the two-dimensional torus: the skew-shift of Bourgain, Goldstein and Schlag, and quasi-periodic operators with two frequencies

[R1] denotes the first part, `RESULT.md` (sha256 `fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434`). There v is a function of x only and T is the skew-shift. The present text is self-contained: proofs that do not change are copied from [R1] and marked **[unchanged]**; the other marks are **[changed]** and **[new]**. A list is in 0.5.

## 0. Results

### 0.1 Setting

𝕋 = ℝ/ℤ, ‖t‖ is the distance of t ∈ ℝ to ℤ, $`𝐞(t)=e^{2\pi it}`$. Let τ ∈ ℤ, $`\omega_1,\omega_2\inℝ`$ and
```math
T(x,y)=(x+\tau y+\omega_1,\;y+\omega_2)\quad\text{on }𝕋^2 .\qquad(0.1)
```
Then $`T^k(x,y)=(x_k,y_k)`$ with
```math
x_k=x+\tau ky+\alpha_k,\qquad y_k=y+k\omega_2,\qquad\alpha_k=k\omega_1+\tfrac{\tau k(k-1)}2\,\omega_2 .\qquad(0.2)
```
We assume

* **(T1)** there are $`c_\omega\in(0,\frac12]`$ and A ≥ 1 with $`\|n\omega_2\|\ge c_\omega|n|^{-A}`$ for all integers n ≠ 0 (every A is allowed);
* **(T2)** if τ = 0, then 1, ω<sub>1</sub>, ω<sub>2</sub> are linearly independent over ℚ.

The two main examples are

* **(a)** the skew-shift: τ = 1, ω<sub>1</sub> = 0, ω<sub>2</sub> = ω Diophantine, i.e. with (T1);
* **(b)** the rotation $`T(x,y)=(x+\omega_1,y+\omega_2)`$: τ = 0. Both conditions hold if (ω<sub>1</sub>,ω<sub>2</sub>) is a Diophantine vector, i.e. $`\|n_1\omega_1+n_2\omega_2\|\ge c|n|^{-A}`$ for n ∈ ℤ<sup>2</sup>∖{0}. (Less is enough: see Remark 1 in 11.1.)

Let v: 𝕋<sup>2</sup> → ℝ be real analytic and not constant, λ > 0, and
```math
(H(z)\psi)(k)=\psi(k+1)+\psi(k-1)+\lambda v(T^kz)\psi(k)\quad\text{on }\ell^2(ℤ),\qquad z\in𝕋^2 .
```
In case (a) this is the model of Bourgain, Goldstein and Schlag (Comm. Math. Phys. 220 (2001)), in case (b) it is the quasi-periodic operator on ℤ with two frequencies. H<sub>Λ</sub>(z) is the restriction to a finite set Λ ⊂ ℤ (Dirichlet conditions). For every z the normalized counting measures of the eigenvalues of $`H_{[0,L-1]}(z)`$ converge weakly, as L → ∞, to a probability measure 𝗇 which does not depend on z (see 10.2). The integrated density of states (IDS) is $`k(E)=𝗇((-\infty,E])`$; at every E with 𝗇({E}) = 0 it is the limit of $`\frac1L\#\{\text{eigenvalues of }H_{[0,L-1]}(z)\text{ in }(-\infty,E]\}`$.

### 0.2 The hypothesis on v

At first order in λ<sup>−1</sup> the points z at which a site is resonant at the energy λe form the level curve {v = e}. We need that no piece of it is algebraic. The function v is extended to a holomorphic function on a neighbourhood of ℝ<sup>2</sup> in ℂ<sup>2</sup>; for z<sub>\*</sub> ∈ ℝ<sup>2</sup> let 𝒪<sub>z<sub>\*</sub></sub> be the ring of convergent power series at z<sub>\*</sub> in two complex variables.

**Definition.** *Let e ∈ ℝ. v is algebraic at the level e if there are a point z<sub>\*</sub> ∈ ℝ<sup>2</sup> with v(z<sub>\*</sub>) = e and a nonconstant polynomial Q ∈ ℂ[x,y] such that the germs of v−e and Q at z<sub>\*</sub> have a common factor in 𝒪<sub>z<sub>\*</sub></sub> which is not a unit. Otherwise v is non-algebraic at the level e. v satisfies* **(H)** *if it is non-algebraic at every level e ∈ ℝ.*

In words: v is algebraic at the level e if v = e on a branch, at a real point, of a complex algebraic curve. This is the case if v = e on an arc of a real algebraic curve. The complex branches have to be included: a real analytic v can have a nondegenerate minimum e at 0 and be equal to e on the complex lines y = ±ix near 0 (an example is in 11.1). For trigonometric polynomials the condition is very simple.

**Proposition 1.** *Let v be a nonconstant real analytic function on 𝕋<sup>2</sup>.*

*(i) If v is a trigonometric polynomial, then v is non-algebraic at the level e if and only if the set {v = e} ⊂ ℝ<sup>2</sup> contains no segment (of positive length).*

*(ii) If v is constant on a segment, then this segment lies on a line {ax + b y = c} with $`(a,b)\inℤ^2\setminus\{0\}`$, c ∈ ℝ, and v is constant on this line.*

*(iii) If v is not of the form u(ax + b y) with (a,b) ∈ ℤ<sup>2</sup> and a function u on 𝕋, then there are only finitely many e for which {v = e} contains a segment.*

Example: $`v=\cos2\pi x+a\cos2\pi y`$, a ∈ ℝ∖{0}. It satisfies (H) if |a| ≠ 1; for |a| = 1 the only exceptional level is e = 0 (the lines x±y = ½, resp. x±y = 0).

### 0.3 Theorems

**Theorem 1.** *Let v: 𝕋<sup>2</sup> → ℝ be real analytic and not constant, let T be as in (0.1) with (T1), (T2), and let 𝒦 ⊂ ℝ be a compact set such that v is non-algebraic at every level e ∈ 𝒦. For every ε > 0 there is $`\lambda_0=\lambda_0(v,T,𝒦,\varepsilon)`$ such that for every λ ≥ λ<sub>0</sub> there is $`C=C(v,T,𝒦,\varepsilon,\lambda)`$ with*
```math
|k(E)-k(E')|\le C\exp\Big(-\Big(\log\frac1{|E-E'|}\Big)^{1-\varepsilon}\Big)\qquad\text{for all }E\in\lambda𝒦,\ E'\inℝ,\ 0<|E-E'|\le\tfrac12 .
```
*If v satisfies (H), then this holds for all E, E′ ∈ ℝ with $`0<|E-E'|\le\frac12`$, with $`\lambda_0=\lambda_0(v,T,\varepsilon)`$.*

The proof shows a little more: all constants depend on T only through τ, A and c<sub>ω</sub> (compactness arguments are used only in Lemmas 8 and 13, where T does not occur). So λ<sub>0</sub> and C are uniform for all ω<sub>2</sub> that satisfy (T1) with given A, c<sub>ω</sub>, and for all ω<sub>1</sub> (with (T2) if τ = 0).

**Corollary.** *Let v be a nonconstant real trigonometric polynomial on 𝕋<sup>2</sup> and let T be the skew-shift with a Diophantine ω or the rotation by a Diophantine vector.*

*(1) If v is not constant on any segment, then for every ε > 0 and $`\lambda\ge\lambda_0(v,T,\varepsilon)`$ the IDS has the modulus of continuity $`C\exp(-(\log\frac1h)^{1-\varepsilon})`$ on ℝ.*

*(2) If v is not of the form u(ax + b y), (a,b) ∈ ℤ<sup>2</sup>, then there is a finite set $`\{e_1,\dots,e_J\}`$, depending on v only, such that for all ε, ϱ > 0 and $`\lambda\ge\lambda_0(v,T,\varepsilon,\varrho)`$ the same modulus, with $`C=C(v,T,\varepsilon,\varrho,\lambda)`$, holds at all energies E = λe with $`\min_i|e-e_i|\ge\varrho`$ (that is, for these E and all E′ ∈ ℝ, $`h=|E-E'|\le\frac12`$).*

In particular the exponent is 1−ε for $`v=\cos2\pi x+a\cos2\pi y`$, |a| ≠ 0, 1, for every Diophantine ω in case (a) and every Diophantine vector in case (b). The best exponents proved before are, as far as I know, 1/18−ε in case (a) (Liu) and every number < ⅓ in case (b) (Goldstein and Schlag), both for almost every frequency, but for all nonconstant analytic v. For case (b) there is an older and stronger claim of Chulaevsky and Sinai (1989), which is not counted as proved here; see 11.3. As in [R1], λ<sub>0</sub> depends on ε; in other words, for λ ≥ λ<sub>1</sub> the IDS has the modulus $`C_\lambda\exp(-(\log\frac1h)^{1-\varepsilon(\lambda)})`$ with ε(λ) → 0 as λ → ∞.

The proof gives a large deviation estimate and a counting statement. "Good" is defined in 3.2; roughly, the block [0,N−1] is good at z if $`\|(H_{[0,N-1]}(z)-E)^{-1}\|\le\lambda^{N^\beta}`$, with a fixed $`\beta=\beta(\varepsilon)\in(1-\varepsilon,1)`$, and the kernel decays like $`\lambda^{-|m-n|/4}`$ for $`|m-n|\ge N/10`$.

**Theorem 2.** *In the situation of Theorem 1, for λ ≥ λ<sub>0</sub> and all $`N\ge N_0(v,T,𝒦,\varepsilon)`$, uniformly in y ∈ 𝕋 and in E ∈ λ𝒦:*

* *(large deviations) $`\mathrm{mes}\{x\in𝕋:\text{the block }[0,N-1]\text{ is not }(N,\tfrac14)\text{-good at }(x,y)\}\le\lambda^{-N^{1-\varepsilon}}`$;*
* *(counting) for every z ∈ 𝕋<sup>2</sup> at most N<sup>ε</sup> of the blocks [j,j+D−1], 0 ≤ j ≤ N, of length $`D=D(N)=O((\log N)^6)`$ are not (D,1)-good at z.*

### 0.4 Idea of the proof

As in [R1]: a bound N<sup>ε′</sup> for the number of bad blocks of polylogarithmic length on **every** orbit of length N gives a large deviation estimate in x with an exponent 1−O(ε′), by a Schur complement and an estimate of Cartan type in one variable; the modulus of continuity follows. The bad points form an extremely thin neighbourhood of semialgebraic curves of polylogarithmic degree. In both cases (a) and (b) T<sup>j</sup> z minus an integer vector is a polynomial in the *integer* point (j,l,m),
```math
T^jz-(m,l)=(x+\tau jy+\alpha_j-m,\ y+j\omega_2-l),
```
so the determinant method of Bombieri and Pila and an elimination apply: more than N<sup>ε′</sup> visits would force a piece of the curve of bad points to be extremely close to an algebraic curve of bounded degree d(ε). This is formulated here once and for all as Proposition K (Section 4), for an arbitrary set of "bad" points. It is used twice. *First scales:* the bad set is $`\{|v-e|\le\delta_0\}`$; the number of resonant sites on an orbit of length N ≤ λ<sup>a′</sup> is at most N<sup>ε′/2</sup>, because no piece of a level curve is close to an algebraic curve of degree ≤ d (Lemma 13, a compactness argument based on the hypothesis on 𝒦). *All other scales:* as in [R1], the extension lemma (Proposition C) reduces the statement "no piece of the curve of bad points is almost algebraic" to the scale λ<sup>−c</sup>. There the curve is close to a level curve of v, and Lemma 13 applies again. In contrast to [R1], where the level curves x = const were algebraic, no second order perturbation theory and no exceptional set of frequencies is needed.

### 0.5 List of the parts: unchanged, changed, new

| Here | In [R1] | Status |
|---|---|---|
| Lemmas 1, 2, 3 | Lemmas 1, 2, 3 (Section 1) | unchanged (in Lemma 2 the letters T, τ are replaced by h, ϑ) |
| Lemma 4 | Lemma 4 | changed: factor τ<sub>+</sub>, two variables |
| Lemmas 5, 6 | Lemmas 5, 6 (Section 2) | unchanged (η<sub>0</sub> ≤ ½ is now a part of the statement of Lemma 6) |
| Proposition 1, Lemma 13 | (Lemma 13 and Section 10 there are not used) | **new** |
| Lemma 8 | Lemma 8 | changed: parameter y |
| 3.1–3.3, Lemma 7 | 3.1–3.3, Lemma 7 | changed only by e ∈ 𝒦, the factor τ<sub>+</sub> and the periodicity in y |
| Lemmas 14, 15 | Lemmas 14, 15 (Section 8.1) | unchanged |
| Proposition K, Lemma 16 | Section 8.2 (integer points), Lemma 16, Sections 8.3–8.5 | changed: abstract form, general precision δ, δ<sub>1</sub>, general τ |
| Lemma 9 | Lemma 9 (three resonances) | **new**, other statement and proof |
| Lemma 10, Proposition A | Lemma 10, Proposition A | changed: up to b<sup>ε′/2</sup> resonant sites instead of 2M |
| Lemmas 11, 12, Proposition B | the same (Section 5) | unchanged up to notation |
| Proposition C | Proposition C (Section 6) | unchanged up to the factor τ in Step 6 |
| Proposition D | Proposition D (Section 7) | **new** proof (first order, short) |
| Proposition E | Section 8.2 (polynomial approximation) | changed: deduced from Proposition K |
| Proposition F | Section 9.1 | unchanged up to notation |
| Lemma 17, end of the proof | Section 9.2 | changed: energies in λ𝒦, equidistribution for all τ ∈ ℤ |

The lemmas keep the numbers which they have in [R1]; therefore the numbers do not always increase in the text (Lemma 13 stands before Lemma 7, Lemma 16 before Lemma 9).

### 0.6 Conventions

log is the natural logarithm, λ ≥ e, and exponentials are written in base λ. $`\tau_+=\max(1,|\tau|)`$, $`e_0=\|v\|_\infty+1`$. Energies are E = λe with e ∈ 𝒦, and we assume $`𝒦\subset[-e_0,e_0]`$ (energies with |e| > e<sub>0</sub> are trivial, see 10.2). **All statements are uniform in e ∈ 𝒦.** Let ρ<sub>v</sub> > 0 be such that v is holomorphic on a neighbourhood of $`\{|\mathrm{Im}\,x|\le\rho_v,|\mathrm{Im}\,y|\le\rho_v\}/ℤ^2`$, and $`C_v:=\max(1,\sup(|v|+|\partial_xv|+|\partial_yv|))`$, the supremum over this set. For $`z=(x,y)\inℂ^2`$ put $`|z|=|x|+|y|`$; $`x_k,y_k,T^kz,H_\Lambda(z)`$ are defined by the same formulas as long as $`|\mathrm{Im}\,x_k|,|\mathrm{Im}\,y_k|\le\rho_v`$ for k ∈ Λ. (All complex points used below satisfy even $`|\mathrm{Im}\,x_k|,|\mathrm{Im}\,y_k|\le\frac12\min(\rho_v,\rho_1)`$, ρ<sub>1</sub> from Lemma 8: they have a distance ≤ η<sub>1</sub> from a real point in Lemma 13, a distance ≤ λ<sup>−c</sup> in Lemma 10 and Section 8, and a distance ≤ λ<sup>−5D</sup> in Sections 6 and 7, where $`\tau_+N\le\lambda^{D/20}`$ by (3.1).) |Λ| is the number of elements of a finite set, |ℰ| is also the Lebesgue measure of ℰ ⊂ ℝ. ‖·‖ is the operator norm, ‖·‖<sub>2</sub> the Hilbert–Schmidt norm. Δ is the hopping term. "Interval" in ℤ means a set of consecutive integers. $`G_\Lambda(z)=(H_\Lambda(z)-E)^{-1}`$; if E ∈ spec H<sub>Λ</sub>(z) we write $`\|G_\Lambda(z)\|=\|G_\Lambda(z)\|_2=\infty`$. For a polynomial Q ∈ ℂ[y,x] and $`z_0=(x_0,y_0)\inℂ^2`$, ‖Q‖<sub>z<sub>0</sub></sub> is the maximal modulus of the coefficients of $`Q(y_0+Y,x_0+X)`$ as a polynomial in (Y,X).

C, c denote positive constants that depend only on v, T, 𝒦, ε (and on the integers d<sub>1</sub>, d, … below, which are functions of ε); they may change from line to line. "N large", "q large", "λ large" mean: larger than such a constant. They never depend on e, z, or on the scale under consideration, except in Section 8, where this is said.

## 1. Linear algebra on intervals

Let Λ ⊂ ℤ be a finite interval and Q ⊂ Λ an interval. A *boundary pair* of Q in Λ is a pair (q,q′) with q ∈ Q, q′ ∈ Λ∖Q, |q−q′| = 1; there are at most two. If E ∉ spec H<sub>Q</sub> and $`(H_\Lambda-E)\psi=f`$ on Λ, then $`(H_Q-E)(\psi|_Q)=f|_Q-\sum_{(q,q')}\psi(q')\delta_q`$, so
```math
\psi(m)=\sum_{n\in Q}G_Q(m,n)f(n)-\sum_{(q,q')}G_Q(m,q)\psi(q')\qquad(m\in Q).\qquad(1.1)
```

**Lemma 1** [unchanged: R1, Lemma 1]**.** *Let β ∈ (0,1), D ≥ 4, γ ≥ ¼, λ<sup>D/16</sup> ≥ 8, |Λ| ≥ D, and suppose that every interval Q ⊂ Λ with |Q| = D satisfies $`\|G_Q\|\le2\lambda^{D^\beta}`$ and $`|G_Q(m,n)|\le2\lambda^{-\gamma|m-n|}`$ for $`|m-n|\ge D/10`$. Then E ∉ spec H<sub>Λ</sub> and $`\|G_\Lambda\|\le4|\Lambda|\lambda^{D^\beta}`$.*

*Proof.* Every m ∈ Λ lies in an interval Q ⊂ Λ, |Q| = D, such that |m−q| ≥ D/4 for all boundary pairs (q,q′) of Q in Λ (in the central position the distances from m to the ends of Q are $`\lfloor\frac D2\rfloor`$ and $`\lceil\frac D2\rceil-1\ge\frac D4`$; if this Q is not contained in Λ, shift it until it touches the end of Λ, where there is then no boundary pair). Let $`(H_\Lambda-E)\psi=f`$ with f = 0 or f = δ<sub>n</sub>. By (1.1), $`|\psi(m)|\le2\lambda^{D^\beta}\|f\|_\infty+2\cdot2\lambda^{-D/16}\|\psi\|_\infty\le2\lambda^{D^\beta}\|f\|_\infty+\frac12\|\psi\|_\infty`$. So $`\|\psi\|_\infty\le4\lambda^{D^\beta}\|f\|_\infty`$. With f = 0 this gives invertibility, with f = δ<sub>n</sub> it gives $`|G_\Lambda(m,n)|\le4\lambda^{D^\beta}`$, and $`\|G_\Lambda\|\le|\Lambda|\max|G_\Lambda(m,n)|`$. □

**Lemma 2 (decay)** [unchanged: R1, Lemma 2; there h, ϑ are called T, τ]**.** *Let V ⊂ Λ be a union of at most p intervals, 1 ≤ D < ℓ integers, γ′ ∈ (0,1], h ≥ 1, λ ≥ 2, $`\vartheta:=\frac{h+1}{\ell-D}<\gamma'`$, $`V^+:=\{m\in\Lambda:\mathrm{dist}(m,V)\le\ell\}`$. Assume*

*(i) for every m ∈ Λ with dist(m,V) ≥ D (for every m ∈ Λ if V = ∅) there is an interval Q ⊂ Λ with m ∈ Q, |Q| ≤ D, E ∉ spec H<sub>Q</sub> and $`2|G_Q(m,q)|\le\lambda^{-\gamma'|m-q'|}`$ for each boundary pair (q,q′) of Q in Λ;*

*(ii) ‖G<sub>U</sub>‖ ≤ λ<sup>h</sup> for U = Λ and for every connected component U of V<sup>+</sup>.*

*Then $`|G_\Lambda(m,n)|\le\lambda^{-(\gamma'-\vartheta)|m-n|+2|V^+|+D+p+2h+1}`$ for all m, n ∈ Λ.*

*Proof.* Fix n and put $`u(m)=|G_\Lambda(m,n)|\le\lambda^h`$. If dist(m,V) ≥ D and n ∉ Q = Q(m), then (1.1) gives $`u(m)\le\max\lambda^{-\gamma'|m-q'|}u(q')`$, the maximum over the boundary pairs (u(m) = 0 if there are none): a *free step* from m to q′. If dist(m,V) < D, let U be the component of V<sup>+</sup> containing m. If n ∉ U, then (1.1) for U gives $`u(m)\le2\lambda^h\max u(q')\le\lambda^{h+1}\max u(q')`$: a *crossing* from m to q′; here dist(q′,V) > ℓ. Start at m and follow the maxima. The walk stops at the first point m<sub>\*</sub> for which n ∈ Q(m<sub>\*</sub>), resp. n ∈ U. Let g be the total length of the free steps, ν the number of crossings. After a crossing the distance to V is > ℓ, before a crossing it is < D; so between two crossings the free steps have total length ≥ ℓ−D. Hence $`(\nu-1)(\ell-D)\le g`$, i.e. $`\nu(h+1)\le h+1+\vartheta g`$, and at each time of the walk
```math
u(m)\le\lambda^{-\gamma'g+\nu(h+1)}u(\text{current point})\le\lambda^{-(\gamma'-\vartheta)g+h+1}\,\lambda^{h}.
```
If the walk does not stop (or meets an empty maximum), then u(m) = 0, because there are no two consecutive crossings and so g → ∞. If it stops at m<sub>\*</sub>, then the segments of the walk together with the segment from m<sub>\*</sub> to n cover the segment from m to n. The segments of crossings lie in the union of the convex hulls of the sets U∪{q′}, of total length ≤ |V<sup>+</sup>|+p, and $`|m_*-n|\le\max(D,|V^+|)`$. So $`g\ge|m-n|-2|V^+|-p-D`$, and the claim follows, as γ′−ϑ ≤ 1. □

For V ⊂ Λ let R<sub>V</sub> be the coordinate projection onto ℓ<sup>2</sup>(V); operators on ℓ<sup>2</sup>(Λ∖V) are extended by 0. If V = Λ, then G<sub>Λ∖V</sub> := 0 and $`\det(H_{\Lambda\setminus V}-E):=1`$.

**Lemma 3 (Schur complement)** [unchanged: R1, Lemma 3]**.** *Let ∅ ≠ V ⊂ Λ, $`E\notin\mathrm{spec}\,H_{\Lambda\setminus V}`$, G′ = G<sub>Λ∖V</sub>, g = max(1,‖G′‖). Let*
```math
S=R_V(H_\Lambda-E)R_V-R_V\Delta G'\Delta R_V,\qquad \varphi=\det S .
```
*(a) $`\det(H_\Lambda-E)=\det(H_{\Lambda\setminus V}-E)\,\varphi`$; so φ = 0 iff E ∈ spec H<sub>Λ</sub>. (b) $`\|S\|\le s_0:=\lambda(C_v+e_0)+2+4g`$, $`|\varphi|\le s_0^{|V|}`$. (c) If E ∉ spec H<sub>Λ</sub>, then $`|\varphi|\ge\|G_\Lambda\|^{-|V|}`$. (d) If $`\|G_\Lambda\|\ge18g^2`$ (possibly = ∞), then $`|\varphi|\le18g^2|V|\,s_0^{|V|-1}\|G_\Lambda\|^{-1}`$.*

*Proof.* Block elimination gives (a), and $`R_VG_\Lambda R_V=S^{-1}`$ if φ ≠ 0; this gives (c), since $`|\varphi|^{-1}=|\det S^{-1}|\le\|S^{-1}\|^{|V|}`$. (b): ‖Δ‖ ≤ 2. (d): Let φ ≠ 0 (otherwise there is nothing to prove). The blocks of G<sub>Λ</sub> are S<sup>−1</sup>, −S<sup>−1</sup>BG′, $`-G'B^{𝖳}S^{-1}`$, $`G'+G'B^{𝖳}S^{-1}BG'`$ with $`B=R_V\Delta R_{\Lambda\setminus V}`$, ‖B‖ ≤ 2; so $`\|G_\Lambda\|\le g+(1+2g)^2\|S^{-1}\|\le9g^2(1+\|S^{-1}\|)`$. If $`\|G_\Lambda\|\ge18g^2`$, then ‖S<sup>−1</sup>‖ ≥ 1 and $`\|S^{-1}\|\ge\|G_\Lambda\|/(18g^2)`$. The entries of the adjugate of S are minors of size |V|−1, at most $`s_0^{|V|-1}`$ by Hadamard's inequality, so $`\|S^{-1}\|\le|V|s_0^{|V|-1}/|\varphi|`$. □

**Lemma 4 (perturbation)** [changed: factor τ<sub>+</sub>]**.** *Let z, z′ ∈ ℂ<sup>2</sup>, Q ⊂ [0,B], with $`T^kz,T^kz'`$ in the strip of 0.6 for k ∈ Q. Then $`\|H_Q(z)-H_Q(z')\|\le\lambda C_v\tau_+(B+1)|z-z'|`$. If M, M′ are matrices, M is invertible and $`\|M^{-1}\|\|M'-M\|\le\frac12`$, then M′ is invertible, $`\|M'^{-1}\|\le2\|M^{-1}\|`$ and $`\|M'^{-1}-M^{-1}\|_2\le2\|M^{-1}\|\,\|M^{-1}\|_2\,\|M'-M\|`$.*

*Proof.* By (0.2) $`x_k-x_k'=(x-x')+\tau k(y-y')`$ and $`y_k-y_k'=y-y'`$; so $`|v(T^kz)-v(T^kz')|\le C_v\max(|x_k-x_k'|,|y_k-y_k'|)\le C_v\tau_+(k+1)|z-z'|`$. The rest is the Neumann series and $`M'^{-1}-M^{-1}=-M'^{-1}(M'-M)M^{-1}`$. □

## 2. Analytic functions. The level curves of v

### 2.1 Two lemmas on functions of one variable

**Lemma 5** [unchanged: R1, Lemma 5]**.** *Let K ≥ 100, a > 0, and let f be holomorphic in $`\{|w-w_1|<\rho\}`$ with |f| ≤ e<sup>a</sup> and $`|f(w_1)|\ge e^{-a}`$. Then for every t > 2a the set $`\{|w-w_1|\le\rho/K:|f(w)|\le e^{-t}\}`$ is contained in a union of at most $`\frac{4a}{\log K}`$ discs of radius $`\rho\exp\big(-\frac{(t-2a)\log K}{4a}\big)`$.*

*Proof.* Let ρ′ = ρ/√K and let ζ<sub>1</sub>, …, ζ<sub>n</sub> be the zeros of f in $`\{|w-w_1|<\rho'\}`$ with multiplicity. Jensen's formula on circles of radius tending to ρ gives $`n\log(\rho/\rho')\le2a`$, i.e. n ≤ 4a/log K. Let $`B(w)=\prod_i\frac{\rho'(w-\zeta_i)}{\rho'^2-(w-w_1)\overline{(\zeta_i-w_1)}}`$. Then |B| ≤ 1 in the disc, |B| → 1 at its boundary, so g = f/B is holomorphic and zero-free in $`\{|w-w_1|<\rho'\}`$, |g| ≤ e<sup>a</sup>, $`|g(w_1)|\ge e^{-a}`$. The function a−log|g| ≥ 0 is harmonic with value ≤ 2a at w<sub>1</sub>, so by Harnack's inequality it is $`\le\frac{1+1/10}{1-1/10}\,2a\le3a`$ for $`|w-w_1|\le\rho/K=\rho'/\sqrt K\le\rho'/10`$. There $`|g|\ge e^{-2a}`$, and $`|B(w)|\ge\prod_i\frac{|w-\zeta_i|}{2\rho'}\ge\prod_i\frac{|w-\zeta_i|}\rho`$. If $`|f(w)|\le e^{-t}`$, then $`\prod_i(|w-\zeta_i|/\rho)\le e^{-(t-2a)}<1`$, so n ≥ 1 and $`|w-\zeta_i|\le\rho e^{-(t-2a)/n}`$ for some i. □

For K equal to a power of λ and a = H log λ the bounds for the number of discs and for the exponent of the radius contain no factor log λ. This is the point of Lemma 5.

**Lemma 6** [unchanged: R1, Lemma 6; η<sub>0</sub> ≤ ½ is now a part of the statement]**.** *Let r<sub>0</sub> ≥ 1, c′ > 0, C′ ≥ 1. There are $`\eta_0\in(0,\frac12]`$, C″ depending on r<sub>0</sub>, c′, C′ only such that: if 0 < η ≤ η<sub>0</sub>, $`f\in C^{r_0+1}([-\eta,\eta],ℂ)`$, |f<sup>(r)</sup>| ≤ C′ for r ≤ r<sub>0</sub>+1 and $`\max_{0\le r\le r_0}|f^{(r)}(0)|\ge c'`$, then $`|\{t\in[-\eta,\eta]:|f(t)|\le\delta\}|\le C''\delta^{1/r_0}`$ for all δ > 0.*

*Proof.* Let μ > 0 be the measure of the compact set {|f| ≤ δ}. It contains points $`t_0<\dots<t_{r_0}`$ with $`t_{i+1}-t_i\ge\mu/(r_0+1)`$ (choose them greedily from the left). For r ≤ r<sub>0</sub> the divided difference $`\sum_{i\le r}f(t_i)\prod_{j\ne i,j\le r}(t_i-t_j)^{-1}`$ equals $`\frac1{r!}(\mathrm{Re}\,f^{(r)}(t)+i\,\mathrm{Im}\,f^{(r)}(t'))`$ with t, t′ ∈ [−η,η], and its modulus is $`\le(r_0+1)\delta((r_0+1)/\mu)^{r}`$. So $`|f^{(r)}(0)|\le C(r_0)\delta\mu^{-r_0}+2C'\eta`$ (as μ ≤ 2η ≤ 1). If $`2C'\eta_0\le c'/2`$, then $`c'/2\le C(r_0)\delta\mu^{-r_0}`$. □

### 2.2 Level sets that contain a segment. Proof of Proposition 1 [new]

*Proof of (ii).* Let v = e on a segment. By analyticity v = e on the whole line which contains it. If this line is not of the form {ax + b y = c} with $`(a,b)\inℤ^2\setminus\{0\}`$, then its image in 𝕋<sup>2</sup> is dense, and v is constant, a contradiction.

*Proof of (iii).* Let v = e on the line {ax + b y = c} with a primitive (a,b) ∈ ℤ<sup>2</sup>. Then v = e on all lines $`\{ax+by=c+n\}`$, n ∈ ℤ, and every point of ℝ<sup>2</sup> has a Euclidean distance $`\le\frac1{2|(a,b)|}`$ from one of them. So $`\max v-\min v\le\mathrm{Lip}(v)/|(a,b)|`$, and there are only finitely many possible (a,b). For a given primitive (a,b) choose (a′,b′) ∈ ℤ<sup>2</sup> with a′b−ab′ = 1 and write $`v=\sum_{n\inℤ}g_n(ax+by)\,𝐞(n(a'x+b'y))`$ with real analytic functions g<sub>n</sub>: 𝕋 → ℂ (the Fourier coefficients of v in the variable x′ = a′x+b′y of the coordinates x′, y′ = ax + b y of 𝕋<sup>2</sup>). v is constant on {ax + b y = c} iff g<sub>n</sub>(c) = 0 for all n ≠ 0. If v is not of the form u(ax + b y), then g<sub>n</sub> ≢ 0 for some n ≠ 0, and there are only finitely many such c modulo 1. So there are only finitely many such lines modulo ℤ<sup>2</sup>, and finitely many levels.

*Proof of (i).* Let $`v(z)=\sum_{m\in𝒮}\hat v(m)𝐞(m\cdot z)`$ with a finite set 𝒮 ⊂ ℤ<sup>2</sup>, v̂(m) ≠ 0 for m ∈ 𝒮, 𝒮 ⊄ {0}. If v = e on a segment, let z<sub>\*</sub> be an interior point of it and Q a real polynomial of degree 1 which vanishes on the segment. By analyticity v−e vanishes on the complex line {Q = 0} near z<sub>\*</sub>; so Q divides v−e in 𝒪<sub>z<sub>\*</sub></sub>, and v is algebraic at the level e. The converse follows from Claim 1.

**Claim 1.** *Let z<sub>\*</sub> ∈ ℝ<sup>2</sup>, v(z<sub>\*</sub>) = e, and let Q be a nonconstant polynomial such that the germs of v−e and Q at z<sub>\*</sub> have a common factor which is not a unit. Then there are $`(a,b)\inℤ^2\setminus\{0\}`$ and c ∈ ℝ such that $`ax_*+by_*=c`$ and v = e on the line {ax + b y = c}.*

𝒪<sub>z<sub>\*</sub></sub> is a factorial ring. Let g be an irreducible common factor. It divides one of the irreducible factors of Q in ℂ[x,y]; so we may assume that Q is irreducible in ℂ[x,y]. The branch {g = 0} has a parametrization (Puiseux): there is a nonconstant holomorphic map $`\gamma=(\gamma_1,\gamma_2)`$ from a disc {|t| < r} to ℂ<sup>2</sup> with γ(0) = z<sub>\*</sub> and g∘γ = 0. So
```math
Q(\gamma(t))=0,\qquad\sum_{m\in𝒮}\hat v(m)\,𝐞(m\cdot\gamma(t))=e .\qquad(2.1)
```
Let $`𝔽=ℂ(\gamma_1,\gamma_2)`$, a subfield of the field of germs at 0 of meromorphic functions. It has transcendence degree 1 over ℂ. Suppose that γ<sub>1</sub> is not constant (otherwise exchange x and y). The derivation $`\partial=\frac1{\gamma_1'}\frac d{dt}`$ maps 𝔽 to 𝔽: ∂γ<sub>1</sub> = 1, and $`\partial\gamma_2=-\frac{\partial_xQ}{\partial_yQ}(\gamma)\in𝔽`$ (here ∂<sub>y</sub> Q(γ) ≢ 0: Q is irreducible and deg<sub>y</sub> Q ≥ 1, as γ<sub>1</sub> is not constant, so ∂<sub>y</sub> Q ≢ 0 is not divisible by Q and has only finitely many zeros on {Q = 0}).

By (2.1) the functions 𝐞(m·γ), m ∈ 𝒮∪{0}, are linearly dependent over 𝔽 (the coefficient of each m ∈ 𝒮∖{0} in (2.1) is not 0, and 𝒮∖{0} ≠ ∅). Choose a nontrivial relation $`\sum_{i=1}^rf_i\,𝐞(m_i\cdot\gamma)=0`$, f<sub>i</sub> ∈ 𝔽∖{0}, m<sub>i</sub> ∈ 𝒮∪{0} different, with the smallest possible r. Clearly r ≥ 2. Dividing by the first term we get $`1+\sum_{i=2}^rh_i\,𝐞((m_i-m_1)\cdot\gamma)=0`$ with h<sub>i</sub> ∈ 𝔽∖{0}, and applying ∂
```math
\sum_{i=2}^r(\partial h_i+h_i\,\partial G_i)\,𝐞((m_i-m_1)\cdot\gamma)=0,\qquad G_i=2\pi i\,(m_i-m_1)\cdot\gamma\in𝔽 .
```
By the minimality of r all coefficients vanish (multiply by 𝐞(m<sub>1</sub>·γ)): $`\frac{\partial h_2}{h_2}=-\partial G_2`$. In other words, the differentials $`\frac{dh_2}{h_2}`$ and −dG<sub>2</sub> on the compact Riemann surface of the field 𝔽 are equal. The first one has only simple poles, exactly at the zeros and poles of h<sub>2</sub>; the second one is the differential of a meromorphic function and has no simple poles. So h<sub>2</sub> has no zeros and no poles; it is constant, dG<sub>2</sub> = 0, and G<sub>2</sub> is constant. With $`(a,b)=m_2-m_1\ne0`$ this says that $`a\gamma_1+b\gamma_2`$ is constant, equal to its value $`c:=ax_*+by_*\inℝ`$ at t = 0. So γ parametrizes a neighbourhood of z<sub>\*</sub> in the complex line {ax + b y = c} (it is not constant), v = e there, and hence v = e on the whole line, in particular on its real points. □

*Example.* Let $`v=\cos2\pi x+a\cos2\pi y`$, a ≠ 0, and let v be constant on a line. On the lines x = c and y = c the function is not constant. On any other line $`\{(p_1+u_1t,p_2+u_2t)\}`$, u<sub>1</sub>u<sub>2</sub> ≠ 0, the functions $`\cos2\pi(p_1+u_1t)`$ and $`a\cos2\pi(p_2+u_2t)`$ of t must have the same frequency, so u<sub>2</sub> = ±u<sub>1</sub>. On x = c∓y the function v is $`(\cos2\pi c+a)\cos2\pi y\pm\sin2\pi c\,\sin2\pi y`$, which is constant iff sin 2πc = 0 and cos 2πc = −a. So a = ±1, and then v = 0 on the line.

### 2.3 The roots of v(·,y)−e, and a uniform finite intersection lemma

From now on v is a real analytic function on 𝕋<sup>2</sup>, not constant, and $`𝒦\subset[-e_0,e_0]`$ is a compact set of levels at which v is non-algebraic.

**Lemma 8 (roots)** [changed: parameter y]**.** *There are $`\rho_1\in(0,\rho_v)`$, an integer M ≥ 1, C<sub>R</sub> ≥ 1 depending on v, 𝒦 only such that for every e ∈ 𝒦 and every y ∈ ℝ the function v(·,y)−e has at most M zeros $`\zeta_1(e,y),\zeta_2(e,y),\dots`$ (with multiplicity) in $`\{|\mathrm{Im}\,x|\le\rho_1\}/ℤ`$, and*
```math
|v(x,y)-e|\ge C_R^{-1}\min\big(1,\min_i|x-\zeta_i(e,y)|^M\big)\quad\text{for }|\mathrm{Im}\,x|\le\rho_1/2
```
*(|·| is the distance in ℂ/ℤ, and the inner minimum is 1 if there are no zeros).*

*Proof.* For e<sub>\*</sub> ∈ 𝒦 and y<sub>\*</sub> ∈ ℝ the function $`v(\cdot,y_*)-e_*`$ does not vanish identically: otherwise y−y<sub>\*</sub> would divide the germ of v−e<sub>\*</sub> at every point (x,y<sub>\*</sub>), x ∈ ℝ. Fix ρ<sub>1</sub> < ρ<sub>v</sub>. If the number of zeros were unbounded, there would be $`(e_n,y_n)\to(e_*,y_*)`$ in the compact set 𝒦×ℝ/ℤ with more than n zeros of $`v(\cdot,y_n)-e_n`$ in $`\{|\mathrm{Im}\,x|\le\rho_1\}/ℤ`$. Choose $`\rho_2\in(\rho_1,\rho_v)`$ such that $`v(\cdot,y_*)-e_*\ne0`$ for |Im x| = ρ<sub>2</sub>. By Hurwitz's theorem the number of zeros of $`v(\cdot,y_n)-e_n`$ in $`\{|\mathrm{Im}\,x|\le\rho_2\}/ℤ`$ is constant for large n, a contradiction. If the lower bound were false, there would be $`(e_n,y_n)\to(e_*,y_*)`$ and x<sub>n</sub> → x<sub>\*</sub> with $`|v(x_n,y_n)-e_n|<\frac1n\min(1,\min_i|x_n-\zeta_i(e_n,y_n)|^M)`$. Then $`v(x_*,y_*)=e_*`$; let m be the multiplicity of the zero x<sub>\*</sub> of $`v(\cdot,y_*)-e_*`$. By Hurwitz's theorem $`v(\cdot,y_n)-e_n=g_n\prod_{i\le m}(x-\zeta_i(e_n,y_n))`$ on a small disc around x<sub>\*</sub> contained in $`\{|\mathrm{Im}\,x|<\rho_1\}`$, with |g<sub>n</sub>| ≥ c > 0 there for large n, and m ≤ M. So $`|v(x_n,y_n)-e_n|\ge c\min_i|x_n-\zeta_i(e_n,y_n)|^m\ge c\min(1,\min_i|x_n-\zeta_i(e_n,y_n)|^M)`$, a contradiction. □

**Lemma 13 (uniform finite intersection)** [new]**.** *Let d ∈ ℕ. There are η<sub>1</sub> ∈ (0,1) with $`\eta_1\le\frac12\min(\rho_v,\rho_1)`$, r<sub>1</sub> ∈ ℕ, C<sub>1</sub> ≥ 1, depending on v, 𝒦, d only, such that for all $`z_0=(x_0,y_0)\inℝ^2`$, all e ∈ 𝒦, all Q ∈ ℂ[y,x] with deg Q ≤ d, $`\|Q\|_{z_0}=1`$, and all δ ∈ (0,1] the set*
```math
\big\{y\inℝ:|y-y_0|\le\eta_1,\ \exists x\inℂ:\ |x-x_0|\le\eta_1,\ |v(x,y)-e|\le\delta,\ |Q(y,x)|\le\delta\big\}
```
*has measure at most $`C_1\delta^{1/r_1}`$.*

*Proof.* These sets are compact. Write $`\hat Q(Y,X)=Q(y_0+Y,x_0+X)`$ and $`v_p(X,Y)=v(x_0+X,y_0+Y)-e`$ for $`p=(z_0,e,\hat Q)`$. By periodicity we may assume $`z_0\in[0,1]^2`$. Then p runs through a compact set 𝒫 (the maximal modulus of the coefficients of Q̂ is 1). So it suffices to find for every $`p_*=(z_*,e_*,\hat Q_*)\in𝒫`$ a neighbourhood 𝒰 of p<sub>\*</sub> in 𝒫 and constants $`\eta_1,r_1,C_1`$ with which the claim holds for all p ∈ 𝒰; a finite number of these neighbourhoods covers 𝒫, and as δ ≤ 1 we can take the smallest η<sub>1</sub> and the largest r<sub>1</sub>, C<sub>1</sub>. All radii below are chosen $`\le\frac12\min(1,\rho_v,\rho_1)`$.

*Case 1: $`v_{p_*}(0,0)\ne0`$.* Then $`|v_p(X,Y)|\ge c>0`$ for $`|X|,|Y|\le\eta_1`$ and p ∈ 𝒰 if η<sub>1</sub>, 𝒰 are small. For δ < c the set is empty, for δ ≥ c its measure is $`\le2\eta_1\le2c^{-1}\delta`$.

*Case 2: $`v_{p_*}(0,0)=0`$.* As in the proof of Lemma 8, $`v_{p_*}(\cdot,0)\not\equiv0`$. Choose r > 0 with $`v_{p_*}(X,0)\ne0`$ for 0 < |X| ≤ r, and let n ≥ 1 be the order of the zero X = 0. There are c > 0, η ∈ (0,r) and a neighbourhood 𝒰 of p<sub>\*</sub> such that $`|v_p(X,Y)|\ge c`$ for |X| = r, |Y| ≤ η, p ∈ 𝒰. So for |Y| ≤ η, p ∈ 𝒰, if 𝒰 and η are small enough, the function v<sub>p</sub>(·,Y) has by Rouché's theorem (comparison with $`v_{p_*}(\cdot,0)`$ on |X| = r) exactly n zeros ζ<sub>1</sub>, …, ζ<sub>n</sub> in {|X| < r} (with multiplicity). The power sums $`\sum_i\zeta_i^k=\frac1{2\pi i}\oint_{|X|=r}X^k\frac{\partial_Xv_p}{v_p}dX`$ are continuous in (p,Y) and holomorphic in Y; hence the same is true for
```math
R_p(Y)=\prod_{i=1}^n\hat Q(Y,\zeta_i(p,Y))\qquad(|Y|<\eta,\ p\in𝒰),
```
and |R<sub>p</sub>| ≤ C.

*$`R_{p_*}\not\equiv0`$.* Let $`W(X,Y)=\prod_i(X-\zeta_i(p_*,Y))\inℂ\{Y\}[X]`$. Then $`v_{p_*}=W\cdot u`$ near (0,0) with a holomorphic u, u(0,0) ≠ 0, and W(X,0) = X<sup>n</sup>. R<sub>p<sub>\*</sub></sub> is the resultant of W and Q̂<sub>\*</sub> with respect to X (up to the sign). If $`R_{p_*}\equiv0`$, then W and Q̂<sub>\*</sub> have a common factor of positive degree in X over the quotient field of ℂ{Y}, hence, by Gauss' lemma, as W is monic, a common factor $`W_1\inℂ\{Y\}[X]`$ which is monic of positive degree in X. W<sub>1</sub>(X,0) divides X<sup>n</sup> and has positive degree, so W<sub>1</sub>(0,0) = 0. W<sub>1</sub> is monic and divides Q̂<sub>\*</sub> over the quotient field, so it divides Q̂<sub>\*</sub> in ℂ{Y}[X]. So W<sub>1</sub> is a common factor of the germs of v−e<sub>\*</sub> and of Q̂<sub>\*</sub> at z<sub>\*</sub> which is not a unit; in particular Q̂<sub>\*</sub> ≠ 0 is not constant. This contradicts the assumption that v is non-algebraic at the level e<sub>\*</sub>.

So there is r<sub>0</sub> ≥ 1 with $`\max_{0\le k\le r_0}|R_{p_*}^{(k)}(0)|>0`$. By continuity (Cauchy's formula) $`\max_{0\le k\le r_0}|R_p^{(k)}(0)|\ge c'>0`$ for all p ∈ 𝒰, if 𝒰 is small, and the derivatives of R<sub>p</sub> up to the order r<sub>0</sub>+1 are bounded on {|Y| ≤ η/2}. By Lemma 6 there are η<sub>1</sub> ≤ η/2 and C″ with
```math
|\{Y\in[-\eta_1,\eta_1]:|R_p(Y)|\le\delta'\}|\le C''\delta'^{1/r_0}\qquad(p\in𝒰,\ \delta'>0).\qquad(2.2)
```

*Smallness of R<sub>p</sub>.* Let p ∈ 𝒰, $`Y\in[-\eta_1,\eta_1]`$, |X| ≤ η<sub>1</sub>, $`|v_p(X,Y)|\le\delta`$, $`|\hat Q(Y,X)|\le\delta`$. The function $`v_p(\cdot,Y)/\prod_i(\cdot-\zeta_i)`$ is holomorphic and zero-free in {|X| < r} and has modulus $`\ge c(2r)^{-n}`$ on the circle |X| = r, hence also in the disc. So $`\prod_i|X-\zeta_i|\le C\delta`$, and there is i with $`|X-\zeta_i|\le C\delta^{1/n}`$. Then $`|\hat Q(Y,\zeta_i)|\le\delta+C\delta^{1/n}\le C\delta^{1/n}`$ and $`|R_p(Y)|\le C\delta^{1/n}`$. By (2.2) the measure of the set of these Y is $`\le C\delta^{1/(nr_0)}`$. □

## 3. Parameters, good blocks, and the statements to be proved

### 3.1 Parameters [R1, 3.1; changed: factor τ<sub>+</sub> in (3.1), 𝒦]

Fix v, T with (T1), (T2) (with constants c<sub>ω</sub>, A), 𝒦, and ε ∈ (0,½]. Put
```math
\varepsilon'=\min\big(\tfrac\varepsilon{10},\tfrac1{40}\big),\quad \beta=1-4\varepsilon'\ (\ge\tfrac9{10}),\quad \sigma=1-7\varepsilon'\ (\ge\tfrac{33}{40}),\quad A_1=2A+4,
```
```math
\kappa=\varepsilon'/8,\qquad d_1=\lceil36/\kappa^2\rceil,\qquad d=4d_1^2 .
```
For real q ≥ 1 and integers N ≥ 2 put
```math
b(q)=\lceil q^6\rceil,\quad q(N)=2A_1\log N,\quad D(N)=b(q(N)),\quad D_1(N)=\lceil(10D(N))^{1/\sigma}\rceil,\quad \Phi(q)=6D_1(b(q))\ (q>1),
```
```math
\gamma_N=\tfrac14(1+N^{-1/2})\in(\tfrac14,\tfrac12],\qquad \rho_N=\lambda^{-5D(N)-2}.
```
All these functions are nondecreasing in N, resp. q (except γ<sub>N</sub>, ρ<sub>N</sub>, which are nonincreasing), and $`D(N),D_1(N),\Phi(q)`$ are polylogarithmic in N, resp. in q. So for N large (recall λ ≥ e)
```math
D(N)\ge 10^4,\quad D_1(N)\le N^{\varepsilon'/8},\quad \tau_+N\le\lambda^{D(N)/20}.\qquad(3.1)
```

### 3.2 Good blocks [unchanged up to the periodicity in y: R1, 3.2]

Let s > 0. The block of length N at z is called *(N,s)-good* (at energy E = λe), or: z is (N,s)-good, if

* (G1) $`\|G_{\Lambda'}(z)\|_2<s\lambda^{N^\beta}`$ for every interval Λ′ ⊂ [0,N−1] with |Λ′| ≥ √N;
* (G2) $`|G_{[0,N-1]}(z)(m,n)|<s\lambda^{-\gamma_N|m-n|}`$ for all $`m,n\in[0,N-1]`$ with $`|m-n|\ge N/10`$.

Otherwise z is *(N,s)-bad*. Since $`H_{[j,j+N-1]}(z)`$ is a translate of $`H_{[0,N-1]}(T^jz)`$, "the block [j,j+N−1] is (N,s)-good at z" means that T<sup>j</sup> z is (N,s)-good. The property is 1-periodic in Re x and in Re y (replacing y by y+1 changes x<sub>k</sub> by τk and y<sub>k</sub> by 1). An (N,s)-good point is (N,s′)-good for s′ ≥ s. At a good point E ∉ spec H<sub>Λ′</sub> for the finitely many Λ′ in (G1), so these G<sub>Λ′</sub> are continuous nearby; as all inequalities are strict, the set of good points is open and the set of bad points is closed. In the same way the sets $`\{\|G_{\Lambda'}(z)\|_2\ge t\}`$ are closed.

**Lemma 7 (stability)** [changed: τ<sub>+</sub>]**.** *Let N and λ be large, s ∈ [¼,1], $`0\le j\le\lambda^{N/10}`$, z ∈ ℂ<sup>2</sup> with $`|\mathrm{Im}\,x_{j+k}|,|\mathrm{Im}\,y_{j+k}|\le\rho_v/2`$ for 0 ≤ k < N. If T<sup>j</sup> z is (N,s)-good and $`|z'-z|\le\lambda^{-5N}`$, then T<sup>j</sup> z′ is (N,2s)-good. The same holds if z′ = z and v is replaced by a function ṽ with $`|\tilde v-v|\le\lambda^{-10N}`$ at the points T<sup>j+k</sup> z, 0 ≤ k < N (in either direction: from v to ṽ and from ṽ to v).*

*Proof.* We have $`|x_{j+k}(z')-x_{j+k}(z)|+|y_{j+k}(z')-y_{j+k}(z)|\le2\tau_+(1+j+k)\lambda^{-5N}\le\rho_v/2`$, so we stay in the strip. By Lemma 4 the perturbation of the matrices has norm $`\le\lambda C_v\tau_+(\lambda^{N/10}+N+1)\lambda^{-5N}\le\lambda^{-4N}`$, resp. ≤ λ<sup>1−10N</sup>, and $`\|G_{\Lambda'}\|_2\le\lambda^{N^\beta}\le\lambda^{N}`$. So the change of G<sub>Λ′</sub> has Hilbert–Schmidt norm $`\le2\lambda^{2N-4N}<\frac14\lambda^{-N}\le s\lambda^{-\gamma_N|m-n|}`$, and also $`<s\lambda^{N^\beta}`$. □

### 3.3 The statements [R1, 3.3; changed only by e ∈ 𝒦 and by the new proofs of A, D, E; ‖Q‖<sub>z<sub>0</sub></sub> is defined in 0.6]

Fix λ. For integers N ≥ 2 and real q ≥ 1 consider the following statements.

**C(N)**: *for all z ∈ ℝ<sup>2</sup> and e ∈ 𝒦: $`\#\{0\le j\le N:T^jz\text{ is }(D(N),1)\text{-bad}\}\le N^{\varepsilon'}`$.*

**LDT(N)**: *for all $`(x_0,y)\inℝ^2`$ and e ∈ 𝒦: the set $`\{x\inℂ:|x-x_0|\le\rho_N,\ (x,y)\text{ is }(N,\frac14)\text{-bad}\}`$ is contained in a union of finitely many discs with sum of radii $`\le\lambda^{-N^\sigma}`$.*

A **q-datum** (at energy λe) is a triple (z<sub>0</sub>,ℰ,Q) with $`z_0=(x_0,y_0)\inℝ^2`$, ℰ ⊂ ℝ compact, Q ∈ ℂ[y,x], such that

* (D1) deg Q ≤ d and $`\|Q\|_{z_0}=1`$;
* (D2) $`|y-y_0|\le\lambda^{-q^{1/3}}`$ for y ∈ ℰ, and |ℰ| ≥ λ<sup>−q</sup>;
* (D3) for every y ∈ ℰ there is x ∈ ℂ with $`|x-x_0|\le\lambda^{-q^{1/3}}`$ such that (x,y) is (b(q),¼)-bad and $`|Q(y,x)|\le\lambda^{-q^3}`$.

**P(q)**: *there is no q-datum at any energy λe, e ∈ 𝒦.*

(For small q this is false: if q<sup>8/3</sup> ≤ d, take $`Q=(y-y_0)^d`$. For λ large it is false even for $`q^{8/3}<\frac12(d^2+3d)`$, because some Q of degree ≤ d vanishes on a regular piece of the curve of bad points to the order $`\frac12(d^2+3d)`$. So q<sub>D</sub> in Proposition D has to grow with d.)

In words: no piece (of y-measure λ<sup>−q</sup>) of the set of bad points of the scale b(q) = q<sup>6</sup> is $`\lambda^{-q^3}`$-close to an algebraic curve of degree ≤ d.

The proof consists of the following five propositions. "Large" is explained in 0.6.

**Proposition A.** *There is $`a'=a'(v,T,𝒦,\varepsilon)>0`$ such that for λ large C(N) and LDT(N) hold for all large N ≤ λ<sup>a′</sup>.*

**Proposition B.** *For N, λ large: C(N) and LDT(D<sub>1</sub>(N)) imply LDT(N).*

**Proposition C (extension lemma).** *For q, λ large: Φ(q) < q, and C(b(q)), LDT(D<sub>1</sub>(b(q))) and P(Φ(q)) imply P(q).*

**Proposition D (base lemma).** *There is $`q_D=q_D(v,T,𝒦,\varepsilon)`$ such that for every q<sub>max</sub> ≥ q<sub>D</sub> there is λ<sub>D</sub>(q<sub>max</sub>) (depending also on v, T, 𝒦, ε) such that P(q) holds for all $`q\in[q_D,q_{\max}]`$ and $`\lambda\ge\lambda_D(q_{\max})`$.*

**Proposition E (counting).** *For N, λ large with N ≥ λ<sup>a′</sup>: LDT(D(N)) and P(q(N)) imply C(N).*

Section 10 combines them. The hypothesis on v is used in Lemmas 8 and 13 only, i.e. in Propositions A and D. The Diophantine condition (T1) is used in Proposition K (separation of the points y+jω<sub>2</sub>); in Section 10 we only need that ω<sub>2</sub> is irrational and (T2), for the equidistribution of the orbits.

## 4. Counting visits of an orbit to a set: Proposition K

### 4.1 Two lemmas

**Lemma 14 (branches)** [unchanged: R1, Lemma 14; r̄ is called r<sub>1</sub> there]**.** *Let r̄ ∈ ℕ. Let P ∈ ℝ[s,w], P ≢ 0, deg P ≤ 𝒟 with 𝒟 ≥ 2, let I ⊂ ℝ be a bounded interval, B<sub>0</sub> ≥ 1, 0 < t<sub>0</sub> ≤ |I|. There are*

* *at most $`C(\bar r)𝒟^5(1+\log\frac{|I|}{t_0})`$ pairs (I′,ξ), where I′ ⊂ I is an interval with $`|I'|\ge t_0/4`$ and $`\xi:I'\to[-B_0,B_0]`$ is real analytic with*

  $`\displaystyle |\xi^{(r)}|\le C(\bar r)B_0|I'|^{-r}\ \text{ on }I'\quad(0\le r\le\bar r),\qquad P_0(s,\xi(s))=0\ \text{ on }I'\qquad(4.1)`$

  *for an irreducible factor P<sub>0</sub> ∈ ℝ[s,w] of P with deg<sub>w</sub> P<sub>0</sub> ≥ 1;*
* *a set I<sub>exc</sub> ⊂ I which is a union of at most C(r̄)𝒟<sup>5</sup> intervals of length ≤ t<sub>0</sub> (single points are allowed),*

*such that for every (s,w) with $`s\in I\setminus I_{exc}`$, |w| ≤ B<sub>0</sub>, P(s,w) = 0 there is one of the pairs with s ∈ I′ and w = ξ(s).*

*Moreover, if ξ, P<sub>0</sub> are as in (4.1) and F ∈ ℝ[s,w] has degree ≤ 𝒟′, 𝒟′ ≥ 1, then either F(s,ξ(s)) = 0 for all s ∈ I′, or F(s,ξ(s)) has at most (𝒟+𝒟′)<sup>2</sup> zeros in I′.*

*Proof.* We begin with the last statement (on any interval on which $`P_0(s,\xi(s))=0`$). If P<sub>0</sub> divides F, the first alternative holds. If not, P<sub>0</sub> and F have no common factor in ℝ[s,w], hence none in ℝ(s)[w] (Gauss' lemma), and $`h(s):=\mathrm{Res}_w(P_0,F)`$ (or h := F if deg<sub>w</sub> F = 0) is a nonzero polynomial of degree ≤ (𝒟+𝒟′)<sup>2</sup> (Sylvester determinant). Since h is a combination of P<sub>0</sub> and F with coefficients in ℝ[s,w], h(s) = 0 if F(s,ξ(s)) = 0.

If all irreducible factors of P depend on s only, there are no pairs, and I<sub>exc</sub> is the set of their zeros in I. Otherwise let P<sub>1</sub> be the product of the pairwise non-associated irreducible factors of P with positive degree in w. By Gauss' lemma P<sub>1</sub> is square-free in ℝ(s)[w], so $`h_1(s)=\mathrm{lc}_w(P_1)\,\mathrm{Res}_w(P_1,\partial_wP_1)\not\equiv0`$; its degree is ≤ 5𝒟<sup>2</sup>. Remove from I its end points, the zeros of h<sub>1</sub> and the zeros of the factors of P that depend on s only. Let I<sub>1</sub> be one of the at most C𝒟<sup>2</sup> remaining open intervals. For s ∈ I<sub>1</sub> the polynomial P<sub>1</sub>(s,·) has constant degree and only simple complex zeros. They are locally analytic functions of s, and a real zero stays real (its complex conjugate would be a second zero near it). So the number of real zeros is constant on I<sub>1</sub>, and the k-th real zero is a real analytic function of s ∈ I<sub>1</sub>. If ξ is one of these at most 𝒟 functions, then by analyticity one irreducible factor P<sub>0</sub> satisfies $`P_0(s,\xi(s))=0`$ on I<sub>1</sub>, and $`\partial_wP_0(s,\xi(s))\ne0`$ since the zero of P<sub>1</sub>(s,·) is simple. Differentiating $`\xi'=-\partial_sP_0/\partial_wP_0`$ we get by induction $`\xi^{(r)}=U_r(s,\xi)\,(\partial_wP_0(s,\xi))^{-(2r-1)}`$ with U<sub>r</sub> ∈ ℝ[s,w], $`\deg U_r\le(2r-1)𝒟`$ (with W = ∂<sub>w</sub> P<sub>0</sub>: $`U_1=-\partial_sP_0`$, $`U_{r+1}=W(W\partial_sU_r-\partial_sP_0\,\partial_wU_r)-(2r-1)U_r(W\partial_sW-\partial_sP_0\,\partial_wW)`$). By the statement already proved, applied to F = U<sub>r</sub> ($`1\le r\le\bar r+1`$) and F = w∓B<sub>0</sub>, we can divide I<sub>1</sub> by at most C(r̄)𝒟<sup>2</sup> points into open intervals I<sub>2</sub> such that on each I<sub>2</sub> either |ξ| ≤ B<sub>0</sub> or |ξ| ≥ B<sub>0</sub>, and each ξ<sup>(r)</sup>, $`1\le r\le\bar r+1`$, is everywhere positive, everywhere negative or identically zero. We keep the I<sub>2</sub> with |ξ| ≤ B<sub>0</sub>. There
```math
|\xi^{(r)}(s)|\le C_rB_0\,\mathrm{dist}(s,\partial I_2)^{-r},\quad0\le r\le\bar r.
```
This is clear for r = 0. If it holds for r−1 and $`h=\mathrm{dist}(s,\partial I_2)`$, then, since ξ<sup>(r)</sup> is monotone and of constant sign, $`|\xi^{(r)}|\ge|\xi^{(r)}(s)|`$ on $`[s,s+\frac h2]`$ or on $`[s-\frac h2,s]`$, so $`\frac h2|\xi^{(r)}(s)|\le2C_{r-1}B_0(\frac h2)^{-(r-1)}`$.

Let I<sub>2</sub> = (α,α′) and μ = α′−α. For h = 1, 2, … as long as $`2^{-h}\mu>t_0/2`$ take $`I'=[\alpha+2^{-h-1}\mu,\alpha+2^{-h}\mu]`$ and $`I'=[\alpha'-2^{-h}\mu,\alpha'-2^{-h-1}\mu]`$. On such an I′ $`\mathrm{dist}(\cdot,\partial I_2)\ge|I'|=2^{-h-1}\mu\ge t_0/4`$, which gives (4.1). The rest of I<sub>2</sub> consists of at most two intervals of length ≤ t<sub>0</sub>, or of one such interval; it is put into I<sub>exc</sub>, together with all removed points. □

**Lemma 15 (determinants)** [unchanged: R1, Lemma 15]**.** *Let g ∈ {1,2}, n<sub>0</sub> ∈ ℕ, let 𝒞 ⊂ ℝ<sup>g</sup> be convex with diameter ≤ ϱ ≤ 1, and let $`\Phi_1,\dots,\Phi_{n_0}\in C^{n_0}(𝒞)`$ with $`|\partial^\beta\Phi_i|\le A_i`$ for |β| ≤ n<sub>0</sub>. Then $`|\det(\Phi_i(p_j))_{i,j\le n_0}|\le C(n_0)\big(\prod A_i\big)\varrho^{e_g(n_0)}`$ for all $`p_1,\dots,p_{n_0}\in𝒞`$, where e<sub>g</sub>(n<sub>0</sub>) is the sum of the degrees of the first n<sub>0</sub> monomials in g variables, ordered by degree. So $`e_1(n_0)=\frac{n_0(n_0-1)}2`$.*

*Proof.* Taylor's formula at p<sub>1</sub>: $`\Phi_i(p)=\sum_{|\beta|<n_0}c_{i\beta}(p-p_1)^\beta+ℛ_i(p)`$, $`|c_{i\beta}|\le A_i`$, $`|ℛ_i|\le CA_i\varrho^{n_0}`$. Expand the determinant multilinearly in the rows. A term in which two rows contain the same monomial vanishes. In every other term the rows without remainder contain different monomials, and each row with a remainder contributes ϱ<sup>n<sub>0</sub></sup>, where n<sub>0</sub> is larger than the degrees of the first n<sub>0</sub> monomials. So every term is $`\le C\prod A_i\,\varrho^{e_g(n_0)}`$. □

### 4.2 Statement [new form of R1, Section 8]

Let $`n_1=\binom{d_1+3}3`$ and $`C_4=8C(n_1)`$ with the constant C(r̄) ≥ 1 of Lemma 14 for r̄ = n<sub>1</sub>. For N ≥ 2 put
```math
𝒟=\lceil(\log N)^{40}\rceil,\qquad t_0=\tfrac12c_\omega N^{-A}.
```

**Proposition K.** *There are C<sub>3</sub> ≥ 1, depending on ε only, and N<sub>3</sub>, depending on T, ε only, such that the following holds for all N ≥ N<sub>3</sub>. Let 0 < δ<sub>1</sub> ≤ 1 and $`0<\delta\le N^{-C_3}\delta_1`$. Let 𝔅 ⊂ ℝ<sup>2</sup> be a set that is invariant under translations by ℤ<sup>2</sup>, and let P ∈ ℝ[s,w], P ≢ 0, deg P ≤ 𝒟, be such that*

* *(K1) for every $`(X,s)\in𝔅\cap[0,1)^2`$ there is X″ ∈ ℝ with |X″−X| ≤ δ and P(s,X″) = 0;*
* *(K2) if I″ ⊂ [0,1] is an interval with |I″| ≥ 2t<sub>0</sub>, $`\xi:I''\to[-2,2]`$ is real analytic, P(s,ξ(s)) = 0 and $`|\xi'(s)|\le C_4/t_0`$ for s ∈ I″, and if B ∈ ℝ[s,w] has degree ≤ d and maximal modulus of the coefficients equal to 1, then $`|B(s,\xi(s))|>2\delta_1`$ for some s ∈ I″.*

*Then $`\#\{0\le j\le N:T^jz\in𝔅\}\le N^{\varepsilon'/2}`$ for every z ∈ ℝ<sup>2</sup>.*

(K1) says that 𝔅 lies in a δ-neighbourhood, in the direction of x, of an algebraic curve of polylogarithmic degree. (K2) says that no piece of this curve of length ≥ N<sup>−C</sup> is close to an algebraic curve of the bounded degree d. *The rest of this section is the proof.* The constants C depend on T, ε only, and N is large.

### 4.3 Integer points

Let z = (x,y) and $`𝔑=\{0\le j\le N:T^jz\in𝔅\}`$. If we add integers to $`x,y,\omega_1,\omega_2`$, then T<sup>j</sup> z changes by an element of ℤ<sup>2</sup> only. So we may assume $`x,y,\omega_1,\omega_2\in[0,1)`$. For 0 ≤ j ≤ N write
```math
s_j=y+j\omega_2-l_j\in[0,1),\qquad X_j=x+\tau jy+\alpha_j-m_j\in[0,1),\qquad l_j,m_j\inℤ,\qquad n_j=(j,l_j,m_j)\inℤ^3 .
```
Then |l<sub>j</sub>| ≤ N+1, $`|m_j|\le CN^2`$, and by (T1) for i ≠ j
```math
|s_i-s_j|\ge\|(i-j)\omega_2\|\ge c_\omega N^{-A}=2t_0.\qquad(4.2)
```

Let j ∈ 𝔑. By periodicity $`(X_j,s_j)\in𝔅\cap[0,1)^2`$. By (K1) there is X<sub>j</sub>″ with $`|X_j''-X_j|\le\delta`$, $`P(s_j,X_j'')=0`$. Apply Lemma 14 to P with I = [0,1], B<sub>0</sub> = 2, t<sub>0</sub> as above and r̄ = n<sub>1</sub>. By (4.2) an interval of length ≤ t<sub>0</sub> contains at most one of the points s<sub>j</sub>, so I<sub>exc</sub> contains at most C𝒟<sup>5</sup> of them, and there are at most C𝒟<sup>5</sup> log N pairs. If there are no pairs, then |𝔑| ≤ C𝒟<sup>5</sup> and we are done. Otherwise there is a pair (I′,ξ), with an irreducible factor P<sub>0</sub> of P, such that the set 𝔑<sub>1</sub> of all j ∈ 𝔑 with
```math
s_j\in I',\qquad|X_j-\xi(s_j)|\le\delta\qquad(4.3)
```
satisfies
```math
|𝔑|\le C𝒟^5+C𝒟^5\log N\,|𝔑_1|\le𝒟^7|𝔑_1|+𝒟^7.\qquad(4.4)
```

**Lemma 16** [changed: R1, Lemma 16]**.** *Let B ∈ ℝ[s,w] have degree ≤ d and maximal modulus of the coefficients equal to 1. Then $`\#\{j\in𝔑_1:|B(s_j,X_j)|\le\delta_1\}\le𝒟^3`$.*

*Proof.* For these j we have $`|B(s_j,\xi(s_j))|\le\delta_1+C\delta\le2\delta_1`$. By the last statement of Lemma 14, applied to F = B−2δ<sub>1</sub> and F = B+2δ<sub>1</sub>, the set $`\{s\in I':|B(s,\xi(s))|\le2\delta_1\}`$ is a union of at most $`2(𝒟+d)^2+1\le𝒟^3`$ intervals (or points); if B−2δ<sub>1</sub> or B+2δ<sub>1</sub> vanishes identically on the graph of ξ, it is I′ itself. If there were more than 𝒟<sup>3</sup> such j, one of these intervals, I″, would contain two different points s<sub>i</sub>, s<sub>j</sub>, so |I″| ≥ 2t<sub>0</sub> by (4.2). On I″ we have P(s,ξ(s)) = 0, and by (4.1) $`|\xi'|\le2C(n_1)|I'|^{-1}\le C_4/t_0`$. This contradicts (K2). □

### 4.4 A surface

Divide [0,N] into at most 2N<sup>κ</sup> intervals of length ≤ N<sup>1−κ</sup> and I′ into at most 2N<sup>κ</sup> intervals of length $`\le|I'|N^{-\kappa}`$. There is a cell (a product of two of these intervals) that contains at least $`\frac14N^{-2\kappa}|𝔑_1|`$ of the points (j,s<sub>j</sub>), j ∈ 𝔑<sub>1</sub>. Let 𝔑<sub>2</sub> be the set of these j.

For a multi-index $`𝖺=(𝖺_1,𝖺_2,𝖺_3)\inℕ_0^3`$ let $`\mu_{𝖺}(j,l,m)=j^{𝖺_1}l^{𝖺_2}m^{𝖺_3}`$ and $`w(𝖺)=𝖺_1+𝖺_2+2𝖺_3`$. There are $`n_1=\binom{d_1+3}3`$ monomials with |𝖺| ≤ d<sub>1</sub>, and $`\sum_{|𝖺|\le d_1}w(𝖺)=4\binom{d_1+3}4`$. For real u put
```math
\alpha(u)=u\,\omega_1+\tfrac{\tau u(u-1)}2\,\omega_2,\qquad\Psi(u,s)=\big(u,\ y+u\omega_2-s,\ x+\tau uy+\alpha(u)-\xi(s)\big).
```

*Claim: $`\det(\mu_{𝖺}(n_{j_i}))_{|𝖺|\le d_1,\,i\le n_1}=0`$ for all $`j_1,\dots,j_{n_1}\in𝔑_2`$.* For j ∈ 𝔑<sub>1</sub> we have $`n_j=\Psi(j,s_j)+(0,0,\theta_j)`$ with $`\theta_j=\xi(s_j)-X_j`$, |θ<sub>j</sub>| ≤ δ. In the variables ϑ<sub>1</sub> = u/N, $`\vartheta_2=s/|I'|`$ all derivatives of order ≤ n<sub>1</sub> of the components of Ψ are $`\le CN,\ CN,\ CN^2`$ for $`(u,s)\in[0,N]\times I'`$, by (4.1) with B<sub>0</sub> = 2. So the derivatives of μ<sub>𝖺</sub>∘Ψ are ≤ CN<sup>w(𝖺)</sup>, and the cell has diameter ≤ 2N<sup>−κ</sup> in the variables ϑ. By Lemma 15 with g = 2
```math
|\det(\mu_{𝖺}(n_{j_i}))|\le CN^{\sum w(𝖺)-\kappa e_2(n_1)}+CN^{C}\delta .
```
Let k<sub>1</sub> be the integer with $`\frac{k_1(k_1+1)}2\le n_1<\frac{(k_1+1)(k_1+2)}2`$. Then $`k_1\ge\sqrt{2n_1}-2\ge\frac{d_1^{3/2}}{\sqrt3}-2`$ and $`e_2(n_1)\ge\sum_{h<k_1}h(h+1)=\frac{(k_1-1)k_1(k_1+1)}3\ge\frac13(k_1-1)^3\ge0.06\,d_1^{9/2}`$ since d<sub>1</sub> ≥ 100, while $`\sum w(𝖺)=\frac16(d_1+3)(d_1+2)(d_1+1)d_1\le0.19\,d_1^4`$. As $`d_1^{1/2}\ge6/\kappa`$, $`\kappa e_2(n_1)\ge0.36\,d_1^4\ge\sum w(𝖺)+1`$. If C<sub>3</sub> is large enough, also $`N^C\delta\le N^{C-C_3}\le N^{-1}`$. So the determinant is an integer of modulus ≤ CN<sup>−1</sup> < 1. This proves the claim.

Therefore the vectors $`(\mu_{𝖺}(n_j))_{|𝖺|\le d_1}`$, j ∈ 𝔑<sub>2</sub>, span a proper subspace of ℚ<sup>n<sub>1</sub></sup>, and there is $`0\ne\Pi_0\inℚ[j,l,m]`$ of degree ≤ d<sub>1</sub> with $`\Pi_0(n_j)=0`$ for all j ∈ 𝔑<sub>2</sub>. We may assume 𝔑<sub>2</sub> ≠ ∅. One of the irreducible factors of Π<sub>0</sub> over ℚ, call it Π, vanishes at n<sub>j</sub> for all j in a set 𝔑<sub>3</sub> ⊂ 𝔑<sub>2</sub> with
```math
|𝔑_3|\ge\frac{|𝔑_2|}{d_1}\ge\frac{|𝔑_1|}{4d_1N^{2\kappa}}.\qquad(4.5)
```

For $`B_1\inℝ[j,l,m]`$ put
```math
B_1^*(u,s,w)=B_1\big(u,\ y+u\omega_2-s,\ x+\tau uy+\alpha(u)-w\big)\inℝ[u,s,w].
```
$`B_1\mapsto B_1^*`$ is an isomorphism of rings $`ℝ[j,l,m]\toℝ[u,s,w]`$, and $`B_1^*(j,s_j,X_j)=B_1(n_j)`$. Write
```math
\Pi^*(u,s,w)=\sum_{i=0}^{h}a_i(s,w)u^i,\qquad h\le2d_1,\quad\deg a_i\le d_1 .
```
Here we multiply Π<sup>\*</sup> (not Π, which stays in ℚ[j,l,m]) by a real constant such that the largest modulus of all coefficients of a<sub>0</sub>, …, a<sub>h</sub> is 1; let it be attained in a<sub>i<sub>0</sub></sub>. This does not change zeros and divisibility. By Lemma 16 with $`B=a_{i_0}`$ the set $`𝔑_4:=\{j\in𝔑_3:|a_{i_0}(s_j,X_j)|>\delta_1\}`$ satisfies
```math
|𝔑_3|\le|𝔑_4|+𝒟^3.\qquad(4.6)
```

### 4.5 A curve

Assume 𝔑<sub>4</sub> ≠ ∅. For j ∈ 𝔑<sub>4</sub> let $`F_j(u)=\Pi^*(u,s_j,\xi(s_j))`$. As $`\Pi^*(j,s_j,X_j)=0`$ and $`|\partial_w\Pi^*|\le CN^{2d_1}`$ for 0 ≤ u ≤ N, 0 ≤ s ≤ 1, |w| ≤ 2, $`|F_j(j)|\le\eta:=N^{C_5}\delta`$ with $`C_5=2d_1+1`$; and the coefficient of u<sup>i<sub>0</sub></sup> in F<sub>j</sub> is at least $`\delta_1-C\delta\ge\frac12\delta_1`$ in modulus. Put $`\delta_2=N^{-C_6}`$, where C<sub>6</sub> ≥ 1 depends on d<sub>1</sub> only and is chosen in 4.6.

*There is $`u_j\in[j,j+\delta_2]`$ with $`|F_j(u_j)|=2\eta`$.* Otherwise |F<sub>j</sub>| < 2η on [j,j+δ<sub>2</sub>]. Then the coefficients of the polynomial $`\vartheta\mapsto F_j(j+\delta_2\vartheta)`$ of degree ≤ h are ≤ Cη (norms on a finite dimensional space are equivalent), so the coefficients of F<sub>j</sub> are
```math
\le C\eta\,\delta_2^{-h}(1+N)^h\le CN^{C_5+2d_1C_6+2d_1}\delta\le CN^{C_5+2d_1C_6+2d_1-C_3}\delta_1<\tfrac12\delta_1,
```
if $`C_3\ge C_5+2d_1C_6+2d_1+1`$ (as we assume), a contradiction (also if h = 0). In the same way $`2\eta<\frac12\delta_1`$.

Let
```math
P^{(2)}(s,u)=G_+(s,u)G_-(s,u),\qquad G_\pm(s,u)=\mathrm{Res}_w\big(P_0(s,w),\,\Pi^*(u,s,w)\mp2\eta\big)\inℝ[s,u]
```
(if deg<sub>w</sub> Π<sup>\*</sup> = 0, put $`G_\pm=\Pi^*\mp2\eta`$). $`G_\pm(s_j,u_j)=0`$ for one of the signs, because w = ξ(s<sub>j</sub>) is a common zero. *G<sub>±</sub> ≢ 0:* P<sub>0</sub> is irreducible in ℝ[u,s,w] with positive degree in w. If G<sub>±</sub> ≡ 0, then P<sub>0</sub> divides Π<sup>\*</sup> ∓ 2η, or Π<sup>\*</sup> ∓ 2η = 0; in both cases $`\Pi^*(u,s,\xi(s))=\pm2\eta`$ for all u ∈ ℝ, s ∈ I′, so $`|a_{i}(s,\xi(s))|\le2\eta`$ for all i and s ∈ I′, in contradiction to $`|a_{i_0}(s_j,\xi(s_j))|\ge\frac12\delta_1>2\eta`$ for j ∈ 𝔑<sub>4</sub>. The degree of P<sup>(2)</sup> is $`\le2(𝒟+3d_1)^2\le𝒟^3`$.

Apply Lemma 14 to P<sup>(2)</sup> (with u in the role of w and 𝒟<sup>3</sup> in the role of 𝒟), I = I′, B<sub>0</sub> = 2N, the same t<sub>0</sub> (we may assume t<sub>0</sub> ≤ |I′|; otherwise |𝔑<sub>1</sub>| ≤ 1 by (4.2)) and r̄ = n<sub>1</sub>. If there are no pairs, then $`|𝔑_4|\le C𝒟^{15}`$. Otherwise, as in (4.4), there is a pair (I″,ν), I″ ⊂ I′, $`\nu:I''\to[-2N,2N]`$,
```math
|\nu^{(r)}|\le CN|I''|^{-r}\quad(0\le r\le n_1),\qquad(4.7)
```
such that $`𝔑_5=\{j\in𝔑_4:s_j\in I'',\ |j-\nu(s_j)|\le\delta_2\}`$ satisfies
```math
|𝔑_4|\le𝒟^{17}|𝔑_5|+𝒟^{17}.\qquad(4.8)
```
By (4.1) also $`|\xi^{(r)}|\le C|I'|^{-r}\le C|I''|^{-r}`$ on I″.

### 4.6 A second surface and the end of the proof

Divide I″ into at most 2N<sup>κ</sup> intervals of length $`\le|I''|N^{-\kappa}`$; one of them contains s<sub>j</sub> for all j in a set 𝔑<sub>6</sub> ⊂ 𝔑<sub>5</sub> with $`|𝔑_6|\ge\frac12N^{-\kappa}|𝔑_5|`$.

Let $`d_\Pi=\deg\Pi\in[1,d_1]`$. The multiples of Π in the space $`ℚ[j,l,m]_{\le d_1}`$ of polynomials of degree ≤ d<sub>1</sub> form a subspace of dimension $`\binom{d_1-d_\Pi+3}3`$. Let 𝒜 be a set of multi-indices 𝖺, |𝖺| ≤ d<sub>1</sub>, such that the classes of the monomials μ<sub>𝖺</sub>, 𝖺 ∈ 𝒜, form a basis of the quotient; $`n_2:=\#𝒜\ge\binom{d_1+3}3-\binom{d_1+2}3=\binom{d_1+2}2`$, n<sub>2</sub> ≤ n<sub>1</sub>.

*Claim: $`\det(\mu_{𝖺}(n_{j_i}))_{𝖺\in𝒜,\,i\le n_2}=0`$ for all $`j_1,\dots,j_{n_2}\in𝔑_6`$.* For j ∈ 𝔑<sub>6</sub> we have $`n_j=\Psi(\nu(s_j),s_j)+O(N\delta_2+\delta)`$. In the variable ϑ = s/|I″| the derivatives of order ≤ n<sub>2</sub> of $`\mu_{𝖺}(\Psi(\nu(s),s))`$ are ≤ CN<sup>w(𝖺)</sup> by (4.7). Lemma 15 with g = 1 gives
```math
|\det|\le CN^{\sum_{𝖺\in𝒜}w(𝖺)-\kappa n_2(n_2-1)/2}+CN^{C}(\delta_2+\delta),
```
and $`\sum_{𝒜}w(𝖺)\le2d_1n_2`$, $`\kappa\frac{n_2-1}2\ge\frac\kappa4(d_1^2+3d_1)\ge\frac{\kappa d_1}4d_1\ge9d_1`$ (as κd<sub>1</sub> ≥ 36). The constant C in the exponent of the last term depends on d<sub>1</sub> only, not on $`C_5,C_6,C_3`$. We choose C<sub>6</sub> larger than C+1, and then C<sub>3</sub>. So the determinant is an integer of modulus < 1.

Hence there is a nonzero linear combination $`\Pi_2\inℚ[j,l,m]`$ of the monomials μ<sub>𝖺</sub>, 𝖺 ∈ 𝒜, with $`\Pi_2(n_j)=0`$ for all j ∈ 𝔑<sub>6</sub>. By the choice of 𝒜, Π does not divide Π<sub>2</sub>. As Π is irreducible over ℚ, Π and Π<sub>2</sub> are coprime in ℚ[j,l,m], hence in ℝ[j,l,m] (the existence of a common factor is equivalent to the solvability of the linear system $`\Pi\,U=\Pi_2\,U_2`$, U<sub>2</sub> ≠ 0, deg U<sub>2</sub> < deg Π, and this does not depend on the field). So Π<sup>\*</sup> and Π<sub>2</sub><sup>\*</sup> are coprime in ℝ[u,s,w]. If 𝔑<sub>6</sub> = ∅, there is nothing to do. Otherwise Π<sup>\*</sup> has positive degree in u: if not, Π<sup>\*</sup> = a<sub>0</sub>, i<sub>0</sub> = 0 and $`a_0(s_j,X_j)=0`$ for j ∈ 𝔑<sub>4</sub>, which contradicts the definition of 𝔑<sub>4</sub>. Let
```math
B_2(s,w)=\mathrm{Res}_u(\Pi^*,\Pi_2^*)\ \text{ if }\deg_u\Pi_2^*\ge1,\qquad B_2=\Pi_2^*\ \text{ if }\deg_u\Pi_2^*=0.
```
Then $`0\ne B_2\inℝ[s,w]`$, $`\deg B_2\le4d_1\cdot d_1=d`$, and $`B_2(s_j,X_j)=0`$ for all j ∈ 𝔑<sub>6</sub>, because u = j is a common zero of $`\Pi^*(\cdot,s_j,X_j)`$ and $`\Pi_2^*(\cdot,s_j,X_j)`$. By Lemma 16, applied to B<sub>2</sub> divided by a coefficient of maximal modulus, $`|𝔑_6|\le𝒟^3`$.

Now collect (4.4), (4.5), (4.6), (4.8): $`|𝔑_5|\le2N^\kappa𝒟^3`$, $`|𝔑_4|\le N^\kappa𝒟^{21}`$, $`|𝔑_3|\le N^\kappa𝒟^{22}`$, $`|𝔑_1|\le N^{3\kappa}𝒟^{23}`$, $`|𝔑|\le N^{3\kappa}𝒟^{31}\le N^{4\kappa}=N^{\varepsilon'/2}`$ for large N, since 𝒟 is polylogarithmic in N and κ = ε′/8. (If 𝔑<sub>4</sub> = ∅, this is also true.) This proves Proposition K. □

*Remark.* The proof uses that the vector n<sub>j</sub> of integers is, up to a tiny error, a polynomial of bounded degree in j and in the point (X<sub>j</sub>,s<sub>j</sub>), and that the points s<sub>j</sub> are separated by a power of N. It uses no information on the set 𝔅 except (K1), (K2) and the invariance under ℤ<sup>2</sup>.

## 5. The first scales; Proposition A

In this section Proposition K is applied to a neighbourhood of a level curve of v. Let C<sub>3</sub>, C<sub>4</sub> be the constants of Proposition K and $`\eta_1,r_1,C_1`$ those of Lemma 13 for d = 4d<sub>1</sub><sup>2</sup>. All of them depend on v, T, 𝒦, ε only.

**Lemma 9 (resonant sites)** [new]**.** *There are C<sub>\*</sub> ≥ 1 and N<sub>1</sub> depending on v, T, 𝒦, ε only such that*
```math
\#\{0\le j\le N:|v(T^jz)-e|\le N^{-C_*}\}\le N^{\varepsilon'/2}\qquad\text{for all }N\ge N_1,\ z\inℝ^2,\ e\in𝒦 .
```

*Proof.* Put
```math
A_2=r_1(A+1),\quad C_*=M(C_3+A_2+1),\quad\delta_0=N^{-C_*},\quad\delta_1=N^{-A_2},\quad\delta=3M(3C_R\delta_0)^{1/M},
```
$`𝔅=\{z\inℝ^2:|v(z)-e|\le\delta_0\}`$. Then $`\delta=CN^{-C_*/M}\le N^{-C_3}\delta_1`$ for large N, and δ<sub>0</sub> ≤ δ<sub>1</sub>.

*The polynomial.* There is a real polynomial p(s,w) of degree $`\le C\log(1/\delta_0)`$ with $`|p(s,w)-v(w,s)|\le\delta_0`$ for real |s| ≤ 1, |w| ≤ 3. (Truncate the Fourier series of v at $`|n|\le C\log(1/\delta_0)`$; the rest is ≤ δ<sub>0</sub>/2 because $`|\hat v(n)|\le Ce^{-c|n|}`$. Replace the exponentials $`𝐞(n_1w+n_2s)`$, whose arguments are $`\le\Theta=C\log(1/\delta_0)`$, by their Taylor polynomials of degree $`L=C'\log(1/\delta_0)`$; for L ≥ e<sup>2</sup>Θ the error is $`\le\Theta^{L+1}/(L+1)!\le(e\Theta/(L+1))^{L+1}\le e^{-L}`$. The result is real, because $`\hat v(-n)=\overline{\hat v(n)}`$.) Put
```math
P(s,w)=(p(s,w)-e)^2-4\delta_0^2 .
```
Its degree is ≤ C log N ≤ 𝒟. P ≢ 0, because otherwise $`|v-e|\le3\delta_0`$ on 𝕋<sup>2</sup>, which is false for large N (uniformly in e), as v is not constant.

*(K1).* Let $`(X,s)\in𝔅\cap[0,1)^2`$. Then $`|p(s,X)-e|\le2\delta_0`$, so P(s,X) ≤ 0. By Lemma 8 the X′ ∈ [X,X+δ] with $`|v(X',s)-e|\le3\delta_0`$ lie in at most M intervals of length $`2(3C_R\delta_0)^{1/M}`$ (for large N each zero modulo 1 gives at most one interval). So there is X′ ∈ [X,X+δ] with $`|v(X',s)-e|>3\delta_0`$, and so P(s,X′) > 0. Hence P(s,·) has a zero in [X,X+δ].

*(K2).* Let I″, ξ be as in (K2) and suppose that B has degree ≤ d, maximal coefficient 1, and $`|B(s,\xi(s))|\le2\delta_1`$ on I″. As P(s,ξ(s)) = 0, we have $`|p(s,\xi(s))-e|=2\delta_0`$ and $`|v(\xi(s),s)-e|\le3\delta_0`$ on I″. Let $`\ell=\eta_1t_0/C_4`$. Choose y<sub>0</sub> with $`[y_0,y_0+\ell]\subset I''`$ and put $`x_0=\xi(y_0)`$, $`z_0=(x_0,y_0)`$, $`Q(y,x)=B(y,x)/\|B\|_{z_0}`$. As |z<sub>0</sub>| ≤ 3, $`\|B\|_{z_0}\ge c`$. For $`y\in[y_0,y_0+\ell]`$ and x = ξ(y) we have $`|y-y_0|\le\eta_1`$, $`|x-x_0|\le\ell C_4/t_0=\eta_1`$, $`|v(x,y)-e|\le3\delta_0\le3\delta_1`$, $`|Q(y,x)|\le C\delta_1`$. So Lemma 13 (with Cδ<sub>1</sub> ≤ 1 in the role of δ, N large) gives $`\ell\le C_1(C\delta_1)^{1/r_1}\le CN^{-A-1}`$. But ℓ ≥ cN<sup>−A</sup>. This is a contradiction for large N.

So Proposition K applies and gives the claim. □

**Lemma 10** [changed: R1, Lemma 10; up to b<sup>ε′/2</sup> resonant sites instead of 2M]**.** *Let $`0<c_0\le\frac1{16M}`$ and $`a_0=c_0/C_*`$; let b be large (the lower bound for b does not depend on $`c_0,\lambda,e,z_0`$), $`b\le\lambda^{a_0}`$, and $`\lambda\ge\lambda(v,T,𝒦,\varepsilon,c_0)`$. Let $`z_0=(x_0,y_0)\inℝ^2`$, e ∈ 𝒦, and let V<sub>0</sub> be the set of all k ∈ [0,b−1] with $`|v(T^kz_0)-e|\le\lambda^{-c_0}`$. Then $`|V_0|\le b^{\varepsilon'/2}`$. Let $`z=(x,y)\inℂ^2`$ with $`|x-x_0|+\tau_+b|y-y_0|\le\lambda^{-2c_0}`$, and for intervals Λ′ ⊂ [0,b−1] let V = V<sub>0</sub>∩Λ′.*

*(a) $`|v(T^kz)-e|\ge\frac12\lambda^{-c_0}`$ for $`k\in[0,b-1]\setminus V_0`$, and $`\|G_{\Lambda'\setminus V}(z)\|\le4\lambda^{-1+c_0}\le1`$.*

*(b) If V ≠ ∅, then the matrix S of Lemma 3 is $`S=\mathrm{diag}(\lambda(v(T^kz)-e))_{k\in V}+K`$ with ‖K‖ ≤ 3, and $`\varphi=\varphi_{\Lambda'}=\det S`$ is holomorphic in $`\{|x-x_0|+\tau_+b|y-y_0|<\lambda^{-2c_0}\}`$ and satisfies $`|\varphi|\le\lambda^{2|V|}`$ there.*

*(c) If z is (b,¼)-bad, then $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}`$ for some interval Λ′ ⊂ [0,b−1] with |Λ′| ≥ √b. For every such Λ′ we have V ≠ ∅ and $`|\varphi_{\Lambda'}(z)|\le\lambda^{-b^\beta/2}`$.*

*Proof.* $`\lambda^{-c_0}\le b^{-C_*}`$, so Lemma 9 gives $`|V_0|\le b^{\varepsilon'/2}`$.

(a) Both components of $`T^kz-T^kz_0`$ are $`\le\lambda^{-2c_0}`$ in modulus, so $`|v(T^kz)-e|\ge\lambda^{-c_0}-C_v\lambda^{-2c_0}\ge\frac12\lambda^{-c_0}`$. The operator H<sub>Λ′∖V</sub>−E is a diagonal matrix with entries of modulus $`\ge\frac12\lambda^{1-c_0}`$ plus a matrix of norm ≤ 2. (b) By (a) G<sub>Λ′∖V</sub>, and so S, is holomorphic. $`K=R_V\Delta R_V-R_V\Delta G_{\Lambda'\setminus V}\Delta R_V`$, $`\|K\|\le2+4\cdot4\lambda^{-1+c_0}\le3`$; $`\|S\|\le\lambda(C_v+e_0)+3\le\lambda^2`$.

(c) Suppose $`\|G_{\Lambda'}(z)\|_2<\frac18\lambda^{b^\beta}`$ for all Λ′ with |Λ′| ≥ √b. Then (G1) holds with s = ¼. Apply Lemma 2 with Λ = [0,b−1], V = V<sub>0</sub>, p = |V<sub>0</sub>|, D = 1, $`\ell=\lceil b^{\beta+\varepsilon'}\rceil`$, h = b<sup>β</sup>, γ′ = 1−2c<sub>0</sub>. Condition (i) holds with Q = {m}: $`2|v(T^mz)-e|^{-1}\lambda^{-1}\le4\lambda^{-1+c_0}\le\lambda^{-(1-2c_0)}`$. Condition (ii) holds, because the components of V<sub>0</sub><sup>+</sup> have at least $`\min(b,\ell+1)\ge\sqrt b`$ elements. Here ϑ ≤ 4b<sup>−ε′</sup> and $`2|V_0^+|+1+p+2h+1\le Cb^{\varepsilon'/2}b^{\beta+\varepsilon'}\le Cb^{1-2\varepsilon'}`$. So for $`|m-n|\ge b/10`$ we get $`|G_{[0,b-1]}(m,n)|\le\lambda^{-(1-2c_0-Cb^{-\varepsilon'})|m-n|}<\frac14\lambda^{-\gamma_b|m-n|}`$, as $`1-2c_0\ge\frac78`$ and γ<sub>b</sub> ≤ ½. So z is (b,¼)-good. This proves the first claim. Now let $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}`$; then $`\|G_{\Lambda'}(z)\|\ge\lambda^{b^\beta}/(8\sqrt b)`$, so V ≠ ∅ by (a), and Lemma 3(d) with g = 1, s<sub>0</sub> ≤ λ<sup>2</sup> gives $`|\varphi|\le18\,b\,\lambda^{2b^{\varepsilon'/2}}\,8\sqrt b\,\lambda^{-b^\beta}\le\lambda^{-b^\beta/2}`$, as b is large. □

**Proof of Proposition A** [changed: R1, Section 4]**.** Let $`c_0=\frac1{16M}`$, $`a_0=c_0/C_*`$, a′ = a<sub>0</sub>/2, N ≤ λ<sup>a′</sup>, N and λ large; then $`2N\le\lambda^{a_0}`$, i.e. $`\lambda^{-c_0}\le(2N)^{-C_*}`$.

*C(N).* Let D = D(N). If $`|v(T^kz)-e|>\lambda^{-c_0}`$ for all k in a block of length D, then this block is (D,1)-good: the Neumann series gives $`|G_{\Lambda'}(m,n)|\le(4\lambda^{-1+c_0})^{|m-n|+1}`$ for its subintervals Λ′ (the diagonal part has entries of modulus $`\ge\lambda^{1-c_0}`$, each hopping term costs at most $`2\lambda^{-1+c_0}`$, and the series starts with |m−n| hoppings), and $`4\lambda^{-1+c_0}\le\lambda^{-3/4}`$; so also $`\|G_{\Lambda'}\|_2\le D\lambda^{-3/4}<\lambda^{D^\beta}`$. So every bad block $`[j,j+D-1]\subset[0,2N]`$, 0 ≤ j ≤ N, contains one of the sites k ∈ [0,2N] with $`|v(T^kz)-e|\le\lambda^{-c_0}`$. By Lemma 9 there are at most (2N)<sup>ε′/2</sup> such sites. So there are at most $`D(N)(2N)^{\varepsilon'/2}\le N^{\varepsilon'}`$ such j.

*LDT(N).* Fix $`(x_0,y)\inℝ^2`$ and apply Lemma 10 with b = N, $`z_0=(x_0,y)`$ and points (x,y) with the same y; then $`T^k(x,y)=(x+t_k,y_k)`$ with a real t<sub>k</sub> that does not depend on x. Let $`\varrho=C_R^{1/M}\lambda^{-4c_0}`$. For k ∈ V<sub>0</sub> the x near x<sub>0</sub> for which x+t<sub>k</sub> has distance < ϱ from a zero of v(·,y<sub>k</sub>)−e lie in at most M discs of radius ϱ. These at most MN<sup>ε′/2</sup> discs do not cover $`\{|x-x_0|\le\lambda^{-3c_0}\}`$, since $`MN^{\varepsilon'/2}\varrho^2<\lambda^{-6c_0}`$ (as $`N\le\lambda^{c_0}`$). So there is x<sub>1</sub> with $`|x_1-x_0|\le\lambda^{-3c_0}`$ and, by Lemma 8, $`|v(T^k(x_1,y))-e|\ge\lambda^{-4Mc_0}=\lambda^{-1/4}`$ for all k ∈ V<sub>0</sub>. For every Λ′ with V ≠ ∅ the smallest singular value of S at x<sub>1</sub> is $`\ge\lambda^{3/4}-3\ge1`$, so $`|\varphi_{\Lambda'}(x_1,y)|\ge1`$. By Lemma 5, applied to φ<sub>Λ′</sub>(·,y) with w<sub>1</sub> = x<sub>1</sub>, $`\rho=\frac12\lambda^{-2c_0}`$, $`K=\lambda^{c_0/2}\ge100`$, $`a=2N^{\varepsilon'/2}\log\lambda`$, $`t=\frac12N^\beta\log\lambda>2a`$ (the disc |x−x<sub>1</sub>| < ρ lies in $`|x-x_0|<\lambda^{-2c_0}`$), the set of x with $`|x-x_1|\le\frac12\lambda^{-2.5c_0}`$ and $`|\varphi_{\Lambda'}(x,y)|\le\lambda^{-N^\beta/2}`$ is covered by at most $`\frac{16}{c_0}N^{\varepsilon'/2}`$ discs of radius $`\le\lambda^{-cN^{\beta-\varepsilon'/2}}`$, c = c<sub>0</sub>/64. The disc $`|x-x_1|\le\frac12\lambda^{-2.5c_0}`$ contains $`\{|x-x_0|\le\rho_N\}`$, because $`\lambda^{-3c_0}+\rho_N\le\frac12\lambda^{-2.5c_0}`$. By Lemma 10(c) the (N,¼)-bad x with $`|x-x_0|\le\rho_N`$ lie in the union of these sets over at most N<sup>2</sup> intervals Λ′. The sum of all radii is $`\le N^2\cdot\frac{16}{c_0}N^{\varepsilon'/2}\lambda^{-cN^{\beta-\varepsilon'/2}}\le\lambda^{-N^\sigma}`$, because σ < β−ε′/2 and N is large. □

## 6. The structure near a real centre; Proposition B

This section is [R1, Section 5]. There T enters only through Lemmas 4 and 7 and through the fact that $`T^j(x,y_0)=(x+t_j,y_0+j\omega_2)`$ with a real t<sub>j</sub> that does not depend on x.

**Lemma 11** [unchanged up to notation: R1, Lemma 11; the set 𝒥 of the proof is called 𝒦 there]**.** *Let N, λ be large and suppose that C(N) holds. Let z<sub>0</sub> ∈ ℝ<sup>2</sup>, e ∈ 𝒦, D = D(N). For every interval Λ′ ⊂ [0,N−1] with |Λ′| ≥ √N there is a set V = V(Λ′) ⊂ Λ′ (depending on z<sub>0</sub>, e), a union of at most 3N<sup>ε′</sup> intervals with $`|V|\le3N^{\varepsilon'}D`$, such that the following holds for all z ∈ ℂ<sup>2</sup> with $`|z-z_0|\le\lambda^{-5D}`$.*

*(a) Every block of length D contained in Λ′∖V is (D,2)-good at z, and $`\|G_{\Lambda'\setminus V}(z)\|\le\lambda^D`$. If V ≠ ∅, then $`\varphi_{\Lambda'}(z)=\det S`$ (Lemma 3) is holomorphic in $`\{|z-z_0|<\lambda^{-5D}\}`$ and $`|\varphi_{\Lambda'}|\le\lambda^{2D|V|}`$ there.*

*(b) If z is (N,¼)-bad, then there is an interval Λ′ ⊂ [0,N−1], |Λ′| ≥ √N, with $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}`$. For every such Λ′ we have V(Λ′) ≠ ∅ and $`|\varphi_{\Lambda'}(z)|\le\lambda^{-N^\beta/2}`$.*

*(c) Let $`D\le D_2\le\sqrt N`$. If every block of length D<sub>2</sub> contained in Λ′ is (D<sub>2</sub>,2)-good at z, then $`\|G_{\Lambda'}(z)\|\le\lambda^{D_2}`$ and, if V ≠ ∅, $`|\varphi_{\Lambda'}(z)|\ge\lambda^{-D_2|V|}`$.*

*Proof.* Let 𝒥 be the set of all j with $`[j,j+D-1]\subset\Lambda'`$ for which T<sup>j</sup> z<sub>0</sub> is (D,1)-bad; |𝒥| ≤ N<sup>ε′</sup> by C(N). Let V be the union of the blocks [j,j+D−1], j ∈ 𝒥, and of those components of the rest of Λ′ that have fewer than D elements. There are at most |𝒥|+1 such components, so V is a union of at most 2|𝒥|+1 intervals of length ≤ D.

(a) Blocks of length D in Λ′∖V are (D,1)-good at z<sub>0</sub>, so (D,2)-good at z by Lemma 7 and (3.1). Every component of Λ′∖V has at least D elements, so by Lemma 1 (with γ = γ<sub>D</sub>) $`\|G_{\Lambda'\setminus V}(z)\|\le4N\lambda^{D^\beta}\le\lambda^D`$. Hence S is holomorphic in z, and by Lemma 3(b) $`\|S\|\le\lambda(C_v+e_0)+2+4\lambda^D\le\lambda^{2D}`$.

(b) Suppose $`\|G_{\Lambda'}(z)\|_2<\frac18\lambda^{N^\beta}`$ for all these Λ′. Then (G1) holds with s = ¼. To get (G2) we apply Lemma 2 with Λ = [0,N−1], V = V(Λ), $`p=\lfloor3N^{\varepsilon'}\rfloor`$, $`\ell=\lceil N^{\beta+\varepsilon'}\rceil`$, h = N<sup>β</sup>, $`\gamma'=\gamma_D-\frac8D`$. Condition (i): if dist(m,V) ≥ D (or V = ∅), take the block Q ⊂ Λ of length D containing m as centrally as possible. It does not meet V, so it is (D,2)-good at z, and |m−q| ≥ D/4 for its boundary pairs (q,q′), whence $`2|G_Q(m,q)|\le4\lambda^{-\gamma_D(|m-q'|-1)}\le\lambda^{-\gamma'|m-q'|}`$, because $`\frac8D|m-q'|\ge2\ge\gamma_D+\log_\lambda4`$. Condition (ii): every component of V<sup>+</sup> has at least $`\min(N,\ell+1)\ge\sqrt N`$ elements. Here $`\vartheta=\frac{h+1}{\ell-D}\le4N^{-\varepsilon'}`$, $`|V^+|\le|V|+2\ell p\le20N^{\beta+2\varepsilon'}=20N^{1-2\varepsilon'}`$, so $`2|V^+|+D+p+2h+1\le50N^{1-2\varepsilon'}`$. For $`|m-n|\ge N/10`$ Lemma 2 gives
```math
|G_\Lambda(m,n)|\le\lambda^{-(\gamma_D-8/D-4N^{-\varepsilon'}-500N^{-2\varepsilon'})|m-n|}.
```
Since D = D(N) is polylogarithmic in N and large, $`\gamma_D-\gamma_N-\frac8D-504N^{-\varepsilon'}\ge\frac14D^{-1/2}-\frac{10}D\ge\frac18D^{-1/2}`$ and $`\frac18D^{-1/2}\frac N{10}>\log_\lambda4`$. So (G2) holds with s = ¼, and z is (N,¼)-good. This proves the first claim.

Now let $`\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}`$, so $`\|G_{\Lambda'}(z)\|\ge\lambda^{N^\beta}/(8\sqrt N)>18\lambda^{2D}`$. By (a) V ≠ ∅. Lemma 3(d) with g ≤ λ<sup>D</sup> gives $`|\varphi_{\Lambda'}|\le18\lambda^{2D}|V|\lambda^{2D|V|}8\sqrt N\lambda^{-N^\beta}\le\lambda^{-N^\beta/2}`$, because $`D|V|\le3N^{\varepsilon'}D^2`$ and N is large.

(c) Lemma 1 at the scale D<sub>2</sub> gives $`\|G_{\Lambda'}(z)\|\le4N\lambda^{D_2^\beta}\le\lambda^{D_2}`$; then use Lemma 3(c). □

**Lemma 12** [unchanged: R1, Lemma 12]**.** *Let N, λ be large, D = D(N), $`D_1=D_1(N)`$, and suppose that LDT(D<sub>1</sub>) holds. Let $`z_0=(x_0,y_0)\inℝ^2`$. The set of all x ∈ ℂ, $`|x-x_0|\le\lambda^{-5D-1}`$, for which at least one block $`[j,j+D_1-1]\subset[0,N-1]`$ is (D<sub>1</sub>,¼)-bad at (x,y<sub>0</sub>) is contained in a union of discs with sum of radii ≤ λ<sup>−9D</sup>.*

*Proof.* $`T^j(x,y_0)=(x+t_j,y_0+j\omega_2)`$ with a real t<sub>j</sub> that does not depend on x. So for each j the set in question is a translate of a set as in LDT(D<sub>1</sub>), as long as $`|x-x_0|\le\rho_{D_1}`$; and $`\rho_{D_1}=\lambda^{-5D(D_1)-2}\ge\lambda^{-5D-1}`$ since $`D(D_1(N))\le D(N)-1`$ for large N. The sum of all radii is $`\le N\lambda^{-D_1^\sigma}\le N\lambda^{-10D}\le\lambda^{-9D}`$. □

**Proof of Proposition B** [unchanged: R1, Section 5]**.** Let $`(x_0,y)\inℝ^2`$, $`z_0=(x_0,y)`$, D = D(N), $`D_1=D_1(N)`$. By Lemma 12, since $`\lambda^{-9D}<\lambda^{-5D-3}`$, there is x<sub>1</sub> with $`|x_1-x_0|\le\lambda^{-5D-3}`$ such that all blocks of length D<sub>1</sub> in [0,N−1] are (D<sub>1</sub>,¼)-good at (x<sub>1</sub>,y). By Lemma 11(c) with $`D_2=D_1\le\sqrt N`$, $`|\varphi_{\Lambda'}(x_1,y)|\ge\lambda^{-D_1|V(\Lambda')|}`$ for all Λ′ with V(Λ′) ≠ ∅. Put $`H=6N^{\varepsilon'}DD_1`$; then $`\lambda^{-H}\le|\varphi_{\Lambda'}(x_1,y)|`$ and $`|\varphi_{\Lambda'}(\cdot,y)|\le\lambda^{H}`$ on $`|x-x_0|<\lambda^{-5D}`$. Apply Lemma 5 to φ<sub>Λ′</sub>(·,y) with w<sub>1</sub> = x<sub>1</sub>, $`\rho=\frac12\lambda^{-5D}`$, K = λ ≥ 100, a = H log λ, $`t=\frac12N^\beta\log\lambda`$ (> 2a, see below): the set of x with $`|x-x_1|\le\frac12\lambda^{-5D-1}`$ and $`|\varphi_{\Lambda'}(x,y)|\le\lambda^{-N^\beta/2}`$ is covered by at most 4H discs of radius $`\le\lambda^{-(\frac12N^\beta-2H)/(4H)}`$. By (3.1) $`H\le\frac1{40}N^{2\varepsilon'}`$ for large N, so $`(\frac12N^\beta-2H)/(4H)\ge N^{\beta-2\varepsilon'}\ge 2N^{\sigma}`$ for large N, as $`\beta-2\varepsilon'=\sigma+\varepsilon'`$. The x with $`|x-x_0|\le\rho_N=\lambda^{-5D-2}`$ satisfy $`|x-x_1|\le\frac12\lambda^{-5D-1}`$, and by Lemma 11(b) those for which (x,y) is (N,¼)-bad lie in the union of these sets over the at most N<sup>2</sup> intervals Λ′. The sum of the radii is $`\le N^2\cdot4H\lambda^{-2N^\sigma}\le\lambda^{-N^\sigma}`$. □

## 7. The extension lemma: proof of Proposition C

This section is [R1, Section 6]; only the factor τ in Step 6 is new.

Let q be large, b = b(q), D = D(b), $`D_1=D_1(b)`$, $`q'=\Phi(q)=6D_1`$, b′ = b(q′). Since D, D<sub>1</sub>, q′, b′ are polylogarithmic in q, we have for large q: q′ < q, b′ ≤ √b, and
```math
5D+3\le 5D_1+2\le q^{1/3},\qquad (6D_1)^{1/3}\le5D .\qquad(7.1)
```
(The last inequality holds since $`D_1\le(10D)^{40/33}+1`$.) Suppose C(b) and LDT(D<sub>1</sub>) hold and that there is a q-datum (z<sub>0</sub>,ℰ,Q), $`z_0=(x_0,y_0)`$, at the energy λe. We construct a q′-datum at the same energy.

**Step 1.** We use Lemma 11 with N = b and centre z<sub>0</sub>. All points (x,y) in (D3) satisfy $`|z-z_0|\le2\lambda^{-q^{1/3}}\le\lambda^{-5D}`$. So by Lemma 11(b) each y ∈ ℰ belongs to one of the sets
```math
ℰ_{\Lambda'}=\{y\inℰ:\exists x\inℂ,\ |x-x_0|\le\lambda^{-q^{1/3}},\ \|G_{\Lambda'}(x,y)\|_2\ge\tfrac18\lambda^{b^\beta},\ |Q(y,x)|\le\lambda^{-q^3}\},
```
Λ′ ⊂ [0,b−1], |Λ′| ≥ √b. They are compact (projections of compact sets, see 3.2), and there are at most b<sup>2</sup> of them. Fix Λ′ with $`|ℰ_{\Lambda'}|\ge b^{-2}\lambda^{-q}`$ and put $`ℰ_1=ℰ_{\Lambda'}`$, V = V(Λ′), φ = φ<sub>Λ′</sub>. Then V ≠ ∅.

**Step 2 (zeros of φ).** Let $`\rho'=\frac12\lambda^{-5D}`$. In $`\{|x-x_0|<\rho',|y-y_0|<\rho'\}`$ φ is holomorphic and $`|\varphi|\le\lambda^{2D|V|}`$. The set of radii r for which the circle |x−x<sub>0</sub>| = r meets a disc of radius r′ has measure ≤ 2r′. So by Lemma 12 (with N = b; note $`\frac{\rho'}{4\lambda}=\frac18\lambda^{-5D-1}`$ and $`2\lambda^{-9D}<\frac{\rho'}{8\lambda}`$) there is $`r_x\in[\frac{\rho'}{8\lambda},\frac{\rho'}{4\lambda}]`$ such that all blocks of length D<sub>1</sub> in [0,b−1] are (D<sub>1</sub>,¼)-good at (x,y<sub>0</sub>) whenever $`|x-x_0|=r_x`$. Put $`r_y=\lambda^{-5D_1}`$. By Lemma 7 (at the block length D<sub>1</sub>; $`j\le b\le\lambda^{D/20}\le\lambda^{D_1/10}`$ by (3.1)) these blocks are (D<sub>1</sub>,½)-good at (x,y) for $`|x-x_0|=r_x`$, $`|y-y_0|\le r_y`$, y ∈ ℂ. As $`r_x+r_y\le\lambda^{-5D}`$ and $`D\le D_1\le\sqrt b`$, Lemma 11(c) gives
```math
|\varphi(x,y)|\ge\lambda^{-D_1|V|}\qquad(|x-x_0|=r_x,\ |y-y_0|\le r_y).\qquad(7.2)
```
Therefore the number n of zeros of φ(·,y) in $`\{|x-x_0|<r_x\}`$ (with multiplicity) does not depend on y, $`|y-y_0|\le r_y`$. Let $`\zeta_1(y),\dots,\zeta_n(y)`$ be these zeros. The power sums $`\sum_i(\zeta_i(y)-x_0)^k=\frac1{2\pi i}\oint_{|x-x_0|=r_x}(x-x_0)^k\frac{\partial_x\varphi}{\varphi}dx`$ are holomorphic in y, and so are all symmetric polynomials of the ζ<sub>i</sub>(y). Jensen's formula in the disc of radius ρ′/2 around a point x<sub>1</sub> with $`|x_1-x_0|=r_x`$ gives $`n\log\frac{\rho'/2}{2r_x}\le(2D|V|+D_1|V|)\log\lambda`$; as $`\frac{\rho'}{4r_x}\ge\lambda`$ and 2D ≤ D<sub>1</sub>,
```math
n\le2D_1|V|\le6b^{\varepsilon'}DD_1\le q^{1/4}\qquad(7.3)
```
for large q, because $`b^{\varepsilon'}\le(2q^6)^{1/40}`$. In particular
```math
R(y):=\prod_{i=1}^nQ(y,\zeta_i(y))\quad\text{is holomorphic in }|y-y_0|< r_y,\qquad|R(y)|\le c_d^{\,n},\ c_d=(d+1)^2 .
```

**Step 3 (R is small on ℰ<sub>1</sub>).** Let y ∈ ℰ<sub>1</sub> and let x be as in the definition of ℰ<sub>Λ′</sub>. By (7.1), and as D<sub>1</sub> ≥ 10D, $`|x-x_0|<r_x`$ and $`|y-y_0|<r_y`$. By Lemma 11(b) $`|\varphi(x,y)|\le\lambda^{-b^\beta/2}`$. Let B(·) be the Blaschke product of the disc $`|x-x_0|<r_x`$ with the zeros ζ<sub>i</sub>(y). φ(·,y)/B has no zeros in the disc and modulus $`\ge\lambda^{-D_1|V|}`$ on the circle, hence also in the disc. So
```math
\lambda^{-b^\beta/2}\ge|\varphi(x,y)|\ge\lambda^{-D_1|V|}\prod_{i=1}^n\frac{|x-\zeta_i(y)|}{2r_x}.
```
Consequently n ≥ 1 and there is i with $`|x-\zeta_i(y)|\le2r_x\lambda^{-(b^\beta/2-D_1|V|)/n}\le\lambda^{-b^\beta/(4n)}\le\lambda^{-q^4}`$, since $`b^\beta\ge q^{5.4}`$. Then $`|Q(y,\zeta_i(y))|\le\lambda^{-q^3}+C\lambda^{-q^4}`$ and, by (7.3),
```math
|R(y)|\le c_d^{\,n}(1+C)\lambda^{-q^3}\le\lambda^{-q^3/2}\qquad(y\inℰ_1).
```

**Step 4 (extension).** *Claim: $`|R(y)|\le\lambda^{-q^2/20}`$ for all y ∈ ℂ with $`|y-y_0|\le\frac{r_y}{4\lambda}`$.* Suppose $`|R(y_1)|>\lambda^{-q^2/20}`$ for such a y<sub>1</sub>. Apply Lemma 5 to R with w<sub>1</sub> = y<sub>1</sub>, ρ = r<sub>y</sub>/2, K = λ, $`a=\frac{q^2}{20}\log\lambda`$ (note $`c_d^{\,n}\le\lambda^{q^2/20}`$), $`t=\frac{q^3}2\log\lambda>2a`$. The set ℰ<sub>1</sub> is contained in $`\{|y-y_1|\le\frac{r_y}{2\lambda}\}`$ by (7.1). So it is covered by at most $`\frac{q^2}5`$ discs of radius $`\le\lambda^{-(\frac{q^3}2-\frac{q^2}{10})/(\frac{q^2}5)}=\lambda^{-\frac52q+\frac12}`$, and $`|ℰ_1|\le\frac{2q^2}5\lambda^{-\frac52q+\frac12}<b^{-2}\lambda^{-q}`$ for large q, a contradiction.

**Step 5 (descent to a smaller block).** Let $`J=\{y\inℝ:|y-y_0|\le\frac{r_y}{4\lambda}\}`$. For y ∈ J there is i with $`|Q(y,\zeta_i(y))|\le\lambda^{-q^2/(20n)}\le\lambda^{-q^{3/2}}`$. Since $`\varphi(\zeta_i(y),y)=0`$, $`E\in\mathrm{spec}\,H_{\Lambda'}(\zeta_i(y),y)`$ by Lemma 3(a). By Lemma 1 not all blocks of length b′ in Λ′ (recall $`|\Lambda'|\ge\sqrt b\ge b'`$) are (b′,2)-good at (ζ<sub>i</sub>(y),y). So J is the union of the at most b compact sets
```math
J_k=\{y\in J:\exists x\inℂ,\ |x-x_0|\le r_x,\ |Q(y,x)|\le\lambda^{-q^{3/2}},\ T^k(x,y)\text{ is }(b',\tfrac14)\text{-bad}\},\quad 0\le k< b,
```
and there is k with $`|J_k|\ge|J|/b`$.

**Step 6 (the new datum).** Let $`z_0'=(x_0',y_0')=T^kz_0\inℝ^2`$, $`ℰ'=J_k+k\omega_2`$, and $`Q'=Q\circ T^{-k}/\|Q\circ T^{-k}\|_{z_0'}`$, where Q∘T<sup>−k</sup> means: $`(Q\circ T^{-k})(y',x')=Q(y,x)`$ if $`(x',y')=T^k(x,y)`$. In the coordinates $`(Y,X)=(y-y_0,x-x_0)`$ and $`(Y',X')=(y'-y_0',x'-x_0')`$ the map T<sup>k</sup> is Y′ = Y, X′ = X+τkY. So $`1=\|Q\|_{z_0}\le C(1+|\tau|k)^d\|Q\circ T^{-k}\|_{z_0'}`$, and (D1) holds for Q′. We have $`|ℰ'|\ge\frac{r_y}{2\lambda b}\ge\lambda^{-6D_1}=\lambda^{-q'}`$, and for y′ ∈ ℰ′ by (7.1) $`|y'-y_0'|\le r_y\le\lambda^{-q'^{1/3}}`$; this is (D2). If $`y'=y+k\omega_2\inℰ'`$, take x from the definition of J<sub>k</sub> and x′ with $`(x',y')=T^k(x,y)`$. Then (x′,y′) is (b(q′),¼)-bad, $`|x'-x_0'|\le r_x+|\tau|br_y\le\lambda^{-5D}\le\lambda^{-q'^{1/3}}`$ by (3.1) and (7.1), and $`|Q'(y',x')|\le C(1+|\tau|b)^d\lambda^{-q^{3/2}}\le\lambda^{-q'^3}`$ for large q, because q′ is polylogarithmic in q. So (z<sub>0</sub>′,ℰ′,Q′) is a q′-datum. This contradicts P(q′) and proves Proposition C. □

## 8. The base lemma: proof of Proposition D [new]

In this section q stays in a bounded interval $`[q_D,q_{\max}]`$, so b = b(q) is bounded, and λ → ∞. "λ large" means here: larger than a constant that depends on v, T, 𝒦, ε **and** q<sub>max</sub>. All constants C, c are independent of q<sub>max</sub>. In particular $`(\tau_+b)^{100d}\le\lambda^{c_0}`$ for any constant c<sub>0</sub> > 0 fixed below.

Let $`\eta_1,r_1,C_1`$ be the constants of Lemma 13 for d = 4d<sub>1</sub><sup>2</sup>, and $`c_0=\frac1{20Mr_1}`$. So
```math
c_0\le\tfrac1{16M},\qquad5Mc_0\le\tfrac14,\qquad8Mc_0\le\tfrac1{2r_1}.\qquad(8.1)
```
Let $`q\in[q_D,q_{\max}]`$, b = b(q), and suppose that (z<sub>0</sub>,ℰ,Q), $`z_0=(x_0,y_0)`$, is a q-datum at the energy λe, e ∈ 𝒦. We derive a contradiction if q<sub>D</sub> is large (depending on v, T, 𝒦, ε) and λ is large.

**Step 1.** We apply Lemma 10 with z<sub>0</sub>, b, c<sub>0</sub> (if q<sub>D</sub> is large, then b ≥ b(q<sub>D</sub>) is as large as Lemma 10 requires, and $`b\le\lambda^{a_0}`$ for large λ). The points (x,y) in (D3) satisfy $`|x-x_0|+\tau_+b|y-y_0|\le(1+\tau_+b)\lambda^{-q^{1/3}}\le\lambda^{-2c_0}`$. As in Section 7, Step 1, but with Lemma 10(c) in place of Lemma 11(b), there are an interval Λ′ ⊂ [0,b−1], |Λ′| ≥ √b, with $`V=V_0\cap\Lambda'\ne\emptyset`$, and a compact set ℰ<sub>1</sub> ⊂ ℰ with $`|ℰ_1|\ge b^{-2}\lambda^{-q}`$ such that for every y ∈ ℰ<sub>1</sub> there is x with $`|x-x_0|\le\lambda^{-q^{1/3}}`$, $`|\varphi(x,y)|\le\lambda^{-b^\beta/2}`$ and $`|Q(y,x)|\le\lambda^{-q^3}`$; here φ = φ<sub>Λ′</sub> is as in Lemma 10(b), and $`|V|\le b^{\varepsilon'/2}`$.

**Step 2 (the circle).** Let $`y_k=y_0+k\omega_2`$ and let t<sub>k</sub> be the real number with $`T^k(x,y_0)=(x+t_k,y_k)`$. For k ∈ V the x near x<sub>0</sub> for which x+t<sub>k</sub> has distance $`<\lambda^{-4c_0}`$ from a zero of v(·,y<sub>k</sub>)−e lie in at most M discs of radius $`\lambda^{-4c_0}`$ (Lemma 8). There are at most Mb such discs, and the circles around x<sub>0</sub> meeting them have radii in a set of measure $`\le2Mb\lambda^{-4c_0}<\frac12\lambda^{-3c_0}`$; so there is $`r_x\in[\frac12\lambda^{-3c_0},\lambda^{-3c_0}]`$ such that the circle $`|x-x_0|=r_x`$ meets none of them (as r<sub>x</sub> < ½, the disc $`|x-x_0|\le r_x`$ is embedded in ℂ/ℤ). Put $`r_y=(\tau_+b)^{-1}\lambda^{-5Mc_0}`$. All (x,y) ∈ ℂ<sup>2</sup> with $`|x-x_0|\le r_x`$, $`|y-y_0|\le r_y`$ satisfy $`|x-x_0|+\tau_+b|y-y_0|<\lambda^{-2c_0}`$, so Lemma 10 applies, and both components of $`T^k(x,y)-T^k(x,y_0)`$ are $`\le\lambda^{-5Mc_0}`$ for k < b. For $`|x-x_0|=r_x`$, $`|y-y_0|\le r_y`$ and k ∈ V Lemma 8, applied at T<sup>k</sup>(x,y<sub>0</sub>), gives
```math
|v(T^k(x,y))-e|\ge C_R^{-1}\lambda^{-4Mc_0}-C_v\lambda^{-5Mc_0}\ge\lambda^{-5Mc_0}\ge\lambda^{-1/4}.
```
So for 0 ≤ θ ≤ 1 the matrix $`\mathrm{diag}(\lambda(v(T^k(x,y))-e))_{k\in V}+\theta K`$ has smallest singular value $`\ge\lambda^{3/4}-3\ge1`$. Hence |φ| ≥ 1 for $`|x-x_0|=r_x`$, $`|y-y_0|\le r_y`$; the number n of zeros of φ(·,y) in $`|x-x_0|<r_x`$ does not depend on y, and it is the same as for θ = 0, y = y<sub>0</sub>:
```math
n=\sum_{k\in V}\#\{|x-x_0|< r_x:v(x+t_k,y_k)=e\}\le M|V|\le Mb^{\varepsilon'/2}\le q^{1/4}\qquad(8.2)
```
(with multiplicity; $`b^{\varepsilon'/2}\le(2q^6)^{1/80}`$ and q<sub>D</sub> is large). Let $`\zeta_1(y),\dots,\zeta_n(y)`$ be the zeros of φ(·,y) in $`|x-x_0|<r_x`$. As in Section 7, $`R(y)=\prod_{i\le n}Q(y,\zeta_i(y))`$ is holomorphic in $`|y-y_0|<r_y`$, and $`|R|\le(d+1)^{2n}\le\lambda`$.

**Step 3 (R is small on ℰ<sub>1</sub>).** Let y ∈ ℰ<sub>1</sub> and x as in Step 1; $`|x-x_0|<r_x`$, $`|y-y_0|<r_y`$. As in Section 7, Step 3 (now |φ| ≥ 1 on the circle), $`\lambda^{-b^\beta/2}\ge\prod_i\frac{|x-\zeta_i(y)|}{2r_x}`$. So n ≥ 1 and $`|x-\zeta_i(y)|\le\lambda^{-b^\beta/(2n)}\le\lambda^{-q^4}`$ for some i, as $`b^\beta\ge q^{5.4}`$. Hence $`|R(y)|\le(d+1)^{2n}(1+C)\lambda^{-q^3}\le\lambda^{-q^3/2}`$ on ℰ<sub>1</sub>.

**Step 4 (extension).** *Claim: $`|R(y)|\le\lambda^{-q}`$ for y ∈ ℂ, $`|y-y_0|\le\frac14r_y\lambda^{-c_0}`$.* Suppose $`|R(y_1)|>\lambda^{-q}`$ for such a y<sub>1</sub>. Apply Lemma 5 to R with w<sub>1</sub> = y<sub>1</sub>, ρ = r<sub>y</sub>/2, $`K=\lambda^{c_0}\ge100`$, a = q log λ, $`t=\frac12q^3\log\lambda>2a`$. By (D2) ℰ<sub>1</sub> lies in $`\{|y-y_0|\le\lambda^{-q^{1/3}}\}\subset\{|y-y_1|\le\frac12r_y\lambda^{-c_0}\}`$, because $`5Mc_0+c_0<1\le q^{1/3}`$. So
```math
b^{-2}\lambda^{-q}\le|ℰ_1|\le\frac{8q}{c_0}\lambda^{-(\frac12q^3-2q)\frac{c_0}{4q}}=\frac{8q}{c_0}\lambda^{-(\frac{q^2}8-\frac12)c_0} .
```
If q<sub>D</sub> is large, then $`(\frac{q^2}8-\frac12)c_0\ge3q`$ for all q ≥ q<sub>D</sub>, and this is a contradiction for large λ.

**Step 5 (a level curve of v would be almost algebraic).** Let $`I_0=\{y\inℝ:|y-y_0|\le\frac14r_y\lambda^{-c_0}\}`$; $`|I_0|\ge\lambda^{-7Mc_0}`$. By the claim n ≥ 1 (for n = 0 we would have R ≡ 1), by (8.2) n ≤ q<sup>1/4</sup>, and for every y ∈ I<sub>0</sub> there is x (one of the ζ<sub>i</sub>(y)) with
```math
|x-x_0|\le r_x,\qquad\varphi(x,y)=0,\qquad|Q(y,x)|\le\lambda^{-q/n}\le\lambda^{-2}.
```
As φ(x,y) = 0, the matrix S is singular, so by Lemma 10(b) $`\lambda|v(T^k(x,y))-e|\le\|K\|\le3`$ for some k ∈ V. So I<sub>0</sub> is the union of the at most b compact sets
```math
I_{0,k}=\{y\in I_0:\exists x\inℂ,\ |x-x_0|\le r_x,\ |Q(y,x)|\le\lambda^{-2},\ |v(T^k(x,y))-e|\le3/\lambda\},\quad k\in V,
```
and there is k with $`|I_{0,k}|\ge|I_0|/b\ge\lambda^{-8Mc_0}`$. Fix it, and let $`z_0'=(x_0',y_0')=T^kz_0`$ and $`Q'=Q\circ T^{-k}/\|Q\circ T^{-k}\|_{z_0'}`$ as in Section 7, Step 6. For y ∈ I<sub>0,k</sub>, x as in the definition and $`(x',y')=T^k(x,y)`$ we have
```math
|y'-y_0'|\le r_y\le\eta_1,\quad|x'-x_0'|\le r_x+|\tau|br_y\le\eta_1,\quad|v(x',y')-e|\le\tfrac3\lambda,\quad|Q'(y',x')|\le C(1+|\tau|b)^d\lambda^{-2}\le\tfrac3\lambda .
```
Q′ has degree ≤ d and $`\|Q'\|_{z_0'}=1`$. By Lemma 13 with δ = 3/λ
```math
\lambda^{-8Mc_0}\le|I_{0,k}|\le C_1(3/\lambda)^{1/r_1}.
```
By (8.1) $`\lambda^{-8Mc_0}\ge\lambda^{-1/(2r_1)}`$. This is a contradiction for large λ. So there is no q-datum, and Proposition D is proved. □

## 9. The other scales: proof of Proposition E [changed: R1, 8.2]

Let N, λ be large, N ≥ λ<sup>a′</sup>, $`q=q(N)=2A_1\log N`$, $`D=D(N)=b(q)`$, and assume LDT(D) and P(q). Then
```math
\log\lambda\le\tfrac1{a'}\log N,\qquad N\le\lambda^{q},\qquad D^\sigma\ge q^{6\sigma}\ge q^{4.9}.\qquad(9.1)
```
Let e ∈ 𝒦. We apply Proposition K with
```math
𝔅=\{z\inℝ^2:z\text{ is }(D,1)\text{-bad}\},\qquad\delta=\lambda^{-\frac12D^\sigma},\qquad\delta_1=\lambda^{-2q^3}.
```
𝔅 is invariant under ℤ<sup>2</sup>. By (9.1) $`N^{C_3}\delta\le\lambda^{C_3q-\frac12q^{4.9}}\le\delta_1`$. We may assume 𝔅 ≠ ∅ and $`\omega_1,\omega_2\in[0,1)`$ (adding integers to ω<sub>1</sub>, ω<sub>2</sub> does not change v∘T<sup>k</sup>).

*Polynomial approximation.* Since v is analytic, $`|\hat v(n)|\le Ce^{-c|n|}`$, n ∈ ℤ<sup>2</sup>. Truncate the Fourier series of v at $`|n|\le C_2D\log\lambda`$ and replace the exponentials $`𝐞(n_1t+n_2t')`$ by Taylor polynomials of degree $`\lceil C_2'D^3\log\lambda\rceil`$ in $`n_1t+n_2t'`$. For suitable constants C<sub>2</sub>, C<sub>2</sub>′ this gives a real polynomial ṽ of degree ≤ CD<sup>3</sup> log λ with $`|\tilde v(t,t')-v(t,t')|\le\lambda^{-10D}`$ for real $`|t|,|t'|\le\tau_+D^2`$: the omitted terms of the series are $`\le C\lambda^{-cC_2D}`$, the arguments of the exponentials are $`\le\Theta:=C D^3\log\lambda`$, and the error of the Taylor polynomials was estimated in the proof of Lemma 9. For |s| ≤ 1, |X| ≤ 2, 0 ≤ k < D we have $`|X+\tau ks+\alpha_k|\le\tau_+D^2`$ and $`|s+k\omega_2|\le D+1`$.

The conditions that (X,s) is (D,½)-good for the potential ṽ are finitely many inequalities P<sub>i</sub>(s,X) > 0 with real polynomials P<sub>i</sub>: with $`M_{\Lambda'}=\lambda\,\mathrm{diag}(\tilde v(X+\tau ks+\alpha_k,\,s+k\omega_2))_{k\in\Lambda'}+\Delta-E`$ they are
```math
\tfrac14\lambda^{2D^\beta}(\det M_{\Lambda'})^2-\|\mathrm{adj}\,M_{\Lambda'}\|_2^2>0,\qquad\tfrac14\lambda^{-2\gamma_D|m-n|}(\det M_{[0,D-1]})^2-(\mathrm{adj}\,M_{[0,D-1]})_{mn}^2>0,
```
for Λ′ ⊂ [0,D−1], |Λ′| ≥ √D, resp. $`|m-n|\ge D/10`$. (If det M<sub>Λ′</sub> = 0, the first inequality fails.) There are at most 2D<sup>2</sup> of them, of degree ≤ CD<sup>4</sup> log λ. Let $`P=\prod_iP_i`$. By (9.1) $`\deg P\le CD^6\log\lambda\le𝒟=\lceil(\log N)^{40}\rceil`$. By Lemma 7, for |s| ≤ 1, |X| ≤ 2:
```math
\begin{aligned}&(X,s)\ (D,1)\text{-bad}\ \Rightarrow\ P_i(s,X)\le0\text{ for some }i;\\&P_i(s,X)\le0\text{ for some }i\ \Rightarrow\ (X,s)\ (D,\tfrac14)\text{-bad}.\end{aligned}\qquad(9.2)
```
By LDT(D), covering [−2,2] by at most 4ρ<sub>D</sub><sup>−1</sup> discs of radius ρ<sub>D</sub> with real centres, for every real s
```math
|\{X\in[-2,2]:(X,s)\text{ is }(D,\tfrac14)\text{-bad}\}|\le4\lambda^{5D(D)+2}\cdot2\lambda^{-D^\sigma}<\delta,\qquad(9.3)
```
where D(D) is the function D(·) of 3.1 at the integer D; it is polylogarithmic in D, so $`5D(D)+2+\log_\lambda8<\frac12D^\sigma`$.

*(K1).* Let $`(X,s)\in𝔅\cap[0,1)^2`$. By (9.2) P<sub>i</sub>(s,X) ≤ 0 for some i. By (9.3) and (9.2) there is X′ ∈ [X,X+δ] with $`P_{i'}(s,X')>0`$ for all i′. So P<sub>i</sub>(s,·), and hence P(s,·), has a zero in [X,X+δ], and P ≢ 0.

*(K2)* [this is the argument of R1, Lemma 16]*.* Let I″, ξ be as in (K2) and suppose that B has degree ≤ d, maximal coefficient 1, and $`|B(s,\xi(s))|\le2\delta_1`$ on I″. For every s ∈ I″ we have P(s,ξ(s)) = 0, so by (9.2) (ξ(s),s) is (D,¼)-bad. Let $`\ell_1=N^{-2A-2}\lambda^{-q^{1/3}}`$; for N large ℓ<sub>1</sub> ≤ t<sub>0</sub>. Take y<sub>0</sub> with $`ℰ:=[y_0,y_0+\ell_1]\subset I''`$, $`x_0=\xi(y_0)`$, $`z_0=(x_0,y_0)`$ and $`Q(y,x)=B(y,x)/\|B\|_{z_0}`$. We claim that (z<sub>0</sub>,ℰ,Q) is a q-datum. (D1) is clear; moreover $`\|B\|_{z_0}\ge c`$, because |z<sub>0</sub>| ≤ 3. (D2): $`\ell_1\le\lambda^{-q^{1/3}}`$, and $`\ell_1\ge\lambda^{-(2A+2)\log N-q^{1/3}}\ge\lambda^{-q}`$, because $`(2A+2)\log N\le\frac q2`$ (A<sub>1</sub> = 2A+4, λ ≥ e) and $`q^{1/3}\le\frac q2`$. (D3): let y ∈ ℰ and x = ξ(y). Then (x,y) is (b(q),¼)-bad; $`|x-x_0|\le\ell_1C_4/t_0\le\lambda^{-q^{1/3}}`$; and $`|Q(y,x)|\le C\delta_1\le\lambda^{-q^3}`$. This contradicts P(q).

So Proposition K applies: $`\#\{0\le j\le N:T^jz\in𝔅\}\le N^{\varepsilon'/2}`$ for all z ∈ ℝ<sup>2</sup>. This is C(N). □

## 10. End of the proof of Theorems 1 and 2

### 10.1 The induction

**Proposition F** [unchanged: R1, 9.1]**.** *There are N<sub>0</sub>, λ<sub>0</sub> depending on v, T, 𝒦, ε only such that C(N) and LDT(N) hold for all N ≥ N<sub>0</sub> and λ ≥ λ<sub>0</sub>.*

*Proof.* Let N<sub>0</sub> be larger than the thresholds for N in Propositions A, B, E. Choose q<sub>\*</sub> ≥ q<sub>D</sub> so large that Proposition C holds for all q ≥ q<sub>\*</sub> and that
```math
D_1(b(q_*))\ge N_0,\qquad\Phi(q_*)\ge q_D .
```
Take $`\lambda_0\ge\lambda_D(q_*)`$ so large that Propositions A, B, C, E apply for λ ≥ λ<sub>0</sub>, and that for N > λ<sub>0</sub><sup>a′</sup> we have q(N) ≥ q<sub>\*</sub>, D(N) < N and D<sub>1</sub>(N) < N. For q ≥ q<sub>\*</sub> we have $`D_1(b(q))\le\Phi(q)<q\le b(q)`$. So for N > λ<sub>0</sub><sup>a′</sup> we have $`N>D(N)=b(q(N))\ge b(q_*)\ge D_1(b(q_*))\ge N_0`$; in particular $`\lambda_0^{a'}\ge N_0`$. Let λ ≥ λ<sub>0</sub>. We prove C(N) and LDT(N) by induction on N ≥ N<sub>0</sub>. For N ≤ λ<sup>a′</sup> this is Proposition A. Let N > λ<sup>a′</sup> and suppose C(N′), LDT(N′) for all N<sub>0</sub> ≤ N′ < N.

*P(q(N)) holds.* Put $`q_0=q(N)\ge q_*`$ and $`q_{i+1}=\Phi(q_i)`$ as long as q<sub>i</sub> ≥ q<sub>\*</sub>. As Φ(q) < q and Φ has integer values, there is a first index i<sub>\*</sub> ≥ 1 with $`q_{i_*}<q_*`$, and $`q_{i_*}=\Phi(q_{i_*-1})\ge\Phi(q_*)\ge q_D`$. So P(q<sub>i<sub>\*</sub></sub>) holds by Proposition D with q<sub>max</sub> = q<sub>\*</sub>. For i < i<sub>\*</sub> we have $`N_0\le D_1(b(q_*))\le D_1(b(q_i))\le b(q_i)\le b(q_0)=D(N)<N`$. So C(b(q<sub>i</sub>)) and LDT($`D_1(b(q_i))`$) hold by the induction hypothesis, and Proposition C gives successively P($`q_{i_*-1}`$), …, P(q<sub>0</sub>).

Since $`N_0\le D(N)<N`$, LDT(D(N)) holds, and Proposition E gives C(N). Since $`N_0\le D_1(N)<N`$, LDT(D<sub>1</sub>(N)) holds, and Proposition B gives LDT(N). □

*Proof of Theorem 2.* By Proposition F, C(N) and LDT(N) hold for N ≥ N<sub>0</sub>, λ ≥ λ<sub>0</sub>. The parameters β, σ, γ<sub>N</sub> were defined for ε ≤ ½; for ε > ½ the word "good" is meant with the parameters of ε = ½, and the theorem for ε follows from the theorem for ½. So let ε ≤ ½. The counting statement is C(N). For real y cover [0,1] by at most ρ<sub>N</sub><sup>−1</sup> intervals of length 2ρ<sub>N</sub>; by LDT(N) (the trace of a disc on ℝ has length at most twice the radius)
```math
\mathrm{mes}\{x\in𝕋:(x,y)\text{ is }(N,\tfrac14)\text{-bad}\}\le2\rho_N^{-1}\lambda^{-N^\sigma}=2\lambda^{5D(N)+2-N^\sigma}\le\lambda^{-N^\sigma/2}\le\lambda^{-N^{1-\varepsilon}}\qquad(10.1)
```
for N ≥ N<sub>0</sub> (increase N<sub>0</sub> if necessary), since $`\sigma=1-7\varepsilon'>1-\varepsilon`$. Norm and decay bounds of good blocks are in (G1), (G2), β = 1−4ε′. (If $`𝒦\not\subset[-e_0,e_0]`$, note that for |e| > e<sub>0</sub> all |v−e| ≥ 1, and for large λ all blocks are good by the Neumann series, as in the proof of Proposition A.) □

### 10.2 The integrated density of states [changed: τ = 0, energies in λ𝒦; R1, 9.2]

*Equidistribution.* For every z ∈ 𝕋<sup>2</sup>, $`\frac1L\sum_{j<L}f(T^jz)\to\int_{𝕋^2}f`$ for all f ∈ C(𝕋<sup>2</sup>). It suffices to take $`f(x,y)=𝐞(ax+by)`$, $`(a,b)\inℤ^2\setminus\{0\}`$. If τ = 0 or a = 0, then $`f(T^jz)=f(z)𝐞(j(a\omega_1+b\omega_2))`$, and $`a\omega_1+b\omega_2\notinℤ`$ by (T2), resp. since ω<sub>2</sub> is irrational: a geometric sum. If τ ≠ 0 and a ≠ 0, then by (0.2) $`|\sum_{j<L}f(T^jz)|^2\le\sum_{|h|<L}\big|\sum_j𝐞(a\tau hj\omega_2)\big|\le\sum_{|h|<L}\min(L,\frac1{2\|a\tau h\omega_2\|})=o(L^2)`$ (for every θ > 0, $`\|a\tau h\omega_2\|<\theta`$ for at most (4θ+o(1))L of these h). Hence $`\limsup\frac1L\#\{0\le j<L:T^jz\inℱ\}\le\mathrm{mes}\,ℱ`$ for closed ℱ ⊂ 𝕋<sup>2</sup>.

*Existence of the IDS.* Let 𝗇<sub>L,z</sub> be the normalized counting measure of the eigenvalues of $`H_{[0,L-1]}(z)`$. For a polynomial f, $`\int f\,d𝗇_{L,z}=\frac1L\sum_{j<L}\langle\delta_0,f(H(T^jz))\delta_0\rangle+O(\frac1L)`$, and $`z\mapsto\langle\delta_0,f(H(z))\delta_0\rangle`$ is continuous on 𝕋<sup>2</sup>. So 𝗇<sub>L,z</sub> converges weakly to a probability measure 𝗇 independent of z.

**Lemma 17** [changed: energies in λ𝒦; R1, Lemma 17]**.** *Let λ ≥ λ<sub>0</sub>, N ≥ N<sub>0</sub>, E ∈ λ𝒦 and $`J_N=(E-\lambda^{-4N},E+\lambda^{-4N})`$. Then $`𝗇(J_N)\le2\lambda^{-N^\sigma/2}`$.*

*Proof.* Fix z ∈ ℝ<sup>2</sup> and L > N, and let ψ run through an orthonormal basis of eigenvectors of $`H_{[0,L-1]}(z)`$, with eigenvalues E<sub>ψ</sub>. Let ℳ be the set of those m ∈ [0,L−1] for which $`Q_m=[m-\lfloor N/2\rfloor,m-\lfloor N/2\rfloor+N-1]`$ is not contained in [0,L−1] or is (N,¼)-bad at z (at the energy E). Let E<sub>ψ</sub> ∈ J<sub>N</sub> and $`m\in[0,L-1]\setminusℳ`$. As $`|E_\psi-E|\le\lambda^{-4N}`$ and $`\|(H_{Q_m}(z)-E)^{-1}\|\le\lambda^{N^\beta}`$, Lemma 4 shows that E<sub>ψ</sub> is not an eigenvalue of $`H_{Q_m}(z)`$ and that $`\|(H_{Q_m}(z)-E_\psi)^{-1}-(H_{Q_m}(z)-E)^{-1}\|_2\le2\lambda^{2N^\beta-4N}\le\lambda^{-N}`$. So for the boundary pairs (q,q′) of Q<sub>m</sub>, for which $`|m-q|\ge\frac N2-1\ge\frac N4`$, we have $`|(H_{Q_m}(z)-E_\psi)^{-1}(m,q)|\le2\lambda^{-N/16}`$, and (1.1) with f = 0 gives $`|\psi(m)|^2\le8\lambda^{-N/8}\sum_{(q,q')}|\psi(q')|^2`$. Every site is q′ for at most two m. So $`\sum_{m\notinℳ}|\psi(m)|^2\le16\lambda^{-N/8}\le\frac12`$, i.e. $`\sum_{m\inℳ}|\psi(m)|^2\ge\frac12`$. Summing over all ψ with E<sub>ψ</sub> ∈ J<sub>N</sub> and using $`\sum_\psi|\psi(m)|^2=1`$ we get
```math
\tfrac12\#\{\psi:E_\psi\in J_N\}\le|ℳ|\le2N+\#\{0\le j< L:T^jz\text{ is }(N,\tfrac14)\text{-bad}\}.
```
Divide by L and let L → ∞. The set of bad points is closed (see Section 3.2) and has measure $`\le\lambda^{-N^\sigma/2}`$ in 𝕋<sup>2</sup> by (10.1) and Fubini. So by equidistribution $`𝗇(J_N)\le\liminf_L𝗇_{L,z}(J_N)\le2\lambda^{-N^\sigma/2}`$. □

*Proof of Theorem 1.* The case ε > ½ follows from ε = ½. All spectra lie in $`[-\lambda\|v\|_\infty-2,\lambda\|v\|_\infty+2]\subset[-\lambda e_0,\lambda e_0]`$ if λ ≥ 2; so k is constant on each of the two components of $`ℝ\setminus[-\lambda e_0,\lambda e_0]`$. We may assume λ<sub>0</sub> ≥ 3.

Let E ∈ λ𝒦, E′ ∈ ℝ, $`0<h=|E-E'|\le\frac12`$. If |E| > λe<sub>0</sub> and E′ lies in the same component of $`ℝ\setminus[-\lambda e_0,\lambda e_0]`$, then k(E) = k(E′); it cannot lie in the other component, because $`h\le\frac12<2\lambda e_0`$. If |E| > λe<sub>0</sub> and |E′| ≤ λe<sub>0</sub>, then the interval between E and E′ contains no point of the spectra, because $`\lambda e_0-\frac12>\lambda\|v\|_\infty+2`$ for λ ≥ 3; again k(E) = k(E′). So let |E| ≤ λe<sub>0</sub>; we may replace 𝒦 by $`𝒦\cap[-e_0,e_0]`$. If $`2h\le\lambda^{-4N_0}`$, let N ≥ N<sub>0</sub> be maximal with $`2h\le\lambda^{-4N}`$. Then $`N+1>\frac{\log(1/(2h))}{4\log\lambda}`$, the interval between E and E′ (including both end points) lies in J<sub>N</sub>, and by Lemma 17 $`|k(E')-k(E)|\le𝗇(J_N)\le2\lambda^{-N^\sigma/2}\le2\exp(-c_\lambda(\log\frac1h)^\sigma)\le C\exp(-(\log\frac1h)^{1-\varepsilon})`$, since σ > 1−ε. For $`2h>\lambda^{-4N_0}`$ the inequality holds with a suitable C.

If v satisfies (H), take $`𝒦=[-e_0,e_0]`$. The inequality is symmetric in E, E′, so it is proved if one of the two energies belongs to λ𝒦. If neither does, they lie in the same component of $`ℝ\setminus[-\lambda e_0,\lambda e_0]`$, because $`|E-E'|\le\frac12<2\lambda e_0`$, and k(E) = k(E′). □

*Proof of the Corollary.* A Diophantine vector satisfies (T1) and (T2) (take n = (0,n<sub>2</sub>) for (T1)). (1) By Proposition 1(i) v satisfies (H). (2) By Proposition 1(iii),(i) v is non-algebraic at all levels except finitely many, e<sub>1</sub>, …, e<sub>J</sub>. Apply Theorem 1 with $`𝒦=\{e\in[-e_0,e_0]:\min_i|e-e_i|\ge\varrho\}`$. For |e| > e<sub>0</sub> there is nothing to prove, as above. □

## 11. Scope, sources, novelty, numerical tests

### 11.1 What this does and does not settle

*Settled.* For the skew-shift with every Diophantine ω and for the rotation of 𝕋<sup>2</sup> by every Diophantine vector (any exponents), and for every real analytic v on 𝕋<sup>2</sup> that satisfies (H): the IDS has the modulus of continuity $`C\exp(-(\log\frac1h)^{1-\varepsilon})`$ for $`\lambda\ge\lambda_0(v,T,\varepsilon)`$. For trigonometric polynomials (H) means: v is not constant on any segment. For a trigonometric polynomial which is constant on some segments, but is not of the form u(ax + b y), the same is proved at all energies λe with e at a distance ≥ ϱ from a finite set, for $`\lambda\ge\lambda_0(v,T,\varepsilon,\varrho)`$ and every ϱ > 0.

*Not settled.*

1. *Energies near an exceptional level of a function v that is constant on a segment*, e.g. |e| < ϱ for $`\cos2\pi x+\cos2\pi y`$. (For trigonometric polynomials, under an explicit condition that holds for this example, this is now done in the supplement `RESULT-2S.md`.) For this example only Lemma 9 and Proposition D would have to be changed; Proposition D needs second order perturbation theory, as in [R1, Section 7]. If v is constant on a *horizontal* line, then Lemma 8, and with it the proof of LDT(N) in Proposition A, fails too. For the rotation this can be avoided by a change of coordinates as in Remark 1 below, for the skew-shift it cannot. (For the rotation, the large deviation estimate in the original coordinates is proved in `RESULT-2S.md`, Lemma S3.)
2. *Real analytic v which are equal to a constant on a branch, at a real point, of an irreducible complex algebraic curve that is not a real line.* For a given ε only curves of degree ≤ d(ε) matter. For general real analytic v the condition "not constant on any segment" does not imply (H). Example: for 0 ≤ r < ½ let

   $`\displaystyle v_r(x,y)=\prod_{(m,n)\inℤ^2}\Big(1-\exp\big(r^2-(x-m)^2-(y-n)^2\big)\Big).`$

   The product converges locally uniformly on ℂ<sup>2</sup>; so v<sub>r</sub> is entire and ℤ<sup>2</sup>-periodic, and its zero set in ℝ<sup>2</sup> is the union of the circles of radius r around the points of ℤ<sup>2</sup> (the set ℤ<sup>2</sup> itself if r = 0). It is algebraic at the level 0, with $`Q=x^2+y^2-r^2`$; for r = 0 the point 0 is a nondegenerate minimum, and v<sub>0</sub> = 0 on the complex lines y = ±ix. But v<sub>r</sub> is not constant on any segment: for p, u ∈ ℝ<sup>2</sup>, u ≠ 0, the quadratic equation $`(p+tu)\cdot(p+tu)=r^2`$ has a solution t ∈ ℂ, so the entire function $`t\mapsto v_r(p+tu)`$ has a zero; if it were constant, it would be 0, and the zero set of v<sub>r</sub> would contain a real line.
3. *Potentials $`v=u(ax+by)`$.* For the skew-shift $`T(x,y)=(x+y,y+\omega)`$ and a ≠ 0, $`v(T^k(x,y))=u\big(X+kY+\frac{k(k-1)}2a\omega\big)`$ with X = ax + b y, Y = ay+bω. This is the model of [R1] with the frequency aω, and [R1] with its supplement `RESULT-1F.md` applies for every Diophantine ω. For a = 0, and for the rotation, we have an operator with one frequency.
4. *Hölder continuity, and λ<sub>0</sub> independent of ε*: as in [R1], 11.1.
5. *Three or more frequencies, and ℤ<sup>2</sup>.* The set of bad points is then not a curve, or the orbit has two parameters; Proposition K does not apply as it stands.
6. The constants are not effective: Lemmas 8 and 13 use compactness.

*Remark 1 (one Diophantine combination is enough for the rotation).* Let τ = 0 and 1, ω<sub>1</sub>, ω<sub>2</sub> be linearly independent over ℚ. If some primitive (a,b) ∈ ℤ<sup>2</sup> satisfies $`\|n(a\omega_1+b\omega_2)\|\ge c|n|^{-A}`$ for all n ≠ 0, then all results hold, with λ<sub>0</sub> depending also on (a,b). Choose (a′,b′) ∈ ℤ<sup>2</sup> with a′b−ab′ = 1 and use the coordinates x′ = a′x+b′y, y′ = ax + b y on 𝕋<sup>2</sup>. In these coordinates T is the rotation by $`(a'\omega_1+b'\omega_2,\,a\omega_1+b\omega_2)`$, which satisfies (T1) and (T2); the operators H(z) are the same, and the property "non-algebraic at the level e" does not depend on linear coordinates. This gives Theorem 1, the Corollary, Lemma 9 and C(N), which do not depend on the coordinates, and the large deviation estimate in x′ for fixed y′. It also holds in x for fixed y: the proof of LDT(N) in Proposition A uses (T1) only through Lemma 9, and the proof of Proposition B uses only C(N) and LDT(D<sub>1</sub>(N)); so LDT(N) in the coordinates (x,y) follows by induction on N.

### 11.2 What is new and what is due to others

Papers are quoted by the numbers of 11.3. Papers without a number I have not read; I know them through the sources named here.

*Due to others.*

* The models, and the first large deviation estimates and moduli of continuity for them: Bourgain, Goldstein and Schlag (Comm. Math. Phys. 220 (2001); known through [1]) for the skew-shift; for several frequencies the first large deviation estimate is due to Bourgain and Goldstein (Ann. of Math. 152 (2000), 835–879; known through [6], Sections 8 and 9), and the modulus of continuity to Goldstein and Schlag [6].
* The scheme "few bad blocks on every orbit ⇒ large deviation estimate (Schur complement and an estimate of Cartan type) ⇒ modulus of continuity": Bourgain, Goldstein and Schlag; Liu [1] in general and with explicit exponents (a bound N<sup>1−δ</sup> for the number of bad blocks gives there the exponent $`\delta^2/b_i-\varepsilon`$, where b<sub>i</sub> is the dimension of the phase variable in which Cartan's estimate is used). The last step is due to Bourgain (Lett. Math. Phys. 51 (2000)) and Schlag (Comm. Math. Phys. 223 (2001)); see [1].
* The determinant method: Bombieri and Pila; the version with two parameters (first a few surfaces, then curves) goes back to Pila (Quart. J. Math. 55 (2004), 207–223; Ann. Inst. Fourier 55 (2005), 1501–1516) and Pila and Wilkie (Duke Math. J. 133 (2006)); see also Marmon (J. Math. Sci. 171 (2010)). I know the method from [5]. Bourgain, Goldstein and Schlag (Acta Math. 188 (2002), Lemma 3.3; an auditor read this part of the paper) used small triangles near an algebraic curve to bound the number of resonant sites of an operator on ℤ<sup>2</sup>.
* From [R1]: the structure of the whole proof, the integer points and the exact vanishing of a resultant at the orbit points, and the extension lemma.
* Suggestions of another AI agent of this project: to treat the two maps in one text; the hypothesis that v is not constant on any arc of an algebraic curve, and that for trigonometric polynomials it means "not constant on any segment" (which it deduced from Ax's theorem on the exponential function; the proof in 2.2 is elementary); to bound the number of resonant sites at the first scales by N<sup>ε</sup> with the determinant method.

*New, to my knowledge.* (i) Theorems 1, 2 and the Corollary. (ii) Proposition K, the counting argument of [R1] as a statement about an arbitrary set of bad points. (iii) The hypothesis at single levels, with complex branches, and Lemma 13, which turns it into a uniform quantitative statement. (iv) Lemma 9, the bound N<sup>ε′/2</sup> for the number of visits of every orbit to a polynomially thin neighbourhood of a level curve. (v) The proof of the base lemma (Proposition D), which needs only first order perturbation theory and no exceptional set of frequencies.

### 11.3 Sources read, and the previous state of the art

"Exponent s" means the modulus of continuity $`\exp(-c(\log\frac1h)^{s})`$. Letters as in this text; a normalization of the energy by λ is not mentioned.

*Skew-shift, v on 𝕋<sup>2</sup> (case (a)).*

[1] W. Liu, *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*, Anal. PDE 15 (2022), no. 8, 2061–2108 (published version read; arXiv:2007.00578v1 has other numbers, given in brackets). For v analytic and not constant on 𝕋<sup>2</sup> (no other condition on v): exponent 1/18−ε for almost every ω and $`\lambda\ge\lambda_0(\varepsilon,\omega,v)`$, Corollary 3.23 [3.17]; the text before it attributes the exponent 1/24 to Bourgain, Goldstein and Schlag. For $`\|n\omega\|\ge c|n|^{-\kappa}`$ Theorem 3.21 [3.15] gives $`\frac1{32\kappa^2}-\varepsilon`$. The condition "not constant on any segment" occurs in [1] only for the operators on ℤ<sup>2</sup> (Theorem 3.28 and Corollary 3.29 [3.21, 3.22]). For v on 𝕋: Theorem 3.25 [3.19], exponent ¼−ε; Remark 3.26 says that ⅓ is possible.
[2] C. Wang, Y. Peng, D. Piao, arXiv:2606.23316v2 (4 October 2026), Theorem 1.1: v analytic and not constant on 𝕋<sup>2d</sup>, every Diophantine ω, λ<sub>0</sub> uniform in the Diophantine class; the Lyapunov exponent has the modulus with some s ∈ (0,1) that is explicit in the proof but very small. (Version 1 of 22 June 2026 has some $`s\in(0,\frac1{24d})`$ for a set of ω of positive measure.)
[3] L. Fang, D. Piao, arXiv:1802.09678v1, Theorem 1.3: every s < 1/24 for the Lyapunov exponent, $`\|n\omega\|\ge c/(n(\log n)^2)`$.

*Two or more frequencies (case (b)).*

[6] M. Goldstein, W. Schlag, Ann. of Math. 154 (2001), 155–203; I read the preprint ESI 845 (23 February 2000). Proposition 10.2: if $`\|k\cdot\omega\|\ge C(\epsilon_1)|k|^{-2-\epsilon_1}`$ for all k ∈ ℤ<sup>2</sup>∖{0}, ϵ<sub>1</sub> small, and the Lyapunov exponent is > γ > 0 on an interval I, then the Lyapunov exponent and the IDS have on I the modulus with every exponent s < ⅓; for d ≥ 3 frequencies with some s > 0. The potential is any real analytic function on 𝕋<sup>d</sup>. By Bourgain (J. Anal. Math. 96 (2005); announcement in C. R. Acad. Sci. Paris 335 (2002), 529–531, read, Théorème 4) the Lyapunov exponent is > ½ log λ for all ω and E, if v is not constant and λ > λ<sub>0</sub>(v).
[1], Theorem 3.5 and Corollary 3.9 [3.2, 3.5]: exponent $`\frac1{8\kappa^2}-\varepsilon`$ for two frequencies with $`\|k\cdot\omega\|\ge c|k|^{-\kappa}`$; ⅛−ε for almost every ω (Theorem 3.6 and Corollary 3.10 [3.3, 3.6]).
[7] M. Powell, arXiv:2310.10472v1, Theorem 1.1 and Corollary 1.1: every Diophantine vector, positive Lyapunov exponent, some s = γ(d,σ) ≤ 1 that is not specified.
[8] S. Klein, arXiv:1204.3086v3, Theorem 1.1: both cases (a) and (b) on 𝕋<sup>2</sup>, Gevrey potentials that satisfy a transversality condition (nonconstant analytic functions do); some s > 0 for the Lyapunov exponent.
[9] S. Hadj Amor, C. R. Math. Acad. Sci. Paris 343 (2006), 423–426, Théorème 1.2: *small* analytic potentials, several frequencies: the IDS is ½-Hölder continuous. This is the opposite regime.
[10] Y. Shi, Hexagon 2612.05306v3 (24 December 2026): localization for several frequencies and every fixed Diophantine ω where the Lyapunov exponent is positive, and absolute continuity of the IDS there; its Lemma 2.5 gives, on compact energy intervals in this region, the modulus with some exponent ξ > 0 that is not specified. The paper says that the author's own verification of the proof is still in progress. Not used here.
[11] V. A. Chulaevsky, Ya. G. Sinai, *Anderson localization for the 1-D discrete Schrödinger operator with two-frequency potential*, Comm. Math. Phys. 125 (1989), 91–112, doi:10.1007/BF01217771 (added after the audits; read only in a machine-made text version, in which some formulas are damaged). Case (b) for $`v\in C^2(𝕋^2)`$ with three non-degeneracy conditions (I)–(III). *Theorem:* for every δ > 0 there are a set of frequency vectors of measure less than δ and a number λ(δ) such that for all other frequency vectors and all λ > λ(δ) there is Anderson localization for almost every phase, and the density of states does not vanish between the two ends of the spectrum. Outside of the theorem, in the section "Absence of Spectral Gaps", the paper says that the density of states "exists and is uniformly bounded". Then the IDS would be Lipschitz continuous, which is more than Theorem 1 gives. I do not count this as a proved result. The argument there starts from a bounded density of the values of v; but a function v with condition (I) has at least two saddle points, and at the distance h from a saddle value the density of its values is at least $`c\log\frac1h`$. So for the operator divided by λ no such bound can be uniform as λ → ∞; for a fixed large λ this decides nothing. M. Goldstein, W. Schlag and M. Voda (arXiv:1708.09711v1, Introduction) treat the absence of gaps, a part of the theorem above, as a conjecture of Chulaevsky and Sinai and prove it for large analytic potentials. The example $`v=\cos2\pi x+a\cos2\pi y`$, |a| ≠ 0, 1, belongs to the class of [11], if exceptional ω are allowed in condition (III); for it the claim of 1989, if it is right, is stronger than the theorems above for most frequency vectors.

*Methods.* [5] T. F. Bloom, J. D. Lichtman, *The Bombieri–Pila determinant method*, arXiv:2312.12890v3; Essential Number Theory 4 (2025), 327–348.

*Potentials of one angle on ℤ<sup>d</sup> or on ℤ.* Here exponents 1−ε ([1], Theorem 3.16 [3.12]) and Hölder continuity (L. Ge, J. You, X. Zhao, arXiv:2009.08004v1; H. Cao, Y. Shi, Z. Zhang, arXiv:2603.07180v2; X. Li, Z. Wang, J. You, Q. Zhou, arXiv:2606.29154v1) are known. These results do not concern (a), nor (b) at large coupling (arXiv:2009.08004v1 also covers d frequencies with a small potential, like [9]).

*Also related* (added after the audits; none has a better exponent). W. Liu, M. Powell, X. Wang, arXiv:2411.00176v1: every orbit of length N of the skew-shift on 𝕋<sup>b</sup> visits a semialgebraic set of small measure at most $`CN^{1-1/(\tau b\psi(b))+\varepsilon}`$ times, where τ is the Diophantine exponent there; for b = 2 this is $`CN^{1-1/(4\tau)+\varepsilon}`$. This is the natural comparison for C(N) and Lemma 9. M. Goldstein, W. Schlag, M. Voda, arXiv:1610.00380v1, Proposition 2.9 and Remark 2.10; P. Duarte, S. Klein, arXiv:1603.06851v3, Theorem 1.2 (torus translations, exponent not specified); K. Tao, arXiv:1712.07900v2 (skew-shift, v a function of one angle, exponent not specified).

*Comparison.* I found no proof of an exponent larger than 1/18 in case (a), and none of an exponent larger than ⅓ in case (b) at large coupling (searches in arXiv, zbMATH Open, OpenAlex, Hexagon and Crossref on 30 December 2026); for the claim in [11] see above. The theorems above improve the exponent to 1−ε and hold for every Diophantine frequency. On the other hand they need more about v than the results quoted here: (H) instead of "not constant"; the threshold λ<sub>0</sub> depends on ε and on T, while in [6] and in [1] for case (b) positivity of the Lyapunov exponent is enough.

### 11.4 Numerical tests (not part of the proof)

* `checks/part-2/visits2.py`: for $`v=\cos2\pi x+a\cos2\pi y`$ with $`a\in\{\frac12,1,2\}`$, two skew-shifts and two rotations, and $`N\in\{100,400,1600\}`$, start points and levels were chosen such that three visits $`v(T^{j_i}z)=e`$ are forced (there are three parameters x, y, e). In about 25000 solved cases the total number of 0 ≤ j ≤ N with $`|v(T^jz)-e|\le N^{-2}`$ was at most 5; for the threshold $`\max(N^{-3},10^{-9})`$ it was always 3. This does not test the inequality of Lemma 9, which concerns N ≥ N<sub>1</sub> with a very large N<sub>1</sub> (for N ≤ 1600 we have $`N^{\varepsilon'/2}<1.1`$). It suggests that the number of visits is bounded, so that N<sup>ε′/2</sup> is far from the truth for large N.
* Before the two audits three other AI agents checked all proofs of this text. Their tests (exact arithmetic for the integer points, the degrees, the exponents and the determinants of Section 4, also on orbit pieces that lie on an algebraic curve; high precision tests of Lemmas 9, 13 and of Section 8 near critical points; an independent repetition of the count of visits) found no failure. They are tests with small parameters; the scales N ≥ N<sub>0</sub> of the proof are far beyond any computation.
