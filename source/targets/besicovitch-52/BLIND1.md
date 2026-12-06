# BESICOVITCH-52: blind reconstruction 1

Blind reconstructor 1, project BOURGAIN72 (owner Paata Ivanisvili). Written 2026-12-05.
Before the section "Independent reconstruction" was saved, no file under `targets/` or `catalog/` was
opened (nor the top-level progress/state/catalog files of the repository). The only sources used were
published or arXiv mathematics; local copies are in `/agent/work/bes52blind/`.

---

## Independent reconstruction

### 0. Answer

**Yes, the statement follows from published results.** Two ingredients are needed, and nothing else.

1. **Bourgain's lift.** Bourgain, GAFA 1991: the proof of Prop. 3.3 is the (4,2) case. The general form is
   R. Oberlin, MRL 2007, Prop. 3.1, and Wolff's 1999 survey states it as a criterion (§2.4, display (16)).
   The 2-plane plate maximal operator on R^5 is bounded on L^p(R^5), uniformly in the thickness δ, as soon as the
   Kakeya maximal operator on R^4 satisfies, for some p ≥ 2,

   $$\mathcal K_4(p,r):=\|g\mapsto K_r g\|_{L^p(\mathbb R^4)\to L^p(S^3)}\ \le\ C\,r^{-\beta}\quad(0<r\le 1),\qquad \beta<\tfrac1p. \tag{$\ast$}$$

   With the Kakeya-sharp exponent β = 4/p − 1 + ε, condition (∗) says exactly this: **an L^p → L^p(S^3)
   Kakeya maximal estimate in R^4 at some dimension p > 3.**
2. **Post-Wolff R^4 Kakeya maximal estimates** supply (∗). The primary input is Katz–Zahl, Theorem 2, at dimension
   d_KZ ≈ 3.0496 (corrected arXiv v3). The backup is Guth–Zahl, Theorem 1.1 / Proposition 2.1, at dimension 3 + 1/40
   (corrected arXiv v3), combined with Katz–Rogers, Theorem 1.1. Wolff's 1995 bound sits exactly at p = 3 and misses
   (∗) by ε (the relevant series diverges).

The published Kakeya statements are in "restricted" form: 0/1 weights on direction-separated tube families.
Converting them to the strong L^p → L^p(S^3) bound that the lift needs costs only logarithmic factors (Lemmas 1–2).

**Theorem A.** Let p₀ := d_KZ = 3 + (2195737 − 13925√17665)/6959096 = 3.049571… (or p₀ := 3 + 1/40). For every
p ∈ [p₀, ∞] there is C_p < ∞ such that, for all 0 < δ ≤ 1/10 and all f ∈ L^p(R^5) supported in B(0,1),

$$\|M_\delta f\|_{L^p(G(5,2))}\le C_p\,\|f\|_{L^p(\mathbb R^5)} .$$

**Corollary B.** Let Γ ⊂ G(5,2) have positive outer measure, and let E ⊂ R^5 contain, for every L ∈ Γ, a closed
2-disc of radius 1/2 parallel to L. Then E has positive outer Lebesgue measure. **In particular every Borel set in
R^5 that contains a translate of every 2-plane has positive Lebesgue measure.** Also, ‖N²f‖_{L^p(G(5,2))} ≤ C_p‖f‖_p
for p ≥ p₀ and every lower semicontinuous f ≥ 0 supported in B(0,1), where N²f(L) = sup_x ∫_{x+L} f dλ₂.

### 1. Cited inputs (exact statements, versions, hypotheses)

* **[KZ]** N. H. Katz, J. Zahl, *A Kakeya maximal function estimate in four dimensions using planebrushes*,
  Rev. Mat. Iberoam. 37 (2021), 317–359; arXiv:1902.00989.
  **Used: Theorem 2 (arXiv v3, 7 Oct 2025).** Let 𝕋 be a set of δ-tubes in R^4, i.e. δ-neighbourhoods of unit
  segments, pointing in δ-separated directions. Then for each ε > 0 there is C_ε with
  ‖Σ_{T∈𝕋} χ_T‖_{L^{d/(d−1)}(R^4)} ≤ C_ε δ^{−(4/d − 1 + ε)}, where d = 3 + (2195737 − 13925√17665)/6959096 ≥ 3.049.
  The statement places no restriction on #𝕋 or on tube positions.
  *Version history.* v2, the published version, states d = 3 + (√17665 − 97)/600 ≈ 3.0598 for the maximal function.
  v3 fixes an error in Lemma 38 (pointed out by M. Chen, per the arXiv comment). The corrected lemma only gives the
  λ-exponent 13/4. Interpolating it with Assertion TE(4 − α − ε, 75/28, ·) gives d₁ ≈ 3.0496 (Lemma 40, (113)).
  I re-derived d₁: the geometric-mean weight is θ = (13/4 − d₀)/(4 − α − d₀ + 4/7) = 0.35075, and
  d₁ = (4 − α)θ + d₀(1 − θ) = 3.049571, which agrees with the closed form above.
* **[GZ]** L. Guth, J. Zahl, *Polynomial Wolff axioms and Kakeya-type estimates in R^4*, Proc. London Math. Soc. 117
  (2018), 192–220; arXiv:1701.07045. **Used (backup): Theorem 1.1 / Proposition 2.1 (arXiv v3, Apr 2019).** For
  δ-tubes in B(0,2) obeying the polynomial Wolff axioms with constants K_E, and shadings with
  λ ≤ |Y(T)|/|T| ≤ 2λ, we have |∪Y(T)| ≥ c_ε λ^{3+1/40} K^{−1} δ^{1−1/40+ε} (δ³|𝕋|), with K = sup_{E≤d(ε)} K_E.
  This is a restricted weak-type Kakeya estimate at dimension 3 + 1/40. The published version claims 3 + 1/28;
  v3 corrects it to 3 + 1/40.
