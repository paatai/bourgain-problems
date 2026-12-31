*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, Sections 0, 4 and 5 (Theorems 10 and 11, Example 4.4, Proposition 12). Its findings 1 to 7 are carried out in the published version. The same agent wrote report B on the first note (`AUDIT-COMPLEMENTED-SUBSPACES-H-INFINITY-B.md`). sha256 of the original report: 6887e01cd9c3e77bcf8d9d90bb3a289776a3f9f2c5b47f41e36d158c312acd88.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit B of `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`: Sections 4 and 5 (definition "charges the outer boundary", Theorems 10 and 11, Proposition 12)

**Object.** The audited version of `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, 34553 bytes, sha256 `ec13d33a155110ec5099a2e71dc0cdc9a56cd897a212968be89ce79ddb41aa74` (checked).

**Scope.** Section 0 from the definition of "ψ charges the outer boundary" on, Sections 4 and 5 completely, and the items of Sections 6 and 7 that belong to them. From the first note I take as given Theorem 1, (P), (LR), (W) and $`A^{-\alpha}\cong l^\infty`$ (Example 3.2 there); I compared all quotations in this part with its text. I did not look at any report of another reader of this text, nor at the author's own notes.

## 1. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| Definition of "charges the outer boundary"; G<sub>ψ</sub>, (5), simple connectivity | **VALID** | No hidden assumption on the closure of $`\psi(𝔻)`$. |
| Lemma 4.1 | **VALID** | One line of reason may be added (finding 2). |
| (6) and the sentence after it | **VALID WITH MINOR FIXES** | The mathematics is correct; one sentence is garbled (finding 1). |
| Lemma 4.2 (i), (ii), (iii) | **VALID** | In (ii) continuity of $`\psi`$ alone would not suffice; the text does not claim it. |
| Lemma 4.3 | **VALID** | Second derivation by a different route in Section 4. |
| Theorem 10 | **VALID** (given Theorem 1) | The constant is $`3\lVert f\rVert/\lvert c_0\rvert`$, independent of $`k`$ and $`\varepsilon`$. |
| Theorem 11 with (a) and (b) | **VALID** (given Theorem 1 and (P)) | Only boundedness of $`d`$ is used. |
| Example 4.4 | **VALID** | No conflict with Theorem 10 or with Theorem 3. |
| Proposition 12 | **VALID** | Every condition of the inductive choice can be met when it is imposed. |
| Sentence after Proposition 12 | **VALID** | A few redundant words (finding 3). |
| Items of Sections 6 and 7 of this part | **VALID WITH MINOR FIXES** | The statements are correct; two credits should be added (findings 5 and 6). |
| **Part B as a whole** | **VALID WITH MINOR FIXES** | No gap and no mathematical error. The fixes are one sentence and two credits. |

No constant is used before it is chosen. In Lemma 4.3 the order is $`\zeta_0,c_0`$; then $`k,\varepsilon`$; then $`r`$ (hence $`w,\eta,b`$); then $`j`$. It is essential that $`r`$ comes before $`j`$, and the text has this order. In Section 5 the numbers $`n_j,M_j,\varepsilon_j`$ are fixed for all $`j`$ before the first point is chosen; this is also essential, and the text has it. I found no sentence that claims more than is proved, and no unstated genericity or smallness assumption. My attempts to break the statements failed; they are listed in Sections 3 and 5.

## 2. Findings

Finding 1 must be corrected. Findings 5 and 6 should be corrected. Findings 2, 3, 4 and 7 are recommendations. None of them changes a statement or a step of a proof. Corrected texts are in the notation of the text. The author should look at the sources named in findings 5 to 7 before citing them; my reading status is in Section 6.

**Finding 1. Section 4, sentence before (6).** *Seriousness: language slip, must be corrected.* "As ψ(ζ) ∈ V̄ is contained in the closure of G_ψ" is garbled. Corrected text:

> As ψ(ζ) ∈ V̄ whenever the radial limit exists, and V̄ is contained in the closure of G_ψ, there is no third case. Hence

**Finding 2. Proof of Lemma 4.1, "This is the interior of the Jordan curve {|Φ| = 1+1/j}".** *Seriousness: clarification, recommendation.* The connectedness of W_j uses that L is connected. Text to add:

> W_j is open, because its complement {z ∈ U : |Φ(z)| ≥ 1+1/j} is closed. It is connected, because L is connected and the closure of the connected set {z ∈ U : |Φ(z)| < 1+1/j} meets L. The complement of the curve is the union of W_j and of the connected unbounded set {z ∈ U : |Φ(z)| > 1+1/j}; so W_j is its bounded component.

**Finding 3. Section 0, last sentence before Section 1.** *Seriousness: wording, recommendation.* "for every such sequence with infinitely many E_j": the sequences of Proposition 12 are infinite by hypothesis. Corrected text:

> then for every such sequence the space (⊕E_j)\_∞ is isomorphic to l^∞ or to H^∞.

**Finding 4. Section 5 (a), "We may therefore assume that …".** *Seriousness: clarification, recommendation.* From here on P_j denotes new projections, and "‖R‖ ≤ sup‖P_j‖" in (c) refers to them. Their uniform bound should be part of the assumption. Corrected text:

> We may therefore assume that P_j is w\*-continuous, P_j(z^{n_j}H^∞) = 0, n_j ≥ 1, and sup_j‖P_j‖ < ∞ (the new projections have norm ≤ 12C).

**Finding 5. Section 7, missing credit for the construction in Section 5.** *Seriousness: attribution, should be corrected.* Section 7 cites Wojtaszczyk's paper only for projections of norm one. But the scheme of Section 5 (b), (c), with functions $`F_j`$ that peak at points $`\zeta_j\to1`$ and $`J(x_j)=\sum_jF_j\cdot(x_j\circ h_{z_j})`$, is a variant of his proof that $`H^\infty`$ contains a complemented copy of its $`l^\infty`$-sum. Moreover, that $`(\bigoplus E_j)\_\infty`$ is isomorphic to a complemented subspace of $`H^\infty`$ follows from (W) alone. What Proposition 12 adds is a w\*-continuous projection with $`BH^\infty`$ in its kernel. Text to add:

> * If the E_j are uniformly complemented in H^∞, then (⊕E_j)\_∞ is complemented in l^∞(H^∞) by coordinatewise projection, so by (W) it is isomorphic to a complemented subspace of H^∞; P. Wojtaszczyk uses this argument in the proof of his Theorem 1.7 (Studia Math. 65 (1979), pp. 152–153). The construction in Section 5 is a variant of the proof of his Proposition 1.5 (pp. 151–152). There a_n → 1 are points of T, f_n are functions in the disc algebra with f_n(a_m) = δ\_{nm}, ‖f_n‖ = 1 and |f_n| < 2^{-n-1} outside disjoint discs around the a_n, and the projection is f ↦ Σ_n f_n·(f̂∘r_n), where r_n is a retraction of the maximal ideal space into the fibre over a_n. Here the fibres are replaced by neighbourhoods of points z_j of D. This makes P w\*-continuous and gives BH^∞ ⊂ ker P.

**Finding 6. Section 7, item on Farrell and Rubel–Shields.** *Seriousness: attribution, should be corrected (small).* What is said there is correct. But by (5) the boundary of G<sub>ψ</sub> is also the boundary of the unbounded domain $`U`$, so Farrell's Theorem A applies to G<sub>ψ</sub> itself, and a published theorem gives exactly the polynomials that the proof of Lemma 4.3 needs. The domain G<sub>ψ</sub> is known too. Text to add:

> By (5), ∂G_ψ is also the boundary of the unbounded domain U; so Farrell's Theorem A applies to G_ψ. The form used here (polynomials p_j → h_{F(w)}∘χ in G_ψ with |p_j| < 1 on the closure of G_ψ) is a special case of Theorem 1 of M. Thompson and J. L. Walsh, *Approximation with auxiliary conditions*, J. Math. Mech. 13 (1964), 1015–1019, which is proved there by the same method. For B = ψ(D) the domain G_ψ is the domain B¹ of D. Sarason, *Weak-star generators of H^∞*, Pacific J. Math. 17 (1966), 519–528, pp. 520–521, where Farrell's theorem is stated for arbitrary bounded domains B.

**Finding 7. Section 7, special cases of Theorems 10 and 11 that follow from known results.** *Seriousness: information for the reader, recommendation.* Text to add:

> For w\*-closed X, Theorem 10 follows from Theorem 3 of the first note and Farrell's theorem, because fF^n ∈ X for F = χ∘ψ. If ψ is a nonconstant finite Blaschke product and X is w\*-closed, X ≅ H^∞ follows from the Beurling–Lax–Halmos theorem and (W). If ψ is a nonconstant finite Blaschke product, Theorem 11(b) also follows from C. F. Schubert, *Invariant subspaces with invariant complements*, Proc. Amer. Math. Soc. 22 (1969), 85–90, Theorem 2.1, and (W).

The derivation from Schubert's theorem is in Section 6 below.

## 3. Line-by-line check

### 3.1 The domain G<sub>ψ</sub> and (5)

$`V=\psi(𝔻)`$ is open, connected and bounded, so $`U`$ is well defined.

* *$`L`$ is compact and connected.* A component $`W`$ of $`ℂ\setminus\overline V`$ has $`\partial W\subset\overline V`$: a boundary point of $`W`$ outside $`\overline V`$ would lie in a component that meets $`W`$, hence in the open set $`W`$. If $`W`$ is bounded, then $`\partial W\ne\emptyset`$, and $`\overline W`$ is connected and meets $`\overline V`$. So $`L`$ is a union of connected sets that all meet the connected set $`\overline V`$.
* *$`\psi(𝔻)`$ lies in one component of $`\mathrm{int}\,L`$.* $`V`$ is open, contained in $`L`$, and connected. Nothing else about $`\overline V`$ is used.
* *$`\partial G_\psi\subset\partial L`$.* $`L`$ is closed, so $`\partial G_\psi\subset L`$. A point of $`\partial G_\psi`$ in $`\mathrm{int}\,L`$ would lie in a component of $`\mathrm{int}\,L`$ that is open and meets G<sub>ψ</sub>, hence in G<sub>ψ</sub>, which is open. Impossible.
* *$`\partial U\subset\partial G_\psi`$.* $`\partial U\subset\overline V\subset\overline{G_\psi}`$, and $`\partial U=\partial L`$ is disjoint from $`\mathrm{int}\,L\supset G_\psi`$.
* *Simple connectivity.* For a Jordan curve $`\gamma\subset G_\psi`$ the connected unbounded set $`U`$ is disjoint from $`\gamma`$, so it lies in the exterior. The interior of $`\gamma`$ is therefore an open subset of $`L`$, and together with $`\gamma`$ it is a connected subset of $`\mathrm{int}\,L`$ that meets G<sub>ψ</sub>. A plane domain that contains the interior of each of its Jordan curves is simply connected.

Tests: $`V`$ an annulus $`1/2<|z|<1`$ (then $`G_\psi=𝔻`$, and the inner circle is not part of the outer boundary); $`𝔻`$ minus a closed disc that touches $`𝕋`$ from inside; $`𝔻\setminus\{0\}`$; $`𝔻`$ minus the spiral of Example 4.4 (dense in $`𝔻`$); lakes of Wada, where $`V`$ is one bounded lake, $`U`$ the unbounded one, and a third lake is another component of $`\mathrm{int}\,L`$ with the same boundary. (5) holds in all cases, and the proof covers them.

### 3.2 Lemma 4.1

* $`\Phi`$ exists: $`U\cup\{\infty\}`$ is a domain on the sphere with connected complement $`L`$, and $`L`$ has more than one point.
* $`W_j`$ is the bounded component of the complement of an analytic Jordan curve (finding 2), hence bounded and simply connected. The $`W_j`$ decrease, and $`\bigcap W_j=L`$ because $`|\Phi|>1`$ on $`U`$.
* *Kernel.* If a domain $`K\ni\psi(0)`$ has the property that each of its compact subsets lies in $`W_j`$ for large $`j`$, then $`K\subset\bigcap W_j=L`$, so $`K\subset\mathrm{int}\,L`$ and $`K\subset G_\psi`$. Conversely G<sub>ψ</sub> has the property. The same holds for every subsequence. The kernel is neither a point nor the plane, so Carathéodory's theorem applies with the stated normalisation and gives $`\chi_j^{-1}\to\chi^{-1}`$ locally uniformly in $`𝔻`$.
* *From $`\chi_j^{-1}`$ to $`\chi_j`$.* For a limit function $`\chi_\infty`$ of a subsequence, $`\chi_\infty(\psi(0))=0`$ and $`|\chi_\infty|\le1`$, so $`|\chi_\infty|<1`$ by the maximum principle. Hence for fixed $`z\in G_\psi`$ the points $`\chi_j(z)`$ stay in a compact subset of $`𝔻`$, and $`z=\chi_j^{-1}(\chi_j(z))\to\chi^{-1}(\chi_\infty(z))`$. By Montel the whole sequence converges locally uniformly.
* $`|\chi_j|<1`$ on $`L`$, because $`L\subset W_j`$. As $`L`$ is compact, the maximum is $`<1`$; this is needed for Runge's theorem with $`|p_j|\le1`$.

### 3.3 Formula (6)

If $`\psi(\zeta)\in\partial U=\partial G_\psi`$, then $`\psi(r\zeta)\in G_\psi`$ leaves every compact subset of G<sub>ψ</sub> as $`r\to1`$, so $`|F(r\zeta)|\to1`$, because $`\chi`$ is a homeomorphism of G<sub>ψ</sub> onto $`𝔻`$. If $`\psi(\zeta)\in G_\psi`$, then $`F(r\zeta)\to\chi(\psi(\zeta))\in𝔻`$. There is no third case. The exceptional null set consists of the points where the radial limit of $`\psi`$ or of $`F`$ does not exist. The set $`\{\zeta:\psi(\zeta)\in\partial U\}`$ is a Borel set, because the radial limit is a Borel function on a Borel set of full measure and $`\partial U`$ is closed.

### 3.4 Lemma 4.2

* (i) $`\{|z|>\lVert\psi\rVert\}\subset U`$. A point of $`\overline V`$ of modulus $`\lVert\psi\rVert`$ is a limit of points of $`U`$ and is not in $`U`$.
* (ii) $`\psi'\in H^1`$ holds if and only if $`\psi`$ is continuous on the closed disc and absolutely continuous on $`𝕋`$. Then $`\overline V=\psi(\overline{𝔻})`$. As $`\partial U`$ is disjoint from $`\mathrm{int}\,L\supset V`$, $`\partial U\subset\psi(𝕋)`$ and $`\psi(A)=\partial U`$ with the closed set $`A`$. *Length:* a vertical line that meets the bounded domain G<sub>ψ</sub> also meets $`\partial G_\psi=\partial U`$; so the projection of $`\partial U`$ to the real axis contains an interval, and projections do not increase linear measure. *Null sets:* for a null set $`N`$ and $`\varepsilon>0`$ take an open set $`O\supset N`$ in $`𝕋`$ with $`\int_O|d\psi|<\varepsilon`$; the images of the component arcs $`I`$ of $`O`$ cover $`\psi(N)`$ and have diameters $`\le\int_I|d\psi|`$. So $`\psi(N)`$ has linear measure 0, and $`A`$ is not a null set. A rational function in $`H^\infty`$ has no pole on $`𝕋`$, because it is bounded near $`𝕋`$; so $`\psi'`$ is bounded.
* (iii) The interior $`V`$ of a Jordan curve is bounded, its closure has connected complement, and the homeomorphic extension of $`\psi`$ maps $`𝕋`$ onto $`\partial V=\partial U`$. All of $`𝕋`$ is in the set (6).

Continuity of $`\psi`$ on the closed disc would not suffice in (ii): by the Rudin–Carleson theorem there is $`\psi`$ in the disc algebra that maps a closed null set onto $`𝕋`$ and has $`|\psi|<1`$ elsewhere. The text does not claim this.

### 3.5 Lemma 4.3

* *Choice of $`\zeta_0`$.* $`q\ne0`$ a.e. on $`𝕋`$ and $`m(E)>0`$, so almost every point of $`E`$ is admissible. $`\zeta_0`$ and $`c_0`$ depend on $`\psi`$ and $`q`$ only.
* *Properties of $`\eta`$.* $`|F(w)|<1`$; $`h_{F(w)}`$ is continuous on the closed disc and maps $`𝕋`$ to $`𝕋`$; so $`|\eta|=1`$ a.e. on $`E`$, $`|\eta|\le1`$, $`\eta(w)=0`$.
* *Norm of $`b`$.* For $`x\in H^\infty`$, $`l\ge1`$: $`\int x\eta^lP_w\,dm=x(w)\eta(w)^l=0`$. So the terms with negative index may be added, and $`b(x)(u)=\int x\,𝒱(u,\eta)P_w\,dm`$ for $`|u|=1`$. $`|𝒱(u,\cdot)|`$ is continuous on the closed disc and subharmonic, $`\eta\circ\kappa_w`$ maps $`𝔻`$ into $`𝔻`$ and fixes 0, and $`P_wm`$ is the image of $`m`$ under $`\kappa_w`$. Littlewood's principle on circles of radius $`\rho<1`$ and $`\rho\to1`$ give $`\lVert b\rVert\le\lVert V\rVert_1\le3`$, for all $`k`$ and $`r`$.
* *Limit.* For $`0\le j\le k`$, $`0\le l\le2k`$ let $`\eta^{[n]}=\eta^n`$ for $`n\ge0`$ and $`\eta^{[n]}=\overline\eta^{\,|n|}`$ for $`n<0`$. Then $`\int\eta^{[j-l]}P_w\,dm=\delta_{jl}`$, and $`\eta^j\overline\eta^{\,l}-\eta^{[j-l]}`$ vanishes a.e. on $`E`$ and has modulus $`\le1`$ elsewhere. So

  $`\displaystyle \Bigl|\int q\,\eta^j\overline\eta^{\,l}P_w\,dm-c_0\delta_{jl}\Bigr|\le\int|q-c_0|P_w\,dm+|c_0|\int_{𝕋\setminus E}P_w\,dm .`$

  Both terms tend to 0 for $`r\to1`$ (Lebesgue point of $`q`$, density point of $`E`$). As $`v_j=1`$ for $`j\le k`$, $`b(q\eta^j)\to c_0z^j`$, uniformly on the unit ball of $`A_k`$, because $`k`$ is fixed.
* *Runge.* $`ℂ\setminus L=U`$ is connected, and $`h_{F(w)}\circ\chi_j`$ is analytic in $`W_j\supset L`$ and has maximum modulus $`\mu_j<1`$ on $`L`$. Approximation with error $`\min(1/j,1-\mu_j)`$ gives $`|p_j|\le1`$ on $`L`$.
* *Passage to $`\eta`$.* $`\psi(z)\in G_\psi`$ for $`z\in𝔻`$, so $`\varphi_j=p_j\circ\psi\to\eta`$ pointwise in $`𝔻`$, with $`|\varphi_j|\le1`$. Bounded pointwise convergence in $`𝔻`$ is w\*-convergence. The kernels $`\overline\eta^{\,l}P_w`$ are in $`L^1(𝕋)`$, $`b`$ does not depend on $`j`$, and $`A_k`$, $`A_{2k}`$ are finite-dimensional; so the operators $`g\mapsto b(q\cdot(g\circ\varphi_j))`$ converge in norm. This gives (7). $`\varphi`$ is a polynomial in $`\psi`$ of norm $`\le1`$.

### 3.6 Theorems 10 and 11

* *Theorem 10.* $`g\circ\varphi`$ is a polynomial in $`\psi`$, so $`a(g)`$ is a finite combination of the $`f\psi^n`$ and lies in $`X`$; $`\lVert g\circ\varphi\rVert\le\lVert g\rVert`$ as $`|\varphi|\le1`$. With $`b/c_0`$ and $`\varepsilon/|c_0|`$ in place of $`b`$ and $`\varepsilon`$ the definition in the first note is satisfied with $`C=3\lVert f\rVert/|c_0|`$. For $`X\ne\{0\}`$ with $`\psi X\subset X`$ take $`0\ne f\in X`$.
* *Theorem 11.* From $`d(\psi f)=\psi d(f)`$ and linearity, $`d(p(\psi)f)=p(\psi)d(f)`$ for polynomials $`p`$. Only this is used, so it is important that $`\varphi`$ is a polynomial in $`\psi`$ and not just a w\*-limit; the text has this right. Then $`b(d(a(g)))=b(q\cdot(g\circ\varphi))`$, and "the $`A_k`$ factor uniformly through $`d`$" is the definition with $`T=d`$, $`Y=H^\infty`$.
* (a) $`d=dP+d(I-P)=dP`$, so $`\mathrm{id}=\beta_1d\alpha_1=(\beta_1d|\_X)(P\alpha_1)`$ with bounded factors, and $`X`$ is complemented; this is the hypothesis of (P).
* (b) $`PH^\infty`$ and $`\ker P=(I-P)H^\infty`$ are complemented and invariant.
* *Consistency check of (a).* Let $`\theta`$ be an interpolating Blaschke product with infinitely many zeros and $`P`$ a projection with kernel $`\theta H^\infty`$. Its range is $`\cong l^\infty`$, so (a) says that no $`d\ne0`$ commuting with $`z`$ vanishes on $`\theta H^\infty`$. Direct proof: such a $`d`$ vanishes on $`\theta b_a^{-1}H^\infty`$ for each zero $`a`$ ($`b_a`$ the Blaschke factor), hence it factors through $`l^\infty/c_0`$. There $`z`$ acts as multiplication by a unimodular function, so it is invertible with inverse of norm 1, and the range of $`d`$ lies in $`\bigcap_nz^nH^\infty=\{0\}`$.

### 3.7 Example 4.4

* *Representation.* Let $`z\in V`$; $`z\ne0`$ since $`0\in\Gamma`$. Fix an argument $`\theta`$ of $`z`$. The numbers $`\varrho(\theta+2\pi j)`$, $`j\inℤ`$, increase from $`-\infty`$ to 1, so there is exactly one $`j`$ with $`\varrho(\theta+2\pi(j-1))\le|z|<\varrho(\theta+2\pi j)`$. Put $`t=\theta+2\pi j`$; then $`t>0`$. Equality on the left would give $`t-2\pi>0`$ and $`z\in\Gamma`$.
* *Converse.* $`se^{it}=\varrho(t')e^{it'}`$ with $`t'\ge0`$ would give $`t'\equiv t`$ mod $`2\pi`$ and $`t-2\pi<t'<t`$.
* *Topology.* The parameter set lies between the graphs of two continuous functions of $`t\in(0,\infty)`$, the lower one being strictly smaller; so it is homeomorphic to an open strip. The map is a bijective local homeomorphism onto $`V`$. So $`V`$ is open, connected and simply connected, and $`t`$ is a continuous branch of the argument.
* *Inequalities.* $`|z|<\varrho(t)`$ gives $`1-|z|>e^{-\lambda t/(2\pi)}`$, and $`|z|>\varrho(t-2\pi)`$ gives $`1-|z|<e^{\lambda}e^{-\lambda t/(2\pi)}`$. Since $`|z^{i\mu}|=e^{-\mu t}=(e^{-\lambda t/(2\pi)})^\alpha`$, both inequalities for $`|z^{i\mu}|`$ follow.
* *Norms.* $`\Gamma`$ has empty interior, so the supremum of the continuous function $`(1-|z|)^\alpha|g|`$ over $`V`$ is $`\lVert g\rVert_\alpha`$. The norm equivalence follows, $`X`$ is closed because $`A^{-\alpha}`$ is complete, and $`\psi\cdot(gz^{i\mu})\circ\psi=((zg)z^{i\mu})\circ\psi`$.
* *$`A^{-\alpha}\cong l^\infty`$.* The space and the weight $`(1-|z|)^\alpha`$ are those of Example 3.2 of the first note, and the argument there works for every $`\alpha>0`$. $`X`$ is injective, hence complemented, and $`l^\infty\not\cong H^\infty`$.
* *No contradiction.* $`\overline V`$ is the closed disc and $`\partial U=𝕋`$. A radial limit $`\psi(\zeta)\in𝕋`$ is impossible: along the image of the radius, $`|z|\to1`$ forces the continuous argument $`t`$ to tend to $`\infty`$, so the image winds around 0 infinitely often. So $`|\psi|<1`$ a.e., and neither Theorem 10 nor Theorem 3 of the first note applies. By Lemma 4.2, $`\psi'\notin H^1`$ (the spiral has infinite length), and $`V`$ is not a Jordan domain. *Independent confirmation that $`𝕋`$ has harmonic measure 0:* $`z^{i\mu}\circ\psi\in H^\infty`$ is not 0, but it would have radial limit 0 wherever $`|\psi|\to1`$.

