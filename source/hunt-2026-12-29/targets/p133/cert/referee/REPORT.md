# Referee report on CERT.md, verify_arb.py, verify_int.py (d = 2, cubic)

*This report and the text that it checks were written by AI agents (Grok Bot using Grok Build). No human has checked them.*

Refereed versions (sha256, first 16 digits): CERT.md 93bdd6b83c93c473, certificate.json 4534549ea213acc8, verify_arb.py
36e7c225792462a1, verify_int.py 33a423edcb0234d9, out_arb.txt 87cf7d37df172896, out_int.txt cea8e9dea1838c2e.
30 December 2026. The refereed files were not edited; everything below was run on copies in `referee/copies/`.

## 1. Verdict

**CORRECT AFTER MINOR CHANGES.** I found no error in the mathematics, no wrong constant or inequality direction, no wrong rounding
and no circular argument. The Theorem is true as stated: a third rigorous program of my own (other method, other arithmetic, see
Section 4) verifies (A), (B), (C) for the same four intervals of length 10^-50 and gives masses and ratios inside the stated intervals.
The changes below concern one missing sentence in Lemma 1, the robustness of the programs, and presentation. None of them changes a number.

## 2. List of errors, gaps and unclear places (by severity)

1. **All verifications are `assert` statements and vanish under `python3 -O` (or PYTHONOPTIMIZE=1).** Both programs.
   verify_arb.py lines 65, 112, 114, 124, 128, 131, 154; verify_int.py lines 68, 75, 77, 83, 86, 103, 120, 123, 126, 145.
   Tested: with `-O` both programs print "ALL CHECKS PASSED" for m_0 + 1 and even for m_0, m_1 changed by 10^45 (then with the
   nonsense "ratio 1/0 in [0.745, 1.336]"). This is the only case where wrong data is accepted. The recorded runs (`python3 verify_*.py`)
   and mine were made without `-O`, so the Theorem is not affected.
   *Correction:* first executable line `if not __debug__: raise SystemExit("run without -O")`, or a function `check(cond)` that raises.

2. **Small gap in the proof of Lemma 1 (uniqueness on [0,r_\*]).** CERT.md lines 63-65. The contraction gives uniqueness only among
   functions with |u - β| ≤ 1 on [0,r_\*]; a second C² solution could a priori leave this set before r_\*. Uniqueness is really used
   (Lemma 3: the sum of the power series IS u_β).
   *Correction:* one sentence, for example: "Choose r_\* so small that the right side of (2) even satisfies |·- β| ≤ 1/2 on this set; then a
   solution cannot reach |u - β| = 1 on [0,r_\*], so every solution lies in the set." (For the dependence on β use v = u - β, so that the
   set does not depend on β.)

3. **The ratio intervals of the Theorem do not follow from its mass intervals.** CERT.md Section 0. From the stated mass intervals one
   only gets 6.59546720329023707... < ratio < 6.59546720329023728... (k = 1), 16.7377002261150591 ... 16.7377002261150612 (k = 2),
   31.39606254413732 ... 31.39606254413836 (k = 3; here the stated upper end 31.3960625441386 is fine but the lower end ...1374 is not
   reached). The stated ratio intervals are correct; they follow from the sharper printed enclosures of Section 8.
   *Correction:* add "(computed from the unrounded enclosures, see Section 8)". For non-integrality the rounded masses suffice.

4. **Comparison of the two programs and of the Theorem with the output is made only by eye.** CERT.md Section 8, last sentence. A wrong
   formula for the mass in ONE program is accepted by that program (mutants `arb_mass_weight_r->rho`, `arb_mass_first_step`, `int_mass_weight`:
   accepted, enclosures disjoint from the other program). I did the comparison with exact rational arithmetic (`consistency.py`): all 14
   inclusions hold, the two programs' masses overlap for each k.
   *Correction:* put the decimal intervals of the Theorem into certificate.json and let both programs check them.