* **[KR]** N. H. Katz, K. M. Rogers, *On the polynomial Wolff axioms*, Geom. Funct. Anal. 28 (2018), 1706–1716;
  arXiv:1802.09094. **Used: Theorem 1.1.** Direction-separated δ-tube families in R^n satisfy the polynomial Wolff
  axioms with K_E ≤ C(n,E,ε) δ^{−ε}. Alternatively, J. Zahl, GAFA 28 (2018), 1131–1181; [KZ] notes that this
  weaker statement suffices. With [GZ, Prop. 2.1] this gives the Kakeya maximal estimate at 3 + 1/40, as recorded in
  [KZ, §1].
* **[B]** J. Bourgain, *Besicovitch type maximal operators and applications to Fourier analysis*, GAFA 1 (1991),
  147–187. I read it in the preprint IHES/M/90/62, whose numbering matches the GAFA numbering cited by Oberlin.
  **Used:**
  * definition (1.2): K_d(p,δ) is the L^p(R^d) → L^p(S^{d−1}) norm of f ↦ f*_δ;
  * (1.3): the problem is local;
  * (1.9): K₃(p,δ) = O(δ^{1−3/p−ε}) for 2 ≤ p ≤ 7/3;
  * **Proposition 3.3 and its proof (3.7)–(3.19)**: the (4,2) case, ‖f*‖_{L^p(G(4,2))} ≤ c(p)‖f‖_p for p > 2;
  * Remark (3.5): "most likely true … the case d ≥ 5 is open".

  In R^4 the proof combines (1.9) with the X-ray L² bound (3.15); the outcome (3.17) is summable over δ = 2^{−j}
  precisely because p > 2. The R^5 analogue requires p > 3.
* **[O]** R. Oberlin, *Bounds for Kakeya-type maximal operators associated with k-planes*, Math. Res. Lett. 14
  (2007), 87–97; arXiv:math/0512377v1. **Used: Proposition 3.1** (same number in arXiv v1 and in the published
  version): if k ≥ 2, p ≥ 2, and ‖M^{k−1}_δ f‖_{L^p(G(d−1,k−1))} ≲ δ^{−α/p}‖f‖_{L^p(R^{d−1})} for all δ, then α < 1
  implies ‖N^k f‖_{L^p(G(d,k))} ≲ ‖f‖_p for f supported in B(0,1). In the published version the proof is spelled
  out in Lemmas 3.1–3.3; Lemma 3.1 is the X-ray identity ‖f_ξ(y)‖_{L²(S^{d−1}×R^{d−1})} = C_d‖f‖_{Ḣ^{−1/2}}
  (Smith–Solmon), Lemma 3.2 in arXiv v1. With (d,k) = (5,2) and the bound of Corollary 1 below, α = 4 − p₀ + εp₀ < 1.
* **[W]** T. Wolff, *Recent work connected with the Kakeya problem*, in *Prospects in Mathematics* (1999), 129–162.
  **Used:** §2.4, display (16). If ‖f*_δ‖_{L^q(S^{n−2})} ≲ δ^{−β}‖f‖_{L^p(R^{n−1})} with β < 1/p, then (n,2)-sets have
  positive measure. Also display (15): Wolff's 1995 bound at p = (n+2)/2, q = (n−1)p′.
* Standard tools, proved or indicated inline: the Fourier slice theorem; Plancherel; Riesz–Thorin and Marcinkiewicz
  interpolation; uniqueness of invariant probability measures on compact homogeneous spaces; Schwartz-tail
  estimates.

**Checked and insufficient on their own:**

* Wolff 1995 in R^4 (p = 3, q = 9/2, β = 1/3 + ε, which is not < 1/p = 1/3).
* Bourgain's own 1991 R^4 bound (below dimension 3).
* Katz–Tao 2002: dimension (4n+3)/7 = 19/7 < 3 in R^4.
* Łaba–Tao, GAFA 2001: Minkowski dimension (n+2)/2 + ε_n. This is a set statement, not an L^p maximal estimate.
* Łaba–Tao's X-ray estimate (Rev. Mat. Iberoam. 2001), which sits at Wolff's exponent.
* Guth–Zahl's trilinear 3 + 1/4, which needs a trilinearity hypothesis.

### 2. Notation and conventions

* σ_{n−1} is normalized surface measure on S^{n−1}. For a Euclidean space V of dimension m, γ_{V,k} is the
  O(V)-invariant probability measure on G(V,k), and G(m,k) := G(R^m,k).
* **Plates.** For L ∈ G(5,2), a ∈ R^5 and 0 < δ ≤ 1/10: D(L,a) := (a+L) ∩ B̄(a,1/2) and
  P_δ(L,a) := {y : dist(y, D(L,a)) < δ}. The volume |P_δ| ≈ δ³ does not depend on (L,a).
  M_δ f(L) := sup_a |P_δ|^{−1} ∫_{P_δ(L,a)} |f|.
* **Tubes in a 4-dimensional Euclidean space V.** For ℓ ∈ G(V,1), b ∈ V and 0 < r ≤ 1: I(ℓ,b) := (b+ℓ) ∩ B̄(b,1/2)
  and T_r(ℓ,b) := {y : dist(y, I(ℓ,b)) < r}, so |T_r| ≈ r³. K^V_r g(ℓ) := sup_b |T_r|^{−1} ∫_{T_r(ℓ,b)} |g|, and
  𝒦₄(p,r) is the norm of K_r : L^p(R^4) → L^p(G(4,1), γ_{4,1}). This is Bourgain's K₄(p,r), via ℓ = Re, e ∈ S³.
  The operator is rotation-equivariant, so the same bound holds on every 4-dimensional V.
