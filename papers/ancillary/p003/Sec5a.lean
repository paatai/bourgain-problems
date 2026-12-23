import Mathlib
import Sec7

/-!
Section 5 of the paper (frozen text 9d15ef1e), first part:
Lemma 13(a), Lemma 3, admissible systems and Step A.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- `0` belongs to the weak closure of `D` (in terms of basic weak neighbourhoods) -/
def WNull (D : Set X) : Prop :=
  ∀ Γ : Set (X →L[ℝ] ℝ), Γ.Finite → ∀ r : ℝ, 0 < r → ∃ u ∈ D, ∀ g ∈ Γ, |g u| ≤ r

/-- `(k,ε)`-null sets of vectors -/
def NullV (k : ℕ) (ε : ℝ) (U : Set X) : Prop :=
  ∀ f : Fin k → (X →L[ℝ] ℝ), (∀ j, ‖f j‖ ≤ 1) → ∃ u ∈ U, ∀ j, |f j u| ≤ ε

/-- the same with an arbitrary finite index set for the functionals -/
lemma NullV.fintype {ι : Type*} [Fintype ι] {ε : ℝ} {U : Set X} (h : NullV (Fintype.card ι) ε U)
    (f : ι → (X →L[ℝ] ℝ)) (hf : ∀ j, ‖f j‖ ≤ 1) : ∃ u ∈ U, ∀ j, |f j u| ≤ ε := by
  obtain ⟨u, hu, h'⟩ := h (fun j => f ((Fintype.equivFin ι).symm j)) (fun j => hf _)
  exact ⟨u, hu, fun j => by simpa using h' (Fintype.equivFin ι j)⟩

