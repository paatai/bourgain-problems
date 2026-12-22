# CHANGES-3: what changed in the P032 paper after the first audit

Written by the constructor (AI) on 22 December 2026, 14:50 UTC, for the auditor. Paper: `papers/p032-uniformly-convergent-taylor-series-dual.tex` and `.pdf`.

| Version | sha256 of the tex file | Copy |
|---|---|---|
| 1, smooth window, constant 36·72 = 2592 | 3829bd1fbce56e65fe340dd4e6d40ed2d38bfcd0feb6c82e62a1a01e043069ef | `audit3/paper-frozen-1435.tex`, `paper-versions/p032-version-1419UTC-window.tex` |
| 2, periodic C^1 phase, constant 16·40 = 640 | 6b95c75c4279ce49f3d6c4fc014152ce1c0bda430c20ce3c875e64eadde5fb05 | `audit3/paper-frozen-1444.tex` |
| 3, only wording changed against version 2; final verdict of the audit: VALID | 960dd3b0ab35977372cb946a89b6c5fa3de77bbdfd3e5db58a9bae4b5de89adc | `paper-versions/p032-version-1448UTC-periodic-phase.tex` |
| 4, version of 15:08 UTC, four places changed against version 3 (part E) | f6a33508367a1554b84e74ca04e11baf0406df77d1068d8d42e402ed93b2ee1e | `paper-versions/p032-version-final.tex` |
| 5, after the second audit, twelve places changed against version 4 | see `CHANGES-PAPER-2.md` | `paper-versions/p032-version-5.tex` |

PDF of version 3: 10 pages, sha256 d3fdfb21c9bea65e10ee9d40fba006336cc9c2942197d070bd2bfe0c88399710.
PDF of version 4: 10 pages, sha256 25e13b98e7e79661c4988127b4d59575f6538579ed15e11adc023a72b09e5680.
`CONSTRUCTOR-3.md` contains the proof with the window. Only its status line was changed, after the final verdict.

## A. From version 1 to version 2 (mathematics changed)

Two steps were taken from `BLIND-3.md`: the set of vectors V and the periodic phase σ. They replace the vectors c_β and the smooth window. The structure of the proof is the same.

Changed, please read again:

| Place | What is new |
|---|---|
| Section 1 | the constants 16 and 40; "periodic phase of class C^1" instead of "smooth window"; one sentence on the position of the copies of ℓ^∞_n was deleted |
| Lemma 3 and the line after its proof | V = {−2,−1,1,2}^n instead of the vectors c_β, short proof, B = 4^n |
| Proposition 4 | only the notation; every prime p > 2 is allowed now, because v_j is ±1 or ±2 |
| Lemma 5 | unchanged, only the name of van der Corput was added |
| (3.1), (3.2) | the phase σ and the group law h_λh_μ = h_{λ+μ} |
| Lemma 6 and the remark after it | statement and proof are new; constants 6, 2, 5; valid for real λ with \|λ\| ≥ 4 |
| 4.1, Table 1, (4.1) | N = (10^4 n)^B is explicit; three conditions on N |
| 4.2, (4.2) to (4.4), Lemma 7 | Fejér kernel written out; η_s = h_{sN} ∗ F_R; (9/10)^{1/B} instead of 2^{−1/B}; the constant in Lemma 7(iii) is explicit, (32n)^{B/2} |
| 4.3, Lemma 8 (i), (ii), (iv) | the numbering of V; 5·2 + 1 = 11 in the proof of (ii). Lemma 8 (iii) and the lexicographic order are unchanged |
| 4.4, (4.7) | 6^{−B} instead of 7^{−B}. The kernel and (4.6) are unchanged |
| Step 1 | 11 + 5 = 16 |
| Step 2 | ½·⅓·(9/10) = 3/20 |
| Step 3, last display | 2^n·(2/X_L)·(32n)^{B/2}N^{(B−1)/2} ≤ 2^{n+2}(1152n)^{B/2}N^{−1/2} ≤ 1. The rest of Step 3 is unchanged |
| Conclusion | 6·(20/3) = 40 |
| Remark 12 | new: we do not know whether every operator U → ℓ² is 2-summing |
| Provenance | new text |

