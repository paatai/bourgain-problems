# Referee report on CERT_d34.md and verify_d34_arb.py (d = 3: |u|^{4/3}u, d = 4: |u|u; k = 0, 1, 2)

*This report and the text that it checks were written by AI agents (Grok Bot using Grok Build). No human has checked them.*

30 December 2026. Refereed versions (sha256, first 16 digits):

| | CERT_d34.md | verify_d34_arb.py | certificate_d34.json | out_d34_arb.txt |
|---|---|---|---|---|
| Version 1 (04:54-04:56 UTC) | 06b46e3d872550cc | 15ae753a5ba3c3c7 | 8417c082356619a3 | 885f0083fd717928 |
| Version 2 (05:09-05:11 UTC) | b888c620fbe10c3e | 47d93cd073476243 | 4b87256b3c753279 | 12ee6edbb5950bb9 |
| Version 3 (05:13 UTC) | 9821e0ce8708f585 | as Version 2 | as Version 2 | as Version 2 |
| Version 4 (05:15 UTC) | 1267266925504250 | as Version 2 | as Version 2 | as Version 2 |

The author revised the files while I was writing this report. Sections 2-4 refer to Version 1 (line numbers too); Section 5 is the check of Version 2.
Version 3 differs from Version 2 only in the printed output of the second program in its Section 5 (`diff`); so everything said about Version 2 holds for it.
Version 4 differs from Version 3 only by the remarks R1-R3 of Section 5, which are carried out correctly.
I did not edit the refereed files; everything was run on copies. As instructed I did not look at the folder `cert2/`, and I have NOT refereed the second
program (`verify_d34_second.py`, `METHOD_d34_second.md`).

## 1. Verdict

**Version 1: CORRECT AFTER MINOR CHANGES. Versions 2-4: CORRECT; all required corrections are carried out. In Version 4 nothing is left to correct.**

I found no error in Lemmas 1-4, in the tail formula, in the counting of zeros, in the roundings or in the
program, and no wrong constant or inequality direction. The program checks what the text says. A rigorous program of my own
(`third_d34.py`: other method, other arithmetic, uses only Lemmas 1 and 2) verifies (A), (B), (C) for the same six intervals of length
10^-24, and its masses and ratios lie inside the intervals of the Theorem. None of the changes below alters a number.

## 2. Required corrections to Version 1 (by severity). All of 1-11 are done in Version 2.

1. **All verifications are `assert` statements and vanish under `python3 -O` (or PYTHONOPTIMIZE=1).** verify_d34_arb.py lines 77, 83, 88, 90,
   95, 97, 133, 136, 140, 143, 167. Tested: with `-O`, d = 3, k = 0, 1 and m replaced by m + 10^21 the program prints "ALL CHECKS PASSED",
   although it finds 1 zero for k = 0 and 2 zeros for k = 1. The recorded run and mine were made without `-O`, so the Theorem is not affected.
   *Correction:* `if not __debug__: raise SystemExit("run without -O")` at the top, or a function `check(cond)` that raises.

2. **Small gap in the proof of Lemma 1 (uniqueness on [0,r_*]).** Lines 67-69. The contraction gives uniqueness only among functions with
   |u - β| ≤ 1 on [0,r_\*]; another C² solution could a priori leave this set before r_\*. The uniqueness is really used (the program must follow
   THE solution u_β). Also, that the map sends the set into itself is not said, and the set depends on β.
   *Correction:* "Choose r_\* so small that the right side of (2) maps the set {|u - β| ≤ 1} into {|u - β| ≤ 1/2} and is a contraction with constant
   1/2 there. Then no solution can reach |u - β| = 1 on [0,r_\*], so every solution lies in the set. For the dependence on β use v = u - β."

3. **Section 5 is empty ("In preparation"), but line 4 announces a second program.** With one program only, a wrong formula for the mass stays
   unnoticed: three such mutants (h^{d-1} for h^d, weight x^{d-2}, sphere area 2π for d = 3) are accepted by the program and give wrong masses.
   *Correction:* fill in Section 5. The independent check exists now (Section 4 below), so this is a matter of the text, not of the result.

4. **Text and program differ for the last step.** Line 195: "h = 2^{-j} ≤ 1/8". The last step is h = min(h, r_end - ρ) (program line 123), which is
   in general not a power of 2; then s = ρ/h is not dyadic and is a ball in the program. This is rigorous (all formulas with s are evaluated in
   ball arithmetic; a truncated crossing step would stop at line 95). *Correction:* "... ; the last step is shortened to end at r_end. h and ρ are exact
   rationals, s = ρ/h is a ball."

