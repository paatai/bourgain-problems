import Mathlib
import Sec5a

/-!
Section 5 of the paper (frozen text 9d15ef1e), second part: the dichotomy (I_θ)/(II_θ), Step B.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

lemma NullV.mono_k {k k' : ℕ} (hk : k ≤ k') {ε : ℝ} {U : Set X} (h : NullV k' ε U) :
    NullV k ε U := by
  intro f hf
  obtain ⟨u, hu, h'⟩ := h (fun j => if hj : j.val < k then f ⟨j.val, hj⟩ else 0) (by
    intro j
    by_cases hj : j.val < k
    · simpa [hj] using hf _
    · simp [hj])
  refine ⟨u, hu, fun j => ?_⟩
  have := h' ⟨j.val, lt_of_lt_of_le j.isLt hk⟩
  simpa [j.isLt] using this

/-- the set of the averages of an admissible system that have norm at least `θ` -/
def bigAv (θ : ℝ) (q : ℕ) (U : ℕ → Set X) : Set X :=
  {w | θ ≤ ‖w‖ ∧ ∃ u : ℕ → X, (∀ t < q, u t ∈ U t) ∧ w = (q : ℝ)⁻¹ • ∑ t ∈ Finset.range q, u t}

/-- property (I_θ); `D` is `D_x` -/
def PropI (D : Set X) (κ θ : ℝ) : Prop :=
  ∀ (Γ : Set (X →L[ℝ] ℝ)) (k : ℕ) (ε : ℝ) (q₀ : ℕ) (r : ℝ), Γ.Finite → 0 < ε → 0 < r → r < κ / 2 →
    ∃ q ≥ q₀, 1 ≤ q ∧ ∃ U hat, AdmSys D Γ r q U hat ∧ NullV k ε (bigAv θ q U)

