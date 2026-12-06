# PAPER_AUDIT: hostile audit of `paper/monotone_pnt/monotone_pnt.tex`

Object: `paper/monotone_pnt/monotone_pnt.tex` (571 lines) and its compiled PDF (12 pages). Audited against
`AUDIT.md`, `AUDITOR1.md`, `AUDITOR2.md` and `BLIND1.md`, with `CONSTRUCTOR.md`, `NUMERICS.md` and `STATUS.md` used
for provenance. The sources were Bourgain's arXiv TeX (1211.6760v1) and the saved preview of journal pp. 297-298.
Line numbers refer to the .tex file as it stood at audit time. The auditor did not edit the paper and did not
commit anything. Scratch computations were done in `/tmp/paper_audit_mpnt/` only.

## 0. Overall verdict

**VALID WITH FIXES.**

- Every theorem, proposition, corollary and lemma matches its audited counterpart, or is a correct, fully proved
  refinement of it.
- Every proof is complete.
- No mathematical gap was found.
- Four required edits are listed in Section 6 (R1-R4). They are statement or wording corrections, and none of
  them changes any result.
- Proposition 6.2 is new, and this hostile audit rates it **VALID** (Section 2). Under PROTOCOL it stays in the
  paper only if the running blind reconstruction also rates it VALID. Section 7 lists what to remove if it
  does not.

## 1. Fidelity, item by item

| Item (lines) | Audited counterpart | Verdict |
|---|---|---|
| Theorem B (47-52), p. 298 quote (55-57) | STATUS §1b; journal preview pp. 297-298 | VALID |
| Quote of Proposition 2 (63-70) | arXiv §2, (2.4) | VALID WITH FIX (R4) |
| (P2) and its equivalence with Prop. 2 (71-79) | AUDITOR1, AUDIT | VALID (optional O2, O8) |
| Theorem 1 (84-89); Lemmas 3.1, 3.2; Remark 3.3 (186-236) | BLIND1 Prop. A and Lemmas 2-3; AUDITOR2 (2) | VALID |
| Lemmas 2.1, 2.2 (164-185) | BLIND1 Lemma 1; AUDITOR2 | VALID |
| Theorem 2 (92-98; proof 240-260) | AUDITOR2: constant 6, n >= n_1, n_1 inherits n_A | VALID (optional O4) |
| Corollary 1.1 (102-108) | AUDIT (constant 7) | VALID |
| Corollary 1.2 (110-115) | AUDIT (constant 9, prime-count conversion) | VALID |
| Lemmas 5.1, 5.2, 5.4, 5.5 (276-316, 341-363) | CONSTRUCTOR §§6-8; AUDITOR1 C-4, C-5 | VALID |
| Lemma 5.3 (322-336) | CONSTRUCTOR (parity model) | VALID WITH FIX (R1) |
| Proposition 5.6 (365-381) | AUDITOR1 (sieve on average over shifts) | VALID |
| Lemma 5.7 (385-398) | new projection proof | VALID (complete) |
| Proposition 5.8 (400-429) | CONSTRUCTOR Theorem A' | VALID |
| Theorem 3 (124-130; proof 431-437) | AUDIT: shadow proof VALID; C = 2√2 C_2 + 5 | VALID |
| Remark 6.1 (444-460) | AUDITOR2 (4), (5) | VALID WITH FIX (R2; optional O3) |
| §6.2 Effectivity (463) | AUDITOR2 (3) | VALID (optional O7) |
| §6.3 corrections (466-468) | AUDITOR1 (confirms both slips) | VALID (optional O6) |
| Proposition 6.2 (472-493) | NEW, unaudited before this report | VALID (Section 2); blind check pending |
| §6.5 numerics (495-508) | NUMERICS.md | VALID WITH FIX (R3; optional O11) |
| Open questions (510-515), unate remark (516) | CONSTRUCTOR §10.4 | VALID (optional O5, O12) |

Notes on the specific points requested:

- **Theorem 1.** The statement has G >= 0 arbitrary, F monotone and [0,1]-valued, and δ in [0,1], with no
  hypothesis on the spectrum of F. This is exactly the audited Proposition A in AUDITOR2's form (2). The chain
  is: the sandwich F_J^- <= F <= F_J^+; replacing G by G_J, which is legitimate because G >= 0; Lemma 3.1 for
  the variance term; and Lemma 3.2 for the χ² bias, using E D² = (1+δ²)^m. The proof is complete. The two
  examples in Remark 3.3 were re-checked.
- **Theorem 2.** The constant 6 is unchanged. The statement says n_1 is `depending only on $n_A$ and on the
  constants in the prime number theorem`, and the proof takes n_1 >= max(n_A, n_2), as AUDITOR2 (3)
  requires. The thresholds were recomputed:
  - δ²(n-1) <= 1 holds from log n ≈ 246.7.
  - The sufficient condition 36 n^{-1/7} (log n)^6 <= 1 holds from log n ≈ 258.4.
  - Both agree with the "Effectivity" text, which says ≳ 247 and ≳ 258.5.

  The condition 2e^{-n^{3/7}} <= n^{-2}, used to get V(δ) <= 3n^{-2}, holds for n >= n_1 but is not listed
  (O4).
