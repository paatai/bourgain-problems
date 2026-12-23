import Mathlib
import RNPSigns
import Final3

/-!
One step of the construction of the tree (Section 3.5 of the paper).  The nodes of the tree are the natural numbers; in the step `s` the
node `s` gets its point `x`, and its children `a, …, a + 2K - 1` get their cells.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] {𝒞 : Set (Set X)} {κ : ℝ}

/-- Lemma 3 with the finite-dimensional space of the corrections -/
lemma lemma3F {Γ : Set (X →L[ℝ] ℝ)} (hΓ : Γ.Finite) {ε : ℝ} (hε : 0 < ε) :
    ∃ (τ : ℝ) (F : Submodule ℝ X), 0 < τ ∧ FiniteDimensional ℝ F ∧
      ∀ x : X, (∀ g ∈ Γ, |g x| ≤ τ) → ∃ y ∈ F, ‖y‖ ≤ ε ∧ ∀ g ∈ Γ, g y = g x := by
  have := hΓ.fintype
  let T : X →ₗ[ℝ] (Γ → ℝ) := LinearMap.pi fun g => (g : X →L[ℝ] ℝ).toLinearMap
  obtain ⟨S, hS⟩ := T.rangeRestrict.exists_rightInverse_of_surjective
    (LinearMap.range_rangeRestrict T)
  let S' := LinearMap.toContinuousLinearMap S
  refine ⟨ε / (‖S'‖ + 1), LinearMap.range S, by positivity, inferInstance,
    fun x hx => ⟨S (T.rangeRestrict x), ⟨_, rfl⟩, ?_, ?_⟩⟩
  · have h1 : ‖T.rangeRestrict x‖ ≤ ε / (‖S'‖ + 1) := by
      rw [← Submodule.norm_coe]
      refine (pi_norm_le_iff_of_nonneg (by positivity)).mpr fun g => ?_
      exact hx g g.2
    calc ‖S (T.rangeRestrict x)‖ = ‖S' (T.rangeRestrict x)‖ := rfl
      _ ≤ ‖S'‖ * ‖T.rangeRestrict x‖ := S'.le_opNorm _
      _ ≤ (‖S'‖ + 1) * (ε / (‖S'‖ + 1)) := by gcongr; linarith
      _ = ε := by field_simp
  · intro g hg
    have h2 : T.rangeRestrict (S (T.rangeRestrict x)) = T.rangeRestrict x :=
      LinearMap.congr_fun hS _
    exact congrFun (congrArg Subtype.val h2) ⟨g, hg⟩

/-- the state of the construction before a step, together with the data produced in the last step -/
structure St (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X] where
  /-- number of nodes -/
  a : ℕ
  /-- the cells -/
  C : ℕ → Set X
  /-- a finite-dimensional space that contains everything that has been chosen -/
  E : Submodule ℝ X
  K : ℕ
  l : ℕ → ℝ
  x : X
  Q : Set X
  W : X → X
  ζ : ℕ → X

structure Val (𝒞 : Set (Set X)) (s : ℕ) (S : St X) : Prop where
  lt : s < S.a
  mem : ∀ t, S.C t ∈ 𝒞
  fin : FiniteDimensional ℝ S.E

/-- the properties of the step `s` -/
structure Step (𝒞 : Set (Set X)) (κ ε θ₁ θ₂ : ℝ) (N kf : ℕ → ℕ) (s : ℕ) (S S' : St X) : Prop where
  ha : S'.a = S.a + 2 * S'.K
  hK : 1 ≤ S'.K
  l0 : ∀ j, 0 ≤ S'.l j
  l1 : ∑ j ∈ Finset.range S'.K, S'.l j = 1
  shr : ∀ t < S.a, S'.C t ⊆ S.C t
  Qmem : S'.Q ∈ 𝒞
  Qsub : S'.Q ⊆ S.C s
  xQ : S'.x ∈ S'.Q
  chQ : ∀ c, S.a ≤ c → c < S'.a → S'.C c ⊆ S'.Q
  bar : ∀ i < 2, ∀ y : ℕ → X, (∀ j < S'.K, y j ∈ S'.C (S.a + 2 * j + i)) →
    ‖∑ j ∈ Finset.range S'.K, S'.l j • y j - S'.x‖ ≤ ε
  sep : ∀ j < S'.K, ∀ j' < S'.K, ∀ y ∈ S'.C (S.a + 2 * j), ∀ y' ∈ S'.C (S.a + 2 * j' + 1), κ / 4 ≤ ‖y - y'‖
  W1 : ∀ y ∈ S'.Q, ‖S'.W y‖ ≤ ε
  WE : ∀ y ∈ S'.Q, S'.W y ∈ S'.E
  EE : S.E ≤ S'.E
  xE : S'.x ∈ S'.E
  ζE : ∀ k, S'.ζ k ∈ S'.E
  mono1 : ∀ y : ℕ → X, (∀ t, s < t → t < S'.a → y t ∈ S'.C t) → ∀ u ∈ S.E, ∀ (β : ℝ) (b b' : ℕ → ℝ),
    ‖u + β • S'.x + ∑ t ∈ Finset.Ico (s + 1) S.a, b t • y t‖ ≤
      θ₁ * ‖(u + β • S'.x + ∑ t ∈ Finset.Ico (s + 1) S.a, b t • y t) +
        ∑ c ∈ Finset.Ico S.a S'.a, b' c • (y c - S'.x - S'.W (y c))‖
  mono2 : ∀ y : ℕ → X, (∀ t, s < t → t < S'.a → y t ∈ S'.C t) → ∀ u ∈ S.E, ∀ (β : ℝ) (b b' : ℕ → ℝ),
    ∀ z ∈ Submodule.span ℝ (range S'.ζ),
    ‖(u + β • S'.x + ∑ t ∈ Finset.Ico (s + 1) S.a, b t • y t) +
        ∑ c ∈ Finset.Ico S.a S'.a, b' c • (y c - S'.x - S'.W (y c))‖ ≤
      θ₂ * ‖((u + β • S'.x + ∑ t ∈ Finset.Ico (s + 1) S.a, b t • y t) +
        ∑ c ∈ Finset.Ico S.a S'.a, b' c • (y c - S'.x - S'.W (y c))) + z‖
  hl1 : HasL1n X → ∀ a : ℕ → ℝ,
    1 / 2 * ∑ i ∈ Finset.range (N S'.a), |a i| ≤ ‖∑ i ∈ Finset.range (N S'.a), a i • S'.ζ i‖ ∧
      ‖∑ i ∈ Finset.range (N S'.a), a i • S'.ζ i‖ ≤ ∑ i ∈ Finset.range (N S'.a), |a i|
  havg : ¬ HasL1n X → ∀ r ≤ s, ∀ B ⊆ Finset.Ico (s + 1) S'.a, B.card = 2 ^ kf r →
    ∀ y y' : ℕ → X, (∀ t ∈ B, y t ∈ S'.C t) → (∀ t ∈ B, y' t ∈ S'.C t) →
      ‖∑ t ∈ B, (y t - y' t)‖ ≤ 1 / ((r : ℝ) + 1) * 2 ^ kf r

theorem exists_step (h : Cells 𝒞 κ) (hX : CPCP X) {ε θ₁ θ₂ : ℝ} (hε : 0 < ε) (hθ₁ : 1 < θ₁) (hθ₂ : 1 < θ₂)
    (N kf : ℕ → ℕ)
    (hkf : ¬ HasL1n X → ∀ r, ∀ B : Finset ℕ, B.card = 2 ^ kf r → ∀ C : ℕ → Set X, (∀ t, C t ∈ 𝒞) →
      ∃ C', Shr 𝒞 C' C ∧ ∀ y y' : ℕ → X, (∀ t ∈ B, y t ∈ C' t) → (∀ t ∈ B, y' t ∈ C' t) →
        ‖∑ t ∈ B, (y t - y' t)‖ ≤ 1 / ((r : ℝ) + 1) * 2 ^ kf r)
    (s : ℕ) (S : St X) (hS : Val 𝒞 s S) : ∃ S', Val 𝒞 (s + 1) S' ∧ Step 𝒞 κ ε θ₁ θ₂ N kf s S S' := by
  classical
  have hfin := hS.fin
  obtain ⟨C₁, Γ, hC₁, hΓf, hΓ1, hΓn⟩ := h.norming S.E (Finset.Ico s S.a) hθ₁ S.C hS.mem
  obtain ⟨τ, F, hτ, hFf, hF⟩ := lemma3F hΓf hε
  obtain ⟨Q, hQ, hQs, hosc⟩ := h.osc hΓf hτ (C₁ s) (hC₁ s).1
  obtain ⟨K, l, D, x, hK, hl0, hl1, hD, hxQ, hbar⟩ := h.split hX hQ hε
  have hW : ∀ y ∈ Q, ∃ w ∈ F, ‖w‖ ≤ ε ∧ ∀ g ∈ Γ, g w = g (y - x) := by
    intro y hy
    refine hF (y - x) fun g hg => ?_
    rw [map_sub]
    exact hosc g hg y hy x hxQ
  choose! W hWF hWε hWΓ using hW
  let C₂ : ℕ → Set X := fun t => if t < S.a then C₁ t else D ((t - S.a) / 2)
  have hC₂ : ∀ t, C₂ t ∈ 𝒞 := by
    intro t
    simp only [C₂]
    split_ifs
    · exact (hC₁ t).1
    · exact (hD _).1
  have hC₂o : ∀ t < S.a, C₂ t = C₁ t := fun t ht => by simp [C₂, ht]
  have hC₂n : ∀ j, ∀ i < 2, C₂ (S.a + 2 * j + i) = D j := by
    intro j i hi
    have h1 : ¬ S.a + 2 * j + i < S.a := by omega
    have h2 : (S.a + 2 * j + i - S.a) / 2 = j := by omega
    simp [C₂, h1, h2]
  -- separation of the two groups of children
  obtain ⟨C₃, hC₃, hsep⟩ := exists_shrink (𝒞 := 𝒞) (Finset.range K ×ˢ Finset.range K)
    (fun p C => ∀ y ∈ C (S.a + 2 * p.1), ∀ y' ∈ C (S.a + 2 * p.2 + 1), κ / 4 ≤ ‖y - y'‖)
    (fun p _ C C' hs hp y hy y' hy' => hp y ((hs _).2 hy) y' ((hs _).2 hy'))
    (fun p _ C hC => by
      obtain ⟨A, hA, hA1, B, hB, hB1, hAB⟩ := h.far (hC (S.a + 2 * p.1)) (hC (S.a + 2 * p.2 + 1))
      have hne : S.a + 2 * p.1 ≠ S.a + 2 * p.2 + 1 := by omega
      refine ⟨Function.update (Function.update C (S.a + 2 * p.1) A) (S.a + 2 * p.2 + 1) B, fun t => ?_, ?_⟩
      · by_cases h1 : t = S.a + 2 * p.2 + 1
        · subst h1; simpa using ⟨hB, hB1⟩
        · rw [Function.update_of_ne h1]
          by_cases h2 : t = S.a + 2 * p.1
          · subst h2; simpa using ⟨hA, hA1⟩
          · rw [Function.update_of_ne h2]; exact ⟨hC t, subset_rfl⟩
      · rw [Function.update_self, Function.update_of_ne hne, Function.update_self]
        exact hAB) C₂ hC₂
  set a' := S.a + 2 * K with ha'
  -- robust norming after the children exist
  have hE₁ : FiniteDimensional ℝ (S.E ⊔ Submodule.span ℝ {x} ⊔ F : Submodule ℝ X) := inferInstance
  obtain ⟨C₄, Γ', hC₄, hΓ'f, hΓ'1, hΓ'n⟩ := h.norming (S.E ⊔ Submodule.span ℝ {x} ⊔ F)
    (Finset.Ico (s + 1) a') hθ₂ C₃ fun t => (hC₃ t).1
  have hζ : ∃ ζ : ℕ → X, (∀ k, ∀ g ∈ Γ', g (ζ k) = 0) ∧ (range ζ).Finite ∧ (HasL1n X → ∀ b : ℕ → ℝ,
      1 / 2 * ∑ i ∈ Finset.range (N a'), |b i| ≤ ‖∑ i ∈ Finset.range (N a'), b i • ζ i‖ ∧
      ‖∑ i ∈ Finset.range (N a'), b i • ζ i‖ ≤ ∑ i ∈ Finset.range (N a'), |b i|) := by
    by_cases hL : HasL1n X
    · obtain ⟨ζ, h1, h2⟩ := lemma6 hL hΓ'f (N a')
      refine ⟨fun k => if k < N a' then ζ k else 0, fun k g hg => ?_, ?_, fun _ b => ?_⟩
      · dsimp only
        split_ifs with hk
        · exact h1 k hk g hg
        · exact map_zero g
      · refine (((Finset.range (N a')).finite_toSet.image ζ).insert 0).subset ?_
        rintro _ ⟨k, rfl⟩
        dsimp only
        split_ifs with hk
        · exact mem_insert_of_mem _ ⟨k, by simpa using hk, rfl⟩
        · exact mem_insert _ _
      · have h3 : ∑ i ∈ Finset.range (N a'), b i • (if i < N a' then ζ i else 0) =
            ∑ i ∈ Finset.range (N a'), b i • ζ i :=
          Finset.sum_congr rfl fun i hi => by simp [Finset.mem_range.mp hi]
        rw [h3]; exact h2 b
    · exact ⟨fun _ => 0, by simp, by simp, fun h' => absurd h' hL⟩
  obtain ⟨ζ, hζΓ, hζf, hζ1⟩ := hζ
  have htask : ∃ C₅, Shr 𝒞 C₅ C₄ ∧ (¬ HasL1n X → ∀ r ≤ s, ∀ B ⊆ Finset.Ico (s + 1) a', B.card = 2 ^ kf r →
      ∀ y y' : ℕ → X, (∀ t ∈ B, y t ∈ C₅ t) → (∀ t ∈ B, y' t ∈ C₅ t) →
        ‖∑ t ∈ B, (y t - y' t)‖ ≤ 1 / ((r : ℝ) + 1) * 2 ^ kf r) := by
    by_cases hL : HasL1n X
    · exact ⟨C₄, fun t => ⟨(hC₄ t).1, subset_rfl⟩, fun h' => absurd hL h'⟩
    · obtain ⟨C₅, h1, h2⟩ := exists_shrink (𝒞 := 𝒞)
        (Finset.range (s + 1) ×ˢ (Finset.Ico (s + 1) a').powerset)
        (fun p C => p.2.card = 2 ^ kf p.1 → ∀ y y' : ℕ → X, (∀ t ∈ p.2, y t ∈ C t) →
          (∀ t ∈ p.2, y' t ∈ C t) → ‖∑ t ∈ p.2, (y t - y' t)‖ ≤ 1 / ((p.1 : ℝ) + 1) * 2 ^ kf p.1)
        (fun p _ C C' hs hp hc y y' hy hy' => hp hc y y' (fun t ht => (hs t).2 (hy t ht))
          (fun t ht => (hs t).2 (hy' t ht)))
        (fun p _ C hC => by
          by_cases hc : p.2.card = 2 ^ kf p.1
          · obtain ⟨C', h3, h4⟩ := hkf hL p.1 p.2 hc C hC
            exact ⟨C', h3, fun _ => h4⟩
          · exact ⟨C, fun t => ⟨hC t, subset_rfl⟩, fun h' => absurd h' hc⟩) C₄ fun t => (hC₄ t).1
      exact ⟨C₅, h1, fun _ r hr B hB => h2 (r, B) (Finset.mem_product.mpr
        ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le hr), Finset.mem_powerset.mpr hB⟩)⟩
  obtain ⟨C₅, hC₅, havg⟩ := htask
  have h52 : Shr 𝒞 C₅ C₂ := (hC₅.trans hC₄).trans hC₃
  have hlt := hS.lt
  have hold : ∀ t < S.a, C₅ t ⊆ C₁ t := fun t ht => by
    have := (h52 t).2
    rwa [hC₂o t ht] at this
  have hnewD : ∀ j, ∀ i < 2, C₅ (S.a + 2 * j + i) ⊆ D j := fun j i hi => by
    have := (h52 (S.a + 2 * j + i)).2
    rwa [hC₂n j i hi] at this
  have hnew : ∀ c, S.a ≤ c → C₅ c ⊆ Q := by
    intro c hc
    have h1 : c = S.a + 2 * ((c - S.a) / 2) + (c - S.a) % 2 := by omega
    rw [h1]
    exact (hnewD _ _ (Nat.mod_lt _ (by norm_num))).trans (hD _).2
  have hζspan : ∀ z ∈ Submodule.span ℝ (range ζ), ∀ g ∈ Γ', g z = 0 := by
    intro z hz g hg
    have : Submodule.span ℝ (range ζ) ≤ LinearMap.ker g.toLinearMap := by
      rw [Submodule.span_le]
      rintro _ ⟨k, rfl⟩
      exact hζΓ k g hg
    exact this hz
  have hζfin : FiniteDimensional ℝ (Submodule.span ℝ (range ζ)) := FiniteDimensional.span_of_finite ℝ hζf
  refine ⟨⟨a', C₅, S.E ⊔ Submodule.span ℝ {x} ⊔ F ⊔ Submodule.span ℝ (range ζ), K, l, x, Q, W, ζ⟩,
    ⟨by change s + 1 < a'; omega, fun t => (h52 t).1, inferInstance⟩, ?_⟩
  refine
    { ha := rfl
      hK := hK
      l0 := hl0
      l1 := hl1
      shr := fun t ht => (hold t ht).trans (hC₁ t).2
      Qmem := hQ
      Qsub := hQs.trans (hC₁ s).2
      xQ := hxQ
      chQ := fun c hc _ => hnew c hc
      bar := fun i hi y hy => hbar y fun j hj => hnewD j i hi (hy j hj)
      sep := fun j hj j' hj' y hy y' hy' => hsep (j, j') (Finset.mem_product.mpr
        ⟨Finset.mem_range.mpr hj, Finset.mem_range.mpr hj'⟩) y (((hC₅.trans hC₄) _).2 hy) y'
        (((hC₅.trans hC₄) _).2 hy')
      W1 := hWε
      WE := fun y hy => Submodule.mem_sup_left (Submodule.mem_sup_right (hWF y hy))
      EE := le_sup_of_le_left (le_sup_of_le_left le_sup_left)
      xE := Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_right
        (Submodule.mem_span_singleton_self x)))
      ζE := fun k => Submodule.mem_sup_right (Submodule.subset_span ⟨k, rfl⟩)
      mono1 := ?_
      mono2 := ?_
      hl1 := hζ1
      havg := havg }
  · intro y hy u hu β b b'
    dsimp only at hy ⊢
    set v := u + β • x + ∑ t ∈ Finset.Ico (s + 1) S.a, b t • y t with hv
    obtain ⟨g, hg, hgv⟩ := hΓn (Function.update y s x) (fun t ht => by
      obtain ⟨h1, h2⟩ := Finset.mem_Ico.mp ht
      by_cases hts : t = s
      · subst hts; simpa using hQs hxQ
      · rw [Function.update_of_ne hts]
        exact hold t h2 (hy t (by omega) (by omega))) u hu (Function.update b s β)
    have h1 : u + ∑ t ∈ Finset.Ico s S.a, Function.update b s β t • Function.update y s x t = v := by
      rw [Finset.sum_eq_sum_Ico_succ_bot hlt, Function.update_self, Function.update_self, hv, add_assoc]
      congr 2
      refine Finset.sum_congr rfl fun t ht => ?_
      have : t ≠ s := by have := (Finset.mem_Ico.mp ht).1; omega
      rw [Function.update_of_ne this, Function.update_of_ne this]
    rw [h1] at hgv
    have h2 : g (∑ c ∈ Finset.Ico S.a a', b' c • (y c - x - W (y c))) = 0 := by
      rw [map_sum]
      refine Finset.sum_eq_zero fun c hc => ?_
      obtain ⟨h3, h4⟩ := Finset.mem_Ico.mp hc
      have h5 : y c ∈ Q := hnew c h3 (hy c (by omega) h4)
      rw [map_smul, map_sub, hWΓ _ h5 g hg, sub_self, smul_zero]
    calc ‖v‖ ≤ θ₁ * g v := hgv
      _ = θ₁ * g (v + ∑ c ∈ Finset.Ico S.a a', b' c • (y c - x - W (y c))) := by rw [map_add g v, h2, add_zero]
      _ ≤ _ := by gcongr; exact apply_le (hΓ1 g hg) _
  · intro y hy u hu β b b' z hz
    dsimp only at hy hz ⊢
    set v := (u + β • x + ∑ t ∈ Finset.Ico (s + 1) S.a, b t • y t) +
      ∑ c ∈ Finset.Ico S.a a', b' c • (y c - x - W (y c)) with hv
    have h1 : v = (u + β • x - ∑ c ∈ Finset.Ico S.a a', b' c • (x + W (y c))) +
        ∑ t ∈ Finset.Ico (s + 1) a', (if t < S.a then b t else b' t) • y t := by
      rw [← Finset.sum_Ico_consecutive _ (show s + 1 ≤ S.a by omega) (show S.a ≤ a' by omega)]
      have h2 : ∑ t ∈ Finset.Ico (s + 1) S.a, (if t < S.a then b t else b' t) • y t =
          ∑ t ∈ Finset.Ico (s + 1) S.a, b t • y t :=
        Finset.sum_congr rfl fun t ht => by rw [ite_eq_left (Finset.mem_Ico.mp ht).2]
      have h3 : ∑ t ∈ Finset.Ico S.a a', (if t < S.a then b t else b' t) • y t =
          ∑ t ∈ Finset.Ico S.a a', b' t • y t :=
        Finset.sum_congr rfl fun t ht => by rw [ite_eq_right (not_lt.mpr (Finset.mem_Ico.mp ht).1)]
      have h4 : ∑ c ∈ Finset.Ico S.a a', b' c • (y c - x - W (y c)) =
          ∑ t ∈ Finset.Ico S.a a', b' t • y t - ∑ c ∈ Finset.Ico S.a a', b' c • (x + W (y c)) := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun c _ => ?_
        rw [← smul_sub]; congr 1; abel
      rw [h2, h3, hv, h4]
      abel
    have h2 : u + β • x - ∑ c ∈ Finset.Ico S.a a', b' c • (x + W (y c)) ∈
        S.E ⊔ Submodule.span ℝ {x} ⊔ F := by
      have hx' : x ∈ S.E ⊔ Submodule.span ℝ {x} ⊔ F :=
        Submodule.mem_sup_left (Submodule.mem_sup_right (Submodule.mem_span_singleton_self x))
      refine Submodule.sub_mem _ (Submodule.add_mem _ (Submodule.mem_sup_left (Submodule.mem_sup_left hu))
        (Submodule.smul_mem _ _ hx')) (Submodule.sum_mem _ fun c hc => Submodule.smul_mem _ _
          (Submodule.add_mem _ hx' (Submodule.mem_sup_right (hWF _ ?_))))
      obtain ⟨h3, h4⟩ := Finset.mem_Ico.mp hc
      exact hnew c h3 (hy c (by omega) h4)
    obtain ⟨g, hg, hgv⟩ := hΓ'n y (fun t ht => by
      obtain ⟨h3, h4⟩ := Finset.mem_Ico.mp ht
      exact (hC₅ t).2 (hy t (by omega) h4)) _ h2 fun t => if t < S.a then b t else b' t
    rw [← h1] at hgv
    calc ‖v‖ ≤ θ₂ * g v := hgv
      _ = θ₂ * g (v + z) := by rw [map_add g v, hζspan z hz g hg, add_zero]
      _ ≤ _ := by gcongr; exact apply_le (hΓ'1 g hg) _

end P003

#print axioms P003.exists_step
