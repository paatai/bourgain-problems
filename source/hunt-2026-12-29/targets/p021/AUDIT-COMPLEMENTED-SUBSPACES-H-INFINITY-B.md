*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`, Sections 2 and 3. Its findings 1 to 9 are carried out in the published version. sha256 of the original report: 54fcf865d7bc46bfbc9b3940a259067d5c6f16698903d0a47f09d222434b01c2.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit B of `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`: Sections 2 and 3

**Object.** The audited version of the note, 45118 bytes, sha256 `d2cb70a5231025e1877ca55a1bb6e7f751c0fece729ec91fe001760bbd606680` (checked).

**Scope.** Proposition 2.1, Theorem 2, Corollary 2.2, Theorem 3, Remark 3.1 and Example 3.2, line by line, and those sentences of Sections 0, 7 and 8 which these results use or which speak about them. Theorem 1 is taken as given. I did not look at the report of any other reader.

## 1. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| Proposition 2.1 | **VALID** | Every line re-derived. A second proof by a different mechanism is in Section 4. |
| Theorem 2 | **VALID** (given Theorem 1) | The hypothesis of Theorem 1 holds with $`\lVert a\rVert\,\lVert b/c_1\rVert\le C/\lvert c_1\rvert`$, independent of $`k`$ and $`\varepsilon`$. |
| Corollary 2.2 | **VALID** (given Theorem 1) | The quotations are correct. Their hypotheses should be written out (finding 5). |
| Theorem 3 | **VALID WITH MINOR FIXES** (given Theorem 1) | The first sentence of the proof is garbled (finding 1). There is no mathematical error. |
| Remark 3.1 | **VALID** | It is the case $`\psi=z`$ of Theorem 3. |
| Example 3.2 | **VALID** | It does refute Theorem 3 without the condition on $`\lvert\psi\rvert`$. |
| **Part B as a whole** | **VALID WITH MINOR FIXES** | No gap. The fixes concern wording, one sentence of Section 7, and attribution. |

I found no constant that is used before it is chosen and no wrong dependence on $`k`$. Two places leave a genericity or smallness condition implicit (the choice of $`u_0`$, finding 7, and of $`\epsilon`$ in Example 3.2, finding 8); both are harmless. The one overclaim is in Section 7 (finding 2). My attempts to break the statements with examples failed; they are listed in Sections 3 to 6.

## 2. Findings

Corrected texts are given in the notation of the note. No finding affects the truth of a numbered statement or the completeness of a proof. Findings 1 and 2 must be corrected, 3 and 4 should be corrected, 5 to 9 are recommendations. I read the sources named in the corrected texts at the quoted places, with the status given in Section 7 (P 1221 in a machine transcription; Carleson and Bourgain–Pełczyński only through the papers that quote them). The author should look at them before citing them.

**Finding 1. Section 3, first sentence of the proof of Theorem 3.** *Seriousness: misprint, must be corrected.* "Let P_E be the set E = {|ψ| = 1}, m(E) > 0." The symbol P_E is undefined and never used. The fact $`|\psi|<1`$ in $`𝔻`$, needed for $`h_{\psi(w)}`$, is not mentioned. Corrected text:

> Let E = {ζ ∈ T : |ψ(ζ)| = 1}; m(E) > 0 by hypothesis. Since ψ is not constant, |ψ| < 1 in D.

**Finding 2. Section 7, "Settled", item "complemented X containing fψ^n".** *Seriousness: false if read literally, must be corrected; Theorem 3 itself is stated correctly.* The alternative "or only |ψ| = ‖ψ‖ on a set of positive measure" does not say that $`\psi`$ is nonconstant. With $`\psi=1`$ the sentence would claim the dichotomy for every complemented $`X\ne\{0\}`$, that is, the open conjecture. Corrected text:

> complemented X containing fψ^n (n ≥ 0) with f ≠ 0 and ψ nonconstant such that |ψ| = ‖ψ‖ on a set of positive measure (for example ψ inner);

**Finding 3. Section 8, "Steps 2–4 are mine".** *Seriousness: attribution, should be corrected.* This is too much for Step 2. Both of its ingredients are in Gamelin–Kislyakov. Corrected text, replacing that sentence:

> The ingredients of Step 2 are also from there: push-forward of an annihilating measure combined with the F. and M. Riesz theorem is Lemma 3.2 (pp. 10–11), and the value 1+2i Im ∫\_E F̄ dμ ≠ 0 is (3.4)–(3.5) (p. 12). There F is a w\*-limit of the f_n, here it is an a.e. limit of convex combinations. The localisation in Steps 3 and 4 is mine. (The preprint was published in: Handbook of the Geometry of Banach Spaces, vol. 1, Elsevier 2001, 671–706; not compared.)

**Finding 4. Section 8, missing prior art for Theorems 2 and 3 and Proposition 2.1.** *Seriousness: attribution, should be corrected.* Section 8 quotes Theorem 3.4 of Gamelin–Kislyakov, but only for Example 3.2. It does not say that this theorem already excludes $`l^\infty`$ in Theorem 2, that a remark on the same page excludes it for ideals, and that Proposition 2.1 was known for the disc algebra. Text to add:

> Earlier results close to Theorems 2 and 3. A closed subalgebra B ∋ 1 of H^∞, B ≠ ℂ1, is a proper uniform algebra on its maximal ideal space. So by Thm 3.4 of Gamelin–Kislyakov it is not isomorphic to a quotient of a C(J)-space, in particular not to l^∞. By the remark on p. 12 there, the same holds for closed subspaces B of a uniform algebra A which contain an f with fA ⊂ B, f̄ ∉ A; so it holds for all closed ideals ≠ {0} of H^∞. Proposition 2.1 for B = A(D) was known: J. Bourgain, Acta Math. 152 (1984), p. 30, Remark (2), with reference to Bourgain–Pełczyński, in preparation. For w\*-closed ideals the isomorphism θH^∞ ≅ H^∞ is trivial. On norm-closed invariant subspaces in general see K. Izuchi and D. Suárez, Glasgow Math. J. 46 (2004), 399–404.

**Finding 5. Corollary 2.2, last sentences.** *Seriousness: precision, recommendation.* The hypotheses of the quoted theorems are not stated, and P 1221 is literally false for domains on which all bounded analytic functions are constant. Corrected text:

> Such projections exist if R is the interior of a compact bordered Riemann surface (F. Forelli, Illinois J. Math. 10 (1966), Thm 1, for R not simply connected; the simply connected case is trivial). They also exist under the hypotheses of P. W. Jones and D. E. Marshall, Ark. Mat. 23 (1985), Thm 2.10 (p. 294): R is regular in the sense of potential theory, and for some N < ∞ the set {ζ ∈ R : Σ_k G(ζ,ζ_k) > N}, ζ_k the critical points of Green's function, is a disjoint union of simply connected regions. (Whether H^∞(R) ≅ H^∞(D) for every plane domain R with nonconstant bounded analytic functions is Problem P 1221 of P. Wojtaszczyk, in: Problems on Banach spaces, collected by N. Tomczak-Jaegermann, Colloq. Math. 45 (1981), p. 46.)

**Finding 6. Corollary 2.2, choice of examples.** *Seriousness: presentation, recommendation.* For compact bordered surfaces the conclusion has an elementary proof (Section 5.1 below), so this case does not show the strength of Theorem 2. The interesting cases are infinitely connected. Text to add:

> For the interior of a compact bordered surface and for finitely connected plane domains, H^∞(R) ≅ H^∞(D) also follows from Laurent decompositions near the boundary curves. The corollary is of interest for infinitely generated Γ. There projections are known for R = ℂ∖E with E ⊂ ℝ homogeneous (L. Carleson; see Jones–Marshall, p. 294), under the hypotheses of Jones–Marshall, and for certain subdomains of coverings of finite bordered surfaces (A. Brudnyi, Ark. Mat. 42 (2004), 31–59, Cor. 1.3; Example 1.5 there contains infinitely connected plane domains). For the plane domains among them the corollary answers P 1221 positively.

**Finding 7. Proposition 2.1, three points left to the reader.** *Seriousness: clarification, recommendation.*

* Step 1: $`F`$ must be defined on all of $`K`$, because $`F_*\tau`$ and $`h_w(F)`$ are formed. Corrected text: "… converging (|μ|+|λ|)-a.e.; let F be the limit where it exists and F = 0 elsewhere. Then F is a Borel function, |F| ≤ 1 on K, ∫F dλ = 1."
* End of Step 3, used for the bound $`3t(u_0)+o(1)\le4t(u_0)`$. Corrected text: "Fix u_0 with (2.2), s(u_0) ≠ 0 and |s(u_0)| ≤ t(u_0) < ∞."
* End of Step 4. Corrected text: "Put c_1 = s(u_0), C = 4t(u_0). They depend only on B and on the choice of μ, λ, F, u_0. Given k and ε, take first r close to 1 and then n large. As |p̂(j)| ≤ ‖p‖, the norm of ba_n − c_1ι_k is at most k+1 times the largest error for z^0,…,z^k."

**Finding 8. Example 3.2, disjointness of the discs and the last step.** *Seriousness: clarification, recommendation.* That the discs of all levels are disjoint for one $`\epsilon`$ needs a reason, and "comparable" needs uniform constants. Corrected text:

> The discs of level n lie in the annulus ρ_1 ≤ |ζ|^{q^n} ≤ ρ_2, where ρ_1, ρ_2 → 1/t as ϵ → 0. Since t^{−q} < t^{−1}, we have ρ_2^q < ρ_1 for small ϵ, and then the discs of all levels are disjoint. On each disc 1−|ζ| is comparable to a constant, with constants independent of the disc.

At the end it suffices to say "X is not isomorphic to H^∞, because l^∞ = C(βℕ) and H^∞ is not isomorphic to a quotient of a C(J)-space". If "H^∞ is not a script-L_∞-space" is kept, Section 8 should give the missing step: a dual script-L_∞-space is injective, hence a quotient of a C(J)-space.

**Finding 9. Theorem 2, case 1 ∉ B.** *Seriousness: clarification, recommendation.* The complementation of B_1 is asserted without a projection. Text to add:

> If P is a projection onto B, then e = 1−P1 ≠ 0; take φ ∈ (H^∞)\* with φ(e) = 1. Then x ↦ Px+φ(x−Px)e is a bounded projection onto B+ℂe = B+ℂ1.

## 3. Line-by-line check

### 3.1 Proposition 2.1

**Step 1.**

* If $`\bar g\in B`$ for all $`g\in B`$, Stone–Weierstrass gives $`B=C(K)`$. So $`g_0`$ exists. Hahn–Banach gives $`\mu\perp B`$ with $`\int\bar g_0\,d\mu\ne0`$, and then $`\int g_0\,d\bar\mu=\overline{\int\bar g_0\,d\mu}\neq0`$.
* $`\lambda`$ is a norm-preserving extension of $`g\mapsto\int g\,d\bar\mu`$ from $`B`$ to $`C(K)`$.
* $`(g_n)`$ is bounded in $`L^2(|\mu|+|\lambda|)`$. A weakly convergent subsequence and Mazur's theorem give convex combinations of tails that converge in $`L^2`$, and a subsequence converges a.e. These functions stay in the unit ball of $`B`$, and their $`\lambda`$-integrals tend to 1. Metrisability of $`K`$ is not needed.
* With $`\lambda=h|\lambda|`$, $`|h|=1`$: $`\int Fh\,d|\lambda|=1=|\lambda|(K)`$ and $`|Fh|\le1`$ force $`Fh=1`$, that is $`F\lambda=|\lambda|`$ and $`|F|=1`$, $`|\lambda|`$-a.e.
* (2.1), term by term: $`\int gF^j\,d\mu=\lim_n\int gf_n^j\,d\mu=0`$, and $`\int gF^{j+2}\,d(\lambda-\bar\mu)=\lim_n\int gf_n^{j+2}\,d(\lambda-\bar\mu)=0`$. Polynomials are dense in $`A(𝔻)`$ for the sup norm on the closed disc, $`|F|\le1`$, and $`\tau`$ is finite. Both parts of $`\tau`$ are annihilated separately. The factor $`F^2`$ matters only in Step 2.
* Comparison with Gamelin–Kislyakov, pp. 11–12: same $`\mu,\lambda,\tau`$. They take $`F`$ as a w\*-limit in $`H^\infty(|\lambda|+|\mu|)`$. The a.e. limit is a harmless change. It makes $`F`$ a Borel function on $`K`$ with $`f_n\to F`$ a.e., which Step 4 uses.

**Step 2.**

* For $`\varphi\in A(𝔻)`$, $`\int\varphi\,d\sigma'=\int_{\overline{𝔻}}\varphi\,d\sigma=\int\varphi(F)\,d\tau=0`$. So $`\sigma'`$ annihilates $`A(𝔻)`$ including the constants. The F. and M. Riesz theorem would only need $`z^j`$, $`j\ge1`$.
* $`\int_{𝔻}\int_{𝕋}P_w\,dm\,d|\sigma|(w)=|\sigma|(𝔻)<\infty`$, so the second summand of $`\sigma'`$ has a density in $`L^1(m)`$, and $`\sigma|\_{𝕋}\ll m`$.
* On $`E`$, $`\bar FF^2=F`$. Since $`|\lambda|`$ lives on $`E`$, $`\int_EF\,d\lambda=1`$. Further $`\int_EF\,d\bar\mu=\overline{\int_E\bar F\,d\mu}`$. So $`\int_{𝕋}\bar\zeta s\,dm=1+2i\,\mathrm{Im}\int_E\bar F\,d\mu`$. Its real part is 1, so it is not 0.

