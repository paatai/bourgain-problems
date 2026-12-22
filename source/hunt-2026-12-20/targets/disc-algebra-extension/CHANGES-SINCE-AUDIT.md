# P027: all changes since the audit (for the auditor)

> Note added after the auditor's reading of the paper (`AUDIT.md`, Section 9, 13:02 UTC). Sections 1 to 4 are left as they were when the auditor used them. Their page and line numbers belong to the version `f1f1e1cf` (copy: `audit/p027_paper_reviewed_f1f1e1cf.tex`),
> and "not checked by another agent" there means: before this reading. The auditor has checked all 17 items and has opened every cited place. The changes made after the reading are in Section 5.

Written by the constructor on 22 December 2026. The audit (`AUDIT.md`, 11:36 UTC) read `CONSTRUCTOR.md` in the version `audit/CONSTRUCTOR_reviewed_45c361fa.md`, called "audited text" below. It did not read the paper.
The text to read now is

- `papers/p027-disc-algebra-operators-into-b-l2.tex` (sha256 `f1f1e1cf235e7658...`) and `.pdf` (11 pages).

Page and line numbers below belong to these files. Numbers like "Lemma 2" are those of the paper. "Blind text" is `BLIND.md`.

**If you work with your copies** `audit/p027_paper_reviewed_6de5c0cf.tex` and `audit/SHEET-TEXT_reviewed_be56e8c3.md`: they are slightly older than the final files. Differences:

- Paper: one phrase in "Provenance", p. 11. Old: "the average over zeta in Lemma 6 and the definition of Phi in the proof of Proposition 5 are taken from the proof of the third agent". This was wrong, because `Phi` is in the audited text.
  Final: "the average over zeta in Lemma 6 and the estimate (3.2) are taken from the proof of the third agent". Nothing else changed, so all line numbers agree.
- SHEET-TEXT.md (final sha256 `109e75fa1f506e39...`): (a) "a matrix space" instead of "the matrix space"; (c) item 2, "`n >= 2`" added in the rank bound, and the reason given before the list is worded more exactly; (d) the line for project_status.yaml now says
  "(first version, with the exponent 1/4 in place of 1/2)"; note 1 for the coordinator is worded more exactly.

## 1. What needs a new check

The proof of Theorem 1 in the paper is not the audited proof. The structure is the same, but Lemma 2 and Lemma 6 are new, one step of Proposition 5 is different, and the constants are new. The proof runs from Section 2 to Section 4 (p. 3 to the top of p. 7).

| No. | Place | Page, line of the tex file | Relation to the audited text | What to check |
|---|---|---|---|---|
| 1 | Abstract; Theorem 1 (ii) | p. 1, l. 48 and 65-73 | New form: `d x d` matrices for every `d >= 3`, bound `c (log d)^{1/2} (log log d)^{-3/2}`. Audited: `c n^{1/4} (1 + log n)^{-1/2} - 2`, size of the matrices not specified | the statement |
| 2 | (2.1) to (2.3) | p. 3, l. 95-107 | `N = 4^{n+1}` is explicit (audited: `N` large). New identity (2.3) | `deg g < nN/2` gives equality of the mean over `G_n` and the integral |
| 3 | Lemma 2 (unit rows) | p. 3-4, l. 111-133 | Replaces Lemma A. New statement (weights `0 <= b_s <= 1`, `sum b_s <= N`, constant 48) and new proof. Taken from the blind text, Lemma 3, with `m = nN` | the whole proof: moments, union bound `(50 e^{-5})^N < 1`, comparison with the `N` largest terms |
| 4 | Lemma 3 (complementation) | p. 4, l. 135-149 | Step 1 and Step 2 (a) of the audited text, as a separate lemma. New constant `7 (1 + log n)^{1/2}` | `48 < 49` |
| 5 | Proposition 5 (lower bound) | p. 4-5, l. 167-199 | Step 2 (b) to (e), now for every polynomial `rho` with (3.1), as in the blind text, Proposition 5. The functional `Phi` is the audited one. The estimate (3.2) for single functions `z^k` replaces the test function `F` of Step 2 (c). It is (6) of the blind text and agrees with your optional fix 5 | (3.2) and the last display: `3K + 2M` |
| 6 | Lemma 6 (kernel) | p. 5-6, l. 203-233 | New. Replaces Lemma B. It combines the average over `zeta` (blind text, Lemma 2) with the explicit measure `mu` with density `sin(nu y) F_nu(y)/(2 pi)` (mine; the blind text, Remark C, has a measure from the Hahn-Banach theorem at this place) | the whole proof: the integral of `e^{iky}` against `mu`, (3.3), total variation at most 1, `k(eps)` pairwise different, degree less than `N/3`, size of the coefficients |
| 7 | Definition of `w_n` and (3.5) | p. 6, l. 235-238 | New constants | `nu <= 1 + log n` (true because `1/(2 log 2) < 1`), `M = 2`, `kappa = 1/(2 nu)` |
| 8 | Section 4, proof of (ii) | p. 6, l. 240-261 | New: choice of `n` for given `d`, constants 14, 42, 168, the numbers `n_0` and `d_0`, small `d` | `n <= log d <= 2n` for `n > 16`; the case `3 <= d < d_0` |
| 9 | Section 4, proof of (i) | p. 6-7, l. 263-269 | As audited (block sum), with the new blocks `u_{d_k}` and `c_{d_k} >= k` | short |
| 10 | Remark 7 (1) | p. 7, l. 272 | New: every operator `A -> X_n` has an extension with norm at most `n^{1/2}` times its norm | three lines |
| 11 | Remark 7 (2) | p. 7, l. 274-278 | The kernel of the blind text (`n^{1/3} - 4`) and the audited kernel (`n^{1/4} - 8`), both through Proposition 5 | the coefficients of the second function |
| 12 | Proposition 8 | p. 7-8, l. 291-312 | Proposition 3 of the audited text, now for operators into `Y^*` with any Banach space `Y`; (4) only for `Y = S_1`. (1)<=>(2) is proved with the adjoint map instead of a Hahn-Banach argument. The item with the constant `K` is now (5.1), p. 7. Called "standard duality" | (1)<=>(3) for general `Y`; (4)=>(1) |
| 13 | Proposition 10 | p. 8, l. 325-331 | New: sufficient condition on a target space `X` | the last three lines |
| 14 | Corollary 11 (a), (c) | p. 8-9, l. 339-372 | Corollary 2 (iv), (v). Both now follow from Proposition 10. (c) no longer needs infinitely many copies on disjoint intervals. The maps `j` and `e` are the audited ones, for `n` a power of 2 | `n N = 2^q`; the two norm estimates |
| 15 | Corollary 11 (b) | p. 8-9, l. 343 and 351 | Corollary 2 (vi), with `c_{d_k} >= 4^k` | short |
| 16 | Corollary 12 | p. 9, l. 379-385 | Corollary 2 (vii); it refers to the first part of the proof of Proposition 5 | short |
| 17 | Corollary 14 | p. 10, l. 420-434 | Corollary 5, now for arbitrary contractions `T_1`, `T_2` with `T_1 Gamma = Gamma T_2`; the diagonal is extended with Sz.-Nagy's dilation theorem. Audited: the functional calculi of the diagonal entries are assumed to extend | the last six lines |

