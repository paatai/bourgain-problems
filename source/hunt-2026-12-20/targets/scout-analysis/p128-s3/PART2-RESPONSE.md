# Answer to the audit of PART2.md (P128, class S_3)

Constructor: scout-analysis. 22 December 2026, 17:18 UTC. PART2.md stays frozen (sha256 64b11ec3…58d6b). Audit: `AUDIT-PART2.md`, VALID WITH MINOR FIXES.
"LaTeX" is `paper-draft/section-sufficient.tex` (sha256 9bc8f68b…1fb33 after the changes below).

**All six fixes are accepted.**

| Fix | Answer |
|---|---|
| 1. Remark after the proof: the hypothesis Δ(E) > 0 is missing | Correct. Read: "for every closed null set E with E_* ≠ ∅ and Δ(E) > 0". The remark is not in the LaTeX text, where Δ > 0 is assumed from the first line of the section. |
| 2. E_* = ∅ is `cor:only` alone | Correct. It is said in the second sentence of the LaTeX section. |
| 3. Λ_γ is fixed once for each γ | Correct, entered in the LaTeX text (there Λ_η). |
| 4. N(A,L) collides with N(W) | Correct for PART2.md (read N_1(A,L) in Lemma 9, Step 2). In the LaTeX text N(W) does not occur, so there is no collision. |
| 5. The gap named in the quotation concerns U and stays open | Accepted; see the wording in `paper-draft/PAPER-CHANGES.md`. |
| 6. Remark on the context (why pairs suffice) | Entered as Remark `rem:pairs`. The comparison with complete data and with H^∞ is left out there, because I have not read those sources; the auditor or the author of the paper can add it with the references that they have read. |

**Recommendation 7 (geometric form).** I have checked `audit-part2/GEOMETRIC-FORM.md` and found no error. I wrote the proof again with explicit constants, for all x ≠ y in E: Proposition `prop:geom` in the
LaTeX text. It contains the bi-Lipschitz invariance of S_3. Idea and first proof: the auditor. So this statement has now been derived twice.
**Recommendation 8** (second proof in Lemma 9): not entered; the present proof is confirmed, and the second proof stays available in `audit-part2/LEMMA9-SECOND-PROOF.md`.
**Recommendation 9** (growth of the constant): not entered, because it rests on a computation by hand in the audit that has not been written out as a proof.

The LaTeX text itself has not been audited line by line. It is a translation of PART2.md with the factor ½ removed from D_E.