**Step 3.**

* $`|s|\,m\le|\sigma|\,|\_{𝕋}\le\sigma_+|\_{𝕋}`$ gives $`|s|\le t`$ a.e. The first three limits in (2.2) hold at Lebesgue points of $`s`$ and $`t`$ and where the symmetric derivative of $`\sigma_s`$ is 0.
* The inequality $`Q_w(\zeta)\le4P_w(v)`$ is correct, also for $`\zeta=0`$.
* On $`|\zeta|\le\rho`$, $`Q_w\le(1-r^2)(1-\rho)^{-2}`$. For $`\rho<|\zeta|<1`$ project $`\sigma_+`$ radially to $`𝕋`$. The image $`\nu_\rho`$ has mass tending to 0, and $`m\{\sup_rP[\nu_\rho]\,(r\,\cdot)>\delta\}\le c\,\|\nu_\rho\|/\delta`$. With $`\|\nu_{\rho_j}\|\le4^{-j}`$, $`\delta=2^{-j}`$ and Borel–Cantelli, the last limit in (2.2) holds for a.e. $`u_0`$.
* $`u_0`$ depends on $`\mu,\lambda,F`$ only, not on $`k,\varepsilon,r,n`$.

**Step 4.**

* On $`𝕋`$, $`|1-\bar w\zeta|^2=(1-\bar w\zeta)\bar\zeta(\zeta-w)`$, so $`P_wh_w=\zeta(1-|w|^2)/(1-\bar w\zeta)^2=\zeta\kappa`$. This is (2.3).
* $`h_w`$ is a power series with radius of convergence $`1/|w|>1`$, so $`h_w(f_n)\in B`$, and $`p(h_w(f_n))\in B`$ with norm at most $`\|p\|`$.
* $`b(g)`$ is a polynomial in $`u`$ of degree at most $`2k`$, so $`b:B\to A_{2k}`$.
* For $`i\ge0`$, $`\eta^iF\kappa(F)=\varphi(F)`$ with $`\varphi=h_w^i\,\zeta\kappa\in A(𝔻)`$, so the added integrals vanish by (2.1). The index $`i=-l-1`$ runs through $`0,\dots,2k-1`$.
* For $`|\eta|=1`$, $`\eta^{-l-1}=\bar\eta^{\,l+1}`$, so $`𝒱(u,\eta)=\bar\eta V(u\bar\eta)`$. For $`|\eta|<1`$, $`|𝒱|\le\sum|v_l|=3k\le4k+1`$. And $`|\eta|=1`$ holds exactly on $`E`$.
* $`\|b(g)\|\le\|g\|\big[\sup_u\int_{𝕋}|V(u\overline{h_w})|P_w\,d\sigma_++(4k+1)\int_{𝔻}Q_w\,d\sigma_+\big]`$. Splitting $`\sigma_+|\_{𝕋}=t(u_0)m+(t-t(u_0))m+\sigma_s`$ gives $`3t(u_0)+(4k+1)o(1)`$, where the $`o(1)`$ depends only on $`r`$. The factor $`4k+1`$ is absorbed by choosing $`r`$ after $`k`$.
* For fixed $`r`$ the limit $`n\to\infty`$ is dominated convergence for $`|\tau|\le2|\mu|+|\lambda|`$. On $`E`$ the integrand becomes $`h_w(F)^{j-l}P_w(F)`$; off $`E`$ it is at most $`Q_w(F)`$. Since $`\int h_w^iP_w\,dm=\delta_{i0}`$ for $`i\inℤ`$, the limit $`r\to1`$ is $`s(u_0)\delta_{jl}`$.
* Order of the choices: $`B`$; then $`\mu,\lambda,F`$; then $`u_0`$, $`c_1`$, $`C`$; then $`k,\varepsilon`$; then $`r`$; then $`n`$. This is correct.

