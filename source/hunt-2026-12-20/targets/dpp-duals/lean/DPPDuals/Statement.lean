import Mathlib

/-!
# P014: statement file

J. Bourgain, *On the Dunford-Pettis property*, Proc. AMS 81 (1981), 265-272, Section 4, Remark 4:
"Suppose (X_n) a sequence of finite dimensional Banach spaces such that ⊕_∞ X_n is D-P.
Does ⊕_∞ X_n^* then have the D-P property?"

This file contains only definitions, the proof that the norm of `X L` is a norm, and the two
propositions `Theorem1` and `NegativeAnswer`. They are proved in `Main.lean`.
The numbering (0.1), (0.2), Theorem 1 is the one of `CONSTRUCTOR.md`, Section 0.
All spaces are real.
-/

open Filter Topology
open scoped ENNReal

namespace DPPDuals

/-! ## The Dunford-Pettis property -/

/-- `x i → 0` weakly in the normed space `E`. -/
def WeaklyNull {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (x : ℕ → E) : Prop :=
  ∀ φ : E →L[ℝ] ℝ, Tendsto (fun i => φ (x i)) atTop (𝓝 0)

/-- The Dunford-Pettis property: `φ i (x i) → 0` whenever `x i → 0` weakly in `E` and `φ i → 0`
weakly in the dual space `E^* = (E →L[ℝ] ℝ)` (with the operator norm). -/
def DunfordPettis (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] : Prop :=
  ∀ (x : ℕ → E) (φ : ℕ → (E →L[ℝ] ℝ)), WeaklyNull x → WeaklyNull φ →
    Tendsto (fun i => φ i (x i)) atTop (𝓝 0)

/-! ## The numbers `V_s(f)` and the spaces `X L` -/

/-- `η_l = 1/(4l)`. -/
noncomputable def η (l : ℕ) : ℝ := 1 / (4 * (l : ℝ))

/-- The point of `{0,1}^L` with the digits `s = [s_1, s_2, ..., s_L]` (`false` = 0, `true` = 1).
It is only used for lists `s` of length `L`. -/
def leaf (L : ℕ) (s : List Bool) : Fin L → Bool := fun i => s.getD i false

/-- The recursion (0.2). A node `s` of the dyadic tree is the list of its digits, its level `|s|` is
the length of the list, and its two children are `s ++ [false]` and `s ++ [true]`.
For a function `f` on `{0,1}^L` and a node `s` of level `L - d` the number `V f d s` is `V_s(f)`:
* `d = 0`: `V_s(f) = |f(s)|`;
* `d + 1`: `V_s(f) = (V_{s0}(f) + V_{s1}(f)) / 2 + η_{|s|+1} |V_{s0}(f) - V_{s1}(f)| / 2`. -/
noncomputable def V {L : ℕ} (f : (Fin L → Bool) → ℝ) : ℕ → List Bool → ℝ
  | 0, s => |f (leaf L s)|
  | d + 1, s =>
      (V f d (s ++ [false]) + V f d (s ++ [true])) / 2
        + η (s.length + 1) * |V f d (s ++ [false]) - V f d (s ++ [true])| / 2

/-- The space `X_L` of all real functions on `{0,1}^L`, normed below by `‖f‖ = V_∅(f)`. -/
def X (L : ℕ) : Type := (Fin L → Bool) → ℝ

instance (L : ℕ) : AddCommGroup (X L) := inferInstanceAs (AddCommGroup ((Fin L → Bool) → ℝ))
instance (L : ℕ) : Module ℝ (X L) := inferInstanceAs (Module ℝ ((Fin L → Bool) → ℝ))
instance (L : ℕ) : FiniteDimensional ℝ (X L) :=
  inferInstanceAs (FiniteDimensional ℝ ((Fin L → Bool) → ℝ))

/-- The norm of `X_L`: the value `V_∅(f)` at the root (the empty list), `L` levels above the
leaves. -/
noncomputable instance (L : ℕ) : Norm (X L) := ⟨fun f => V f L []⟩

/-! ### The norm is a norm -/

section norm
variable {L : ℕ}

lemma η_nonneg (l : ℕ) : 0 ≤ η l := by unfold η; positivity

lemma η_le (l : ℕ) : η l ≤ 1 / 4 := by
  unfold η
  rcases Nat.eq_zero_or_pos l with h | h
  · simp [h]
  · have : (1 : ℝ) ≤ l := by exact_mod_cast h
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    linarith

lemma V_zero_eq (f : (Fin L → Bool) → ℝ) (s : List Bool) : V f 0 s = |f (leaf L s)| := rfl

lemma V_succ_eq (f : (Fin L → Bool) → ℝ) (d : ℕ) (s : List Bool) :
    V f (d + 1) s = (V f d (s ++ [false]) + V f d (s ++ [true])) / 2
        + η (s.length + 1) * |V f d (s ++ [false]) - V f d (s ++ [true])| / 2 := rfl

lemma V_nonneg (f : (Fin L → Bool) → ℝ) (d : ℕ) (s : List Bool) : 0 ≤ V f d s := by
  induction d generalizing s with
  | zero => exact abs_nonneg _
  | succ d ih =>
    rw [V_succ_eq]
    have h1 := ih (s ++ [false])
    have h2 := ih (s ++ [true])
    have h3 := mul_nonneg (η_nonneg (s.length + 1))
      (abs_nonneg (V f d (s ++ [false]) - V f d (s ++ [true])))
    linarith

/-- One step of the recursion as a function of the two values. -/
noncomputable def F (e a b : ℝ) : ℝ := (a + b) / 2 + e * |a - b| / 2

lemma V_succ (f : (Fin L → Bool) → ℝ) (d : ℕ) (s : List Bool) :
    V f (d + 1) s = F (η (s.length + 1)) (V f d (s ++ [false])) (V f d (s ++ [true])) := rfl

lemma F_mono {e a b a' b' : ℝ} (he : 0 ≤ e) (he' : e ≤ 1) (ha : a ≤ a') (hb : b ≤ b') :
    F e a b ≤ F e a' b' := by
  have h1 : |a - b| ≤ |a' - b'| + (a' - a) + (b' - b) := by
    have h2 : a - b = (a' - b') + (-(a' - a) + (b' - b)) := by ring
    have h3 : |-(a' - a) + (b' - b)| ≤ (a' - a) + (b' - b) := by
      rw [abs_le]; constructor <;> linarith
    calc |a - b| = |(a' - b') + (-(a' - a) + (b' - b))| := by rw [← h2]
      _ ≤ |a' - b'| + |-(a' - a) + (b' - b)| := abs_add_le _ _
      _ ≤ _ := by linarith
  unfold F
  nlinarith [mul_le_mul_of_nonneg_left h1 he,
    mul_le_mul_of_nonneg_right he' (by linarith : (0 : ℝ) ≤ (a' - a) + (b' - b))]

lemma F_add_le {e a b a' b' : ℝ} (he : 0 ≤ e) : F e (a + a') (b + b') ≤ F e a b + F e a' b' := by
  have h : |(a + a') - (b + b')| ≤ |a - b| + |a' - b'| := by
    have : (a + a') - (b + b') = (a - b) + (a' - b') := by ring
    rw [this]; exact abs_add_le _ _
  unfold F
  nlinarith [mul_le_mul_of_nonneg_left h he]

lemma F_smul {e a b c : ℝ} (hc : 0 ≤ c) : F e (c * a) (c * b) = c * F e a b := by
  unfold F
  rw [← mul_sub, abs_mul, abs_of_nonneg hc]; ring

lemma V_add_le (f g : (Fin L → Bool) → ℝ) (d : ℕ) (s : List Bool) :
    V (f + g) d s ≤ V f d s + V g d s := by
  induction d generalizing s with
  | zero => exact abs_add_le _ _
  | succ d ih =>
    rw [V_succ, V_succ, V_succ]
    exact (F_mono (η_nonneg _) ((η_le _).trans (by norm_num)) (ih _) (ih _)).trans
      (F_add_le (η_nonneg _))

lemma V_smul (c : ℝ) (f : (Fin L → Bool) → ℝ) (d : ℕ) (s : List Bool) :
    V (c • f) d s = |c| * V f d s := by
  induction d generalizing s with
  | zero => simp only [V_zero_eq, Pi.smul_apply, smul_eq_mul, abs_mul]
  | succ d ih => rw [V_succ, V_succ, ih, ih, F_smul (abs_nonneg c)]

lemma V_eq_zero (f : (Fin L → Bool) → ℝ) (d : ℕ) (s u : List Bool) (h : V f d s = 0)
    (hu : u.length = d) : f (leaf L (s ++ u)) = 0 := by
  induction d generalizing s u with
  | zero =>
    have : u = [] := List.length_eq_zero_iff.mp hu
    subst this
    simpa [V_zero_eq] using h
  | succ d ih =>
    obtain ⟨b, u', rfl⟩ : ∃ b u', u = b :: u' := by
      cases u with
      | nil => simp at hu
      | cons b u' => exact ⟨b, u', rfl⟩
    have hu' : u'.length = d := by simpa using hu
    rw [V_succ_eq] at h
    have h1 := V_nonneg f d (s ++ [false])
    have h2 := V_nonneg f d (s ++ [true])
    have h3 := mul_nonneg (η_nonneg (s.length + 1))
      (abs_nonneg (V f d (s ++ [false]) - V f d (s ++ [true])))
    have hb : V f d (s ++ [b]) = 0 := by cases b <;> linarith
    have := ih (s ++ [b]) u' hb hu'
    simpa using this

lemma leaf_ofFn (t : Fin L → Bool) : leaf L (List.ofFn t) = t := by
  funext i
  simp [leaf]

lemma X.norm_def (f : X L) : ‖f‖ = V f L [] := rfl

lemma X.core (L : ℕ) : NormedSpace.Core ℝ (X L) where
  norm_nonneg f := V_nonneg f L []
  norm_smul c f := V_smul c f L []
  norm_triangle f g := V_add_le f g L []
  norm_eq_zero_iff f := by
    constructor
    · intro h
      funext t
      have := V_eq_zero f L [] (List.ofFn t) h (by simp)
      rw [List.nil_append, leaf_ofFn] at this
      exact this
    · rintro rfl
      have := V_smul 0 (0 : (Fin L → Bool) → ℝ) L []
      rw [zero_smul, abs_zero, zero_mul] at this
      exact this

end norm

noncomputable instance (L : ℕ) : NormedAddCommGroup (X L) := NormedAddCommGroup.ofCore (X.core L)
noncomputable instance (L : ℕ) : NormedSpace ℝ (X L) := NormedSpace.ofCore (X.core L)

/-- The norm of the normed space `X L` is the number `V_∅(f)`. -/
example (L : ℕ) (f : X L) : ‖f‖ = V f L [] := rfl

/-! ## The statements

`lp E ∞` is Mathlib's `ℓ_∞`-sum: all `x` with `x n ∈ E n` and `sup ‖x n‖ < ∞`, with the norm
`sup ‖x n‖`. The index `n = 0, 1, 2, ...` stands for `L = n + 1 = 1, 2, 3, ...`. -/

/-- **Theorem 1.** The `ℓ_∞`-sum of `X_1, X_2, X_3, ...` has the Dunford-Pettis property, and the
`ℓ_∞`-sum of `X_1^*, X_2^*, X_3^*, ...` does not have it. -/
def Theorem1 : Prop :=
  DunfordPettis (lp (fun n : ℕ => X (n + 1)) ∞) ∧
    ¬ DunfordPettis (lp (fun n : ℕ => (X (n + 1) →L[ℝ] ℝ)) ∞)

/-- The negative answer to Bourgain's question: it is not true that for every sequence `E_n` of
finite dimensional real normed spaces the Dunford-Pettis property of the `ℓ_∞`-sum of the `E_n`
implies the Dunford-Pettis property of the `ℓ_∞`-sum of the dual spaces `E_n^*`. -/
def NegativeAnswer : Prop :=
  ¬ ∀ (E : ℕ → Type) [∀ n, NormedAddCommGroup (E n)] [∀ n, NormedSpace ℝ (E n)]
      [∀ n, FiniteDimensional ℝ (E n)],
      DunfordPettis (lp E ∞) → DunfordPettis (lp (fun n => (E n →L[ℝ] ℝ)) ∞)

theorem negativeAnswer_of_theorem1 (h : Theorem1) : NegativeAnswer :=
  fun H => h.2 (H (fun n : ℕ => X (n + 1)) h.1)

end DPPDuals