- **Corollary 1.1 (constant 7).** The proof applies Theorem 2 to f' = x_0 f, which is monotone, vanishes at
  even x, and has 2^{n+1} μ(f') = 2 #{odd x : f(x) = 1}. The even x carry Λ only at powers of 2, contributing
  Σ_{k<n} Λ(2^k) < n. The extra 1 in the constant absorbs this. VALID.
- **Corollary 1.2 (constant 9).**
  - Prime powers cost O(√N), by Chebyshev's bound.
  - Since log p > n log 2 - 2 log n for p > N/n², passing from P = Σ_p f(p) log p to π_f costs
    O(N log n / n²).
  - 6/log 2 = 8.66 < 9.
  - The "in particular" clause holds when μ >= n^{-1/14} (log n)^4: the relative errors are 6/(2 log n) =
    3/log n and 9 log 2/(2 log n) = 4.5 log 2/log n, as stated.
  - VALID.
- **Proposition 5.8 (unconditional reduction).** No (P2) is used inside the proposition; it enters only in the
  proof of Theorem 3. The last term 2n log 2 · min(μ, n^{-4}) is at most the audited 2 log 2 / n³ of Theorem A'.
  This is a correct sharpening, and it was verified.
- **Theorem 3.** C = 2√2 C_2 + 5 comes out of the six terms at lines 428-437. Fix C-1, the μ^{1/4} chain, is
  correctly implemented via I <= min(√n, 2√(nμ)).
- **Quotations.** All were checked verbatim:
  - Theorem B, against journal p. 297.
  - The open-problem passage, against journal p. 298.
  - "we only indicate the main points", against arXiv line 154 and journal p. 298.
  - The (2.28) sentence in Remark 6.1(a), against arXiv line 335.
  - Proposition 2, which matches except for one symbol (R4).
- **Abstract.** "whose proof is only sketched in print" is supported by Bourgain's own journal text (p. 298:
  "we only indicate the main points"). No change is needed.
- **Unaudited strengthenings.** None remain beyond the following, each of which was verified here:
  - Theorem 1 for δ in [0,1] and [0,1]-valued F (also in AUDITOR2 (2)).
  - The last term of Proposition 5.8.
  - The new proof of Lemma 5.7.
  - Proposition 6.2.

## 2. Proposition 6.2, line by line (lines 472-493)

Statement: there is an absolute n_4 such that for every n >= n_4 some f in M_n satisfies
|Σ Λ f - 2^{n+1} μ| >= 2^n / (5 √(n log n)).

1. **Line 480.** An up-set A ⊆ {0,1}^m gives f_A(x) = x_0 · 1_A(x_1, ..., x_{n-1}). This is a product of
   monotone 0/1 functions, so it is monotone, and it vanishes at even x. Hence f_A ∈ M_n. Correct.
2. **Lines 481-483.** By (2.3), Σ Λ f_A = Σ_{y∈A} G(y), and 2^{n+1} μ(f_A) = 2|A|. So
   e(A) = Σ_{y∈A} (G(y) - 2). Correct.
3. **Line 484, up-sets.** T_l is an up-set. T_l \ P_l is an up-set:
   - For y ∈ T_{l+1} this is clear.
   - For y ∈ S_l \ P_l, every y' > y has |y'| >= l+1, so y' ∈ T_{l+1} ⊆ T_l \ P_l.

   The paper's sentence covers exactly the nontrivial case. Correct.
4. **Line 484, difference identity.** e(T_l) - e(T_l \ P_l) = Σ_{P_l} (G - 2) = Σ_{S_l} G - 2|P_l|, because
   G >= 0 vanishes on S_l \ P_l. Correct.
5. **(6.3).** max(|a|, |b|) >= |a - b|/2. Correct.
6. **Line 488, PNT input.** Lemma 2.2 gives Σ_y G = 2^m E G >= 2^m (2 - 1/n) for n >= n_2. Correct.
7. **Line 488, Hoeffding input.** Apply (2.2) with k = m and t = √(m log n). Each tail is at most
   2^m e^{-2 log n} = 2^m n^{-2}, and there are two tails. Since G <= log(2^n) < n log 2, the mass outside W is
   at most 2 n log 2 · 2^m n^{-2}. Correct.
8. **Line 488, prime-power count.** Σ_l |P_l| equals the number of odd prime powers below 2^n, because ι is a
   bijection onto the odd integers in (0, 2^n) and Λ > 0 exactly at prime powers. This count is
   π(2^n) + O(2^{n/2}) ~ 1.4427 · 2^n / n, so it is at most 1.5 · 2^n / n for large n. Correct.
   - Numerically the bound fails for n <= 24 (at n = 24 the count is 1,078,531 > 1,048,576).
   - From π(x) ≈ x/(log x - 1), it holds from about n ≈ 38.
   - Both are consistent with "for large n".