### 3.2 Theorem 2

* $`\|g^2\|=\|g\|^2`$ gives $`\|g\|=`$ spectral radius in $`B`$, so the Gelfand transform is isometric. Its image is closed, contains the constants and separates points.
* If the image were $`C(K)`$, then $`K`$ has at least two points because $`B\neℂ1`$, so $`C(K)`$ has zero divisors. $`H^\infty`$ has none.
* Proposition 2.1, transported back by the isometry, gives $`a:A_k\to B`$, $`b:B\to A_{2k}\subset H^\infty`$. With $`b'=b/c_1`$: $`\|a\|\|b'\|\le C/|c_1|`$ and $`\|b'a-\iota_k\|\le\varepsilon/|c_1|`$. This is the hypothesis of Theorem 1, with constants independent of $`k`$.
* The reductions of Section 0 that are used here and in Theorem 3 are correct: a multiple $`c\,\iota_k`$ with $`|c|\ge c_0>0`$ instead of $`\iota_k`$, $`Z_k`$ instead of $`A_k`$, and factorisation through $`X`$ instead of through a projection onto $`X`$.
* "Complemented" is used only through Theorem 1 and, if $`1\notin B`$, for $`B_1`$. It cannot be dropped: $`A(𝔻)`$ satisfies Proposition 2.1 and is separable.
* Case $`1\notin B`$: $`B_1`$ is closed, an algebra and complemented (finding 9). Two different closed hyperplanes $`M,N`$ are both isomorphic to $`(M\cap N)\oplusℂ`$. An isomorphism $`B_1\to H^\infty`$ maps $`B`$ onto a closed hyperplane, which is isomorphic to $`zH^\infty`$ and so to $`H^\infty`$. Correct.
* Compatibility with known examples, no contradiction found:
  * $`\{f\circ\theta\}`$, $`\theta`$ inner: isometric to $`H^\infty`$.
  * Wojtaszczyk's multiplicative projection onto $`\{f\circ h\}`$ (Studia Math. 65, Prop. 1.2): range isometric to $`H^\infty`$.
  * $`ℂ+\theta H^\infty`$, complemented exactly when $`\theta H^\infty`$ is, and subalgebras of finite codimension: isomorphic to $`H^\infty`$.
  * $`H^\infty(R)`$ for finite bordered surfaces: see Section 5.1. For Parreau–Widom surfaces the text claims something only if a projection exists, which is right.
  * A subalgebra isomorphic to $`l^\infty`$ would be complemented, since $`l^\infty`$ is injective. It is excluded independently by Kislyakov's theorem.
  * The closed algebra generated by 1 and the $`\psi`$ of Example 3.2 is isometric to $`A(𝔻)`$, so it is not complemented ($`H^\infty`$ is a Grothendieck space). There is no conflict with $`\psi X\subset X`$, $`X\cong l^\infty`$.

