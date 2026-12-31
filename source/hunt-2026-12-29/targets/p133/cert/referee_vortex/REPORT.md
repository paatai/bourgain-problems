# Referee report: CERT_VORTEX.md (vortex states, m = 0,...,4)

*This report and the text that it checks were written by AI agents (Grok Bot using Grok Build). No human has checked them.*

30 December 2026.

## Verdict

**Correct after minor changes.** I found no gap in the proof and no error in the data, in the programs or in the numerical results. The theorem of
Section 0 holds as stated. The changes below concern two comments, one sentence (or one added assertion) and two clarifications. None of them
changes a number.

The verdict covers these versions in `~/work/p133/cert/` (sha256, first 16 digits):

| file | sha256 (first 16) |
|---|---|
| CERT_VORTEX.md | `8c2970d6431957cd` |
| certificate_vortex.json | `53209b51195b3215` |
| verify_vortex_arb.py | `60cce5ad337b1627` |
| verify_vortex_int.py | `11bb28a64dce3d95` |
| out_vortex_arb.txt | `d034031bd90783c4` |
| out_vortex_int.txt | `590f797592991db3` |

Three files changed while I was working. My first copies (05:07) are in `copies/`, the versions above in `current/`. The check of the difference is in
Section 3.

## 1. Corrections, sorted by severity

There is nothing in the classes "wrong" or "gap".

**Minor, should be corrected**

1. *Section 0, "Each of the two programs alone proves the theorem", and κ > 1 - 10^{-20} in item 1.* This number needs R_m(r_1) < 10^{-10}. Neither program
   asserts this; both assert only R(r_1) < 1. Section 6 refers to "the output", but only the first program prints R(r_1). So for this one number the sentence is
   not literally true for the second program. The inequality itself is true: I checked it with both programs (`kappa_check.py`; upper bounds 2.70e-11, 1.95e-11,
   9.74e-12, 3.57e-11, 1.69e-11 for m = 0,...,4).
   *Correction:* add one assertion after step (A) in each `verify_state`:
   `assert U*10**10 < ONE` in `verify_vortex_int.py`, `assert u < arb(fmpq(1, 10**10))` in `verify_vortex_arb.py`.
   Or, without a change of the programs, write in Section 6: "R(r_1) < 10^{-10}, see the output of the first program", and in Section 0: "Each of the two programs
   alone proves the theorem (the numerical bound for κ is read from the output of the first one)".

