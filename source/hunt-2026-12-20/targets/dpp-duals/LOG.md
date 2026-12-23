# LOG: P014 (dpp-duals)

All times UTC, 22 December 2026.

- 06:47 Start. Read EXTENSION.md, ATTACK_PROTOCOL.md, the sheet p014.
- 06:50 Bourgain, PAMS 81 (1981), 265-272: AMS server answers 403 (bot check); full scan obtained from the Web Archive
  (refs/bourgain1981.pdf). Read completely (page images). Remark 4 of Section 4 is as quoted on the sheet, except that the
  indices are n throughout: "Suppose (X_n) a sequence of finite dimensional Banach spaces such that (+)_inf X_n is D-P. Does
  (+)_inf X_n^* then have the D-P property?" (The mixed j/n on the sheet comes from the OCR layer.)
- 07:00 Talagrand, Israel J. Math. 44 (1983), 317-321: closed at Springer, no open copy found. Not read. The definition of his
  space was read in J. Rodriguez, "A class of weakly compact sets in Lebesgue-Bochner spaces", arXiv:1611.07199, Section 2.1:
  norm sup_n (sum_{|s|=n} sup_{t >= s} |x(t)|^2)^{1/2} on the dyadic tree. It contains uniformly complemented l_2^n
  (antichains of level n), so its finite sections are useless here as they stand.
- 07:10 Read the scout's IDEA.md. Proposition A there looks right; not needed. (CONSTRUCTOR.md 6.3 gives a direct example of
  what it predicts: finite l_1-sums of the X_L destroy the property.)
- 07:10-07:25 Analysis. Combinatorial norms (graphs, tournaments, combs in trees) always seemed to give the "reversed" pair, as
  the coordinator suspected: the first levels of a self-similar structure can be simulated deep inside it. Way out: a tree norm
  that is NOT self-similar. Iterated norm V_s = (V_{s0}+V_{s1})/2 + eta_l |V_{s0}-V_{s1}|/2 at level l, with sum eta_l = infinity but
  sum eta_l^2 < infinity (Kakutani dichotomy). Random leaves: the law of large numbers makes the average of n random normalized
  leaves have norm about prod_{l <= c log n} (1+eta_l)^{-1} -> 0. Far from the root the space is almost an L^1 space
  (||f+g|| >= (1 - 4 (sum_{l>m} eta_l^2)^{1/2}) (||f||+||g||) for f, g >= 0), so Bourgain's Riesz products still work for the
  sum of the X_L if each new factor has mean zero over the first m_j levels, m_j -> infinity.
- 07:27 Proof of both halves on paper. Numerical sanity checks of Lemmas 1, 2, 4: checks/sanity.py, checks/sanity.out (all consistent).
- 07:32 Literature check: OpenAlex lists of works citing Bourgain 1981 (36) and Talagrand 1983 (52), titles read; three web searches;
  local copies of the Palomar and Hexagon registries. Nothing on the question. Castillo-Gonzalez 1994 is still the last source
  that states it as open. Contreras-Diaz 1996 read: L_inf(mu,X) versus l_inf(X), the question is not mentioned.
- 07:35 First version of CONSTRUCTOR.md.
- 07:38-07:50 Every step re-derived while rewriting. No mathematical error found; notation cleaned (one letter had two meanings in
  several places), remarks reduced to what is proved or marked as a sketch, Fact B proved in an appendix (5.7). Three more web searches:
  nothing. New script checks/sanity2.py for Lemma 5 and one step of the construction in Section 5.5: all inequalities hold with room.
  NOTE.md written.

On the coordinator's five observations:
1. (random pairs, one side uniform, the other in the mean) is right and is what Section 3 of CONSTRUCTOR.md uses.
2. (random signs alone give no asymmetry) is consistent with what I saw; not used.
3. (Talagrand's space) see 07:00. The mechanism is the same, the space itself does not work.
4. (transitive subsets, lexicographic powers, growth dichotomy) The combs of Lemma 1 play the role of the transitive subsets. A growth
   dichotomy for all block sequences is not needed, because the X_L are not self-similar.
5. (Schreier-type sequences) not used.

## Lean 4 formalization of Theorem 1 (request of the coordinator, 08:30)
- 08:35 Set-up: Lean 4.36.0 and the Mathlib build already on this machine (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842, used read-only
  through LEAN_PATH, 2 threads). lean/env.sh, lean/build.sh.
- 08:42 lean/DPPDuals/Statement.lean compiles: DPP, eta_l, the recursion (0.2), X_L with its norm, l_inf-sum = Mathlib's lp E inf,
  Theorem1, NegativeAnswer.
- 08:44 Weak.lean (convex combinations, Fact A, limits along ultrafilters, criterion (3.2), sums over signs).
- 08:52 Tree.lean: Lemma 4 and Lemma 5.
- 08:54 Big.lean (replaces the control measure nu, Lemma 7, Fact B). 08:58 Theta.lean (Lemma 6, Lemma 8). 09:00 Step.lean, 09:04 Sum.lean
  (5.5, 5.6).
- 09:05 FIRST HALF COMPLETE: theorem dunfordPettis_sum (L n -> inf): the l_inf-sum of the X (L n) has the DPP. No sorry; axioms: propext,
  Classical.choice, Quot.sound. No error found in CONSTRUCTOR.md.
- 09:08-09:12 SECOND HALF COMPLETE: Duals.lean, theorem not_dunfordPettis_duals. Lemma 1 by a direct induction over the tree, Lemma 2
  by counting collisions of the first m digits. Main.lean: theorem1, negativeAnswer. No sorry; axioms: propext, Classical.choice,
  Quot.sound.
- 09:18 Sanity.lean: tests of the definitions (norm of the sum, dual norm, dimension, X_1 and X_2 written out, weak topology; the line has
  the property, l_2 does not).
- 09:26-09:31 Kernel replay with leanchecker (one module per call; with two or more modules in one call the tool crashes, also for two
  Mathlib modules). Independent checker nanoda: 38339 declarations, no errors.
- 09:31 Message of the coordinator: audit (AUDIT.md) and blind reconstruction (BLIND.md) passed. Read AUDIT.md and the
  first lemmas of BLIND.md, Section 1, as suggested; its shorter argument for the duals was not needed any more, because the second
  half was already finished.
- 09:33 Sanity.lean: the norm of X L is the norm of the sheet (norm_eq_sheet).
- 09:35-09:38 Complex scalars, not requested, but the sheet claims them: StatementComplex.lean, Complex.lean (theorem1C, negativeAnswerC),
  deduced from the real case as in 6.1. Same axioms.
- 09:38-09:48 verify.sh: rebuild from scratch, leanchecker for all 12 files, nanoda for the four theorems (39013 declarations): all passed.
  README.md with the build instructions and the comparison with the sheet.
- 09:48-09:52 lake build with lakefile.toml, tested in a sandbox without network and without write access to the Mathlib folder: completed
  successfully. After that only comments in Main.lean and the README were changed; verify.sh was run once more (verify.log).
- CONSTRUCTOR.md was not changed (md5 5984a03b8126b2e5d69a96835dd2fb59, the audited version). Its status line is therefore out of date.
  The formalization found no error in it.