5. **One ratio interval does not follow from the mass intervals of the Theorem.** Lines 40-43. For ||W_{3,2}||²/||W_{3,0}||² the stated masses give only
   (24.04158335856, 24.04158338994), which is not inside (24.04158336, 24.04158338). The stated interval is correct; it follows from the printed balls of
   Section 6 (the other three ratio intervals follow even from the stated masses). *Correction:* add "(computed from the unrounded enclosures)".
   For the non-integrality the stated masses suffice in all four cases.

6. **The Theorem is compared with the output only by eye.** I did it with exact rational numbers (`compare34.py`): the table = certificate_d34.json,
   Section 6 = out_d34_arb.txt, and all 6 mass balls and 4 ratio balls lie strictly inside the intervals of the Theorem.
   *Correction (recommended):* put the decimal intervals of the Theorem into certificate_d34.json and let the program check them.

7. **"ALL CHECKS PASSED" refers only to the states listed in certificate_d34.json.** Not checked: that the list is complete, m > 0 (β_- > 0 in
   Lemma 2), r_1 ≤ r_-, r_1 ≤ r_+. All this is visible in the data. *Correction:* check the list and m > 0. The hypotheses r_1 ≤ r_± can be deleted from
   Lemma 2: (A) and (C) force r_+ > r_1, and if r_- < r_1, then H < 0 on [r_-,∞) excludes zeros in [r_1,∞), so Step 5 still works.

8. **Notation.** (a) The Theorem has β^-, β^+; Sections 2 and 4 have β_-, β_+ ("β_± as in the theorem", line 186). (b) Double use: m (integer m_{d,k} /
   error bound in Lemma 3; both occur in Section 4), Z (set / polynomial), D (set / bound), A (hypothesis / bound of |P|), C (hypothesis / constant of
   Step 7), β_0 (point in Steps 1, 2 / number of CERT.md in line 199). *Correction:* use β_± everywhere; rename at least the error bound m.

9. **Wording at the start of the proof of Lemma 1** (line 62): "a function u ∈ C² with u'(0) = 0 solves (1) if and only if u is continuous and (2)".
   The condition u(0) = β is missing and "is continuous" is empty for a C² function. *Correction:* "u ∈ C([0,∞)) satisfies (2) if and only if
   u ∈ C²([0,∞)) and u solves (1)".

