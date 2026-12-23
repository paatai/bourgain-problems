import DPPDuals.StatementComplex

/-!
# Unit tests for the definitions in `Statement.lean` and `StatementComplex.lean`

Nothing in this file is used in the proofs. It is meant for a reader who compares the definitions with
the paper.
-/

open Filter Topology
open scoped ENNReal

namespace DPPDuals

/-! ### The norms -/

/-- The elements of the `ℓ_∞`-sum are the families `x_n ∈ X_{n+1}` with bounded norms. -/
example (x : ∀ n : ℕ, X (n + 1)) : Memℓp x ∞ ↔ BddAbove (Set.range fun n => ‖x n‖) :=
  memℓp_infty_iff

/-- The norm of the `ℓ_∞`-sum is the supremum of the norms of the coordinates. -/
example (z : lp (fun n : ℕ => X (n + 1)) ∞) : ‖z‖ = ⨆ n, ‖z n‖ := lp.norm_eq_ciSup z

/-- The same for the duals. -/
example (z : lp (fun n : ℕ => (X (n + 1) →L[ℝ] ℝ)) ∞) : ‖z‖ = ⨆ n, ‖z n‖ := lp.norm_eq_ciSup z

/-- The norm of `X_L^*` is the dual norm: `‖φ‖ ≤ C` if and only if `|φ(f)| ≤ C ‖f‖` for all `f`. -/
example (L : ℕ) (φ : X L →L[ℝ] ℝ) (C : ℝ) (hC : 0 ≤ C) : ‖φ‖ ≤ C ↔ ∀ f : X L, |φ f| ≤ C * V f L [] :=
  ContinuousLinearMap.opNorm_le_iff hC

/-- Every linear functional on `X_L` is continuous, so `X_L^*` is the whole algebraic dual. -/
example (L : ℕ) (φ : X L →ₗ[ℝ] ℝ) : ∃ ψ : X L →L[ℝ] ℝ, ∀ f, ψ f = φ f :=
  ⟨LinearMap.toContinuousLinearMap φ, fun _ => rfl⟩

/-- Both `ℓ_∞`-sums are complete, so they are Banach spaces. -/
example : CompleteSpace (lp (fun n : ℕ => X (n + 1)) ∞) :=
  have : ∀ n : ℕ, CompleteSpace (X (n + 1)) := fun _ => FiniteDimensional.completeSpace ℝ _
  inferInstance

example : CompleteSpace (lp (fun n : ℕ => (X (n + 1) →L[ℝ] ℝ)) ∞) := inferInstance

/-- `dim X_L = 2^L`. -/
example (L : ℕ) : Module.finrank ℝ (X L) = 2 ^ L := by
  have : Module.finrank ℝ ((Fin L → Bool) → ℝ) = 2 ^ L := by
    rw [Module.finrank_fintype_fun_eq_card]; simp
  exact this

lemma leaf_one (a : Bool) : leaf 1 [a] = ![a] := by
  funext i; fin_cases i; rfl

lemma leaf_two (a b : Bool) : leaf 2 [a, b] = ![a, b] := by
  funext i; fin_cases i <;> rfl

/-- `X_1`: `‖f‖ = (|f(0)| + |f(1)|)/2 + (1/4) | |f(0)| - |f(1)| | / 2`. -/
example (f : X 1) : ‖f‖ = (|f ![false]| + |f ![true]|) / 2
    + 1 / 4 * |(|f ![false]| - |f ![true]|)| / 2 := by
  have key : ∀ g : (Fin 1 → Bool) → ℝ, V g 1 [] = (|g ![false]| + |g ![true]|) / 2
      + 1 / 4 * |(|g ![false]| - |g ![true]|)| / 2 := by
    intro g
    have h1 : η 1 = 1 / 4 := by unfold η; norm_num
    rw [V_succ_eq, V_zero_eq, V_zero_eq, List.nil_append, List.nil_append, leaf_one, leaf_one,
      List.length_nil, zero_add, h1]
  exact key f

