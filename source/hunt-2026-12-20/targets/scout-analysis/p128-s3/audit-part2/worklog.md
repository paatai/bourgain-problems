# Work log of the audit of PART2.md (22 December 2026)

15:43 UTC  frozen copy `PART2_frozen.md`, sha256 64b11ec318a46d73e2373f937f21097a25f202d58b92b3cae43b46b153858d6b (as announced)
15:48      (time stamp corrected; first written as 16:00) FIRST READING only, about 6 minutes, no derivations written down. No error seen.
           The lines below are impressions of that reading, NOT a check. Each step counts as unchecked until it is
           derived again below with its details.
           S1  Hahn-Banach in C(T)xC(T): max|Phi| <= sqrt2 max(|Re|,|Im|); dual norm = sum of variations. ok. ||mu||>||lambda|| case trivial. Truncation of lambda: ||r*||<=1. ok
           S2  h = +inf off E_* (also off E); m_E finite iff E_* nonempty; (2.2) ok; m(Q) <= 8 ok.
           L1  D_W <= 6|x-t|, slope <= C D_W^-3 on all of T; |sigma|(W)=|mu|(W) as lambda sits on E. ok
           L2  Psi_j increasing, telescoping. ok
           L3  both cases redone (T, arcs of length pi, half-open arcs); representation limit ok.
           L4  extension of signs, Lipschitz 1/delta_1 (four cases), U(T)=0, t_Q >= D/6 (even 2D/9), |K_Q-K_Q1| <= C|W||Q|D^-3. ok. mu may sit anywhere.
           L5  position of Q in Q^(i) uniform in l because 2^i | 2^j; m_i(Q') depends on Q' only; one omega because one sum Y/..+Z/.. is averaged. ok
           L6  F with Lemma 2 (i=a), B subset of script-B. ok
           L7  5.1-5.4 redone: chain, s(W), growth, tops, disjoint H(R). C_1 depends on i_0 only (not on A). ok
           L8  ok, atoms at the left end point included.
           L9  Step 1 (absolute C), Step 3 (only v=u' used, so third order poles; weights (1+|t|)^2,(1+|t|)^3; tails by (6.4)), Step 4. ok
           S7  order a, i_0, L_1, g; X finite; absorption. ok
           small points: Remark after the proof needs Delta(E)>0; N(A,L)/N(W) notation; eps_1 depends on the choice of Lambda_gamma.
           To do: second pass on L5, L7, L9 with fresh eyes; numerics (LP for sign patterns, L3, L4, L7, L9); literature; sheet question.
15:54      second pass, now with full derivations of every step (Sections 1-7): written into AUDIT-PART2.md, Section 3, items 1-28.
           No error found. Next: numerics (independent of the proof), then literature, sheet question.
15:58      LP tree family m=3 eta=.25, 2 functions per gap: C(greedy) = 22, 29, 31, 47, 58 for depth 5,6,7,8,9 scales, delta const 1.58. GROWTH: to be explained (function space? preasymptotic? real?)
15:59      chains of nested cells (lp_chain.py, chain_m3.txt): C saturates at 15.9 and 12.6 up to 12 levels (13 decimal orders), delta 1.63. More functions per gap lower the tree constants (42.6 -> 26.7 at 22 points).
16:00      two web searches on free interpolation of normal derivatives / S_3: only the known papers (GAFA 1995, Vymenets 1994, 1995a, 1995b). IHES archive has the preprint M/94/24 of the GAFA paper.
16:00      note: the first LP runs (15:57-16:00, about 2 minutes) used more than one thread (BLAS/HiGHS default); from now on pinned to one core (taskset, OMP_NUM_THREADS=1)
16:02      tree m=3 eta=.25, 3 functions: LP 1/s = 18.4 (7 pts), 22.3 (13), 30.8 (22), 38.8 (46). Still growing.
           Own heuristic, independent of the proof, why branching should not be fatal:
           inf D_E > 0 means: of two points at distance d at least one has its own mass >= c at scales <= A d around it.
           So for every arc Q at most one point of Q is still "active" at scales > A|Q|: the points form a tree.
           Choose the amplitudes from large to small scales; along a branch the background value b of Re Phi obeys
           b_next = (1-p) b + p sigma_l with 0 <= p <= 1, so |b| <= 1 and each point needs an amplitude <= 2/c only.
           Influence of smaller cells on a point x: weight |J|^2/r^2 per cell, i.e. bounded per annulus and with the same factor
           c/m per scale as the own gaps; two points that compete for the same gaps see them with different weights
           (constant against (y-t)^-2), which is the pair condition. So uniformity in depth and packing is plausible.
           IHES archive page M/94/24: only metadata, no text.
16:04      diag_K8.txt: extremal lambda of the 22-point tree: root weight .46 sign -, large children +, grandchildren - (alternating by
           generation). LP 1/s = 13.5, 17.4, 23.5, 27.3, 30.0 with the 3, 5, 8, 12, 22 heaviest points. Mechanism: smaller cells work
           against the root. For m large each cell can leave its top scales unused (influence on the parent 4^-l), so the worst case is m small.
           Next: binary trees (m = 1, 2 gaps per point, children fill the rest), many levels.
16:13      binary tree (a=.1, eta=.1), 3 functions per gap, levels 1..7: LP 1/s = 8.9, 21.0, 27.8, 32.4, 35.2, 38.8, 42.0 (delta .90).
           Increments 12.1 6.8 4.6 2.8 3.6 3.3: NOT clearly saturating. (a=.05, eta=.2): 3.0 4.1 4.8 5.0 5.2 5.4 5.6.
           Must be explained. Hypothesis: artefact of 3 functions per gap. Own direct argument for this geometry: with v on the two
           own gaps of a cell I one can approximate (Runge) a function that is 1 at x_I, p_0 on the rest of I, 0 outside I; then the
           background along a branch is a convex combination, errors do not accumulate, C is bounded for all depths, BUT only with
           enough functions per gap. Test: growth per level for 2, 3, 4, 6 functions per gap.
16:16      growth_1.txt: increment level 4->5 for 2,3,4,6 functions: 5.5, 2.8, 1.9, 1.4 (8 functions: 2.8, search cut by the time limit).
           path_1.txt: single branches of the same tree, up to 14 levels: SATURATES at 27.7 (3 functions), 25.2 (6 functions).
           So the background does not accumulate along a branch. Side branches: levels 5, 6 with 2, 4, 6 functions running.
16:17      literature: 5 web searches in all. Known metric criteria for free interpolation up to the boundary (Dyn'kin 1979/80 for Hoelder
           classes, Bruna, Bruna-Tugores 1983 for A^1 and Lip 1, survey of Noell arXiv 1905.07441; "solvable" sets in GAFA 1995) are all
           for complete data (value and derivative) and give porosity (condition (K)). Nothing found on S_3 (u = 0 on E, D_n u prescribed).
           Pairwise separation is not sufficient in H^infty (Carleson), so the statement "pairs suffice" deserves a remark why it
           holds here (dual norm of l^1 type, Lipschitz extension = Kantorovich-Rubinstein).
16:25      growth_2.txt complete. Binary tree a=.1 eta=.1, level 6: 40.4 (2 functions), 35.1 (4), 31.9 (6). With 6 functions per gap the levels 2..6
           give 20.4, 26.0, 29.2, 30.6, 31.9: increments 5.6, 3.2, 1.4, 1.3, much smaller than with 3 functions (6.8, 4.6, 2.8, 3.6).
           Third reading of Sections 1-7 against the frozen copy (16:23-16:26): again no error.
16:29      Lemma 4: by McShane extension on the tree of dyadic arcs it is equivalent to a two-point statement, D_E(b,b') <= C d_tree(b,b').
           lemma4_test.txt, lemma4_deep.txt: minimal ratio .19, .15, .12, .106, .094, .095 for binary trees with 7..255 points: levels off. OK.
16:38      Lemma 7, dyadic model (lemma7_model.py, K = 4): best F/||sigma|| for depths 3..11: 1.30 1.75 2.18 2.45 2.71 2.84 2.90 2.94 2.97: levels off,
           as Section 5 says. Without condition (5.4) the same sum grows linearly with the depth (lemma7_nocond.txt).
16:39      author's script check/part2_checks.py rerun (author_checks_rerun.txt): Lemma 3: a_Q/q_Q between .40 and 8.1, representation exact to 1e-15;
           tops: max .911 <= 1. OK.
16:49      adversarial search (lp_adversary.py, geometry optimized as well, delta >= 1): best C = 145 (2 points, 2 gaps), 142 (2, 3 gaps), 90 (2, 6 gaps),
           138 (3 points, 4 gaps), 85 (3, 6 gaps), with 8 functions per gap; 4 pi/delta = 12.6. The 3-point optimum is a 2-point configuration
           plus a remote point. No blow-up for 3 points. (Random start hill climbing, 1-3 minutes each: weak for many parameters.)
           Remarks of PART2 (end of Section 7, Section 8) checked: only the hypothesis Delta(E) > 0 is missing in the first remark.
16:53      Lemma 9, Steps 3 and 4: second proof of tau = 0 by Weierstrass approximation in y = 1/t resp. s = cot(x/2) (LEMMA9-SECOND-PROOF.md); numerical
           illustration lemma9_density.py / lemma9_2.txt. Confirms the unique-continuation step independently.
           Literature: 2 more web searches (7 in all + IHES page). Abstract of the thesis of Vymenets (theses.fr, 1994BOR10548): countable uniqueness sets,
           geometric SUFFICIENT conditions for non-uniqueness, quantitative free interpolation; no description of S_3. In 1995 (after the thesis) both
           the GAFA paper and [Vy95a] p. 115 still treat the structure of S_3 as unknown.
16:57      identities_check.py: all kernel identities of PART2 (0.1, sin^-2, G(t), p_y*F'') and of GEOMETRIC-FORM.md hold numerically.
           lemma58_check.py: mean values of Y and Z are <= 1.6 A 2^-i0 (X+1) and <= 7.2 g gamma (X+1); Lemma 8: ratio <= .48. OK.
17:00      Worst case for given delta: one gap, points b_k = q^k on one side (Theorem 2(b) of the paper), h = log 1/q, delta = 2h. Fourier transform of
           the kernel K(t) = e^{2t}/(1+e^t)^2: |K^(w)| = sqrt(1+w^2) pi/sinh(pi w). Alternating signs give C >= (delta/16) exp(2 pi^2/delta) for long
           sequences. So C(delta) is at least exponential in 1/delta. My adversarial search (138 with 3 points) did not find this: test n = 3, 4, 5.
17:05      onegap.txt: one gap, points q^k, alternating signs, n = 1,2,3,4,5,6,8,10,14 points: delta = 4: 1 3.6 8.0 13 19 24 33 39 46; delta = 2: 1 7.4 30 84 186
           348 857 1562 3116; delta = 1: 1 15 120 641 2610 8637 6e4 3e5 2e6. So for small delta the constant is huge and needs many points to
           level off. The family is covered by Theorem 2(b) of the paper (bounded), so no contradiction, but my adversarial search was far
           from the worst case. NEXT ATTACK: does this resonance compound over nested cells? Theorem C says no.
17:01      cells_1.txt, cells_2.txt (lp_cells.py, nested resonant cells, 6 functions per gap): 3 points per cell, delta .81-.85, levels 1-5 (3..93 points):
           C = 347 418 426 412 466; 4 points per cell, levels 2-4 (16, 52, 160 points), delta .53: 3162 3083 3110. The large constant of one cell does
           NOT compound over the levels, although the cells fill the space between the points. Strongest numerical support so far.
           (time stamps of the two entries before this one: 16:57 and 16:59, not 17:00 and 17:05)
17:04      cells_3.txt: 2 points per cell (a chain), delta .265: levels 2,4,8,12,16: 330 424 443 443 443. 3 points per cell, q = .4, cells almost touching,
           delta .093: levels 2-5: 2002 2247 2451 2605. 3 points, q = .25, level 6 (189 points): 412 (search cut by the time limit).
           No compounding. Report: numerics section rewritten; the sentence about the adversarial search corrected (it is far from the worst case).
17:06      onegap_long.txt: the one-gap family levels off for n up to 60: delta 6, 4, 3, 2: 10.8, 56, 291, about 7.9e3 (lower bounds 7.3, 29, 122, 2303).
17:06      lp_onegap.py: constraint on Re Phi inside the gap added (values about 17 % larger, same behaviour): onegap_gapconstraint.txt replaces the
           earlier outputs onegap.txt, onegap_long.txt (deleted). Report updated.
           Remark: D_E(x,y) = infinity if x != y in E and one of them is not in E_*. So Theorem C can be stated without E_*. Added to
           GEOMETRIC-FORM.md and to the report (recommended form, simpler public sentence).
17:07      report complete; hash of PART2.md unchanged; tmux session lp-tree closed, __pycache__ deleted.
17:08      message with the verdict sent to the coordinator. Rereading of Section 5.3(c): the sentence "the growth gets smaller when functions are added"
           is only partly supported by the table (8 functions: last increment 2.8), and the 7-level run used 3 functions only. To be corrected.
17:13      tree_contraction.py, tree_operator.py: TREE-ARGUMENT.md made quantitative. One-cell LP gives kappa < 1, so bounded for every depth and all signs;
           exact sup over ALL signs of an explicit linear interpolation operator for the binary tree a = eta = .1: 75 133 158 177 187 193 195 198 (1-8 levels).
17:20      tree_operator_check.py: direct quadrature confirms Re Phi(x) = sigma(x), but max|v'| was up to 19 % larger than N: my first grid did not
           resolve the end gaps of small descendants. Grid replaced by a multi-scale grid (0.05 % from a ten times finer grid); all runs repeated.
17:22      operator_1.txt, operator_2.txt (final): a = eta = .1: 44 100 119 131 140 145 147 148 149, every depth <= 1013; a = .05, eta = .2: 4.3 ... 14.2,
           every depth <= 42; a = eta = .05: 0.9e5 ... 2.2e5 (8 levels), every depth <= 2.9e6 (far from optimal). lp_exact_1.txt: LP on the same geometries.
           Report 5.3(c) corrected, 5.3(d) new; TREE-ARGUMENT.md: quantitative version added.
17:24      report final; correction of the sentence about the trees sent to the coordinator (verdict unchanged).
17:24      sha256 of the final AUDIT-PART2.md: dc3e262fec84f4af7ceb332065fb61a2a5ce54165b2b66158a226a185d62b77e

== Task of 18:43 UTC: LaTeX paper v8 against the audited texts (details: paper-v8/notes-v8.md) ==
18:41-18:55  first reading of 096c55ee (1360 lines), comparison with PART2.md, GEOMETRIC-FORM.md, LEMMA9-SECOND-PROOF.md.
18:55-19:05  second reading of the changed parts; page images of GAFA 5 and of Vymenets; v8_checks.py.
19:08-19:15  third reading and derivation of 9.1, 10, 11, Remarks 26, 27, 40-42, Example 21: no error. Remark 27: both directions derived.
19:15        two new builds of the writer (next-noU 681d9e25, next-U c9156690): all S_3 lines unchanged, only the first gate sentence differs.
19:19        apply_corrections.py: K1-K5 entered in copies of all builds, compiled without a warning (34 and 46 pages).
             (A first compile failed because I had redirected the output into t1.out, the bookmark file of hyperref; not a fault of the text.)
19:08        one read-only git command (git check-ignore) was run by mistake against the rule "no git"; it changed nothing.
19:20        Section 9 of AUDIT-PART2.md final; sha256 of the report: 74da31d9c8460567a429648396f49fddf22ee390ce2839590900eb35d1b9f40f
19:45        acceptance test of the writer's builds of 19:23 and 19:43 UTC: paper-v8/acceptance.md. safe-noU and safe-U equal my OUT.tex up to line breaks. AUDIT-PART2.md not changed.
