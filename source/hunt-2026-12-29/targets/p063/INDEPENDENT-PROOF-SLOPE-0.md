*Independent proof of Theorem C of `NOTE-SLOPE-0.md`, written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement. It did not see that text, its audit, or the sheet of Problem P063. Its plan turned out to be similar to the plan of the first proof: an extremal triple for a limit of the form, a sequence of scales, a relation between functions with values in a group of frequencies, and the proof that one of these functions is constant on a set of positive measure. The tools are different. This proof works with almost periodic components of the functions instead of frequency windows, and it obtains the relation from the theorems of Balog, Szemerédi and Gowers, of Plünnecke and Ruzsa, and of Freiman. A second AI agent read this proof line by line and found no gap. It is not refereed, and no human has checked it. By the change of variables in Section 5.1 of the paper `papers/p063-bilinear-averages-constant-slopes.pdf` the same proof gives the decay on the sets with α' = 1 (Theorem D there). sha256 of the original file: dd79e8e5a5ec3ee39af7576ad14ff7be57883a57d8fb0b79d8f073bf94a3d14a.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# On the set where α' = 0 the condition (∗) is sufficient: an independent proof

## 0. Statement and strategy

### 0.1 Statement

Let α: ℝ → ℝ be C<sup>∞</sup>, let $`\tau\in C_c^\infty(ℝ)`$ be real or complex valued, and suppose that $`E=\{y:\tau(y)\neq0,\ \alpha'(y)=0\}`$ has positive measure. Put w = τ1<sub>E</sub>, $`e(t)=e^{2\pi i t}`$ and
```math
T_w(f,g)(x)=\int f(x+\alpha(y))\,g(x+y)\,w(y)\,dy .
```

**Theorem 1.** Suppose that
```math
(*)\qquad \lim_{|m|\to\infty}\ \sup_{\lambda\inℝ}\Big|\int_E\tau(y)\,e\big(\lambda(\alpha(y)-y)+my\big)\,dy\Big|=0 .
```
Then
```math
(0.1)\qquad \sup\{\|T_w(f,g)\|_{L^2(ℝ)}:\ \|f\|_2,\|g\|_2\le1,\ \widehat f=0\text{ on }(-N,N)\}\to0\qquad(N\to\infty),
```
```math
(0.2)\qquad \sup\{\|T_w(f,g)\|_{L^2(ℝ)}:\ \|f\|_2,\|g\|_2\le1,\ \widehat g=0\text{ on }(-N,N)\}\to0\qquad(N\to\infty).
```
In particular T<sub>w</sub> has the following two properties.

* (D) For every compact interval Q the supremum of $`\|T_w(f,g)\|_{L^2(Q)}`$ over all f, g with $`\|f\|_2,\|g\|_2\le1`$ and f̂ = 0 on (−N,N) tends to 0 as N → ∞.
* (K) The set $`\{T_w(f,g)|_{[0,1]}:\|f\|_2,\|g\|_2\le1\}`$ is relatively compact in L<sup>2</sup>[0,1].

**Corollary 2.** For w = τ1<sub>E</sub> the four properties (\*), (0.1), (D), (K) are equivalent.

*Proof of the corollary.* (\*) implies (0.1) by Theorem 1, and (0.1) implies (D) trivially.

(D) implies (K). Let f<sub>N</sub> be the part of f with frequencies in (−N,N). On [0,1] we have $`T_w(f,g)=T_w(f-f_N,g)+T_w(f_N,g)`$. By (D) the first term is at most ε<sub>N</sub> in L<sup>2</sup>[0,1] for all f, g in the unit ball, with ε<sub>N</sub> → 0. The second term is $`\int k(x,v)g(v)\,dv`$ with $`k(x,v)=f_N(x+\alpha(v-x))w(v-x)`$. For fixed N the functions f<sub>N</sub>, ‖f‖<sub>2</sub> ≤ 1, are uniformly bounded and equicontinuous. So these kernels form a relatively compact set in $`L^2([0,1]\timesℝ)`$, and the Hilbert–Schmidt operators with these kernels map the unit ball into a relatively compact subset of L<sup>2</sup>[0,1]. So the set in (K) is totally bounded.

(K) implies (\*). If (\*) is false, there are δ > 0, |m<sub>n</sub>| → ∞ and λ<sub>n</sub> ∈ ℝ such that the integrals $`c_n=\int_E\tau(y)e(\lambda_n(\alpha(y)-y)+m_ny)\,dy`$ satisfy |c<sub>n</sub>| ≥ δ. Choose C such that [−C,C] contains [0,1]+E and $`[0,1]+\alpha(E)`$, and put $`f_n(x)=e(\lambda_nx)1_{[-C,C]}(x)`$, $`g_n(x)=e((m_n-\lambda_n)x)1_{[-C,C]}(x)`$. Then $`T_w(f_n,g_n)(x)=c_n\,e(m_nx)`$ on [0,1]. This sequence tends to 0 weakly in L<sup>2</sup>[0,1], and its norms are at least δ. So it has no convergent subsequence, although $`\|f_n\|_2=\|g_n\|_2=(2C)^{1/2}`$. □

### 0.2 Strategy

The proof is by contradiction.

* **Section 1.** (\*) implies $`\int_E\psi(y)e(\xi\alpha(y)+\eta y)\,dy\to0`$ at infinity in ℝ<sup>2</sup> for every ψ ∈ L<sup>1</sup>(E). One reduces to w = 1<sub>E</sub> with E in a short interval and localises. If the theorem is false, there are functions $`f_n,g_n,h_n`$ in the unit ball of L<sup>2</sup>, supported in a fixed interval, with $`|\iint f_n(x+\alpha(y))g_n(x+y)h_n(x)1_E(y)\,dx\,dy|\ge\delta_1`$, and f<sub>n</sub> → 0 or g<sub>n</sub> → 0 weakly.
* **Section 2.** One passes to the limit along an ultrafilter and obtains a trilinear form Λ on a Hilbert space ℋ of bounded sequences of functions.
* **Section 3.** For every infinitesimal scale s = (s<sub>n</sub>) the space ℋ splits into an almost periodic part 𝒦<sub>s</sub>, spanned by sequences that look like e(θ<sub>n</sub> x) times something constant at the scale s<sub>n</sub>, and a weakly mixing part. If one of the three functions is in 𝒦<sub>s</sub>, only the 𝒦<sub>s</sub>-parts of the other two contribute to Λ. Because α varies on E only to second order, more is true: if f ∈ 𝒦<sub>s</sub>, then only the 𝒦<sub>t</sub>-parts, $`t=s^{1/2}`$, of all three functions contribute.
* **Section 4.** One takes an extremizer (f,g,h) of |Λ| among the f without a "standard" component. For each s it lies either in 𝒦<sub>s</sub> or in 𝒦<sub>s</sub><sup>⊥</sup>, and the set of the s of the first kind is closed under $`s\mapsto s^{1/2}`$. From this one gets scales $`s_1\le s_2\le\dots`$ at which f, g, h are almost periodic, while the largest single frequency component of f tends to 0.
* **Section 5.** The frequencies at the scales s<sub>j</sub> form torsion free groups. The local distribution of the frequencies of f, g, h near x is described by measures a<sub>x</sub>, b<sub>x</sub>, c<sub>x</sub> on the inverse limit Ξ of these groups, and the density of Λ at (x,y) by a complex measure λ<sub>x,y</sub> on Ξ<sup>2</sup> that is dominated by the square root of each of the three products of two of the measures $`a_{x+\alpha(y)},b_{x+y},c_x`$.
* **Section 6.** Such a triple domination forces atoms. Here the theorems of Balog–Szemerédi–Gowers and Freiman are used.
* **Section 7.** The atoms give measurable "frequency functions" with $`\xi(x+\alpha(y))+\eta(x+y)+\zeta(x)=0`$ on a set of positive measure in ℝ×E. A bootstrap argument, based again on the second order contact, shows that ξ is constant on a set of positive measure.
* **Section 8.** This contradicts the smallness of the single frequency components.

Sections 6 and 7 are self-contained and can be read first.

Conventions: $`\widehat f(\xi)=\int f(x)e(-\xi x)\,dx`$; ‖·‖ is the norm of L<sup>2</sup>(ℝ) (from Section 2 on also the norm of ℋ); |A| is the Lebesgue measure of A; "measurable" means Lebesgue measurable, except for subsets of Ξ, where it means Borel.

## 1. Reductions

By Cauchy–Schwarz, applied to the splitting $`|f(x+\alpha(y))w'(y)|\cdot|g(x+y)h(x)|`$ of the integrand, we have for all $`w'\in L^2(ℝ)`$
```math
(1.1)\qquad \iint|f(x+\alpha(y))\,g(x+y)\,h(x)\,w'(y)|\,dx\,dy\le\|w'\|\,\|f\|\,\|g\|\,\|h\| .
```
As α′ is continuous, α′ = 0 on the compact set E̅.

### 1.1 A Rajchman property for all densities

**Lemma 1.1.** Assume (\*). Then for every ψ ∈ L<sup>1</sup>(E)
```math
(\mathrm R)\qquad m_\psi(\xi,\eta):=\int_E\psi(y)\,e(\xi\alpha(y)+\eta y)\,dy\to0\qquad\text{as }|\xi|+|\eta|\to\infty .
```

*Proof.* First let ψ = τ. We have $`\xi\alpha(y)+\eta y=\xi(\alpha(y)-y)+(\xi+\eta)y`$. So (\*) says: for every ε > 0 there is R with $`|m_\tau(\xi,\eta)|\le\varepsilon`$ for all (ξ,η) with |ξ+η| ≥ R. Now let $`c=\xi+\eta\in[-R,R]`$; in this region |ξ| → ∞ when $`|\xi|+|\eta|\to\infty`$. Put $`\beta(y)=\alpha(y)-y`$. As β′ = −1 on E̅, this compact set is covered by finitely many compact intervals J<sub>i</sub> with disjoint interiors on which β′ ≤ −1/2. On J<sub>i</sub> we substitute u = β(y):
```math
\int_{E\cap J_i}\tau(y)e(cy)\,e(\xi\beta(y))\,dy=\int k_{i,c}(u)\,e(\xi u)\,du,\qquad k_{i,c}\in L^1(ℝ).
```
The map $`c\mapsto k_{i,c}`$ is continuous from [−R,R] to L<sup>1</sup>(ℝ). So $`\{k_{i,c}:|c|\le R\}`$ is compact in L<sup>1</sup>(ℝ), and by the Riemann–Lebesgue lemma the right side tends to 0 as |ξ| → ∞, uniformly in |c| ≤ R. This proves (R) for ψ = τ.

For $`\psi(y)=\tau(y)e(ky)`$ we have $`m_\psi(\xi,\eta)=m_\tau(\xi,\eta+k)`$. So (R) holds for ψ = τP with every trigonometric polynomial P. These functions are dense in L<sup>1</sup>(E): if ψ ∈ L<sup>1</sup>(E), then $`\psi/\tau\in L^1(E,|\tau|dy)`$, and as E is bounded, trigonometric polynomials of a fixed large period are dense in $`L^1(E,|\tau|dy)`$. Since $`|m_\psi-m_{\psi'}|\le\|\psi-\psi'\|_1`$, (R) follows for all ψ. □

### 1.2 Reduction to w = 1<sub>E</sub> with E in a short interval

Call a function $`w'\in L^2(ℝ)`$ with bounded support *good* if (0.1) and (0.2) hold with w′ in place of w. By (1.1) finite sums of good functions are good, and so are L<sup>2</sup>-limits of good functions.

**Theorem 1'.** Let α ∈ C<sup>∞</sup>(ℝ) be real valued, let J<sub>0</sub> be a compact interval with |α′| ≤ 1/2 on J<sub>0</sub>, let E ⊂ J<sub>0</sub> be measurable with |E| > 0 and α′ = 0 on E, and assume that (R) holds for all ψ ∈ L<sup>1</sup>(E). Then 1<sub>E</sub> is good.

*Theorem 1' implies Theorem 1.* Let E be as in Theorem 1. Cover E̅ by finitely many compact intervals J<sub>i</sub> with disjoint interiors such that |α′| ≤ 1/2 on J<sub>i</sub>. Property (R) is inherited by E∩J<sub>i</sub>. So by Theorem 1' each function $`1_{E\cap J_i}`$ is good (this is trivial if $`|E\cap J_i|=0`$). Let L be larger than the length of an interval that contains supp τ in its interior. The L-periodic extension of τ is smooth. So for each ε > 0 there is a trigonometric polynomial $`P(y)=\sum_kc_ke(ky/L)`$ with |P−τ| ≤ ε on E. Now
```math
T_{e(k\cdot/L)1_{E\cap J_i}}(f,g)(x)=e(-kx/L)\,T_{1_{E\cap J_i}}\big(f,e(k\cdot/L)g\big)(x).
```
The function e(k·/L)g has the norm of g, and if ĝ = 0 on (−N,N), then its Fourier transform vanishes on $`(-N+|k|/L,\,N-|k|/L)`$. So P1<sub>E</sub> is good. It differs from w = τ1<sub>E</sub> by at most $`\varepsilon|E|^{1/2}`$ in L<sup>2</sup>. Hence w is good, i.e. (0.1) and (0.2) hold. □

*(D) and (K).* (D) follows trivially from (0.1), and (K) follows from (D), as was shown after Corollary 2.

**From now on α, J<sub>0</sub>, E are as in Theorem 1'.** Put $`C_0=\max(1,\frac12\sup_{J_0}|\alpha''|)`$. By Taylor's formula
```math
(1.2)\qquad |\alpha(y')-\alpha(y)|\le C_0|y'-y|^2\qquad\text{for }y\in E,\ y'\in J_0 .
```
The map y ↦ y−α(y) is injective on J<sub>0</sub> and has derivative 1 at the points of E. The map $`(x,y)\mapsto(x+\alpha(y),x+y)`$ is injective on ℝ×J<sub>0</sub>, and its Jacobian determinant is 1−α′(y), which is 1 on ℝ×E. Hence for all measurable k ≥ 0 on ℝ<sup>2</sup> and q ≥ 0 on ℝ, and all v ∈ ℝ,
```math
(1.3)\qquad \iint_{ℝ\times E}k(x+\alpha(y),x+y)\,dx\,dy\le\iint_{ℝ^2}k(u,v)\,du\,dv,\qquad \int_Eq(v-y+\alpha(y))\,dy\le\int_{ℝ}q(u)\,du .
```
For $`f,g,h\in L^2(ℝ)`$ we write
```math
\Lambda_0(f,g,h)=\iint_{ℝ\times E}f(x+\alpha(y))\,g(x+y)\,h(x)\,dx\,dy,\qquad|\Lambda_0(f,g,h)|\le|E|^{1/2}\|f\|\,\|g\|\,\|h\| .
```

### 1.3 Localisation

**Lemma 1.2.** Suppose that 1<sub>E</sub> is not good. Then there are M < ∞, δ<sub>1</sub> > 0 and functions $`f_n,g_n,h_n\in L^2(ℝ)`$, n = 1, 2, …, supported in [−M,M] and of norm at most 1, such that $`|\Lambda_0(f_n,g_n,h_n)|\ge\delta_1`$ for all n, and such that f<sub>n</sub> → 0 weakly in L<sup>2</sup>(ℝ) or g<sub>n</sub> → 0 weakly in L<sup>2</sup>(ℝ).

*Proof.* Suppose that the condition with f̂ = 0 on (−N,N) is violated (the other case is treated in the same way). Let $`T=T_{1_E}`$. There are δ > 0, N<sub>n</sub> → ∞ and F<sub>n</sub>, G<sub>n</sub> of norm 1 with $`\widehat{F_n}=0`$ on $`(-N_n,N_n)`$ and $`\|T(F_n,G_n)\|\ge\delta`$. Let C be such that E and α(E) are contained in [−C,C], and let $`J=[-C,1+C]`$. There is a Schwartz function ρ such that ρ̂ has compact support in (−1,1) and |ρ| ≥ 1 on J: take $`\rho(x)=2\widehat\varphi(\varepsilon x)`$ with $`\varphi\in C_c^\infty(-1,1)`$, ∫φ = 1 and small ε > 0. Put $`\rho_k=\rho(\cdot-k)`$ and $`S=\sup_x\sum_{k\inℤ}|\rho(x-k)|^2<\infty`$. Then $`\sum_k\|f\rho_k\|^2\le S\|f\|^2`$ for all f ∈ L<sup>2</sup>(ℝ). For $`x\in[k,k+1)`$ the value T(f,g)(x) depends only on the restrictions of f and g to k+J.

Let $`\delta_1=\delta/(2S)`$. Suppose that $`\|T(F_n,G_n)\|_{L^2[k,k+1)}<\delta_1\|F_n\rho_k\|\,\|G_n\rho_k\|`$ for all those k for which the left side is not 0. Then $`\delta^2\le\delta_1^2\sum_k\|F_n\rho_k\|^2\|G_n\rho_k\|^2\le\delta_1^2S^2`$, a contradiction. So there is k = k<sub>n</sub> such that the left side is positive and at least $`\delta_1\|F_n\rho_k\|\,\|G_n\rho_k\|`$. Then F<sub>n</sub> ρ<sub>k</sub> and G<sub>n</sub> ρ<sub>k</sub> are not 0. Put
```math
\widetilde F_n(x)=\frac{(F_n\rho_k)(x+k)}{\|F_n\rho_k\|},\qquad\widetilde G_n(x)=\frac{(G_n\rho_k)(x+k)}{\|G_n\rho_k\|},\qquad f_n=\frac{1_J}{\rho}\widetilde F_n,\qquad g_n=\frac{1_J}{\rho}\widetilde G_n .
```
The functions f<sub>n</sub>, g<sub>n</sub> are supported in J and have norm at most 1. For x ∈ [0,1) we have $`T(F_n,G_n)(x+k)=\|F_n\rho_k\|\,\|G_n\rho_k\|\,T(f_n,g_n)(x)`$. So $`\|T(f_n,g_n)\|_{L^2[0,1)}\ge\delta_1`$, and there is h<sub>n</sub> of norm 1, supported in [0,1], with $`|\Lambda_0(f_n,g_n,h_n)|=|\int T(f_n,g_n)h_n|\ge\delta_1`$. The Fourier transform of F<sub>n</sub> ρ<sub>k</sub> vanishes on $`(-N_n+1,N_n-1)`$. So F̃<sub>n</sub> → 0 weakly, and f<sub>n</sub> → 0 weakly, since 1<sub>J</sub>/ρ is a fixed bounded function. Take M = 1+C. □

## 2. Limits of bounded sequences

Fix a nonprincipal ultrafilter 𝒰 on ℕ. "For most n" means "for all n in some set belonging to 𝒰". lim<sub>𝒰</sub> x<sub>n</sub> denotes the limit along 𝒰 of a bounded sequence of complex numbers. Let ℝ<sup>\*</sup> be the ordered field of all sequences r = (r<sub>n</sub>) of real numbers, where two sequences are identified if they agree for most n. An element r is *finite* if |r<sub>n</sub>| ≤ C for most n with some real C, and then $`\mathrm{st}(r)=\lim_{𝒰}r_n`$; it is *infinite* if it is not finite; it is *infinitesimal*, r ≈ 0, if $`\lim_{𝒰}r_n=0`$. Real numbers are regarded as constant sequences. For r, θ ∈ ℝ<sup>\*</sup> we write e(θr) for the complex number $`\lim_{𝒰}e(\theta_nr_n)`$. In all constructions below sequences may be changed for n outside a set of 𝒰; for example, if r is finite, we may assume that the sequence (r<sub>n</sub>) is bounded.