### 3.8 Proposition 12

* *(a) Reduction.* (LR) with $`G=P_j`$, $`F=D_0=E_j`$, $`\delta=1`$ gives $`P'\_j`$. $`V_n`$ is w\*-continuous, $`\lVert V_n\rVert\le3`$, and it vanishes on $`z^{2n}H^\infty`$, because $`v_{2n}=0`$. As $`P'\_j`$ has finite-dimensional range, $`P'\_jV_n\to\mathrm{id}`$ in norm on $`E_j`$. $`S^{-1}P'\_jV_n`$ is the identity on $`E_j`$, maps into $`E_j`$, and has norm $`\le2\cdot2C\cdot3`$. With $`n_j=2n`$, (8) holds with $`M_j=\max(1,\sum_{l<n_j}2^l\lVert P_jz^l\rVert)`$.
* *(b) The functions $`F`$.* $`|(1+\bar\zeta z)/2|\le1`$ with equality only at $`\zeta`$, and $`|1-z|/|1-\zeta|`$ is close to 1 near $`\zeta`$; so $`\sup|F|\to1`$ and $`F\to0`$ uniformly off each neighbourhood of $`\zeta`$.
* *(b) Order.* (1) $`\zeta_j`$ and $`O_j`$ are chosen close to 1; this is possible, because $`F_i(1)=0`$ and $`Q_i`$ is a compact subset of $`𝔻`$ for the finitely many $`i<j`$, and because $`\varepsilon_j`$ is already fixed. (2) $`N`$ depends on $`\zeta_j,O_j,\varepsilon_1,\dots,\varepsilon_{j-1}`$. (3) $`r_j`$ depends on $`F_j,O_j,n_j,\varepsilon_j`$; it exists, because $`Q_j`$ shrinks to $`\zeta_j`$ as $`r_j\to1`$ and $`F_j(\zeta_j)=1`$. For $`i<j`$ we have $`z_i\in Q_i`$, $`z_j\in Q_j\subset O_j`$ and $`O_j\cap Q_i=\emptyset`$; so the points are different.
* *(9).* A point $`z\ne1`$ is in no $`O_j`$ with $`j\ge2/|z-1|`$, and 1 is in no $`O_j`$. The sum is at most $`2+\tfrac12`$. On $`Q_j`$: for $`i<j`$ use $`Q_j\subset O_j`$, for $`i>j`$ use $`Q_j\cap O_i=\emptyset`$ and the factor $`\varepsilon_j`$ in the choice of $`F_i`$. The sum is at most $`\varepsilon_j/2`$.
* *(c) Algebra.* $`P_jx_j=x_j`$ and $`h_{z_j}\circ\kappa_{z_j}=\mathrm{id}`$ give the formula for $`RJx-x`$; (8) gives $`\lVert RJ-\mathrm{id}\rVert\le M_j\cdot2\varepsilon_j=\tfrac12`$. Hence $`P^2=P`$, $`PH^\infty=J𝒵`$, $`J`$ is bounded below, and $`\ker P=\ker R`$.
* *(c) w\*-continuity.* Composition with an automorphism is w\*-continuous, and $`P_j`$ is w\*-continuous with finite-dimensional range; so is $`R`$ coordinatewise, and on bounded nets this is w\*-continuity into $`𝒵`$. For $`J`$: $`\sum_j|F_j(z)|<\infty`$ allows dominated convergence for bounded nets, and bounded nets in $`H^\infty`$ that converge pointwise in $`𝔻`$ converge w\*. Krein–Šmulian then gives w\*-continuity, and norm limits preserve it.
* *(c) Kernel.* $`\sum n_j(1-|z_j|)\le1`$. $`(Bf)\circ\kappa_{z_j}`$ has a zero of order $`\ge n_j`$ at 0, so $`R(Bf)=0`$.
* *Sentence after the proposition.* $`(\bigoplus E_j)\_\infty`$ contains $`l^\infty`$ (choose unit vectors in the $`E_j`$). $`\ker P`$ is w\*-closed and $`B`$ is a nonconstant inner function, so the implication is correct.
* *Both alternatives occur.* $`E_j=ℂ1`$ gives $`l^\infty`$. Wojtaszczyk's Theorem 1.7 gives uniformly complemented $`E_j`$ with $`(\bigoplus E_j)\_\infty\cong H^\infty`$. There is no conflict with Theorems 4 and 9: $`B`$ has infinitely many zeros.