### 3.3 Corollary 2.2

* $`H^\infty_\Sigma`$ is a norm-closed subalgebra containing 1, so Theorem 2 applies. The map $`f\mapsto f\circ\pi`$ is an isometric isomorphism of $`H^\infty(R)`$ onto the $`\Gamma`$-automorphic functions. Correct.
* Forelli, Theorem 1: a projection with $`P(fg)=fPg`$. The standing assumption of his Part 3 characterises interiors of compact bordered surfaces that are not simply connected. Quoted correctly.
* Jones–Marshall, Theorem 2.10, p. 294: $`P1=1`$, $`P(fg)=fP(g)`$, norm bounded by a constant depending on $`N`$, under the hypotheses of their Theorem 2.7 (p. 290). Quoted correctly. They note on p. 295 that a projection of this form exists only for surfaces of Widom type; Corollary 2.2 does not need this form.
* P 1221, p. 46, problem 5: "Let D ⊂ C be a connected domain. Is H^∞(D) isomorphic to H^∞?" Quoted correctly in substance.

### 3.4 Theorem 3 and Remark 3.1

* $`q_n\to\varphi`$ uniformly on the closed disc gives $`\|fq_n(\psi)-f\varphi(\psi)\|\le\|f\|\|q_n-\varphi\|`$, and $`X`$ is norm closed as the range of a projection. So $`f\varphi(\psi)\in X`$. Weak*-closedness of $`X`$ is neither assumed nor used.
* Almost every point of $`E`$ is a density point of $`E`$ and a Lebesgue point of $`f`$, and $`f\neq0`$ a.e. So $`\zeta_0`$ and $`c_0`$ exist and do not depend on $`k`$ or $`\varepsilon`$.
* $`|\psi(w)|<1`$, so $`h_{\psi(w)}\in A(𝔻)`$, $`\eta(w)=0`$, $`\|\eta\|\le1`$, and $`|\eta|=1`$ a.e. on $`E`$. If $`\psi(w)`$ tends to the circle, nothing changes: no estimate contains $`1-|\psi(w)|`$.
* $`a(g)=f\cdot(g\circ h_{\psi(w)})(\psi)\in X`$, $`\|a\|\le\|f\|`$. $`b(x)`$ is a polynomial of degree at most $`2k`$ in $`u`$, so $`b(x)\in A_{2k}`$.
* $`\int x\eta^lP_w\,dm=x(w)\eta(w)^l=0`$ for $`l\ge1`$. So $`b(x)(u)=\int x\,𝒱(u,\eta)P_w\,dm`$, where $`𝒱(u,\cdot)`$ is a harmonic polynomial with boundary values $`V(u\bar v)`$.
* Littlewood: $`G=|𝒱(u,\cdot)|`$ is subharmonic in $`𝔻`$ and continuous on the closed disc; $`\omega=\eta\circ\kappa_w`$ maps $`𝔻`$ into $`𝔻`$ and 0 to 0. So $`\int G(\omega(\rho\,\cdot))\,dm\le\int G\,dm\le3`$ for $`\rho<1`$, and $`\rho\to1`$ by bounded convergence. Hence $`\|b\|\le3`$ for all $`w`$ and $`k`$, also where $`|\eta|<1`$.
* On $`E`$, $`\eta^j\bar\eta^{\,l}`$ is $`\eta^{j-l}`$ or $`\overline{\eta^{\,l-j}}`$. Therefore $`\int f\eta^j\bar\eta^{\,l}P_w\,dm=c_0\delta_{jl}+O\big(\int|f-c_0|P_w\,dm+|c_0|\int_{𝕋\setminus E}P_w\,dm\big)\to c_0\delta_{jl}`$.
* So $`\|a\|\|b\|\le3\|f\|`$ and $`ba\to c_0\iota_k`$, with $`c_0`$ independent of $`k`$. This is the hypothesis of Theorem 1.
* Consequences: for an ideal $`I\ne\{0\}`$ take $`\psi=z`$; for $`\theta X\subset X`$, $`f\theta^n\in X`$ by induction. Both correct.
* Remark 3.1 is correct, but it adds nothing for $`X\supset fH^\infty`$, because then $`fz^n\in X`$.

