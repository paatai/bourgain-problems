import Mathlib

/-! Rational data used to prove the short arc conjecture. -/
noncomputable section
namespace ShortArc.Rational
open MvPolynomial

/-- Rational numbers in (0,1) with a common denominator. The product
x(1-x) is a square and x is close to zero in the real metric. -/
structure Sample (m : ℕ) (η : ℝ) where
  L : ℤ
  pos : 0 < L
  x : Fin m → ℚ
  r : Fin m → ℚ
  xpos : ∀ i, 0 < (x i : ℝ)
  xlt : ∀ i, (x i : ℝ) < 1
  denom : ∀ i, IsIntegral ℤ (x i * (L : ℚ))
  square : ∀ i, x i * (1 - x i) = (r i)^2
  close : ∀ i, η * Real.log L ≤ (Real.log (1 - (x i : ℝ)) - Real.log (x i : ℝ)) / 2

def Sample.H {m : ℕ} {η : ℝ} (s : Sample m η) := Real.log s.L

/-- A fixed algebraic hypersurface contains all samples of sufficiently
large denominator. -/
def Obstruction (m : ℕ) (η : ℝ) : Prop :=
  ∃ (P : MvPolynomial (Fin m) ℚ) (B : ℝ), P ≠ 0 ∧
    ∀ s : Sample m η, B ≤ s.H → eval s.x P = 0

def RationalBound : Prop := ∀ m : ℕ, 0 < m → ∀ η : ℝ, 1 < m * η → Obstruction m η

end ShortArc.Rational