### 2.1 The space ℋ

Let ℬ<sub>M</sub><sup>L</sup> be the set of all sequences f = (f<sub>n</sub>) of measurable functions on ℝ with |f<sub>n</sub>| ≤ L and f<sub>n</sub> = 0 outside [−M,M] for all n. Let $`ℬ_M=\bigcup_Lℬ_M^L`$ and $`ℬ=\bigcup_Mℬ_M`$. On ℬ we have the positive semidefinite form
```math
\langle f,g\rangle=\lim_{𝒰}\int f_n(x)\overline{g_n(x)}\,dx .
```
Let ℋ be the Hilbert space obtained from ℬ by dividing out the null space and completing, and let ℋ<sub>M</sub> be the closure of ℬ<sub>M</sub> in ℋ. Bounded functions on ℝ with compact support are regarded as elements of ℋ (constant sequences). This embedding is isometric and extends to an isometric embedding of L<sup>2</sup>(ℝ) in ℋ.

**Lemma 2.1.** The image of ℬ<sub>M</sub><sup>L</sup> in ℋ is closed.

*Proof.* Let $`f^{(k)}\inℬ_M^L`$, k = 1, 2, …, converge in ℋ to f. We may assume $`\|f^{(k+1)}-f^{(k)}\|<2^{-k}`$. Let V<sub>k</sub> be the set of all n ≥ k with $`\|f^{(i+1)}_n-f^{(i)}_n\|_{L^2}<2^{-i}`$ for all i < k. Then V<sub>k</sub> ∈ 𝒰, $`V_1\supset V_2\supset\dots`$, and $`\bigcap_kV_k=\emptyset`$. Put $`\tilde f_n=f_n^{(k)}`$ if $`n\in V_k\setminus V_{k+1}`$, and f̃<sub>n</sub> = 0 if n ∉ V<sub>1</sub>. If n ∈ V<sub>k</sub>, then $`\tilde f_n=f_n^{(k')}`$ with some k′ ≥ k such that n ∈ V<sub>k′</sub>, so $`\|\tilde f_n-f_n^{(k)}\|_{L^2}\le2^{1-k}`$. Hence $`\tilde f\inℬ_M^L`$ and $`\|\tilde f-f^{(k)}\|\le2^{1-k}`$ for all k, i.e. f̃ = f in ℋ. □

**Operations.** The following maps are defined on ℬ and extend to ℋ by continuity.

* For finite r ∈ ℝ<sup>\*</sup>: $`𝖴_rf=(f_n(\cdot+r_n))`$. 𝖴<sub>r</sub> is unitary.
* For θ ∈ ℝ<sup>\*</sup>: $`𝖬_\theta f=(e(\theta_nx)f_n(x))`$. 𝖬<sub>θ</sub> is unitary and maps ℋ<sub>M</sub> to ℋ<sub>M</sub>.
* For a bounded measurable function q on ℝ: $`qf=(qf_n)`$, and $`\|qf\|\le\sup|q|\,\|f\|`$.
* For a function ϕ: ℂ → ℂ with ϕ(0) = 0 and $`|\phi(z)-\phi(z')|\le|z-z'|`$: $`\phi(f)=(\phi(f_n))`$, and $`\|\phi(f)-\phi(g)\|\le\|f-g\|`$.

Moreover, for F, G ∈ ℬ the classes of $`FG=(F_nG_n)`$ and F̅ in ℋ depend only on the classes of F and G, because F and G are bounded.

If r ≈ 0 and q is a bounded measurable function on ℝ, then
```math
(2.1)\qquad 𝖴_r(qf)=q\,𝖴_rf\qquad(f\inℋ).
```
Indeed, for $`f\inℬ_M^L`$ the norm of $`(q(\cdot+r_n)-q)f_n(\cdot+r_n)`$ is for most n at most L times the norm of $`q(\cdot+r_n)-q`$ in $`L^2([-M-1,M+1])`$, which tends to 0 along 𝒰. In the same way 𝖴<sub>r</sub> φ = φ for φ ∈ L<sup>2</sup>(ℝ) and r ≈ 0.

### 2.2 Local inner products

For f, g ∈ ℬ the functional $`q\mapsto\lim_{𝒰}\int f_n\overline{g_n}\,q\,dx`$ on L<sup>1</sup>(ℝ) is bounded. So there is a bounded function [f,g] with compact support such that $`\int[f,g]\,q=\lim_{𝒰}\int f_n\overline{g_n}\,q`$ for all q ∈ L<sup>1</sup>(ℝ), and then also for all q ∈ L<sup>∞</sup>(ℝ). As $`|\int[f,g]\,q|=|\langle qf,g\rangle|\le\sup|q|\,\|f\|\,\|g\|`$, we have $`\|[f,g]\|_{L^1}\le\|f\|\,\|g\|`$. Hence [·,·] extends to a continuous sesquilinear map $`ℋ\timesℋ\to L^1(ℝ)`$, and
```math
(2.2)\qquad \int[f,g]\,q\,dx=\langle qf,g\rangle\qquad(f,g\inℋ,\ q\in L^\infty(ℝ)).
```
In particular [f,f] ≥ 0 and $`\int[f,f]\,dx=\|f\|^2`$.

### 2.3 The trilinear form

For f, g, h ∈ ℬ and $`\psi\in L^\infty(ℝ\times E)`$ put
```math
\Lambda_\psi(f,g,h)=\lim_{𝒰}\iint_{ℝ\times E}\psi(x,y)\,f_n(x+\alpha(y))\,g_n(x+y)\,h_n(x)\,dx\,dy,\qquad\Lambda=\Lambda_1 .
```
So $`\Lambda(f,g,h)=\lim_{𝒰}\Lambda_0(f_n,g_n,h_n)`$. By (1.1), $`|\Lambda_\psi(f,g,h)|\le\sup|\psi|\,|E|^{1/2}\|f\|\,\|g\|\,\|h\|`$. The functions $`f_n(x+\alpha(y))g_n(x+y)h_n(x)`$ on ℝ×E are uniformly bounded and vanish outside a common compact set. So they have a weak-\* limit $`\lambda_{f,g,h}`$ in L<sup>∞</sup>(ℝ×E) along 𝒰, it has compact support, and
```math
(2.3)\qquad \Lambda_\psi(f,g,h)=\iint_{ℝ\times E}\psi\,\lambda_{f,g,h}\,dx\,dy,\qquad\|\lambda_{f,g,h}\|_{L^1(ℝ\times E)}\le|E|^{1/2}\|f\|\,\|g\|\,\|h\| .
```
So Λ<sub>ψ</sub> and λ extend to continuous trilinear maps on ℋ<sup>3</sup> with values in ℂ and L<sup>1</sup>(ℝ×E), and (2.3) remains true for f, g, h ∈ ℋ.

**Lemma 2.2.** Let r ≈ 0. Then $`\Lambda_\psi(𝖴_rf,𝖴_rg,𝖴_rh)=\Lambda_\psi(f,g,h)`$ for all f, g, h ∈ ℋ and all $`\psi\in L^\infty(ℝ\times E)`$.

*Proof.* By continuity we may assume f, g, h ∈ ℬ. The substitution x ↦ x−r<sub>n</sub> replaces ψ(x,y) by $`\psi(x-r_n,y)`$, and $`\psi(x-r_n,y)-\psi(x,y)`$ tends to 0 along 𝒰 in L<sup>1</sup> of every bounded subset of ℝ×E. □

**Lemma 2.3 (independence of pairs).** Let F<sub>n</sub>, G<sub>n</sub>, n = 1, 2, …, be measurable functions on ℝ with $`|F_n|,|G_n|\le L`$ that vanish outside [−M,M], and let F, G be their weak-\* limits in L<sup>∞</sup>(ℝ) along 𝒰. Let $`\psi\in L^\infty(ℝ\times E)`$. Then
```math
\begin{aligned} (a)\quad&\lim_{𝒰}\iint_{ℝ\times E}\psi(x,y)F_n(x+\alpha(y))G_n(x+y)\,dx\,dy=\iint_{ℝ\times E}\psi(x,y)F(x+\alpha(y))G(x+y)\,dx\,dy;\\ (b)\quad&\lim_{𝒰}\iint_{ℝ\times E}\psi(x,y)F_n(x+y)G_n(x)\,dx\,dy=\iint_{ℝ\times E}\psi(x,y)F(x+y)G(x)\,dx\,dy;\\ (c)\quad&\lim_{𝒰}\iint_{ℝ\times E}\psi(x,y)F_n(x+\alpha(y))G_n(x)\,dx\,dy=\iint_{ℝ\times E}\psi(x,y)F(x+\alpha(y))G(x)\,dx\,dy . \end{aligned}
```

*Proof.* (a) We substitute $`(u,v)=(x+\alpha(y),x+y)`$. By the remarks before (1.3) the integral on the left is $`\iint k(u,v)F_n(u)G_n(v)\,du\,dv`$ with a bounded measurable function k that does not depend on n, and the integral on the right is $`\iint kF(u)G(v)\,du\,dv`$. We approximate k in $`L^1([-M,M]^2)`$ by finite sums of products p(u)q(v) of bounded functions. This changes the integrals by at most L<sup>2</sup> times the L<sup>1</sup>-error, and for products the assertion is clear. (b) is proved in the same way with $`(u,v)=(x+y,x)`$.

(c) We may replace ψ by 0 for |x| > M and then approximate it in L<sup>1</sup> by finite sums of products p(x)q(y) of bounded functions. So let $`\psi(x,y)=p(x)q(y)`$. For H ∈ L<sup>2</sup>(ℝ) put $`(𝖲H)(x)=\int_Eq(y)H(x+\alpha(y))\,dy`$. Then $`\widehat{𝖲H}(\xi)=\mu(\xi)\widehat H(\xi)`$ with $`\mu(\xi)=\int_Eq(y)e(\xi\alpha(y))\,dy`$, and μ(ξ) → 0 as |ξ| → ∞ by (R). For R > 0
```math
\|𝖲F_n-𝖲F\|^2\le\sup_{|\xi|\ge R}|\mu(\xi)|^2\,\|F_n-F\|^2+\sup|\mu|^2\int_{|\xi|\le R}|\widehat{F_n}(\xi)-\widehat F(\xi)|^2\,d\xi .
```
The functions $`\widehat{F_n}`$ are uniformly bounded and uniformly Lipschitz continuous, because all F<sub>n</sub> vanish outside [−M,M]; and $`\widehat{F_n}(\xi)\to\widehat F(\xi)`$ along 𝒰 for each ξ. So the convergence along 𝒰 is uniform on [−R,R], and the last integral tends to 0 along 𝒰. As ‖F<sub>n</sub>−F‖ is bounded, $`𝖲F_n\to𝖲F`$ in L<sup>2</sup>(ℝ) along 𝒰. Since pG<sub>n</sub> → pG weakly in L<sup>2</sup>(ℝ) along 𝒰, the integrals $`\int pG_n\,𝖲F_n`$ converge to $`\int pG\,𝖲F`$. □

In this section the assumption (R) is used only for (c). Without it (c) can fail, for example if α is constant on E.

## 3. Almost periodicity at an infinitesimal scale

In this section s = (s<sub>n</sub>) is a positive infinitesimal: s<sub>n</sub> > 0 and $`\lim_{𝒰}s_n=0`$. Let I<sub>s</sub> be the set of all r ∈ ℝ<sup>\*</sup> with |r| ≤ Cs for some real C.

### 3.1 The projections P<sub>s,θ</sub>

Let $`D(u)=\frac{\sin2\pi u}{2\pi u}`$, D(0) = 1; so $`|D(u)|\le\min(1,\frac1{2\pi|u|})`$. For θ ∈ ℝ<sup>\*</sup>, real C > 0 and f ∈ ℬ let
```math
A_C^\theta f=\Big(\frac1{2C}\int_{-C}^{C}e(-\theta_ncs_n)\,f_n(x+cs_n)\,dc\Big)_n .
```
The n-th component is obtained from f<sub>n</sub> by the Fourier multiplier $`D(Cs_n(\xi-\theta_n))`$. So A<sub>C</sub><sup>θ</sup> extends to a self-adjoint contraction of ℋ.

**Lemma 3.1.**

(a) For f ∈ ℋ the limit $`P_{s,\theta}f=\lim_{C\to\infty}A_C^\theta f`$ exists in ℋ. P<sub>s,θ</sub> is an orthogonal projection, and for f ∈ ℬ
```math
(3.1)\qquad \|P_{s,\theta}f\|^2=\lim_{\kappa\to0}\lim_{𝒰}\int_{|\xi-\theta_n|\le\kappa/s_n}|\widehat{f_n}(\xi)|^2\,d\xi .
```

(b) f ∈ ℋ belongs to the range ℋ<sub>s,θ</sub> of P<sub>s,θ</sub> if and only if $`𝖴_rf=e(\theta r)f`$ for all r ∈ I<sub>s</sub>. Moreover, if $`F\inℬ\capℋ_{s,\theta}`$, then for every real C
```math
(3.2)\qquad \lim_{𝒰}\ \sup_{|r|\le Cs_n}\|F_n(\cdot+r)-e(\theta_nr)F_n\|_{L^2(ℝ)}=0 .
```

(c) P<sub>s,θ</sub> commutes with the multiplication by any q ∈ L<sup>∞</sup>(ℝ), and it maps ℬ<sub>M</sub><sup>L</sup> into itself (as a subset of ℋ).

(d) If $`(\theta-\theta')s\approx0`$, then $`ℋ_{s,\theta}=ℋ_{s,\theta'}`$. Otherwise [f,f′] = 0 for all $`f\inℋ_{s,\theta}`$, $`f'\inℋ_{s,\theta'}`$; in particular the two spaces are orthogonal.

(e) If $`F\inℬ\capℋ_{s,\theta}`$ and $`F'\inℬ\capℋ_{s,\theta'}`$, then $`FF'\inℋ_{s,\theta+\theta'}`$ and $`\overline F\inℋ_{s,-\theta}`$.

*Proof.* (a) Let f ∈ ℬ. Let μ<sub>n</sub> be the image of the measure $`|\widehat{f_n}(\xi)|^2d\xi`$ under $`\xi\mapsto s_n(\xi-\theta_n)`$, regarded as a measure on the compact space [−∞,∞], and let μ be the weak limit of μ<sub>n</sub> along 𝒰. The functions u ↦ D(Cu), C > 0, are continuous on [−∞,∞] with value 0 at ±∞. So
```math
\|A_C^\theta f-A_{C'}^\theta f\|^2=\int|D(Cu)-D(C'u)|^2\,d\mu(u).
```
As $`D(Cu)\to1_{\{0\}}(u)`$ boundedly for C → ∞, this tends to 0 as C, C′ → ∞. So the limit exists for f ∈ ℬ, and for all f ∈ ℋ, since the A<sub>C</sub><sup>θ</sup> are contractions. P<sub>s,θ</sub> is a self-adjoint contraction, and $`\|P_{s,\theta}f\|^2=\lim_C\int D(Cu)^2d\mu=\mu(\{0\})`$ for f ∈ ℬ. This is (3.1), because $`\mu(\{0\})\le\mu((-\kappa,\kappa))\le\lim_{𝒰}\mu_n([-\kappa,\kappa])\le\mu([-\kappa,\kappa])`$. Finally $`\|A_{C'}^\theta A_C^\theta f-A_C^\theta f\|^2=\int|D(C'u)-1|^2D(Cu)^2d\mu\to|D(0)-1|^2\mu(\{0\})=0`$ as C → ∞. So $`A_{C'}^\theta P_{s,\theta}f=P_{s,\theta}f`$ for all C′ > 0, and $`P_{s,\theta}^2=P_{s,\theta}`$.

(b) Let $`|r|\le C_1s`$ with a real C<sub>1</sub>, and let f ∈ ℬ. The substitution $`c\mapsto c-r_n/s_n`$ in the integral shows $`\|𝖴_rA_C^\theta f-e(\theta r)A_C^\theta f\|\le\frac{C_1}{C}\|f\|`$. For C → ∞ we get $`𝖴_rP_{s,\theta}f=e(\theta r)P_{s,\theta}f`$, first for f ∈ ℬ, then for all f ∈ ℋ. Conversely, let $`𝖴_rf=e(\theta r)f`$ for all r ∈ I<sub>s</sub>, and let f<sup>(k)</sup> ∈ ℬ, $`\|f-f^{(k)}\|\le\varepsilon_k`$, 0 < ε<sub>k</sub> → 0. Then $`\|𝖴_rf^{(k)}-e(\theta r)f^{(k)}\|\le2\varepsilon_k`$ for all r ∈ I<sub>s</sub>. Hence for every real C > 0
```math
\sup_{|r|\le Cs_n}\|f^{(k)}_n(\cdot+r)-e(\theta_nr)f^{(k)}_n\|_{L^2}\le3\varepsilon_k\qquad\text{for most }n;
```
otherwise we could choose for most n a number r<sub>n</sub>, $`|r_n|\le Cs_n`$, violating the inequality, and $`r=(r_n)\in I_s`$ would give a contradiction. Averaging over r = cs<sub>n</sub>, |c| ≤ C, we get $`\|A_C^\theta f^{(k)}-f^{(k)}\|\le3\varepsilon_k`$ and $`\|A_C^\theta f-f\|\le5\varepsilon_k`$. Let k → ∞ and then C → ∞: $`P_{s,\theta}f=f`$. If $`F\inℬ\capℋ_{s,\theta}`$, the same argument with f<sup>(k)</sup> = F and arbitrary ε<sub>k</sub> > 0 gives (3.2).

(c) For $`f\inℬ_M^L`$ the n-th component of $`A_C^\theta(qf)-qA_C^\theta f`$ has for most n an L<sup>2</sup>-norm of at most $`L\sup_{|c|\le C}\|q(\cdot+cs_n)-q\|_{L^2([-M-1,M+1])}`$, which tends to 0 along 𝒰. So A<sub>C</sub><sup>θ</sup> commutes with q on ℋ, and so does P<sub>s,θ</sub>. With $`q=1_{[-M,M]}`$ we see that $`A_C^\theta f=1_{[-M,M]}A_C^\theta f`$ in ℋ for $`f\inℬ_M^L`$, and the right side is in ℬ<sub>M</sub><sup>L</sup>. By Lemma 2.1, $`P_{s,\theta}f\inℬ_M^L`$.

(d) If $`(\theta-\theta')s\approx0`$, then $`e(\theta r)=e(\theta'r)`$ for all r ∈ I<sub>s</sub>, and the first assertion follows from (b). Otherwise $`|(\theta_n-\theta_n')s_n|\ge\kappa`$ for most n with some real κ > 0. Then $`r=\frac1{2(\theta-\theta')}`$ is in I<sub>s</sub> and $`e(\theta r)=-e(\theta'r)`$. So $`\langle f,f'\rangle=\langle𝖴_rf,𝖴_rf'\rangle=-\langle f,f'\rangle`$, i.e. ⟨f,f′⟩ = 0. By (c) we may replace f by qf, q ∈ L<sup>∞</sup>(ℝ), and (2.2) gives [f,f′] = 0.

(e) follows from (b), since $`𝖴_r(FF')=(𝖴_rF)(𝖴_rF')`$ and F, F′ are bounded. □

### 3.2 The space 𝒦<sub>s</sub>