9. **Line 490.** The total is at least
   [2^m (2 - 1/n) - 2^m · 2 log 2 / n] - 3 · 2^n / n = 2^n (1 - 1/(2n) - log 2 / n - 3/n). The proof subtracts
   all |P_l|, not only those with l ∈ W, which is a valid lower bound. Since 1/2 + log 2 + 3 = 4.19 < 5, the
   total is >= 2^n (1 - 5/n). Correct.
10. **Line 492.** |W| <= 2t + 1 <= 2√(n log n) + 1, and the maximum is at least the average. Correct.
11. **Final inequality.** It needs 2^n (1 - 5/n) / (2(2√(n log n) + 1)) >= 2^n / (5√(n log n)), which is
    equivalent to (1 - 25/n) √(n log n) >= 2. This holds for n >= 32 and fails at n = 30. Correct, "for large
    n".
12. **Constant.** The argument gives (1/4 - o(1)) 2^n / √(n log n), which agrees with AUDITOR2's unaudited
    remark. The constant 1/5 has room to spare.
13. **Threshold n_4.** n_4 = max(n_2, the PNT threshold for item 8, 32). It is absolute and effective. The only
    inputs are the PNT and Hoeffding's inequality; no (P2) and no sieve are used.
14. **Numerical sanity** (exact sieve, n = 14, 16, ..., 24):
    - The construction gives max|e| / 2^n = 0.161, 0.171, 0.160, 0.150, 0.147, 0.144. This is 4.9 to 6.3 times
      the target 1/(5√(n log n)).
    - E G >= 2 - 1/n and Σ_W (...) >= 2^n (1 - 5/n) hold at every tested n.
15. **Consequences in the text.** These are lines 32, 134 and 513. The claim θ* <= 1/2 follows because
    2^n / √(n log n) is much larger than 2^n n^{-θ} for θ > 1/2. Correct.

**Verdict: VALID.**

## 3. Hygiene

- **Author.** Line 26 has `\author{Paata Ivanisvili}` only. There is no \thanks, address or email. The PDF
  metadata Title and Author fields are empty. PASS.
- **Disclosure.** It is one line, line 519, with exactly the wording PROTOCOL permits. The two tool names
  appear nowhere else in the .tex or in the PDF text (grep). PASS.
- **Company and publisher names.** None. The publisher imprints are omitted from the bibliography. The series
  titles in IK04, HR74 and MV07 contain society or place names, which are standard parts of the series titles,
  not company names (optional O10). PASS.
- **Emails and URLs.** None; "@" and "http" do not occur in the .tex or in the PDF text. PASS.
- **Leftover material.** There are no TeX comments, no TODO markers and no internal project words (audit,
  blind, constructor, agent) in the .tex. PASS.

## 4. Bibliography spot-check (web, read-only)

Nine entries were checked online. All match: authors, title, journal, volume, year and pages.

| Entry | Source checked | Note |
|---|---|---|
| BD66 | doi:10.1098/rspa.1966.0155 | |
| BS07 | doi:10.1017/S1446788700017511 | |
| RSS96 | doi:10.4064/aa-75-2-119-131 | three authors confirmed on the journal's own page |
| Gr12 | doi:10.1017/S0963548312000284 | |
| B13b | doi:10.1007/s11856-013-0002-2 | |
| B15 | doi:10.1007/s11856-014-1129-5 | its reference list also confirms B13a = Israel J. Math. 194 (2013), 935-955 |
| DMR09 | doi:10.1112/S0010437X08003898 | |
| Rom34 | doi:10.1007/BF01449161 | |
| Ka11 | the blog post "The AC0 Prime Number Conjecture" | dated February 21, 2011 |

- B14 (J. Anal. Math. 124 (2014), 297-307; doi:10.1007/s11854-014-0033-6) matches the saved first-page preview.
- BT96, Hoe63, HR74, IK04 and MV07 are standard references and their data are correct.
- All 16 entries are cited in the text.
- No entry is invented.

## 5. Compile check

The check ran in a copy at `/tmp/paper_audit_mpnt/`, using
`latexmk -pdf -interaction=nonstopmode -halt-on-error monotone_pnt.tex`.

- Exit code 0 after 3 pdflatex passes. The PDF has 12 pages and 393,026 bytes, the same size as the committed
  PDF.
- The log has no errors and no "LaTeX Warning" lines.
- There are no undefined references or citations and no multiply defined labels.
- There are no overfull or underfull boxes, and rerunfilecheck reports a stable .out file.
- Numbering is as intended:
  - Theorems 1-3.
  - Corollaries 1.1-1.2.
  - Lemmas 2.1-2.2 and 3.1-3.2, and Remark 3.3.
  - Lemmas 5.1-5.5, Proposition 5.6, Lemma 5.7 and Proposition 5.8.
  - Remark 6.1 and Proposition 6.2.

  One cosmetic issue: equation numbers look like theorem numbers (O9).

**PASS.**

## 6. Edit list

### Required