2. *`verify_vortex_arb.py`, two comments with old equation numbers.* Line 72: "condition (6)" must be "condition (8)" (hypothesis of Lemma 3). Line 83:
   "condition (8)" must be "condition (10)" (hypothesis of Lemma 4). In the present text (6) is the inequality (rR')' ≥ κ²rR and (8) belongs to Lemma 3, so
   the comments point to the wrong formulas. The conditions in the code are the right ones.

**Clarity, recommended**

3. *Section 0, items 3 and 4.* The ratio intervals (width 1e-18 to 1e-17) do not follow from the mass intervals of item 3: their quotients have width 7e-17 to
   3e-16. A reader who divides the intervals cannot reproduce item 4.
   *Correction:* add the sentence which is already in `CERT.md`: "The ratio intervals are computed from the unrounded enclosures of the masses, see Section 8."

4. *Uniqueness on short intervals.* Lemma 1 states uniqueness for solutions on [0,∞). The proofs of Lemma 3 ("V = v_α by uniqueness", on [0,q^{-1/2})) and of Lemma 4
   (on [ρ,ρ+1/q)) use it on a bounded interval. The proof of Lemma 1 gives this, the statement does not say it.
   *Correction:* add to Lemma 1: "The same proof gives uniqueness on every interval [0,ρ)."

## 2. Answers to the questions

**(1) Lemmas 1 and 2: correct.**
Lemma 1: the integral equation (3), the constant r²/(4(m+1)), the contraction, the step "every solution lies in X", the inequality for E' and the bound R² + R'² ≤ 2 + 3E,
(a), (b), (c) are right. There is no circle between Lemma 1(c) and Lemma 3.
Lemma 2, in particular your question: **there is no gap in the argument that Z and N are open and that α_- ∈ N, α_+ ∈ Z.**
- T(α) is well defined by (A). At T < ∞ exactly one of R, R' vanishes (Lemma 1(b); α > 0). So J is the disjoint union of Z, N, D.
- Z open: R' < 0 holds on the closed interval [r_1,T] (also at T), hence on [r_1,T+ε]. For α near α_0, R_α(r_1) > 0 by (A) and R_α(T+ε) < 0, so there is a first zero of
  R_α, with R_α' < 0 up to it and at it.
- N open: this needs R(T) < 1, which follows from R(r_1) < 1 and R' < 0. Then R''(T) > 0. For α near α_0, R_α'(r_1) < 0 by (A) and R_α'(T+ε) > 0.
- Step 3: (B) gives a first zero of R' with R > 0 up to it, (C) a first zero of R with R' < 0 up to it. The condition R' < 0 in (C) is really needed, as the remark says,
  and both programs check it on every step.
- Step 5 is right. Step 6: (rz')' = κ²rz - κz, so z is a supersolution and the first-order term has the good sign: (rg')' - κ²rg ≥ +κz > 0. The maximum argument is right (g(r_1) = 0,
  g → 0). (5) and the Schwartz property (Step 7) are right.

**(2) Lemmas 3, 4, 5 and the integer formulas: correct.** I derived all formulas again by hand: recurrences, conditions (8) and (10), all six remainders, positivity for x < 1/2,
(11), (12), the bound L, the a priori argument with η, the factor (s/(s+1))^{2m+1}, S, g_n, D_n, d, T_n, mass, the doubling of h. In addition `identities.py` checks in exact rational
arithmetic, on random steps of the program: the identities for D_n, T_n and the mass sum, and the rounding directions of d, L, μ, G and of the values at τ = 1; also that the recurrence
(9) and the one of Lemma 3 make the residual of the differential equation vanish exactly.

**(3) Programs: they verify what Section 6 says, for the right quantities.**
- (A) uses the whole interval of α in both programs; (B) and (C) use the end points. R > 0 on (0,r_1] is covered without a hole, including the first step.
- Rounding: balls and `.upper()`, `abs_upper()`, `union` and comparisons of python-flint behave as needed (`consistency.py`); all floors and ceilings of the second program have the right
  direction. The units (2^-F, ONE, `unit`, PI_DEN*ONE) are right; PI_LO/PI_DEN < π < (PI_LO+1)/PI_DEN is right.
- The tail is added only to the upper end, with R(r_1) from (A). The bound U²(r_1/2+1/4)/(1-U²) of the second program is right.
- Text, JSON and outputs agree in n_m, r_1, all mass and ratio intervals. All printed enclosures lie strictly inside the intervals of Section 0. 15 - ratio > 0.000788999.
- Section 8 is identical with the two output files. Both programs, run again, give the same output except for the times. `python3 -O` is refused.

**(4) Independent checks.**
- *Not rigorous*, `numeric_gbs.py`: Gragg-Bulirsch-Stoer extrapolation, 100 digits, no Taylor steps, for m = 0,...,4 with α = midpoint. R(r_1), R'(r_1) and the mass integral lie in the printed
  balls. For α_- and α_+ the values R'(r_-) and R(r_+) agree with the output to all printed digits (e.g. m = 4: 4.64546e-26 and -2.04819e-26), R > 0 up to r_- and R' < 0 up to r_+
  at all grid points. The identity ∫R²r dr = ½∫R⁴r dr holds up to the boundary terms at r_1.
- *Rigorous*, `third_log.py`, for **all** m = 0,...,4: other variable (x = ln r; unknowns R, rR', r²; no 1/r), other method (a priori box of Moore-Picard type, remainder = Taylor coefficient on
  the box; neither Lemma 4 nor Lemma 5), own integer midpoint-radius arithmetic, own start at r = 0, own π. It proves (A), (B), (C) for the same n_m, with r_1 replaced by the first grid point
  after r_1. All masses and ratios lie inside the claimed intervals and meet the enclosures of both programs:

| m | mass (third verification) | ratio to m = 0 (third verification) |
|---|---|---|
| 0 | [11.70089652455965387861, 11.70089652455965387866] | |
| 1 | [48.29834985616844543459, 48.29834985616844543463] | [4.12774779734120272181, 4.12774779734120272184] |
| 2 | [89.75207171196443443316, 89.75207171196443443317] | [7.67052947811126142212, 7.67052947811126142216] |
| 3 | [132.42338296378647015449, 132.42338296378647015460] | [11.31737065496099072854, 11.31737065496099072861] |
| 4 | [175.50421586763006483848, 175.50421586763006483852] | [14.99921100056347256910, 14.99921100056347256917] |

**(5) Mutation tests** (`mutate.py`, on copies in memory).
- n_m + 1 and n_m - 1: rejected by both programs for all m (20 of 20).
- 15 wrong formulas in the first program, for m = 1 and m = 4 (signs and factors in (9) and in Lemma 3, wrong or missing m² term, wrong index m in the cube, wrong mass weights): 29 of 30 runs
  rejected. The one accepted run is "m² replaced by m" for m = 1, which is no change.
- 10 wrong formulas in the second program, for m = 1 and m = 4 (defect, 2m+1, sign and power of r in the cube, doubling of h, mass weights): 20 of 20 rejected.
- What such tests cannot see: a missing tail or missing remainder terms do not change the result visibly (these runs are accepted). So I tested the bounds separately (`containment.py`):
  single steps of very low order with random data against accurate references. Lemma 3, 4: 0 violations in 150 trials; Lemma 5: 0 in 200. When the bounds are weakened on purpose, violations
  do appear for Lemma 4 and Lemma 5. For Lemma 3 this control is without power (the bound has a margin of a factor > 50 there); this bound was checked by hand.

## 3. The changes after 05:07

The difference between `copies/` and `current/` is exactly what was announced, nothing else.

- *`verify_vortex_int.py`, helper `inside(low, high, claim)` with pairs (numerator, denominator).* `a*low[1] < low[0]*ka` is a/ka < low[0]/low[1], and `high[0]*kb < b*high[1]` is
  high[0]/high[1] < b/kb. Both directions are right, since all denominators are positive.
  Mass: ends lo/(PI_DEN\*ONE) and hi/(PI_DEN\*ONE), right. Ratio: lower end M[m][0]/M[0][1] (lower mass by upper mass of m = 0), upper end M[m][1]/M[0][0], right; M[·][1] contains the tail.
  The new check is equivalent to the old one. Test (`inside_test.py`): 200000 random and boundary cases against exact fractions without a difference; the real values are accepted; for
  each ratio, four wrong claims (shifted, or cutting the enclosure) are rejected.
- The program was run again: same output except for the time. The mutation tests of the second program were repeated with this version: same result (30 of 30 rejected).
- `CERT_VORTEX.md`: the file `scratch/out_neg_vortex.txt` exists and has 20 lines, all "rejected", as Section 6 says. That run was started before 05:08, so with the old `inside`. This does
  not matter: the rejections happen in `integrate`, before `inside` is called, and I repeated the ±1 tests with the current version. The time "28 s" agrees with the output (27.8 s).
- `out_vortex_int.txt`: only the time in the last line.

## 4. Limits of this report

- Kwong's uniqueness theorem is used as cited (only for the name Q, as Section 7 says). I did not read the paper again.
- `third_log.py` depends on my own code and on the integers of Python; `numeric_gbs.py` is not a proof.
- I did not check the uniqueness of the positive decaying solution for m ≥ 1. The text does not claim it.

## 5. What I ran

Python 3.12.3, python-flint 0.9.0, FLINT 3.6.0 (as stated in the text), at most 3 cores. Nothing outside `referee_vortex/` was changed.

| script | output | purpose |
|---|---|---|
| the two programs (copies) | `rerun/`, `rerun_current/` | same output as the files under review |
| `consistency.py` | `out_consistency.txt`, `out_consistency_current.txt` | text = JSON = output, π, `-O`, python-flint semantics |
| `identities.py` | `out_identities.txt` | exact identities for the integer formulas and the recurrences |
| `numeric_gbs.py m` | `out_numeric_m.txt` | independent numerical integration |
| `third_log.py m`, `summary_third.py` | `out_third_m.txt`, `out_summary_third.txt` | third rigorous verification |
| `third_log.py m offset shift` | `out_third_negative.txt` | it rejects n_4 + 1, n_4 - 1 and m² + 1 (m = 1, 4) |
| `mutate.py arb`, `mutate.py int` | `out_mutations_*.txt` | mutation tests |
| `containment.py` | `out_containment.txt` | test of the error bounds with low order |
| `inside_test.py` | `out_inside_test.txt` | the changed helper |
| `kappa_check.py` | `out_kappa.txt` | R(r_1) < 10^{-10} in both programs |

`copies/` has the versions of 05:07. The scripts read `copies/`; for the current versions they were run in `check_current/`, where `copies` is a link to `current/`. With the current versions I
ran `consistency.py`, `identities.py`, `inside_test.py`, `mutate.py int` and (directly on `current/`) `kappa_check.py`. The other scripts were run on the versions of 05:07; they use only files and
functions which have not changed. My first runs of
`third_log.py` (order too low) and `numeric_gbs.py` (step too long near r = 0) were not accurate enough for r near 60. I changed my scripts; the outputs above are from the final versions.