* **X-ray transform.** For ξ ∈ S⁴ and y ∈ ξ^⊥: P_ξ f(y) := ∫_R f(y + tξ) dt.
* **Littlewood–Paley.** Take ψ ∈ C_c^∞(R^5) radial and radially non-increasing, with ψ = 1 on B(0,1) and
  supp ψ ⊂ B(0,2). Set φ̂₀ = ψ, φ̂_j = ψ(2^{−j}·) − ψ(2^{1−j}·) for j ≥ 1, and f_j = f * φ_j. Then 0 ≤ φ̂_j ≤ 1,
  supp φ̂_j ⊂ {2^{j−1} ≤ |ζ| ≤ 2^{j+1}} for j ≥ 1, and Σ_{j≤J} φ̂_j = ψ(2^{−J}·). The Fourier transform is
  ĝ(η) = ∫ g(x) e^{−2πi x·η} dx.
* **Fourier slice theorem.** For u ∈ L¹(R^5) and η ∈ ξ^⊥, the Fourier transform of P_ξ u on ξ^⊥ is û(η). Moreover
  P_ξ(u * φ) = (P_ξ u) *_{ξ^⊥} (P_ξ φ), by Fubini.
* M_δ f and K_r g are lower semicontinuous on G(5,2) and G(V,1): for fixed a the map L ↦ ∫_{P_δ(L,a)} |f| is
  continuous, and the supremum may be taken over a countable dense set of a. Hence all functions below are Borel.

### 3. The Kakeya input in the form (∗)

