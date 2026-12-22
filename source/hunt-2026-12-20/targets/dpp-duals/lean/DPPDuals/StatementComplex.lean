import DPPDuals.Statement

/-!
# Statement file for complex scalars

The same definitions as in `Statement.lean` for complex normed spaces: `XC L` is the space of all complex
functions `f` on `{0,1}^L` with the norm `‖f‖ = V_∅(|f|)`. The two propositions `Theorem1C` and
`NegativeAnswerC` are proved in `Complex.lean`.
-/

open Filter Topology
open scoped ENNReal

namespace DPPDuals

/-- `x i → 0` weakly in the complex normed space `E`. -/
def WeaklyNullC {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] (x : ℕ → E) : Prop :=
  ∀ φ : E →L[ℂ] ℂ, Tendsto (fun i => φ (x i)) atTop (𝓝 0)

/-- The Dunford-Pettis property of the complex normed space `E`. -/
def DunfordPettisC (E : Type*) [NormedAddCommGroup E] [NormedSpace ℂ E] : Prop :=
  ∀ (x : ℕ → E) (φ : ℕ → (E →L[ℂ] ℂ)), WeaklyNullC x → WeaklyNullC φ →
    Tendsto (fun i => φ i (x i)) atTop (𝓝 0)

/-- The space of all complex functions on `{0,1}^L`, normed below by `‖f‖ = V_∅(|f|)`. -/
def XC (L : ℕ) : Type := (Fin L → Bool) → ℂ

instance (L : ℕ) : AddCommGroup (XC L) := inferInstanceAs (AddCommGroup ((Fin L → Bool) → ℂ))
instance (L : ℕ) : Module ℂ (XC L) := inferInstanceAs (Module ℂ ((Fin L → Bool) → ℂ))
instance (L : ℕ) : FiniteDimensional ℂ (XC L) :=
  inferInstanceAs (FiniteDimensional ℂ ((Fin L → Bool) → ℂ))

/-- The norm of `XC L` is `V_∅(|f|)`. -/
noncomputable instance (L : ℕ) : Norm (XC L) := ⟨fun f => V (fun t => ‖f t‖) L []⟩

section norm
variable {L : ℕ}

/-- `V_s(f)` is monotone in `|f|`. -/
lemma V_mono_abs {f g : (Fin L → Bool) → ℝ} (h : ∀ t, |f t| ≤ |g t|) (d : ℕ) (s : List Bool) :
    V f d s ≤ V g d s := by
  induction d generalizing s with
  | zero => exact h _
  | succ d ih =>
    rw [V_succ, V_succ]
    exact F_mono (η_nonneg _) ((η_le _).trans (by norm_num)) (ih _) (ih _)

lemma XC.core (L : ℕ) : NormedSpace.Core ℂ (XC L) where
  norm_nonneg f := V_nonneg _ L []
  norm_smul c f := by
    have h1 := V_smul ‖c‖ (fun t => ‖f t‖) L []
    rw [abs_norm] at h1
    refine Eq.trans ?_ h1
    change V (fun t => ‖c * f t‖) L [] = _
    congr 1
    funext t
    exact norm_mul c (f t)
  norm_triangle f g := by
    refine le_trans (V_mono_abs (fun t => ?_) L []) (V_add_le (fun t => ‖f t‖) (fun t => ‖g t‖) L [])
    change |‖f t + g t‖| ≤ |‖f t‖ + ‖g t‖|
    rw [abs_norm, abs_of_nonneg (by positivity)]
    exact norm_add_le _ _
  norm_eq_zero_iff f := by
    constructor
    · intro h
      funext t
      have := V_eq_zero (fun t => ‖f t‖) L [] (List.ofFn t) h (by simp)
      rw [List.nil_append, leaf_ofFn] at this
      exact norm_eq_zero.1 this
    · rintro rfl
      have h1 := V_smul 0 (0 : (Fin L → Bool) → ℝ) L []
      rw [zero_smul, abs_zero, zero_mul] at h1
      refine Eq.trans ?_ h1
      change V (fun t => ‖(0 : ℂ)‖) L [] = _
      congr 1
      funext t
      exact norm_zero

end norm

noncomputable instance (L : ℕ) : NormedAddCommGroup (XC L) := NormedAddCommGroup.ofCore (XC.core L)
noncomputable instance (L : ℕ) : NormedSpace ℂ (XC L) := NormedSpace.ofCore (XC.core L)

/-- The norm of the normed space `XC L` is the number `V_∅(|f|)`. -/
example (L : ℕ) (f : XC L) : ‖f‖ = V (fun t => ‖f t‖) L [] := rfl

/-- **Theorem 1 for complex scalars.** -/
def Theorem1C : Prop :=
  DunfordPettisC (lp (fun n : ℕ => XC (n + 1)) ∞) ∧
    ¬ DunfordPettisC (lp (fun n : ℕ => (XC (n + 1) →L[ℂ] ℂ)) ∞)

/-- The negative answer to Bourgain's question for complex scalars. -/
def NegativeAnswerC : Prop :=
  ¬ ∀ (E : ℕ → Type) [∀ n, NormedAddCommGroup (E n)] [∀ n, NormedSpace ℂ (E n)]
      [∀ n, FiniteDimensional ℂ (E n)],
      DunfordPettisC (lp E ∞) → DunfordPettisC (lp (fun n => (E n →L[ℂ] ℂ)) ∞)

theorem negativeAnswerC_of_theorem1C (h : Theorem1C) : NegativeAnswerC :=
  fun H => h.2 (H (fun n : ℕ => XC (n + 1)) h.1)

end DPPDuals
