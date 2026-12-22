# P014 in Lean 4: the Dunford-Pettis property does not pass to the ℓ_∞-sum of the duals

J. Bourgain, On the Dunford-Pettis property, Proc. AMS 81 (1981), 265-272, Section 4, Remark 4. State of 22 December 2026.
Written by an AI worker, not reviewed by a human.

**Result.** Theorem 1 of `../CONSTRUCTOR.md` and the negative answer to the question are proved completely: `theorem1` and
`negativeAnswer` in `DPPDuals/Main.lean` (real scalars), `theorem1C` and `negativeAnswerC` in `DPPDuals/Complex.lean` (complex
scalars). There is no `sorry`. The axioms are the three standard ones: `propext`, `Classical.choice`, `Quot.sound`.

**How to build.** On this machine: `./build.sh` (compiles everything in the right order and prints the axioms) or `./verify.sh`
(the same from scratch, then two more checks, see below; output in `verify.log`). Both use only the Mathlib build that is already
here (`env.sh`) and 2 threads; allow 5 to 10 minutes. On another machine: `lake exe cache get && lake build` (Lean 4.36.0, Mathlib
commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842, see `lean-toolchain` and `lakefile.toml`).

**Checks.** `leanchecker` replays every file in the Lean kernel. `nanoda`, an independent type checker, accepts the four theorems with
all 39013 declarations on which they depend, with no other axiom than the three above.


## Comparison with the sheet `problems/p014-l-x-n-dpp-l-x-n-dpp/problem.tex`

A reader has to compare only `Statement.lean` (216 lines, half of them the proof that the norm is a norm) and, for complex scalars,
`StatementComplex.lean`. The facts in the third column are proved in `Sanity.lean`.

| Sheet | Lean | Agreement |
|---|---|---|
| "A Banach space X has the Dunford-Pettis property (DPP) if lim x_n^*(x_n) = 0 for all weakly null sequences (x_n) in X and (x_n^*) in X^*" | `DunfordPettis E`: `φ i (x i) → 0` whenever `WeaklyNull x` and `WeaklyNull φ`, with `φ i : E →L[ℝ] ℝ` | The same. `WeaklyNull` is convergence to 0 in Mathlib's weak topology; for the functionals this is the weak topology of X^*, tested with X^**. The two sums are complete. ℝ has the property, ℓ_2 does not. |
| "⊕_∞X_n is the ℓ^∞-sum: all bounded sequences (x_n) with x_n ∈ X_n, with the supremum norm" | `lp E ∞` | The same: the members are the families with bounded norms, and the norm is the supremum. |
| "For L ≥ 1 let X_L be the space of real functions f on {0,1}^L, of dimension 2^L" | `X L`, the functions `(Fin L → Bool) → ℝ`; the sum is over `X (n + 1)`, n = 0, 1, 2, ... | The same, with L = n + 1 and `false` = 0, `true` = 1. The dimension is 2^L. |
| "with the norm ‖f‖ = V_∅(f). Here V_t(f) = \|f(t)\| for t ∈ {0,1}^L, and for 0-1 sequences s of length \|s\| < L: V_s(f) = (V_{s0}(f) + V_{s1}(f))/2 + \|V_{s0}(f) − V_{s1}(f)\| / (8(\|s\|+1))" | `‖f‖ = V f L []`, where `V f d s` is V_s(f) for a node s that is d levels above the leaves: `V f 0 s = \|f s\|`, `V f (d+1) s = (V_{s0} + V_{s1})/2 + η (\|s\|+1) * \|V_{s0} − V_{s1}\| / 2`, `η l = 1/(4l)` | The same, because η_{\|s\|+1}/2 = 1/(8(\|s\|+1)). `norm_eq_sheet`: if numbers W(s), \|s\| ≤ L, satisfy the two equations of the sheet literally, then ‖f‖ = W(∅). `sheetEquations_V`: such numbers exist. X_1 and X_2 are also written out. |
| "Then ⊕_∞X_L has the Dunford-Pettis property and ⊕_∞X_L^* does not have it." | `Theorem1`: `DunfordPettis (lp (fun n => X (n+1)) ∞) ∧ ¬ DunfordPettis (lp (fun n => X (n+1) →L[ℝ] ℝ) ∞)` | The same. X_L^* carries the dual norm. |
| "The same is true for complex scalars" | `Theorem1C`, with `XC L` = all complex functions on {0,1}^L and ‖f‖ = V_∅(\|f\|) | The same. |
| Question: "Let (X_n) be a sequence of finite dimensional Banach spaces such that ⊕_∞X_n has the Dunford-Pettis property. Does ⊕_∞X_n^* then have the Dunford-Pettis property?" "The answer is no." | `NegativeAnswer`: it is not true that for all sequences `E n` of finite dimensional real normed spaces `DunfordPettis (lp E ∞)` implies `DunfordPettis (lp (fun n => E n →L[ℝ] ℝ) ∞)`. `NegativeAnswerC`: the same for complex spaces. | The same. |

No difference was found.


## Files

| File in `DPPDuals/` | Content |
|---|---|
| `Statement.lean`, `StatementComplex.lean` | definitions and statements |
| `Sanity.lean` | tests of the definitions, comparison with the sheet; not used in the proofs |
| `Weak.lean`, `Tree.lean`, `Big.lean`, `Theta.lean`, `Step.lean`, `Sum.lean` | the sum of the X_L has the property (`dunfordPettis_sum`) |
| `Duals.lean` | the sum of the duals fails it (`not_dunfordPettis_duals`) |
| `Main.lean` | Theorem 1 and the negative answer; table of the steps of CONSTRUCTOR.md; differences between the two proofs |
| `Complex.lean` | complex scalars, deduced from the real case |

**Not formalized:** Theorem 9 for sequences (L_n) that do not tend to infinity (Theorem 1 does not need it), and the remarks in Sections 6
and 7 of `CONSTRUCTOR.md` other than 6.1.