### 3.9 Quotations from the first note

All are correct. Theorem 1 and the definition of "factor uniformly" are used with $`T=d`$ and with $`X`$; the reduction to $`bTa\approx c\,\iota_k`$ with $`|c|\ge c_0>0`$ is stated there. (P) and (LR) are used with their hypotheses. Theorem 3 there assumes $`\lVert\psi\rVert=1`$ and $`|\psi|=1`$ on a set of positive measure, so it is contained in Theorem 10 by Lemma 4.2 (i). The operator $`b`$ and the three properties of $`\eta`$ are those of Section 3 there. In Example 3.2 there, $`\psi`$ maps into $`𝔻`$ minus discs that accumulate only at $`𝕋`$, and $`|\psi|<1`$ a.e.; so it does not charge the outer boundary $`𝕋`$, as Section 6 says. The letter $`V`$ has two meanings; the text points this out.

## 4. Second derivation of Lemma 4.3 (with a substitute for Lemma 4.1)

This is the step I find most critical. The following proof does not use G<sub>ψ</sub>, $`\chi`$, Lemma 4.1, (5), (6), Carathéodory's kernel theorem or w\*-limits. It replaces the limit $`\chi_j\to\chi`$ by a uniform estimate: *on $`\partial U`$ the maps $`\chi_j`$ are already almost unimodular.*