By (d) the space ℋ<sub>s,θ</sub> and the projection P<sub>s,θ</sub> depend only on the class of θ in the abelian group
```math
\Xi_s=ℝ^*/\{\theta\inℝ^*:\theta s\approx0\}.
```
**This group is torsion free**: if kθs ≈ 0 with an integer k ≠ 0, then θs ≈ 0. We write ℋ<sub>s,ξ</sub>, P<sub>s,ξ</sub> for ξ ∈ Ξ<sub>s</sub>. Let 𝒦<sub>s</sub> be the closed linear span of all ℋ<sub>s,ξ</sub>, ξ ∈ Ξ<sub>s</sub>. It is the orthogonal sum of the ℋ<sub>s,ξ</sub>, and $`P_s=\sum_\xi P_{s,\xi}`$ is the orthogonal projection onto 𝒦<sub>s</sub>. By Lemma 3.1(c), P<sub>s</sub> commutes with the multiplication by bounded functions. In particular P<sub>s</sub> and all P<sub>s,ξ</sub> map ℋ<sub>M</sub> to ℋ<sub>M</sub>. If s′ is another positive infinitesimal and s′ ≤ Cs with a real C, then $`I_{s'}\subset I_s`$, so by Lemma 3.1(b)
```math
(3.3)\qquad ℋ_{s,\theta}\subsetℋ_{s',\theta}\ \text{ for all }\theta\inℝ^*,\qquad𝒦_s\subset𝒦_{s'}\qquad(s'\le Cs).
```

**Lemma 3.2.** P<sub>s</sub> maps ℬ<sub>M</sub><sup>L</sup> into itself (as a subset of ℋ). Consequently $`ℬ_M\cap𝒦_s`$ is dense in $`ℋ_M\cap𝒦_s`$, and $`ℬ_M\cap𝒦_s^\perp`$ is dense in $`ℋ_M\cap𝒦_s^\perp`$.

*Proof.* Let 𝒜 be the set of all finite sums of elements of $`ℬ\capℋ_{s,\xi}`$, ξ ∈ Ξ<sub>s</sub>. By Lemma 3.1(e), 𝒜 is an algebra, closed under conjugation. By Lemma 3.1(c) and the density of ℬ in ℋ, $`ℬ\capℋ_{s,\xi}`$ is dense in ℋ<sub>s,ξ</sub>; so 𝒜 is dense in 𝒦<sub>s</sub>. Let $`\phi_L:ℂ\toℂ`$ be the radial retraction onto the disc {|z| ≤ L}: ϕ<sub>L</sub>(z) = z for |z| ≤ L and $`\phi_L(z)=Lz/|z|`$ for |z| > L. It satisfies $`|\phi_L(z)-\phi_L(z')|\le|z-z'|`$.

We claim that $`\phi_L(𝒦_s)\subset𝒦_s`$. As ϕ<sub>L</sub> is continuous on ℋ, it is enough to prove $`\phi_L(G)\in𝒦_s`$ for G ∈ 𝒜. Let $`|G_n|\le L_1`$, and G<sub>n</sub> = 0 outside $`[-M_1,M_1]`$. By Weierstrass' theorem there is for every ε > 0 a polynomial p(z,z̄) without constant term with $`|p-\phi_L|\le\varepsilon`$ on $`\{|z|\le L_1\}`$. Then p(G) ∈ 𝒜 and $`\|p(G)-\phi_L(G)\|\le\varepsilon(2M_1)^{1/2}`$. This proves the claim.

Let $`f\inℬ_M^L`$. Then ϕ<sub>L</sub>(f) = f, so $`\|f-\phi_L(P_sf)\|\le\|f-P_sf\|`$, and $`\phi_L(P_sf)\in𝒦_s`$. Since P<sub>s</sub> f is the unique point of 𝒦<sub>s</sub> nearest to f, $`\phi_L(P_sf)=P_sf`$. Now $`P_sf\inℋ_M`$; choose $`G^{(k)}\inℬ_M`$ with $`G^{(k)}\to P_sf`$. Then $`\phi_L(G^{(k)})\inℬ_M^L`$ converges to $`\phi_L(P_sf)=P_sf`$. By Lemma 2.1, $`P_sf\inℬ_M^L`$. The last assertion follows, since ℬ<sub>M</sub> is dense in ℋ<sub>M</sub> and is mapped into itself by P<sub>s</sub> and 1−P<sub>s</sub>. □

### 3.3 Weak mixing on the complement

**Lemma 3.3.** For f ∈ ℬ and real κ > 0 let $`\omega_n(\kappa)=\sup_{\theta\inℝ}\int_{|\xi-\theta|\le\kappa/s_n}|\widehat{f_n}(\xi)|^2d\xi`$. Then
```math
(3.4)\qquad \lim_{\kappa\to0}\lim_{𝒰}\omega_n(\kappa)=\max_{\xi\in\Xi_s}\|P_{s,\xi}f\|^2 .
```
If $`f\inℬ\cap𝒦_s^\perp`$, then for every ε > 0 there is a real C such that for most n and all v ∈ L<sup>2</sup>(ℝ)
```math
(3.5)\qquad \frac1{2C}\int_{-C}^{C}\Big|\int f_n(x+cs_n)\overline{v(x)}\,dx\Big|^2dc\le\varepsilon\|v\|^2 .
```

*Proof.* Let ω be the left side of (3.4), the limit of a monotone function of κ. By (3.1), $`\|P_{s,\theta}f\|^2\le\omega`$ for all θ. For j = 1, 2, … we have $`\lim_{𝒰}\omega_n(1/j)\ge\omega`$. So there are sets $`V_1\supset V_2\supset\dots`$ in 𝒰 with empty intersection such that $`\omega_n(1/j)>\omega-1/j`$ for n ∈ V<sub>j</sub>. For $`n\in V_j\setminus V_{j+1}`$ choose θ<sub>n</sub> ∈ ℝ with $`\int_{|\xi-\theta_n|\le1/(js_n)}|\widehat{f_n}|^2>\omega-1/j`$. Then for every i and every n ∈ V<sub>i</sub> we have $`\int_{|\xi-\theta_n|\le1/(is_n)}|\widehat{f_n}|^2>\omega-1/i`$. By (3.1), $`\|P_{s,\theta}f\|^2\ge\omega`$ for θ = (θ<sub>n</sub>). This proves (3.4).

Let f be orthogonal to 𝒦<sub>s</sub>. Then both sides of (3.4) are 0. With $`\Phi(\xi)=\widehat{f_n}(\xi)\overline{\widehat v(\xi)}`$ the left side of (3.5) is
```math
\iint\Phi(\xi)\overline{\Phi(\xi')}\,D(Cs_n(\xi-\xi'))\,d\xi\,d\xi'\le\iint|\widehat{f_n}(\xi')|^2|\widehat v(\xi)|^2|D(Cs_n(\xi-\xi'))|\,d\xi\,d\xi'\le\|v\|^2\Big(\omega_n(\kappa)+\frac{\|f_n\|^2}{2\pi C\kappa}\Big)
```
for each κ > 0; here we used $`2|\widehat{f_n}(\xi)\widehat v(\xi)\widehat{f_n}(\xi')\widehat v(\xi')|\le|\widehat{f_n}(\xi')\widehat v(\xi)|^2+|\widehat{f_n}(\xi)\widehat v(\xi')|^2`$. First choose κ such that $`\lim_{𝒰}\omega_n(\kappa)<\varepsilon/2`$, and then C. □

By Cauchy–Schwarz, (3.5) implies: for most n, and for all families $`v_{c'}\in L^2(ℝ)`$, |c′| ≤ C, depending measurably on c′,
```math
(3.6)\qquad \frac1{4C^2}\int_{-C}^{C}\int_{-C}^{C}\Big|\int f_n(x+cs_n)\overline{v_{c'}(x)}\,dx\Big|\,dc\,dc'\le\varepsilon^{1/2}\sup_{c'}\|v_{c'}\| .
```

### 3.4 Characteristic subspaces

**Lemma 3.4.** Let s be a positive infinitesimal and f, g, h ∈ ℋ.

(i) If h ∈ 𝒦<sub>s</sub>, then $`\Lambda(f,g,h)=\Lambda(P_sf,P_sg,h)`$.

(ii) If g ∈ 𝒦<sub>s</sub>, then $`\Lambda(f,g,h)=\Lambda(P_sf,g,P_sh)`$.

(iii) If f ∈ 𝒦<sub>s</sub> and $`t=s^{1/2}`$, then $`\Lambda(f,g,h)=\Lambda(P_tf,P_tg,P_th)`$.

*Proof.* Λ is trilinear and continuous, $`ℬ\capℋ_{s,\theta}`$ is dense in ℋ<sub>s,θ</sub>, and $`ℬ\cap𝒦_s^\perp`$ is dense in 𝒦<sub>s</sub><sup>⊥</sup> (Lemmas 3.1(c) and 3.2). This is used below without further comment. We write $`f_{n,c}=f_n(\cdot+cs_n)`$, $`g_{n,c}=g_n(\cdot+cs_n)`$, $`h_{n,c}=h_n(\cdot+cs_n)`$, and ⟨·,·⟩ also for the inner product of L<sup>2</sup>(ℝ).

(i) It is enough to show $`\Lambda(f,g,h)=0`$ if $`h\inℬ\capℋ_{s,\theta}`$, f, g ∈ ℬ, and f or g is orthogonal to 𝒦<sub>s</sub>. Let C > 0. We translate x by cs<sub>n</sub> in $`\Lambda_0(f_n,g_n,h_n)`$, use (3.2) for h, and average over |c| ≤ C. This gives
```math
\Lambda(f,g,h)=\lim_{𝒰}\iint_{ℝ\times E}h_n(x)\,K_n(x+\alpha(y),x+y)\,dx\,dy,\qquad K_n(u,v)=\frac1{2C}\int_{-C}^{C}e(\theta_ncs_n)f_{n,c}(u)g_{n,c}(v)\,dc .
```
By Cauchy–Schwarz and (1.3), $`|\Lambda(f,g,h)|^2\le|E|\,\|h\|^2\lim_{𝒰}\iint_{ℝ^2}|K_n(u,v)|^2\,du\,dv`$, and
```math
\iint_{ℝ^2}|K_n|^2\,du\,dv=\frac1{4C^2}\iint_{[-C,C]^2}e(\theta_n(c-c')s_n)\,\langle f_{n,c},f_{n,c'}\rangle\,\langle g_{n,c},g_{n,c'}\rangle\,dc\,dc' .
```
If f is orthogonal to 𝒦<sub>s</sub>, let ε > 0 and choose C as in Lemma 3.3. By (3.6) the right side is at most $`\varepsilon^{1/2}\|f_n\|\,\|g_n\|^2`$ for most n. As ε is arbitrary, $`\Lambda(f,g,h)=0`$. If g is orthogonal to 𝒦<sub>s</sub>, exchange the roles of f and g.

(ii) It is enough to show $`\Lambda(f,g,h)=0`$ if $`g\inℬ\capℋ_{s,\theta}`$, f, h ∈ ℬ, and f or h is orthogonal to 𝒦<sub>s</sub>. As before,
```math
\Lambda(f,g,h)=\lim_{𝒰}\iint_{ℝ\times E}g_n(x+y)\,K_n(x,y)\,dx\,dy,\qquad K_n(x,y)=\frac1{2C}\int_{-C}^{C}e(\theta_ncs_n)f_{n,c}(x+\alpha(y))h_{n,c}(x)\,dc,
```
and $`|\Lambda(f,g,h)|^2\le|E|\,\|g\|^2\lim_{𝒰}\iint_{ℝ\times E}|K_n|^2\,dx\,dy`$. Put $`\Phi_{c,c'}=f_{n,c}\overline{f_{n,c'}}`$, $`\Psi_{c,c'}=h_{n,c}\overline{h_{n,c'}}`$ and $`\nu(\xi)=\int_Ee(\xi\alpha(y))\,dy`$. Then
```math
\iint_{ℝ\times E}|K_n|^2\,dx\,dy=\frac1{4C^2}\iint_{[-C,C]^2}e(\theta_n(c-c')s_n)\Big[\int\widehat{\Phi_{c,c'}}(\xi)\,\widehat{\Psi_{c,c'}}(-\xi)\,\nu(\xi)\,d\xi\Big]dc\,dc' .
```
By (R), ν(ξ) → 0 as |ξ| → ∞. For R > 0 the inner integral is in absolute value at most
```math
\sup_{|\xi|\ge R}|\nu(\xi)|\,\|\Phi_{c,c'}\|\,\|\Psi_{c,c'}\|+|E|\int_{|\xi|\le R}|\widehat{\Phi_{c,c'}}(\xi)|\,|\widehat{\Psi_{c,c'}}(-\xi)|\,d\xi .
```
**Because f and h are bounded**, the norms $`\|\Phi_{c,c'}\|`$, $`\|\Psi_{c,c'}\|`$ are at most a constant C<sub>1</sub> that depends only on f and h. Let f be orthogonal to 𝒦<sub>s</sub>. We have $`|\widehat{\Psi_{c,c'}}|\le\|h_n\|^2`$ and $`|\widehat{\Phi_{c,c'}}(\xi)|=|\langle f_{n,c},e(\xi\,\cdot)f_{n,c'}\rangle|`$. Given ε > 0, choose C as in Lemma 3.3. By (3.6), applied for each ξ with $`v_{c'}=e(\xi\,\cdot)f_{n,c'}`$,
```math
\iint_{ℝ\times E}|K_n|^2\,dx\,dy\le C_1^2\sup_{|\xi|\ge R}|\nu(\xi)|+2R\,|E|\,\|h_n\|^2\,\varepsilon^{1/2}\|f_n\|\qquad\text{for most }n .
```
Choose first R, then ε, then C. It follows that $`\Lambda(f,g,h)=0`$. If h is orthogonal to 𝒦<sub>s</sub>, exchange the roles of f and h.

(iii) It is enough to show $`\Lambda(f,g,h)=\Lambda(f,P_tg,h)`$ for f ∈ 𝒦<sub>s</sub>; then (ii), applied with t instead of s to $`P_tg\in𝒦_t`$, gives the assertion. So let $`f\inℬ\capℋ_{s,\theta}`$, $`g\inℬ\cap𝒦_t^\perp`$, h ∈ ℬ; we show $`\Lambda(f,g,h)=0`$. Let C > 0 and |c| ≤ C. The substitution $`y\mapsto y+ct_n`$ gives
```math
\Lambda_0(f_n,g_n,h_n)=\iint f_n(x+\alpha(y+ct_n))\,g_n(x+y+ct_n)\,h_n(x)\,1_E(y+ct_n)\,dx\,dy .
```
We may insert the factor 1<sub>E</sub>(y): by (1.1) the error is at most $`\|1_E(1-1_E(\cdot-ct_n))\|_{L^2}\|f_n\|\,\|g_n\|\,\|h_n\|`$, which tends to 0 along 𝒰, uniformly for |c| ≤ C. If y and y+ct<sub>n</sub> are in E, then $`r_n(y,c)=\alpha(y+ct_n)-\alpha(y)`$ satisfies, by (1.2),
```math
|r_n(y,c)|\le C_0C^2t_n^2=C_0C^2s_n .
```
**This is the point where α′ = 0 on E is used in an essential way.** By (3.2) for f we may replace $`f_n(x+\alpha(y)+r_n(y,c))`$ by $`e(\theta_nr_n(y,c))f_n(x+\alpha(y))`$: the error is at most $`|E|\sup|g_n|\,\|h_n\|`$ times the supremum in (3.2), with C<sub>0</sub>C<sup>2</sup> instead of C, and it tends to 0 along 𝒰, uniformly for |c| ≤ C. Averaging over c we obtain
```math
\Lambda(f,g,h)=\lim_{𝒰}\iint_{ℝ\times E}f_n(x+\alpha(y))\,h_n(x)\,K_n(x,y)\,dx\,dy,\qquad K_n(x,y)=\frac1{2C}\int_{-C}^{C}b_n(y,c)\,g_n(x+y+ct_n)\,dc,
```
with $`b_n(y,c)=e(\theta_nr_n(y,c))1_E(y+ct_n)`$ for y ∈ E, so |b<sub>n</sub>| ≤ 1. As f is bounded, Cauchy–Schwarz gives $`|\Lambda(f,g,h)|^2\le\sup|f_n|^2\,|E|\,\|h\|^2\lim_{𝒰}\iint_{ℝ\times E}|K_n|^2\,dx\,dy`$. For each y ∈ E
```math
\int_{ℝ}|K_n(x,y)|^2\,dx\le\frac1{4C^2}\iint_{[-C,C]^2}\Big|\int g_n(x+ct_n)\overline{g_n(x+c't_n)}\,dx\Big|\,dc\,dc' .
```
Given ε > 0, choose C as in Lemma 3.3 for g and the infinitesimal t. By (3.6) the right side is at most $`\varepsilon^{1/2}\|g_n\|`$ for most n. Hence $`\Lambda(f,g,h)=0`$. □

## 4. Extremizers

### 4.1 Standard functions with arbitrary modulations

Let 𝒦<sub>st</sub> be the closed linear span in ℋ of all elements 𝖬<sub>θ</sub> φ, θ ∈ ℝ<sup>\*</sup>, φ ∈ L<sup>2</sup>(ℝ). If r ≈ 0, then 𝖴<sub>r</sub> φ = φ and $`𝖴_r𝖬_\theta\varphi=e(\theta r)𝖬_\theta\varphi`$. So Lemma 3.1(b) gives
```math
(4.1)\qquad 𝒦_{\mathrm{st}}\subset𝒦_s\qquad\text{for every positive infinitesimal }s .
```
If θ−θ′ is finite, then $`𝖬_\theta L^2(ℝ)=𝖬_{\theta'}L^2(ℝ)`$, since $`e((\theta_n-\theta'_n)x)\varphi(x)\to e(\mathrm{st}(\theta-\theta')x)\varphi(x)`$ in L<sup>2</sup>(ℝ) along 𝒰. If θ−θ′ is infinite, then $`𝖬_\theta L^2(ℝ)`$ and $`𝖬_{\theta'}L^2(ℝ)`$ are orthogonal by the Riemann–Lebesgue lemma. So 𝒦<sub>st</sub> is the orthogonal sum of the closed spaces $`𝖬_\theta L^2(ℝ)`$, where θ runs through representatives of the classes of ℝ<sup>\*</sup> modulo the finite elements. 𝒦<sub>st</sub> is invariant under multiplication by functions in L<sup>∞</sup>(ℝ); so the orthogonal projection onto 𝒦<sub>st</sub> commutes with these multiplications and maps ℋ<sub>M</sub> to ℋ<sub>M</sub>.

**Lemma 4.1.**

(a) If θ ∈ ℝ<sup>\*</sup> is infinite and one of the three elements f, g, h ∈ ℋ is in $`𝖬_\theta L^2(ℝ)`$, then $`\Lambda(f,g,h)=0`$.

(b) If φ ∈ L<sup>2</sup>(ℝ), and g ∈ ℋ is orthogonal to L<sup>2</sup>(ℝ), then $`\Lambda(\varphi,g,h)=0`$ for all h ∈ ℋ.

