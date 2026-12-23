import ChordData
import OAI.NumberTheory.Vojta.Geometry.Boundary.ChartBounds

/-! Local comparison for the two choices of coordinate x and x-1.
An even valuation difference pays the prime charge. If the valuations
are equal, the only possible charge is at a divisor of the denominator. -/

noncomputable section
namespace ShortArc.Rational
open OAI.NumberTheory.Transcendence.Arith
open OAI.NumberTheory.Transcendence.Arith.Gauge hiding height
open OAI.NumberTheory.Vojta.Geometry.Boundary
open Finset

abbrev Chart (m : ℕ) := Fin m → Bool
variable {m : ℕ} {η : ℝ} (s : Sample m η)

def out (a : Chart m) (i : Fin m) (s : Sample m η) : ℚ :=
  if a i then s.x i - 1 else s.x i

def jacVal (a : Chart m) (s : Sample m η) := ∏ i, (out a i s)⁻¹

lemma x_ne (i : Fin m) : s.x i ≠ 0 := by
  exact_mod_cast (s.xpos i).ne'

lemma x_ne_one (i : Fin m) : s.x i ≠ 1 := by
  exact_mod_cast (s.xlt i).ne

lemma r_ne (i : Fin m) : s.r i ≠ 0 := by
  have hh := mul_ne_zero (x_ne s i) (sub_ne_zero.mpr (x_ne_one s i).symm)
  rw [s.square i] at hh
  exact fun h ↦ hh (by rw [h]; norm_num)

lemma out_ne (a : Chart m) (i : Fin m) : out a i s ≠ 0 := by
  unfold out
  split
  · exact sub_ne_zero.mpr (x_ne_one s i)
  · exact x_ne s i

lemma L_ne : (s.L : ℚ) ≠ 0 := by exact_mod_cast s.pos.ne'

lemma log_arch (v : NumberField.InfinitePlace ℚ) (q : ℚ) :
    logv (.inf v) q = Real.log |(q : ℝ)| := by
  have h : v q = ‖q‖ := by simpa only [Rat.cast_id] using v.map_ratCast q
  change Real.log (v q) = _
  rw [h, ← Rat.norm_cast_real, Real.norm_eq_abs]

lemma L_arch (v : NumberField.InfinitePlace ℚ) : logv (.inf v) s.L = s.H := by
  rw [logv_intCast, abs_of_pos (by exact_mod_cast s.pos)]
  rfl

lemma L_fin (v : FinPlace ℚ) : logv (.fin v) s.L ≤ 0 :=
  (isIntegral_iff _).mp (isIntegral_intCast _) v

lemma coord_fin (v : FinPlace ℚ) (a : Chart m) (i : Fin m) :
    logv (.fin v) (out a i s) + logv (.fin v) s.L ≤ 0 := by
  rw [← logv_mul _ (out_ne s a i) (L_ne s)]
  apply (isIntegral_iff _).mp
  unfold out
  split
  · rw [sub_mul, one_mul]
    exact (s.denom i).sub (isIntegral_intCast _)
  · exact s.denom i

lemma height_le (a : Chart m) (i : Fin m) : height (out a i s) ≤ s.H := by
  have hh : HasMean (fun w : Place ℚ ↦ arch w s.H - logv w s.L) s.H := by
    simpa using (hasMean_arch s.H).sub (hasMean_logv (s.L : ℚ))
  apply (hasMean_pos_logv _).le hh
  intro w
  cases w with
  | inf v =>
    simp only [arch, isArch_place, Place.isInf_inf, ite_true, L_arch, sub_self]
    apply max_le _ le_rfl
    rw [log_arch]
    apply Real.log_nonpos (abs_nonneg _)
    have h := s.xpos i
    have h' := s.xlt i
    unfold out
    split <;> push_cast <;> rw [abs_le] <;> constructor <;> linarith
  | fin v =>
    simp only [arch, isArch_place, Place.not_isInf_fin, ite_false, zero_sub]
    exact max_le (by linarith [coord_fin s v a i]) (neg_nonneg.mpr (L_fin s v))