Let $`\psi,V,U,L`$ be as in the text, $`E_0=\{\zeta\in𝕋:\psi(\zeta)\text{ exists and lies in }\partial U\}`$, $`m(E_0)>0`$, and $`q\in H^\infty\setminus\{0\}`$. Let $`W_1\supset W_2\supset\dots\supset L`$ be bounded simply connected domains with
```math
t_j:=\sup_{p\in\partial U}\,\mathrm{dist}(p,\partial W_j)\to0 .
```
The $`W_j`$ of the text have this property. Indeed, for $`\rho>0`$ cover $`\partial U`$ by finitely many discs of radius $`\rho`$ with centres $`p_i\in\partial U`$, and take $`u_i\in U`$ with $`|u_i-p_i|<\rho`$. For large $`j`$ no $`u_i`$ is in $`W_j`$. If $`p\in\partial U`$ and $`|p-p_i|<\rho`$, then $`p\in W_j`$, $`u_i\notin W_j`$, and $`|p-u_i|<2\rho`$; so $`\mathrm{dist}(p,\partial W_j)<2\rho`$. Let $`d_0=\mathrm{dist}(\psi(0),\partial L)>0`$, and let $`\chi_j:W_j\to𝔻`$ be conformal and onto with $`\chi_j(\psi(0))=0`$.