*Proof.* (a) If $`f,g,h\in L^2(ℝ)`$ and one of $`\widehat f,\widehat g,\widehat h`$ is integrable, then Fourier inversion and Parseval's formula give
```math
(4.2)\qquad \Lambda_0(f,g,h)=\iint\widehat f(\xi)\,\widehat g(\eta)\,\widehat h(-\xi-\eta)\,m(\xi,\eta)\,d\xi\,d\eta,\qquad m(\xi,\eta)=\int_Ee(\xi\alpha(y)+\eta y)\,dy .
```
If for instance f̂ is integrable, the integral converges absolutely and is at most $`\|\widehat f\|_1\|g\|\,\|h\|\sup|m|`$, where the supremum is taken over the support of the integrand; the other two cases are similar. By continuity we may assume that the distinguished element is 𝖬<sub>θ</sub> φ with $`\widehat\varphi\in C_c(ℝ)`$, φ̂(ξ) = 0 for |ξ| > R<sub>0</sub>, and that the other two are in ℬ. (Approximating φ in L<sup>2</sup>(ℝ) by bounded functions with compact support and using (1.1), one sees that Λ is still the limit along 𝒰 of the values of Λ<sub>0</sub>, with $`e(\theta_nx)\varphi(x)`$ as the distinguished function.) The Fourier transform of $`e(\theta_nx)\varphi(x)`$ vanishes outside $`[\theta_n-R_0,\theta_n+R_0]`$. So on the support of the integrand in (4.2) one of the numbers |ξ−θ<sub>n</sub>|, |η−θ<sub>n</sub>|, $`|\xi+\eta+\theta_n|`$ is at most R<sub>0</sub>, hence $`|\xi|+|\eta|\ge|\theta_n|-R_0`$. By (R) with ψ = 1 the supremum of |m| over this set tends to 0 along 𝒰.

(b) By continuity we may assume that φ is bounded with compact support and that h ∈ ℬ. Let g<sup>(k)</sup> ∈ ℬ, g<sup>(k)</sup> → g in ℋ, and let u<sup>(k)</sup> be the weak limit of g<sup>(k)</sup><sub>n</sub> in L<sup>2</sup>(ℝ) along 𝒰. This is the orthogonal projection of g<sup>(k)</sup> to L<sup>2</sup>(ℝ), it is a bounded function with compact support, and u<sup>(k)</sup> → 0 in L<sup>2</sup>(ℝ), since the projection of g is 0. So $`g^{(k)}-u^{(k)}\to g`$, and we may assume that g ∈ ℬ and g<sub>n</sub> → 0 weakly along 𝒰. Then
```math
\Lambda_0(\varphi,g_n,h_n)=\int h_n(x)\Big[\int k(x,v)g_n(v)\,dv\Big]dx,\qquad k(x,v)=\varphi(x+\alpha(v-x))1_E(v-x) .
```
Only values of (x,v) in a fixed compact set are relevant, and k is bounded. So k, restricted to this set, defines a Hilbert–Schmidt operator, the functions $`\int k(\cdot,v)g_n(v)\,dv`$ tend to 0 in L<sup>2</sup> along 𝒰, and $`\Lambda(\varphi,g,h)=0`$. □

### 4.2 Truncation

**Lemma 4.2.** Let $`(f_n),(g_n),(h_n)`$ be bounded sequences in L<sup>2</sup>(ℝ) whose members vanish outside [−M,M]. For L ≥ 1 let $`f^L=(f_n1_{\{|f_n|\le L\}})_n\inℬ_M`$. Then $`f^\flat=\lim_{L\to\infty}f^L`$ exists in ℋ<sub>M</sub>, and $`\|f^\flat\|\le\lim_{𝒰}\|f_n\|`$. With g<sup>♭</sup>, h<sup>♭</sup> defined in the same way,
```math
(4.3)\qquad \lim_{𝒰}\Lambda_0(f_n,g_n,h_n)=\Lambda(f^\flat,g^\flat,h^\flat) .
```
If φ is a bounded function with compact support and θ ∈ ℝ<sup>\*</sup>, then
```math
(4.4)\qquad \langle f^\flat,𝖬_\theta\varphi\rangle=\lim_{𝒰}\int f_n(x)\,e(-\theta_nx)\,\overline{\varphi(x)}\,dx .
```

*Proof.* We may assume that all norms are at most 1. For L < L′ the functions $`f_n1_{\{|f_n|\le L\}}`$ and $`f_n1_{\{L<|f_n|\le L'\}}`$ have disjoint supports, so $`\|f^{L'}-f^L\|^2=\|f^{L'}\|^2-\|f^L\|^2`$. Since ‖f<sup>L</sup>‖ is monotone in L and bounded, (f<sup>L</sup>) is a Cauchy family. We have $`\|f_n1_{\{|f_n|>L\}}\|_{L^1}\le1/L`$. This gives (4.4).

Let f, g, h be functions in the unit ball of L<sup>2</sup>(ℝ) that vanish outside [−M,M]. With v = x+y, Cauchy–Schwarz in y and (1.3),
```math
(4.5)\qquad |\Lambda_0(f,g,h)|\le\int|g(v)|\int_E|f(v-y+\alpha(y))|\,|h(v-y)|\,dy\,dv\le\|g\|_1 .
```
If moreover |g| ≤ L, then with $`\nu(\xi)=\int_Ee(\xi\alpha(y))\,dy`$ we have for every R > 0
```math
(4.6)\qquad |\Lambda_0(f,g,h)|\le L\iint_{ℝ\times E}|f(x+\alpha(y))|\,|h(x)|\,dx\,dy=L\int\widehat{|f|}(\xi)\,\widehat{|h|}(-\xi)\,\nu(\xi)\,d\xi\le L\Big(\sup_{|\xi|\ge R}|\nu(\xi)|+2R|E|\,\|f\|_1\|h\|_1\Big).
```
Here ν(ξ) → 0 as |ξ| → ∞ by (R), and $`\|f\|_1,\|h\|_1\le(2M)^{1/2}`$. Given ε > 0 we choose L with 1/L ≤ ε, then R with $`L\sup_{|\xi|\ge R}|\nu(\xi)|\le\varepsilon`$, and then L<sub>0</sub> ≥ L such that $`2LR|E|(2M)^{1/2}/L_0\le\varepsilon`$. By (4.5), replacing g<sub>n</sub> by $`g_n1_{\{|g_n|\le L\}}`$ changes $`\Lambda_0(f_n,g_n,h_n)`$ by at most ε. By (4.6), replacing after that f<sub>n</sub> by $`f_n1_{\{|f_n|\le L'\}}`$ and then h<sub>n</sub> by $`h_n1_{\{|h_n|\le L'\}}`$, L′ ≥ L<sub>0</sub>, changes the value by at most 4ε in all. So $`|\lim_{𝒰}\Lambda_0(f_n,g_n,h_n)-\Lambda(f^{L'},g^L,h^{L'})|\le5\varepsilon`$ for all L ≥ 1/ε and $`L'\ge L_0(\varepsilon,L)`$. Let L′ → ∞, then L → ∞, then ε → 0. □

### 4.3 Existence of an extremizer

**From now on we suppose, for a contradiction, that Theorem 1' is false, i.e. that 1<sub>E</sub> is not good.** We fix M as in Lemma 1.2. Let m<sub>\*</sub> be the supremum of $`|\Lambda(f,g,h)|`$ over all $`f,g,h\inℋ_M`$ with $`\|f\|,\|g\|,\|h\|\le1`$ and f⊥𝒦<sub>st</sub>.

**Lemma 4.3.** We have 0 < m<sub>\*</sub> < ∞, and there are $`f,g,h\inℋ_M`$ with $`\|f\|=\|g\|=\|h\|=1`$, f⊥𝒦<sub>st</sub> and $`|\Lambda(f,g,h)|=m_*`$.

*Proof.* Clearly $`m_*\le|E|^{1/2}`$. Let $`f_n,g_n,h_n`$ be as in Lemma 1.2, and f = f<sup>♭</sup>, g = g<sup>♭</sup>, h = h<sup>♭</sup> as in Lemma 4.2. By (4.3), $`|\Lambda(f,g,h)|\ge\delta_1`$, and by (4.4) with θ = 0, f⊥L<sup>2</sup>(ℝ) or g⊥L<sup>2</sup>(ℝ).

Suppose first that f⊥L<sup>2</sup>(ℝ). Let f<sub>1</sub> be the orthogonal projection of f to 𝒦<sub>st</sub>. Its components lie in spaces $`𝖬_\theta L^2(ℝ)`$ with infinite θ. By Lemma 4.1(a), $`\Lambda(f_1,g,h)=0`$, so $`|\Lambda(f-f_1,g,h)|\ge\delta_1`$, and $`f-f_1\perp𝒦_{\mathrm{st}}`$. Now suppose that g⊥L<sup>2</sup>(ℝ), and let g<sub>1</sub> be the projection of g to 𝒦<sub>st</sub>, $`g_2=g-g_1`$. In the same way $`\Lambda(f,g_1,h)=0`$, so $`|\Lambda(f,g_2,h)|\ge\delta_1`$, and $`g_2\perp𝒦_{\mathrm{st}}`$. Let f<sub>1</sub> be the projection of f to 𝒦<sub>st</sub>. Its component in L<sup>2</sup>(ℝ) contributes 0 to $`\Lambda(f_1,g_2,h)`$ by Lemma 4.1(b), the other components contribute 0 by Lemma 4.1(a). So $`|\Lambda(f-f_1,g_2,h)|\ge\delta_1`$. In both cases $`m_*\ge\delta_1>0`$.

For k = 1, 2, … let $`f^{(k)},g^{(k)},h^{(k)}`$ be admissible in the definition of m<sub>\*</sub> with $`|\Lambda(f^{(k)},g^{(k)},h^{(k)})|\ge m_*-1/k`$. Choose $`F^{(k)},G^{(k)},H^{(k)}\inℬ_M`$ at distance at most 1/k from $`f^{(k)},g^{(k)},h^{(k)}`$ in ℋ. For all θ ∈ ℝ<sup>\*</sup> we have $`|\lim_{𝒰}\widehat{F^{(k)}_n}(\theta_n)|=|\langle F^{(k)},𝖬_\theta1_{[-M,M]}\rangle|\le(2M)^{1/2}/k`$, because $`f^{(k)}\perp𝒦_{\mathrm{st}}`$. Choosing θ<sub>n</sub> such that $`|\widehat{F^{(k)}_n}(\theta_n)|`$ is at least half of the supremum of $`|\widehat{F_n^{(k)}}|`$, we see that $`\lim_{𝒰}\sup_{\xi\inℝ}|\widehat{F^{(k)}_n}(\xi)|\le2(2M)^{1/2}/k`$. So there are a sequence ε<sub>k</sub> decreasing to 0 and sets $`V_1\supset V_2\supset\dots`$ in 𝒰 with empty intersection such that for n ∈ V<sub>k</sub>
```math
\|F_n^{(k)}\|,\|G_n^{(k)}\|,\|H_n^{(k)}\|\le1+\varepsilon_k,\qquad\sup_\xi|\widehat{F_n^{(k)}}(\xi)|\le\varepsilon_k,\qquad|\Lambda_0(F_n^{(k)},G_n^{(k)},H_n^{(k)})|\ge m_*-\varepsilon_k .
```
For $`n\in V_k\setminus V_{k+1}`$ put $`f_n=F_n^{(k)}`$, $`g_n=G_n^{(k)}`$, $`h_n=H_n^{(k)}`$, and for n ∉ V<sub>1</sub> let $`f_n=g_n=h_n=0`$. These sequences are bounded in L<sup>2</sup>(ℝ) (but perhaps not uniformly bounded). We have $`\lim_{𝒰}\|f_n\|\le1`$, the same for g<sub>n</sub> and h<sub>n</sub>, $`\lim_{𝒰}\sup_\xi|\widehat{f_n}(\xi)|=0`$, and $`\lim_{𝒰}|\Lambda_0(f_n,g_n,h_n)|\ge m_*`$. We apply Lemma 4.2. The elements $`f^\flat,g^\flat,h^\flat`$ of ℋ<sub>M</sub> have norm at most 1, and $`|\Lambda(f^\flat,g^\flat,h^\flat)|\ge m_*`$. For $`\varphi\in C_c^\infty(ℝ)`$ and θ ∈ ℝ<sup>\*</sup> the integral in (4.4) equals $`\int\widehat{f_n}(\xi)\overline{\widehat\varphi(\xi-\theta_n)}\,d\xi`$, whose absolute value is at most $`\sup|\widehat{f_n}|\,\|\widehat\varphi\|_1`$. So $`f^\flat\perp𝖬_\theta\varphi`$. Hence $`f^\flat\perp𝒦_{\mathrm{st}}`$, and $`(f^\flat,g^\flat,h^\flat)`$ is an extremal triple. Its elements have norm 1; otherwise we could increase |Λ| by dividing by the norms. □

**From now on f, g, h denote a fixed triple as in Lemma 4.3.**

### 4.4 A dichotomy

**Lemma 4.4.** For every positive infinitesimal s, either f, g, h are all in 𝒦<sub>s</sub>, or f, g, h are all orthogonal to 𝒦<sub>s</sub>.

*Proof.* Let $`f_1=P_sf`$, $`f_2=f-f_1`$, and define g<sub>i</sub>, h<sub>i</sub> in the same way. We claim
```math
(4.7)\qquad \Lambda(f,g,h)=\Lambda(f_1,g_1,h_1)+\Lambda(f_2,g_2,h_2) .
```
Expand Λ(f,g,h) in eight terms. By Lemma 3.4(i), $`\Lambda(f_i,g_j,h_1)=\Lambda(P_sf_i,P_sg_j,h_1)=0`$ unless i = j = 1. By Lemma 3.4(ii), $`\Lambda(f_i,g_1,h_2)=\Lambda(P_sf_i,g_1,P_sh_2)=0`$. Let $`t=s^{1/2}`$. As s ≤ t, (3.3) shows $`𝒦_t\subset𝒦_s`$, so $`g_2\perp𝒦_t`$; by Lemma 3.4(iii), $`\Lambda(f_1,g_2,h_2)=\Lambda(P_tf_1,P_tg_2,P_th_2)=0`$. This proves (4.7).

The elements f<sub>1</sub>, f<sub>2</sub> are in ℋ<sub>M</sub> and orthogonal to 𝒦<sub>st</sub>: f<sub>2</sub> is orthogonal to $`𝒦_s\supset𝒦_{\mathrm{st}}`$, and $`f_1=f-f_2`$. So $`|\Lambda(f_i,g_i,h_i)|\le m_*\|f_i\|\,\|g_i\|\,\|h_i\|`$, and (4.7) gives
```math
1\le\|f_1\|\,\|g_1\|\,\|h_1\|+\|f_2\|\,\|g_2\|\,\|h_2\| .
```
Since $`\|f_1\|^2+\|f_2\|^2=1`$, and the same holds for g and h, the right side is at most $`\max(\|h_1\|,\|h_2\|)`$ by Cauchy–Schwarz. So h<sub>1</sub> = 0 or h<sub>2</sub> = 0. If h<sub>2</sub> = 0, then $`\|f_1\|\,\|g_1\|\ge1`$, so $`f_2=g_2=0`$. If h<sub>1</sub> = 0, then in the same way $`f_1=g_1=0`$. □

### 4.5 The scales of an extremizer

For a positive infinitesimal s let $`\omega(s)=\max_{\xi\in\Xi_s}\|P_{s,\xi}f\|`$; the maximum exists, since $`\sum_\xi\|P_{s,\xi}f\|^2\le1`$.

**Proposition 4.5.** There are positive infinitesimals $`s_1\le s_2\le s_3\le\dots`$ such that $`f,g,h\in𝒦_{s_j}`$ for all j, and ω(s<sub>j</sub>) → 0 as j → ∞.

*Proof.* Let I be the set of all positive infinitesimals s with f ∈ 𝒦<sub>s</sub>. By Lemma 4.4, g, h ∈ 𝒦<sub>s</sub> for all s ∈ I.

(1) *I is not empty.* Let $`f^{(k)}\inℬ_M`$, f<sup>(k)</sup> → f in ℋ. For all k, n choose $`s_n^{(k)}\in(0,1/n)`$ such that $`\|f_n^{(k)}(\cdot+r)-f_n^{(k)}\|\le1/n`$ for $`|r|\le ns_n^{(k)}`$, and let $`s_n=\min(s_n^{(1)},\dots,s_n^{(n)})`$. If r ∈ I<sub>s</sub>, then for each fixed k we have $`|r_n|\le ns_n^{(k)}`$ for most n, so $`𝖴_rf^{(k)}=f^{(k)}`$. By Lemma 3.1(b), $`f^{(k)}\inℋ_{s,0}`$ for all k. So $`f\inℋ_{s,0}\subset𝒦_s`$.

(2) *If s ∈ I, then $`s^{1/2}\in I`$.* Let $`t=s^{1/2}`$. By Lemma 3.4(iii), $`0\ne\Lambda(f,g,h)=\Lambda(P_tf,P_tg,P_th)`$. So P<sub>t</sub> f ≠ 0, and f ∈ 𝒦<sub>t</sub> by Lemma 4.4.

(3) *$`\inf_{s\in I}\omega(s)=0`$.* Suppose that ω(s) ≥ c > 0 for all s ∈ I. Choose f′ ∈ ℬ<sub>M</sub> with $`\|f'-f\|\le c/10`$, and let for real t > 0
```math
W_n(t)=\sup_{\theta\inℝ}\int_{|\xi-\theta|\le1/t}|\widehat{f'_n}(\xi)|^2\,d\xi,
```
a non-increasing function of t. Let s ∈ I. There is ξ ∈ Ξ<sub>s</sub> with $`\|P_{s,\xi}f'\|\ge c-c/10`$, so by (3.1) $`\lim_{𝒰}W_n(s_n)\ge(0.9c)^2>c^2/2`$. Let t<sub>n</sub> be the supremum of all t ∈ (0,1] with $`W_n(t)\ge c^2/2`$ (and t<sub>n</sub> = 1 if there is no such t), and $`t=(t_n)\inℝ^*`$. Then
```math
(4.8)\qquad s\le t\qquad\text{for all }s\in I .
```
By (1) there are such t for most n, and then $`W_n(t_n/2)\ge c^2/2`$ by monotonicity. So for most n there is a real number θ<sub>n</sub> with $`\int_{|\xi-\theta_n|\le2/t_n}|\widehat{f'_n}(\xi)|^2d\xi\ge c^2/3`$.

*Case 1: t is not infinitesimal.* Then 2/t<sub>n</sub> ≤ R for most n with some real R. The functions $`u_n(x)=e(-\theta_nx)f'_n(x)`$ form a bounded sequence in L<sup>2</sup>(ℝ) and vanish outside [−M,M]. Let u be the weak limit of u<sub>n</sub> along 𝒰. The functions $`\widehat{u_n}`$ are uniformly bounded and uniformly Lipschitz continuous, so $`\widehat{u_n}\to\widehat u`$ along 𝒰 uniformly on [−R,R], and $`\|u\|^2\ge\int_{|\xi|\le R}|\widehat u|^2=\lim_{𝒰}\int_{|\xi|\le R}|\widehat{u_n}|^2\ge c^2/3`$. On the other hand $`\langle f',𝖬_\theta u\rangle=\lim_{𝒰}\int u_n\overline u=\|u\|^2`$, and $`\langle f,𝖬_\theta u\rangle=0`$ because f⊥𝒦<sub>st</sub>. So $`\|u\|^2=\langle f'-f,𝖬_\theta u\rangle\le\frac c{10}\|u\|`$, i.e. ‖u‖ ≤ c/10. This contradicts $`\|u\|\ge c/\sqrt3`$.

*Case 2: t is infinitesimal.* Then for every real κ > 0 we have $`2/t_n\le\kappa/t_n^2`$ for most n. So (3.1) for the infinitesimal t<sup>2</sup> gives $`\|P_{t^2,\theta}f'\|^2\ge c^2/3`$, and $`\|P_{t^2,\theta}f\|\ge c/\sqrt3-c/10>0`$. By Lemma 4.4, $`f\in𝒦_{t^2}`$, i.e. t<sup>2</sup> ∈ I. By (2), t ∈ I, and again by (2), $`t^{1/2}\in I`$. Now (4.8) gives $`t^{1/2}\le t`$, which is impossible for a positive infinitesimal t.