**R1. Line 324, Lemma 5.3(i).**
- Current text: `thus $\sum_{|S|\le k}\hat\Lambda_1(S)^2=\beta^2+\eta_n(k)$.`
- Problem: at k = 0 the left side is Λ̂_1(∅)² = 0, while the right side is β².
- Fix: add "for $k\ge1$".
- Impact: the lemma is only used with k+1 >= 3, so no result changes.

**R2. Line 457, Remark 6.1(c).**
- Current text: `a different base of the logarithm in Proposition~2 changes only the powers of $\log n$`
- Problem: the claim is false. Base b multiplies n^{4/7} (log n)^{-2}, and hence n_0(n), by the constant
  (ln b)². The powers of log n do not change; only the constants do. For base 2 the asymptotic constant grows by
  the factor (ln 2)^{-2} ≈ 2.08 (cf. AUDITOR2 (4)).
- Suggested text: "a different base $b$ of the logarithm in Proposition~2 multiplies $n_0(n)$ by $(\log b)^2$
  and so changes only the constants".

**R3. Line 508, §6.5.**
- Current text: `The extremal functions are, up to small modifications, $T_{l+1}\cup P_l$ and $T_l\setminus P_l$ as in the proof of Proposition~\ref{prop:floor}, with $l$ near $n/2$,`
- Problem 1: T_{l+1} ∪ P_l does not occur in the proof.
- Problem 2: the bare sets are not near-optimal. At n = 24, computed here:
  - max_l E(T_{l+1} ∪ P_l) = 0.1419, against the true maximum 0.1704.
  - min_l E(T_l \ P_l) = -0.1441, against the true minimum -0.1744.
  - That is about 83% of the optimum.
- What NUMERICS.md §3 actually reports: its near-optimal set on the plus side is {|y| >= l+1}, together with
  the points of layer l where Λ > 2, minus the points of layer l+1 where Λ < 2 that have no lower neighbour
  with Λ > 2. On the minus side it uses a mirror construction. These reach 97.7% to 99.98% of the optimum for
  12 <= n <= 26.
- Suggested text: "The extremal functions are close to two-layer sets of the type used in the proof of
  Proposition~\ref{prop:floor}: $T_{l+1}\cup P_l$ with part of layer $l+1$ removed, and a mirror construction,
  with $l$ near $n/2$; these reach at least $97\%$ of the optimum for $12\le n\le26$,"

**R4. Line 68, quote of Proposition 2.**
- Problem: the quoted text has `S\ne\emptyset,\{0\}`, but Bourgain's source writes `S\not= \phi`. PROTOCOL
  forbids altering text inside quotation marks.
- Fix: either restore φ, or add after the quote "(we write $\emptyset$ for Bourgain's $\phi$)".

### Optional

**O1.** No change is needed to the abstract's "only sketched in print": it is supported by the journal text (p.
298).

**O2. Line 79.** Make the attribution precise. Current text: `Bourgain deduces Theorem~B from (P2) in this normalization`
- Reason: the arXiv deduction has the slips listed in §6.3 and states the constant 1 (line 54), and the
  journal's pp. 299-307 were not seen.
- Suggested addition: "(in [B14, §3], up to the corrections in Section 6.3); under (P2) Theorem B also follows
  from the lower half of Theorem 2".

**O3. Line 457.** Add a sentence for Theorem 3, to support line 134's claim that "Both theorems" survive the
range n^{4/7-ε}. Suggested: "the same holds for Theorem 3, by Proposition 5.8 with
$k+1=\lceil n^{4/7-\eps}\rceil$". This costs a factor n^{ε/2}.

**O4. Proof of Theorem 2 (§4).** List 2e^{-n^{3/7}} <= n^{-2} among the conditions that define n_1.

**O5. Line 514, open question 3.**
- Wording: replace "asymptotic formula" by "formula $\sum\Lambda f=2^{n+1}\mu+o(2^n)$". Bounded influence
  allows μ → 0, for example subcubes of growing codimension.
- Caution to add: the error terms in [B15, (6.1)] appear to give η_n(k) → 0 for each fixed k (CONSTRUCTOR
  §10.4). That would already answer the question.
  - The required uniformity has not been checked, so the paper should say so, for example: "this may follow
    from the error terms in [B15]; we have not checked the required uniformity".
  - Otherwise the paper risks posing a question that the literature already answers.

**O6. Line 466, §6.3(a).** Note that the o(1) term uses Σ_{j>=1} Λ̂({j}) = o(1). This follows from (P2) by
Cauchy-Schwarz.

**O7. Line 463.** The statement "any constant larger than 3/√2" is true but not sharp. No change is needed.
- Since (1+δ²)^m - 1 ~ δ² m, the choice δ = 3 log n / n_0 gives 3/2.
- The choice δ = c log n / n_0 with c >= 8/7 gives c/2 + o(1).

**O8. Line 75.** Clarify the parenthetical "whether or not ... read uniformly in $n_0$" as follows: "$n_0$ any
function of $n$ below $n^{4/7}(\log n)^{-2}$, with or without uniformity".