**Step 1.** *$`1-|\chi_j(p)|\le s_j:=4\sqrt{t_j/d_0}`$ for all $`p\in\partial U`$.* Let $`f=\chi_j^{-1}`$. The disc of radius $`d_0`$ about $`\psi(0)`$ is contained in $`L\subset W_j`$, so $`|f'(0)|\ge d_0`$ by Schwarz's lemma applied to $`\chi_j`$ on this disc. By the Koebe one-quarter and distortion theorems
```math
\mathrm{dist}(f(v),\partial W_j)\ge\tfrac14(1-|v|^2)|f'(v)|\ge\frac{d_0}4\,\frac{(1-|v|)^2}{(1+|v|)^2}\ge\frac{d_0}{16}(1-|v|)^2 .
```
Take $`v=\chi_j(p)`$; the left side is then $`\le t_j`$.

**Step 2.** $`F_j:=\chi_j\circ\psi`$ maps $`𝔻`$ into $`𝔻`$ and $`F_j(0)=0`$, so $`|F_j(w)|\le|w|`$. As $`\chi_j`$ is continuous on $`W_j\supset\overline V`$, $`F_j(\zeta)=\chi_j(\psi(\zeta))`$ and $`|F_j(\zeta)|\ge1-s_j`$ for $`\zeta\in E_0`$.

