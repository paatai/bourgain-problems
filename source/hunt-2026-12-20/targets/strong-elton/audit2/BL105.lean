/-
AUDIT2, check 9: machine check of Theorem 1 and Theorem 1C of CONSTRUCTOR2.md (Lean 4.36.0, Mathlib).
AI-generated, 22 December 2026. The construction is that of L. Eriksson (AIRR ARR-2026-2BW50K12FP9PRBJT, 15 Dec 2026).

`StrongElton 𝕜 γ` is Problem 10.5 of Bourgain-Lewko for one value of `γ` over the scalar field `𝕜` (`ℝ` or `ℂ`): there
are `M` and `β > 0`, depending on `γ` only, such that every finite family of unit vectors in a Banach space whose
Rademacher averages dominate `γ` times the `ℓ₁` norm of the coefficients splits into `M` classes with lower `ℓ₁`
constant `β`. The integral over the probability space of the Rademacher functions is the average over the `2^n` signs.

Main results:  `not_strongElton : 0 < γ → γ < 1 → ¬ StrongElton 𝕜 γ`   and, as a test of the definition,
`strongElton_one : StrongElton 𝕜 1`.
-/
import Mathlib

open Finset

namespace BL105

def StrongElton (𝕜 : Type) [RCLike 𝕜] (γ : ℝ) : Prop :=
  ∃ (M : ℕ) (β : ℝ), 0 < β ∧
    ∀ (X : Type) [NormedAddCommGroup X] [NormedSpace 𝕜 X] [CompleteSpace X] (n : ℕ) (x : Fin n → X),
      (∀ i, ‖x i‖ = 1) →
      (∀ l : Fin n → 𝕜, γ * ∑ i, ‖l i‖ ≤
        (∑ r : Fin n → ℤˣ, ‖∑ i, (l i * ((r i : ℤ) : 𝕜)) • x i‖) / 2 ^ n) →
      ∃ c : Fin n → Fin M, ∀ j : Fin M, ∀ l : Fin n → 𝕜,
        β * ∑ i with c i = j, ‖l i‖ ≤ ‖∑ i with c i = j, l i • x i‖

section Tree

variable {𝕜 : Type} [RCLike 𝕜] {M : ℕ}

/-- Words over the alphabet of colours; the last letter is the head of the list, so `j :: w` is the child `wj`. -/
abbrev Word (M : ℕ) := List (Fin M)

noncomputable def energy (s : Fin M → 𝕜) : ℝ := ∑ i, ‖s i‖ ^ 2

/-- The gated increment: `z` if the state `s` lies in the open ball of radius `B`, and `0` otherwise. -/
noncomputable def incr (B : ℝ) (s : Fin M → 𝕜) (z : 𝕜) : 𝕜 := by
  classical exact if energy s < B ^ 2 then z else 0

/-- The state of the word `w`: one gated partial sum per colour. -/
noncomputable def S (B : ℝ) (e : Word M → 𝕜) : Word M → (Fin M → 𝕜)
  | [] => 0
  | j :: w => S B e w + Pi.single j (incr B (S B e w) (e w))

lemma energy_nonneg (s : Fin M → 𝕜) : 0 ≤ energy s := Finset.sum_nonneg fun _ _ => by positivity

lemma norm_incr_le (B : ℝ) (s : Fin M → 𝕜) (z : 𝕜) : ‖incr B s z‖ ≤ ‖z‖ := by
  unfold incr; split_ifs <;> simp