### 3.5 Example 3.2

* $`|t\beta(w)-1|\le(t+1)|w|`$, so the product converges locally uniformly.
* $`1-|\beta(w)|^2=(1-t^{-2})(1-|w|^2)/|1+w/t|^2`$ gives $`1-|\beta(\zeta^{q^n})|\le Cq^{n-N}`$ for $`n\le N`$. For $`n>N`$, $`|\zeta^{q^n}|\le\exp(-q^{n-N-1})`$. With $`t^N=(q^N)^\alpha`$ the upper bound for $`|H|`$ follows.
* Lower bound: $`\prod_{n\le N}|\beta(\zeta^{q^n})|\ge\prod_{n\le N}\max(\epsilon,1-Cq^{n-N})\ge c_\epsilon`$, $`\prod_{n>N}|t\beta(\zeta^{q^n})|\ge\prod_{n>N}\max(t\epsilon,1-(t+1)e^{-q^{n-N-1}})\ge c'\_\epsilon`$, and $`t^{N+1}\ge(1-|\zeta|)^{-\alpha}`$. Correct.
* For $`\epsilon<1/t`$ the set $`\{|\beta|\le\epsilon\}`$ is a closed pseudohyperbolic disc not containing 0, so level $`n`$ consists of $`q^n`$ closed topological discs. They are disjoint for all levels at once (finding 8), $`1-|\zeta|\asymp q^{-n}`$ on level $`n`$, and they are locally finite in $`𝔻`$. So $`\Omega`$ is a domain, and $`H`$ has no zeros in it.
* $`|g/H|\asymp(1-|\zeta|)^\alpha|g|`$ on $`\Omega`$. In a removed disc $`\Delta`$, $`|g|\le\max_{\partial\Delta}|g|`$. So $`g\mapsto g/H`$ is an isomorphism onto a closed subspace.
* The covering map $`\psi:𝔻\to\Omega`$ is onto, so $`h\mapsto h\circ\psi`$ is isometric and $`X`$ is closed. $`\psi\cdot(g/H)\circ\psi=(zg/H)\circ\psi\in X`$.
* $`\int_{𝔻}|1-\bar w\zeta|^{-2-\alpha}\,dA(w)\asymp(1-|\zeta|)^{-\alpha}`$ for $`\alpha>0`$, so the weighted Bergman projection is bounded, and it reproduces $`A^{-\alpha}`$. So $`A^{-\alpha}`$ is complemented in a space isomorphic to $`l^\infty`$, hence isomorphic to $`l^\infty`$ and injective.
* The example refutes the version without the condition on $`|\psi|`$: $`f=(1/H)\circ\psi\ne0`$, $`\psi`$ is nonconstant, $`\|\psi\|=1`$, $`f\psi^n\in X`$ for all $`n\ge0`$, and $`X\cong l^\infty`$ is complemented and not isomorphic to $`H^\infty`$.

## 4. Second derivation of Proposition 2.1 (the most critical step)

Let $`B,\mu,\lambda,F,f_n,\tau,\sigma`$ be as in Steps 1 and 2. So (2.1) holds, $`\sigma|\_{𝕋}=s\,m`$ and $`s\neq0`$. The proof below replaces Steps 3 and 4. It does not use the last two limits in (2.2), the weak-type estimate or the bound $`4k+1`$.