This proves (3). By (3) there are s′<sub>j</sub> ∈ I with $`\omega(s'_j)\le1/j`$. Let $`s_j=\max(s'_1,\dots,s'_j)`$. As ℝ<sup>\*</sup> is totally ordered, s<sub>j</sub> is one of the s′<sub>i</sub>, so s<sub>j</sub> ∈ I. If s′ ≤ s, then $`ℋ_{s,\theta}\subsetℋ_{s',\theta}`$ by (3.3), hence $`\|P_{s,\theta}f\|\le\|P_{s',\theta}f\|`$ for all θ. So $`\omega(s_j)\le\omega(s'_j)\le1/j`$. □

*Remark.* Step (2) is where the second order contact (1.2) enters: an extremizer that is almost periodic at the scale s is almost periodic at the much larger scale s<sup>1/2</sup>. By (3) this excludes that single frequencies carry a fixed proportion of the mass at all scales in I. What remains is the case in which the almost periodic structure is present at a whole sequence of scales, but without atoms in the limit. It is excluded in Sections 5–8.

## 5. Frequencies as measures

We keep the triple (f,g,h) of Lemma 4.3 and the infinitesimals $`s_1\le s_2\le\dots`$ of Proposition 4.5. We write $`f_\xi^{(j)}=P_{s_j,\xi}f`$ for $`\xi\in\Xi_{s_j}`$, and define $`g_\xi^{(j)},h_\xi^{(j)}`$ in the same way.

### 5.1 The groups Γ<sub>j</sub>

Let i ≥ j. As s<sub>j</sub> ≤ s<sub>i</sub>, θs<sub>i</sub> ≈ 0 implies θs<sub>j</sub> ≈ 0. So there is a natural homomorphism $`\Xi_{s_i}\to\Xi_{s_j}`$, and by (3.3) $`ℋ_{s_i,\xi'}\subsetℋ_{s_j,\xi}`$ if ξ is the image of ξ′. For each i only countably many of the elements $`f_\xi^{(i)},g_\xi^{(i)},h_\xi^{(i)}`$ are not 0. Let Γ<sub>j</sub> be the subgroup of $`\Xi_{s_j}`$ generated by the images in $`\Xi_{s_j}`$ of all those $`\xi\in\Xi_{s_i}`$, i ≥ j, for which $`f_\xi^{(i)},g_\xi^{(i)},h_\xi^{(i)}`$ are not all 0. **Γ<sub>j</sub> is a countable torsion free group**, and the natural homomorphism maps Γ<sub>j+1</sub> into Γ<sub>j</sub>; let $`\pi_j:\Gamma_{j+1}\to\Gamma_j`$ be its restriction. As $`f\in𝒦_{s_j}`$ for all j,
```math
(5.1)\qquad f=\sum_{\xi\in\Gamma_j}f_\xi^{(j)},\qquad f_\xi^{(j)}=\sum_{\xi'\in\Gamma_{j+1},\ \pi_j(\xi')=\xi}f_{\xi'}^{(j+1)}\quad(\xi\in\Gamma_j),
```
with convergence in ℋ, and the same is true for g and h. By Lemma 3.1(d)
```math
(5.2)\qquad [f_\xi^{(j)},f_\eta^{(j)}]=0\quad\text{for }\xi\ne\eta\text{ in }\Gamma_j,
```
and similarly for g and h.

Let $`\Xi=\varprojlim\Gamma_j`$ be the inverse limit with respect to the homomorphisms π<sub>j</sub>, a closed subgroup of ∏Γ<sub>j</sub> (each Γ<sub>j</sub> with the discrete topology), hence a Polish group. Let $`p_j:\Xi\to\Gamma_j`$ be the coordinate maps. The sets $`p_j^{-1}(\xi)`$, ξ ∈ Γ<sub>j</sub>, are called cells of level j, the sets $`p_j^{-1}(\xi)\times p_j^{-1}(\eta)\subset\Xi^2`$ boxes of level j.

### 5.2 The measures a<sub>x</sub>, b<sub>x</sub>, c<sub>x</sub>

By (5.1), (5.2) and the continuity of [·,·] we have in L<sup>1</sup>(ℝ)
```math
[f,f]=\sum_{\xi\in\Gamma_j}[f_\xi^{(j)},f_\xi^{(j)}],\qquad[f_\xi^{(j)},f_\xi^{(j)}]=\sum_{\pi_j(\xi')=\xi}[f_{\xi'}^{(j+1)},f_{\xi'}^{(j+1)}] .
```
All these functions are nonnegative. We choose representatives a<sub>ξ</sub><sup>(j)</sup> of $`[f_\xi^{(j)},f_\xi^{(j)}]`$. Since there are only countably many of them, the two formulas hold pointwise and with finite values for all x outside a null set. For these x, Kolmogorov's extension theorem (for countable discrete spaces) gives a unique finite Borel measure a<sub>x</sub> on Ξ with
```math
(5.3)\qquad a_x(p_j^{-1}(\xi))=a_\xi^{(j)}(x)\qquad\text{for all }j\text{ and }\xi\in\Gamma_j,
```
and $`a_x(\Xi)=[f,f](x)`$. For x in the null set we put a<sub>x</sub> = 0. The function x ↦ a<sub>x</sub>(B) is measurable for every Borel set B ⊂ Ξ: this is true for cells, and the general case follows from the monotone class theorem. In the same way we define $`b_x,b_\xi^{(j)}`$ with g, and $`c_x,c_\xi^{(j)}`$ with h.

### 5.3 The densities λ<sub>ξ,η</sub>

For ξ, η ∈ Γ<sub>j</sub> let $`\lambda_{\xi,\eta}^{(j)}=\lambda_{f_\xi^{(j)},g_\eta^{(j)},h}\in L^1(ℝ\times E)`$; see (2.3).

**Lemma 5.1.**

(a) With ζ = −ξ−η we have in L<sup>1</sup>(ℝ×E)
```math
\lambda_{\xi,\eta}^{(j)}=\lambda_{f_\xi^{(j)},g_\eta^{(j)},h_\zeta^{(j)}}=\lambda_{f,g_\eta^{(j)},h_\zeta^{(j)}}=\lambda_{f_\xi^{(j)},g,h_\zeta^{(j)}} .
```

(b) If finite sets A<sub>k</sub> and B<sub>k</sub> increase to Γ<sub>j</sub>, then $`\sum_{\xi\in A_k,\eta\in B_k}\lambda_{\xi,\eta}^{(j)}\to\lambda_{f,g,h}`$ in L<sup>1</sup>(ℝ×E). If finite sets A<sub>k</sub> and B<sub>k</sub> increase to Γ<sub>j+1</sub>, then for ξ, η ∈ Γ<sub>j</sub> the sums of $`\lambda_{\xi',\eta'}^{(j+1)}`$ over all ξ′ ∈ A<sub>k</sub>, η′ ∈ B<sub>k</sub> with $`\pi_j(\xi')=\xi`$, $`\pi_j(\eta')=\eta`$ converge to $`\lambda_{\xi,\eta}^{(j)}`$ in L<sup>1</sup>(ℝ×E).

(c) For almost all $`(x,y)\inℝ\times E`$ the following is true, with u = x+α(y) and v = x+y: for all j and all functions $`\sigma:\Gamma_j^2\toℂ`$ with finite support
```math
\begin{aligned} (5.4)\quad&\Big|\sum_{\xi,\eta}\sigma(\xi,\eta)\lambda_{\xi,\eta}^{(j)}(x,y)\Big|^2\le[h,h](x)\sum_{\xi,\eta}|\sigma(\xi,\eta)|^2\,a_\xi^{(j)}(u)\,b_\eta^{(j)}(v),\\ (5.5)\quad&\Big|\sum_{\xi,\eta}\sigma(\xi,\eta)\lambda_{\xi,\eta}^{(j)}(x,y)\Big|^2\le[f,f](u)\sum_{\xi,\eta}|\sigma(\xi,\eta)|^2\,b_\eta^{(j)}(v)\,c_{-\xi-\eta}^{(j)}(x),\\ (5.6)\quad&\Big|\sum_{\xi,\eta}\sigma(\xi,\eta)\lambda_{\xi,\eta}^{(j)}(x,y)\Big|^2\le[g,g](v)\sum_{\xi,\eta}|\sigma(\xi,\eta)|^2\,a_\xi^{(j)}(u)\,c_{-\xi-\eta}^{(j)}(x) . \end{aligned}
```

*Proof.* (a) Let $`f'\inℋ_{s_j,\xi}`$, $`g'\inℋ_{s_j,\eta}`$, $`h'\inℋ_{s_j,\zeta'}`$ with $`\xi+\eta+\zeta'\ne0`$ in $`\Xi_{s_j}`$. Let θ be a sum of representatives of ξ, η, ζ′. As in the proof of Lemma 3.1(d) there is $`r\in I_{s_j}`$ with e(θr) = −1. As r is infinitesimal, Lemma 2.2 gives for all $`\psi\in L^\infty(ℝ\times E)`$
```math
\Lambda_\psi(f',g',h')=\Lambda_\psi(𝖴_rf',𝖴_rg',𝖴_rh')=e(\theta r)\Lambda_\psi(f',g',h')=-\Lambda_\psi(f',g',h') .
```
So $`\lambda_{f',g',h'}=0`$. By (5.1) and the continuity of λ, (a) follows. (b) follows from (5.1), since λ is trilinear and continuous: the first sum is $`\lambda_{f',g',h}`$ with $`f'=\sum_{\xi\in A_k}f_\xi^{(j)}`$ and $`g'=\sum_{\eta\in B_k}g_\eta^{(j)}`$, and similarly for the second assertion.

(c) Fix j and σ; we omit the index j. We prove (5.4). Choose $`F^k,G^k,H^k\inℬ_M`$ converging in ℋ to f, g, h as k → ∞. By Lemma 3.1(c) the elements $`F_\xi^k=P_{s_j,\xi}F^k`$ and $`G_\eta^k=P_{s_j,\eta}G^k`$ are in ℬ<sub>M</sub>, and they converge to f<sub>ξ</sub> and g<sub>η</sub>. Let $`\psi\in L^\infty(ℝ\times E)`$ have compact support. By Cauchy–Schwarz
```math
\Big|\iint\psi\sum\sigma(\xi,\eta)\lambda_{F_\xi^k,G_\eta^k,H^k}\,dx\,dy\Big|^2\le\lim_{𝒰}\iint|\psi|\,|H_n^k(x)|^2\,dx\,dy\ \cdot\ \lim_{𝒰}\iint|\psi|\,\Big|\sum\sigma(\xi,\eta)F_{\xi,n}^k(x+\alpha(y))G_{\eta,n}^k(x+y)\Big|^2dx\,dy .
```
The first limit is $`\iint|\psi|\,[H^k,H^k](x)\,dx\,dy`$. In the second we expand the square and apply Lemma 2.3(a). Since $`[F_\xi^k,F_{\xi'}^k]=0`$ for ξ ≠ ξ′ and $`[G_\eta^k,G_{\eta'}^k]=0`$ for η ≠ η′ (Lemma 3.1(d)), the second limit is
```math
\iint|\psi(x,y)|\sum|\sigma(\xi,\eta)|^2\,[F_\xi^k,F_\xi^k](x+\alpha(y))\,[G_\eta^k,G_\eta^k](x+y)\,dx\,dy .
```
Take for ψ the indicator functions of (ℝ×E)∩Q, where Q is a small square with centre (x,y). By Lebesgue's differentiation theorem, for almost all $`(x,y)\inℝ\times E`$
```math
\Big|\sum\sigma(\xi,\eta)\lambda_{F_\xi^k,G_\eta^k,H^k}(x,y)\Big|^2\le[H^k,H^k](x)\sum|\sigma(\xi,\eta)|^2\,[F_\xi^k,F_\xi^k](u)\,[G_\eta^k,G_\eta^k](v) .
```
If k → ∞, then $`\lambda_{F_\xi^k,G_\eta^k,H^k}\to\lambda_{f_\xi,g_\eta,h}`$ in L<sup>1</sup>(ℝ×E), and $`[H^k,H^k]\to[h,h]`$, $`[F_\xi^k,F_\xi^k]\to a_\xi`$, $`[G_\eta^k,G_\eta^k]\to b_\eta`$ in L<sup>1</sup>(ℝ). For a subsequence we have convergence almost everywhere. The maps $`(x,y)\mapsto x+\alpha(y)`$ and $`(x,y)\mapsto x+y`$ pull back null sets to null sets. So (5.4) holds for almost all (x,y).

For (5.5) use $`\lambda_{\xi,\eta}=\lambda_{f,g_\eta,h_{-\xi-\eta}}`$, Lemma 2.3(b), and the fact that $`(\xi,\eta)\mapsto(\eta,-\xi-\eta)`$ is injective, so that only the diagonal terms survive when the square is expanded. For (5.6) use $`\lambda_{\xi,\eta}=\lambda_{f_\xi,g,h_{-\xi-\eta}}`$ and Lemma 2.3(c). Finally, there are only countably many functions σ with finite support and values in ℚ+iℚ, for all j together. So (5.4)–(5.6) hold for almost all (x,y) for all these σ, and by continuity for all σ. □

### 5.4 The complex measures λ<sub>x,y</sub>

**Lemma 5.2.** For almost all $`(x,y)\inℝ\times E`$ there is a complex Borel measure λ<sub>x,y</sub> on Ξ<sup>2</sup> such that
```math
(5.7)\qquad \lambda_{x,y}\big(p_j^{-1}(\xi)\times p_j^{-1}(\eta)\big)=\lambda_{\xi,\eta}^{(j)}(x,y)\ \text{ for all }j\text{ and }\xi,\eta\in\Gamma_j,\qquad\lambda_{x,y}(\Xi^2)=\lambda_{f,g,h}(x,y),
```
and such that the inequalities (6.1), (6.2), (6.3) of Proposition F below hold for $`\lambda=\lambda_{x,y}`$, $`a=a_{x+\alpha(y)}`$, $`b=b_{x+y}`$, c = c<sub>x</sub> and a finite number 𝖬 = 𝖬(x,y).

*Proof.* Let (x,y) be outside a suitable null set, u = x+α(y), v = x+y, a = a<sub>u</sub>, b = b<sub>v</sub>, c = c<sub>x</sub>, and $`𝖬^2=\max([f,f](u),[g,g](v),[h,h](x))`$. For A ⊂ Γ<sub>j</sub><sup>2</sup> let Ã be the union of the boxes $`p_j^{-1}(\xi)\times p_j^{-1}(\eta)`$, (ξ,η) ∈ A. If A is finite, we choose σ with |σ| = 1 on A, σ = 0 outside A, and $`\sigma(\xi,\eta)\lambda_{\xi,\eta}^{(j)}(x,y)\ge0`$. Then Lemma 5.1(c) gives
```math
(5.8)\qquad \sum_{(\xi,\eta)\in A}|\lambda_{\xi,\eta}^{(j)}(x,y)|\le𝖬\,\min\big\{(a\times b)(\widetilde A),\ (b\times c)(\sigma_2\widetilde A),\ (a\times c)(\sigma_3\widetilde A)\big\}^{1/2},
```
where $`\sigma_2(\xi,\eta)=(\eta,-\xi-\eta)`$ and $`\sigma_3(\xi,\eta)=(\xi,-\xi-\eta)`$ are homeomorphisms of Ξ<sup>2</sup>; note that σ<sub>2</sub> maps the box with the indices (ξ,η) onto the box with the indices (η,−ξ−η), and similarly for σ<sub>3</sub>. By monotone convergence (5.8) holds for all subsets A of Γ<sub>j</sub><sup>2</sup>. In particular the series $`\sum_{\Gamma_j^2}\lambda_{\xi,\eta}^{(j)}(x,y)`$ is absolutely convergent. So Lemma 5.1(b) gives, for almost all (x,y) and all j,
```math
(5.9)\qquad \lambda_{\xi,\eta}^{(j)}(x,y)=\sum_{\pi_j(\xi')=\xi,\ \pi_j(\eta')=\eta}\lambda_{\xi',\eta'}^{(j+1)}(x,y),\qquad\sum_{\xi,\eta\in\Gamma_j}\lambda_{\xi,\eta}^{(j)}(x,y)=\lambda_{f,g,h}(x,y) .
```

Let 𝖯 = a×b, a finite measure on Ξ<sup>2</sup>, and let ℱ<sub>j</sub> be the σ-algebra whose elements are the sets Ã, A ⊂ Γ<sub>j</sub><sup>2</sup>. On a box of level j with positive 𝖯-measure and indices (ξ,η) let $`X_j=\lambda_{\xi,\eta}^{(j)}(x,y)/𝖯(\text{box})`$; let X<sub>j</sub> = 0 on the boxes of 𝖯-measure 0. By (5.8) $`\lambda_{\xi,\eta}^{(j)}(x,y)=0`$ in the last case. So (5.9) shows that $`X_1,X_2,\dots`$ is a martingale with respect to 𝖯 and $`ℱ_1\subsetℱ_2\subset\dots`$, and (5.8) says
```math
\int_{\widetilde A}|X_j|\,d𝖯\le𝖬\,𝖯(\widetilde A)^{1/2}\qquad\text{for all }\widetilde A\inℱ_j .
```
For $`\widetilde A=\{|X_j|>T\}`$ we have $`𝖯(\widetilde A)\le T^{-1}\int|X_j|\,d𝖯\le T^{-1}𝖬\,𝖯(\Xi^2)^{1/2}`$. So $`\int_{\{|X_j|>T\}}|X_j|\,d𝖯`$ tends to 0 as T → ∞, uniformly in j. Hence the martingale is uniformly integrable, it converges in L<sup>1</sup>(𝖯) to a function X, and $`\lambda_{x,y}=X\,𝖯`$ satisfies (5.7).

If $`\widetilde A\inℱ_j`$, then $`\widetilde A\inℱ_i`$ for all i ≥ j, and $`|\lambda_{x,y}|(\widetilde A)=\int_{\widetilde A}|X|\,d𝖯=\lim_i\int_{\widetilde A}|X_i|\,d𝖯`$. By (5.8), applied on the levels i ≥ j, this is at most the right side of (5.8). So (6.1)–(6.3) hold for all sets in the algebra $`\bigcup_jℱ_j`$, which generates the Borel σ-algebra of Ξ<sup>2</sup>. For an arbitrary Borel set they follow by approximation with respect to the finite measure $`|\lambda_{x,y}|+a\times b+(b\times c)\circ\sigma_2+(a\times c)\circ\sigma_3`$. □

## 6. Three measures with pairwise domination have atoms

In this section $`\Gamma_1\leftarrow\Gamma_2\leftarrow\cdots`$ are countable **torsion free** abelian groups with homomorphisms $`\pi_j:\Gamma_{j+1}\to\Gamma_j`$, $`\Xi=\varprojlim\Gamma_j`$ is their inverse limit (a Polish group), $`p_j:\Xi\to\Gamma_j`$ is the coordinate map, and $`p_{j,i}:\Gamma_j\to\Gamma_i`$, j ≥ i, is the composition of the π's, so that $`p_i=p_{j,i}\circ p_j`$ on Ξ. A cell of level j is a set $`p_j^{-1}(\gamma)`$, γ ∈ Γ<sub>j</sub>.