/-- Lemma 4.1 (in the form that is valid for both scalar fields). -/
lemma S_bound {B : ℝ} (hB : 0 ≤ B) {e : Word M → 𝕜} (he : ∀ v, ‖e v‖ ≤ 1) :
    ∀ (w : Word M) (i : Fin M), ‖S B e w i‖ ≤ B + 1
  | [], i => by simp [S]; linarith
  | j :: w, i => by
    have ih := S_bound hB he w i
    by_cases hg : energy (S B e w) < B ^ 2
    · have h1 : ‖S B e w i‖ ^ 2 ≤ energy (S B e w) :=
        Finset.single_le_sum (f := fun i => ‖S B e w i‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
      have h2 : ‖S B e w i‖ < B := lt_of_pow_lt_pow_left₀ 2 hB (lt_of_le_of_lt h1 hg)
      have h3 : ‖(Pi.single j (incr B (S B e w) (e w)) : Fin M → 𝕜) i‖ ≤ 1 := by
        by_cases hij : i = j
        · subst hij; simpa using (norm_incr_le B _ _).trans (he w)
        · simp [hij]
      calc ‖S B e (j :: w) i‖ = ‖S B e w i + (Pi.single j (incr B (S B e w) (e w)) : Fin M → 𝕜) i‖ := rfl
        _ ≤ B + 1 := (norm_add_le _ _).trans (add_le_add h2.le h3)
    · have : S B e (j :: w) = S B e w := by simp [S, incr, hg]
      rw [this]; exact ih

/-- The state at `w` depends only on the signs at shorter words. -/
lemma S_congr {B : ℝ} {e e' : Word M → 𝕜} :
    ∀ w : Word M, (∀ v : Word M, v.length < w.length → e v = e' v) → S B e w = S B e' w
  | [], _ => rfl
  | j :: w, h => by
    have h1 : S B e w = S B e' w := S_congr w fun v hv => h v (by simp; omega)
    have h2 : e w = e' w := h w (by simp)
    simp [S, h1, h2]

/-- The index set: words of length at most `D`. -/
abbrev V (M D : ℕ) := {w : Word M // w.length ≤ D}

noncomputable instance (M D : ℕ) : Fintype (V M D) := (List.finite_length_le (Fin M) D).fintype

noncomputable instance (M D : ℕ) : DecidableEq (V M D) := Classical.decEq _

variable {D : ℕ}

noncomputable def ext (ω : V M D → 𝕜) : Word M → 𝕜 := fun w => if h : w.length ≤ D then ω ⟨w, h⟩ else 0

lemma ext_apply (ω : V M D → 𝕜) (w : V M D) : ext ω w.1 = ω w := by simp [ext, w.2]

lemma ext_norm_le {ω : V M D → 𝕜} (h : ∀ w, ‖ω w‖ ≤ 1) (w : Word M) : ‖ext ω w‖ ≤ 1 := by
  unfold ext; split_ifs
  · exact h _
  · simp

/-- The point with coordinates `c_w r_w`. -/
noncomputable def pt (c : V M D → 𝕜) (r : V M D → ℤˣ) : V M D → 𝕜 := fun w => c w * ((r w : ℤ) : 𝕜)

lemma norm_unit (u : ℤˣ) : ‖((u : ℤ) : 𝕜)‖ = 1 := by
  rcases Int.units_eq_one_or u with h | h <;> simp [h]

lemma unit_mul_self (u : ℤˣ) : ((u : ℤ) : 𝕜) * ((u : ℤ) : 𝕜) = 1 := by
  rcases Int.units_eq_one_or u with h | h <;> simp [h]

lemma pt_norm {c : V M D → 𝕜} (hc : ∀ w, ‖c w‖ = 1) (r : V M D → ℤˣ) (w : V M D) : ‖pt c r w‖ = 1 := by
  simp [pt, hc, norm_unit]

lemma energy_parallelogram (s : Fin M → 𝕜) (j : Fin M) (z : 𝕜) :
    energy (s + Pi.single j z) + energy (s + Pi.single j (-z)) = 2 * (energy s + ‖z‖ ^ 2) := by
  have h0 : ‖z‖ ^ 2 = ∑ i, ‖(Pi.single j z : Fin M → 𝕜) i‖ ^ 2 := by
    rw [Finset.sum_eq_single j]
    · simp
    · intro i _ hij; simp [hij]
    · simp
  rw [h0]
  unfold energy
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  have h1 : (Pi.single j (-z) : Fin M → 𝕜) i = -(Pi.single j z : Fin M → 𝕜) i := by
    by_cases hij : i = j
    · subst hij; simp
    · simp [hij]
  have h2 := parallelogram_law_with_norm 𝕜 (s i) ((Pi.single j z : Fin M → 𝕜) i)
  simp only [Pi.add_apply, h1, ← sub_eq_add_neg]
  nlinarith [h2]

/-- Lemma 4.3 (energy bound) for the law of `(c_w r_w)_w`, `r` uniform. -/
lemma energy_sum_le (B : ℝ) {c : V M D → 𝕜} (hc : ∀ w, ‖c w‖ = 1) :
    ∀ w : Word M, w.length ≤ D + 1 →
      ∑ r : V M D → ℤˣ, energy (S B (ext (pt c r)) w) ≤ w.length * (Fintype.card (V M D → ℤˣ) : ℝ)
  | [], _ => by simp [S, energy]
  | j :: w, hw => by
    have hwD : w.length ≤ D := by simpa using hw
    have ih := energy_sum_le B hc w (by omega)
    set v : V M D := ⟨w, hwD⟩ with hv
    -- flip the sign at `w`
    let φ : (V M D → ℤˣ) ≃ (V M D → ℤˣ) := Equiv.mulRight (Pi.mulSingle v (-1))
    have hφ1 : ∀ r, φ r v = - r v := fun r => by simp [φ]
    have hφ2 : ∀ r u, u ≠ v → φ r u = r u := fun r u hu => by simp [φ, Pi.mulSingle_eq_of_ne hu]
    have hs : ∀ r, S B (ext (pt c (φ r))) w = S B (ext (pt c r)) w := fun r =>
      S_congr w fun u hu => by
        unfold ext
        split_ifs with h
        · have : (⟨u, h⟩ : V M D) ≠ v := by
            intro h'
            have : u = w := congrArg Subtype.val h'
            subst this; exact lt_irrefl _ hu
          simp [pt, hφ2 _ _ this]
        · rfl
    have he : ∀ r, ext (pt c (φ r)) w = - ext (pt c r) w := fun r => by
      have h1 := ext_apply (pt c (φ r)) v
      have h2 := ext_apply (pt c r) v
      simp only [hv] at h1 h2
      rw [h1, h2]
      simp [pt, ← hv, hφ1]
    have hi : ∀ (s : Fin M → 𝕜) (z : 𝕜), incr B s (-z) = - incr B s z := fun s z => by
      unfold incr; split_ifs <;> simp
    have key : ∀ r, energy (S B (ext (pt c r)) (j :: w)) + energy (S B (ext (pt c (φ r))) (j :: w))
        ≤ 2 * (energy (S B (ext (pt c r)) w) + 1) := fun r => by
      have h1 : ‖incr B (S B (ext (pt c r)) w) (ext (pt c r) w)‖ ^ 2 ≤ 1 := by
        have := (norm_incr_le B (S B (ext (pt c r)) w) (ext (pt c r) w)).trans
          (ext_norm_le (fun u => (pt_norm hc r u).le) w)
        exact pow_le_one₀ (norm_nonneg _) this
      have h2 := energy_parallelogram (S B (ext (pt c r)) w) j (incr B (S B (ext (pt c r)) w) (ext (pt c r) w))
      simp only [S, hs, he, hi]
      linarith
    have h3 : ∑ r, energy (S B (ext (pt c (φ r))) (j :: w)) = ∑ r, energy (S B (ext (pt c r)) (j :: w)) :=
      Equiv.sum_comp φ fun r => energy (S B (ext (pt c r)) (j :: w))
    have h4 := Finset.sum_le_sum fun r (_ : r ∈ (Finset.univ : Finset (V M D → ℤˣ))) => key r
    rw [Finset.sum_add_distrib, h3, ← Finset.mul_sum, Finset.sum_add_distrib] at h4
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one] at h4
    push_cast [List.length_cons]
    linarith

/-- The gate at `w` as a number in `{0,1}`. -/
noncomputable def gate (B : ℝ) (e : Word M → 𝕜) (w : Word M) : ℝ := by
  classical exact if energy (S B e w) < B ^ 2 then 1 else 0

lemma gate_nonneg (B : ℝ) (e : Word M → 𝕜) (w : Word M) : 0 ≤ gate B e w := by
  unfold gate; split_ifs <;> simp

lemma incr_eq_gate (B : ℝ) (e : Word M → 𝕜) (w : Word M) (z : 𝕜) :
    incr B (S B e w) z = ((gate B e w : ℝ) : 𝕜) * z := by
  unfold incr gate; split_ifs <;> simp

/-- Markov's inequality: most gates are open. -/
lemma gate_sum_ge {B : ℝ} (hB : 0 < B) {c : V M D → 𝕜} (hc : ∀ w, ‖c w‖ = 1) (w : V M D) :
    (1 - D / B ^ 2) * (Fintype.card (V M D → ℤˣ) : ℝ) ≤ ∑ r : V M D → ℤˣ, gate B (ext (pt c r)) w.1 := by
  have h1 : ∀ r : V M D → ℤˣ, 1 - energy (S B (ext (pt c r)) w.1) / B ^ 2 ≤ gate B (ext (pt c r)) w.1 := fun r => by
    have h0 := energy_nonneg (S B (ext (pt c r)) w.1)
    unfold gate; split_ifs with h
    · have : 0 ≤ energy (S B (ext (pt c r)) w.1) / B ^ 2 := by positivity
      linarith
    · have : 1 ≤ energy (S B (ext (pt c r)) w.1) / B ^ 2 := by
        rw [le_div_iff₀ (by positivity)]; linarith [not_lt.mp h]
      linarith
  have h2 := Finset.sum_le_sum fun r (_ : r ∈ (Finset.univ : Finset (V M D → ℤˣ))) => h1 r
  have h3 := energy_sum_le B hc w.1 (by have := w.2; omega)
  rw [Finset.sum_sub_distrib, ← Finset.sum_div] at h2
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one] at h2
  have h4 : (w.1.length : ℝ) ≤ D := by exact_mod_cast w.2
  have h5 : (∑ r : V M D → ℤˣ, energy (S B (ext (pt c r)) w.1)) / B ^ 2
      ≤ D / B ^ 2 * (Fintype.card (V M D → ℤˣ) : ℝ) := by
    rw [div_mul_eq_mul_div]
    refine div_le_div_of_nonneg_right (h3.trans ?_) (by positivity)
    exact mul_le_mul_of_nonneg_right h4 (by positivity)
  have : (1 - D / B ^ 2) * (Fintype.card (V M D → ℤˣ) : ℝ)
      = (Fintype.card (V M D → ℤˣ) : ℝ) - D / B ^ 2 * (Fintype.card (V M D → ℤˣ) : ℝ) := by ring
  rw [this]
  linarith

/-- The system: `x_w(ω) = G_w(ω) ω_w` on the finite set `Ω = U^V`. -/
noncomputable def vec (B : ℝ) (U : Finset 𝕜) (w : V M D) : (V M D → U) → 𝕜 :=
  fun ω => incr B (S B (ext fun v => (ω v : 𝕜)) w.1) (ω w : 𝕜)

/-- A finite symmetric set of unimodular scalars that is `κ`-norming. -/
structure Net (κ : ℝ) (U : Finset 𝕜) : Prop where
  norm : ∀ u ∈ U, ‖u‖ = 1
  neg : ∀ u ∈ U, -u ∈ U
  re : ∀ l : 𝕜, ∃ u ∈ U, κ * ‖l‖ ≤ RCLike.re (l * u)

lemma Net.mul_unit {κ : ℝ} {U : Finset 𝕜} (hU : Net κ U) {u : 𝕜} (hu : u ∈ U) (r : ℤˣ) :
    u * ((r : ℤ) : 𝕜) ∈ U := by
  rcases Int.units_eq_one_or r with h | h
  · simpa [h] using hu
  · simpa [h] using hU.neg u hu

/-- the point `(c_w r_w)_w` of `Ω` -/
noncomputable def pt' {κ : ℝ} {U : Finset 𝕜} (hU : Net κ U) (c : V M D → U) (r : V M D → ℤˣ) : V M D → U :=
  fun w => ⟨(c w : 𝕜) * ((r w : ℤ) : 𝕜), hU.mul_unit (c w).2 (r w)⟩

lemma vec_pt' {κ : ℝ} {U : Finset 𝕜} (hU : Net κ U) (B : ℝ) (c : V M D → U) (r : V M D → ℤˣ) (w : V M D) :
    vec B U w (pt' hU c r)
      = ((gate B (ext (pt (fun v => (c v : 𝕜)) r)) w.1 : ℝ) : 𝕜) * ((c w : 𝕜) * ((r w : ℤ) : 𝕜)) := by
  unfold vec
  rw [incr_eq_gate]
  rfl

/-- Proposition 5.1: the Rademacher-Sidon bound, by evaluation at one point for each sign pattern. -/
lemma rademacher_sidon {κ : ℝ} (hκ : 0 ≤ κ) {U : Finset 𝕜} (hU : Net κ U) {B : ℝ} (hB : 0 < B) (l : V M D → 𝕜) :
    κ * (1 - D / B ^ 2) * (∑ w, ‖l w‖) * (Fintype.card (V M D → ℤˣ) : ℝ)
      ≤ ∑ r : V M D → ℤˣ, ‖∑ w, (l w * ((r w : ℤ) : 𝕜)) • vec B U w‖ := by
  choose u hu hlu using hU.re
  let c : V M D → U := fun w => ⟨u (l w), hu (l w)⟩
  have hc : ∀ w, ‖(fun v => (c v : 𝕜)) w‖ = 1 := fun w => hU.norm _ (c w).2
  have h1 : ∀ r : V M D → ℤˣ, ∑ w, κ * ‖l w‖ * gate B (ext (pt (fun v => (c v : 𝕜)) r)) w.1
      ≤ ‖∑ w, (l w * ((r w : ℤ) : 𝕜)) • vec B U w‖ := fun r => by
    have h2 : ‖(∑ w, (l w * ((r w : ℤ) : 𝕜)) • vec B U w) (pt' hU c r)‖
        ≤ ‖∑ w, (l w * ((r w : ℤ) : 𝕜)) • vec B U w‖ := norm_le_pi_norm _ _
    refine le_trans ?_ h2
    refine le_trans ?_ (RCLike.re_le_norm _)
    rw [Finset.sum_apply, map_sum]
    refine Finset.sum_le_sum fun w _ => ?_
    rw [Pi.smul_apply, smul_eq_mul, vec_pt']
    set g := gate B (ext (pt (fun v => (c v : 𝕜)) r)) w.1 with hg
    have h3 : l w * ((r w : ℤ) : 𝕜) * ((g : 𝕜) * ((c w : 𝕜) * ((r w : ℤ) : 𝕜))) = (g : 𝕜) * (l w * (c w : 𝕜)) := by
      calc l w * ((r w : ℤ) : 𝕜) * ((g : 𝕜) * ((c w : 𝕜) * ((r w : ℤ) : 𝕜)))
          = (g : 𝕜) * (l w * (c w : 𝕜)) * (((r w : ℤ) : 𝕜) * ((r w : ℤ) : 𝕜)) := by ring
        _ = _ := by rw [unit_mul_self, mul_one]
    rw [h3, RCLike.re_ofReal_mul]
    have h4 : κ * ‖l w‖ ≤ RCLike.re (l w * (c w : 𝕜)) := hlu (l w)
    have h5 : 0 ≤ g := gate_nonneg _ _ _
    nlinarith
  refine le_trans ?_ (Finset.sum_le_sum fun r _ => h1 r)
  rw [Finset.sum_comm]
  have h6 : ∀ w : V M D, κ * ‖l w‖ * ((1 - D / B ^ 2) * (Fintype.card (V M D → ℤˣ) : ℝ))
      ≤ ∑ r : V M D → ℤˣ, κ * ‖l w‖ * gate B (ext (pt (fun v => (c v : 𝕜)) r)) w.1 := fun w => by
    rw [← Finset.mul_sum]
    exact mul_le_mul_of_nonneg_left (gate_sum_ge hB hc w) (by positivity)
  refine le_trans (le_of_eq ?_) (Finset.sum_le_sum fun w _ => h6 w)
  rw [← Finset.sum_mul, ← Finset.mul_sum]
  ring

/-- Lemma 4.2: the `x_w` are unit vectors (here from the probability bound). -/
lemma vec_norm {κ : ℝ} {U : Finset 𝕜} (hU : Net κ U) {B : ℝ} (hB : 0 < B) (hDB : (D : ℝ) / B ^ 2 < 1) (w : V M D) :
    ‖vec B U w‖ = 1 := by
  obtain ⟨u, hu, -⟩ := hU.re 0
  let c : V M D → U := fun _ => ⟨u, hu⟩
  have hc : ∀ w, ‖(fun v => (c v : 𝕜)) w‖ = 1 := fun w => hU.norm _ (c w).2
  have hle : ∀ ω : V M D → U, ‖vec B U w ω‖ ≤ 1 := fun ω =>
    (norm_incr_le _ _ _).trans (hU.norm _ (ω w).2).le
  have hcard : (0 : ℝ) < (Fintype.card (V M D → ℤˣ) : ℝ) := by exact_mod_cast Fintype.card_pos
  have h1 : 0 < ∑ r : V M D → ℤˣ, gate B (ext (pt (fun v => (c v : 𝕜)) r)) w.1 :=
    lt_of_lt_of_le (mul_pos (by linarith) hcard) (gate_sum_ge hB hc w)
  obtain ⟨r, -, hr⟩ := Finset.exists_ne_zero_of_sum_ne_zero h1.ne'
  have hr1 : gate B (ext (pt (fun v => (c v : 𝕜)) r)) w.1 = 1 := by
    unfold gate at hr ⊢
    split_ifs at hr ⊢ <;> simp_all
  apply le_antisymm
  · exact (pi_norm_le_iff_of_nonneg zero_le_one).2 hle
  · have h2 := norm_le_pi_norm (vec B U w) (pt' hU c r)
    rw [vec_pt', hr1] at h2
    have h3 : ‖(c w : 𝕜)‖ = 1 := hc w
    simpa [norm_unit, h3] using h2

/-- The path that follows a colouring. -/
def path (χ : Word M → Fin M) : ℕ → Word M
  | 0 => []
  | t + 1 => χ (path χ t) :: path χ t

lemma path_length (χ : Word M → Fin M) : ∀ t, (path χ t).length = t
  | 0 => rfl
  | t + 1 => by simp [path, path_length χ t]

lemma S_path (B : ℝ) (e : Word M → 𝕜) (χ : Word M → Fin M) (i : Fin M) :
    ∀ T, S B e (path χ T) i
      = ∑ t ∈ range T, if χ (path χ t) = i then incr B (S B e (path χ t)) (e (path χ t)) else 0
  | 0 => by simp [path, S]
  | T + 1 => by
    rw [Finset.sum_range_succ, ← S_path B e χ i T]
    show (S B e (path χ T) + (Pi.single (χ (path χ T)) (incr B (S B e (path χ T)) (e (path χ T))) : Fin M → 𝕜)) i = _
    rw [Pi.add_apply, Pi.single_apply]
    by_cases h : χ (path χ T) = i
    · simp [h]
    · simp [h, Ne.symm h]

/-- Lemma 4.4: every colouring with `M` colours has a monochromatic set `L` of more than `h` vertices with
`‖∑_{w ∈ L} x_w‖ ≤ B + 1`. -/
lemma monochromatic {B : ℝ} (hB : 0 ≤ B) {κ : ℝ} {U : Finset 𝕜} (hU : Net κ U) {h : ℕ} (hD : D = M * h)
    (χ : V M D → Fin M) :
    ∃ (i : Fin M) (L : Finset (V M D)), h < L.card ∧ (∀ w ∈ L, χ w = i) ∧ ‖∑ w ∈ L, vec B U w‖ ≤ B + 1 := by
  classical
  let χ' : Word M → Fin M := fun w => if hw : w.length ≤ D then χ ⟨w, hw⟩ else χ ⟨[], by simp⟩
  let q : Fin (D + 1) → V M D := fun t => ⟨path χ' t, by rw [path_length]; omega⟩
  have hq : Function.Injective q := fun a b hab => by
    have h1 : path χ' a = path χ' b := congrArg Subtype.val hab
    have h2 := congrArg List.length h1
    rw [path_length, path_length] at h2
    exact Fin.ext h2
  have hχ : ∀ t, χ' (path χ' (t : Fin (D + 1))) = χ (q t) := fun t => by
    have : (path χ' (t : ℕ)).length ≤ D := by rw [path_length]; omega
    simp only [χ', q]
    exact dite_eq_left this
  obtain ⟨i, -, hi⟩ := Finset.exists_lt_card_fiber_of_mul_lt_card_of_maps_to
    (s := (Finset.univ : Finset (Fin (D + 1)))) (t := (Finset.univ : Finset (Fin M))) (f := fun t => χ (q t)) (n := h)
    (fun _ _ => Finset.mem_univ _) (by simp [hD])
  refine ⟨i, (univ.filter fun t => χ (q t) = i).map ⟨q, hq⟩, by simpa using hi, ?_, ?_⟩
  · intro w hw
    simp only [Finset.mem_map, Finset.mem_filter, Finset.mem_univ, true_and, Function.Embedding.coeFn_mk] at hw
    obtain ⟨t, ht, rfl⟩ := hw
    exact ht
  · refine (pi_norm_le_iff_of_nonneg (by linarith)).2 fun ω => ?_
    have h1 : (∑ w ∈ (univ.filter fun t => χ (q t) = i).map ⟨q, hq⟩, vec B U w) ω
        = S B (ext fun v => (ω v : 𝕜)) (path χ' (D + 1)) i := by
      rw [S_path, Finset.sum_map, Finset.sum_apply, Finset.sum_filter, Finset.sum_range]
      refine Finset.sum_congr rfl fun t _ => ?_
      rw [hχ t]
      by_cases ht : χ (q t) = i
      · simp only [ht, ite_true, Function.Embedding.coeFn_mk]
        have h2 := ext_apply (fun v => (ω v : 𝕜)) (q t)
        unfold vec
        rw [← h2]
      · simp [ht]
    rw [h1]
    exact S_bound hB (ext_norm_le fun v => (hU.norm _ (ω v).2).le) _ _

end Tree

/-- Existence of the finite set of phases, by compactness of the unit sphere of `𝕜`. -/
lemma exists_net (𝕜 : Type) [RCLike 𝕜] {δ : ℝ} (hδ : 0 < δ) : ∃ U : Finset 𝕜, Net (1 - δ) U := by
  classical
  obtain ⟨t, ht, hfin, hcov⟩ := (isCompact_sphere (0 : 𝕜) 1).finite_cover_balls hδ
  have hnorm : ∀ u ∈ t, ‖u‖ = 1 := fun u hu => by simpa using ht hu
  refine ⟨hfin.toFinset ∪ hfin.toFinset.image (fun u => -u), ⟨?_, ?_, ?_⟩⟩
  · intro u hu
    simp only [Finset.mem_union, Set.Finite.mem_toFinset, Finset.mem_image] at hu
    rcases hu with hu | ⟨v, hv, rfl⟩
    · exact hnorm u hu
    · rw [norm_neg]; exact hnorm v hv
  · intro u hu
    simp only [Finset.mem_union, Set.Finite.mem_toFinset, Finset.mem_image] at hu ⊢
    rcases hu with hu | ⟨v, hv, rfl⟩
    · exact Or.inr ⟨u, hu, rfl⟩
    · left; simpa using hv
  · intro l
    -- a unimodular `z` with `l * z = ‖l‖`
    obtain ⟨z, hz1, hz2⟩ : ∃ z : 𝕜, ‖z‖ = 1 ∧ l * z = (‖l‖ : 𝕜) := by
      by_cases hl : l = 0
      · exact ⟨1, by simp, by simp [hl]⟩
      · have hn : (‖l‖ : 𝕜) ≠ 0 := by simpa using hl
        refine ⟨(starRingEnd 𝕜 l) / (‖l‖ : 𝕜), ?_, ?_⟩
        · rw [norm_div, RCLike.norm_conj, RCLike.norm_ofReal, abs_norm, div_self (norm_ne_zero_iff.2 hl)]
        · rw [mul_div_assoc', RCLike.mul_conj, pow_two, mul_div_assoc, div_self hn, mul_one]
    have hz : z ∈ Metric.sphere (0 : 𝕜) 1 := by simp [hz1]
    obtain ⟨u, hu, hzu⟩ := Set.mem_iUnion₂.1 (hcov hz)
    refine ⟨u, by simp [hu], ?_⟩
    have h1 : l * u = (‖l‖ : 𝕜) - l * (z - u) := by rw [mul_sub, hz2]; ring
    have h2 : RCLike.re (l * (z - u)) ≤ ‖l‖ * δ := by
      refine (RCLike.re_le_norm _).trans ?_
      rw [norm_mul]
      have : ‖z - u‖ < δ := by simpa [dist_eq_norm] using hzu
      exact mul_le_mul_of_nonneg_left this.le (norm_nonneg _)
    rw [h1, map_sub, RCLike.ofReal_re]
    nlinarith

/-- Hypothesis of Problem 10.5: the Rademacher averages dominate `γ` times the `ℓ₁` norm of the coefficients. -/
def RS (𝕜 : Type) [RCLike 𝕜] {X : Type} [NormedAddCommGroup X] [NormedSpace 𝕜 X] {n : ℕ} (γ : ℝ) (x : Fin n → X) :
    Prop :=
  ∀ l : Fin n → 𝕜, γ * ∑ i, ‖l i‖ ≤ (∑ r : Fin n → ℤˣ, ‖∑ i, (l i * ((r i : ℤ) : 𝕜)) • x i‖) / 2 ^ n

lemma norm_comp_equiv {𝕜 : Type} [RCLike 𝕜] {Ω Ω' : Type} [Fintype Ω] [Fintype Ω'] (f : Ω' ≃ Ω) (g : Ω → 𝕜) :
    ‖LinearMap.funLeft 𝕜 𝕜 f g‖ = ‖g‖ := by
  apply le_antisymm
  · exact (pi_norm_le_iff_of_nonneg (norm_nonneg _)).2 fun k => norm_le_pi_norm g (f k)
  · refine (pi_norm_le_iff_of_nonneg (norm_nonneg _)).2 fun ω => ?_
    have := norm_le_pi_norm (LinearMap.funLeft 𝕜 𝕜 f g) (f.symm ω)
    simpa [LinearMap.funLeft_apply] using this

/-- **Theorem 1 (`𝕜 = ℝ`) and Theorem 1C (`𝕜 = ℂ`).** `Fin N → 𝕜` carries the sup norm, so it is `ℓ_∞^N` over `𝕜`. -/
theorem tree_system (𝕜 : Type) [RCLike 𝕜] {γ β : ℝ} (h0 : 0 < γ) (h1 : γ < 1) (hβ : 0 < β) {M : ℕ} (hM0 : 0 < M) :
    ∃ (N n : ℕ) (x : Fin n → (Fin N → 𝕜)), (∀ i, ‖x i‖ = 1) ∧ RS 𝕜 γ x ∧
      ∀ c : Fin n → Fin M, ∃ (j : Fin M) (L : Finset (Fin n)),
        (∀ i ∈ L, c i = j) ∧ ‖∑ i ∈ L, x i‖ < β * L.card := by
  classical
  -- parameters
  set δ : ℝ := (1 - γ) / 2 with hδ
  have hδ0 : 0 < δ := by rw [hδ]; linarith
  have hδ1 : δ < 1 := by rw [hδ]; linarith
  have hM : (0 : ℝ) < (M : ℝ) := by exact_mod_cast hM0
  obtain ⟨B₀, hB₀⟩ := exists_nat_ge (2 * (M : ℝ) / (β * δ))
  let B : ℝ := (B₀ : ℝ) + 1
  have hB1 : 1 ≤ B := by simp [B]
  have hB0 : 0 < B := by linarith
  have hBβ : 2 * (M : ℝ) / (β * δ) ≤ B := by simp only [B]; linarith
  let h : ℕ := ⌊δ * B ^ 2 / M⌋₊
  let D := M * h
  have hD1 : (D : ℝ) ≤ δ * B ^ 2 := by
    have : (h : ℝ) ≤ δ * B ^ 2 / M := Nat.floor_le (by positivity)
    rw [le_div_iff₀ hM] at this
    simp only [D]; push_cast; linarith
  have hDB : (D : ℝ) / B ^ 2 ≤ δ := by rw [div_le_iff₀ (by positivity)]; exact hD1
  have hh : B + 1 < β * (h + 1) := by
    have h2 : δ * B ^ 2 / M < (h : ℝ) + 1 := Nat.lt_floor_add_one _
    have h3 : 2 * (M : ℝ) ≤ B * (β * δ) := by rwa [div_le_iff₀ (by positivity)] at hBβ
    have h4 : B + 1 ≤ β * (δ * B ^ 2 / M) := by
      have h5 : 2 * B ≤ β * (δ * B ^ 2 / M) := by
        have h6 : β * (δ * B ^ 2 / M) = B * (B * (β * δ)) / M := by ring
        rw [h6, le_div_iff₀ hM]
        nlinarith
      linarith
    exact lt_of_le_of_lt h4 (mul_lt_mul_of_pos_left h2 hβ)
  obtain ⟨U, hU⟩ := exists_net 𝕜 hδ0
  -- the system, indexed by `Fin n`, on `Fin N`
  let n := Fintype.card (V M D)
  let e : V M D ≃ Fin n := Fintype.equivFin _
  let N := Fintype.card (V M D → U)
  let f : Fin N ≃ (V M D → U) := (Fintype.equivFin _).symm
  let T : ((V M D → U) → 𝕜) →ₗ[𝕜] (Fin N → 𝕜) := LinearMap.funLeft 𝕜 𝕜 f
  have hT : ∀ g, ‖T g‖ = ‖g‖ := norm_comp_equiv f
  let x : Fin n → (Fin N → 𝕜) := fun i => T (vec B U (e.symm i))
  have hx1 : ∀ i, ‖x i‖ = 1 := fun i => by
    simp only [x, hT]; exact vec_norm hU hB0 (by linarith) _
  have hcard : (Fintype.card (V M D → ℤˣ) : ℝ) = 2 ^ n := by
    rw [Fintype.card_fun, Fintype.card_units_int]; push_cast; rfl
  have hRS : RS 𝕜 γ x := fun l => by
    have h2 := rademacher_sidon (M := M) (D := D) (κ := 1 - δ) (by linarith) hU hB0 (fun w => l (e w))
    have h3 : ∑ r : V M D → ℤˣ, ‖∑ w, (l (e w) * ((r w : ℤ) : 𝕜)) • vec B U w‖
        = ∑ r : Fin n → ℤˣ, ‖∑ i, (l i * ((r i : ℤ) : 𝕜)) • x i‖ := by
      refine Fintype.sum_equiv (Equiv.arrowCongr e (Equiv.refl _)) _ _ fun r => ?_
      rw [← hT, map_sum]
      congr 1
      refine Fintype.sum_equiv e _ _ fun w => ?_
      simp [x]
    have h4 : ∑ w, ‖l (e w)‖ = ∑ i, ‖l i‖ := Fintype.sum_equiv e _ _ fun w => rfl
    rw [h3, h4, hcard] at h2
    rw [le_div_iff₀ (by positivity)]
    refine le_trans ?_ h2
    have h5 : 0 ≤ ∑ i, ‖l i‖ := Finset.sum_nonneg fun _ _ => norm_nonneg _
    have h6 : γ ≤ (1 - δ) * (1 - D / B ^ 2) := by
      have : γ = 1 - 2 * δ := by rw [hδ]; ring
      nlinarith
    have h7 : (0 : ℝ) < 2 ^ n := by positivity
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right h6 h5) h7.le
  refine ⟨N, n, x, hx1, hRS, fun c => ?_⟩
  obtain ⟨j, L, hL, hLj, hLn⟩ := monochromatic (B := B) hB0.le hU (h := h) (D := D) rfl fun w => c (e w)
  refine ⟨j, L.map e.toEmbedding, ?_, ?_⟩
  · intro i hi
    obtain ⟨w, hw, rfl⟩ := Finset.mem_map.1 hi
    exact hLj w hw
  · have h2 : ∑ i ∈ L.map e.toEmbedding, x i = T (∑ w ∈ L, vec B U w) := by
      rw [Finset.sum_map, map_sum]
      exact Finset.sum_congr rfl fun w _ => by simp [x]
    rw [h2, hT, Finset.card_map]
    have h5 : ((h : ℝ) + 1) ≤ L.card := by exact_mod_cast hL
    have h6 : β * ((h : ℝ) + 1) ≤ β * L.card := mul_le_mul_of_nonneg_left h5 hβ.le
    linarith

/-- A monochromatic set `L` gives coefficients (the indicator of `L`) on its class. -/
lemma indicator_sums {𝕜 : Type} [RCLike 𝕜] {X : Type} [NormedAddCommGroup X] [NormedSpace 𝕜 X] {n M : ℕ}
    (x : Fin n → X) (c : Fin n → Fin M) {j : Fin M} {L : Finset (Fin n)} (hL : ∀ i ∈ L, c i = j) (a : Fin n → 𝕜) :
    ∑ i with c i = j, (if i ∈ L then a i else 0) • x i = ∑ i ∈ L, a i • x i ∧
      ∑ i with c i = j, ‖(if i ∈ L then a i else 0)‖ = ∑ i ∈ L, ‖a i‖ := by
  classical
  constructor
  · rw [Finset.sum_filter, ← Finset.sum_filter_add_sum_filter_not univ (· ∈ L)]
    rw [Finset.sum_eq_zero (s := univ.filter (· ∉ L)), add_zero]
    · rw [Finset.filter_mem_eq_inter, Finset.univ_inter]
      exact Finset.sum_congr rfl fun i hi => by simp [hi, hL i hi]
    · intro i hi; simp [(Finset.mem_filter.1 hi).2]
  · rw [Finset.sum_filter, ← Finset.sum_filter_add_sum_filter_not univ (· ∈ L)]
    rw [Finset.sum_eq_zero (s := univ.filter (· ∉ L)), add_zero]
    · rw [Finset.filter_mem_eq_inter, Finset.univ_inter]
      exact Finset.sum_congr rfl fun i hi => by simp [hi, hL i hi]
    · intro i hi; simp [(Finset.mem_filter.1 hi).2]

/-- **The answer to Problem 10.5 is negative for every `γ < 1`**, over `ℝ` and over `ℂ`. -/
theorem not_strongElton (𝕜 : Type) [RCLike 𝕜] {γ : ℝ} (h0 : 0 < γ) (h1 : γ < 1) : ¬ StrongElton 𝕜 γ := by
  classical
  rintro ⟨M, β, hβ, H⟩
  obtain ⟨N, n, x, hx1, hRS, hbad⟩ := tree_system 𝕜 h0 h1 hβ (M := M + 1) (Nat.succ_pos M)
  obtain ⟨c, hc⟩ := H (Fin N → 𝕜) n x hx1 hRS
  obtain ⟨j', L, hL, hLn⟩ := hbad fun i => (c i).castSucc
  obtain ⟨i₀, hi₀⟩ : L.Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]; rintro rfl; simp at hLn
  have hj : ∀ i ∈ L, c i = c i₀ := fun i hi =>
    Fin.castSucc_injective _ ((hL i hi).trans (hL i₀ hi₀).symm)
  have h2 := hc (c i₀) fun i => if i ∈ L then 1 else 0
  obtain ⟨h3, h4⟩ := indicator_sums (𝕜 := 𝕜) x c hj fun _ => 1
  rw [h3, h4] at h2
  simp only [one_smul, norm_one, Finset.sum_const, nsmul_eq_mul, mul_one] at h2
  linarith

/-- `X` contains `ℓ_∞^m`'s `lam`-uniformly over `𝕜`. -/
def ContainsLinfty (𝕜 : Type) [RCLike 𝕜] (X : Type) [NormedAddCommGroup X] [NormedSpace 𝕜 X] (lam : ℝ) : Prop :=
  ∀ m : ℕ, ∃ J : (Fin m → 𝕜) →ₗ[𝕜] X, ∀ y, ‖y‖ ≤ lam * ‖J y‖ ∧ ‖J y‖ ≤ ‖y‖

/-- **Corollary 2** (transfer to one space `X` that does not depend on `M` and `β`). -/
theorem corollary2 {𝕜 : Type} [RCLike 𝕜] {X : Type} [NormedAddCommGroup X] [NormedSpace 𝕜 X] {lam : ℝ}
    (hlam : 1 ≤ lam) (hX : ContainsLinfty 𝕜 X lam) {γ β : ℝ} (h0 : 0 < γ) (h1 : γ * lam < 1) (hβ : 0 < β) {M : ℕ}
    (hM : 0 < M) :
    ∃ (n : ℕ) (y : Fin n → X), (∀ i, ‖y i‖ = 1) ∧ RS 𝕜 γ y ∧
      ∀ c : Fin n → Fin M, ∃ (j : Fin M) (l : Fin n → 𝕜),
        ‖∑ i with c i = j, l i • y i‖ < β * ∑ i with c i = j, ‖l i‖ := by
  classical
  have hlam0 : 0 < lam := by linarith
  obtain ⟨N, n, x, hx1, hRS, hbad⟩ :=
    tree_system 𝕜 (γ := γ * lam) (β := β / lam) (by positivity) h1 (by positivity) hM
  obtain ⟨J, hJ⟩ := hX N
  have hJ1 : ∀ i, ‖J (x i)‖ ≤ 1 := fun i => (hJ (x i)).2.trans (hx1 i).le
  have hJ2 : ∀ i, 1 ≤ lam * ‖J (x i)‖ := fun i => (hx1 i).ge.trans (hJ (x i)).1
  have hJ0 : ∀ i, 0 < ‖J (x i)‖ := fun i => by
    by_contra hcon
    have : ‖J (x i)‖ = 0 := le_antisymm (not_lt.1 hcon) (norm_nonneg _)
    have := hJ2 i; simp_all; linarith
  let a : Fin n → 𝕜 := fun i => ((‖J (x i)‖⁻¹ : ℝ) : 𝕜)
  have ha : ∀ i, ‖a i‖ = ‖J (x i)‖⁻¹ := fun i => by
    simp only [a]; rw [RCLike.norm_ofReal, abs_of_pos (inv_pos.2 (hJ0 i))]
  let y : Fin n → X := fun i => a i • J (x i)
  refine ⟨n, y, fun i => ?_, fun l => ?_, fun c => ?_⟩
  · simp only [y, norm_smul, ha]; exact inv_mul_cancel₀ (hJ0 i).ne'
  · have h2 := hRS fun i => l i * a i
    have h3 : ∀ r : Fin n → ℤˣ, ‖∑ i, (l i * a i * ((r i : ℤ) : 𝕜)) • x i‖
        ≤ lam * ‖∑ i, (l i * ((r i : ℤ) : 𝕜)) • y i‖ := fun r => by
      have h4 : J (∑ i, (l i * a i * ((r i : ℤ) : 𝕜)) • x i) = ∑ i, (l i * ((r i : ℤ) : 𝕜)) • y i := by
        rw [map_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        simp only [y, map_smul, smul_smul]; congr 1; ring
      rw [← h4]; exact (hJ _).1
    have h5 : ∑ i, ‖l i‖ ≤ ∑ i, ‖l i * a i‖ := Finset.sum_le_sum fun i _ => by
      rw [norm_mul, ha]
      exact le_mul_of_one_le_right (norm_nonneg _) ((one_le_inv₀ (hJ0 i)).2 (hJ1 i))
    have h6 := Finset.sum_le_sum fun r (_ : r ∈ (Finset.univ : Finset (Fin n → ℤˣ))) => h3 r
    rw [← Finset.mul_sum] at h6
    have h7 : (0 : ℝ) < 2 ^ n := by positivity
    rw [le_div_iff₀ h7] at h2 ⊢
    have h8 : γ * lam * ∑ i, ‖l i‖ ≤ γ * lam * ∑ i, ‖l i * a i‖ := mul_le_mul_of_nonneg_left h5 (by positivity)
    have h9 : γ * lam * (∑ i, ‖l i‖) * 2 ^ n
        ≤ lam * ∑ r : Fin n → ℤˣ, ‖∑ i, (l i * ((r i : ℤ) : 𝕜)) • y i‖ :=
      (mul_le_mul_of_nonneg_right h8 h7.le).trans (h2.trans h6)
    have h10 : lam * (γ * (∑ i, ‖l i‖) * 2 ^ n)
        ≤ lam * ∑ r : Fin n → ℤˣ, ‖∑ i, (l i * ((r i : ℤ) : 𝕜)) • y i‖ := by
      calc lam * (γ * (∑ i, ‖l i‖) * 2 ^ n) = γ * lam * (∑ i, ‖l i‖) * 2 ^ n := by ring
        _ ≤ _ := h9
    exact le_of_mul_le_mul_left h10 hlam0
  · obtain ⟨j, L, hL, hLn⟩ := hbad c
    let b : Fin n → 𝕜 := fun i => ((‖J (x i)‖ : ℝ) : 𝕜)
    refine ⟨j, fun i => if i ∈ L then b i else 0, ?_⟩
    obtain ⟨h3, h4⟩ := indicator_sums (𝕜 := 𝕜) y c hL b
    rw [h3, h4]
    have h5 : ∑ i ∈ L, b i • y i = J (∑ i ∈ L, x i) := by
      rw [map_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp only [y, b, a, smul_smul, ← RCLike.ofReal_mul]
      rw [mul_inv_cancel₀ (hJ0 i).ne', RCLike.ofReal_one, one_smul]
    rw [h5]
    refine lt_of_le_of_lt (hJ _).2 (lt_of_lt_of_le hLn ?_)
    have h6 : (L.card : ℝ) ≤ ∑ i ∈ L, lam * ‖b i‖ := by
      have : (L.card : ℝ) = ∑ _i ∈ L, (1 : ℝ) := by simp
      rw [this]
      refine Finset.sum_le_sum fun i _ => ?_
      simp only [b]; rw [RCLike.norm_ofReal, abs_of_pos (hJ0 i)]; exact hJ2 i
    rw [← Finset.mul_sum] at h6
    calc β / lam * L.card ≤ β / lam * (lam * ∑ i ∈ L, ‖b i‖) := mul_le_mul_of_nonneg_left h6 (by positivity)
      _ = β * ∑ i ∈ L, ‖b i‖ := by field_simp

/-- Remark 1.1: for `γ = 1` the answer is positive (one class, `β = 1`). -/
theorem strongElton_one (𝕜 : Type) [RCLike 𝕜] : StrongElton 𝕜 1 := by
  refine ⟨1, 1, one_pos, fun X _ _ _ n x hx hRS => ⟨fun _ => 0, fun j l => ?_⟩⟩
  have hj : ∀ i ∈ (Finset.univ : Finset (Fin n)), (0 : Fin 1) = j := fun _ _ => Subsingleton.elim _ _
  rw [Finset.filter_true_of_mem hj]
  have h1 := hRS l
  have h2 : ∀ r : Fin n → ℤˣ, ‖∑ i, (l i * ((r i : ℤ) : 𝕜)) • x i‖ ≤ ∑ i, ‖l i‖ := fun r =>
    (norm_sum_le _ _).trans (le_of_eq (Finset.sum_congr rfl fun i _ => by
      rw [norm_smul, norm_mul, norm_unit, hx, mul_one, mul_one]))
  have hcard : (Fintype.card (Fin n → ℤˣ) : ℝ) = 2 ^ n := by
    rw [Fintype.card_fun, Fintype.card_units_int]; simp
  by_contra hcon
  push Not at hcon
  have h3 : ‖∑ i, (l i * (((1 : Fin n → ℤˣ) i : ℤ) : 𝕜)) • x i‖ < ∑ i, ‖l i‖ := by simpa using hcon
  have h4 : ∑ r : Fin n → ℤˣ, ‖∑ i, (l i * ((r i : ℤ) : 𝕜)) • x i‖ < ∑ _r : Fin n → ℤˣ, ∑ i, ‖l i‖ :=
    Finset.sum_lt_sum (fun r _ => h2 r) ⟨1, Finset.mem_univ _, h3⟩
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, hcard] at h4
  rw [le_div_iff₀ (by positivity)] at h1
  linarith

/-! ### Auditor's remark (not in CONSTRUCTOR2.md): complex spaces

If a complex space `X` contains REAL `ℓ_∞^m`'s `ρ`-uniformly for every `ρ > 1` (this is what the Maurey-Pisier theorem for
real spaces gives for a complex space without finite cotype, regarded as a real space), then it contains COMPLEX
`ℓ_∞^m`'s `ρ`-uniformly for every `ρ > 1`. So Corollary 2 holds for every `γ < 1` also over `ℂ`. -/
section ComplexCopies

/-- `X` has a family indexed by `ι` of vectors of norm `≥ 1` whose combinations with complex coefficients of modulus `≤ 1`
have norm `≤ K`. -/
def Fam (X : Type) [NormedAddCommGroup X] [NormedSpace ℂ X] (ι : Type) [Fintype ι] (K : ℝ) : Prop :=
  ∃ x : ι → X, (∀ i, 1 ≤ ‖x i‖) ∧ ∀ a : ι → ℂ, (∀ i, ‖a i‖ ≤ 1) → ‖∑ i, a i • x i‖ ≤ K

variable {X : Type} [NormedAddCommGroup X] [NormedSpace ℂ X]

lemma Fam.reindex {ι ι' : Type} [Fintype ι] [Fintype ι'] (e : ι' ≃ ι) {K : ℝ} (h : Fam X ι K) : Fam X ι' K := by
  obtain ⟨x, hx, hs⟩ := h
  refine ⟨fun i => x (e i), fun i => hx _, fun a ha => ?_⟩
  have h1 : ∑ i, a i • x (e i) = ∑ i, a (e.symm i) • x i := Fintype.sum_equiv e _ _ fun i => by simp
  rw [h1]; exact hs _ fun i => ha _

/-- James's blocking argument. -/
lemma Fam.sqrt {ι : Type} [Fintype ι] {K : ℝ} (hK : 0 < K) (h : Fam X (ι × ι) (K ^ 2)) : Fam X ι K := by
  obtain ⟨x, hx, hs⟩ := h
  by_cases hrow : ∃ i, ∀ b : ι → ℂ, (∀ j, ‖b j‖ ≤ 1) → ‖∑ j, b j • x (i, j)‖ ≤ K
  · obtain ⟨i, hi⟩ := hrow
    exact ⟨fun j => x (i, j), fun j => hx _, hi⟩
  · push Not at hrow
    choose b hb hbK using hrow
    have hn : ‖((K⁻¹ : ℝ) : ℂ)‖ = K⁻¹ := by
      rw [Complex.norm_real, Real.norm_of_nonneg (inv_pos.2 hK).le]
    refine ⟨fun i => ((K⁻¹ : ℝ) : ℂ) • ∑ j, b i j • x (i, j), fun i => ?_, fun a ha => ?_⟩
    · rw [norm_smul, hn, inv_mul_eq_div, le_div_iff₀ hK, one_mul]; exact (hbK i).le
    · have h1 : ∑ i, a i • ((K⁻¹ : ℝ) : ℂ) • ∑ j, b i j • x (i, j)
          = ((K⁻¹ : ℝ) : ℂ) • ∑ p : ι × ι, (a p.1 * b p.1 p.2) • x p := by
        rw [Fintype.sum_prod_type, Finset.smul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [smul_comm, Finset.smul_sum]
        simp only [smul_smul]
      have h2 := hs (fun p => a p.1 * b p.1 p.2) fun p => by
        rw [norm_mul]
        calc ‖a p.1‖ * ‖b p.1 p.2‖ ≤ 1 * 1 := mul_le_mul (ha _) (hb _ _) (norm_nonneg _) zero_le_one
          _ = 1 := one_mul 1
      rw [h1, norm_smul, hn, inv_mul_eq_div, div_le_iff₀ hK]
      nlinarith

lemma Fam.mono {ι : Type} [Fintype ι] {K K' : ℝ} (h : Fam X ι K) (hK : K ≤ K') : Fam X ι K' := by
  obtain ⟨x, hx, hs⟩ := h
  exact ⟨x, hx, fun a ha => (hs a ha).trans hK⟩

lemma Fam.iterate (h : ∀ n : ℕ, Fam X (Fin n) 4) :
    ∀ (k : ℕ) (K : ℝ), 0 < K → 4 ≤ K ^ (2 ^ k) → ∀ n : ℕ, Fam X (Fin n) K
  | 0, K, _, h4, n => (h n).mono (by simpa using h4)
  | k + 1, K, hK, h4, n => by
    have h1 := Fam.iterate h k (K ^ 2) (by positivity) (by rw [← pow_mul, ← pow_succ']; exact h4)
    exact Fam.sqrt hK ((h1 (n * n)).reindex finProdFinEquiv)

theorem complex_copies (h : ∀ ρ : ℝ, 1 < ρ → ContainsLinfty ℝ X ρ) : ∀ ρ : ℝ, 1 < ρ → ContainsLinfty ℂ X ρ := by
  classical
  -- crude families with constant 4
  have h4 : ∀ n : ℕ, Fam X (Fin n) 4 := fun n => by
    obtain ⟨J, hJ⟩ := h 2 (by norm_num) n
    refine ⟨fun i => (2 : ℝ) • J (Pi.single i 1), fun i => ?_, fun a ha => ?_⟩
    · have h1 := (hJ (Pi.single i 1)).1
      have h2 : ‖(Pi.single i 1 : Fin n → ℝ)‖ = 1 := by rw [Pi.norm_single, norm_one]
      rw [norm_smul, Real.norm_of_nonneg (by norm_num : (0 : ℝ) ≤ 2)]; linarith
    · have h1 : ∀ b : Fin n → ℝ, ∑ i, b i • J (Pi.single i 1) = J b := fun b => by
        conv_rhs => rw [← Finset.univ_sum_single b]
        rw [map_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← map_smul]; congr 1; ext k; by_cases hk : k = i
        · subst hk; simp
        · simp [hk]
      have h2 : ∑ i, a i • (2 : ℝ) • J (Pi.single i 1)
          = (2 : ℝ) • (J (fun i => (a i).re) + Complex.I • J (fun i => (a i).im)) := by
        rw [← h1, ← h1, Finset.smul_sum, ← Finset.sum_add_distrib, Finset.smul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [smul_comm]; congr 1
        conv_lhs => rw [← Complex.re_add_im (a i)]
        rw [add_smul, mul_comm, mul_smul, Complex.coe_smul, Complex.coe_smul]
      have h3 : ‖J (fun i => (a i).re)‖ ≤ 1 := (hJ _).2.trans
        ((pi_norm_le_iff_of_nonneg zero_le_one).2 fun i => (Complex.abs_re_le_norm _).trans (ha i))
      have h4 : ‖J (fun i => (a i).im)‖ ≤ 1 := (hJ _).2.trans
        ((pi_norm_le_iff_of_nonneg zero_le_one).2 fun i => (Complex.abs_im_le_norm _).trans (ha i))
      rw [h2, norm_smul, Real.norm_of_nonneg (by norm_num : (0 : ℝ) ≤ 2)]
      have h5 := norm_add_le (J fun i => (a i).re) (Complex.I • J fun i => (a i).im)
      rw [norm_smul, Complex.norm_I, one_mul] at h5
      linarith
  intro ρ hρ m
  -- choose `ε` with `(1 + ε) / (1 - ε) ≤ ρ`
  obtain ⟨ε, hε0, hε1, hερ⟩ : ∃ ε : ℝ, 0 < ε ∧ ε < 1 ∧ 1 + ε ≤ ρ * (1 - ε) := by
    refine ⟨(ρ - 1) / (ρ + 1), div_pos (by linarith) (by linarith), (div_lt_one (by linarith)).2 (by linarith), ?_⟩
    have : ρ + 1 ≠ 0 := by linarith
    apply le_of_eq; field_simp; ring
  obtain ⟨k, hk⟩ : ∃ k : ℕ, 4 ≤ (1 + ε) ^ (2 ^ k) := by
    obtain ⟨q, hq⟩ := exists_nat_ge (4 / ε)
    refine ⟨q, ?_⟩
    have h1 : 1 + ((2 ^ q : ℕ) : ℝ) * ε ≤ (1 + ε) ^ (2 ^ q) := one_add_mul_le_pow (by linarith) _
    have h2 : (q : ℝ) ≤ ((2 ^ q : ℕ) : ℝ) := by exact_mod_cast Nat.lt_two_pow_self.le
    have h3 : 4 ≤ (q : ℝ) * ε := by rwa [div_le_iff₀ hε0] at hq
    nlinarith
  obtain ⟨x, hx, hs⟩ := Fam.iterate h4 k (1 + ε) (by linarith) hk m
  have hup : ∀ a : Fin m → ℂ, ‖∑ i, a i • x i‖ ≤ (1 + ε) * ‖a‖ := fun a => by
    by_cases ha : ‖a‖ = 0
    · have : a = 0 := norm_eq_zero.1 ha
      subst this; simp
    · have ha0 : 0 < ‖a‖ := lt_of_le_of_ne (norm_nonneg _) (Ne.symm ha)
      have hn : ‖((‖a‖⁻¹ : ℝ) : ℂ)‖ = ‖a‖⁻¹ := by
        rw [Complex.norm_real, Real.norm_of_nonneg (inv_pos.2 ha0).le]
      have h1 := hs (fun i => ((‖a‖⁻¹ : ℝ) : ℂ) * a i) fun i => by
        rw [norm_mul, hn, inv_mul_eq_div, div_le_one ha0]; exact norm_le_pi_norm a i
      simp only [mul_smul] at h1
      rw [← Finset.smul_sum, norm_smul, hn, inv_mul_eq_div, div_le_iff₀ ha0] at h1
      exact h1
  have hlo : ∀ a : Fin m → ℂ, (1 - ε) * ‖a‖ ≤ ‖∑ i, a i • x i‖ := fun a => by
    have h1 : ∀ i, 2 * ‖a i‖ ≤ ‖∑ k, a k • x k‖ + (1 + ε) * ‖a‖ := fun i => by
      let a' : Fin m → ℂ := fun k => if k = i then a k else - a k
      have ha' : ‖a'‖ ≤ ‖a‖ := (pi_norm_le_iff_of_nonneg (norm_nonneg _)).2 fun k => by
        simp only [a']; split_ifs
        · exact norm_le_pi_norm a k
        · rw [norm_neg]; exact norm_le_pi_norm a k
      have h2 : ∑ k, a k • x k + ∑ k, a' k • x k = (2 * a i) • x i := by
        rw [← Finset.sum_add_distrib, Finset.sum_eq_single i]
        · simp only [a', ite_true]; rw [← add_smul, two_mul]
        · intro k _ hk; simp [a', hk]
        · simp
      have h3 : 2 * ‖a i‖ ≤ ‖(2 * a i) • x i‖ := by
        rw [norm_smul, norm_mul, Complex.norm_two]
        exact le_mul_of_one_le_right (by positivity) (hx i)
      calc 2 * ‖a i‖ ≤ ‖∑ k, a k • x k + ∑ k, a' k • x k‖ := by rw [h2]; exact h3
        _ ≤ ‖∑ k, a k • x k‖ + ‖∑ k, a' k • x k‖ := norm_add_le _ _
        _ ≤ ‖∑ k, a k • x k‖ + (1 + ε) * ‖a‖ :=
          add_le_add le_rfl ((hup a').trans (mul_le_mul_of_nonneg_left ha' (by linarith)))
    have h2 : ‖a‖ ≤ (‖∑ k, a k • x k‖ + (1 + ε) * ‖a‖) / 2 :=
      (pi_norm_le_iff_of_nonneg (by positivity)).2 fun i => by linarith [h1 i]
    linarith
  have hε' : ‖(((1 + ε)⁻¹ : ℝ) : ℂ)‖ = (1 + ε)⁻¹ := by
    rw [Complex.norm_real, Real.norm_of_nonneg (by positivity)]
  refine ⟨(((1 + ε)⁻¹ : ℝ) : ℂ) • Fintype.linearCombination ℂ x, fun a => ?_⟩
  rw [LinearMap.smul_apply, Fintype.linearCombination_apply, norm_smul, hε']
  constructor
  · have h1 := hlo a
    have h2 : 0 < 1 + ε := by linarith
    have h3 : (1 + ε) * ‖a‖ ≤ ρ * ‖∑ i, a i • x i‖ := by
      calc (1 + ε) * ‖a‖ ≤ ρ * (1 - ε) * ‖a‖ := mul_le_mul_of_nonneg_right hερ (norm_nonneg _)
        _ = ρ * ((1 - ε) * ‖a‖) := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_left h1 (by linarith)
    calc ‖a‖ = (1 + ε)⁻¹ * ((1 + ε) * ‖a‖) := by field_simp
      _ ≤ (1 + ε)⁻¹ * (ρ * ‖∑ i, a i • x i‖) := mul_le_mul_of_nonneg_left h3 (by positivity)
      _ = ρ * ((1 + ε)⁻¹ * ‖∑ i, a i • x i‖) := by ring
  · rw [inv_mul_le_iff₀ (by linarith)]; exact hup a

/-- Corollary 2(i) for complex spaces and all `γ < 1`, given real copies of `ℓ_∞^m`. -/
theorem corollary2_complex (h : ∀ ρ : ℝ, 1 < ρ → ContainsLinfty ℝ X ρ) {γ β : ℝ} (h0 : 0 < γ) (h1 : γ < 1)
    (hβ : 0 < β) {M : ℕ} (hM : 0 < M) :
    ∃ (n : ℕ) (y : Fin n → X), (∀ i, ‖y i‖ = 1) ∧ RS ℂ γ y ∧
      ∀ c : Fin n → Fin M, ∃ (j : Fin M) (l : Fin n → ℂ),
        ‖∑ i with c i = j, l i • y i‖ < β * ∑ i with c i = j, ‖l i‖ := by
  have h2 : 1 < (1 + γ⁻¹) / 2 := by
    have := (one_lt_inv₀ h0).2 h1; linarith
  refine corollary2 h2.le (complex_copies h _ h2) h0 ?_ hβ hM
  have : γ * ((1 + γ⁻¹) / 2) = (γ + 1) / 2 := by field_simp
  rw [this]; linarith

end ComplexCopies

end BL105

#print axioms BL105.tree_system
#print axioms BL105.not_strongElton
#print axioms BL105.corollary2
#print axioms BL105.strongElton_one
#print axioms BL105.complex_copies
#print axioms BL105.corollary2_complex