/-- `X_2`: first the pairs of leaves with the same first digit (`η_2 = 1/8`), then the root
(`η_1 = 1/4`). -/
example (f : X 2) (v₀ v₁ : ℝ)
    (h₀ : v₀ = (|f ![false, false]| + |f ![false, true]|) / 2
      + 1 / 8 * |(|f ![false, false]| - |f ![false, true]|)| / 2)
    (h₁ : v₁ = (|f ![true, false]| + |f ![true, true]|) / 2
      + 1 / 8 * |(|f ![true, false]| - |f ![true, true]|)| / 2) :
    ‖f‖ = (v₀ + v₁) / 2 + 1 / 4 * |v₀ - v₁| / 2 := by
  have h2 : η 2 = 1 / 8 := by unfold η; norm_num
  have h1 : η 1 = 1 / 4 := by unfold η; norm_num
  have key : ∀ (g : (Fin 2 → Bool) → ℝ) (a : Bool), V g 1 [a]
      = (|g ![a, false]| + |g ![a, true]|) / 2 + 1 / 8 * |(|g ![a, false]| - |g ![a, true]|)| / 2 := by
    intro g a
    rw [V_succ_eq, V_zero_eq, V_zero_eq]
    simp only [List.cons_append, List.nil_append, leaf_two, List.length_cons, List.length_nil,
      zero_add, Nat.reduceAdd, h2]
  have key' : ∀ g : (Fin 2 → Bool) → ℝ, V g 2 []
      = (V g 1 [false] + V g 1 [true]) / 2 + 1 / 4 * |V g 1 [false] - V g 1 [true]| / 2 := by
    intro g
    rw [V_succ_eq, List.nil_append, List.nil_append, List.length_nil, zero_add, h1]
  rw [h₀, h₁]
  have e := key' f
  rw [key f false, key f true] at e
  exact e

/-! ### The norm of the sheet

The sheet `problems/p014-l-x-n-dpp-l-x-n-dpp/problem.tex` defines numbers `V_s(f)` for all `0`-`1`
sequences `s` of length at most `L` by `V_t(f) = |f(t)|` for `|t| = L` and
`V_s(f) = (V_{s0}(f) + V_{s1}(f)) / 2 + |V_{s0}(f) - V_{s1}(f)| / (8 (|s| + 1))` for `|s| < L`,
and it puts `‖f‖ = V_∅(f)`. The following lemmas say that such numbers exist and that `‖f‖ = V_∅(f)`
holds in `X L` for every solution of these equations. -/

/-- `W` solves the equations of the sheet. -/
structure SheetEquations {L : ℕ} (f : (Fin L → Bool) → ℝ) (W : List Bool → ℝ) : Prop where
  leaf : ∀ t : Fin L → Bool, W (List.ofFn t) = |f t|
  node : ∀ s : List Bool, s.length < L →
    W s = (W (s ++ [false]) + W (s ++ [true])) / 2
      + |W (s ++ [false]) - W (s ++ [true])| / (8 * ((s.length : ℝ) + 1))

/-- One step of the recursion `V` in the form of the sheet. -/
lemma V_succ_sheet {L : ℕ} (f : (Fin L → Bool) → ℝ) (d : ℕ) (s : List Bool) :
    V f (d + 1) s = (V f d (s ++ [false]) + V f d (s ++ [true])) / 2
      + |V f d (s ++ [false]) - V f d (s ++ [true])| / (8 * ((s.length : ℝ) + 1)) := by
  rw [V_succ_eq]
  unfold η
  push_cast
  field_simp
  ring

lemma sheetEquations_V {L : ℕ} (f : (Fin L → Bool) → ℝ) :
    SheetEquations f fun s => V f (L - s.length) s where
  leaf t := by
    rw [List.length_ofFn, Nat.sub_self, V_zero_eq, leaf_ofFn]
  node s hs := by
    have h1 : L - s.length = (L - (s.length + 1)) + 1 := by omega
    have h2 : ∀ b : Bool, L - (s ++ [b]).length = L - (s.length + 1) := fun b => by simp
    change V f (L - s.length) s = (V f (L - (s ++ [false]).length) (s ++ [false])
      + V f (L - (s ++ [true]).length) (s ++ [true])) / 2
      + |V f (L - (s ++ [false]).length) (s ++ [false])
        - V f (L - (s ++ [true]).length) (s ++ [true])| / (8 * ((s.length : ℝ) + 1))
    rw [h1, h2, h2, V_succ_sheet]

lemma SheetEquations.eq_V {L : ℕ} {f : (Fin L → Bool) → ℝ} {W : List Bool → ℝ}
    (h : SheetEquations f W) : ∀ (d : ℕ) (s : List Bool), s.length + d = L → W s = V f d s := by
  intro d
  induction d with
  | zero =>
    intro s hs
    have h1 : List.ofFn (DPPDuals.leaf L s) = s := by
      apply List.ext_getElem
      · rw [List.length_ofFn]; omega
      · intro i h1 h2
        rw [List.getElem_ofFn]
        exact List.getD_eq_getElem _ _ h2
    have h2 := h.leaf (DPPDuals.leaf L s)
    rw [h1] at h2
    exact h2
  | succ d ih =>
    intro s hs
    rw [h.node s (by omega), ih (s ++ [false]) (by simp; omega), ih (s ++ [true]) (by simp; omega),
      V_succ_sheet]

