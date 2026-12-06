# PROGRESS (timestamps PT, UTC-8)

- 2026-12-05 10:35 PT: Project start. Local repo created at /agent/repos/bourgain72 (the requested repo-creation
  tool is not available in this run; persistent mirror at /cursor/stores/bot/bourgain72/). Protocol written.
  Excluded: Bourgain's L1 question handled in arXiv:2407.04835 (Ivanisvili-Stone).
- 2026-12-05 10:50 PT: Harvested publication lists: 128 arXiv papers (arXiv API; TeX sources downloading to
  /agent/work/arxiv), 543 zbMATH Open records (473 with reviews; catalog/zbmath_publications.tsv) and keyword hits
  in reviews (catalog/zbmath_review_hits.md, leads only). Excluded item pinned down: Bourgain 1993 (Israel J. Math.
  84) L1 question on |S|^{-1/2} sum e(j theta) (owner's arXiv:2407.04835).
- 2026-12-05 10:55 PT: Launched 9 catalog workers (background): arXiv 2000-2012 / 2013-2014 / 2015-2022
  (catalog/arxiv_part{1,2,3}.md), problem-list papers and books (catalog/problem_lists.md), memorial surveys and
  "question of Bourgain" attributions (catalog/memorial_and_attributions.md), zbMATH-based non-arXiv papers
  pre-1988 / 1988-1999 / 2000-2007 / 2008+ (catalog/zb_*.md). Heartbeat timer every 45 min
  (sub_3bc1b165-0f2c-414e-b7f6-8241a76d34ad; unsubscribe after the deadline).
- 2026-12-05 10:58 PT: arXiv abstract search (abs:Bourgain AND question/problem/conjecture/asked, ti:Bourgain):
  612 papers, 345 with Bourgain near problem words -> catalog/arxiv_abstract_leads.md. Launched worker to group
  them into distinct problems with status signals (catalog/attributions_from_abstracts.md;
  bc-0bfaff6f-8b67-521b-aaf3-9d908059c2f1). Role templates in prompts/ROLES.md.
- 2026-12-05 11:10 PT: Early status check launched for 3 candidate families (catalog/status_early.md). Coordinator sketch of a general-d extension of Bourgain's d=3 uniformly bounded basis construction: targets/candidates/ubonb_sketch.md.
- 2026-12-05 11:20 PT: Memorial/attribution catalog done (37 entries). Leading early candidate (uniformly bounded ONB of P_N^{(d)}, d>=4) EXCLUDED: solved by Wang-Zhang-Zhu arXiv:2610.29946 (Oct 21 2026; abstract verified). New candidate MEM-002 (BDFKK sumset exponent, M>=4; owner-adjacent), verified open from Hosle arXiv:2606.07946 (June 2026).
- 2026-12-05 11:25 PT: arXiv 2013-2014 catalog done (60 entries, quotes script-verified; several solved in 2026: AX2-027, 044(S^2), 045, 046, 053). Launched status+numerics scout for AX2-003 (quantum-walk eigenvalue doubling).
- 2026-12-05 11:30 PT: arXiv 2015-2022 catalog done (73 entries). Notable: Bourgain-Watt (1709.04340) withdrawn 2023; dimension-free discrete-ball maximal bounds proved 2026 (3 preprints). Candidates AX3-062 (Siegel-mass caps, n=5), AX3-037, AX3-061 (elementary partial answer likely; novelty risk).
- 2026-12-05 11:32 PT: Early status check done (catalog/status_early.md): Rudin's problem solved twice in Oct 2026 (arXiv:2610.14160, arXiv:2610.29946); Bourgain-Lewko E2 items open except the tensor question (Pisier 2017); BKK coalition questions open.
- 2026-12-05 11:35 PT (heartbeat): 4 of 11 catalog/status workers done. Launched deep status checks (gate before attack) for 5 candidates: bdfkk-sumset, siegel-caps, sl2-energy, kth-powers-ap, sidon-union.
- 2026-12-05 11:38 PT: Problem-lists catalog done (49 entries; ~15 settled). Deep status launched for PL-035 (Kenyon's Hall-type question, slug kenyon-hall).
- 2026-12-05 11:40 PT: zbMATH 2008+ non-arXiv catalog done (40 entries; ~12 settled). New computational leads ZD-024/025, ZD-033.
- 2026-12-05 11:42 PT: Abstract-leads classification done (51 problems, 28 solved). Deep status launched for LD-003 (Bourgain-Clozel-Kahane sign uncertainty, slug bck-sign).
- 2026-12-05 11:45 PT: zbMATH 2000-2007 catalog done (53 entries). Top candidate found: Bourgain-Brezis JEMS 2007 Open Problem 3/4 (singular matrices; link to nonsingular bilinear maps; worker's unverified sandwich g(n) <= r(n) <= g(n)+1, r(3)=4 certified). Deep status launched (slug bb-singular).
- 2026-12-05 11:55 PT: Coordinator draft for bb-singular (targets/bb-singular/NOTE.draft.md): proof sketch that r(n) = g(n) for all odd n >= 3 (sign argument + Bertini genericity), sandwich g <= r <= g+1, r(2,4,8) = n+1; even n open. Awaiting novelty gate.
- 2026-12-05 11:58 PT: arXiv 2000-2012 catalog done (86 entries). Deep status launched for AX1-084 (monotone Boolean PNT; slug monotone-pnt). Remaining catalog workers: zbMATH pre-1988 and 1988-1999.
- 2026-12-05 12:02 PT: zbMATH 1988-1999 catalog done (78 entries). ZB-039 treated as excluded (parent of owner's L1 question). Deep status launched for ZB-028 ((5,2)-Besicovitch) and ZB-056 (ABGHV interpolation constant). Only zbMATH pre-1988 catalog still running.
- 2026-12-05 12:05 PT: Launched CATALOG.md merge worker (dedup across sources; master index + verbatim entries).
- 2026-12-05 12:08 PT: Deep status bdfkk-sumset: SOLVED for all M by Goncalves-Radchenko arXiv:2607.01458 (Jul 1 2026; mixed volumes + Aleksandrov-Fenchel). Target dropped.
- 2026-12-05 12:17 PT (heartbeat): 1 of 12 deep statuses returned (bdfkk SOLVED); monotone-pnt STATUS.md in progress: asymptotic is OPEN in the literature (Bourgain poses it in the journal version, p. 298); the sharp lower bound is already in the journal version; cataloger's upper-bound sketch PLAUSIBLE on desk check -> likely first attack target. zbMATH pre-1988 catalog and CATALOG.md merge still running.
- 2026-12-05 12:35 PT: TARGET 1 monotone-pnt locked (targets/monotone-pnt/NOTE.md). Attack team launched: constructor, killer, computation, alt-constructor (reflection + extensions).
- 2026-12-05 12:50 PT: TARGET 2 bb-singular locked (claim r(n) = max(n#n, n+1); exact certificates r(2..9) rerun OK). Team launched: constructor, killer, alt-constructor, computation.
- 2026-12-05 12:58 PT: All 11 catalog sources done (zbMATH pre-1988: 54 entries). Sidon deep status: Bourgain-Lewko 10.4/10.5/10.1 open (low feasibility); literal Problem 10.3 refuted by a short (unaudited) argument -> TARGET 3 sidon-ave locked; constructor + killer launched.
- 2026-12-05 13:02 PT: Deep status kenyon-hall: OPEN in all formulations; main missing input is a Fourier bound for Zaremba numerator sets mod q; modest unaudited side results recorded in targets/kenyon-hall/STATUS.md. Not selected as a main target (low feasibility).
- 2026-12-05 13:13 PT: Deep status sl2-energy: OPEN (nothing below trivial N^5 for full ball in print). TARGET 4 sl2-energy locked (claims: N^{13/3+eps} full ball; cocompact analogue sharp). Team: constructor, killer, alt-constructor (beat 13/3).
- 2026-12-05 13:17 PT: CATALOG.md committed (429 distinct problems, 243 papers). Launched 6 status-verification batches (NT1, NT2, PDE, HA, BG, OTHER) for OPEN_STATUS.md.
- 2026-12-05 13:25 PT: Deep status besicovitch-52: open in literature (Li, Dec 1 2026) but candidate short proof via Bourgain's lift + Katz-Zahl R^4 Kakeya maximal estimate. TARGET 5 locked; constructor, killer, literature launched.
- 2026-12-05 13:38 PT: Deep status abghv-interp: conjecture open in literature since 1995; deep-status worker's elementary counterexamples (b_0 >~ por^{-1}, por^{-2}) -> TARGET 6 abghv-interp locked; constructor + killer launched. Roots-of-unity special case is Vymenets 1995 (catalog note to amend).
- 2026-12-05 13:42 PT: monotone-pnt alt-constructor done: abstract two-sided theorem proved; Theorem A conditional only on Bourgain's Prop. 2 (Walsh smallness at level m >> sqrt n suffices); extensions to unate functions / few negations; per-pair sieve bound (3.4) in Bourgain's arXiv text is false but only its average is used (proved).
- 2026-12-05 13:45 PT: Deep status kth-powers-ap: PARTIALLY SOLVED by earlier missed work (Konyagin-Steger 1994; Letendre 2018); coordinator's residue bound not new. Minor new bound (C_k(N^{1/k}+omega(q))) recorded; not a main target.
- 2026-12-05 13:53 PT: Deep status siegel-caps: open for n>=5; candidate n=5 proof (new core lemma). TARGET 7 siegel-caps locked; constructor + killer launched. (Ranking at report time; sidon-ave may become a side result.)
- 2026-12-05 13:01 PT (heartbeat): 7 targets active (monotone-pnt, bb-singular, sidon-ave, sl2-energy, besicovitch-52, abghv-interp, siegel-caps); 6 status batches running; bck-sign deep status and qw scout pending report. Machine: load ~13, 13 GB available.
- 2026-12-05 13:04 PT: bb-singular killer: no claim broken (T1-T4 survive); new exact certificate r(10)=16.
- 2026-12-05 13:07 PT: bb-singular: second independent (elementary, constructive) proof of r(n)=max(n#n,n+1) by alt-constructor; killer found no flaw. Formal gate launched: hostile auditor (ALT.md) + blind reconstructor. monotone-pnt killer: Theorem A survives (conditional on Prop. 2).
- 2026-12-05 13:09 PT: monotone-pnt constructor done (Theorem A conditional on Bourgain's Prop. 2, Theorem A' unconditional). Formal gate launched: hostile auditor + blind reconstructor.
- 2026-12-05 13:11 PT: sidon-ave killer: C1 survives (negative answer to literal Problem 10.3, rate >= c sqrt(log n)); reverse inequality true in finite-cotype lattices; awaiting constructor, then audit.
- 2026-12-05 13:13 PT: AX2-003 (quantum-walk doubling) scout: open in literature; explanation found (symmetry incl. projective D4; 1D reduction lemma); generic coins do not double. Kept as low-priority side result (audit later if time).
- 2026-12-05 13:20 PT: bb-singular constructor done: third proof (maximal-minors identity), rectangular formula l*(n,m) = max(n#m, m+1), OP4 partial answers, value table. Second hostile auditor launched on the main write-up.
- 2026-12-05 13:24 PT: monotone-pnt blind reconstruction VALID (independent random-restriction proof with better error n^{-1/14}(log n)^3, using only Prop. 2 + PNT). Hostile audit of the new proof launched (it becomes the primary proof).
- 2026-12-05 13:26 PT: besicovitch-52 killer: no obstruction; lift hypothesis and R^4 inputs match; novelty not certifiable but no contrary source. Awaiting constructor + literature, then formal gate.
- 2026-12-05 13:28 PT: bb-singular blind reconstruction VALID for T1 (r(n) = max(n#n, n+1)); all three written proofs rated VALID. Blind reconstruction of T2/T3 launched. Pending: auditors 1-2.
- 2026-12-05 13:30 PT: Status batch BG done (63: 29 solved, 6 partial, 21 open, 7 unclear). Backup candidate P275 (hidden shift problem). Catalog corrections recorded in catalog/status_BG.md.
- 2026-12-05 13:32 PT: Deep status bck-sign: partially solved (exact only d=12; crowded d=1 race). Kept as backup #2 (certified lower bounds in d=2,3). All deep statuses now returned.
- 2026-12-05 13:34 PT: Status batch PDE done (88: 30 solved, 21 partial, 31 open, 5 unclear, 1 excluded). Backups noted: P129, P262, P302, P213.
- 2026-12-05 13:36 PT: sl2-energy killer: C1 (N^{13/3+eps}), C2 (cocompact), C3 (line classes N^3) all survive; minor corrections listed. Awaiting constructor/alt, then gate.
- 2026-12-05 13:40 PT: bb-singular T1 PROVED per protocol: hostile audit VALID WITH FIXES (8 minor) + blind reconstruction VALID. AUDIT.md written. T2/T3/T4 pending audit 2 and blind 2.
- 2026-12-05 13:43 PT: Paper writer launched for bb-singular (paper/bb_singular/). T2/T3 sections marked pending audit.
- 2026-12-05 13:46 PT: besicovitch-52 literature: implication Kakeya-maximal(R^4, dim>3) => (5,2) positive measure is classical (Wolff 1999, Oberlin 2007); its application to the Guth-Zahl/Katz-Zahl bounds appears unwritten; no obstruction. Frame as an observation; conversion step must be written out.
- 2026-12-05 13:48 PT: Status batch NT2 done (67: 48 open, 12 partial, 6 solved, 1 unclear). Backup P297 added.
- 2026-12-05 13:53 PT: abghv-interp constructor done (complete disproof with explicit constants; Thm D answers Sec. 0.3.2 negatively; Thm E sharp 2/pi). Formal gate launched (hostile auditor + blind reconstructor), in parallel with the killer.
- 2026-12-05 13:55 PT: Status batch NT1 done (66: 11 solved, 15 partial, 39 open, 1 unclear). P283 settled negatively in d>=3 via the owner's Frank-Ivanisvili 2026 preprint (worker's deduction). 4 of 6 batches done.
- 2026-12-05 13:57 PT: monotone-pnt Theorem A PROVED as a conditional on Bourgain's Prop. 2 (hostile audit VALID + blind VALID); AUDIT.md written. Pending: audit of the random-restriction proof (to be the primary proof), then paper.
- 2026-12-05 13:59 PT: abghv-interp killer: no break; exact porosities proved; sharper conjugate bound. Gate (audit + blind) running.
- 2026-12-05 13:50 PT (heartbeat): STATE.md rewritten (compact). Verified so far: bb-singular T1 (r(n) = max(n#n, n+1)); monotone-pnt Theorem A (conditional on Bourgain's Prop. 2). 16 workers running (gates, constructors, 2 status batches, paper writer).
- 2026-12-05 13:55 PT: sl2-energy constructor done (C1 N^{13/3+eps}, C2 cocompact sharp incl. all cocompact arithmetic Fuchsian groups, C3). Gate launched (auditor focused on Guo-Oh hypotheses + blind reconstructor).
- 2026-12-05 14:02 PT: Status batch OTHER done (65: 33 solved, 14 partial, 16 open, 2 unclear). TARGET 8 bdfkk-c0 locked (best exponent c_0 = 1/2 in Bourgain's Theorem C, conditional on 2026 sharp F_p Szemeredi-Trotter; sharpness unconditional); constructor launched. Worker also flags BMSW decay estimate (eq:121) as likely false (P420).
- 2026-12-05 14:06 PT: monotone-pnt random-restriction proof audited VALID (primary proof; constant 6). bb-singular BLIND2: T2 and T3 (O1, O2 over R, O3, O6) VALID. Paper writer launched for monotone-pnt.
- 2026-12-05 14:10 PT: Status batch HA done (80: 28 solved (15 claimed via unrefereed preprints, 6 via one local-smoothing manuscript), 13 partial, 30 open, 8 unclear, 1 excluded). All six batches done; OPEN_STATUS.md merge launched.
- 2026-12-05 14:13 PT: bb-singular AUDITOR2: T1/T1'/App.A VALID; T2/T3/T4 VALID WITH FIXES (minor). => T1, T2 (rectangular l*), T3 (OP4 partial) PROVED. Paper writer to be resumed with fixes M1-M12 after its first draft.
- 2026-12-05 14:16 PT: besicovitch-52 constructor done (C1 from Katz-Zahl (111) + Prop. 11 + repaired Bourgain-Oberlin lift; one omitted Katz-Zahl step flagged). Gate: two hostile auditors (KZ internals; lift/conversion) + blind reconstructor.
- 2026-12-05 14:18 PT: bb-singular independent certifier: r(2..10) = 3,4,5,8,8,8,9,16,16 confirmed by exact arithmetic (three methods for (N)).
- 2026-12-05 14:22 PT: sidon-ave constructor done (quantitative and qualitative negative answer to literal Problem 10.3; sqrt(log n) sharp for the construction). Gate launched (auditor + blind).
- 2026-12-05 14:24 PT: siegel-caps killer: all steps survive; p=2 gap in Bourgain-Demeter's Prop 4.2 (also in their published n=4 proof) closed by a new 2-adic lemma; numerics consistent.
- 2026-12-05 14:28 PT: bb-singular paper draft compiled (14 pp); writer resumed to finalize (remove PENDING-AUDIT, explicit attribution of cited values).
- 2026-12-05 14:31 PT: sl2-energy blind reconstruction VALID (C1, C2, written proof); cleaner weighted-inequality proof; BK Theorem 1.32 improves to N^{4+kappa+eps}. Awaiting hostile audit (decoupling-hypothesis check).
- 2026-12-05 14:33 PT: abghv-interp blind reconstruction VALID (claim + Thms A, B, D, E), with sharper constants. Awaiting hostile audit.
- 2026-12-05 14:36 PT: abghv-interp PROVED (hostile audit VALID with trivial fixes + blind VALID): ABGHV conjecture false (b_0 >~ por^{-1}, por^{-2}); Thm D (porosity 1/n, b >~ n^2); Thm E (2/pi). Paper writer launched. Verified results: bb-singular, monotone-pnt (conditional), abghv-interp.
- 2026-12-05 14:38 PT: OPEN_STATUS.md complete (429 problems: 137 solved, 81 partial, 185 open, 24 unclear, 2 excluded; 42 verdicts rest only on unrefereed 2025-26 preprints; 13 catalog corrections). Deliverables CATALOG.md and OPEN_STATUS.md done.
- 2026-12-05 14:41 PT: bb-singular paper FINAL (paper/bb_singular/bb_singular.pdf, 14 pp; hygiene checked).
- 2026-12-05 14:33 PT (heartbeat): 3 verified results, 1 final paper. Deepening launched: (i) unconditional weak Prop. 2 for monotone-pnt, (ii) explicit upper bound for the ABGHV constant. 14 workers running.
- 2026-12-05 14:40 PT: sidon-ave blind VALID (independent construction). monotone-pnt paper draft (12 pp) done; its new Prop 6.2 (error floor) sent to paper audit + blind check.
- 2026-12-05 14:46 PT: monotone-pnt numerics done (support Theorem A; worst case ~0.86/sqrt n). bdfkk-c0 constructor done (c_0 = 1/2 conditional on Lewko; c_0 <= 1/2 unconditional; best published was 1/3); gate launched. Removed compiled .so from git.
- 2026-12-05 14:48 PT: siegel-caps constructor done (n=5 proved modulo classical citations; repairs p=2 gap in Bourgain-Demeter local densities). Gate launched (auditor + blind with key-idea hint). All 8 targets now in or past their gates.
- 2026-12-05 14:50 PT: besicovitch-52 blind reconstruction VALID (independent chain; depends on Katz-Zahl's deep part); literature-description fixes noted. Awaiting auditors A (Katz-Zahl internals) and B.
- 2026-12-05 14:55 PT: sl2-energy PROVED (auditor closed the decoupling-hypothesis gap with explicit constants; blind VALID): E(S_N) << N^{13/3+eps}; cocompact analogue sharp; line classes N^3. Paper writer launched. Verified: 4 targets.
- 2026-12-05 14:58 PT: besicovitch-52 Auditor B: lift/conversion/measure theory VALID (conditional on Katz-Zahl (111) + Prop. 11); Oberlin's published proof is correct (only arXiv v1 flawed). Awaiting Auditor A (Katz-Zahl internals).
- 2026-12-05 15:00 PT: monotone-pnt error floor: blind VALID; stronger elementary floor ~2^n/sqrt(2 pi n) (composites of a middle layer) found and checked; will replace Prop 6.2 after the paper audit.
- 2026-12-05 15:03 PT: besicovitch-52 Auditor A: UNVERIFIABLE as cited: genuine gap in Katz-Zahl (omitted Prop 32 => Prop 37 fails as described; Cor 36 false as stated); repair sketched. Repair worker launched (full proof + alternative Guth-Zahl route).
- 2026-12-05 15:05 PT: bdfkk-c0 blind VALID ((U) c_0 <= 1/2 unconditional; (C) c_0 = 1/2 conditional on Lewko; better constants 85, 0.118). Awaiting hostile audit.
- 2026-12-05 15:08 PT: sl2-energy alt-constructor claims the FULL Bourgain-Kontorovich conjecture E(S_N) << N^{4+eps} (two-scale decoupling on canonical-line layers). Launched killer + hostile auditor + blind reconstructor (key-idea hint).
- 2026-12-05 15:10 PT: sidon-ave PROVED (audit VALID, 11 minor; blind VALID): literal Bourgain-Lewko Problem 10.3 has a negative answer (reverse constant >= 0.1007 sqrt(ln n)). Paper writer launched. Verified: 5 targets.
- 2026-12-05 15:12 PT: monotone-pnt paper audit VALID WITH FIXES (4 required wording edits; Prop 6.2 VALID). Writer resumed to apply fixes and replace Prop 6.2 with the stronger elementary floor; re-check by the paper auditor afterwards.
- 2026-12-05 15:16 PT: abghv-interp paper draft (14 pp) done; paper audit launched (exact-porosity lemma, improved constants, new remarks).
- 2026-12-05 15:19 PT: monotone-pnt paper revised (13 pp; required fixes; stronger elementary floor Prop 6.2). Paper auditor resumed for re-audit.
- 2026-12-05 15:21 PT (heartbeat): REPORT.md drafted (to be finalized). 14 workers running: 3 deepening/repair, 6 gate agents, 3 paper writers/auditors, 2 paper audits.
- 2026-12-05 15:24 PT: sl2-energy FULL conjecture: blind reconstruction VALID (claim + ALT proof). Awaiting killer and hostile auditor.
- 2026-12-05 15:27 PT: monotone-pnt paper FINAL (13 pp; re-audit VALID; R5 applied; new elementary floor Prop 6.2 proved via re-audit + blind).