**Proposition F.** Let a, b, c be finite Borel measures on Ξ and let λ be a complex Borel measure on Ξ<sup>2</sup>. Suppose there is 𝖬 < ∞ such that for all Borel sets A ⊂ Ξ<sup>2</sup>
```math
\begin{aligned} (6.1)\quad&|\lambda|(A)\le𝖬\,\big((a\times b)(A)\big)^{1/2},\\ (6.2)\quad&|\lambda|(A)\le𝖬\,\big((b\times c)\{(\eta,-\xi-\eta):(\xi,\eta)\in A\}\big)^{1/2},\\ (6.3)\quad&|\lambda|(A)\le𝖬\,\big((a\times c)\{(\xi,-\xi-\eta):(\xi,\eta)\in A\}\big)^{1/2}. \end{aligned}
```
Then for |λ|-almost all (ξ,η): a({ξ}) > 0, b({η}) > 0 and $`c(\{-\xi-\eta\})>0`$.

### 6.1 The facts from additive combinatorics

For finite subsets A, B of an abelian group let $`E(A,B)=|\{(\alpha,\beta,\alpha',\beta')\in A\times B\times A\times B:\alpha+\beta=\alpha'+\beta'\}|`$. We quote (specialised to abelian groups with the counting measure):

* **(BSG)** [T. Tao, *Product set estimates for non-commutative groups*, arXiv:math/0601431v3, Theorem 5.2, with Example 2.3 and Remark 4.2 there] There is an absolute constant C with the following property. If A, B are finite non-empty subsets of an abelian group, K ≥ 1 and $`E(A,B)\ge|A|^{3/2}|B|^{3/2}/K`$, then there are A′ ⊂ A, B′ ⊂ B with $`|A'|\ge|A|/(8\sqrt2K)`$, $`|B'|\ge|B|/(8K)`$ and $`|A'+B'|\le CK^8|A|^{1/2}|B|^{1/2}`$.
* **(Plünnecke–Ruzsa)** [G. Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, arXiv:1101.3507v3, Theorem 1.2] If A, B are finite sets in an abelian group and $`|A+B|\le\alpha|A|`$, then $`|kB-lB|\le\alpha^{k+l}|A|`$, provided that k+l > 1.
* **(Freiman)** [B. Green, I. Z. Ruzsa, *Freiman's theorem in an arbitrary abelian group*, arXiv:math/0505198v2, Theorem 1.1] If A is a finite subset of an abelian group G and $`|A+A|\le K|A|`$, then A is contained in a coset progression P+H (H a subgroup of G, P a proper progression, the sum P+H direct) of dimension at most d(K) and size at most f(K)|A|.

If G is torsion free, the finite subgroup H is trivial. So in this case A lies in a proper progression $`P=\{v+k_1x_1+\dots+k_ex_e:0\le k_i<N_i\}`$ with e ≤ d(K) and $`|P|=N_1\cdots N_e\le f(K)|A|`$.

**Lemma 6.1.** For every $`c_0\in(0,1]`$ there are d ∈ ℕ and C<sub>3</sub> ≥ 1 such that the following holds. Let Γ be a torsion free abelian group, n > 0 a real number, A, B finite subsets of Γ with $`|A|,|B|\le n`$, and let G ⊂ A×B satisfy $`|G|\ge c_0n^2`$ and $`|\{\alpha+\beta:(\alpha,\beta)\in G\}|\le n`$. Then there are A′ ⊂ A with $`|A'|\ge n/C_3`$ and a proper progression P of dimension at most d with A′ ⊂ P and $`|P|\le C_3n`$.

*Proof.* As |G| ≤ n|A| and |G| ≤ n|B|, we have $`|A|,|B|\ge c_0n`$. By Cauchy–Schwarz $`E(A,B)\ge|G|^2/|\{\alpha+\beta:(\alpha,\beta)\in G\}|\ge c_0^2n^3\ge c_0^2|A|^{3/2}|B|^{3/2}`$. By (BSG) with $`K=c_0^{-2}`$ we get A′, B′ with $`|A'|,|B'|\ge c_0^3n/12`$ and $`|A'+B'|\le Cc_0^{-16}n\le\alpha|B'|`$, $`\alpha=12Cc_0^{-19}`$. By (Plünnecke–Ruzsa), $`|A'+A'|\le\alpha^2|B'|\le\alpha^2n\le12\alpha^2c_0^{-3}|A'|`$. Now apply (Freiman) to A′. □

### 6.2 Reductions

The assumptions are symmetric: (ξ,η,ζ) with ζ = −ξ−η runs through the triples with ξ+η+ζ = 0, and a permutation of the three coordinates permutes (6.1)–(6.3). So it is enough to prove a({ξ}) > 0 for |λ|-almost all (ξ,η). Let N<sub>a</sub> be the Borel set of all ξ with a({ξ}) = 0, and suppose $`|\lambda|(N_a\times\Xi)>0`$. Replacing a by its restriction to N<sub>a</sub> and λ by its restriction to N<sub>a</sub>×Ξ, we do not destroy (6.1)–(6.3). So, **arguing by contradiction, we may assume that a has no atoms and λ ≠ 0**. Multiplying a, b, c by positive constants (and changing 𝖬), we may assume that a, b, c are probability measures.

For ξ ∈ Ξ let $`a_j(\xi)=a(p_j^{-1}(p_j(\xi)))`$ be the mass of the cell of level j that contains ξ; b<sub>j</sub>, c<sub>j</sub> are defined in the same way. a<sub>j</sub>(ξ) decreases to a({ξ}) = 0 as j → ∞.

### 6.3 Step 1: comparable masses at all levels

For θ ∈ (0,1) let Z<sub>θ</sub> be the set of all $`(\xi,\eta)\in\Xi^2`$ such that for every j the three numbers $`a_j(\xi),b_j(\eta),c_j(-\xi-\eta)`$ are positive and any two of them have a ratio of at most 1/θ. It is a Borel set. We claim
```math
(6.4)\qquad |\lambda|(\Xi^2\setminus Z_\theta)\le6\,𝖬\,\theta^{1/2} .
```
The set of all ξ with a<sub>j</sub>(ξ) = 0 for some j is a countable union of cells of a-measure 0; by (6.1) it contributes nothing, and similarly for b and c. Now consider the set 𝒟 of all (ξ,η) for which $`a_j(\xi)<\theta b_j(\eta)`$ for some j, and let 𝒟<sub>j</sub> be the subset where j is the smallest such index. With ζ = −ξ−η, membership in 𝒟<sub>j</sub> depends only on $`(p_j(\xi),p_j(\eta))`$, or equivalently only on $`(p_j(\xi),p_j(\zeta))`$. Let Δ<sub>j</sub> be the set of all pairs $`(p_j(\xi),p_j(\zeta))`$ with $`(\xi,\eta)\in𝒟_j`$. Then
```math
\begin{aligned} (a\times c)\{(\xi,\zeta):(\xi,\eta)\in𝒟_j\}&=\sum_{(\alpha,\gamma)\in\Delta_j}a(p_j^{-1}\alpha)\,c(p_j^{-1}\gamma)\\ &\le\theta\sum_{(\alpha,\gamma)\in\Delta_j}b(p_j^{-1}(-\alpha-\gamma))\,c(p_j^{-1}\gamma)=\theta\,(b\times c)\{(\eta,\zeta):(\xi,\eta)\in𝒟_j\} . \end{aligned}
```
The 𝒟<sub>j</sub> are disjoint, so $`(a\times c)\{(\xi,\zeta):(\xi,\eta)\in𝒟\}\le\theta`$, and $`|\lambda|(𝒟)\le𝖬\theta^{1/2}`$ by (6.3). The other five conditions are treated in the same way: for $`a_j<\theta c_j`$ compare a×b with c×b and use (6.1); for $`b_j<\theta a_j`$ compare b×c with a×c and use (6.2); for $`b_j<\theta c_j`$ compare a×b with a×c and use (6.1); for $`c_j<\theta a_j`$ compare b×c with b×a and use (6.2); for $`c_j<\theta b_j`$ compare a×c with a×b and use (6.3). This proves (6.4).

Fix θ with $`6𝖬\theta^{1/2}\le|\lambda|(\Xi^2)/2`$, put Z = Z<sub>θ</sub>, and let λ<sub>Z</sub> be the restriction of |λ| to Z. So λ<sub>Z</sub> ≠ 0.

### 6.4 Step 2: one common size at each level

For ξ<sub>\*</sub> ∈ Ξ let $`Z_{\xi_*}=\{\eta:(\xi_*,\eta)\in Z\}`$, and for η ∈ Ξ let $`Z^\eta=\{\xi_*:(\xi_*,\eta)\in Z\}`$. By Fubini's theorem
```math
\int\lambda_Z(\Xi\times Z_{\xi_*})\,da(\xi_*)=\int a(Z^\eta)\,d\lambda_Z(\xi,\eta) .
```
The set $`\{(\xi,\eta)\in Z:a(Z^\eta)=0\}`$ has (a×b)-measure 0, again by Fubini, so it has λ<sub>Z</sub>-measure 0 by (6.1). So the right side is positive, and there is ξ<sub>\*</sub> with $`\lambda_Z(\Xi\times Z_{\xi_*})>0`$. Fix it and put
```math
Z_*=Z\cap(\Xi\times Z_{\xi_*}),\qquad\kappa=|\lambda|(Z_*)>0,\qquad q_j=a_j(\xi_*) .
```
For $`(\xi,\eta)\in Z_*`$ both (ξ<sub>\*</sub>,η) and (ξ,η) are in Z. So q<sub>j</sub> > 0 and $`\theta q_j\le b_j(\eta)\le q_j/\theta`$, and then
```math
(6.5)\qquad \theta^2q_j\le a_j(\xi),\ b_j(\eta),\ c_j(-\xi-\eta)\le\theta^{-2}q_j\qquad\text{for all }j\text{ and all }(\xi,\eta)\in Z_* .
```
Since a has no atoms, q<sub>j</sub> → 0. **The numbers θ, κ, 𝖬 do not depend on j.**

### 6.5 Step 3: finite sets with additive structure

Let $`G_j=\{(p_j(\xi),p_j(\eta)):(\xi,\eta)\in Z_*\}`$, let A<sub>j</sub>, B<sub>j</sub> be its two projections, and $`n_j=\theta^{-2}/q_j`$. By (6.5) every cell $`p_j^{-1}(\alpha)`$, α ∈ A<sub>j</sub>, has a-mass at least $`\theta^2q_j=1/n_j`$. As a is a probability measure, $`|A_j|\le n_j`$. In the same way $`|B_j|\le n_j`$, and the set $`\{\alpha+\beta:(\alpha,\beta)\in G_j\}`$ has at most n<sub>j</sub> elements, since −(α+β) is the index of a cell with c-mass at least 1/n<sub>j</sub>. By (6.1) and (6.5)
```math
\kappa\le𝖬\Big(\sum_{(\alpha,\beta)\in G_j}a(p_j^{-1}\alpha)\,b(p_j^{-1}\beta)\Big)^{1/2}\le𝖬\big(|G_j|\,\theta^{-4}q_j^2\big)^{1/2},
```
so $`|G_j|\ge c_0n_j^2`$ with $`c_0=\min\{1,\kappa^2𝖬^{-2}\theta^8\}`$, independent of j. Let d, C<sub>3</sub> be the constants of Lemma 6.1 for this c<sub>0</sub>. We get $`A'_j\subset A_j`$ and proper progressions
```math
P_j=\{v^{(j)}+k_1x_1^{(j)}+\dots+k_ex_e^{(j)}:0\le k_i< N_i^{(j)}\}\subset\Gamma_j,\qquad e=e(j)\le d,
```
with $`A'_j\subset P_j`$, $`|A'_j|\ge n_j/C_3`$ and $`|P_j|=\prod_iN_i^{(j)}\le C_3n_j`$. By (6.5), $`a(p_j^{-1}(A'_j))\ge|A'_j|/n_j\ge c_1:=1/C_3`$.

### 6.6 Step 4: long directions disappear at lower levels

Choose an infinite set 𝒩 of levels on which e(j) = e is constant and such that for each i ≤ e either $`N_i^{(j)}\to\infty`$ as j → ∞ in 𝒩, or $`N_i^{(j)}\le C_4`$ for all j ∈ 𝒩, with a constant C<sub>4</sub> ≥ 1.

*Claim: for every level j′ there is α ∈ Γ<sub>j′</sub> with $`a(p_{j'}^{-1}(\alpha))\ge c_2:=c_1C_4^{-d}`$.* Note that c<sub>2</sub> does not depend on j′.

Fix j′ and a finite set F ⊂ Γ<sub>j′</sub> with $`a(p_{j'}^{-1}(F))\ge1-c_1/2`$. For j ∈ 𝒩, j ≥ j′, let $`A''_j=\{\alpha\in A'_j:p_{j,j'}(\alpha)\in F\}`$. Then $`a(p_j^{-1}(A''_j))\ge c_1/2`$, and as the cells with index in A<sub>j</sub> have a-mass at most $`\theta^{-2}q_j=\theta^{-4}/n_j`$, we get $`|A''_j|\ge c_1\theta^4n_j/2`$. Let i ≤ e be such that $`p_{j,j'}(x_i^{(j)})\ne0`$. The progression P<sub>j</sub> is the disjoint union of $`|P_j|/N_i^{(j)}`$ sets $`\{w+kx_i^{(j)}:0\le k<N_i^{(j)}\}`$. On each of them p<sub>j,j′</sub> is injective, **because Γ<sub>j′</sub> is torsion free** and $`p_{j,j'}(x_i^{(j)})\ne0`$; so each of them contains at most |F| elements of A″<sub>j</sub>. Hence $`|A''_j|\le|F|\,|P_j|/N_i^{(j)}`$, and
```math
N_i^{(j)}\le\frac{|F|\,C_3n_j}{|A''_j|}\le2|F|\,C_3\,c_1^{-1}\theta^{-4} .
```
The right side does not depend on j. So for all sufficiently large j ∈ 𝒩 the following holds: if i is one of the indices with $`N_i^{(j)}\to\infty`$, then $`p_{j,j'}(x_i^{(j)})=0`$. For such j the set $`p_{j,j'}(P_j)`$ has at most $`C_4^e\le C_4^d`$ elements. The cells of level j′ with index in $`p_{j,j'}(A'_j)`$ cover $`p_j^{-1}(A'_j)`$, a set of a-measure at least c<sub>1</sub>. So one of these at most C<sub>4</sub><sup>d</sup> cells has a-mass at least $`c_1C_4^{-d}`$. This proves the claim.

### 6.7 End of the proof

Let $`T_i=\{\alpha\in\Gamma_i:a(p_i^{-1}(\alpha))\ge c_2\}`$. By the claim T<sub>i</sub> is not empty; it is finite, and $`\pi_i(T_{i+1})\subset T_i`$. The inverse limit of a sequence of non-empty finite sets is not empty. So there is ξ ∈ Ξ with $`p_i(\xi)\in T_i`$ for all i, and $`a(\{\xi\})=\lim_ia_i(\xi)\ge c_2>0`$. This contradicts the assumption that a has no atoms. □

*Remark.* Torsion freeness is essential: on the group of 2-adic integers, the inverse limit of the groups ℤ/2<sup>j</sup>, let a = b = c be the Haar measure and λ = a×b. Then (6.1)–(6.3) hold with 𝖬 = 1, and there are no atoms.

## 7. Rigidity: position dependent frequencies are constant on a set of positive measure

In this section only the following facts about α and E are used.

* (7.a) J<sub>0</sub> is a compact interval, E ⊂ J<sub>0</sub> is measurable, |E| > 0, α is C<sup>1</sup> on J<sub>0</sub>, |α′| ≤ 1/2 on J<sub>0</sub>, and there is C<sub>0</sub> ≥ 1 with $`|\alpha(y)-\alpha(y')|\le C_0|y-y'|^2`$ for all y ∈ E, y′ ∈ J<sub>0</sub>.
* (7.b) For every measurable F ⊂ E: $`\int_Fe(\xi\alpha(y))\,dy\to0`$ as |ξ| → ∞.

Let $`\Gamma_1\leftarrow\Gamma_2\leftarrow\cdots`$ be countable abelian groups with homomorphisms $`\pi_j:\Gamma_{j+1}\to\Gamma_j`$, and let $`\Xi=\varprojlim\Gamma_j`$ be their inverse limit (torsion freeness is not needed here). A map ξ: X → Ξ, X ⊂ ℝ measurable, is called measurable if all its coordinates $`\xi_j=p_j\circ\xi:X\to\Gamma_j`$ are, i.e. if $`\{x:\xi_j(x)=\gamma\}`$ is measurable for all γ ∈ Γ<sub>j</sub>.

**Proposition R.** Let $`X_1,X_2,X_3\subsetℝ`$ be measurable and let ξ: X<sub>1</sub> → Ξ, η: X<sub>2</sub> → Ξ, ζ: X<sub>3</sub> → Ξ be measurable. Suppose that the set
```math
𝒮=\{(x,y)\inℝ\times E:\ x+\alpha(y)\in X_1,\ x+y\in X_2,\ x\in X_3,\ \xi(x+\alpha(y))+\eta(x+y)+\zeta(x)=0\}
```
has positive two-dimensional Lebesgue measure. Then there is γ ∈ Ξ with $`|\{x\in X_1:\xi(x)=\gamma\}|>0`$.

### 7.1 A lemma on approximate homomorphisms

**Lemma H.** Let Γ be a countable abelian group, ρ > 0, $`h:[-2\rho,2\rho]\to\Gamma`$ measurable, $`0\le p\le1/100`$, and suppose $`|\{(r,t)\in[-\rho,\rho]^2:h(r+t)\ne h(r)+h(t)\}|\le4p\rho^2`$. Then $`|\{r\in[-\rho/2,\rho/2]:h(r)\ne0\}|\le12p\rho`$.

*Proof.* Let $`I=[-\rho/2,\rho/2]`$. We use the following fact: since h has countably many values, $`|\{r\in I:h(r+\tau)\ne h(r)\}|\to0`$ as τ → 0. (Finitely many level sets $`A_1,\dots,A_k`$ of h cover [−2ρ,2ρ] up to a set of small measure, and $`|A_i\setminus(A_i-\tau)|\to0`$.)

Let τ ∈ I. The pairs $`(r,t)\in I^2`$ with $`h(r+\tau+t)\ne h(r+\tau)+h(t)`$ form a set of measure at most 4pρ<sup>2</sup>, because r+τ and t are in [−ρ,ρ]. The same holds, with the roles of r and t exchanged, for $`h(t+\tau+r)\ne h(t+\tau)+h(r)`$. So $`h(r+\tau)-h(r)=h(t+\tau)-h(t)`$ for all $`(r,t)\in I^2`$ outside a set of measure at most 8p|I|<sup>2</sup>. If q<sub>γ</sub> is the proportion of the r ∈ I with $`h(r+\tau)-h(r)=\gamma`$, then $`\sum q_\gamma=1`$ and $`\sum q_\gamma^2\ge1-8p`$, so $`\max q_\gamma\ge1-8p>1/2`$. Hence there is exactly one H(τ) ∈ Γ with
```math
(7.1)\qquad |\{r\in I:h(r+\tau)-h(r)\ne H(\tau)\}|\le8p|I| .
```
Let $`|\tau|,|\tau'|\le\rho/4`$. The set of all r ∈ I for which $`h(r+\tau+\tau')-h(r)\ne H(\tau+\tau')`$, or $`h(r+\tau')-h(r)\ne H(\tau')`$, or r+τ′ ∉ I, or r+τ′ ∈ I but $`h(r+\tau'+\tau)-h(r+\tau')\ne H(\tau)`$, has measure at most $`(24p+\frac14)|I|<|I|`$. For any other r ∈ I we read off $`H(\tau+\tau')=H(\tau)+H(\tau')`$. In particular $`H(\tau)=2H(\tau/2)`$ for τ ∈ I, hence $`H(\tau)=2^kH(2^{-k}\tau)`$ for all k ≥ 0. By the fact quoted at the beginning, H(τ′) = 0 if |τ′| is small enough. So H = 0 on I. By (7.1), for $`(r,\tau)\in I^2`$ outside a set of measure at most 8pρ<sup>2</sup> we have $`h(r+\tau)=h(r)`$, and outside a set of measure at most 4pρ<sup>2</sup> we have $`h(r+\tau)=h(r)+h(\tau)`$. So h(τ) = 0 for all $`(r,\tau)\in I^2`$ outside a set of measure at most 12pρ<sup>2</sup>. This is the assertion. □

### 7.2 Choice of the box

Put $`\delta_0=10^{-6}`$, ε = 10<sup>−11</sup>. Fix a density point $`(x_0,y_0)\in𝒮`$ of 𝒮 with y<sub>0</sub> in the interior of J<sub>0</sub> (so y<sub>0</sub> ∈ E), and then $`r_0\in(0,1]`$ so small that $`[y_0-4r_0,y_0+4r_0]\subset J_0`$,
```math
(7.2)\qquad \big|\big([x_0-4r_0,x_0+4r_0]\times[y_0-4r_0,y_0+4r_0]\big)\setminus𝒮\big|\le\varepsilon r_0^2\qquad\text{and}\qquad16C_0r_0\le\varepsilon .
```
**The number r<sub>0</sub> is now fixed; it does not depend on any level j.** Put $`a_0=\alpha(y_0)`$ and
```math
B_1=[x_0-r_0,x_0+r_0],\quad B_2=[y_0-r_0,y_0+r_0],\quad J_1=B_1+a_0,\quad J_2=[x_0+y_0-2r_0,x_0+y_0+2r_0] .
```
By (7.a), $`|\alpha(y)-a_0|\le16C_0r_0^2\le\varepsilon r_0`$ for $`|y-y_0|\le4r_0`$. Consequences, for measurable A ⊂ ℝ:
```math
\begin{aligned} (7.3)\quad&|\{x\in B_1:x+\alpha(y)\in A\}|\le|A\cap J_1|+\varepsilon r_0&&\text{for }|y-y_0|\le4r_0,\\ (7.4)\quad&|\{x\in B_1:x+\alpha(z-x)\in A\}|\le2|A\cap J_1|+4\varepsilon r_0&&\text{for }z\in J_2 . \end{aligned}
```
For (7.3): x+α(y) runs through B<sub>1</sub>+α(y), which is J<sub>1</sub> shifted by at most εr<sub>0</sub>. For (7.4): if x ∈ B<sub>1</sub>, z ∈ J<sub>2</sub>, then $`|z-x-y_0|\le3r_0`$, so $`x\mapsto x+\alpha(z-x)`$ has derivative $`1-\alpha'(z-x)\ge1/2`$ on B<sub>1</sub>, is injective there, and has values in $`J_1+[-\varepsilon r_0,\varepsilon r_0]`$. Moreover $`B_1\times(B_2\setminus E)`$ is disjoint from 𝒮, so $`|B_2\setminus E|\le\varepsilon r_0/2`$ and $`|B_2\cap E|\ge r_0`$.

Extend ξ, η, ζ by the value 0 to all of ℝ. On 𝒮 we still have $`\xi(x+\alpha(y))+\eta(x+y)+\zeta(x)=0`$.

**From now on a level j is fixed**, and u = ξ<sub>j</sub>, v = η<sub>j</sub>, $`w=\zeta_j:ℝ\to\Gamma_j`$. We write $`D_ru(z)=u(z+r)-u(z)`$ and define for r ∈ ℝ
```math
U(r)=\frac{|\{z\in J_1:D_ru(z)\ne0\}|}{2r_0},\qquad V(r)=\frac{|\{z\in J_2:D_rv(z)\ne0\}|}{4r_0},\qquad W(r)=\frac{|\{x\in B_1:D_rw(x)\ne0\}|}{2r_0} .
```
All constants below are independent of j. As in the proof of Lemma H, U(r) → 0 as r → 0; this convergence need not be uniform in j.

(7.5) If $`|r|\le\varepsilon r_0`$, then by (7.2) each of the three conditions (x,y) ∈ 𝒮, $`(x+r,y)\in𝒮`$, $`(x,y+r)\in𝒮`$ fails only on a set of measure at most εr<sub>0</sub><sup>2</sup> in $`\{|x-x_0|\le3r_0,|y-y_0|\le3r_0\}`$.

### 7.3 Six claims

**Claim 1 (flatness).** Let $`|r|\le\varepsilon r_0`$ and suppose U(r′) ≤ δ for all $`|r'|\le C_0r^2`$. Then $`V(r)\le2\delta+\varepsilon`$.

*Proof.* Let $`A_2=\{z\in J_2:D_rv(z)\ne0\}`$. We estimate the measure of A<sub>2</sub>×B<sub>1</sub>. For $`(z,x)\in A_2\times B_1`$ put y = z−x, so $`|y-y_0|\le3r_0`$. Outside a set of measure at most 2εr<sub>0</sub><sup>2</sup> the points $`(x,y),(x,y+r)`$ are in 𝒮. Then y, y+r ∈ E, and the difference of the two equations gives $`v(x+y+r)-v(x+y)=u(x+\alpha(y))-u(x+\alpha(y+r))`$. As $`z=x+y\in A_2`$, we get $`D_{r'}u(x+\alpha(y))\ne0`$ with $`r'=\alpha(y+r)-\alpha(y)`$, $`|r'|\le C_0r^2`$. For fixed y the set of all x ∈ B<sub>1</sub> with this property has measure at most $`2r_0\delta+\varepsilon r_0`$ by (7.3). As y runs through an interval of length 6r<sub>0</sub>, $`2r_0|A_2|\le2\varepsilon r_0^2+6r_0(2r_0\delta+\varepsilon r_0)`$. So $`|A_2|\le(6\delta+4\varepsilon)r_0`$ and $`V(r)\le\frac32\delta+\varepsilon`$. □

**Claim 2.** Let $`|r|\le\varepsilon r_0`$. Then $`|\{(x,y)\in B_1\times B_2:\ y\notin E\text{ or }D_ru(x+\alpha(y))+D_rw(x)\ne0\}|\le(8V(r)+2\varepsilon)r_0^2`$.

*Proof.* If (x,y) and (x+r,y) are in 𝒮, subtracting the two equations gives
```math
(7.6)\qquad D_ru(x+\alpha(y))+D_rv(x+y)+D_rw(x)=0 .
```
The set of all $`(x,y)\in B_1\times B_2`$ for which one of the two points is not in 𝒮 has measure at most 2εr<sub>0</sub><sup>2</sup>, and $`D_rv(x+y)\ne0`$ holds on a set of measure at most $`|B_1|\cdot4r_0V(r)=8V(r)r_0^2`$, since x+y ∈ J<sub>2</sub>. □

**Claim 3.** Let $`|r|\le\varepsilon r_0`$. Then $`W(r)\le U(r)+2V(r)+\varepsilon`$.

*Proof.* Let $`A_3=\{x\in B_1:D_rw(x)\ne0\}`$. For $`(x,y)\in A_3\times B_2`$ outside the exceptional set of Claim 2, $`D_ru(x+\alpha(y))\ne0`$. By (7.3), $`2r_0|A_3|\le(8V(r)+2\varepsilon)r_0^2+2r_0(2r_0U(r)+\varepsilon r_0)`$, i.e. $`4W(r)\le8V(r)+4U(r)+4\varepsilon`$. □

**Claim 4 (gap).** Let $`|r|\le\varepsilon r_0`$, $`U(r)\le1/16`$, W(r) ≤ 1/8. Then V(r) ≤ ε.

*Proof.* Let z ∈ J<sub>2</sub> with $`D_rv(z)\ne0`$. For x ∈ B<sub>1</sub> put y = z−x. If $`(x,y),(x+r,y)\in𝒮`$, then (7.6) shows $`D_ru(x+\alpha(z-x))\ne0`$ or $`D_rw(x)\ne0`$. By (7.4) the set of all x ∈ B<sub>1</sub> for which one of these two happens has measure at most $`4r_0U(r)+4\varepsilon r_0+2r_0W(r)\le r_0`$. Since $`|B_1|=2r_0`$, for a set of x ∈ B<sub>1</sub> of measure at least r<sub>0</sub> one of the points $`(x,z-x),(x+r,z-x)`$ is not in 𝒮. Integrating over z we get $`r_0\cdot4r_0V(r)\le2\varepsilon r_0^2`$. □

**Claim 5 (use of the Rajchman property).** There is $`t_*\in(0,\varepsilon r_0]`$, depending on $`\varepsilon,r_0,y_0,\alpha,E`$ but not on j, with the following property. If $`|r|\le\varepsilon r_0`$, and if $`D_ru(x+\alpha(y))+D_rw(x)=0`$ and y ∈ E hold for all $`(x,y)\in B_1\times B_2`$ outside a set of measure at most κr<sub>0</sub><sup>2</sup>, then for all |t| ≤ t<sub>\*</sub>
```math
|\{z\in J_1:D_ru(z+t)\ne D_ru(z)\}|\le(8\kappa+25\varepsilon)r_0 .
```

*Proof.* Let ν be the image of the normalised Lebesgue measure of B<sub>2</sub>∩E under $`y\mapsto\alpha(y)-a_0`$. It is a probability measure on $`[-\varepsilon r_0,\varepsilon r_0]`$, and by (7.b) $`\widehat\nu(\xi)=\int e(-\xi s)\,d\nu(s)\to0`$ as |ξ| → ∞. Choose R<sub>\*</sub> ≥ 1 with $`|\widehat\nu(\xi)|^2\le1/2`$ for |ξ| ≥ R<sub>\*</sub>, and $`t_*=\min\{\varepsilon r_0,\varepsilon^{1/2}/(12R_*)\}`$.

Write K = D<sub>r</sub> u. For $`z=x+a_0\in J_1`$ let κ(z) be the ν-measure of the set of all s with $`K(z+s)\ne-D_rw(z-a_0)`$. Since $`|B_2\cap E|\ge r_0`$, $`\int_{J_1}\kappa(z)\,dz\le\kappa r_0`$. So
```math
\int_{J_1}(\nu\times\nu)\{(s,s'):K(z+s)\ne K(z+s')\}\,dz\le2\kappa r_0 .
```
Let $`J_1^*=J_1+[-2\varepsilon r_0,2\varepsilon r_0]`$, $`|J_1^*|\le3r_0`$, and for γ ∈ Γ<sub>j</sub> let ϕ<sub>γ</sub> be the indicator function of $`\{z\in J_1^*:K(z)=\gamma\}`$. For all real z<sub>1</sub>, z<sub>2</sub> we have $`\sum_\gamma|\phi_\gamma(z_1)-\phi_\gamma(z_2)|^2\le2`$, with the value $`2\cdot1_{\{K(z_1)\ne K(z_2)\}}`$ if $`z_1,z_2\in J_1^*`$. Let
```math
Q=\sum_\gamma\int_{ℝ}\iint|\phi_\gamma(z+s)-\phi_\gamma(z+s')|^2\,d\nu(s)\,d\nu(s')\,dz .
```
The z ∈ J<sub>1</sub> contribute at most 4κr<sub>0</sub>. For z ∉ J<sub>1</sub> the integrand vanishes unless $`z\in J_1+[-3\varepsilon r_0,3\varepsilon r_0]`$; these z contribute at most 2·6εr<sub>0</sub>. So $`Q\le(4\kappa+12\varepsilon)r_0`$. By Plancherel's theorem and $`\iint|e(\xi s)-e(\xi s')|^2d\nu(s)d\nu(s')=2(1-|\widehat\nu(\xi)|^2)`$,
```math
Q=\sum_\gamma\int|\widehat{\phi_\gamma}(\xi)|^2\,2(1-|\widehat\nu(\xi)|^2)\,d\xi\ge\sum_\gamma\int_{|\xi|\ge R_*}|\widehat{\phi_\gamma}(\xi)|^2\,d\xi .
```
Therefore, for |t| ≤ t<sub>\*</sub>,
```math
\sum_\gamma\int|\phi_\gamma(z+t)-\phi_\gamma(z)|^2\,dz=\sum_\gamma\int|\widehat{\phi_\gamma}(\xi)|^2|e(\xi t)-1|^2\,d\xi\le4Q+(2\pi R_*t_*)^2\sum_\gamma\|\phi_\gamma\|_2^2\le4Q+\varepsilon r_0,
```
because $`\sum_\gamma\|\phi_\gamma\|_2^2=|J_1^*|\le3r_0`$ and $`3(2\pi/12)^2<1`$. The left side is at least $`2|\{z\in J_1:K(z+t)\ne K(z)\}|`$, since $`z,z+t\in J_1^*`$ for z ∈ J<sub>1</sub>. So the measure in question is at most $`2Q+\varepsilon r_0/2\le(8\kappa+25\varepsilon)r_0`$. □

**Claim 6.** Let $`0<\rho_1\le t_*`$ and κ<sub>1</sub> ≥ 0, and suppose that $`|\{z\in J_1:D_ru(z+t)\ne D_ru(z)\}|\le2r_0\kappa_1`$ for all $`|r|,|t|\le\rho_1`$. Then $`U(r)\le448\kappa_1+\varepsilon`$ for all $`|r|\le\rho_1/2`$.

*Proof.* For z ∈ J<sub>1</sub> put $`h_z(r)=u(z+r)-u(z)`$, and let p(z) be the proportion of the pairs $`(r,t)\in[-\rho_1,\rho_1]^2`$ with $`h_z(r+t)\ne h_z(r)+h_z(t)`$. As $`h_z(r+t)-h_z(r)-h_z(t)=D_ru(z+t)-D_ru(z)`$, the mean value of p(z) over J<sub>1</sub> is at most κ<sub>1</sub>. If $`p(z)\le1/100`$, Lemma H shows that the proportion of the $`r\in[-\rho_1/2,\rho_1/2]`$ with $`u(z+r)\ne u(z)`$ is at most 12p(z). The z with $`p(z)>1/100`$ form a proportion of at most 100κ<sub>1</sub> of J<sub>1</sub>. So the mean value of U(r) over $`|r|\le\rho_1/2`$ is at most 112κ<sub>1</sub>.

Let $`|r|\le\rho_1/2`$. The numbers r<sub>1</sub> with $`|r_1|\le\rho_1/2`$ and $`|r-r_1|\le\rho_1/2`$ form an interval of length at least ρ<sub>1</sub>/2. For such r<sub>1</sub> we have $`U(r)\le U(r_1)+U(r-r_1)+|r_1|/(2r_0)`$: if $`u(z+r)\ne u(z)`$, then $`u(z+r_1)\ne u(z)`$, or $`u(z'+(r-r_1))\ne u(z')`$ with $`z'=z+r_1\in J_1+r_1`$. The mean values of U(r<sub>1</sub>) and of U(r−r<sub>1</sub>) over this interval are at most 224κ<sub>1</sub> each, and $`|r_1|/(2r_0)\le\varepsilon`$. □

### 7.4 The bootstrap

Let $`\rho_*=\min\{1/(64C_0),t_*/4\}`$; **it does not depend on j**. We claim
```math
(7.7)\qquad \sup_{|r|\le\rho_*}U(r)\le\delta_0 .
```
Since U(r) → 0 as r → 0, there is $`\rho\in(0,\rho_*]`$ with $`\sup_{|r|\le\rho}U(r)\le\delta_0`$. It is enough to show that for each such ρ the same estimate holds with $`\min\{2\rho,\rho_*\}`$ in place of ρ, because then (7.7) follows after finitely many steps.

So let ρ ≤ ρ<sub>\*</sub>, $`\sup_{|r|\le\rho}U(r)\le\delta_0`$, and $`\rho_1=\min\{(\rho/C_0)^{1/2},t_*\}`$. For |r| ≤ ρ<sub>1</sub> we have $`C_0r^2\le\rho`$ and $`|r|\le\varepsilon r_0`$.

* By Claim 1, $`V(r)\le2\delta_0+\varepsilon`$ for |r| ≤ ρ<sub>1</sub>. So by Claim 2 the hypothesis of Claim 5 holds with $`\kappa=8V(r)+2\varepsilon\le16\delta_0+10\varepsilon`$, and the hypothesis of Claim 6 holds with $`\kappa_1=4\kappa+13\varepsilon\le64\delta_0+53\varepsilon`$. Hence $`U(r)\le448(64\delta_0+53\varepsilon)+\varepsilon<0.03<1/16`$ for $`|r|\le\rho_1/2`$.
* By Claim 3, $`W(r)\le0.03+2(2\delta_0+\varepsilon)+\varepsilon<1/8`$ for $`|r|\le\rho_1/2`$.
* By Claim 4, V(r) ≤ ε for $`|r|\le\rho_1/2`$.
* We use Claims 2, 5, 6 once more, now for $`|r|\le\rho_1/2`$ and with V(r) ≤ ε: κ = 10ε, κ<sub>1</sub> = 53ε, and $`U(r)\le448\cdot53\varepsilon+\varepsilon<24000\,\varepsilon<\delta_0`$ for $`|r|\le\rho_1/4`$.

Finally $`\rho_1/4\ge\min\{2\rho,\rho_*\}`$: indeed $`(\rho/C_0)^{1/2}/4\ge2\rho`$ is equivalent to $`\rho\le1/(64C_0)`$, and $`t_*/4\ge\rho_*`$. This proves (7.7).

### 7.5 End of the proof of Proposition R

By (7.2) there is y ∈ B<sub>2</sub>∩E such that (x,y) ∈ 𝒮 for all x ∈ B<sub>1</sub> outside a set of measure at most $`\varepsilon r_0^2/|B_2\cap E|\le\varepsilon r_0`$. As (x,y) ∈ 𝒮 requires $`x+\alpha(y)\in X_1`$, and $`|\alpha(y)-a_0|\le\varepsilon r_0`$, we get $`|J_1\setminus X_1|\le2\varepsilon r_0`$.

Divide J<sub>1</sub> into $`m=\lceil2r_0/\rho_*\rceil`$ intervals J′ of equal length $`\rho'=2r_0/m\le\rho_*`$. By (7.7), for each j,
```math
\sum_{J'}|\{(z,z')\in J'\times J':\xi_j(z)\ne\xi_j(z')\}|\le\int_{|r|\le\rho'}2r_0U(r)\,dr\le4r_0\rho'\delta_0=2m\rho'^2\delta_0,\qquad\sum_{J'}|J'\setminus X_1|\le2\varepsilon r_0=\varepsilon m\rho' .
```
So for each j there is an interval J′ = J′(j) with
```math
\rho'^{-2}|\{(z,z')\in J'\times J':\xi_j(z)\ne\xi_j(z')\}|+\rho'^{-1}|J'\setminus X_1|\le2\delta_0+\varepsilon<1/8 .
```
As in the proof of Lemma H there is a value γ<sub>j</sub> ∈ Γ<sub>j</sub> taken by ξ<sub>j</sub> on a subset of J′ of measure at least ⅞ρ′; hence $`|\{z\in J'\cap X_1:\xi_j(z)=\gamma_j\}|\ge\frac34\rho'`$. **The number m does not depend on j**, so one and the same interval J′ occurs for all j in an infinite set 𝒩′. For j < j′ in 𝒩′ the sets $`\{z\in J'\cap X_1:\xi_j(z)=\gamma_j\}`$ and $`\{z\in J'\cap X_1:\xi_{j'}(z)=\gamma_{j'}\}`$ intersect, so γ<sub>j</sub> is the image of γ<sub>j′</sub> in Γ<sub>j</sub>. So there is γ ∈ Ξ with coordinates γ<sub>j</sub> for j ∈ 𝒩′. The sets $`\{z\in J'\cap X_1:\xi_j(z)=\gamma_j\}`$, j ∈ 𝒩′, decrease, each of them has measure at least ¾ρ′, and their intersection is $`\{z\in J'\cap X_1:\xi(z)=\gamma\}`$. So this set has measure at least ¾ρ′ > 0. □

## 8. End of the proof

### 8.1 Measurable enumeration of atoms

**Lemma 8.1.** Let $`\Gamma_1\leftarrow\Gamma_2\leftarrow\cdots`$ and Ξ be as in Section 5. For x ∈ ℝ let a<sub>x</sub> be a finite Borel measure on Ξ such that x ↦ a<sub>x</sub>(Z) is measurable for every cell Z. Then there are measurable sets D<sub>k</sub> ⊂ ℝ and measurable maps $`\xi_k:D_k\to\Xi`$, k = 1, 2, …, such that for all x ∈ ℝ
```math
\{\xi\in\Xi:a_x(\{\xi\})>0\}=\{\xi_k(x):k\ge1,\ x\in D_k\} .
```

*Proof.* Fix m ∈ ℕ and let $`Q_m(x)=\{\xi:a_x(\{\xi\})\ge1/m\}`$. This is a finite set. Let Z be a cell of level j, and for i ≥ j let T<sub>i</sub>(x) be the set of all cells of level i that are contained in Z and have a<sub>x</sub>-measure at least 1/m. We claim
```math
(8.1)\qquad Q_m(x)\cap Z\ne\emptyset\iff T_i(x)\ne\emptyset\ \text{ for all }i\ge j .
```
"⇒" is clear. Suppose that T<sub>i</sub>(x) ≠ ∅ for all i ≥ j. Each T<sub>i</sub>(x) is finite, and the cell of level i that contains a given cell from $`T_{i+1}(x)`$ belongs to T<sub>i</sub>(x). So by König's lemma there are cells $`Z_i\in T_i(x)`$, i ≥ j, with $`Z_{i+1}\subset Z_i`$. The intersection of the Z<sub>i</sub> consists of one point ξ ∈ Ξ, and $`a_x(\{\xi\})=\lim a_x(Z_i)\ge1/m`$. This proves (8.1). By (8.1) the set of all x for which Q<sub>m</sub>(x) meets Z is measurable: it is a countable intersection of countable unions of sets $`\{x:a_x(Z')\ge1/m\}`$.

Fix an enumeration of each Γ<sub>j</sub>. For $`x\in D=\{x:Q_m(x)\ne\emptyset\}`$ we define ξ(x) ∈ Ξ as follows. p<sub>1</sub>(ξ(x)) is the first γ ∈ Γ<sub>1</sub> such that $`p_1^{-1}(\gamma)`$ meets Q<sub>m</sub>(x); if p<sub>j</sub>(ξ(x)) is defined, then $`p_{j+1}(\xi(x))`$ is the first $`\gamma\in\Gamma_{j+1}`$ such that $`\pi_j(\gamma)=p_j(\xi(x))`$ and $`p_{j+1}^{-1}(\gamma)`$ meets Q<sub>m</sub>(x). The map ξ: D → Ξ is measurable. The cells of all levels that contain ξ(x) meet the finite set Q<sub>m</sub>(x), and their intersection is {ξ(x)}; so $`\xi(x)\in Q_m(x)`$. For x ∈ D we now replace a<sub>x</sub> by $`a_x-a_x(\{\xi(x)\})\delta_{\xi(x)}`$. This is again a measurable family, because $`a_x(\{\xi(x)\})=\lim_ja_x\big(p_j^{-1}(p_j(\xi(x)))\big)`$ is a measurable function of x. The new set Q<sub>m</sub>(x) is the old one without ξ(x). Repeating this, we obtain countably many measurable maps that enumerate the points of Q<sub>m</sub>(x) for every x. We do this for all m. □

### 8.2 Conclusion

Let $`f,g,h,s_j,\Gamma_j,\Xi,a_x,b_x,c_x,\lambda_{x,y}`$ be as in Section 5. Since $`\iint_{ℝ\times E}\lambda_{f,g,h}\,dx\,dy=\Lambda(f,g,h)\ne0`$, there is by Lemma 5.2 a measurable set $`𝒮_0\subsetℝ\times E`$ of positive measure such that for all $`(x,y)\in𝒮_0`$ the complex measure λ<sub>x,y</sub> exists, has the properties stated in Lemma 5.2, and $`\lambda_{x,y}(\Xi^2)=\lambda_{f,g,h}(x,y)\ne0`$. In particular $`\lambda_{x,y}\ne0`$. The groups Γ<sub>j</sub> are countable and torsion free, so Proposition F applies and yields:

> for every $`(x,y)\in𝒮_0`$ there are ξ, η ∈ Ξ with $`a_{x+\alpha(y)}(\{\xi\})>0`$, $`b_{x+y}(\{\eta\})>0`$ and $`c_x(\{-\xi-\eta\})>0`$.

Let $`\xi_k:D_k\to\Xi`$, $`\eta_l:D'_l\to\Xi`$, $`\zeta_m:D''_m\to\Xi`$ be the maps that Lemma 8.1 gives for the families (a<sub>x</sub>), (b<sub>x</sub>), (c<sub>x</sub>). Then 𝒮<sub>0</sub> is contained in the union of the countably many measurable sets
```math
𝒮_{klm}=\{(x,y)\inℝ\times E:x+\alpha(y)\in D_k,\ x+y\in D'_l,\ x\in D''_m,\ \xi_k(x+\alpha(y))+\eta_l(x+y)+\zeta_m(x)=0\} .
```
So one of these sets has positive measure. The hypotheses of Section 7 are satisfied: (7.a) holds by (1.2) and the choice of J<sub>0</sub>, and (7.b) is property (R) with ψ = 1<sub>F</sub> and η = 0. By Proposition R there is γ ∈ Ξ such that $`X=\{x\in D_k:\xi_k(x)=\gamma\}`$ has positive measure. For x ∈ X we have $`a_x(\{\gamma\})>0`$. So
```math
\delta:=\int_Xa_x(\{\gamma\})\,dx>0 .
```
For every j let $`\gamma_j=p_j(\gamma)\in\Gamma_j\subset\Xi_{s_j}`$. By (5.3)
```math
\omega(s_j)^2\ge\|P_{s_j,\gamma_j}f\|^2=\int[f_{\gamma_j}^{(j)},f_{\gamma_j}^{(j)}]\,dx=\int a_x\big(p_j^{-1}(\gamma_j)\big)\,dx\ge\int_Xa_x(\{\gamma\})\,dx=\delta .
```
This contradicts ω(s<sub>j</sub>) → 0 (Proposition 4.5). So the assumption made in Section 4.3 is false, that is, 1<sub>E</sub> is good. This proves Theorem 1', and by Section 1.2 it proves Theorem 1. $`\blacksquare`$