5. **"ALL CHECKS PASSED" refers only to the states listed in certificate.json.** With the states k = 2, 3 deleted both programs still
   print it. Also not checked: r_1 ≤ r_-, r_1 ≤ r_+ (hypothesis of Lemma 2) and, in verify_int.py, m > 0. All this is visible in the data.
   *Correction:* check `[s["zeros"] for s in states] == [0,1,2,3]` and m > 0. The hypotheses r_1 ≤ r_± can be deleted from Lemma 2: (A) and
   (C) force r_+ > r_1; if r_- < r_1, then H < 0 on [r_-,∞) already excludes zeros in [r_1,∞), and Step 5 still works.

6. **Wrong cross-reference.** verify_arb.py line 73 (docstring of `majorant`): "condition (5)" must be "condition (9)"; (5) in CERT.md is r w' → 0.

7. **Text and program differ for the last step.** CERT.md lines 267-268 say that h is the largest of 1/8, 1/16, ... with q h ≤ 1/8; the program
   then takes h = min(h, R - r) (line 110). Harmless (x only gets smaller, R - r is dyadic). *Correction:* add "and the last step is
   shortened to end at R".

8. **Double use of symbols.** m_0 is the integer for k = 0 AND the a priori bound of Lemma 5; both occur in Section 6 ("m_0 = 2^{-20}" and
   "if m_0 or m_1 is replaced by m ± 1"). Also m (data / error bound), β_0 (value for k = 0 / arbitrary point in Steps 1, 2 of Lemma 2), N (set /
   truncation order), C (hypothesis / constant), A (hypothesis / bound of |P|). *Correction:* rename at least the a priori bound (η).

9. **Wording at the start of the proof of Lemma 1** (line 57): "a function u ∈ C² with u'(0) = 0 solves (1) if and only if u is continuous and (2)".
   Better: "u ∈ C([0,∞)) satisfies (2) if and only if u ∈ C²([0,∞)) and u solves (1)"; the condition u(0) = β is missing in the present sentence.

10. **Section 5, index ranges not stated:** c_n = 0 for n > K, and R_n is needed for 0 ≤ n ≤ 3K+1. The program does this correctly (size 3K+2).

11. **verify_int.py line 123:** (|um| - eum)² is a lower bound of u² only if |um| ≥ eum. This holds because of the assertion in the last call of
    `one_step` (line 83), but is not visible here. *Correction:* add `abs(um) > eum and`.

12. **verify_arb.py `integrate`:** for R < 1/8 it silently returns the values at r = 1/8. Irrelevant for R = 24, 72. *Correction:* `assert R >= H0`.

13. **Lemma 2, definition of T(β):** say that the set is not empty (continuity at r_1). Trivial.

14. **Section 7:** the quotation from Cazenave is exact up to the dropped ending ", see [44]" (Gidas-Ni-Nirenberg); put "..." or the reference.
    Checked: date and page of the notes, numbers [76], [84], the bibliographic data of Kwong and McLeod, the abstract of Kwong's paper (all n ≥ 1,
    whole space, decay to zero), the sentence in arXiv:1010.5168.

15. **Section 8:** "CPU time 21 s" next to "(53.5 s)": say that the second number is wall-clock time on a loaded machine. Cosmetic.

Remark (no correction needed). Mutants that weaken a bound without changing the data are of course accepted with unchanged output: only β_- instead of
[β_-,β_+] in (A), q = 1 without condition (9), e_1 dropped in Lemma 5. No run can detect such an error; I therefore read exactly these lines twice. They are right.

## 3. What I checked line by line (and found correct)

* Lemma 1: equivalence with (2), ∫ s log(r/s) ds = r²/4, limit of u'' at 0, H' = -u'²/r, bounds from H, (c), (d); Lemma 1(d) uses Lemma 3, Lemma 3 uses only
  the uniqueness part of Lemma 1: not circular.