/-- Lemma 13(a) -/
lemma lemma13a {D : Set X} (hD : WNull D) {Γ : Set (X →L[ℝ] ℝ)} (hΓ : Γ.Finite) (k : ℕ)
    {ε r : ℝ} (hε : 0 < ε) (hr : 0 < r) :
    ∃ U : Set X, U.Finite ∧ U ⊆ D ∧ NullV k ε U ∧ ∀ u ∈ U, ∀ g ∈ Γ, |g u| ≤ r := by
  have hcomp : IsCompact (Set.pi univ fun _ : Fin k =>
      (WeakDual.toStrongDual ⁻¹' Metric.closedBall (0 : X →L[ℝ] ℝ) 1 : Set (WeakDual ℝ X))) :=
    isCompact_univ_pi fun _ => WeakDual.isCompact_closedBall 0 1
  have hsel : ∀ f : Fin k → WeakDual ℝ X, ∃ u ∈ D, (∀ j, |f j u| < ε) ∧ ∀ g ∈ Γ, |g u| ≤ r := by
    intro f
    obtain ⟨u, hu, h⟩ := hD (Γ ∪ range fun j => WeakDual.toStrongDual (f j))
      (hΓ.union (finite_range _)) (min (ε / 2) r) (by positivity)
    refine ⟨u, hu, fun j => ?_, fun g hg => (h g (Or.inl hg)).trans (min_le_right _ _)⟩
    have h' : |f j u| ≤ ε / 2 := (h _ (Or.inr ⟨j, rfl⟩)).trans (min_le_left _ _)
    linarith
  choose u hu1 hu2 hu3 using hsel
  obtain ⟨t, _, ht⟩ := hcomp.elim_nhds_subcover (fun f => {f' | ∀ j, |f' j (u f)| < ε}) (by
    intro f _
    refine IsOpen.mem_nhds ?_ (hu2 f)
    have : {f' : Fin k → WeakDual ℝ X | ∀ j, |f' j (u f)| < ε} =
        ⋂ j, {f' : Fin k → WeakDual ℝ X | |f' j (u f)| < ε} := by ext; simp
    rw [this]
    refine isOpen_iInter_of_finite fun j => ?_
    exact isOpen_lt ((WeakDual.eval_continuous (u f)).comp (continuous_apply j)).abs
      continuous_const)
  refine ⟨u '' (t : Set _), t.finite_toSet.image u, ?_, ?_, ?_⟩
  · rintro _ ⟨f, _, rfl⟩
    exact hu1 f
  · intro f hf
    have hmem : (fun j => StrongDual.toWeakDual (f j)) ∈ Set.pi univ fun _ : Fin k =>
        (WeakDual.toStrongDual ⁻¹' Metric.closedBall (0 : X →L[ℝ] ℝ) 1 : Set (WeakDual ℝ X)) := by
      intro j _
      simpa using hf j
    obtain ⟨f₀, hf₀, h⟩ := mem_iUnion₂.mp (ht hmem)
    exact ⟨u f₀, ⟨f₀, hf₀, rfl⟩, fun j => (h j).le⟩
  · rintro _ ⟨f, _, rfl⟩
    exact hu3 f

/-- Lemma 3 (the finite-dimensional space `F` of the lemma is not needed in Section 5) -/
lemma lemma3 {Γ : Set (X →L[ℝ] ℝ)} (hΓ : Γ.Finite) {ε : ℝ} (hε : 0 < ε) :
    ∃ τ : ℝ, 0 < τ ∧ ∀ x : X, (∀ g ∈ Γ, |g x| ≤ τ) → ∃ y : X, ‖y‖ ≤ ε ∧ ∀ g ∈ Γ, g y = g x := by
  have := hΓ.fintype
  let T : X →ₗ[ℝ] (Γ → ℝ) := LinearMap.pi fun g => (g : X →L[ℝ] ℝ).toLinearMap
  obtain ⟨S, hS⟩ := T.rangeRestrict.exists_rightInverse_of_surjective
    (LinearMap.range_rangeRestrict T)
  let S' := LinearMap.toContinuousLinearMap S
  refine ⟨ε / (‖S'‖ + 1), by positivity, fun x hx => ⟨S (T.rangeRestrict x), ?_, ?_⟩⟩
  · have h1 : ‖T.rangeRestrict x‖ ≤ ε / (‖S'‖ + 1) := by
      rw [Submodule.coe_norm]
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

/-- the finite sequence `V 0, …, V (q-1)` is `C`-monotone; by taking `w t = 0` for large `t` this is
the condition (2.3) -/
def MonoSys (C : ℝ) (q : ℕ) (V : ℕ → Submodule ℝ X) : Prop :=
  ∀ w : ℕ → X, (∀ t < q, w t ∈ V t) → ∀ m ≤ q,
    ‖∑ t ∈ Finset.range m, w t‖ ≤ C * ‖∑ t ∈ Finset.range q, w t‖

/-- admissible systems of length `q` over `(Γ,r)` (Section 5.3); `hat t u` is `û^t` -/
structure AdmSys (D : Set X) (Γ : Set (X →L[ℝ] ℝ)) (r : ℝ) (q : ℕ) (U : ℕ → Set X)
    (hat : ℕ → X → X) (C : ℝ := 3 / 2) : Prop where
  fin : ∀ t < q, (U t).Finite
  ne : ∀ t < q, (U t).Nonempty
  sub : ∀ t < q, U t ⊆ D
  close : ∀ t < q, ∀ u ∈ U t, ‖hat t u - u‖ ≤ r
  van : ∀ t < q, ∀ u ∈ U t, ∀ g ∈ Γ, g (hat t u) = 0
  mono : MonoSys C q (fun t => Submodule.span ℝ (hat t '' U t))

/-- `v_m = 1 + 2^{-m-1}`; the factors `1 + ε_t` of Step A are `v_{t-1}/v_t` -/
noncomputable def vv (m : ℕ) : ℝ := 1 + (1 / 2 : ℝ) ^ (m + 1)

lemma vv_gt (m : ℕ) : 1 < vv m := by
  unfold vv; linarith [pow_pos (by norm_num : (0 : ℝ) < 1 / 2) (m + 1)]
lemma vv_zero : vv 0 = 3 / 2 := by unfold vv; norm_num
lemma vv_succ (m : ℕ) : vv (m + 1) < vv m := by
  unfold vv
  have : (0 : ℝ) < (1 / 2) ^ (m + 1) := by positivity
  rw [pow_succ _ (m + 1)]; linarith
lemma vv_le (m : ℕ) : vv m ≤ 3 / 2 := by
  induction m with
  | zero => exact vv_zero.le
  | succ m ih => exact (vv_succ m).le.trans ih

/-- Step A -/
theorem stepA {D : Set X} (hD : WNull D) {Γ : Set (X →L[ℝ] ℝ)} (hΓ : Γ.Finite) {r : ℝ} (hr : 0 < r)
    (k : ℕ) {ε : ℝ} (hε : 0 < ε) (q : ℕ) :
    ∃ U hat, AdmSys D Γ r q U hat ∧ ∀ t < q, NullV k ε (U t) := by
  suffices h : ∃ U hat, AdmSys D Γ r q U hat (3 / 2 / vv q) ∧ ∀ t < q, NullV k ε (U t) by
    obtain ⟨U, hat, h1, h2⟩ := h
    refine ⟨U, hat, ⟨h1.fin, h1.ne, h1.sub, h1.close, h1.van, fun w hw m hm => ?_⟩, h2⟩
    refine (h1.mono w hw m hm).trans ?_
    have := vv_gt q
    have h3 : 3 / 2 / vv q ≤ 3 / 2 := by
      rw [div_le_iff₀ (by linarith)]
      linarith
    exact mul_le_mul_of_nonneg_right h3 (norm_nonneg _)
  induction q with
  | zero =>
    refine ⟨fun _ => ∅, fun _ _ => 0, ⟨by simp, by simp, by simp, by simp, by simp, ?_⟩, by simp⟩
    intro w _ m hm
    have : m = 0 := by omega
    subst this
    simp
  | succ q ih =>
    obtain ⟨U, hat, hA, hN⟩ := ih
    have v0 : 0 < vv q := by linarith [vv_gt q]
    have v1 : 0 < vv (q + 1) := by linarith [vv_gt (q + 1)]
    have hθ : 1 < vv q / vv (q + 1) := by rw [one_lt_div v1]; exact vv_succ q
    -- the span of everything so far
    have hSfin : (⋃ t ∈ Iio q, hat t '' U t).Finite :=
      (finite_Iio q).biUnion fun t ht => (hA.fin t ht).image _
    have := FiniteDimensional.span_of_finite ℝ hSfin
    obtain ⟨Γ₁, hΓ₁, hΓb, hn⟩ := exists_norming (Submodule.span ℝ (⋃ t ∈ Iio q, hat t '' U t)) hθ
    obtain ⟨τ, hτ, hc⟩ := lemma3 (hΓ.union hΓ₁) hr
    obtain ⟨V, hVf, hVD, hVN, hVτ⟩ := lemma13a hD (hΓ.union hΓ₁) k hε hτ
    choose! y hy1 hy2 using fun u (hu : u ∈ V) => hc u (hVτ u hu)
    have hVne : V.Nonempty := by
      obtain ⟨u, hu, _⟩ := hVN (fun _ => 0) (by simp)
      exact ⟨u, hu⟩
    refine ⟨fun t => if t = q then V else U t, fun t => if t = q then fun u => u - y u else hat t,
      ⟨?_, ?_, ?_, ?_, ?_, ?_⟩, ?_⟩
    · intro t ht
      by_cases h : t = q
      · simpa [h] using hVf
      · simpa [h] using hA.fin t (by omega)
    · intro t ht
      by_cases h : t = q
      · simpa [h] using hVne
      · simpa [h] using hA.ne t (by omega)
    · intro t ht
      by_cases h : t = q
      · simpa [h] using hVD
      · simpa [h] using hA.sub t (by omega)
    · intro t ht u hu
      by_cases h : t = q
      · simp only [h, ite_true] at hu ⊢
        have : u - y u - u = -y u := by abel
        rw [this, norm_neg]
        exact hy1 u hu
      · simp only [h, ite_false] at hu ⊢
        exact hA.close t (by omega) u hu
    · intro t ht u hu g hg
      by_cases h : t = q
      · simp only [h, ite_true] at hu ⊢
        rw [map_sub, hy2 u hu g (Or.inl hg), sub_self]
      · simp only [h, ite_false] at hu ⊢
        exact hA.van t (by omega) u hu g hg
    · intro w hw m hm
      have hw' : ∀ t < q, w t ∈ Submodule.span ℝ (hat t '' U t) := by
        intro t ht
        have := hw t (by omega)
        simpa [show t ≠ q by omega] using this
      have hwq : w q ∈ Submodule.span ℝ ((fun u => u - y u) '' V) := by
        have := hw q (by omega)
        simpa using this
      have hvan : ∀ g ∈ Γ₁, g (w q) = 0 := by
        intro g hg
        have : Submodule.span ℝ ((fun u => u - y u) '' V) ≤ LinearMap.ker g.toLinearMap := by
          rw [Submodule.span_le]
          rintro _ ⟨u, hu, rfl⟩
          simp [hy2 u hu g (Or.inr hg)]
        exact this hwq
      have hsum : ∑ t ∈ Finset.range q, w t ∈ Submodule.span ℝ (⋃ t ∈ Iio q, hat t '' U t) := by
        refine Submodule.sum_mem _ fun t ht => ?_
        have ht' : t < q := Finset.mem_range.mp ht
        exact Submodule.span_mono (subset_biUnion_of_mem (u := fun t => hat t '' U t)
          (show t ∈ Iio q from ht')) (hw' t ht')
      have h1 : ‖∑ t ∈ Finset.range q, w t‖ ≤
          vv q / vv (q + 1) * ‖∑ t ∈ Finset.range (q + 1), w t‖ := by
        obtain ⟨g, hg, hgu⟩ := hn _ hsum
        have hg1 : ‖g‖ ≤ 1 := hΓb g hg
        have h2 : g (∑ t ∈ Finset.range q, w t) ≤ ‖∑ t ∈ Finset.range (q + 1), w t‖ := by
          calc g (∑ t ∈ Finset.range q, w t) = g (∑ t ∈ Finset.range (q + 1), w t) := by
                rw [Finset.sum_range_succ, map_add, hvan g hg, add_zero]
            _ ≤ |g (∑ t ∈ Finset.range (q + 1), w t)| := le_abs_self _
            _ ≤ ‖g‖ * ‖∑ t ∈ Finset.range (q + 1), w t‖ := by
                rw [← Real.norm_eq_abs]; exact g.le_opNorm _
            _ ≤ 1 * ‖∑ t ∈ Finset.range (q + 1), w t‖ := by gcongr
            _ = _ := one_mul _
        exact hgu.trans (by gcongr)
      have hx0 := norm_nonneg (∑ t ∈ Finset.range (q + 1), w t)
      rcases Nat.lt_or_ge m (q + 1) with h | h
      · calc ‖∑ t ∈ Finset.range m, w t‖ ≤ 3 / 2 / vv q * ‖∑ t ∈ Finset.range q, w t‖ :=
              hA.mono w hw' m (by omega)
          _ ≤ 3 / 2 / vv q * (vv q / vv (q + 1) * ‖∑ t ∈ Finset.range (q + 1), w t‖) := by gcongr
          _ = 3 / 2 / vv (q + 1) * ‖∑ t ∈ Finset.range (q + 1), w t‖ := by field_simp
      · have : m = q + 1 := by omega
        subst this
        have h3 : 1 ≤ 3 / 2 / vv (q + 1) := by
          rw [le_div_iff₀ v1]; linarith [vv_le (q + 1)]
        nlinarith
    · intro t ht
      by_cases h : t = q
      · simpa [h] using hVN
      · simpa [h] using hN t (by omega)

end P003

#print axioms P003.stepA