lemma log_square (w : Place ℚ) (i : Fin m) :
    logv w (s.x i) + logv w (s.x i - 1) = 2 * logv w (s.r i) := by
  have hh := logv_mul w (x_ne s i) (sub_ne_zero.mpr (x_ne_one s i).symm)
  rw [s.square, sq, logv_mul _ (r_ne s i) (r_ne s i)] at hh
  have he : logv w (1 - s.x i) = logv w (s.x i - 1) := by
    rw [← neg_sub, logv, map_neg_eq_map, logv]
  rw [he] at hh
  linarith

def fee (s : Sample m η) (a : Chart m) (w : Place ℚ) :=
  logv w (jacVal a s) - charge w (fun i ↦ out a i s)

lemma log_jac (a : Chart m) (w : Place ℚ) :
    logv w (jacVal a s) = -∑ i, logv w (out a i s) := by
  unfold jacVal
  rw [logv_prod _ _ (fun i ↦ inv_ne_zero (out_ne s a i))]
  simp only [logv, map_inv₀, Real.log_inv, sum_neg_distrib]

def best (s : Sample m η) (v : FinPlace ℚ) : Chart m :=
  fun i ↦ decide (logv (.fin v) (s.x i - 1) < logv (.fin v) (s.x i))

lemma best_le (v : FinPlace ℚ) (i : Fin m) :
    logv (.fin v) (out (best s v) i s) ≤ logv (.fin v) (s.x i) ∧
    logv (.fin v) (out (best s v) i s) ≤ logv (.fin v) (s.x i - 1) := by
  simp only [out, best, decide_eq_true_eq]
  split <;> constructor <;> first | exact le_rfl | linarith

def credit (s : Sample m η) (v : FinPlace ℚ) (i : Fin m) :=
  logv (.fin v) (s.r i) - logv (.fin v) (out (best s v) i s)

lemma credit_nonneg (v : FinPlace ℚ) (i : Fin m) : 0 ≤ credit s v i := by
  unfold credit
  obtain ⟨h,h'⟩ := best_le s v i
  linarith [log_square s (.fin v) i]

lemma log_step (v : FinPlace ℚ) (x y : ℚ)
    (h : logv (.fin v) x < logv (.fin v) y) :
    step v ≤ logv (.fin v) y - logv (.fin v) x := by
  rw [logv_fin, logv_fin] at h ⊢
  have ho : ord v y < ord v x :=
    Int.cast_lt.mp ((mul_lt_mul_iff_left₀ (step_pos v)).mp (neg_lt_neg_iff.mp h))
  have he : (ord v y : ℝ) + 1 ≤ ord v x := by exact_mod_cast (show ord v y+1 ≤ ord v x by omega)
  nlinarith [mul_le_mul_of_nonneg_right he (step_pos v).le]

lemma neutral (v : FinPlace ℚ) (i : Fin m) (hL : logv (.fin v) s.L = 0)
    (hc : credit s v i = 0) : v.abv (out (best s v) i s) = 1 := by
  let y := out (best s v) i s
  obtain ⟨hl,hr⟩ := best_le s v i
  have he := log_square s (.fin v) i
  unfold credit at hc
  have ha : logv (.fin v) (s.x i) = logv (.fin v) y := by unfold y; linarith
  have hb : logv (.fin v) (s.x i - 1) = logv (.fin v) y := by unfold y; linarith
  have hpos := v.abv.pos (out_ne s (best s v) i)
  have heq (q : ℚ) (hq : q ≠ 0) (hh : logv (.fin v) q = logv (.fin v) y) :
      v.abv q = v.abv y :=
    Real.strictMonoOn_log.injOn (v.abv.pos hq) hpos hh
  have hmax : 1 ≤ max (v.abv (s.x i)) (v.abv (s.x i - 1)) := by
    have hh := v.isNonarchimedean (s.x i) (-(s.x i - 1))
    rw [show s.x i + -(s.x i - 1) = 1 by ring, map_one, map_neg_eq_map] at hh
    exact hh
  rw [heq _ (x_ne s i) ha, heq _ (sub_ne_zero.mpr (x_ne_one s i)) hb, max_self] at hmax
  refine le_antisymm ?_ hmax
  apply (Real.log_nonpos_iff hpos.le).mp
  change logv (.fin v) (out (best s v) i s) ≤ 0
  linarith [coord_fin s v (best s v) i]