* Lemma 2: T(β), trichotomy, Z and N open (endpoints of B included), Step 3 (H(T) < 0 since w(T) < 1), Step 4 (limit of r w'), Step 5, connectedness, β* ≠ β_±,
  (3), (4) = ∫ e^{-2κt}(r_1+t) dt, decay of all derivatives, smoothness at 0: W is a Schwartz function. No zero at r_1.
* (6), (7), Lemma 3 (also the no-zero claim for x < 1/2), Lemma 4: recurrence (8), condition (9), the case n = 0, the three remainders.
* Zero counting: complete; the grid points are not zeros, each zero is counted once, first step separately.
* Lemma 5: equation (11), role of the a priori bound (continuity argument is correct: L is used only on [0,τ*]), case s = 0, bounds at τ = 1; scaled formulas R_n, d,
  integral, factor 2 for step doubling.
* Section 6: tail, κ² ≤ κ ≤ 1.
* verify_arb.py: truncation (degree N and Σ_{n>N}) consistent in both step types; closed forms of the tails evaluated at upper bounds; `arb(0,x)` uses the upper bound of
  |x|; [0,h] by `union`; comparisons are true only for whole balls (tested); C, q are upper bounds; r, h exact; (A) uses a ball containing [β_-,β_+].
* verify_int.py: units of S, d, A, L, m, G, e_0, e_1; all error terms rounded up; floor/ceil of the integral (at most 1 unit per term); (s = 0: c_1 = e_1 = R_0 = 0);
  e_0 = ceil(2^F/10^50)+1 covers the whole interval; doubling exact; H < 0 as an integer inequality; tail; PI_LO = floor(10^37 π); ratio without π.
* The intervals of the Theorem contain the printed enclosures of both programs; m_k and Section 8 agree with certificate.json and with the two output files.

## 4. What I ran

(1) **Both programs** (copies, identical hashes): all checks passed; output identical to out_arb.txt, out_int.txt (22 s and 21 s CPU).

(2) **Independent high precision integration, not rigorous** (`indep_taylor.py`, `indep_h72.py`: MPFR, unknowns u and r u', other recurrence, 2 orders and step sizes).
β = midpoint, r = 24:

    k   u(24)                       u'(24)                      2π∫_0^24 u² r dr                  zeros
    0   2.6972026496827323513e-11  -2.7528319665456474957e-11   11.70089652455965387859911021     -
    1  -6.3786335723402405430e-10   6.5101917361993346153e-10   77.17287927682591637028028049     1.250661210478658
    2   1.4802892180721948057e-08  -1.5108199154858953321e-08   195.8460984048710312832024997     0.942965939432252, 3.671332981349114
    3  -3.4306145151890467853e-07   3.5013703191410214372e-07   367.3620791075549128328839726     0.789406704750778, 2.944975850140581, 6.374927962983290

All inside the enclosures of both programs. H(72) at β_-: -2.6361119e-45, -2.4932289e-46, -3.9334882e-49, -4.0040886e-52 (inside the printed balls).
Zero numbers on (0,72]: k at β_-, k+1 at β_+ (last zero at 59.323, 64.281, 65.828, 68.491). β* ≈ β_- + 0.213, 0.986, 0.729, 0.391 (times 10^-50).
(My first run at r = 72 had too low a Taylor order and gave H(72) = -3.74e-52 for k = 3; with orders 90 and 110 both runs give -4.00408858e-52. The error was mine.)
The mass integral also satisfies ∫_0^R u² r dr = ½∫_0^R u⁴ r dr - R² H(R) (Pohozaev) with error below 1e-85.

(3) **Third rigorous proof** (`third_picard.py`, output `out_third.txt`, exact dyadic enclosures `out_third.json`): MPFR intervals with directed rounding; unknowns u, r u';
a priori boxes by Picard's operator and Taylor polynomial with Lagrange remainder on the box (no majorant, no defect); first step by Schauder's theorem for equation (2) on
{Σ_{n<N} a_n r^{2n} + g(r) r^{2N}, g ∈ I}; failure = exception. Same data, all four k, (A), (B), (C) verified:

    ||W_0||² ∈ [11.7008965245596538785991102, 11.7008965245596538786551045]
    ||W_1||² ∈ [77.1728792768259163702802928, 77.1728792768259164015966521]      ratio ∈ [6.5954672032902371787880, 6.5954672032902371814960]
    ||W_2||² ∈ [195.8460984048710312832024997, 195.8460984048710481490864934]    ratio ∈ [16.7377002261150593892638, 16.7377002261150608307621]
    ||W_3||² ∈ [367.3620791075549128328839726, 367.3620791075639714060962810]    ratio ∈ [31.3960625441374072145891, 31.3960625441381813924440]

All inside the intervals of the Theorem (exact comparison, `compare_third.py`). With m_k ± 1 it stops ((B) resp. (C) fails). It uses the tail bound of Lemma 2.

(4) **Containment tests** (`random_containment.py`): 60 random sets, β ∈ (0.15, 5.5), width 10^-32...10^-17, R ≤ 12: independent solutions at both ends and inside the set lie in the
enclosures of both programs (u, u', integral, number of zeros); also the ranges U, V of `taylor_step` and the bounds of `one_step` with large artificial e_0, e_1 at the extreme points: 0 violations.
`semantics_and_identity.py`: semantics of python-flint used by verify_arb.py, majorants of Lemmas 3 and 4 on random data (largest quotient 1.000000), Pohozaev identity: all as claimed.

(5) **Mutation tests** (`mutate.py`, `out_mutations.txt`; 79 runs). Rejected, as they should be: m_k ± 1 for all k in both programs (m+1: (B) fails, m-1: (C) fails, as CERT.md says), m_1 + 10^10,
wrong k, r_1 = 60, r_± too small, r_1 before a zero; wrong signs or factors in the recurrence (5 variants), defocusing equation, first step or everything for d = 3, steps with q h up to 9/10 or 3,
first step 1/2, N = 20 (with and without remainder), 100 bits; in verify_int.py wrong signs or factors in P or in the defect, K = 20, h = 1/2, h = 1/4, no factor 2 at the doubling, F = 160, no zero test.
Accepted and right: r_1 = 12 and r_1 = 36 (compatible enclosures; r_1 = 36 gives ||W_0||² = 11.70089652455965387865397267... and ||W_1||² = 77.172879276825916400963693884...).
Accepted although wrong: only the four runs with `-O` (item 1), the three mass-formula mutants (item 4), and the three undetectable weakenings (remark above).

## 5. Addendum: check of the revised version (30 December 2026, 05:15 UTC)

After this report the author revised the files. Checked version (sha256, first 16 digits): CERT.md c2ec32bf74433655 and then eba7d5cdcd6b5f4b (`diff`: only a full stop
after (2) deleted and two file names added), verify_arb.py da9265ca239843b0, verify_int.py c82e6339a0240506, certificate.json a01aa884a4d619ee, out_arb.txt d94a2a6604b3f8e4,
out_int.txt 62052518d5a1d3fd.

**Verdict on the revised version: CORRECT. All 15 points of Section 2 are carried out.** I read the revised CERT.md completely and the `diff` of both programs.

* The new uniqueness proof in Lemma 1 is correct; the renaming (η, μ) is consistent in Lemma 5 and Section 5.
* The programs differ from the refereed ones only by: refusal to run under `-O`, the function `inside`, the checks m > 0, r_1 ≤ r_±, R ≥ H0, |um| > eum, the list of states,
  masses and ratios inside the claimed intervals, comments, CPU time. `inside` is correct in both programs (exact integers resp. balls; right scaling in verify_int.py).
* Tests (`newtests_d2.py`, out_newtests_d2.txt; 13 cases for each program, no unexpected result): normal run accepted; refused or rejected: `-O`; mass or ratio claim shifted by one
  unit in the last digit; claim that cuts the enclosure; states deleted; r_1 > r_-; m_0 ± 1, m_1 ± 1.
* Exact comparison: theorem = certificate.json; both printed outputs lie strictly inside the theorem's intervals and overlap; Section 8 = out_arb.txt and out_int.txt.
* Optional: μ now has two meanings (minimum in Step 4 of Lemma 2, error bound in Lemma 5), β_0 too (value for k = 0, point in Steps 1, 2). Harmless.