/-- property (II_θ) -/
def PropII (D : Set X) (κ θ : ℝ) : Prop :=
  ∀ (Γ : Set (X →L[ℝ] ℝ)) (k : ℕ) (r : ℝ), Γ.Finite → 0 < r → r < κ / 2 →
    ∃ (R : ℕ) (v v' : ℕ → X), (∀ t < R, v t ∈ D) ∧ (∀ t < R, ‖v' t - v t‖ ≤ r) ∧
      (∀ t < R, ∀ g ∈ Γ, g (v' t) = 0) ∧ BasicList 2 ((List.range R).map v') ∧
      NullV k θ (v '' Iio R)

/-- subsequences of monotone systems -/
lemma MonoSys.sub {C : ℝ} {R q : ℕ} {V : ℕ → Submodule ℝ X} (h : MonoSys C R V) {e : ℕ → ℕ}
    (he : StrictMono e) (heR : ∀ s < q, e s < R) : MonoSys C q (fun s => V (e s)) := by
  intro w' hw' m hm
  let w : ℕ → X := fun t => ∑ s ∈ Finset.range q, if e s = t then w' s else 0
  have hw : ∀ t < R, w t ∈ V t := by
    intro t _
    refine Submodule.sum_mem _ fun s hs => ?_
    by_cases hst : e s = t
    · simp only [hst, ite_true]
      have := hw' s (Finset.mem_range.mp hs)
      simpa [hst] using this
    · simp only [hst, ite_false]
      exact Submodule.zero_mem _
  have hsum : ∀ M, ∑ t ∈ Finset.range M, w t =
      ∑ s ∈ Finset.range q, if e s < M then w' s else 0 := by
    intro M
    simp only [w]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [Finset.sum_ite_eq]
    simp [Finset.mem_range]
  have hR : ∑ t ∈ Finset.range R, w t = ∑ s ∈ Finset.range q, w' s := by
    rw [hsum]
    refine Finset.sum_congr rfl fun s hs => ?_
    simp [heR s (Finset.mem_range.mp hs)]
  rw [← hR]
  rcases Nat.lt_or_ge m q with hmq | hmq
  · have hM : ∑ t ∈ Finset.range (e m), w t = ∑ s ∈ Finset.range m, w' s := by
      rw [hsum]
      simp only [he.lt_iff_lt]
      rw [← Finset.sum_filter]
      congr 1
      ext s
      simp only [Finset.mem_filter, Finset.mem_range]
      omega
    rw [← hM]
    exact h w hw _ (heR m hmq).le
  · have : m = q := by omega
    rw [this, ← hR]
    exact h w hw R le_rfl

/-- subsystems of admissible systems; smaller `Γ`, larger `r` -/
lemma AdmSys.subsystem {D : Set X} {Γ Γ' : Set (X →L[ℝ] ℝ)} {r r' : ℝ} {R q : ℕ} {U : ℕ → Set X}
    {hat : ℕ → X → X} {C : ℝ} (h : AdmSys D Γ r R U hat C) (hΓ : Γ' ⊆ Γ) (hr : r ≤ r') {e : ℕ → ℕ}
    (he : StrictMono e) (heR : ∀ s < q, e s < R) :
    AdmSys D Γ' r' q (fun s => U (e s)) (fun s => hat (e s)) C where
  fin := fun s hs => h.fin _ (heR s hs)
  ne := fun s hs => h.ne _ (heR s hs)
  sub := fun s hs => h.sub _ (heR s hs)
  close := fun s hs u hu => (h.close _ (heR s hs) u hu).trans hr
  van := fun s hs u hu g hg => h.van _ (heR s hs) u hu g (hΓ hg)
  mono := MonoSys.sub h.mono he heR

/-- a set of `q` indices below `R`, written as an increasing sequence -/
lemma exists_enum {R : ℕ} (σ : Finset ℕ) (hσ : σ ⊆ Finset.range R) :
    ∃ e : ℕ → ℕ, StrictMono e ∧ (∀ s < σ.card, e s < R) ∧ ∀ s < σ.card, e s ∈ σ := by
  let e₀ := σ.orderEmbOfFin rfl
  refine ⟨fun s => if h : s < σ.card then e₀ ⟨s, h⟩ else R + s, ?_, ?_, ?_⟩
  · intro s t hst
    by_cases ht : t < σ.card
    · have hs : s < σ.card := hst.trans ht
      simp only [hs, ht, dite_true]
      exact e₀.strictMono hst
    · by_cases hs : s < σ.card
      · simp only [hs, ht, dite_true, dite_false]
        have := Finset.mem_range.mp (hσ (σ.orderEmbOfFin_mem rfl ⟨s, hs⟩))
        have h2 : e₀ ⟨s, hs⟩ < R := this
        omega
      · simp only [hs, ht, dite_false]
        omega
  · intro s hs
    simp only [hs, dite_true]
    exact Finset.mem_range.mp (hσ (σ.orderEmbOfFin_mem rfl ⟨s, hs⟩))
  · intro s hs
    simp only [hs, dite_true]
    exact σ.orderEmbOfFin_mem rfl ⟨s, hs⟩

/-- monotone systems of nonzero vectors are basic sequences -/
lemma basicList_of_mono {C : ℝ} (hC : 1 ≤ C) {R : ℕ} {v' : ℕ → X} {V : ℕ → Submodule ℝ X}
    (hV : MonoSys C R V) (hv : ∀ t < R, v' t ∈ V t) (h0 : ∀ t < R, v' t ≠ 0) :
    BasicList C ((List.range R).map v') := by
  have hlen : ((List.range R).map v').length = R := by simp
  have hget : ∀ i < R, ((List.range R).map v').getD i 0 = v' i := by
    intro i hi
    rw [List.getD_eq_getElem _ _ (by simpa using hi)]
    simp
  have hps : ∀ a : ℕ → ℝ, ∀ m ≤ R, psum ((List.range R).map v') a m =
      ∑ i ∈ Finset.range m, a i • v' i := by
    intro a m hm
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [hget i (lt_of_lt_of_le (Finset.mem_range.mp hi) hm)]
  refine ⟨?_, fun a m => ?_⟩
  · intro w hw
    obtain ⟨t, ht, rfl⟩ := List.mem_map.mp hw
    exact h0 t (List.mem_range.mp ht)
  · rw [hlen, hps a R le_rfl]
    rcases Nat.lt_or_ge m R with hm | hm
    · rw [hps a m hm.le]
      exact hV _ (fun t ht => Submodule.smul_mem _ _ (hv t ht)) m hm.le
    · have : psum ((List.range R).map v') a m = ∑ i ∈ Finset.range R, a i • v' i := by
        rw [← hps a R le_rfl]
        unfold psum
        symm
        refine Finset.sum_subset (Finset.range_subset_range.mpr hm) fun i _ hi => ?_
        have hi : ¬ i < R := fun h => hi (Finset.mem_range.mpr h)
        rw [List.getD_eq_default _ _ (by rw [hlen]; omega), smul_zero]
      rw [this]
      nlinarith [norm_nonneg (∑ i ∈ Finset.range R, a i • v' i)]

/-- Step B -/
theorem stepB {D : Set X} (hD : WNull D) {κ θ : ℝ} (hDκ : ∀ u ∈ D, κ ≤ ‖u‖)
    (hI : ¬ PropI D κ θ) : PropII D κ θ := by
  unfold PropI at hI
  push Not at hI
  obtain ⟨Γ₀, k₀, ε₀, q₀, r₀, hΓ₀, hε₀, hr₀, hr₀κ, hno⟩ := hI
  -- the length `q`
  set q := max q₀ 1 with hq
  have hq1 : 1 ≤ q := le_max_right _ _
  have hqpos : (0 : ℝ) < q := by exact_mod_cast hq1
  have hno := hno q (le_max_left _ _) hq1
  intro Γ k₁ r hΓ hr hrκ
  -- the paper has `k ≥ 1`
  suffices h : ∃ (R : ℕ) (v v' : ℕ → X), (∀ t < R, v t ∈ D) ∧ (∀ t < R, ‖v' t - v t‖ ≤ r) ∧
      (∀ t < R, ∀ g ∈ Γ, g (v' t) = 0) ∧ BasicList 2 ((List.range R).map v') ∧
      NullV (k₁ + 1) θ (v '' Iio R) by
    obtain ⟨R, v, v', h1, h2, h3, h4, h5⟩ := h
    exact ⟨R, v, v', h1, h2, h3, h4, h5.mono_k (Nat.le_succ _)⟩
  set k := k₁ + 1 with hk
  set R := 2 * k * q with hR
  -- the functionals `f_j^σ`
  let ι := {σ : Finset ℕ // σ ∈ Finset.powersetCard q (Finset.range R)}
  obtain ⟨U, hat, hA, hN⟩ := stepA hD (hΓ.union hΓ₀) (show 0 < min r r₀ by positivity)
    (Fintype.card (ι × Fin k₀)) hε₀ R
  have hσ : ∀ σ : ι, ∃ e : ℕ → ℕ, StrictMono e ∧ (∀ s < q, e s < R) ∧ (∀ s < q, e s ∈ σ.1) ∧
      ∃ f : Fin k₀ → (X →L[ℝ] ℝ), (∀ j, ‖f j‖ ≤ 1) ∧
        ∀ w ∈ bigAv θ q (fun s => U (e s)), ∃ j, ε₀ < |f j w| := by
    rintro ⟨σ, hσ⟩
    obtain ⟨h1, h2⟩ := Finset.mem_powersetCard.mp hσ
    obtain ⟨e, he1, he2, he3⟩ := exists_enum σ h1
    rw [h2] at he2 he3
    refine ⟨e, he1, he2, he3, ?_⟩
    have h3 := hno _ _ (hA.subsystem (Γ' := Γ₀) subset_union_right (min_le_right r r₀) he1 he2)
    unfold NullV at h3
    push Not at h3
    exact h3
  choose e he1 he2 he3 f hf1 hf2 using hσ
  have hv : ∀ t < R, ∃ v ∈ U t, ∀ i : ι × Fin k₀, |f i.1 i.2 v| ≤ ε₀ := fun t ht =>
    (hN t ht).fintype (fun i : ι × Fin k₀ => f i.1 i.2) (fun i => hf1 _ _)
  choose! v hv1 hv2 using hv
  -- (5.1)
  have h51 : ∀ σ : ι, ‖(q : ℝ)⁻¹ • ∑ s ∈ Finset.range q, v (e σ s)‖ < θ := by
    intro σ
    by_contra hcon
    rw [not_lt] at hcon
    obtain ⟨j, hj⟩ := hf2 σ _ ⟨hcon, fun s => v (e σ s), fun s hs => hv1 _ (he2 σ s hs), rfl⟩
    refine absurd hj (not_lt.mpr ?_)
    rw [map_smul, map_sum, smul_eq_mul, abs_mul, abs_inv, abs_of_pos hqpos,
      inv_mul_le_iff₀ hqpos]
    calc |∑ s ∈ Finset.range q, f σ j (v (e σ s))|
        ≤ ∑ s ∈ Finset.range q, |f σ j (v (e σ s))| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ _s ∈ Finset.range q, ε₀ :=
          Finset.sum_le_sum fun s hs => hv2 _ (he2 σ s (Finset.mem_range.mp hs)) (σ, j)
      _ = q * ε₀ := by simp
  -- fewer than `q` indices with a large value
  have hcount : ∀ g : X →L[ℝ] ℝ, ‖g‖ ≤ 1 → ∀ S ⊆ Finset.range R, (∀ t ∈ S, θ ≤ g (v t)) →
      S.card < q := by
    intro g hg S hS hθ
    by_contra hcon
    obtain ⟨σ, hσS, hσq⟩ := Finset.exists_subset_card_eq (not_lt.mp hcon)
    have hσ : σ ∈ Finset.powersetCard q (Finset.range R) :=
      Finset.mem_powersetCard.mpr ⟨hσS.trans hS, hσq⟩
    have h1 := h51 ⟨σ, hσ⟩
    have h2 : θ ≤ g ((q : ℝ)⁻¹ • ∑ s ∈ Finset.range q, v (e ⟨σ, hσ⟩ s)) := by
      rw [map_smul, map_sum, smul_eq_mul, le_inv_mul_iff₀ hqpos]
      calc (q : ℝ) * θ = ∑ _s ∈ Finset.range q, θ := by simp
        _ ≤ _ := Finset.sum_le_sum fun s hs =>
          hθ _ (hσS (he3 ⟨σ, hσ⟩ s (Finset.mem_range.mp hs)))
    have h3 : g ((q : ℝ)⁻¹ • ∑ s ∈ Finset.range q, v (e ⟨σ, hσ⟩ s)) ≤
        ‖(q : ℝ)⁻¹ • ∑ s ∈ Finset.range q, v (e ⟨σ, hσ⟩ s)‖ := by
      calc _ ≤ |g ((q : ℝ)⁻¹ • ∑ s ∈ Finset.range q, v (e ⟨σ, hσ⟩ s))| := le_abs_self _
        _ ≤ ‖g‖ * ‖(q : ℝ)⁻¹ • ∑ s ∈ Finset.range q, v (e ⟨σ, hσ⟩ s)‖ := by
            rw [← Real.norm_eq_abs]; exact g.le_opNorm _
        _ ≤ 1 * ‖(q : ℝ)⁻¹ • ∑ s ∈ Finset.range q, v (e ⟨σ, hσ⟩ s)‖ := by gcongr
        _ = _ := one_mul _
    linarith
  refine ⟨R, v, fun t => hat t (v t), fun t ht => hA.sub t ht (hv1 t ht),
    fun t ht => (hA.close t ht _ (hv1 t ht)).trans (min_le_left _ _),
    fun t ht g hg => hA.van t ht _ (hv1 t ht) g (Or.inl hg), ?_, ?_⟩
  · have hb := basicList_of_mono (by norm_num) hA.mono (v' := fun t => hat t (v t))
      (fun t ht => Submodule.subset_span ⟨v t, hv1 t ht, rfl⟩) (by
        intro t ht h0
        have h1 := (hA.close t ht _ (hv1 t ht)).trans (min_le_left _ _)
        have h2 := hDκ _ (hA.sub t ht (hv1 t ht))
        have h0 : hat t (v t) = 0 := h0
        rw [h0, zero_sub, norm_neg] at h1
        have : 0 < κ := by linarith
        linarith)
    exact ⟨hb.1, fun a m => (hb.2 a m).trans (by gcongr; norm_num)⟩
  · intro g hg
    by_contra hcon
    push Not at hcon
    have hbad : ∀ t ∈ Finset.range R, ∃ j : Fin k × Bool,
        θ ≤ (if j.2 then g j.1 else - g j.1) (v t) := by
      intro t ht
      obtain ⟨j, hj⟩ := hcon (v t) ⟨t, Finset.mem_range.mp ht, rfl⟩
      rcases lt_abs.mp hj with h | h
      · exact ⟨(j, true), by simpa using h.le⟩
      · exact ⟨(j, false), by simpa using h.le⟩
    choose! jj hjj using hbad
    have hcard : (Finset.univ : Finset (Fin k × Bool)).card * q ≤ (Finset.range R).card := by
      simp [hR]
      nlinarith
    obtain ⟨j, _, hj⟩ := Finset.exists_le_card_fiber_of_mul_le_card_of_maps_to
      (f := jj) (fun t _ => Finset.mem_univ (jj t)) ⟨(⟨0, by omega⟩, true), Finset.mem_univ _⟩ hcard
    refine absurd (hcount (if j.2 then g j.1 else - g j.1) ?_
      (Finset.filter (fun t => jj t = j) (Finset.range R)) (Finset.filter_subset _ _) ?_)
      (not_lt.mpr hj)
    · by_cases h : j.2
      · simpa [h] using hg j.1
      · simpa [h] using hg j.1
    · intro t ht
      obtain ⟨h1, h2⟩ := Finset.mem_filter.mp ht
      have := hjj t h1
      rwa [h2] at this

end P003

#print axioms P003.stepB