**Lemma 1 (adding the cardinality factor).** Let 1 < s < ∞ and 0 < δ < 1/10. Suppose ‖Σ_{T∈𝕋} χ_T‖_{L^s} ≤ A for
every family 𝕋 of δ-tubes in R^4 with δ-separated directions (as lines). Then every such family satisfies
‖Σ_{T∈𝕋} χ_T‖_s ≤ C log(1/δ) · A · (δ³ #𝕋)^{1/s}. The same holds with "contained in B(0,R)" added to both
hypothesis and conclusion.

*Proof.* Let N = #𝕋 and let Ω ⊂ RP³ be its set of directions. If δ³N ≥ c₀ the claim is trivial, so assume not, and
let m := ⌊c₀/(δ³N)⌋ ≥ 1. Choose ρ₁, …, ρ_m ∈ SO(4) independently and Haar-random; they fix the origin, so they
preserve B(0,R). Let ℰ be a maximal δ-separated subset of RP³, so #ℰ ≤ Cδ^{−3}. For e ∈ ℰ put
X_e = Σ_i #{ω ∈ Ω : ρ_iω ∈ B(e,2δ)}.

Each summand is at most an absolute constant C₀ and is nonzero with probability at most C₁Nδ³. Hence
E e^{X_e} ≤ exp(e^{C₀} C₁ c₀) =: C₂ and P(X_e ≥ λ) ≤ C₂e^{−λ}. Take λ = 4 log(1/δ) + C₃; a union bound over ℰ gives
rotations with X_e < λ for all e. Every δ-ball of RP³ lies in some B(e,2δ), so the multiset ⊔_i ρ_i(Ω) has at most
M ≤ C log(1/δ) elements in any δ-ball. A greedy colouring (each vertex has degree ≤ M − 1) splits ⊔_i ρ_i(𝕋) into
M families, each with δ-separated directions.

Put F = Σ_{T∈𝕋} χ_T and F_i = F ∘ ρ_i^{−1}. Since s ≥ 1 and F_i ≥ 0, we have (Σ_i F_i)^s ≥ Σ_i F_i^s pointwise.
Hence m‖F‖_s^s = Σ_i ‖F_i‖_s^s ≤ ‖Σ_i F_i‖_s^s ≤ (MA)^s, so ‖F‖_s ≤ M A m^{−1/s} ≤ C log(1/δ) A (δ³N)^{1/s}. ∎

**Lemma 2 (restricted to strong type).** Let 1 < p < ∞ and s = p′. Suppose that every family of δ-tubes with
δ-separated directions satisfies ‖Σ_{T∈𝕋} χ_T‖_s ≤ B (δ³#𝕋)^{1/s}. Then ‖K_δ g‖_{L^p(G(4,1))} ≤ C(B log(1/δ) + 1)‖g‖_p
for all g ∈ L^p(R^4). If the hypothesis is only known for tubes in B(0,10), the conclusion holds for g supported in a
unit cube, and then for all g by locality ([B, (1.3)]; cover R^4 by unit cubes Q and use 5Q).

*Proof.* Let Ω ⊂ RP³ be maximal δ-separated. If dist(e,ω) ≤ δ, then T_δ(e,b) ⊂ N_{3δ}(I′), where I′ is the segment
of half-length 1/2 + δ centred at b in direction ω. This set is covered by C tubes T_δ(ω,b′), so
K_δ g(e) ≤ C K_δ g(ω), and therefore ‖K_δ g‖_p^p ≤ C δ³ Σ_ω K_δ g(ω)^p.

Pick tubes T_ω in direction ω with |T_δ|^{−1} ∫_{T_ω} |g| ≥ ½ K_δ g(ω). By duality in ℓ^p(Ω, δ³·counting), there are
y_ω ≥ 0 with δ³ Σ y_ω^s = 1 and

(δ³ Σ_ω K_δ g(ω)^p)^{1/p} ≤ C ∫ |g| Σ_ω y_ω χ_{T_ω} ≤ C‖g‖_p ‖Σ_ω y_ω χ_{T_ω}‖_s.

Here y_ω ≤ δ^{−3/s}. Split Ω₀ = {y_ω ≤ δ^{10}} and Ω_k = {2^{k−1}δ^{10} < y_ω ≤ 2^kδ^{10}} for 1 ≤ k ≤ K ≤ C log(1/δ).
Then ‖Σ_{Ω₀}‖_s ≤ δ^{10} #Ω |T_δ|^{1/s} ≤ Cδ⁷, and
‖Σ_{Ω_k}‖_s ≤ 2^kδ^{10} B (δ³#Ω_k)^{1/s} ≤ 2B (δ³ Σ_{Ω_k} y_ω^s)^{1/s} ≤ 2B. ∎

**Corollary 1 (the Kakeya input).** Let p₀ = d_KZ. For every ε > 0 and 0 < r ≤ 1,

𝒦₄(p₀, r) ≤ C_ε r^{1 − 4/p₀ − ε},

and the same holds for p₀ = 3 + 1/40. Moreover, for every p ≥ p₀, 𝒦₄(p, r) ≤ C_{p,ε} r^{−(4 − p₀ + ε)/p}.

*Proof.* For d_KZ: apply [KZ, Thm 2] with A = C_ε r^{−(4/p₀ − 1 + ε)} and s = p₀′, then Lemmas 1–2; the two
logarithms are absorbed into r^{−ε}.

For 3 + 1/40: [GZ, Prop. 2.1] with K ≤ C_ε r^{−ε} from [KR, Thm 1.1] is a restricted weak-type statement with the
factor (δ³|𝕋|). The multiplicity pigeonholing in the proof of [KZ, Thm 2] (choose the level μ of Σχ_T and the set X
where it is attained, shade by X, and apply the volume bound) gives
‖Σχ_T‖_s ≲ μ|X|^{1/s} ≲ r^{1−4/p₀−ε}(δ³|𝕋|)^{1/s}. That is the hypothesis of Lemma 2 for tubes in a bounded region:
families in B(0,10) split into O(1) subfamilies, each lying in a ball of radius 2.

The last assertion is Marcinkiewicz interpolation of the sublinear operator K_r between L^{p₀}, with constant
𝒦₄(p₀,r), and L^∞, with constant 1. The resulting constant is C_p 𝒦₄(p₀,r)^{p₀/p}. ∎

With p = p₀ we get β = 4/p₀ − 1 + ε, so (∗) holds:

* for d_KZ: β = 0.31166 + ε < 1/p₀ = 0.32791;
* for 3 + 1/40: β = 0.32231 + ε < 0.33058;
* for Wolff's p = 3: β = 1/3 + ε, which fails.

### 4. The lift (Bourgain's L² method in R^5)

**Lemma 3 (disintegration of γ_{5,2}).** For Borel H ≥ 0 on G(5,2),

$$\int_{G(5,2)} H\,d\gamma_{5,2}=\int_{S^4}\int_{G(\xi^\perp,1)} H(\mathbb R\xi\oplus\ell)\,d\gamma_{\xi^\perp,1}(\ell)\,d\sigma_4(\xi).$$

*Proof.* Let 𝓕 = {(ξ,ℓ) : ξ ∈ S⁴, ℓ ∈ G(ξ^⊥,1)}. The inner integral of a continuous F on 𝓕 is continuous in ξ, so
ν(F) := ∫∫ F(ξ,ℓ) dγ_{ξ^⊥,1} dσ₄ is a probability measure on 𝓕. Every U ∈ O(5) maps ξ^⊥ isometrically onto (Uξ)^⊥
and so pushes γ_{ξ^⊥,1} to γ_{(Uξ)^⊥,1}; since σ₄ is invariant, ν is O(5)-invariant. The map
Φ(ξ,ℓ) = Rξ ⊕ ℓ is continuous, equivariant and onto. Hence Φ_*ν is an O(5)-invariant probability measure on the
homogeneous space G(5,2), and therefore equals γ_{5,2}. ∎

**Lemma 4 (slicing).** Let f ≥ 0, ξ ∈ S⁴, ℓ ∈ G(ξ^⊥,1) and L = Rξ ⊕ ℓ. Then M_δ f(L) ≤ C K^{ξ^⊥}_δ(P_ξ f)(ℓ).

*Proof.* Let π_ξ be orthogonal projection onto ξ^⊥. Since L = Rξ ⊕ ℓ, we have π_ξ(D(L,a)) = I(ℓ, π_ξ a), and π_ξ is
1-Lipschitz, so π_ξ(P_δ(L,a)) ⊂ T_δ(ℓ, π_ξ a). By Fubini,

∫_{P_δ(L,a)} f ≤ ∫_{π_ξ(P_δ(L,a))} P_ξ f ≤ ∫_{T_δ(ℓ,π_ξ a)} P_ξ f.

Finally |T_δ|/|P_δ| ≤ C, both being ≈ c·δ³. ∎

**Lemma 5 (frequency localisation).** Let f ≥ 0 lie in L¹(R^5), let ξ ∈ S⁴ and 0 < δ ≤ 1/10, and let J = J(δ) be the
least integer with 2^J ≥ 1/(2δ); then 2^{−J} > δ. Put h_j := P_ξ f_j. For every ℓ ∈ G(ξ^⊥,1),

$$K^{\xi^\perp}_\delta(P_\xi f)(\ell)\ \le\ C\sum_{j=0}^{J} K^{\xi^\perp}_{2^{-j}}(|h_j|)(\ell).$$

*Proof.* Write V = ξ^⊥.

(a) *Fourier-localised majorant.* Fix χ₀ ∈ C_c^∞(B(0,1/2)) ⊂ C_c^∞(V), even, nonnegative and not identically zero.
Let θ₀ := (𝓕^{−1}χ₀)² ≥ 0; then θ̂₀ = χ₀*χ₀ is supported in B(0,1) and θ₀(0) > 0. Choose r₀ ∈ (0,1] with θ₀ ≥ θ₀(0)/2
on B(0,r₀) and set θ(x) := 2θ₀(r₀x)/θ₀(0). Then θ is Schwartz, θ ≥ 0, θ ≥ 1 on B(0,1), and supp θ̂ ⊂ B(0,1).

For T = T_δ(ℓ,b) with unit direction e, let R_T be 2 on Re and 2δ on e^⊥ ∩ V, and put Φ_T(x) := θ(R_T^{−1}(x−b)).
Then Φ_T ≥ χ_T, because T ⊂ b + R_T(B(0,1)). Also Φ̂_T vanishes unless |R_Tη| ≤ 1, which forces |η| ≤ 1/(2δ).

(b) *Truncation.* Let g := P_ξ f and g̃ := Σ_{j≤J} h_j = P_ξ(f * Ψ_J), where Ψ̂_J = ψ(2^{−J}·). By the slice theorem
ĝ = f̂ and the transform of g̃ is f̂ ψ(2^{−J}·) on V, so the two agree on B(0, 2^J) ⊃ supp Φ̂_T. By the multiplication
formula, ∫(g − g̃)Φ_T = ∫ (g − g̃)^ · 𝓕^{−1}Φ_T = 0. Hence

∫_T g ≤ ∫ gΦ_T = ∫ g̃Φ_T ≤ Σ_{j≤J} ∫ |h_j| Φ_T.

(c) *Schwartz tails at scale δ.* We have Φ_T ≤ C_N Σ_{m≥0} 2^{−mN} χ_{b+R_T(B(0,2^m))}. Each set
b + R_T(B(0,2^m)) lies in a cylinder of length 2^{m+2} and radius 2^{m+1}δ around b + ℓ, which is covered by
≤ C2^{4m} tubes T_δ(ℓ,b′). Hence ∫|h|Φ_T ≤ C|T_δ| K_δ|h|(ℓ).

(d) *Scale change for band-limited h.* Suppose supp ĥ ⊂ B(0, 2^{j+1}) and r = 2^{−j} ∈ [δ, 1]. Let ρ be Schwartz
with ρ̂ = 1 on B(0,2), and ρ_j := 2^{4j}ρ(2^j·). Then h = h*ρ_j, so |h| ≤ |h| * |ρ_j|, and

∫_{T_δ} |h| ≤ ∫ |h| (χ_{T_δ} * |ρ̃_j|).

For z ∈ N_{2^m r}(T_δ) \ N_{2^{m−1}r}(T_δ) with m ≥ 1 (for m = 0 read z ∈ N_r(T_δ)),

χ_{T_δ}*|ρ̃_j|(z) ≤ C_N r^{−4} 2^{−mN} ∫_{T_δ}(1 + |w−z|/r)^{−N} dw ≤ C 2^{−mN} δ³ r^{−3}.

Here the last step uses the fact that a tube of radius δ ≤ r contributes at most Cδ³·r to the integral.

Each N_{2^m r}(T_δ) is covered by ≤ C2^{5m} tubes T_r(ℓ,b′). Summing over m gives
∫_{T_δ}|h| ≤ Cδ³ K_r|h|(ℓ), that is, K_δ|h|(ℓ) ≤ C K_r|h|(ℓ).

Combining (b)–(d) with h = h_j, whose spectrum lies in B(0,2^{j+1}), and 2^{−j} ≥ 2^{−J} > δ, then taking the
supremum over b, proves the lemma. ∎

**Lemma 6 (X-ray smoothing).** Let 2 ≤ p ≤ ∞ and j ≥ 0, and let f ∈ L^p(R^5) be supported in B(0,1). Then

$$\Big(\int_{S^4}\|P_\xi f_j\|_{L^p(\xi^\perp)}^p\,d\sigma_4(\xi)\Big)^{1/p}\ \le\ C\,2^{-j/p}\,\|f\|_p .$$

*Proof.* Let S_j f := P_•((fχ_{B(0,1)}) * φ_j). This is linear, with values in functions on
{(ξ,y) : ξ ∈ S⁴, y ∈ ξ^⊥} equipped with dσ₄ dy.

*L² bound.* By Plancherel on ξ^⊥ and the slice theorem,
∫_{S⁴} ‖P_ξ u‖²_{L²(ξ^⊥)} dσ₄ = ∫_{S⁴} ∫_{ξ^⊥} |û|² dη dσ₄ = (3/4) ∫_{R^5} |û(ζ)|² |ζ|^{−1} dζ. The last step uses polar
coordinates in ξ^⊥ (|S³| = 2π²), the identity ∫_{S⁴} ∫_{S⁴∩ξ^⊥} F dσ_ξ dσ₄(ξ) = ∫_{S⁴} F dσ₄ (uniqueness of the
invariant probability measure), and |S⁴| = 8π²/3. Since supp φ̂_j ⊂ {|ζ| ≥ 2^{j−1}} for j ≥ 1, we get
‖S_j‖_{2→2} ≤ C2^{−j/2}. For j = 0 use |f̂| ≤ ‖f‖₁ ≤ C‖f‖₂.

*L^∞ bound.* We have P_ξ(fχ_B * φ_j) = P_ξ(fχ_B) * P_ξ φ_j, with ‖P_ξ(fχ_B)‖_∞ ≤ 2‖f‖_∞. Moreover P_ξ φ_j is the
4-dimensional Littlewood–Paley kernel of ψ|_{R⁴}, so its L¹(ξ^⊥) norm is bounded uniformly in j and ξ.

Riesz–Thorin interpolation between the two bounds gives the claim. ∎

### 5. Proof of Theorem A

We may assume f ≥ 0, since M_δ f = M_δ|f|. Lemmas 4 and 5 give

M_δ f(Rξ ⊕ ℓ) ≤ C Σ_{j=0}^{J(δ)} K^{ξ^⊥}_{2^{−j}}(|P_ξ f_j|)(ℓ).

By Lemma 3 and Minkowski's inequality,

$$\|M_\delta f\|_{L^p(G(5,2))}\le C\sum_{j\ge0}\Big(\int_{S^4}\int_{G(\xi^\perp,1)}\big|K^{\xi^\perp}_{2^{-j}}(|P_\xi f_j|)\big|^p\,d\gamma\,d\sigma_4\Big)^{1/p}
\le C\sum_{j\ge0}\mathcal K_4(p,2^{-j})\Big(\int_{S^4}\|P_\xi f_j\|_p^p\,d\sigma_4\Big)^{1/p}.$$

Lemma 6 bounds the right-hand side by C Σ_j 𝒦₄(p,2^{−j}) 2^{−j/p} ‖f‖_p. At p = p₀, Corollary 1 gives

𝒦₄(p₀, 2^{−j}) 2^{−j/p₀} ≤ C_ε 2^{−j(1 − 3/p₀ − ε)}.

Choose ε = (1 − 3/p₀)/2 > 0; the series converges, uniformly in δ. Here p₀ ≥ 2 as Lemma 6 requires.
For δ ∈ (1/10, 1] the bound is trivial. For p ∈ (p₀, ∞], interpolate (Marcinkiewicz) the sublinear operator M_δ
between L^{p₀}, uniformly bounded, and L^∞, with norm 1. Equivalently, run the same sum with the second estimate of
Corollary 1. ∎

*Exponent bookkeeping.* This is Bourgain's (3.17) moved up one dimension: the j-th term is
[𝒦₄(p,δ)^p · δ]^{1/p} = δ^{(p−3−εp)/p} with δ = 2^{−j}. It is summable exactly when p > 3. In Oberlin's notation it
is [O, Prop. 3.1] with α = 4 − p₀ + εp₀ < 1; in Wolff's it is [W, (16)] with q = p and β = 4/p₀ − 1 + ε < 1/p₀.

### 6. Proof of Corollary B

Suppose |E|* = 0. Let 𝒵 = ¼Z⁵. Every disc D(L,a) ⊂ E lies in B(z,1) for some z ∈ 𝒵, since
|a − z| ≤ √5/8 < 1/2 for a suitable z. For each z choose an open set U_z with E ∩ B(z,1) ⊂ U_z ⊂ B(z,1) and
|U_z| ≤ η_z.

If L ∈ Γ and D(L,a) ⊂ E ∩ B(z,1), then compactness gives P_δ(L,a) ⊂ U_z for all δ ≤ δ_L, so M_δ χ_{U_z}(L) = 1 for
all δ ≤ δ_L. Hence Γ ⊂ ∪_z ∪_{m≥10} F_{z,m}, where

F_{z,m} := ∩_{δ∈Q∩(0,1/m]} {M_δ χ_{U_z} ≥ 1}.

These sets are Borel by lower semicontinuity and increase in m. Since F_{z,m} ⊂ {M_{1/m} χ_{U_z} ≥ 1}, Theorem A
(translation-invariant, with p = p₀) gives γ(F_{z,m}) ≤ C^{p₀}|U_z|, and so γ(∪_m F_{z,m}) ≤ C^{p₀} η_z. Therefore
γ*(Γ) ≤ C^{p₀} Σ_z η_z, which is less than γ*(Γ) once Σ_z η_z is small enough: a contradiction.

For a (5,2)-set take Γ = G(5,2) and D(L, x_L) ⊂ x_L + L ⊂ E; a Borel E has |E| = |E|*.

For the N² bound with continuous f, note that N²f(L) ≤ C liminf_{δ→0} M_δ f(L): cover (x+L) ∩ B(0,1) by
C discs of radius 1/2, on each of which the plate averages converge to the disc average. Then apply Fatou, and pass
to lower semicontinuous f by monotone convergence. ∎

### 7. Remarks

1. **Threshold.** The method requires Σ_j 𝒦₄(p,2^{−j}) 2^{−j/p} < ∞ for some p ≥ 2, which is (∗).
   * Any Kakeya maximal estimate in R^4 strictly above dimension 3 suffices.
   * Wolff's dimension-3 bound fails even if its ε-loss were removed, since Σ_j 1 = ∞.
   * The margins are small but positive: ε < 1 − 3/p₀ = 0.01626 for d_KZ, and 0.00826 for 3 + 1/40.
   * Only p₀ > 3 matters; the exact value of p₀ plays no role.
2. **What the conclusion rests on.** At least one of [KZ, Thm 2 (v3)] or [GZ, Thm 1.1/Prop. 2.1 (v3)] + [KR] must
   be correct.
   * Both published exponents were later lowered on arXiv (3.0598 → 3.0496, and 3 + 1/28 → 3 + 1/40). Both corrected
     values remain above 3.
   * I checked the corrected arithmetic and the logical form of the statements used. I did not re-verify the
     planebrush or polynomial-partitioning arguments themselves.
   * The two routes are not fully independent: [KZ] uses the trilinear estimates of [GZ].
3. **Typos noticed in [KZ, v3, §7].** None of them affects the statement of Theorem 2, which is all we use.
   * The b-parameter "0" in Lemma 40, (112)–(113), cannot be literally true: a single fully shaded tube violates
     TE(d, a, 0). Lemma 38 yields b = 1 for the λ^{13/4} assertion and b = 1 − α′/3 for the λ^{75/28} one, so
     (112)–(113) hold with some b ≤ 1. That suffices, because the proof of Theorem 2 reduces to |𝕋| ∼ δ^{−3}.
   * The references to (112) and (113) are swapped in the proof of Theorem 2.
   * "4 − d₁ = (4 − α)θ + d₀(1 − θ)" should read "d₁ = …".
4. **Relation to the sources.** Theorem A is [O, Prop. 3.1] with (d,k) = (5,2). It is also the R^5 case of [B]'s
   Proposition 3.3 argument and of [W]'s criterion (16). The proof above is self-contained apart from the Kakeya input.
5. **Not obtained.**
   * The conjectured range p > 5/2, or L^p → L^q with q ≤ 2p ([O, Conj. 1.1]); we get p ≥ p₀ ≈ 3.05 with q = p.
   * Any (d,2) with d ≥ 6. The same method would need a Kakeya maximal estimate in R^{d−1} at dimension > d − 2, and
     [W] notes that (16) for every n would imply the Kakeya conjecture.

---

## Comparison and rating

I wrote this section after the section above was saved. Only then did I read `CONSTRUCTOR.md` (claim C1 =
its Theorem 5.1). The section above was not changed after reading it, apart from three wording fixes made before
the file was opened.

### Ratings

| Item | Rating |
|---|---|
| **Claim C1**: the 2-plane maximal operator N is bounded on L^p(R^5) for p > 3 (f supported in B(0,1)), and every (5,2)-Besicovitch set has positive measure | **VALID** |
| **Written proof of C1 in CONSTRUCTOR.md** (§§2, 4, 5.1: lift, conversion, positivity; deep input [KZ] (111) + Prop. 11) | **VALID** |
| Extras in CONSTRUCTOR.md not part of C1 (Theorem 5.2 on Frostman (5,2,t), Remark 5.3 on (6,3,t)) | **UNSURE** (not audited in detail; Lemma F looks standard) |

Both ratings carry the same condition, which the constructor also states: the deep part of [KZ] (Lemma 38 first
conclusion → (111), and Proposition 11) must be correct. That includes the step [KZ] omit, Prop. 32 ⟹ Prop. 37.
Neither of us re-proved it.
* My primary route, [KZ] v3 Theorem 2, depends on the same Lemma 38 machinery plus the corrected second conclusion,
  so it is no more robust.
* My backup route, [GZ] v3 Prop. 2.1 + [KR], avoids [KZ]'s Lemma 38 but depends on [GZ]'s unrefereed 2019 correction.

### Where the two write-ups agree

* **Mechanism.** Both use Bourgain's lift in R^5: X-ray slicing, Littlewood–Paley pieces, and the L² X-ray identity
  with constant |S³|/|S⁴| = 3/4. This gives a gain of 2^{−j/p} for p ≥ 2, against a loss of 2^{jα/p} from the
  Kakeya input at scale 2^{−j}.
* **Summability condition.** The two conditions are the same: α < 1 (constructor, Oberlin's notation) and
  β = α/p < 1/p (my (∗), Wolff's (16)).
* **Why the threshold is p > 3.** Both write-ups note that the ball example forces α ≥ 4 − p, and that Wolff's
  L³ → L^{9/2} bound is exactly borderline, so it does not lift.
* **Literature checks.**
  * [KZ] published Theorem 2 (d₀ ≈ 3.0598) and [GZ] published Theorem 1.1 (3 + 1/28) both have erroneous proofs.
    The arXiv corrections are d₁ ≈ 3.0496 and 3 + 1/40 respectively, and both are unrefereed.
  * Oberlin's arXiv v1 uses sharp cutoffs at the L^∞ step, which is a real flaw in that version.
  * Bourgain's Remark (3.5) has the same text in both readings.
  * Numerical values agree: α* = (257 − √17665)/128 = 0.969455, d₀ = 3.0598, d₁ = 3.0496.
* **Lift and positivity.** The constructor's Theorem 2.8 (via its Lemmas 2.1–2.7) matches my Lemmas 3–6 and
  Theorem A. Its Theorem 2.11 matches my Corollary B.

### Discrepancies

1. **Range of p.** The constructor's range (every p > 3) is correct; mine (p ≥ p₀ ≈ 3.0496, or 3.025) is correct but
   not optimal.
   * The gap closes by interpolating the R^4 Kakeya input with the trivial L¹ → L^∞ bound (constant r^{−3}), which I
     omitted. This is the constructor's Lemma B′. Applied to my Corollary 1 at 1/p = (1−t)/p₀ + t, it gives
     L^p → L^{q} with q ≥ p and exponent r^{−(4/p − 1) − O(ε)}, so (∗) holds for every p ∈ (3, p₀].
   * My Remark 5 ("we get p ≥ p₀") therefore understates what the method gives.
2. **Kakeya input and versions.** The constructor's input is the more robust of the two.
   * I cited [KZ] Theorem 2 in the unrefereed v3 (d₁ ≈ 3.0496), or [GZ] v3 + [KR] (3 + 1/40).
   * The constructor cites only refereed content: [KZ] eq. (111) = TE(4 − α* − ε, 75/28, 1 − α*/3) and
     Proposition 11. Together they give dimension D* = 4 − α* ≈ 3.0305 with the cardinality factor
     (δ³|𝕋|)^{b*}, b* = (D* − 1)/3. The misprint corrections B1–B4 it needs are confirmed in v3.
   * I agree with its Corollary 4.2: (111) + Prop. 11 alone prove the [KZ] Theorem 2 inequality at every d < 3.0305.
   * Since [KZ] v3's own proof of Theorem 2 passes through (111), the constructor's chain is a strict sub-chain of mine.
     I missed this.
3. **Restricted-to-strong conversion.** Both conversions are valid.
   * Mine starts from the unweighted bound, which has no cardinality factor. It uses random rotations, a Chernoff bound,
     greedy colouring and superadditivity to insert (δ³#𝕋)^{1/s} (Lemma 1), then dyadic dual weights (Lemma 2).
   * The constructor keeps the factor b* ≤ 1 from (111) and Prop. 11 (Lemma A), then proceeds by restricted weak type
     (Lemma B, using min(C, Z^{1/b}) ≤ C^{1−b}Z), lower exponents (Lemma B′) and a dyadic Marcinkiewicz argument
     (Lemma C). I re-derived Lemma B′'s identity (p₀/q)((4−D) + 3(q−D)) = 4 − p₀ with q = p₀(D−1)/(p₀−1), and
     Lemma C's dyadic sum.
   * The constructor's §4.7 also shows that **positivity alone** needs only the unweighted L^D → L¹(S³) form, through
     the L^q → L^r lift with r = 1. So my Lemmas 1–2 are needed only for the L^p → L^p statement, not for Corollary B.
4. **Form of the lift.** These are equivalent formulations.
   * I bound M_δ f uniformly in δ, truncating frequencies at J(δ) with Fourier-localised majorants (Lemma 5), and get
     N² by Fatou.
   * The constructor bounds N f directly: N f ≤ Σ_j Ñ f_j, where each Ñ f_j is controlled by M_{2^{−j}} of the
     X-ray transform through local constancy (Lemma 2.7). It also gives a general L^q → L^r version (Theorem 2.8)
     and a global disc form (Prop. 2.10).
5. **Generality of the positivity statement.** The constructor's Theorem 5.1(3) is stronger than my Corollary B.
   It needs only H²-positive intersections with translates (outer measures), while I need discs of radius 1/2.
6. **Oberlin's published proof.**
   * *Constructor's claim.* §5.2 and §6 item 4 say the published MRL proof of Prop. 3.1 "FAILED at the L^∞ step"
     (sharp cutoffs).
   * *What the sources show.* This is true of arXiv math/0512377v1 (line "φ̂₀ = χ_{B(0,1)}, φ̂_j = χ_{B(0,2^j)} −
     χ_{B(0,2^{j−1})}"). It is **not** true of the journal version (MRL 14 (2007), DOI 10.4310/mrl.2007.v14.n1.a7). That
     version takes φ₀ Schwartz with φ̂₀ ≡ 1 on B(0,1), supp φ̂₀ ⊂ B(0,2), and adds explicit Schwartz-tail Lemmas 3.2–3.3.
     The constructor says it did not see the journal text.
   * *Effect.* None on its proof, since it re-proves the lift in full. It does affect the literature assessment: the
     published Oberlin Prop. 3.1, applied with (d,k) = (5,2), is a valid citation for the lift.
7. **"False" vs "unproven".**
   * The constructor's table labels [GZ] published 3 + 1/28 "FAILED (false; authors' addendum)". The addendum
     withdraws the *argument*; the inequality is unproven, not refuted. It is implied by the R^4 Kakeya maximal
     conjecture.
   * The same applies to [KZ] Theorem 2 at d₀ ≈ 3.0598, where only the proof (Lemma 38, second conclusion, "α″ ≤ 3/4")
     fails.
   * This is wording only.
8. **[KZ] v3 typos.**
   * I flagged three: the b = 0 in (112)–(113), which is impossible as stated (a single fully shaded tube violates
     TE(d, a, 0)); swapped references to (112) and (113); and "4 − d₁ =" for "d₁ =".
   * The constructor quotes v3 (112) TE(d₀ − ε, 13/4, 0) verbatim and uses it in its unused Remark 4.8(a). That use is
     harmless: the corrected Lemma 38 gives TE(4 − α″, 13/4, **1**), and the remark's argument (Lemmas A–B) only needs
     b ≤ 1.
   * Conversely, the constructor lists published-version misprints that I did not check: B1 (Prop. 14's hypothesis
     should read (d−1)/3 ≤ b), B2 (sign of α′), B3, B4, B6 and B7. None contradicts my reading.
9. **Bibliographic detail.** The constructor dates [KZ] v3 "4 Sep 2025". My copy is stamped
   "arXiv:1902.00989v3 [math.CA] 7 Oct 2025". This does not matter mathematically.
10. **Scope.** The constructor also claims C2 (Frostman (5,2,t) for t > 5 + α* ≈ 5.9695) and a conditional (6,3,t)
    remark, and raises a novelty question about an arXiv paper of Li (2026) that I did not read. I made no
    corresponding claim. These items are rated UNSURE above and do not affect C1.

### Net assessment

The claim is VALID. It follows from published mathematics: Bourgain's lift (Oberlin, Prop. 3.1, published version)
plus any R^4 Kakeya maximal estimate strictly above dimension 3. The constructor's conservative choice of input
works: [KZ] (111) + Prop. 11, at D* ≈ 3.0305, refereed. The constructor's written proof is complete and correct in
every step I checked:
* Prop. 4.1;
* Lemmas A, B, B′, C and Theorem K;
* Lemmas 2.1–2.7 and Theorem 2.8;
* Props. 2.9–2.10 and Theorem 2.11.

Its only errors are in how it describes the literature (items 6–9 above), and none of them is used in the proof.

---
