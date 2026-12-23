import Mathlib
import Sec5b

/-!
Section 5 of the paper (frozen text 9d15ef1e), third part: Step C and Case 1 of Proposition 14.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- every countable bounded set whose weak closure contains `0` contains a sequence that converges
weakly to `0`.  For spaces without subspaces isomorphic to `ℓ₁` this is a consequence of the theorem
of Rosenthal and of Bourgain, Fremlin and Talagrand. -/
def SeqProp (X : Type*) [NormedAddCommGroup X] [NormedSpace ℝ X] : Prop :=
  ∀ D : Set X, D.Countable → (∀ u ∈ D, ‖u‖ ≤ 1) → WNull D →
    ∃ u : ℕ → X, (∀ n, u n ∈ D) ∧ ∀ f : X →L[ℝ] ℝ, Tendsto (fun n => f (u n)) atTop (𝓝 0)

/-- the compactness argument of Lemma 13(a) and of the end of Step C -/
lemma null_compact {D : Set X} (k : ℕ) {ε : ℝ}
    (h : ∀ f : Fin k → (X →L[ℝ] ℝ), (∀ j, ‖f j‖ ≤ 1) → ∃ u ∈ D, ∀ j, |f j u| < ε) :
    ∃ U : Set X, U.Finite ∧ U ⊆ D ∧ NullV k ε U := by
  have hcomp : IsCompact (Set.pi univ fun _ : Fin k =>
      (WeakDual.toStrongDual ⁻¹' Metric.closedBall (0 : X →L[ℝ] ℝ) 1 : Set (WeakDual ℝ X))) :=
    isCompact_univ_pi fun _ => WeakDual.isCompact_closedBall 0 1
  have hsel : ∀ f : Fin k → WeakDual ℝ X, ∃ u : X,
      (∀ j, ‖WeakDual.toStrongDual (f j)‖ ≤ 1) → u ∈ D ∧ ∀ j, |f j u| < ε := by
    intro f
    by_cases hf : ∀ j, ‖WeakDual.toStrongDual (f j)‖ ≤ 1
    · obtain ⟨u, hu, h'⟩ := h (fun j => WeakDual.toStrongDual (f j)) hf
      exact ⟨u, fun _ => ⟨hu, h'⟩⟩
    · exact ⟨0, fun h => absurd h hf⟩
  choose u hu using hsel
  have hmem : ∀ f ∈ Set.pi univ fun _ : Fin k =>
      (WeakDual.toStrongDual ⁻¹' Metric.closedBall (0 : X →L[ℝ] ℝ) 1 : Set (WeakDual ℝ X)),
      ∀ j, ‖WeakDual.toStrongDual (f j)‖ ≤ 1 := by
    intro f hf j
    have := hf j (mem_univ j)
    simpa using this
  obtain ⟨t, ht1, ht⟩ := hcomp.elim_nhds_subcover (fun f => {f' | ∀ j, |f' j (u f)| < ε}) (by
    intro f hf
    refine IsOpen.mem_nhds ?_ (hu f (hmem f hf)).2
    have : {f' : Fin k → WeakDual ℝ X | ∀ j, |f' j (u f)| < ε} =
        ⋂ j, {f' : Fin k → WeakDual ℝ X | |f' j (u f)| < ε} := by ext; simp
    rw [this]
    refine isOpen_iInter_of_finite fun j => ?_
    exact isOpen_lt ((WeakDual.eval_continuous (u f)).comp (continuous_apply j)).abs
      continuous_const)
  refine ⟨u '' (t : Set _), t.finite_toSet.image u, ?_, ?_⟩
  · rintro _ ⟨f, hf, rfl⟩
    exact (hu f (hmem f (ht1 f hf))).1
  · intro f hf
    have hmem : (fun j => StrongDual.toWeakDual (f j)) ∈ Set.pi univ fun _ : Fin k =>
        (WeakDual.toStrongDual ⁻¹' Metric.closedBall (0 : X →L[ℝ] ℝ) 1 : Set (WeakDual ℝ X)) := by
      intro j _
      simpa using hf j
    obtain ⟨f₀, hf₀, h⟩ := mem_iUnion₂.mp (ht hmem)
    exact ⟨u f₀, ⟨f₀, hf₀, rfl⟩, fun j => (h j).le⟩

lemma NullV.mono_set {k : ℕ} {ε : ℝ} {U V : Set X} (h : NullV k ε U) (hUV : U ⊆ V) :
    NullV k ε V := by
  intro f hf
  obtain ⟨u, hu, h'⟩ := h f hf
  exact ⟨u, hUV hu, h'⟩

lemma BasicList.mono {C C' : ℝ} {L : List X} (h : BasicList C L) (hC : C ≤ C') :
    BasicList C' L :=
  ⟨h.1, fun a m => (h.2 a m).trans (mul_le_mul_of_nonneg_right hC (norm_nonneg _))⟩

/-- adding one vector to a basic sequence -/
lemma basic_step {C θ : ℝ} (hC : 1 ≤ C) (hθ : 1 < θ) {L : List X} (hL : BasicList C L) :
    ∃ Γ : Set (X →L[ℝ] ℝ), Γ.Finite ∧
      ∀ v : X, v ≠ 0 → (∀ g ∈ Γ, g v = 0) → BasicList (C * θ) (L ++ [v]) := by
  obtain ⟨Γ, hΓ, hΓ1, hn⟩ := exists_norming (lspan L) hθ
  refine ⟨Γ, hΓ, fun v hv0 hv => ⟨?_, fun a m => ?_⟩⟩
  · intro w hw
    rcases List.mem_append.mp hw with h | h
    · exact hL.1 w h
    · rw [List.mem_singleton.mp h]; exact hv0
  · have hlen : (L ++ [v]).length = L.length + 1 := by simp
    have hfull : psum (L ++ [v]) a (L.length + 1) = psum L a L.length + a L.length • v := by
      rw [psum_append_right]
      congr 1
      simp [psum]
    have h1 : ‖psum L a L.length‖ ≤ θ * ‖psum (L ++ [v]) a (L.length + 1)‖ := by
      obtain ⟨g, hg, hgu⟩ := hn _ (psum_mem L a L.length)
      have h2 : g (psum L a L.length) ≤ ‖psum (L ++ [v]) a (L.length + 1)‖ := by
        calc g (psum L a L.length) = g (psum (L ++ [v]) a (L.length + 1)) := by
              rw [hfull, map_add, map_smul, hv g hg, smul_zero, add_zero]
          _ ≤ |g (psum (L ++ [v]) a (L.length + 1))| := le_abs_self _
          _ ≤ ‖g‖ * ‖psum (L ++ [v]) a (L.length + 1)‖ := by
              rw [← Real.norm_eq_abs]; exact g.le_opNorm _
          _ ≤ 1 * ‖psum (L ++ [v]) a (L.length + 1)‖ := by gcongr; exact hΓ1 g hg
          _ = _ := one_mul _
      exact hgu.trans (by gcongr)
    rw [hlen]
    have hx0 := norm_nonneg (psum (L ++ [v]) a (L.length + 1))
    rcases Nat.lt_or_ge L.length m with hm | hm
    · have : psum (L ++ [v]) a m = psum (L ++ [v]) a (L.length + 1) := by
        unfold psum
        symm
        refine Finset.sum_subset (Finset.range_subset_range.mpr hm) fun i _ hi => ?_
        have hi : ¬ i < L.length + 1 := fun h => hi (Finset.mem_range.mpr h)
        rw [List.getD_eq_default _ _ (by rw [hlen]; omega), smul_zero]
      rw [this]
      have h5 : 1 ≤ C * θ := by nlinarith
      nlinarith
    · rw [psum_append_left _ _ _ hm]
      calc ‖psum L a m‖ ≤ C * ‖psum L a L.length‖ := hL.2 a m
        _ ≤ C * (θ * ‖psum (L ++ [v]) a (L.length + 1)‖) := by gcongr
        _ = _ := by ring

/-- Step C, from the sequential property -/
theorem stepC (hS : SeqProp X) {D : Set X} (hD : WNull D) {κ θ : ℝ} (hθ : 0 < θ)
    (hDκ : ∀ u ∈ D, κ ≤ ‖u‖) (hD1 : ∀ u ∈ D, ‖u‖ ≤ 1) : PropII D κ θ := by
  -- the countable set `D'`
  have h1 : ∀ n : ℕ, ∃ U : Set X, U.Finite ∧ U ⊆ D ∧ NullV n (1 / ((n : ℝ) + 1)) U := by
    intro n
    obtain ⟨U, h1, h2, h3, _⟩ := lemma13a hD finite_empty n
      (show (0 : ℝ) < 1 / ((n : ℝ) + 1) by positivity) one_pos
    exact ⟨U, h1, h2, h3⟩
  choose U' hU1 hU2 hU3 using h1
  have hD'c : (⋃ n, U' n).Countable := countable_iUnion fun n => (hU1 n).countable
  have hD'D : (⋃ n, U' n) ⊆ D := iUnion_subset hU2
  have hD'w : WNull (⋃ n, U' n) := by
    intro Γ hΓ r hr
    have := hΓ.fintype
    set C : ℝ := 1 + ∑ g : Γ, ‖(g : X →L[ℝ] ℝ)‖ with hC
    have hCpos : 0 < C := by positivity
    have hgC : ∀ g : Γ, ‖(g : X →L[ℝ] ℝ)‖ ≤ C := fun g => by
      have := Finset.single_le_sum (f := fun g : Γ => ‖(g : X →L[ℝ] ℝ)‖)
        (fun i _ => norm_nonneg _) (Finset.mem_univ g)
      linarith
    obtain ⟨n₀, hn₀⟩ := exists_nat_gt (C / r)
    set n := max n₀ (Fintype.card Γ) with hn
    obtain ⟨u, hu, h⟩ := ((hU3 n).mono_k (le_max_right _ _)).fintype
      (fun g : Γ => C⁻¹ • (g : X →L[ℝ] ℝ)) (by
        intro g
        rw [norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos hCpos, inv_mul_le_iff₀ hCpos, mul_one]
        exact hgC g)
    refine ⟨u, mem_iUnion.mpr ⟨n, hu⟩, fun g hg => ?_⟩
    have h2 := h ⟨g, hg⟩
    have h2 : |C⁻¹ * g u| ≤ 1 / ((n : ℝ) + 1) := h2
    rw [abs_mul, abs_inv, abs_of_pos hCpos, inv_mul_le_iff₀ hCpos] at h2
    refine h2.trans ?_
    have h3 : C / r < (n : ℝ) + 1 := by
      have : (n₀ : ℝ) ≤ n := by exact_mod_cast le_max_left _ _
      linarith
    rw [div_lt_iff₀ hr] at h3
    rw [mul_one_div, div_le_iff₀ (by positivity)]
    linarith
  obtain ⟨u, huD', hu⟩ := hS _ hD'c (fun u hu => hD1 u (hD'D hu)) hD'w
  have huD : ∀ n, u n ∈ D := fun n => hD'D (huD' n)
  intro Γ k r hΓ hr hrκ
  -- one step of the choice of the subsequence
  have hstep : ∀ (L : List X) (n₀ : ℕ), ∃ (n : ℕ) (v' : X), BasicList (3 / 2 / vv L.length) L →
      n₀ < n ∧ ‖v' - u n‖ ≤ r ∧ (∀ g ∈ Γ, g v' = 0) ∧
      BasicList (3 / 2 / vv (L.length + 1)) (L ++ [v']) := by
    intro L n₀
    by_cases hL : BasicList (3 / 2 / vv L.length) L
    swap
    · exact ⟨0, 0, fun h => absurd h hL⟩
    have v0 : 0 < vv L.length := by linarith [vv_gt L.length]
    have v1 : 0 < vv (L.length + 1) := by linarith [vv_gt (L.length + 1)]
    obtain ⟨Γ₁, hΓ₁, h1⟩ := basic_step (C := 3 / 2 / vv L.length)
      (θ := vv L.length / vv (L.length + 1))
      (by rw [le_div_iff₀ v0]; linarith [vv_le L.length])
      (by rw [one_lt_div v1]; exact vv_succ _) hL
    obtain ⟨τ, hτ, hc⟩ := lemma3 (hΓ.union hΓ₁) hr
    have h2 : ∀ᶠ n in atTop, ∀ g ∈ Γ ∪ Γ₁, |g (u n)| ≤ τ := by
      rw [eventually_all_finite (hΓ.union hΓ₁)]
      intro g _
      have := (hu g).abs
      rw [abs_zero] at this
      exact (this.eventually (gt_mem_nhds hτ)).mono fun n hn => hn.le
    obtain ⟨n, hn, hn₀⟩ := (h2.and (eventually_gt_atTop n₀)).exists
    obtain ⟨y, hy1, hy2⟩ := hc (u n) hn
    refine ⟨n, u n - y, fun _ => ⟨hn₀, ?_, fun g hg => ?_, ?_⟩⟩
    · have : u n - y - u n = -y := by abel
      rw [this, norm_neg]; exact hy1
    · rw [map_sub, hy2 g (Or.inl hg), sub_self]
    · have h3 := h1 (u n - y) (by
        intro h0
        have h4 : u n = y := sub_eq_zero.mp h0
        have h5 := hDκ _ (huD n)
        rw [h4] at h5
        have : 0 < κ := by linarith
        linarith) (fun g hg => by rw [map_sub, hy2 g (Or.inr hg), sub_self])
      have h4 : 3 / 2 / vv L.length * (vv L.length / vv (L.length + 1)) =
          3 / 2 / vv (L.length + 1) := by field_simp
      rwa [h4] at h3
  choose N V hNV using hstep
  let s : ℕ → List X × ℕ := fun t => Nat.rec ([], 0) (fun _ q => (q.1 ++ [V q.1 q.2], N q.1 q.2)) t
  have hs : ∀ t, s (t + 1) = ((s t).1 ++ [V (s t).1 (s t).2], N (s t).1 (s t).2) := fun t => rfl
  have hlen : ∀ t, (s t).1.length = t := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => rw [hs]; simp [ih]
  have hbas : ∀ t, BasicList (3 / 2 / vv (s t).1.length) (s t).1 := by
    intro t
    induction t with
    | zero => exact ⟨by simp [s], fun a m => by simp [psum, s]⟩
    | succ t ih =>
      have h := (hNV (s t).1 (s t).2 ih).2.2.2
      have h2 : (s (t + 1)).1.length = (s t).1.length + 1 := (hlen (t + 1)).trans (by rw [hlen t])
      rw [h2]
      exact h
  have hprop := fun t => hNV (s t).1 (s t).2 (hbas t)
  set v' : ℕ → X := fun t => V (s t).1 (s t).2 with hv'
  set n : ℕ → ℕ := fun t => N (s t).1 (s t).2 with hn
  have hrange : ∀ t, (List.range t).map v' = (s t).1 := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => rw [List.range_succ, List.map_append, ih]; rfl
  have hnmono : StrictMono n := strictMono_nat_of_lt_succ fun t => (hprop (t + 1)).1
  have hweak : ∀ f : X →L[ℝ] ℝ, Tendsto (fun t => f (u (n t))) atTop (𝓝 0) := fun f =>
    (hu f).comp hnmono.tendsto_atTop
  obtain ⟨W, hW1, hW2, hW3⟩ := null_compact (D := range fun t => u (n t)) k (ε := θ) (by
    intro f _
    have h1 : ∀ᶠ t in atTop, ∀ j : Fin k, |f j (u (n t))| < θ := by
      rw [eventually_all]
      intro j
      have := (hweak (f j)).abs
      rw [abs_zero] at this
      exact this.eventually (gt_mem_nhds hθ)
    obtain ⟨t, ht⟩ := h1.exists
    exact ⟨u (n t), ⟨t, rfl⟩, ht⟩)
  obtain ⟨T, hT⟩ : ∃ T : Finset ℕ, W ⊆ (fun t => u (n t)) '' (T : Set ℕ) := by
    choose! t ht using fun w (hw : w ∈ W) => hW2 hw
    refine ⟨hW1.toFinset.image t, fun w hw => ⟨t w, ?_, ht w hw⟩⟩
    simp only [Finset.coe_image, Finite.coe_toFinset]
    exact ⟨w, hw, rfl⟩
  obtain ⟨R, hR⟩ := T.exists_nat_subset_range
  refine ⟨R, fun t => u (n t), v', fun t _ => huD _, fun t _ => (hprop t).2.1,
    fun t _ => (hprop t).2.2.1, ?_, hW3.mono_set (hT.trans (image_mono fun t ht => ?_))⟩
  · rw [hrange]
    refine (hbas R).mono ?_
    have := vv_gt (s R).1.length
    rw [div_le_iff₀ (by linarith)]
    linarith
  · exact Finset.mem_range.mp (hR ht)

/-- the sets `D_x` of Section 2.4 -/
def DD (K : Set X) (κ : ℝ) (x : X) : Set X := {u | x + u ∈ K ∧ κ ≤ ‖u‖}

/-- Case 1 of the proof of Proposition 14 -/
theorem case1 {K : Set X} {κ : ℝ} (hκ : 0 < κ) {x : X}
    (hII : ∀ θ, 0 < θ → θ ≤ κ / 2 → PropII (DD K κ x) κ θ)
    (Γ : Set (X →L[ℝ] ℝ)) (k : ℕ) (ε : ℝ) (hΓ : Γ.Finite) (hε : 0 < ε) :
    ∃ s, GoodStep K (HasBasis 14) Γ k ε x s ∧ ∀ p ∈ s, κ ≤ ‖p.1 - x‖ := by
  have hm : 0 < min ε κ := lt_min hε hκ
  have hm1 := min_le_left ε κ
  have hm2 := min_le_right ε κ
  obtain ⟨R, v, v', h1, h2, h3, h4, h5⟩ := hII (min ε κ / 2) (by linarith) (by linarith) Γ k
    (min ε κ / 4) hΓ (by linarith) (by linarith)
  refine ⟨(fun t => (x + v t, v' t)) '' Iio R, ⟨(finite_Iio R).image _, ?_, ?_, ?_, ?_⟩, ?_⟩
  · rintro _ ⟨t, ht, rfl⟩
    exact (h1 t ht).1
  · rintro _ ⟨t, ht, rfl⟩
    have : x + v' t - (x + v t) = v' t - v t := by abel
    simp only [this]
    linarith [h2 t ht]
  · intro f hf
    obtain ⟨_, ⟨t, ht, rfl⟩, h⟩ := h5 f hf
    refine ⟨_, ⟨t, ht, rfl⟩, fun j => ?_⟩
    simp only
    have h6 : |f j (v' t - v t)| ≤ min ε κ / 4 := by
      calc |f j (v' t - v t)| ≤ ‖f j‖ * ‖v' t - v t‖ := by
            rw [← Real.norm_eq_abs]; exact (f j).le_opNorm _
        _ ≤ 1 * (min ε κ / 4) := by gcongr; exacts [hf j, h2 t ht]
        _ = _ := one_mul _
    have h7 : f j (v' t) = f j (v t) + f j (v' t - v t) := by rw [map_sub]; ring
    rw [h7]
    linarith [abs_add_le (f j (v t)) (f j (v' t - v t)), h j]
  · refine ⟨lspan ((List.range R).map v'), ⟨_, h4.mono (by norm_num), rfl⟩, ?_, ?_⟩
    · intro g hg h hh
      have : lspan ((List.range R).map v') ≤ LinearMap.ker g.toLinearMap := by
        unfold lspan
        rw [Submodule.span_le]
        intro w hw
        obtain ⟨t, ht, rfl⟩ := List.mem_map.mp hw
        exact h3 t (List.mem_range.mp ht) g hg
      exact this hh
    · rintro _ ⟨t, ht, rfl⟩
      exact Submodule.subset_span (List.mem_map.mpr ⟨t, List.mem_range.mpr ht, rfl⟩)
  · rintro _ ⟨t, ht, rfl⟩
    have : x + v t - x = v t := by abel
    simp only [this]
    exact (h1 t ht).2

end P003

#print axioms P003.stepC
#print axioms P003.case1