**O9. Lines 7-15.** Equation numbers collide visually with theorem-like numbers:
- (6.1) and Remark 6.1.
- (6.2) and Proposition 6.2.
- (6.3) and §6.3.
- (1.1), (1.2) and Corollaries 1.1, 1.2.

Sharing one counter, for example `\newtheorem{lemma}[equation]{Lemma}`, or renaming would avoid this.

**O10. Bibliography.** The series titles are acceptable as they stand. Optionally, order the entries
alphabetically by first author: BS07, BD66, B13a, B13b, B14, B15, BT96, DMR09, and so on. At present BD66
precedes BS07, and BT96 precedes the Bourgain entries.

**O11. Line 508.** "for $5\le n<740$" is true but understated. The exact range with n_0(n) = 0 is
5 <= n <= 742, since X(742) = 0.99980 and X(743) = 1.00016.

**O12. Line 516, unate remark.** Optionally add the one-line reason: reflecting coordinates changes Ĝ(T) only by
signs, so V(δ), E G and E[GF] are unchanged.

## 7. If the blind reconstruction of Proposition 6.2 does not rate it VALID

Remove or modify the following, then recompile and check that no \ref to `prop:floor` or `eq:floor` remains:

- **Line 32.** Delete the last sentence of the abstract: `Unconditionally, the error cannot be $o(2^n/\sqrt{n\log n})$.`
- **Line 134.** Delete from `Conversely, by Proposition~\ref{prop:floor}` to the end of the paragraph, or
  replace it with a statement giving only θ* >= 1/14.
- **Lines 470-493.** Delete §6.4: Proposition 6.2 and its proof.
- **Line 508.** Delete `as in the proof of Proposition~\ref{prop:floor}`; this is already part of R3.
- **Line 513.** Change `Under (P2) we know $1/14\le\theta^*\le1/2$` to "Under (P2) we know $\theta^*\ge1/14$".

## 8. Checks performed

All scratch work is in `/tmp`; nothing was written to the repository except this file.

- `/tmp/paper_audit_mpnt/floor_check.py`: exact von Mangoldt table up to 2^24. It computes E G, the odd
  prime-power counts, |W|, the Hoeffding tail mass, the layer sums, the ratio of the Proposition 6.2
  construction to the target, and the n = 22 example. That example gives μ = 0.2624 and ratio 1.2820, which
  agree with the paper's 0.262 and 1.28.
- `/tmp/paper_audit_mpnt/shapes.py`: compares the two-layer constructions with the table's extremes (R3).
- Recomputed directly:
  - The table column √n · max|E| from the table entries: 0.723, 0.790, 0.802, 0.854 and 0.868. All agree.
  - The range of n_0(n) = 0 (O11).
  - The thresholds in the Effectivity text: 246.7 and 258.4.
  - The table and the "57 families, 2.2·10^{-3}" figure against NUMERICS.md (2.19e-3 at n = 24). Both agree.

# Re-audit of revised version

This re-audit covers the revised `paper/monotone_pnt/monotone_pnt.tex` (570 lines), and all line numbers below refer
to it. Nothing in the repository was changed except this file, and no git command was run. Scratch work is in
`/tmp/paper_reaudit_mpnt/`.

## A. Verdict

**VALID WITH ONE MINOR FIX.**

- R1-R4 are applied and correct.
- Every optional edit that was applied is correct. O9 was not applied; it is cosmetic and remains optional.
- The new Proposition 6.2 (§6.4, lines 470-490) is **VALID**. Every step checks, and every number in the text that
  depends on it is confirmed.
- One proof hint at line 487 fails if read literally. Fixing it is the only remaining required edit (R5, §E).
- The compile and hygiene checks are clean.
- Status under PROTOCOL: the new Proposition 6.2 is a new statement with a new proof. This audit rates it VALID,
  but it counts as PROVED only after a blind reconstruction also rates it VALID. §F replaces the removal list of §7
  in case it does not.

## B. Required edits R1-R4 of the first audit

- **R1, line 324: applied, correct.** The text now reads
  `thus $\sum_{|S|\le k}\hat\Lambda_1(S)^2=\beta^2+\eta_n(k)$ for $k\ge1$.`
- **R2, line 457: applied, correct.** The text now reads `A different base $b$ of the logarithm in Proposition~2
  multiplies $n^{4/7}(\log n)^{-2}$, and hence $n_0(n)$ up to rounding, by $(\log b)^2$, and so changes only the
  constants.` The words "up to rounding" are accurate, because n_0(n) is an integer part.
- **R3, line 505: applied, correct.** The text now reads `The extremal functions are close to two-layer sets of
  the type used in the proof of Proposition~\ref{prop:floor}: $T_{l+1}\cup P_l$ with part of layer $l+1$ removed,
  and a mirror construction, $T_{l+1}\cup(S_l\setminus P_l)$ with part of layer $l-1$ added, with $l$ near $n/2$;
  these reach at least $97\%$ of the optimum for $12\le n\le26$.`
  - Both sides now match NUMERICS.md §3.
  - The 97% figure is consistent with the reported 97.7%-99.98% for 12 <= n <= 26.
  - The sets named in the sentence now do occur in the new proof: T_{l+1} and T_{l+1} ∪ (S_l \ P_l).