/-- The norm of `X L` is the norm of the sheet. -/
theorem norm_eq_sheet {L : ℕ} (f : X L) (W : List Bool → ℝ) (h : SheetEquations f W) :
    ‖f‖ = W [] :=
  (h.eq_V L [] (by simp)).symm

/-- The norm of `XC L` is given by the same equations for the function `t ↦ |f(t)|`. -/
theorem norm_eq_sheet_complex {L : ℕ} (f : XC L) (W : List Bool → ℝ)
    (h : SheetEquations (fun t => ‖f t‖) W) : ‖f‖ = W [] :=
  (h.eq_V L [] (by simp)).symm

/-! ### Weakly null sequences and the Dunford-Pettis property -/

/-- `WeaklyNull` is convergence to `0` in Mathlib's weak topology. -/
example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (x : ℕ → E) :
    WeaklyNull x ↔ Tendsto (fun i => toWeakSpace ℝ E (x i)) atTop (𝓝 0) := by
  have h := WeakBilin.tendsto_iff_forall_eval_tendsto (l := atTop)
    (f := fun i => toWeakSpace ℝ E (x i)) (x := (0 : WeakSpace ℝ E))
    (topDualPairing ℝ E).flip (by
      intro a b hab
      by_contra hne
      obtain ⟨φ, hφ⟩ := SeparatingDual.exists_ne_zero (R := ℝ) (sub_ne_zero.2 hne)
      apply hφ
      have : φ a = φ b := congrArg (fun F => F φ) hab
      rw [map_sub, this, sub_self])
  refine Iff.trans (forall_congr' fun φ => ?_) h.symm
  have h0 : (topDualPairing ℝ E).flip (0 : E) φ = 0 := by simp
  change Tendsto (fun i => φ (x i)) atTop (𝓝 0) ↔
    Tendsto (fun i => φ (x i)) atTop (𝓝 ((topDualPairing ℝ E).flip (0 : E) φ))
  rw [h0]

/-- The line has the property. -/
example : DunfordPettis ℝ := by
  intro x φ hx hφ
  have h1 : Tendsto x atTop (𝓝 0) := hx (ContinuousLinearMap.id ℝ ℝ)
  have h2 : Tendsto (fun i => φ i 1) atTop (𝓝 0) := by
    have h := hφ (ContinuousLinearMap.apply ℝ ℝ (1 : ℝ))
    simpa only [ContinuousLinearMap.apply_apply] using h
  have h3 : ∀ (ψ : ℝ →L[ℝ] ℝ) (c : ℝ), c * ψ 1 = ψ c := fun ψ c => by
    rw [← smul_eq_mul, ← map_smul, smul_eq_mul, mul_one]
  have h4 := h1.mul h2
  rw [mul_zero] at h4
  exact h4.congr fun i => h3 (φ i) (x i)

/-- `ℓ_2` does not have the property: take the unit vectors as vectors and as functionals. -/
example : ¬ DunfordPettis (lp (fun _ : ℕ => ℝ) 2) := by
  intro h
  let e : ℕ → lp (fun _ : ℕ => ℝ) 2 := fun i => lp.single 2 i (1 : ℝ)
  have he : ∀ (a : lp (fun _ : ℕ => ℝ) 2) i, inner ℝ (e i) a = a i := fun a i => by
    rw [lp.inner_single_left]; simp
  have hnull : ∀ a : lp (fun _ : ℕ => ℝ) 2, Tendsto (fun i => a i) atTop (𝓝 0) := fun a => by
    have h1 : Tendsto (fun i => a i * a i) atTop (𝓝 0) :=
      (lp.summable_inner (𝕜 := ℝ) a a).tendsto_atTop_zero
    have h2 := h1.sqrt
    simp_rw [Real.sqrt_zero, Real.sqrt_mul_self_eq_abs] at h2
    exact (tendsto_zero_iff_abs_tendsto_zero _).2 h2
  have hx : WeaklyNull e := fun φ => by
    have h1 : ∀ i, φ (e i) = ((InnerProductSpace.toDual ℝ _).symm φ : lp (fun _ : ℕ => ℝ) 2) i :=
      fun i => by rw [← he, real_inner_comm, InnerProductSpace.toDual_symm_apply]
    simp_rw [h1]
    exact hnull _
  have hφ : WeaklyNull fun i => innerSL ℝ (e i) := fun Φ => by
    have h1 := hx (Φ.comp (innerSL ℝ (E := lp (fun _ : ℕ => ℝ) 2)))
    exact h1
  have h1 := h e _ hx hφ
  have h2 : ∀ i, innerSL ℝ (e i) (e i) = 1 := fun i => by
    rw [innerSL_apply_apply, he]; simp [e]
  simp_rw [h2] at h1
  exact one_ne_zero (tendsto_nhds_unique tendsto_const_nhds h1)

end DPPDuals