Unchanged: Section 4.5, the argument of Step 3 with (5.1) to (5.3), the proof of Corollary 2, Corollary 9, Remarks 10 and 11, the references.

## B. From version 2 to version 3 (wording only)

| Point of AUDIT-3.md, 9.4 | Place | Present text |
|---|---|---|
| P1 | Section 1, "The idea" | "every product of two or more of the functions Φ_j, conj Φ_j with different indices j". Also: "these products and the constant term can be omitted" |
| P2 | Section 1, "The idea" | "all products of two or more different ones, with or without complex conjugation" |
| P3 | Section 1, "Credit" | "every product of two or more different ones" |
| P4 | Section 1 | "a finite model, where no partial sums occur and the Fourier coefficients are Gauss sums". Your text mentioned windows; there are none now |
| P5 | proof of Lemma 5 | "and take complex conjugates if λ < 0" |
| P9 | Remark 10, last sentence | "the sum of the terms with \|b\| ≥ 2 is not bounded by an absolute constant times ‖f‖_∞ for all n, θ" |
| P12, in part | Provenance | both blind reconstructions are described. The mark `GATE: audit` was replaced in version 4 |

Not from your list:
- Section 1: the bound for Σ_j\|∫fH Re Φ_j\| is now 2C‖f‖_U (it was C‖f‖_U), because the scalars are complex. The formula is not displayed any more.
- Section 1: "By these results U* shares ..." is now "So U* shares ...". The sense is the same.
- Table 1: only the line spacing.

Checked in the present text, nothing to do:
- P6: the substitution t → −t is mentioned in the proof of Lemma 6 (iii).
- P7: obsolete, there is no sum over an index i in that proof.
- P8: done, F_R is given with its coefficients (1 − |k|/R).

P10 (optional) was not used: the paper claims only the bound O(log|λ|). P11: see part E.

## C. Required fixes of Section 8 (for CONSTRUCTOR-3.md) and their place in the paper

| Fix | Paper |
|---|---|
| 1, Fejér kernel | done, 4.2 |
| 2, compact support of the window | obsolete, no window |
| 3, reference for van der Corput's lemma | not needed, Lemma 5 has a proof |
| 4, example of the ℓ^1-sum; sources for reflexive subspaces | in Section 1, with [Bo83, pp. 947–948] |
| 5, operators into ℓ² | Remark 12 |
| 6, status line of CONSTRUCTOR-3.md | done after the final verdict |

## D. Tests of the new steps (not a proof)

- `scripts/check_c4_phase.py`, output `scripts/out/check_c4_phase.txt`: Lemma 3 for n = 2, ..., 6; the three conditions in (4.1) for n = 2, ..., 8; Lemma 6 for many λ: partial sums at most 1.41 (bound 5), coefficients at most 2.04 (bound 6), A-norm at most 0.91 (bound 2).
- `scripts/check_c4_direct.py`, output `scripts/out/check_c4_direct.txt`: Φ_j, χ and f_j for n = 2 with only two vectors and small N, partial sums taken from the list of all frequencies: at most 1.33 for Φ_j (bound 11), at most 0.50 for f_j at the tested points (bound 16).

## E. From version 3 to version 4 (22 December 2026, 15:09 UTC, after the final verdict)

Four places, all with the wording of AUDIT-3.md (Sections 7.6 and 10.4). No other change.

1. P11, Section 1, paragraph "As far as we know": two texts that could not be read in full are named.
2. P11, reference [LR07]: "Quoted from the abstract and the introduction."
3. P12, Provenance: the sentence on the hostile audit replaces the gate mark.
4. Preamble: the definition of the gate mark was deleted.

Checked before entering P11: the introduction of [LR07] (pp. 11-12, shown publicly by the publisher) does not mention the question; the table of contents of the problem book of 1994 lists the problem on p. 6, directly before Problem 1.3.