**(i) A contraction $`R:B\to zH^\infty`$.** For $`g\in B`$ the measure $`\chi\mapsto\int_Kg\,\hat\chi(F)\,d\tau`$ on $`𝕋`$ ($`\hat\chi`$ the Poisson extension of $`\chi\in C(𝕋)`$) annihilates $`A(𝔻)`$ by (2.1). By F. and M. Riesz it is $`H_g\,m`$ with $`H_g\in zH^1`$. Let $`T\in L^1(m)`$ be the density of the absolutely continuous part of the positive measure $`\chi\mapsto\int_K\hat\chi(F)\,d|\tau|`$; with $`t`$ as in Step 3, $`T=t+\int_{𝔻}P_z\,d\sigma_+(z)`$. Since $`|\hat\chi|\le\widehat{|\chi|}`$, $`|H_g|\le\|g\|\,T`$ a.e. Let $`O`$ be the outer function with $`|O|=1+T`$ (it exists because $`0\le\log(1+T)\le T`$), and put $`Rg=H_g/O`$. This is in $`zH^1`$ and bounded by $`\|g\|`$ on $`𝕋`$, so $`Rg\in zH^\infty`$. Hence $`R`$ is linear and $`\|R\|\le1`$.

**(ii) Values on $`\varphi(f_n)`$.** For $`\varphi\in A(𝔻)`$, $`\varphi(f_n)\to\varphi(F)`$ boundedly and $`|\tau|`$-a.e. Hence $`H_{\varphi(f_n)}\to\varphi s+\int_{𝔻}\varphi(z)P_z\,d\sigma(z)`$ in $`L^1(m)`$.

**(iii) The point $`u_0`$.** Put $`S=\int_{𝔻}P_z\,d\sigma(z)`$ and $`S_\rho=\int_{\rho\le|z|<1}P_z\,d|\sigma|(z)`$ for $`0\le\rho<1`$. Then $`|s|\le T`$ and $`|S|\le S_0\le T`$ a.e. Let $`u_0`$ be a Lebesgue point of $`s/O`$, of $`S/O`$ and of all $`S_{1-1/j}`$, $`j\geq1`$, with $`S_0(u_0)<\infty`$ and $`s(u_0)\ne0`$. Then $`S_{1-1/j}(u_0)\to0`$. Put $`c_1=(s/O)(u_0)\neq0`$ and $`c_2=(S/O)(u_0)`$.

**(iv) Blow-up.** Let $`w=ru_0`$, $`a_n(p)=p(h_w(f_n))`$ for $`p\in A_k`$, and
```math
b_1(x)(u)=\sum_{l=0}^{2k}v_lu^l\int x\,\overline{h_w}^{\,l}P_w\,dm .
```
For $`x\in H^\infty`$ and $`l\ge1`$, $`\int xh_w^lP_w\,dm=x(w)h_w(w)^l=0`$. So $`b_1(x)(u)=\int x\,V(u\overline{h_w})P_w\,dm`$ and $`\|b_1\|\le3`$. For $`x\in L^1(m)`$, $`\|b_1(x)\|\le(2k+1)\int|x|P_w\,dm`$. By (ii), as $`n\to\infty`$,
```math
b_1Ra_n(p)\to b_1\Big(\frac sO\,p(h_w)\Big)+b_1\Big(\frac1O\int_{𝔻}p(h_w(z))P_z\,d\sigma(z)\Big).
```
As $`r\to1`$, the first term tends to $`c_1p`$, because $`\int|s/O-c_1|P_w\,dm\to0`$ and $`b_1(h_w^j)=v_ju^j=u^j`$ for $`j\le k`$. In the second term $`h_w(z)\to-u_0`$ uniformly on $`|z|\le\rho`$. Replacing $`p(h_w(z))`$ by $`p(-u_0)`$ costs at most
```math
(2k+1)\Big(\sup_{|z|\le\rho}|p(h_w(z))-p(-u_0)|+2\|p\|\int S_\rho P_w\,dm\Big).
```
For $`\rho=1-1/j`$ the upper limit of this as $`r\to1`$ is at most $`2(2k+1)\|p\|S_\rho(u_0)`$, which tends to 0 as $`j\to\infty`$. What remains is $`p(-u_0)\,b_1(S/O)\to c_2\,p(-u_0)`$. So
```math
\lim_{r\to1}\lim_{n\to\infty}b_1Ra_n(p)=c_1p+c_2\,p(-u_0),
```
uniformly for $`p\in A_k`$, $`\|p\|\le1`$.

**(v) Removing the constant.** Let $`b(g)=b_1(Rg)-b_1(Rg)(0)`$. Then $`b:B\to Z_{2k}`$, $`\|b\|\le6`$, and $`ba_n(p)\to c_1p`$ for $`p\in Z_k`$. So the $`Z_k`$ factor uniformly through $`B`$ with the constants $`1`$, $`6`$ and $`|c_1|=|s(u_0)|/(1+T(u_0))`$. By Section 0 of the note this is enough for Theorem 1. With $`k+1`$ in place of $`k`$ and the maps $`p\mapsto a_n(zp)`$, $`g\mapsto b(g)/z`$ it is Proposition 2.1, with $`A_{2k+1}`$ in place of $`A_{2k}`$. ∎

In this proof the mass of $`\sigma`$ inside the disc is harmless for a different reason than in the text: it produces only the rank-one term $`c_2p(-u_0)`$.

**Concrete cases by hand.**