- **R4, lines 68 and 71: applied, correct.** The quotation again has `S\not=\phi,\{0\}`, as in the source. The
  gloss `Here $\phi$ is the empty set.` now stands outside the quotation.

## C. Optional edits, and one new sentence in the proof of Theorem 3

| Edit | Line(s) | Status |
|---|---|---|
| O1 | none | No change was needed, and none was made |
| O2 | 79 | Applied, correct; cites [B14, §3] and Section 6.3 |
| O3 | 457 | Applied, correct; see below |
| O4 | 245 | Applied, correct |
| O5 | 511 | Applied, correct; both the wording and the caution |
| O6 | 466 | Applied, correct |
| O7 | none | No change was needed, and none was made |
| O8 | 77 | Applied, correct |
| O9 | 7-15 | Not applied; still optional and cosmetic |
| O10 | 518-568 | Applied, correct; see below |
| O11 | 505 | Applied, correct; the text reads `$5\le n\le742$` |
| O12 | 513 | Applied, correct |

- **O3.** The text uses `$k+1=\lfloor n^{4/7-\eps}\rfloor$`. This is better than the ceiling suggested in O3,
  because it keeps k+1 inside the assumed range of (P2).
  - With this k, the first term of Proposition 5.8 is at most 2√2 C_2 √I n^{-2/7+ε/2}.
  - The other five terms stay at most √I n^{-2/7} log n each, which is o(√I n^{-2/7+ε/2}).
  - So the claim `gives Theorem~\ref{thm:shadow} with $n^{-2/7}\log n$ replaced by $n^{-2/7+\eps/2}$` holds, with
    the same constant for large n.
- **O6.** The words `In both formulas` are a little loose, but they are accurate: each o(1) does rely on
  Σ_{j>=1} Λ̂({j}) = o(1). Acceptable as written.
- **O10.** The bibliography is now in alphabetical order of first author, from Banks-Shparlinski to Romanoff. All
  16 entries are still cited.
- **Line 438, proof of Theorem 3.** The sentence `For $2\le n<n_1''$, \eqref{eq:shadow} holds with a larger
  constant, as $|\E[\Lambda f]-2\mu|\le(n\log2+2)\mu\le n\sqrt I$.` is correct.
  - It uses 0 <= Λ < n log 2 on [1, 2^n) and μ <= ½√I, which follows from μ <= ½ and 2μ <= I (Lemma 5.1).
  - It also uses n log 2 + 2 <= 2n, which holds for n >= 2.
  - The larger constant depends on n_1'', hence on n_A, so it is ineffective like C.
  - Theorem 3 is still stated only for n >= n_1'' (line 125), so the sentence is an aside and changes no statement.

## D. New Proposition 6.2, line by line (lines 470-490)

Notation follows the proof: m = n-1, l = k-1 = ⌊m/2⌋ with k = ⌈n/2⌉, f_1 = f_{T_{l+1}}, Q = S_l \ P_l, and
f_2 = f_{T_{l+1} ∪ Q}. Write e(A) = Σ_{y∈A}(G(y) - 2), so that e(A) equals the sum in (6.3) for f = f_A.

1. **f_1 and f_2 lie in M_n.** Both functions vanish on even x by definition. The map ι(y) = 1 + Σ y_j 2^j sends
   |y| to |y|+1 binary ones. So "more than k ones" means T_{l+1}, and "exactly k ones" means S_l.
   - T_{l+1} ∪ Q is an up-set for every Q ⊆ S_l. Going up from a point of S_l lands in T_{l+1}, and going up from
     T_{l+1} stays in T_{l+1}.
   - A point of S_l fails to be a prime power exactly when G = 0 there. This holds because Λ(1) = 0 and 1 is not a
     prime power, so the case ι(y) = 1 is consistent.
   - For n >= 2 we have 0 <= l <= m, so the sets are well defined. **Valid.**
2. **The difference identity.** e(T_{l+1} ∪ Q) - e(T_{l+1}) = Σ_{y∈Q}(G(y) - 2) = -2|Q| holds exactly, since
   G = 0 on Q. Hence max(|e(T_{l+1})|, |e(T_{l+1} ∪ Q)|) >= |Q|. **Valid.**
   - Checked exactly with a sieve to 2^26, for 2 <= n <= 26.
3. **|Q| >= C(n-1, k-1) - π\*(2^n).** We have |S_l| = C(m, l) = C(n-1, k-1). Also |P_l| is at most the number of
   odd prime powers below 2^n, which is at most π\*(2^n). **Valid.**
