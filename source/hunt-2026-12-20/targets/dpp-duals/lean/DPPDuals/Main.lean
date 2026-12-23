import DPPDuals.Sum
import DPPDuals.Duals

/-!
# Theorem 1 and the negative answer to Remark 4

The statements `Theorem1` and `NegativeAnswer` are in `Statement.lean`; tests of the definitions and the
comparison with the sheet are in `Sanity.lean`; complex scalars are in `Complex.lean`.

Where to find the steps of `CONSTRUCTOR.md`:

| `CONSTRUCTOR.md` | here |
|---|---|
| (0.2), the spaces `X_L`, Theorem 1 | `Statement.lean`: `V`, `X`, `Theorem1` |
| 1.1, 1.2 | `Statement.lean`: `V_add_le`, `V_smul`; `Tree.lean`: `V_mono`, `norm_level` |
| Lemma 1 | `Duals.lean`: `exists_comb`, `sum_leaves_le` |
| Lemma 2 | `Duals.lean`: `sum_atoms_le` |
| criterion (3.2) | `Weak.lean`: `weaklyNull_of_avg` |
| Proposition 3 | `Duals.lean`: `not_dunfordPettis_duals` |
| Lemma 4, Lemma 5 | `Tree.lean`: `lemma4_general`, `lemma4`, `lemma5` |
| Fact A | `Weak.lean`: `factA`; `Big.lean`: `factA'` |
| Lemma 6, Lemma 8 | `Theta.lean`: `lemma6`, `lemma8` |
| Lemma 7, Fact B | `Big.lean`: `lemma7`, `lemmaB` |
| 5.5, inequalities for one tree | `Step.lean`: `Kf_norm_le`, `small_norm_le`, `riesz_step`, `mf_close` |
| 5.5, the induction step | `Sum.lean`: `step` |
| 5.6, Theorem 9 for `L_n → ∞` | `Sum.lean`: `no_counterexample`, `dunfordPettis_sum` |

Differences between the two proofs:
* There is no control measure `ν`. Lemma 7 is replaced by a statement about ultrafilters: if the
  functionals `φ_k` are weakly null and `φ_k` has mass more than `γ` on the set `N_k` of coordinates for
  every `k`, then some ultrafilter contains `N_k` for infinitely many `k`.
* Grothendieck's theorem (Fact B) is not quoted. The operator `K` is a finite sum of operators of the
  form `x ↦ (T_n(x_n) b_n)_n` with functionals `T_n`; for such an operator the claim is `lemmaB`.
* Theorem 9 is proved for `L_n → ∞` only, which is all that Theorem 1 needs.
* Lemma 1 is proved by a direct induction over the tree, without combs. Lemma 2 is proved by counting
  the pairs of leaves with the same first `m` digits. The vectors and functionals of Proposition 3 are
  written down in the sum of all the duals at once, without passing to complemented subspaces.
-/

open Filter

namespace DPPDuals

/-- **Theorem 1.** The `ℓ_∞`-sum of the finite-dimensional spaces `X_1, X_2, ...` has the
Dunford-Pettis property and the `ℓ_∞`-sum of their duals does not have it. -/
theorem theorem1 : Theorem1 :=
  ⟨dunfordPettis_sum (fun n => n + 1) (tendsto_add_atTop_nat 1), not_dunfordPettis_duals⟩

/-- The answer to the question in Section 4, Remark 4 of Bourgain's paper is no. -/
theorem negativeAnswer : NegativeAnswer := negativeAnswer_of_theorem1 theorem1

end DPPDuals

#print axioms DPPDuals.theorem1
#print axioms DPPDuals.negativeAnswer