1. $`B=A(𝔻)`$, $`K=𝕋`$, $`\mu=\zeta^Nm`$, $`N\geq1`$. The functional is $`g\mapsto\hat g(N)`$, $`\lambda=\bar\mu`$, $`F=\zeta^N`$, $`\tau=\mu`$, $`\sigma=\zeta m`$, $`s(\zeta)=\zeta`$, $`t=1`$, $`c_1=u_0`$. The formulas of Step 4 give $`ba(z^j)=\sum_lv_lu^l\int h_w^{j-l}P_w\,\zeta\,dm\to u_0u^j`$.
2. $`B=ℂ+z^2A(𝔻)`$, $`\mu=\zeta^2m`$, $`F=\zeta^2`$: the same $`\sigma`$. Without any measure theory, $`a(p)=p(z^2)`$ and $`b(g)(u)=\sum_{l=0}^{2k}v_l\hat g(2l)u^l=\int g(\zeta)V(u\bar\zeta^2)\,dm(\zeta)`$ satisfy $`\|a\|=1`$, $`\|b\|\le3`$ and $`ba=\iota_k`$ exactly.
3. $`B=A(𝔻)`$ on $`K=\overline{𝔻}`$, $`\mu=\zeta m+\sum_jc_j(\delta_{a_j}-P_{a_j}m)`$, $`\sum|c_j|<\infty`$, $`a_j\in𝔻`$. Then $`F(z)=z`$, $`\lambda=\bar\zeta m`$, and both sides of the identity in Step 2 equal $`1-2i\,\mathrm{Im}\sum_jc_j\overline{a_j}`$. If the $`a_j`$ accumulate at $`𝕋`$, the last limit in (2.2) is really needed for the proof of the text.

## 5. Further independent checks

**5.1 Corollary 2.2 for compact bordered surfaces, without Theorems 1 and 2.** Let $`R`$ be the interior of a compact bordered surface with boundary curves $`\Gamma_1,\dots,\Gamma_N`$. Take disjoint collars $`C_j\subset R`$ with coordinates $`z_j:C_j\to\{\rho<|z|<1\}`$, $`|z_j|\to1`$ at $`\Gamma_j`$. Gluing the discs $`\Delta_j=\{|z_j|>\rho\}\cup\{\infty_j\}`$ to $`R`$ gives a compact surface $`\hat R`$.

* For $`f\in H^\infty(R)`$ let $`f|\_{C_j}=f_j^++f_j^-`$ be the Laurent decomposition, $`f_j^+\in H^\infty(𝔻)`$, $`f_j^-`$ analytic in $`\Delta_j`$, $`f_j^-(\infty_j)=0`$. The map $`\Phi f=(f_j^+)\_j\in H^\infty(𝔻)^N`$ is bounded.
* $`\Phi`$ is injective: if all $`f_j^+=0`$, then $`f`$ extends analytically to $`\hat R`$ and vanishes at $`\infty_j`$, so $`f=0`$.
* $`(g_j)`$ is in the range exactly when its cocycle for the covering $`\{R,\Delta_1,\dots,\Delta_N\}`$ is trivial in $`H^1(\hat R,𝒪(-\sum_j\infty_j))`$, a finite-dimensional space. (Boundedness of $`f`$ near $`\Gamma_j`$ is automatic: $`f=g_j+h_j`$ with $`h_j`$ analytic across $`\Gamma_j`$.) So the range has finite codimension, and therefore it is closed.
* Hence $`H^\infty(R)`$ is isomorphic to a closed subspace of finite codimension of $`H^\infty(𝔻)^N\cong H^\infty(𝔻)`$ (by (W)), and so to $`H^\infty(𝔻)`$.

This confirms Corollary 2.2 in this case. For finitely connected plane domains it is the Cauchy decomposition quoted in Section 7.

**5.2 $`|\psi|<1`$ a.e. in Example 3.2, without Theorem 3.** Let $`u(z)`$ be the harmonic measure of $`\{|\psi|=1\}\subset𝕋`$ seen from $`z\in𝔻`$. It is invariant under the covering group, so $`u=h\circ\psi`$ with $`h`$ harmonic in $`\Omega`$, $`0\le h\le1`$. Every $`z\in\Omega`$ has a removed disc within bounded hyperbolic distance: if $`q^{-N-1}\le1-|z|\le q^{-N}`$, take a disc of level $`n=N+1`$. This disc contains a pseudohyperbolic disc of radius $`\epsilon`$ about a root $`a`$ of $`\zeta^{q^n}=-1/t`$, because $`\zeta\mapsto\zeta^{q^n}`$ contracts the pseudohyperbolic metric. So Brownian motion from $`z`$ meets a removed disc before $`𝕋`$ with probability at least $`c'>0`$, and $`h\le1-c'`$. If $`\{|\psi|=1\}`$ had positive measure, $`u`$ would have radial limits 1 there, a contradiction. This agrees with what Theorem 3 implies.

**5.3 Borderline test for Theorem 3.** Let $`(z_j)`$ be interpolating, $`F_j`$ P. Beurling functions with $`F_j(z_i)=\delta_{ij}`$, $`\sum|F_j|\le M`$, and $`X=\{\sum a_jF_j\}\cong l^\infty`$, which is complemented. If $`f\psi^n\in X`$ for all $`n`$, $`\psi`$ nonconstant, $`\|\psi\|=1`$, then $`f\psi^n=\sum_jf(z_j)\psi(z_j)^nF_j\to0`$ a.e. on $`𝕋`$ by dominated convergence. So $`f=0`$ a.e. on $`\{|\psi|=1\}`$, hence $`f=0`$ or $`m\{|\psi|=1\}=0`$. This is what Theorem 3 predicts.

## 6. Numerical tests (illustration only, not proof)