4. **The bound C(n-1, k-1) >= 2^n/√(8n) for all n >= 2.** Let P_j = ∏_{i<=j}(2i-1)/(2i) = 4^{-j} C(2j, j). The
   argument has three steps.
   - The factor for i = 1 is ½. For 2 <= i <= j, use (2i-1)² >= (2i-2)(2i). This gives
     P_j² >= ¼ ∏_{i=2}^{j}(2i-2)/(2i) = 1/(4j).
   - If m = 2j is even, then C(m, j) >= 2^m/√(2m) >= 2^m/√(2(m+1)).
   - If m = 2j+1 is odd, then C(m, j) = ½ C(2j+2, j+1) >= 2^m/√(2(m+1)).
   - In both cases 2^m/√(2(m+1)) = 2^n/√(8n).
   - **Valid** for every n >= 2, with equality at n = 2. Exact integer check 8n·C(n-1, k-1)² >= 4^n for
     2 <= n <= 5000: no failures, equality only at n = 2. The product bound was checked exactly for j <= 3000.
   - **Defect in the text.** The hint `by $(2i-1)^2\ge(2i-2)2i$` gives only P_j >= 0 if it is also used at
     i = 1. See R5.
5. **Chebyshev's bound ∏_{p<=N} p < 4^N, proved inline.** The proof is the standard induction.
   - Even N reduce to N-1.
   - For N = 2j+1, the primes in (j+1, 2j+1] divide C(2j+1, j), and C(2j+1, j) <= 4^j.
   - Two facts are left implicit: the base cases N = 1 and N = 2, and the reason C(2j+1, j) <= 4^j. The reason is
     that C(2j+1, j) and C(2j+1, j+1) are equal, and both occur in the binomial sum 2^{2j+1}. Both facts are
     standard.
   - **Valid.** Checked exactly for N <= 3000, and C(2j+1, j) <= 4^j for j <= 2000.
6. **The prime and prime-power counts.**
   - θ(x) < x log 4. With π(x) <= √x + θ(x)/log √x at x = 2^n, this gives π(2^n) < 2^{n/2} + 4·2^n/n.
   - The powers p^ν < 2^n with ν >= 2 have 2 <= ν <= n-1 and p < 2^{n/2}, so there are at most (n-2)2^{n/2} of them.
   - Hence π\*(2^n) < 4·2^n/n + (n-1)2^{n/2}.
   - **Valid.** Both bounds were checked for 2 <= n <= 26.
   - The strict second inequality in (6.3) follows from items 4 and 6, using (n-1)2^{n/2} <= n 2^{n/2}.
7. **Asymptotics.** By Stirling's formula, C(n-1, ⌊(n-1)/2⌋) ~ 2^n/√(2πn); the ratio is 0.99975 at n = 1000. Since
   π\*(2^n) = O(2^n/n), the middle term of (6.3) is (1+o(1)) 2^n/√(2πn). **Valid.**
8. **The threshold 250.** After dividing by 2^n/√n, the claim is 1/√8 - 1/10 > 4n^{-1/2} + n^{3/2}2^{-n/2}.
   - At n = 250: 0.2535534 > 0.2529822 + 9.3·10^{-35}.
   - The function g(n) = 4n^{-1/2} + n^{3/2}2^{-n/2} decreases for n >= 5. The second term decreases once
     n > 3/log 2, and g was checked numerically on 5 <= n <= 2000.
   - So the text's justification `$\frac1{\sqrt8}-\frac1{10}>\frac4{\sqrt{250}}+250^{3/2}2^{-125}$, since
     $4n^{-1/2}+n^{3/2}2^{-n/2}$ decreases for $n\ge5$` is correct. **Valid.**
   - High-precision margins: n = 248 gives -4.5·10^{-4}, n = 249 gives +6.4·10^{-5}, and n = 250 gives +5.7·10^{-4}.
     The threshold could therefore be 249; 250 is a correct choice, not an error.
   - The explicit right side of (6.3) is positive from n = 129 on.
9. **Range of n.** The statement says every n >= 2 and is true for every such n. The middle term is negative for
   n <= 16; computed exactly for n <= 26, it is positive exactly from n = 17. For n <= 16 the inequality therefore
   holds trivially.
10. **Arithmetic inputs.** The proof uses only Chebyshev's bound and counting: no prime number theorem, no (P2) and
    no Hoeffding bound. The claims `whose proof uses only Chebyshev's upper bound for the number of primes`
    (line 134) and `The proof uses about the primes only that they are sparse` (line 490) are therefore accurate.
    The remark's `$O(2^n/n)$` and `$\asymp2^n/\sqrt n$` are correct.

**Updated text that depends on Proposition 6.2.**

- **Abstract, line 32.** `An elementary construction shows that, unconditionally, the error cannot be
  $o(2^n/\sqrt n)$.` This is consistent with (6.3).
- **Introduction, line 134.** The text says the error `is at least $(1+o(1))\,2^n/\sqrt{2\pi n}$ for some $f$`,
  hence `$1/14\le\theta^*\le1/2$` under (P2). Both are consistent, and the upper bound on θ\* is unconditional.