10. **T(β), line 94:** say that the set is not empty (w_β(r_1) > 0 > w_β'(r_1) and continuity). Trivial.

11. **"The text is self-contained" (line 3)**, but the reference for Kwong's theorem is only in CERT.md. *Correction:* give the reference here too.

12. *Optional:* the width of the masses comes almost only from the tail bound at r_1 = 16. With r_1 = 20 the program passes for all six rows (tested) and
    gives 3-4 more digits at no cost: 63.783115784402580 ± 8.1e-16, 473.696493246518 ± 6.0e-13, 1533.4470958010 ± 5.0e-11, 408.8568866838185 ± 4.1e-14,
    2894.80997224402 ± 1.8e-12, 10414.2331969561 ± 8.4e-11. (These radii are again mostly tail, e^-8 times that at 16, plus
    decimal rounding in the print.)

## 3. What I checked by reading

* **Lemma 1:** |u'| ≤ (r/d) sup|u - f(u)|, limits u'/r → (β - f(β))/d and u''(0), r²/(2d), global existence from H ≤ H(0), (c), C² regularity of W at 0. Correct
  for all d ≥ 2, p > 1, up to item 2. Only f ∈ C¹ is used.
* **Lemma 2:** disjoint union, openness of Z and N (w''(T) = w - w^p > 0; w'(T) < 0), Step 3 (H(T) < 0 since 0 < w(T) < 1), Step 4 (r^{d-1}w' increasing and
  negative; w' → 0 needs d ≥ 2; l = 0; H ≥ 0), end points, κ² > 1 - 2/(p+1) > 0, (3), (4) = u(r_1)²∫_0^∞ e^{-2κt}(r_1+t)^{d-1}dt, Step 7. Correct.
* **Lemma 3:** (5), (6), sign of ε, mean value theorem for f ∈ C¹, |1 - y| ≤ max(1, Y - 1) for 0 ≤ y ≤ Y, continuation argument (m < m_0), factor
  (s/(s+1))^{d-1}, case s = 0 (R(0) = (d-1)P'(0) = 0). Correct. **Lemma 4:** correct.
* **Zeros:** a regular step has no zero in the closed interval (a > m). A crossing step has v(0) > 0 > v(1) and v' < 0, so exactly one zero, in the
  interior. So nothing is counted twice or missed at grid points. If U contains 0, or if a ball becomes NaN, the comparisons are not true
  and the program stops.
* **Rounding:** P, Z have exact coefficients (`mid`), and only P(0), P'(0) and exactness are used. A, a, ζ, D, L, m, G have the right directions; `max(1, .)` acts on
  exact numbers; the sum of |coefficients| bounds a polynomial on [0,1]; |R|/x ≤ norm(R)/s, for s = 0 |R|/x ≤ norm(R) because R_0 = 0; the mass error
  (2Am + m²)(s+1)^{d-1}; the ball for [0, tail]; the hull contains [β_-,β_+] (line 133). Correct.
* **Text = program:** R, E, D, L, m, G, the end values, both checks of the step types, first step, H, tail, sphere areas, ratio test. Yes, except item 4.
* The non-rigorous remark in lines 171-173 is right: h|u'| ≤ |u|/5, h between 2|u/u'| and 4|u/u'|, 4·5^p·10^{-40} = 1.7·10^{-38} for p = 7/3.

## 4. What I ran

**(a) The program itself.** Output identical to out_d34_arb.txt except the times (28 s). `Tests (1)` (d = 2, β of CERT.md cut to 24 decimals, r_1 = 16, r_± = 40)
and `Tests (2)` (m ± 1, all 12 cases) are confirmed: m + 1 fails in (B), m - 1 fails in (C); the four d = 2 masses contain those of CERT.md.

**(b) Independent rigorous program `third_d34.py`** (MPFR intervals, 400 bits, directed rounding; output out_third_d34.txt). Unknowns u, q = ru'. First step [0,1/64]:
polynomial in r² plus remainder, Schauder's theorem for (2). Regular steps: a priori box by Picard inclusion with u > 0, Taylor polynomial of
order 48 with Lagrange remainder. Crossing steps: Taylor formula of order 2 (only f ∈ C¹ needed) with u' < 0. No defect, no Lemma 3 or 4, no m_0. All of (A), (B), (C)
are verified for the six intervals of certificate_d34.json (about 215 s CPU). Bounds rounded outward:

| d,k | mass | H(36) at β_- |
|---|---|---|
| 3,0 | 63.78311578439807 ... 63.78311578440288 | -3.477366e-25 |
| 3,1 | 473.69649324557725 ... 473.69649324657926 | -1.550524e-27 |
| 3,2 | 1533.44709568605352 ... 1533.44709580845942 | -6.336446e-28 |
| 4,0 | 408.85688668377825 ... 408.85688668382255 | -4.964857e-27 |
| 4,1 | 2894.80997223826415 ... 2894.80997224460331 | -9.420830e-29 |
| 4,2 | 10414.23319656514385 ... 10414.23319699589020 | -1.816211e-29 |

Ratios: d = 3: 7.42667534221355 ... 7.42667534222983 and 24.04158336932535 ... 24.04158337124626; d = 4: 7.08025244656544 ... 7.08025244658172 and
25.47158562262077 ... 25.47158562367707. All inside the intervals of the Theorem.
With m + 1 for m my program fails, as it must (out_third_d34_shift1.txt). Containment self-test
against (c): 60 random sets (d = 2, 3, 4), 48 zeros crossed, 0 violations; 2 sets were stopped by the program itself (β-interval too wide to resolve a zero).
(Two earlier versions of my program stopped or gave too wide intervals already at r = 2, because my first step was too short; I changed only the first step, the
choice of the step size and the order. This says nothing about the refereed program.) Nobody else has read my program.

**(c) Independent non-rigorous integration `indep_d34.py`** (Taylor, 300-340 bits, two settings that agree to 1e-57), β = midpoint:

| d,k | u(16) | u'(16) | sphere area · ∫_0^16 u²r^{d-1}dr | zeros |
|---|---|---|---|---|
| 3,0 | 5.294763223713e-8 | -5.625685924887e-8 | 63.78311578439807137 | - |
| 3,1 | -7.649973858593e-7 | 8.128097209083e-7 | 473.69649324557725802 | 1.075975650136 |
| 3,2 | 8.455269321622e-6 | -8.983723227760e-6 | 1533.44709568605366094 | 0.699719800480, 2.602696474822 |
| 4,0 | 3.156070778203e-8 | -3.456308047461e-8 | 408.85688668377825786 | - |
| 4,1 | -3.775672331563e-7 | 4.134851924899e-7 | 2894.80997223826466126 | 1.105613957967 |
| 4,2 | 3.111358904547e-6 | -3.407339634474e-6 | 10414.23319656531003272 | 0.661010228318, 2.281378943775 |

All values lie in the printed balls. Zeros on (0,36]: k at β_-, k+1 at β_+ (the last one between 30.5 and 35.7).

**(d) Containment test of the refereed `one_step`/`integrate`** (`random34.py`: 70 random sets with d = 2, 3, 4, wide and narrow β-balls, non-dyadic last steps, 55
zeros crossed): the independent solution is always inside the balls for u, u' and the mass, and the number of zeros is right. 0 violations.

**(e) Mutation tests** (`mutate34.py`, `out_mutations34.txt`, 49 runs on copies). Rejected: m ± 1 (all rows), wrong k, d exchanged, r_1 = 1 or 36, r_± = 20; wrong sign
or factor in the recurrences for P, Z, in R, in E; wrong dimension, exponent p + 10^-20, defocusing sign (each consistent in the whole program); degree 10; too large
steps; crossing too early, too short or never; 80 bits; u' not scaled with h.
Accepted and right: r_1 = 9 (wider) and r_1 = 20 (sharper), both compatible; no change of sign of u (equivalent program, all checks are invariant under u → -u).
**Accepted although wrong:** the three mass formulas of item 3, and four weakenings that no run can detect: ζ = 0 on regular steps, ζ = 0 on crossing steps, only β_- instead of
the hull in (A), tail omitted. I therefore checked these lines (75, 79, 98-100, 132-135, 145-148) by reading, and by programs (b), (c). They are right.

## 5. Check of Version 2

**Program.** The difference to Version 1 consists only of: refusal to run under `-O`; the function `inside` (strict comparison with decimal strings, exact, correct); the
checks m > 0, r_1 ≤ r_±, the list of the six states, masses and ratios inside the claimed intervals; comments. `one_step`, `choose_step`, `integrate` and the formulas in
`verify_state` are unchanged, so Sections 3 and 4 remain valid. Tests (`newtests34.py`, out_newtests34.txt): normal run accepted, same numbers; `-O`: refuses to run;
r_1 = 20 accepted; rejected: false mass claim (end point inside or on the wrong side of the ball), false ratio claims, two states deleted from the
list or exchanged with each other, r_1 > r_-, m = 0; m ± 1 for all six rows ((B) resp. (C) fails).

**Text.** I read Version 2 completely. The new proof of uniqueness in Lemma 1 is correct. The renaming (η, μ, β_±) is consistent in Lemma 3, its proof and Sections 3, 4. Exact
comparison (out_compare34_v2.txt, 0 failures): table and stored intervals = certificate, Section 6 = out_d34_arb.txt, all balls inside the Theorem. The masses and ratios
printed in Section 5 for the second program lie inside the Theorem's intervals, meet the Arb balls and lie inside my own (slightly wider) enclosures.

**Remaining remarks on Versions 2, 3 (none is an error in the proof; R1-R3 are done in Version 4):**

* R1. "Tests (1)": the data file for d = 2 must now contain the fields `mass` and `ratio`; with the old file the program ends with `KeyError: 'mass'`. With claims that are
  wide enough for r_1 = 16 the test passes (tested: mut34/v2_d2/d2_with_claims.json). Say so in the text, or make the two fields optional.
  (Version 4 names the data file `scratch/certificate_d2_short.json`; I ran the program with it: all checks pass, and its claimed intervals contain those of CERT.md.)
* R2. Line 67: delete the full stop after formula (2); the sentence goes on with "if and only if".
* R3. μ now has two meanings (minimum in Step 4 of Lemma 2, error bound in Lemma 3); Z, D, N, A, C still have two. Harmless.
* R4. The sentence about my program in Section 5 is correct. My program has not been read by anybody else.

## 6. Files (folder referee/)

third_d34.py, third_d34_selftest.py, third_picard.py (interval functions), indep_d34.py, random34.py, mutate34.py, compare34.py, with out_*.txt; mut34/ (mutants, `-O` test
`O_test`, d = 2 tests `d2_test`, `v2_d2`); newtests34.py (Version 2); copies/ (unmodified copies; Version 2 in copies/v2/).