## 9. What this does and does not settle

* The statement that was given is proved in full: for w = τ1<sub>E</sub>, $`E=\{\tau\ne0,\ \alpha'=0\}`$, the necessary condition (\*) is sufficient for the global decay (0.1), (0.2), and hence for (D) and (K). By Corollary 2 the conditions (\*), (0.1), (D), (K) are equivalent for this w.
* The proof uses less than α ∈ C<sup>∞</sup> and τ ∈ C<sub>c</sub><sup>∞</sup>: only that α is C<sup>1</sup>, that α′ = 0 on E, that $`|\alpha(y)-\alpha(y')|\le C_0|y-y'|^2`$ for y ∈ E and y′ near E̅, and that τ is bounded, measurable, with compact support and τ ≠ 0 on E. (In Section 1.2 one then approximates τ1<sub>E</sub> in L<sup>2</sup> by trigonometric polynomials times 1<sub>E</sub>.)
* There is no rate. The proof is by contradiction and uses an ultrafilter. It gives no bound for the speed of the decay in (0.1), (0.2) in terms of the speed of the decay in (\*).
* It says nothing about the part of T<sub>τ</sub> that comes from the set {α′ ≠ 0}. So it does not by itself answer Bourgain's question for T<sub>τ</sub>. It is also not discussed in general for which α and τ the condition (\*) holds; the Appendix gives one example with |E| > 0.
* (0.2) alone does not imply (\*). Let α = c on an interval that contains supp τ. Then $`T_w(f,g)(x)=f(x+c)\int g(x+y)\tau(y)\,dy`$ satisfies (0.2), since the second factor is at most $`\|g\|\big(\int_{|\xi|\ge N}|\widehat\tau(-\xi)|^2d\xi\big)^{1/2}`$ if ĝ = 0 on (−N,N). But (\*) fails: choose a real k with $`\int\tau(y)e(ky)\,dy\ne0`$; for λ = m−k the integral in (\*) has the absolute value $`|\int\tau(y)e(ky)\,dy|>0`$ for every m.