**Step 3 (order of the choices).** Let $`\zeta_0\in E_0`$ be a density point of $`E_0`$ and a Lebesgue point of $`q`$ with $`c_0:=q(\zeta_0)\ne0`$; this depends on $`q`$ and $`\psi`$ only. Let $`k,\varepsilon`$ be given and let $`\tau\in(0,1)`$ be a number that will be fixed in Step 4 and depends on $`k,\varepsilon,c_0`$ only. Choose $`r<1`$ such that for $`w=r\zeta_0`$
```math
\int|q-c_0|P_w\,dm\le\tau,\qquad\int_{𝕋\setminus E_0}P_w\,dm\le\tau .
```
Then choose $`j`$ with $`4s_j/(1-r)\le\tau`$. Put $`a=F_j(w)`$ and $`\eta=h_a\circ F_j`$. Then $`\eta(w)=0`$, $`|\eta|\le1`$, $`|a|\le r`$, and on $`E_0`$
```math
1-|\eta|^2=\frac{(1-|a|^2)(1-|F_j|^2)}{|1-\bar aF_j|^2}\le\frac{1+r}{1-r}\,2s_j\le\frac{4s_j}{1-r}\le\tau .
```
Hence $`\int(1-|\eta|^2)P_w\,dm\le2\tau`$.

**Step 4.** Let $`b(x)(u)=\sum_{l=0}^{2k}v_lu^l\int x\,\overline\eta^{\,l}P_w\,dm`$. As before $`\lVert b\rVert\le3`$, because only $`|\eta|\le1`$ and $`\eta(w)=0`$ are used, and $`b`$ is w\*-continuous. For $`0\le i\le k`$, $`0\le l\le2k`$, with the notation $`\eta^{[n]}`$ of Section 3.5,
```math
|\eta^i\overline\eta^{\,l}-\eta^{[i-l]}|\le1-|\eta|^{2\min(i,l)}\le k(1-|\eta|^2),\qquad\int\eta^{[i-l]}P_w\,dm=\delta_{il}.
```
So $`\bigl|\int q\,\eta^i\overline\eta^{\,l}P_w\,dm-c_0\delta_{il}\bigr|\le(1+2k|c_0|)\tau`$, and $`\lVert b(q\eta^i)-c_0z^i\rVert\le(2k+1)(1+2k|c_0|)\tau`$. For $`g\in A_k`$ the coefficients are bounded by $`\lVert g\rVert`$; so $`\lVert b(q\cdot(g\circ\eta))-c_0g\rVert\le(k+1)(2k+1)(1+2k|c_0|)\tau\lVert g\rVert`$. Fix $`\tau`$ so that this is $`\le\tfrac\varepsilon2\lVert g\rVert`$.