* **Proposition 2.1** (`num_prop21.py`): $`B=A(𝔻)`$, $`F`$ conformal onto the disc cut by a chord, so $`|F|=1`$ only on a half circle, and $`|\tau|`$ has mass 0.154 off $`E`$. $`\int_E\bar F\,d\tau=1-0.0614303i`$ agrees with $`1+2i\,\mathrm{Im}\int_E\bar F\,d\mu`$ in all digits. For $`k=2`$, $`u_0=-1`$ the bound for $`\|ba-c_1\iota_k\|`$ is 12.4, 3.02, 0.351, 0.0713 at $`r=0.9,\,0.99,\,0.999,\,0.9998`$. The bound for $`\|b\|`$ tends to 5.45, below $`3t(u_0)=11.37`$.
* **Second derivation** (`num_second.py`, `num_second_c2.py`), same example: the limits of $`Ra_n(z^j)`$ as $`n\to\infty`$ have norm 0.93, below the bound 1. The distance of $`b_1Ra_n(z^j)`$ from $`c_1z^j+c_2(-u_0)^j`$ decreases about linearly in $`1-r`$, and the predicted constant $`c_2(-u_0)^j`$ is confirmed up to $`3\cdot10^{-6}`$ after extrapolation.
* **Theorem 3** (`num_thm3.py`, `num_littlewood.py`): convergence for $`\zeta_0\in E`$, none for $`\zeta_0\notin E`$. $`\sup_u\int|𝒱(u,\eta)|P_w\,dm`$ equals $`\|V\|\_1=1.4359911`$ to all printed digits for $`\zeta_0\in E`$, and no violation of the Littlewood bound was found. (One value 1.4388 in the output of `num_thm3.py`, at $`k=6`$, $`r=0.9998`$, is a quadrature error; the finer computation gives 1.4359911.)
* **Example 3.2** (`num_ex32.py`), $`(t,q)=(2,2),(1.3,2),(4,3),(10,2)`$: $`|H|(1-|\zeta|)^\alpha`$ stays between positive constants on $`\Omega`$, uniformly for the levels 0 to 25. For $`t=q=2`$ the share of simulated Brownian paths that reach $`1-|\zeta|=2^{-L}`$ without meeting a removed disc falls by a factor of about 0.69 per level (0.018 at $`L=12`$).

## 7. Literature

I searched zbMATH Open, OpenAlex and the web on 30 December 2026. I found no earlier theorem saying that complemented subalgebras of $`H^\infty`$ are isomorphic to $`H^\infty`$. I also found none on complemented norm-closed ideals of $`H^\infty`$ or on complemented norm-closed $`X`$ with $`\theta X\subset X`$. This does not prove novelty. What is known (S = scan viewed, M = machine transcription read, R = review, abstract or quotation only):

* **Not $`l^\infty`$.** S. V. Kislyakov, Soviet Math. Dokl. 40 (1990), 584–586 (R); Gamelin–Kislyakov, ESI preprint 710, Theorems 3.3 and 3.4 and the remark on p. 12 (S). See finding 4.
* **Maps from proper uniform algebras towards $`H^\infty`$.** Kislyakov (same paper): operators $`U:C_A\to B^{**}`$ and $`V:B\to l^2`$, $`V`$ absolutely summing, $`V^{**}U`$ not compact (R). A. Michalak, Bull. Polish Acad. Sci. Math. 44 (1996), 391–399: for a proper uniform algebra $`E`$ a bounded $`S:E\to H^\infty(𝔻)`$ whose composition with $`H^\infty\to H^1`$ is not compact (R). These are precursors of the maps $`b`$, without uniform factorisation of the $`A_k`$.
* **Proposition 2.1 for $`A(𝔻)`$.** J. Bourgain, Acta Math. 152 (1984), p. 30, Remark (2): "It is shown in [13] that the spaces L^∞\_{0,1,…,n} of polynomials of degree ≤ n embed uniformly complementedly in A" (M).
* **Ideals.** Casazza–Pengra–Sundberg, Israel J. Math. 37 (1980), 76–83: a closed ideal of $`A(𝔻)`$ is complemented exactly when it is generated by a Blaschke product whose zeros form a Carleson sequence. They remark that complemented w\*-closed invariant subspaces of $`H^\infty`$ are $`BH^\infty`$ with such $`B`$ (both as quoted in W. S. Cohn, Proc. AMS 102 (1988), 121–124, M). P. G. Casazza, Bull. London Math. Soc. 24 (1992), 552–558: norms of the projections (R).
* **Norm-closed invariant subspaces.** Izuchi–Suárez, p. 399: "very little is known about closed invariant subspaces of L^∞ and H^∞ with respect to the norm topology" (M). Nothing on complementation.
* **Complemented subalgebras known before.** $`\{f\circ\theta\}`$; Wojtaszczyk 1979, Prop. 1.2 (M); automorphic functions: Forelli 1966 (M), C. J. Earle and A. Marden, Proc. AMS 19 (1968), 274–278 (R), Carleson and Jones–Marshall 1985 (S), Brudnyi 2004 (M).
* **Classification problem.** P. G. Casazza, Zap. Nauchn. Sem. LOMI 81 (1978), 20–22 (M): complemented subspaces of $`A`$, $`H^1`$, $`H^\infty`$ and primarity; no statement on subalgebras.
* **Finitely connected plane domains.** $`H^\infty(G)=H^\infty(𝔻)\oplus\bigoplus_jH_0^\infty(\Omega_j)`$: I. Chalendar and J. R. Partington, Studia Math. 136 (1999), 255–269, p. 257, with reference to Chevreau–Pearcy–Shields (1981) (M).

## 8. What I did not check

* Theorem 1 with Lemmas 1.1 and 1.2, and the facts (W), (P), (LR), (B) of Section 0.
* Sections 4 to 6, and Sections 7 and 8 except the sentences discussed above.
* The standard theorems quoted by name (F. and M. Riesz, Stone–Weierstrass, Littlewood subordination, the weak-type maximal estimate, Lindenstrauss's theorem on $`l^\infty`$, the Forelli–Rudin estimate, finiteness of $`H^1`$ on compact surfaces). I checked that their hypotheses hold where they are used.
* Proofs in the quoted papers.

The programs named in Section 6 are in `checks/audit-b`.