## 10. Delicate steps

These are the points at which a reader should look first.

1. **Section 7.4 (bootstrap for Proposition R).** The constants δ<sub>0</sub>, ε are absolute; the box (that is, r<sub>0</sub>), then R<sub>\*</sub> and t<sub>\*</sub>, are chosen before the level j; only the starting scale ρ depends on j. The gain is Claim 4 (gap): once $`V(r)\le2\delta_0+\varepsilon`$ is known, V(r) is in fact at most ε, so that errors do not accumulate.
2. **Sections 6.3–6.6 (Proposition F).** All constants must be independent of the level j. This is why the masses are compared at all levels at the same time (6.4), and why one passes to the fibre of a single point ξ<sub>\*</sub> (6.5). Torsion freeness is used in 6.6.
3. **Lemma 3.4(ii), Lemma 2.3(c), inequality (5.6).** The distribution of the pair $`(x+\alpha(y),x)`$, $`(x,y)\inℝ\times E`$, need not be absolutely continuous. One needs bounded functions and the Rajchman property (R). Therefore Lemma 3.2 (P<sub>s</sub> preserves sup bounds) is needed, and in Lemma 5.1(c) the inequality (5.6) is first proved for bounded approximations and then extended by almost everywhere convergence, not by convergence in L<sup>1</sup>.
4. **Lemma 4.3 (existence of an extremizer).** The diagonal sequence is bounded only in L<sup>2</sup>. Lemma 4.2 (truncation) repairs this, again by (R).
5. **Lemma 4.4 and Proposition 4.5** (dichotomy, and the step $`s\mapsto s^{1/2}`$).

## 11. What is new and what is due to others

* The problem and the operator are from J. Bourgain's paper (J. Anal. Math. 50 (1988), 169–181), which I know only through a quotation. The condition (\*) and the remark that it is necessary for (K) were given to me together with the statement.
* Quoted theorems:
  * T. Tao, *Product set estimates for non-commutative groups*, arXiv:math/0601431v3 (26 Oct 2011), Theorem 5.2 (Balog–Szemerédi–Gowers theorem);
  * G. Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, arXiv:1101.3507v3 (24 Jun 2011), Theorem 1.2 (Plünnecke–Ruzsa inequality, there attributed to Ruzsa);
  * B. Green and I. Z. Ruzsa, *Freiman's theorem in an arbitrary abelian group*, arXiv:math/0505198v2 (7 Feb 2006), Theorem 1.1 (for torsion free groups this is Freiman's theorem).

  I read the statements in these arXiv versions. According to Crossref the three papers have appeared in Combinatorica 28 (2008), 547–594, Combinatorica 32 (2012), 721–733, and J. London Math. Soc. 75 (2007), 163–175; I have not compared the journal versions. All three theorems are used only in Lemma 6.1. No unrefereed text is used.
* Standard facts used without reference: Banach–Alaoglu, Plancherel, Riemann–Lebesgue, Weierstrass approximation, Arzelà–Ascoli, Lebesgue differentiation, Kolmogorov's extension theorem for countable spaces, convergence of uniformly integrable martingales, König's lemma.
* The general scheme (van der Corput's inequality, reduction to almost periodic components, local analysis of their spectra) is that of the structure theory of multiple ergodic averages; no theorem from there is used. I have not found the lemmas of Sections 3–5, Proposition F and Proposition R in the literature, but I have not made a systematic search for them.

## Appendix. An example with |E| > 0 in which (\*) holds

The Appendix is not used in the proof of Theorem 1. It shows that Theorem 1 is not void, and that it applies to sets E without interior points on which α is not locally constant.

**Proposition A.** There are α ∈ C<sup>∞</sup>(ℝ) and $`\tau\in C_c^\infty(ℝ)`$ such that (\*) holds, $`E=\{\tau\ne0,\ \alpha'=0\}`$ is a compact set without interior points, |E| = 2/3, and α is not constant on E∩J for any open interval J that meets E.

*Proof.* For k ≥ 1 let N<sub>k</sub> = 2<sup>k</sup>, $`M_k=N_1N_2\cdots N_k=2^{k(k+1)/2}`$, M<sub>0</sub> = 1, $`g_k=4^{-k}/(M_{k-1}(N_k-1))`$, and for k ≥ 0 let $`\ell_k=M_{k+1}^{-(k+1)}`$.

*The set E.* Let $`E_0=[0,1]`$. If E<sub>k−1</sub> is a union of M<sub>k−1</sub> disjoint compact intervals of equal length, we remove from each of them N<sub>k</sub>−1 open intervals of length g<sub>k</sub> (the gaps of stage k) in such a way that N<sub>k</sub> compact intervals of equal length remain. Let E<sub>k</sub> be the union of the M<sub>k</sub> remaining intervals (the intervals of stage k). Then $`|E_k|=|E_{k-1}|-4^{-k}\ge2/3`$, so the construction can be continued, and the intervals of stage k have length at most 1/M<sub>k</sub>. Let $`E=\bigcap_kE_k`$. This is a compact set without interior points, and |E| = 2/3.

*The function α.* Let $`\chi:ℝ\to[0,1]`$ be smooth with χ = 0 on (−∞,0], χ = 1 on [1,∞) and χ′ > 0 on (0,1). Let U<sub>I</sub>, where I runs through the intervals of all stages k ≥ 1, be independent random variables, uniformly distributed in [0,1]. Let $`\varphi_k:[0,1]\to[0,1]`$ be equal to U<sub>I</sub> on each interval I of stage k, and let $`\varphi_k(y)=U_I+(U_{I'}-U_I)\,\chi((y-p)/g)`$ on the component (p,p+g) of $`[0,1]\setminus E_k`$ between two neighbouring intervals I (left) and I′ (right) of stage k. These components are gaps of stages at most k, and $`g_1\ge g_2\ge\cdots`$; so g ≥ g<sub>k</sub> and $`|\varphi_k^{(r)}|\le C_rg_k^{-r}`$ for all r ≥ 0. Put
```math
\alpha=\sum_{k\ge1}\ell_{k-1}\varphi_k\quad\text{on }[0,1],\qquad\alpha(y)=\alpha(0)+e^{1/y}\ (y<0),\qquad\alpha(y)=\alpha(1)+e^{-1/(y-1)}\ (y>1).
```
As $`\ell_{k-1}=M_k^{-k}`$ and $`g_k^{-1}\le4^kM_k`$, we have $`\sum_k\ell_{k-1}g_k^{-r}\le\sum_k4^{kr}M_k^{r-k}<\infty`$ for all r. So $`\alpha\in C^\infty([0,1])`$. All derivatives of φ<sub>k</sub> vanish on E<sub>k</sub>, so all derivatives of α vanish on E, in particular at 0 and 1. Hence α ∈ C<sup>∞</sup>(ℝ), and α′ ≠ 0 outside [0,1].

Let (p,p+g) be a gap of stage k. On it φ<sub>i</sub> is constant for i < k, so $`\alpha'(y)=g^{-1}\chi'((y-p)/g)\,Z`$ with $`Z=\alpha(p+g)-\alpha(p)=\sum_{i\ge k}\ell_{i-1}(U_{I'_i}-U_{I_i})`$, where I<sub>i</sub> and I<sub>i</sub>′ are the intervals of stage i with right endpoint p and left endpoint p+g. The distribution of Z has no atoms. So almost surely Z ≠ 0 for all gaps. Then {α′ = 0} = E. Take $`\tau\in C_c^\infty(ℝ)`$ with τ = 1 on [0,1]; so $`E=\{\tau\ne0,\ \alpha'=0\}`$. An open interval J that meets E contains an interval of some stage, hence both endpoints of some gap. So α is not constant on E∩J.

*The condition (\*).* Let $`S(\xi,\eta)=\int_Ee(\xi\alpha(y)+\eta y)\,dy`$. The integral in (\*) is S(λ,m−λ), and $`|\lambda|+|m-\lambda|\ge|m|`$. So it is enough to show that almost surely S(ξ,η) → 0 as $`|\xi|+|\eta|\to\infty`$.

(a) *The region |ξ| ≤ |η|.* Here $`\xi\alpha(y)+\eta y=\eta(y+c\,\alpha(y))`$ with |c| ≤ 1. Let ε > 0 and choose F ∈ C<sub>c</sub><sup>1</sup> with support in the open set $`\{|\alpha'|<1/2\}\supset E`$ and $`\|F-1_E\|_{L^1}\le\varepsilon`$. Integration by parts gives
```math
|S(\xi,\eta)|\le\varepsilon+\Big|\int F(y)\,e(\eta(y+c\,\alpha(y)))\,dy\Big|\le\varepsilon+\frac1{2\pi|\eta|}\int\Big|\Big(\frac{F}{1+c\,\alpha'}\Big)'\Big|\,dy\le\varepsilon+\frac{C(F,\alpha)}{|\eta|} .
```

(b) *The region |η| ≤ |ξ|.* For k ≥ 1 let R<sub>k</sub> be the set of all (ξ,η) with $`k/\ell_{k-1}\le|\xi|\le(k+1)/\ell_k`$ and |η| ≤ |ξ|. These sets cover all (ξ,η) with |η| ≤ |ξ| and $`|\xi|\ge1/\ell_0`$. Let $`(\xi,\eta)\in R_k`$. For y ∈ E∩I, I an interval of stage k, the number $`\alpha(y)-\ell_{k-1}U_I`$ depends only on random variables of stages different from k. So
```math
S(\xi,\eta)=\sum_{I}e(\xi\ell_{k-1}U_I)\,Y_I,\qquad|Y_I|\le1/M_k,
```
where I runs through the M<sub>k</sub> intervals of stage k and the Y<sub>I</sub> depend only on random variables of stages different from k. We fix the values of the latter. The conditional expectation of S(ξ,η) is at most $`|\int_0^1e(\xi\ell_{k-1}u)\,du|\le1/(\pi|\xi|\ell_{k-1})\le1/k`$. By Hoeffding's inequality, applied to the real and to the imaginary part, S(ξ,η) differs from its conditional expectation by more than 2/k with probability at most $`4\exp(-M_k/(2k^2))`$.

Let G<sub>k</sub> be a maximal subset of R<sub>k</sub> whose points have mutual distances at least 1/k. It has at most $`C(k^2/\ell_k)^2`$ elements, and $`\log(1/\ell_k)=(k+1)\log M_{k+1}=O(k^3)`$, while $`M_k=2^{k(k+1)/2}`$. So $`\sum_k|G_k|\cdot4\exp(-M_k/(2k^2))<\infty`$. By the Borel–Cantelli lemma, almost surely |S| ≤ 3/k on G<sub>k</sub> for all large k. Since 0 ≤ α ≤ 1 on E, both partial derivatives of S are at most 2π in absolute value. So almost surely $`|S|\le(3+4\pi)/k`$ on R<sub>k</sub> for all large k. □