- **Numerics, line 505.** Recomputed with the sieve to 2^26:
  - `$|E(f_1)|<0.01$ for $13\le n\le26$`: true, with maximum 0.00973 at n = 15. The range is correctly stated:
    at n = 12, |E(f_1)| = 0.051.
  - `$|E(f_2)|\approx2|S_l\setminus P_l|/2^n$`: at n = 24 the two sides are 0.1390 and 0.1410.
  - `$\sqrt n\,|E(f_2)|\approx0.68$` at n = 24: the value is 0.6810.
  - `$(2\pi)^{-1/2}-o(1)\approx0.40$`: (2π)^{-1/2} = 0.3989.
  - The data are consistent with max_f |E(f)| ≍ n^{-1/2}.
- **Open question 2, line 510.** `Under (P2) we know $1/14\le\theta^*\le1/2$, the upper bound being
  unconditional, and the data above suggest $\theta^*=1/2$`: consistent.
- **Open question 3, line 511.** Unaffected by the new proposition; O5 is in place.

**Verdict on the new Proposition 6.2: VALID**, subject only to the hint fix R5.

## E. Compile and hygiene

- **Compile.** The revised file was copied to `/tmp/paper_reaudit_mpnt/` and built with
  `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
  - Exit code 0 after 3 passes. The PDF has 13 pages and 398,565 bytes, the same size as the committed PDF.
  - The log has no warnings, no undefined references or citations, no multiply defined labels and no overfull or
    underfull boxes.
  - Numbering: `prop:floor` is Proposition 6.2 and `eq:floor` is (6.3), both on p. 11. All other theorem numbers
    are as before.
- **Hygiene.**
  - The sole author is Paata Ivanisvili.
  - The disclosure line (line 516) is the only place any tool name occurs, once in the source and once in the PDF
    text. The PDF metadata title and author are empty.
  - There are no company or publisher names, no emails, no URLs, no comments and no TODO marks.
  - Nothing remains of the old Proposition 6.2: no `n_4`, no `\sqrt{n\log n}` and no `1/5` bound. Hoeffding and
    Lemma 2.2 are still used elsewhere (Theorem 2 and Proposition 5.8), so they correctly stay.
  - All 16 bibliography entries are cited.

### Remaining required edit

**R5. Line 487, proof of Proposition 6.2.**
- Current text: `note that $4^{-j}\binom{2j}j=\prod_{i=1}^j\frac{2i-1}{2i}\ge(4j)^{-1/2}$ for $j\ge1$, by
  $(2i-1)^2\ge(2i-2)2i$`
- Problem: applied for every i from 1 to j, the hint gives only a product >= 0, because the factor at i = 1 is 0.
- Fix: say "by $(2i-1)^2\ge(2i-2)2i$ for $2\le i\le j$, the factor $i=1$ being $\frac12$". Alternatively, display
  the square of the product as at least ¼ ∏_{i=2}^{j}(2i-2)/(2i) = 1/(4j).
- Impact: none on any statement.

### Remaining optional notes

- **O9** (counter collisions) is still open.
- **Line 487, Chebyshev's induction.** One clause each could state the base cases N = 1 and N = 2, and the reason
  C(2j+1, j) <= 4^j.
- **Line 477, threshold.** n >= 250 may stay as it is; 249 also works and 248 does not.
- **Line 477, small n.** Optionally note that the middle term of (6.3) is positive from n = 17 on. For n <= 16 the
  first inequality holds trivially.

## F. If the blind reconstruction of the new Proposition 6.2 does not rate it VALID

This list replaces §7, whose line numbers refer to the old version. Make the following changes, then recompile and
check that no `\ref` to `prop:floor` or `eq:floor` remains.

- **Line 32.** Delete `An elementary construction shows that, unconditionally, the error cannot be
  $o(2^n/\sqrt n)$.`
- **Line 134.** Delete from `Conversely, the error in \eqref{eq:main} cannot be $o(2^n/\sqrt n)$` to the end of the
  paragraph, or replace it with a sentence giving only θ\* >= 1/14.
- **Lines 470-490.** Delete §6.4: the heading, Proposition 6.2, its proof and the remark at line 490.
- **Line 505.** Make three deletions:
  - `of the type used in the proof of Proposition~\ref{prop:floor}`, rewording the rest of that sentence.
  - The sentence beginning `For the pair of Proposition~\ref{prop:floor}`.
  - The clause `By Proposition~\ref{prop:floor}, $\sqrt n\max_f|E(f)|\ge(2\pi)^{-1/2}-o(1)\approx0.40$, and`.
- **Line 510.** Change `Under (P2) we know $1/14\le\theta^*\le1/2$, the upper bound being unconditional,` to
  "Under (P2) we know $\theta^*\ge1/14$,". Delete `i.e.\ that Proposition~\ref{prop:floor} is sharp up to a
  factor $n^{o(1)}$`.

## G. Checks performed in the re-audit

- `/tmp/paper_reaudit_mpnt/newfloor.py` sieves to 2^26. For each 2 <= n <= 26 it computes E(f_1), E(f_2), |Q| and
  the middle and right sides of (6.3), and it asserts the identity of item D.2 and the bounds of item D.6.
- The inequalities of items D.4, D.5 and D.8 were checked in exact integer or rational arithmetic, with high
  precision for the margins.
- `latexmk` was run on a fresh copy, and the log and the `pdftotext` output were searched with `rg`.