Unchanged in content: Lemma 4 (Paley's inequality, p. 4; audited in Step 2 (d)), Corollary 9 (p. 8; Corollary 2 (i) to (iii)), Theorem 13 (p. 10; Theorem 4, same bound `2e ||delta|| ||pi_2||`).

Statements that until now no other agent has checked in the present form: numbers 1, 2, 6 to 10, 12 (for general `Y`), 13, 14 (use of Proposition 10), 17. Lemma 2 and Proposition 5 have been proved in nearly the same form by the blind agent.

Numbers that can be checked quickly: `50 e^{-5} = 0.337`; `4 + ... + 4^n = (4^{n+1} - 4)/3 < N/3`; `2 * 7 = 14`, `3 * 14 = 42`, `4 * 42 = 168`; the smallest admissible `n_0` is 33358 (computed; the paper does not name it).
`checks/kernel.py` tests Lemma 6 for `n = 1, ..., 7` (all coefficients, degree, `||rho||_1`); output in `checks/kernel_out.txt`. The paper does not mention it.

## 2. Your fixes 1 to 4 and the optional ones

| Fix | In the paper | In CONSTRUCTOR.md |
|---|---|---|
| 1. Literature wording, unread sources | p. 2, l. 82. Named: CBMS 60, LNM 1618, Israel J. Math. 77 (1992) and 54 (1986). Not named: Trans. Amer. Math. Soc. 286 (1984), because I have now read it from the first to the last section in a machine-read text with damaged formulas; it does not mention `B(l^2)` as a target | status line; end of Section 8 |
| 2. Scope; Pisier 1997 | p. 2, l. 80; p. 3, l. 91 | status line; "Scope" at the end of Section 1; Section 7 |
| 3. Pisier's operator with the transpose of the shift | p. 10-11, l. 436. No identification is needed, because Corollary 14 holds for arbitrary contractions | after Corollary 5 |
| 4. Dyadic BMO modulo constants; duality up to an equivalent norm | p. 8, l. 333-337; p. 9, l. 374 | Corollary 2 (v) |
| 5 (optional). Step 2 (c) shorter | (3.2) | not changed |
| 6 (optional). Core without matrices | p. 2, l. 85, "The idea" | not changed |

In CONSTRUCTOR.md nothing else was changed, except for one remark in Section 7 that points to the better exponent in the paper. The proof of Theorem 1 there is the audited one, letter by letter.

## 3. Text without new mathematics

- p. 1-2: upper bound `C log d` from Bourgain's Corollary 2.6 (i); "What was known", with citations by theorem or page. All citations were compared with the sources by me only.
- p. 2: `u` maps 1 to 0, so it is not a homomorphism; `u` is not completely bounded.
- p. 2: "Credit". It says that Lemma 3 is not claimed to be new, and which parts are new "as far as we know".
- p. 3: "What stays open". The bound is called "not optimized".
- p. 8 and p. 9: the contrast sentences after Corollaries 9 and 12, cited from Bourgain's paper (pp. 5, 45, 46).
- p. 9: duality of dyadic `H^1` and `BMO`, with a reference to the remarks after Theorem 2.2 in Pisier's paper of 1997.
- p. 11: last paragraph of Section 6. The extension for Pisier's own symbols is called implicit in his Remark 3.1.
- p. 11: "Provenance". Please check the sentences on the audit and on the blind reconstruction:
  the second agent "found no error in the proofs and asked for corrections of some remarks, which have been made"; the list of what was added after the check; the list of what was taken from the proof of the third agent (Lemma 2, the average over `zeta`, (3.2)).

## 4. New file SHEET-TEXT.md

Texts for the problem sheet and the status files. Please read the block (a) (theorem, "What it answers", "Idea of the proof", last paragraph) and the short proof of the equivalence in (c), item 3, which is not in the paper in this form.

## 5. Changes after the reading of the paper (`AUDIT.md`, Section 9)

Verdict of the reading: VALID WITH MINOR FIXES, the fixes concern the text only. All required changes and all optional changes were entered. Nothing else was changed.

| `AUDIT.md` | Place | Change |
|---|---|---|
| R1 | Paper, "Provenance", p. 11, l. 441 | Two sentences inserted: the second agent read the whole paper in this form, found no error in the proofs, and asked for small changes of the text |
| R2 | Paper, "What was known", p. 2, l. 78 | [Pi92] is cited for the shorter proof, with p. 2 as the place of the statement only |
| R3 | Paper, "Credit", p. 3, l. 88 | "the space `X_n`, whose norm is the maximum of the two corresponding norms" |
| R4 | SHEET-TEXT.md (a), last paragraph | Text of the auditor |
| R5 | SHEET-TEXT.md, note 1 and (d) | Texts of the auditor; note 1 rewritten; both possible dates named for recorded_results.yaml |
| 9.10, 1 | SHEET-TEXT.md (a), "Idea of the proof" | "nearly cancel the coefficients" |
| 9.10, 2 | Paper, "Provenance", p. 11, l. 441 | Proposition 5 for a general function `rho` is credited to the third agent |
| 9.10, 3 | Paper, p. 8, l. 320 | "Section 6, Remark (2), p. 45" |
| 9.10, 4 | Paper, "Credit", p. 2, l. 88 | "with the constant `2 nu` in place of `nu`, where `nu` is the degree". The last five words are mine, because `nu` is defined only in Lemma 6 |
| 9.10, 5 | Paper, "What stays open", p. 3, l. 91 | "With the constants of our proof the bound exceeds 1 only for log d > 6*10^7." Computed again: (4.2) gives more than 1 from n = 48 111 170 on, and then log d is at least 6.66*10^7 |
| 9.8, (c) 3 | below | Text with constants. SHEET-TEXT.md (c), item 3, now points to it |

A comparison with `audit/p027_paper_reviewed_f1f1e1cf.tex` shows changes in five lines only (78, 88, 91, 320, 441). The abstract, Theorem 1 and Sections 2 to 6 are the same letter by letter, except for the place in 9.10, 3.

Final files: tex sha256 `d1d2793fed479ab340395694297c323972574b08b925194f10cf3f478a05673b`, pdf sha256 `4c08bb30dc188f01e62800ed0b60f97ab4fc2ec187bd6f75d8956770ca60c082` (11 pages). SHEET-TEXT.md sha256 `6924a525a9b45f81b991daa559c3f459ed3ba63a46063dad411ce1932548f2ca`.

**The step with constants in SHEET-TEXT.md (c), item 3** (text of the auditor, `AUDIT.md`, Section 9.8; I checked it). Here `A`, `C(T)`, `M_n`, `S_1^n` are as there, and `(E tensor_pi S_1^n)^* = B(E, M_n)` with equal norms.

```latex
With constants: let \(i_n\colon A\mathbin{\widehat\otimes_\pi}S_1^n\to C(\T)\mathbin{\widehat\otimes_\pi}S_1^n\) be the canonical map and \(K\ge1\). Then \(\|i_n(t)\|\ge K^{-1}\|t\|\) for all \(t\) if and only if every operator \(v\colon A\to M_n\) has an extension of norm at most \(K\|v\|\). If the inequality holds, then \(i_n(t)\mapsto v(t)\) is a functional of norm at most \(K\|v\|\) on the range of \(i_n\), and a Hahn--Banach extension of it is the operator we need. Conversely, \(\|t\|=\sup_{\|v\|\le1}|v(t)|\le K\|i_n(t)\|\), because \(v(t)=V(i_n(t))\) for an extension \(V\) of \(v\) with \(\|V\|\le K\).
```