**Step 5.** $`h_a\circ\chi_j`$ is analytic in $`W_j`$ and has modulus $`<1`$ on the compact set $`L`$, whose complement is connected. By Runge's theorem there is, for each $`\tau'>0`$, a polynomial $`p`$ with $`|p|\le1`$ and $`|p-h_a\circ\chi_j|\le\tau'`$ on $`L`$. Put $`\varphi=p\circ\psi`$. Then $`\lVert\varphi\rVert\le1`$ and $`\lVert\varphi-\eta\rVert\le\tau'`$ *in norm*. So $`\lVert g\circ\varphi-g\circ\eta\rVert\le(k+1)^2\tau'\lVert g\rVert`$ for $`g\in A_k`$, and
```math
\lVert b(q\cdot(g\circ\varphi))-b(q\cdot(g\circ\eta))\rVert\le3\lVert q\rVert(k+1)^2\tau'\lVert g\rVert\le\tfrac\varepsilon2\lVert g\rVert
```
for small $`\tau'`$. This is (7). ∎

So Theorems 10 and 11 have a second proof, in which only the operator $`b`$ and Theorem 1 are common with the text. The two proofs agree in the order of the choices ($`r`$ before $`j`$), and both need $`\varphi`$ to be a polynomial in $`\psi`$.

*A further check for w\*-closed $`X`$.* By Lemma 4.1 and Runge's theorem $`F=\chi\circ\psi`$ is a bounded pointwise limit of polynomials in $`\psi`$ of norm $`\le1`$. So $`fF^n\in X`$ for all $`n`$, $`|F|=1`$ on $`E`$, and Theorem 3 of the first note gives $`X\cong H^\infty`$ directly.

## 5. Numerical tests (illustration only, not proof)

Scripts and outputs `num_*.py`, `num_*.out` are in `checks/second-audit-b`.

* **Lemma 4.3** for $`\psi=z+z^2`$, where the set (6) is $`\{|\arg\zeta|<2\pi/3\}`$, and $`q=1+z/2`$. An approximation $`\chi_n`$ of $`\chi`$, analytic near $`L`$, has $`1-|\chi_n\circ\psi|\le2.4\cdot10^{-10}`$ on $`E`$. For $`\zeta_0=1`$, $`k=3`$ and $`k=8`$, the largest coefficient of $`b(q\eta^i)-c_0z^i`$ is about 0.1, 0.01, 0.001, 0.0001 for $`1-r=10^{-1},\dots,10^{-4}`$, and $`\lVert b\rVert\approx1.436`$. For $`\zeta_0\notin E`$ ($`e^{2.5i}`$ and $`-1`$) there is no convergence. For a *fixed* coarser $`\chi_n`$ the error first falls and then grows as $`r\to1`$ (0.0105 at $`r=0.99`$, 0.42 at $`r=0.9999`$). This shows why $`r`$ must be chosen before $`j`$.
* **Example 4.4.** For four pairs $`(\alpha,\lambda)`$ and 1.6 million points the quotients $`|z^{i\mu}|/(1-|z|)^\alpha`$ fill the interval $`[e^{-\alpha\lambda},1]`$ and do not leave it. The formula for $`\arg z`$ agrees with continuation along 3822 random paths in $`V`$ (error $`4\cdot10^{-15}`$). *Norm equivalence:* for ten test functions and four pairs $`(\alpha,\lambda)`$ the ratio $`\lVert(gz^{i\mu})\circ\psi\rVert/\lVert g\rVert_\alpha`$ is between 0.727 and 1, inside the allowed interval. Functions that peak just outside the spiral give 0.080 for $`\alpha=1.5,\lambda=2`$ (lower bound 0.0498) and 0.42 for $`\alpha=\lambda=1`$ (lower bound 0.368). *Harmonic measure:* 20000 random walks on spheres from $`|z|=0.136`$ all end on $`\Gamma`$; the frequency of $`\max|z|>0.7`$ is 0.0002.
* **Proposition 12.** The inductive choice was carried out for $`n_j=2,1,3,2,3`$ with 500 digits. (9) holds with room: $`\sum|F_j|\le1.006`$, $`|F_j-1|\le0.91\,\varepsilon_j`$ and $`\sum_{i\ne j}|F_i|\le10^{-21}\varepsilon_j`$ on $`Q_j`$. For random $`x`$, $`\lVert RJx-x\rVert\le0.052\lVert x\rVert`$. $`\sum n_j(1-|z_j|)=2.4\cdot10^{-4}`$, and $`R(Bf)=0`$ up to about $`10^{-13}`$.

## 6. Credits and literature

**The credits of the text.** The credit to Farrell and to Rubel–Shields is correct: Farrell's Theorem A, p. 148 and Theorem 2.15 of Rubel–Shields (Carathéodory's theorem) and their main theorem (p. 145) say what the text says. Findings 5 and 6 add the missing sources. Today the result is called the Farrell–Rubel–Shields theorem (Carmona–Fedorovskiy, before Theorem 3.32).

**Is Theorem 10 known?** I found no form of Theorem 10 or of Theorem 11 in the literature. I searched on 31 December 2026 (UTC) in zbMATH (about 20 queries), OpenAlex (13, of which 5 were refused), arXiv (8) and the web (about 20) for complemented subspaces of $`H^\infty`$ or of the disc algebra that are modules or invariant under a multiplication operator, for invariant subspaces of multiplication operators on $`H^\infty`$, and for operators that commute with analytic Toeplitz operators. This agrees with the last paragraph of Section 7 of the text and does not prove that the theorems are new. What I found:

* *w\*-closed $`X`$.* For $`\psi=z`$ Beurling's theorem gives $`X=\theta H^\infty`$. For finite Blaschke products see finding 7.
* *Theorem 11 (b) for a finite Blaschke product $`\beta`$ of degree* $`n`$ follows from Schubert's Theorem 2.1. Let $`U:H^\infty(ℂ^n)\to H^\infty`$ be the isomorphism of Section 4 of the first note with $`U(zF)=\beta U(F)`$. Then $`Q=U^{-1}PU`$ commutes with $`z`$. If $`M`$ is the matrix with the columns $`Qe_i`$, then $`QF-MF\in z^NH^\infty(ℂ^n)`$ for all $`N`$ (split off the Taylor polynomial of $`F`$), so $`QF=MF`$ and $`M^2=M`$. By Schubert's theorem $`MH^2(ℂ^n)=AH^2(ℂ^p)`$, where the $`n\times p`$ matrix $`A`$ over $`H^\infty`$ can be completed to an invertible matrix $`\tilde A`$ over $`H^\infty`$. So $`\tilde A^{-1}M\tilde A`$ is an idempotent whose range on $`H^\infty(ℂ^n)`$ is $`H^\infty(ℂ^p)\oplus0`$. Hence $`PH^\infty\cong H^\infty(ℂ^p)`$, which is $`\{0\}`$ or $`\cong H^\infty`$ by (W). The same holds for $`I-P`$.
* *Exclusion of $`l^\infty`$ for ideals:* Gamelin–Kislyakov, already credited in the first note.
* *The isomorphism* $`A^{-\alpha}\cong l^\infty`$ used in Example 4.4 is classical. The bounded projection of $`L^\infty(𝔻)`$ onto the space is part of Theorem 1 of A. L. Shields and D. L. Williams, *Bounded projections, duality, and multipliers in spaces of analytic functions*, Trans. Amer. Math. Soc. 162 (1971), 287–302, and the introduction of arXiv:1609.00812 (3 September 2016) attributes the isomorphism to them. The first note has a complete argument, so this is information only.
* *An analogous role of the contact set:* J. Laitila, P. J. Nieminen, E. Saksman and H.-O. Tylli, *Rigidity of composition operators on the Hardy space H^p*, arXiv:1607.00113v1 (1 July 2016): for $`1\le p<\infty`$, $`p\ne2`$, $`C_\varphi`$ fixes a copy of $`\ell^2`$ in $`H^p`$ if and only if $`|\varphi|=1`$ on a set of positive measure. It does not treat $`H^\infty`$ and is not a form of Theorem 10.

**Reading status.** *Read in transcriptions at the quoted places:* Farrell, Bull. AMS 41 (1935), 707–711 (introduction, Theorems A and B); Thompson–Walsh 1964 (Theorem 1 with proof); Rubel–Shields, Acta Math. 112 (1964) (main theorem, pp. 148–150); Sarason 1966 (completely); Wojtaszczyk 1979 (Section 1); Schubert 1969 (introduction and part of Section 2, with Theorem 2.1); J. J. Carmona and K. Yu. Fedorovskiy, *Carathéodory Sets in the Plane*, Memoirs of the EMS 14 (2024) (Theorems 3.25, 3.31, 3.32); arXiv:1607.00113v1 and arXiv:1609.00812 (abstract and introduction); Shields–Williams 1971 (abstract, Theorem 1 and the remarks); A. Pełczyński, *Banach spaces of analytic functions and absolutely summing operators*, CBMS 30 (1977) (searched by keywords, Section 8 looked at). *Excerpts only:* W. S. Cohn, Proc. AMS 102 (1988), 121–124; K. Izuchi and D. Suárez, Glasgow Math. J. 46 (2004), 399–404; M. Jaffrey, T. Lance and M. Stessin, Pacific J. Math. 194 (2000), 373–392. *Not read:* Farrell's Theorem D, except through other sources; the papers on commutants of analytic Toeplitz operators on $`H^2`$ (Deddens–Wong, Thomson, Cowen), of which I saw only bibliographic records.

## 7. The items of Section 6 of the text

* *Settled, third item* (invariant under multiplication by a polynomial, a rational function, an inner function, or any $`\psi`$ that charges the outer boundary): correct, by Theorem 10, Lemma 4.2 and Theorem 11 (b). The word "nonconstant" is present in each case; for the last case it is part of the definition.
* *Not settled, third item:* correct. "X ≅ l^∞ can occur" means "for some such ψ". For w\*-closed $`X`$ the condition of Theorem 10 is not necessary: $`\psi`$ may fail to charge the outer boundary of $`\psi(𝔻)`$ while $`F=\chi\circ\psi`$ charges the outer boundary of $`F(𝔻)`$, and then Theorem 10 applies to $`F`$ (this is the iteration of Sarason's domains $`B^1,B^2,\dots`$). The text claims nothing to the contrary, so no correction is needed.
* *Not settled, fourth item:* correct. "All spaces (⊕E_j)\_∞" means those of Proposition 12, with uniformly complemented $`E_j`$.

## 8. What I did not check

* Theorem 1, (P), (LR), (W) and $`A^{-\alpha}\cong l^\infty`$ of the first note were taken as given in this audit. Theorems 10 and 11 rest on Theorem 1.
* Sections 1, 2 and 3 and the items of Sections 6 and 7 that belong to them (Theorems 7, 8, 9, Proposition 3.1).
* The standard theorems (Carathéodory, Runge, Littlewood, Koebe, Privalov, Krein–Šmulian, local reflexivity, Beurling–Lax–Halmos) were used with their usual hypotheses, which I checked at each place of use, but I did not look them up again. The proof of Schubert's theorem was not checked.
* Direct access to ams.org and doi.org was refused, and some literature queries were refused because of rate limits. So the literature search has gaps, in particular for Farrell's 1934 paper and for later work that quotes Schubert or Sarason.