lemma finite_cost (v : FinPlace ℚ) :
    charge (.fin v) (fun i ↦ out (best s v) i s) + logv (.fin v) s.L ≤
      ∑ i, credit s v i := by
  have hL := L_fin s v
  have hsum : 0 ≤ ∑ i, credit s v i := sum_nonneg fun i _ ↦ credit_nonneg s v i
  have hcost : charge (.fin v) (fun i ↦ out (best s v) i s) ≤ step v := by
    rw [charge]
    split
    · exact (step_pos v).le
    · exact le_rfl
  rcases hL.eq_or_lt with h | h
  · by_cases he : ∀ i, credit s v i = 0
    · rw [charge, ite_eq_left (fun i ↦ neutral s v i h (he i)), h, add_zero]
      exact hsum
    push Not at he
    obtain ⟨i, hi⟩ := he
    have hh := lt_of_le_of_ne (credit_nonneg s v i) (Ne.symm hi)
    have hc : step v ≤ credit s v i := log_step v _ _ (sub_pos.mp hh)
    exact (add_le_of_nonpos_right hL).trans ((hcost.trans hc).trans
      (single_le_sum (f := credit s v) (fun j _ ↦ credit_nonneg s v j) (mem_univ i)))
  · have he : logv (.fin v) (1 : ℚ) = 0 := by simp [logv]
    have hh := log_step v (s.L : ℚ) 1 (h.trans_eq he.symm)
    linarith

lemma place_choice (w : Place ℚ) : ∃ a : Chart m,
    arch w (((m : ℝ) * η - 1) * s.H) ≤
      fee s a w + (∑ i, logv w (s.r i)) - logv w s.L := by
  cases w with
  | fin v =>
    refine ⟨best s v, ?_⟩
    simp only [arch, isArch_place, Place.not_isInf_fin, ite_false, fee, log_jac]
    have hh := finite_cost s v
    unfold credit at hh
    rw [sum_sub_distrib] at hh
    linarith
  | inf v =>
    let a : Chart m := fun _ ↦ false
    refine ⟨a, ?_⟩
    simp only [arch, isArch_place, Place.isInf_inf, ite_true, fee, log_jac, charge,
      L_arch, a, out, Bool.false_eq_true, ite_false]
    have one (i : Fin m) : η * s.H ≤ logv (.inf v) (s.r i) - logv (.inf v) (s.x i) := by
      have hh := log_square s (.inf v) i
      rw [log_arch v (s.x i), log_arch v (s.x i - 1), Rat.cast_sub, Rat.cast_one,
        abs_of_neg (sub_neg.mpr (s.xlt i)), neg_sub, abs_of_pos (s.xpos i)] at hh
      rw [log_arch v (s.x i), abs_of_pos (s.xpos i)]
      unfold Sample.H
      linarith [s.close i]
    have hsum := sum_le_sum (s := univ) (fun i _ ↦ one i)
    rw [sum_sub_distrib, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at hsum
    linarith

theorem lower : ∃ c : Place ℚ → Chart m,
    ((m : ℝ) * η - 1) * s.H ≤ mean (fun w ↦ fee s (c w) w) := by
  choose c hc using place_choice s
  have hlight : Light (fun w ↦ fee s (c w) w) :=
    light_choice c fun a ↦ (hasMean_logv (jacVal a s)).light.sub
      (light_charge (y := fun i ↦ out a i s) (out_ne s a))
  have hr : HasMean (fun w ↦ ∑ i, logv w (s.r i)) 0 := by
    simpa using hasMean_sum (s := univ) (m := fun _ ↦ 0)
      (f := fun i w ↦ logv w (s.r i)) (fun i _ ↦ hasMean_logv (s.r i))
  refine ⟨c, ?_⟩
  have hh := (hasMean_arch (((m : ℝ) * η - 1) * s.H)).le
    ((hlight.hasMean.add hr).sub (hasMean_logv (s.L : ℚ))) hc
  simpa only [add_zero, sub_zero] using hh

end ShortArc.Rational
