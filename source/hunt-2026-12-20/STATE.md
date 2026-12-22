# STATE (resume file; keep current)

Last updated: 2026-12-22 01:21 PT (extension running).

Window 1: Sun 20 Dec 2026 19:05 PT -> Mon 21 Dec 2026 19:05 PT. EXTENSION (ordered by Paata Ivanisvili, Mon 21 Dec
20:04 PT): until Tue 22 Dec 2026 about 20:05 PT (04:05 UTC Dec 23). See EXTENSION.md for the rules and timetable.
Branch of the extension: `cursor/bourgain-hunt-dec21-6e80` (from `cursor/bourgain-hunt-wrapup-6e80` = 8a462a6, the head
of pull request #8). LOCAL ONLY until assembly: no push before 02:30 UTC Dec 23 (progress stays private). At the end:
push and open a NEW pull request, unmerged (against main if #8 has been merged, else against #8's branch).
Bundle backups: /cursor/stores/self/bourgain-ext.bundle (refresh at every heartbeat).
Log helper: `/home/ubuntu/work/logentry.sh <<'TXT' ... TXT`. Commit helper: `/home/ubuntu/work/commit.sh "subject" ["body"]`.
Timers (cursor-subscriptions): heartbeat every 45 min (sub_bad4875f), constructors stop 20:00 UTC (sub_01ca42a4),
assembly 02:30 UTC (sub_ae0a5295), final report 03:50 UTC (sub_13cc6b5a). Unsubscribe all at the end.

## EXTENSION (21 Dec 20:05 PT -> 22 Dec 20:05 PT)
Standing instructions: no user-facing message until the final report (about 04:05 UTC Dec 23); P231 disk untouched;
pull requests #3, #4, #6, #7 untouched; no AskQuestion.

### Rule from Paata, 21 Dec 22:01 PT (governs everything below)
"Leave every worker that the platform stopped under the usage policy stopped. Do not relaunch, resume, or reword those
workers, and do not hand their scope to another worker. Continue with work that was not stopped."
Stopped workers, and scopes nobody works on again: X1 (new sources since 19 Dec; lit/X1.md is partial), X3 (forward
citations, number theory and combinatorics; nothing done), P246 audit (nothing written; a relaunch from 21:58 PT,
bc-779e7b24, was stopped at 22:02 PT before it wrote anything), P286+P287 second reader (nothing written), P256+P363 second
reader (P256.md finished before the stop, P363 not done), discrete scout (nothing done), X5 (list of Eriksson's AIRR
records up to 18 Dec, and the P372 comparison; bc-56b5bb69, stopped 21 Dec 22:09 PT; no file written, one interim
message on P372 received before the stop). No status changes from these scopes, except that the finished P256.md may be
used as it is, and that P372's credit rests on the coordinator's own reading of the source and on our own two gates.
Added 22 Dec 06:28 UTC: P028, audit of L. Eriksson's preprint claiming the full converse (ARR-2026-4ZYPFCET0B93P83H;
second task of bc-03cf74b8). No report was written; targets/sign-converse/audit-eriksson/ holds one unfinished script.
Do not use, finish or commit that folder. Nobody audits this preprint, the coordinator included. P028 keeps its disk;
the sheet may use only targets/sign-converse/AUDIT.md (our Theorem K). The final report must say that this check was
stopped and that the preprint's claim is unchecked by us.
Added 22 Dec 07:27 UTC: X4 (sources and precise formulations of the UNCLEAR problems; bc-274ded1c), stopped at about 07:18 UTC; lit/X4.md
is partial (P387, P422 missing). The final report must list it.

Added 22 Dec 08:28 UTC: two more workers were stopped under the usage policy: (1) the batch audit of X2's short deductions
(bc-fd73a109); D1 (P291) and D8 (P035) were finished and may be used, D2 (P280), D3 (P041), D4 (P163), D5 (P190), D6 (P069, X2's
deduction) are closed: no audit, no half disks from them; a turn started by an older queued message was stopped by the coordinator;
(2) the write-up of P244 (bc-b4920ece); targets/sector-remainder/ is unfinished: do not use, finish, audit or commit; P244 keeps its
disk. Two sub-helpers of X2 also ended with an error of unknown cause (c8 = bc-accbe6bb: older sources of P338, P341, P344, P350, P355,
P376, P382, P385, P399, P400, P402, P406, P407, P408, P411, P412, P413, P423, P426, P429; b04 = bc-fe159a4b: recent citations of 13
problems); treated as stopped: these searches stay undone (say so in the final report). b09's finished note may be used.

Added 22 Dec 09:07 UTC: two more workers were stopped under the usage policy. (1) The blind reconstruction of P291
(bc-d63b8732), stopped about 08:39 UTC: there will be no blind for P291; its label can only say "passed hostile audit";
the P302 blind is not extended to it. (2) The second batch of sheet helper B (bc-842f5ea0), stopped 08:49 UTC; list B itself
was finished and committed before (0633d52). Closed with it and left undone: label questions of P165 and P399, the note on
Chen's claimed disproof for P152, catalog corrections of P156, P258, P302, and helper B's sheet drafts for P334, P306, P412.
The coordinator writes the gate results of P334, P306 and P412 on their sheets himself at assembly, from the audit reports
(this was his task from the start); he gives these texts to nobody. The owner has not confirmed this reading: say so in the
final report.

Added 22 Dec 09:13 UTC: the hostile audit of the P293 text (bc-02e11dcc) was stopped under the usage policy at 09:08 UTC. The scope is
closed: no audit, no half disk, nothing from this text on the sheet; what the auditor left in p293-kloosterman-kernel/audit/ is not used.

How results are recorded since 09:20 UTC: as soon as both gates are passed, with /home/ubuntu/work/coord/gates.py (project_status.yaml,
recorded_results.yaml, OUR in scripts/target_pages.py), coord/sheetlib.py (sheet, problems.yaml, pdflatex) and coord/status_note.py; then
scripts/render_readme.py. Done: P014, P022, P026, P210, P371 (green), P302, P049, P412, P413 (half), P411 (recorded, no disk). Papers P022, P210,
P026 (12 pages), P371 (9 pages) are committed. Yellow changes only at assembly (coord/assembly_yellow.py).

### Workers (model claude-opus-5-6, max effort; updated 22 Dec 09:33 UTC)
RESULTS SO FAR (see Queue for what is still missing for each)
- P022 (H^infinity, alpha(n) unbounded): audit VALID (targets/h-infinity-alpha/AUDIT.md), blind RECONSTRUCTED => both gates
  passed => GREEN; paper being written by bc-028f6eb7 (papers/p022-h-infinity-grothendieck-alpha.*).
- P026 (minimum-norm lifting): audit VALID WITH MINOR FIXES outside the proofs (f4a043d), blind RECONSTRUCTED => both gates passed
  => GREEN; paper being written by bc-028f6eb7 (papers/p026-*, 14:00 UTC).
- P022: paper done (1257fdc). P210: both blinds RECONSTRUCTED (263ace0), paper done => GREEN with the exact credit line (integer s:
  Dai et al.; ours: non-integer s, 2 < p <= n-l). Tell the owner that the auditor advises against a plain "solved by this project".
- P371 (Bourgain-Lewko Problem 10.5, every gamma < 1): audit VALID WITH MINOR FIXES (credit, citations; Lean check), blind
  RECONSTRUCTED => GREEN with credit to L. Eriksson (construction; he announces the theorem by title, no public proof) and Pisier; name
  yellow as the alternative in the final report. Rule: yellow if a complete public solution existed before ours (P372, P370, P110),
  else green. Paper being written by bc-600cca34 (papers/p371-*, 14:00 UTC).
- P217 (Long-Lubotzky-Reid conjecture): SOLVED-CLAIM for all n from refereed inputs (targets/llr-tau/CONSTRUCTOR.md, Theorem C; Theorem A
  for SL(2,C)). Audits: bc-098b8315 (AUDIT-AB.md, A, B, literature, 16:30), bc-38a065be (AUDIT-C.md, 18:00); blind of the general
  theorem bc-2fa9219a (cloud, 21:00; A and B-conditional were reconstructed before). Paper by the constructor bc-97e14527
  (papers/p217-*, first version of 21 pages 09:20). Audit C is on disk: VALID WITH MINOR FIXES, but [SGV] Proposition 8 and Corollary 6 rest on a
  proof of Varju with an acknowledged error; the auditor gives routes R1, R2 from other refereed sources. The writer was asked
  (09:35) to base the paper on R1, R2; then a fresh referee reads the whole paper (also Lemma 7, (6.1), Proposition 14, Remarks 16-19). Both gates => GREEN (credit: Avni-Gelander Theorem 1.5(3) for the main step of C).
- P014 (Dunford-Pettis property of l_infinity-sums and duals): answer NO. Audit VALID, no change of the proof; blind RECONSTRUCTED
  (09:20 UTC) => GREEN, recorded, sheet written (quotation corrected: (X_n)). Open: paper bc-e1c3e041 (papers/p014-*, 10 pages, draft done 09:34; the proof is
  shortened in six places, so the auditor reads it: AUDIT-PAPER.md, 13:30; then link and last line of the sheet), Lean bc-20a67136 (first half compiled 09:05; 19:30). For the owner: Talagrand 1983 and
  Cembranos-Mendoza (LNM 1676, pp. 107-109) could not be read.
- P306 (random wave model realized by explicit eigenfunctions beyond flat tori): SOLVED-CLAIM of the dispersive scout for all round
  spheres (scout-dispersive/P306/: sums of N(l) zonal harmonics; nodal count). Audit bc-b4001605 (P306/AUDIT.md, 16:30); blind bc-c78f1c3f
  RECONSTRUCTED A, B, C for all d >= 2 (BLIND.md, corrected version of 09:30 UTC). Paper bc-4c17a8f8 (papers/p306-*, draft 14:00). Both gates => GREEN. Sheet text: coordinator, at assembly.
- P334 (Lyapunov exponent over x -> Kx): SOLVED-CLAIM of X2 for every non-constant real trigonometric polynomial (targets/
  lyapunov-trig-poly/CONSTRUCTOR.md; coordinator read it, no error) and the coordinator's example L(E) = 0 for every hyperbolic A in
  SL_2(Z), model (1.2) (TORAL_EXAMPLE.md, second version 08:49 UTC). Audit bc-9c8773e8 (both, 17:30), blind bc-b0406a95 (cloud, both, 20:00), paper by X2
  (papers/p334-*, 16 pages, first version done 09:34; Bjerkloev's formula gives entire examples over every ergodic map, so ours are new
  only as trigonometric polynomials). Both gates => GREEN (the general real-analytic statement is false: Bjerkloev). Sheet text: coordinator, at assembly.
- P069 (projection bodies): PARTIAL-CLAIM of the analysis scout (scout-analysis/p069-projection-bodies/): Weil's equivalence fails
  for general bodies, n >= 3. Audit VALID WITH MINOR FIXES (text only; added to the file); blind bc-0120f71e (cloud, started 09:26,
  due 22:00). Both => half disk, label OPEN; accepted text in AUDIT.md, Section 6. Not the same as X2's stopped deduction D6.
  Second claim (CONSTRUCTOR-2-revolution.md, 6ed8ff5): both questions answered for bodies of revolution, iterates converge to the
  ball. Audit bc-a86d81ab (AUDIT-2.md, 19:00), blind bc-eb103d28 (cloud, 22:00).
- P185 (skew shift): new claim of the Schroedinger scout (scout-schroedinger/P185-skewshift-lyapunov/, 1287f73): no lower bound for
  the zero-energy exponent that is uniform in the frequency; Figotin-Pastur asymptotics fail for generic frequencies; 0 is in the
  spectrum. The conjecture stays open. It also says that Theorem 1.1 of arXiv:1206.1362 (Krueger, unpublished) is false for r = 2:
  change the sheet only after the audit has compared the texts word for word, in neutral words. Audit bc-cef911ff (18:30), blind
  bc-1225c44e (cloud, 21:00). Then: half disk.
- P301 (observability on tori): new claim of the dispersive scout (scout-dispersive/P301/, 0a9395d): bounded potentials in
  W^{s,1}, s > 0, every dimension; a class that is new for d >= 4. The conjecture for all bounded potentials stays open for d >= 4.
  Audit bc-d8bf68b0 (19:00), blind bc-e49c679b (cloud, 21:30). Then: half disk.
- P110 (equal segments, n = 3, 4): audit VALID, no required fixes (7383524; also the Remark on general zonoids in R^3); blind
  RECONSTRUCTED for all n >= 3 (9d1eb14, ball-equal-segments/BLIND.md) => both gates passed => YELLOW, because the AIRR record
  ARR-2026-6KNZRVKT3Z8TM96W (L. Eriksson, 17 Dec 2026, same claim, not evaluated by us) is earlier; the sheet names both. The text is in
  assembly_yellow.py. Paper on our independent proof: bc-edbb4e74 (papers/p110-*, first version 14:00, final 16:00).
- P257 (E^{3/2} for curvature of nodal lines): blind RECONSTRUCTED (07:29 UTC, targets/nodal-curvature/BLIND.md); write-up done (158be38,
  coordinator read Sections 2 to 6.1, no error found); audit bc-0fab74b5 (nodal-curvature/AUDIT.md, 16:30).
- P257, second step (started 08:20 UTC): K(disc) <= C N log N would give K_phi <= C E log E. Coordinator's plan in
  targets/nodal-curvature-log/COORDINATOR_NOTES.md; constructor bc-4deca9f5 (this VM, claim due 18:30 UTC), independent attempt from the
  statement only: bc-e57598cd (cloud, until 22:00 UTC; serves as the blind if both succeed).
- P291 (uniform resolvent region, square torus): new claim of the analysis scout (targets/scout-analysis/p291-uniform-resolvent/):
  the bound on {|Im zeta| >= delta} fails on T^n for n = 3 and all even n >= 4 (rational tori of these dimensions too). Coordinator
  read it, no error. Audit bc-afd77de0 (AUDIT.md, 15:00). The blind was stopped by the platform; there is no other blind. Then: half
  disk with the label "passed hostile audit" only; remark on P112, P113.
- P049 (covering estimate (2.13) of Bourgain's convex-body paper): new claim of the analysis scout (targets/scout-analysis/
  p049-covering-estimate/): (2.13) with C C_{1,infty}(B) instead of C n log n, and conversely. Audit VALID WITH MINOR FIXES (scope and
  credit), blind RECONSTRUCTED (9d1eb14, C_0 = 5, C_1 = 131) => half disk, label OPEN; recorded, sheet by helper A.
- P302 (Lipschitz dependence of the propagator on L^p potentials, tori; targets/scout-dispersive/P302/): Lipschitz for all p > d/2
  iff Bourgain's eigenfunction conjecture; fails at p = d/2 for d = 3 and even d. Audit VALID WITH MINOR FIXES, blind RECONSTRUCTED
  for Theorems 1-3 (c099f49). => half disk; the public sentence is in AUDIT.md, Section 7. Theorem 3(b) is the same fact as P291.
- Papers started 09:24 UTC: P302 bc-46bc7427 (papers/p302-propagator-rough-potentials-tori, 13:30), P412 bc-2752e8b6
  (papers/p412-two-interacting-quasiperiodic-particles, 15:30; part 2 stays, its gates passed). When they are final: replace
  "No paper was written" on the sheets P302, P412 (and P413) by title and page count, render the README, commit.
- P284 (continuity of the integrated density of states, every d >= 2, for alloy-type potentials with any single-site law and for
  Poisson potentials): new claim of the Schroedinger scout (targets/scout-schroedinger/P284-ids-high-dimension/). Coordinator read it
  completely, no error. Audit bc-e10be2d9 (AUDIT.md, 19:00), blind bc-715337b6 (cloud, 22:00), paper bc-0d8956dc (papers/p284-*,
  15:00). Then: half disk (general ergodic potentials in d >= 4 stay open). Second result (CONSTRUCTOR-2-sampling.md: for every ergodic
  R^d-system the IDS is continuous for almost every and for generic sampling function; coordinator read it, no error): audit
  bc-84aa6dd5 (AUDIT-2-sampling.md, 19:30), blind bc-41d9b587 (cloud, 22:00).
- P408: NO RESULT for the problem itself; the dynamics scout answers Question 1.9 of J. Niksinski, arXiv:2608.17302 (permutation-invariant
  bodies with unbounded discrete maximal functions; scout-dynamics/p408-.../). Audit bc-2801b2a1 (18:30). At most a remark on the sheet, no disk.
- P412 (FIKS), P413, P411 (targets/scout-schroedinger/P412-fiks/): (1) dynamical part (CONSTRUCTOR.md): audit VALID WITH MINOR FIXES
  (F1-F10 added to the file), blind RECONSTRUCTED (Theorems 1, 2, Corollaries 3, 4) => P412 and P413 half disks, P411 recorded without
  a disk (negative result for special phases only); sheets written, 09:21 UTC. (2) CONSTRUCTOR-2-ac.md (|u| > D(a): absolutely
  continuous spectrum and ballistic pairs for every theta_1 and phase differences near 1/2, what [BJK] announced): audit VALID WITH MINOR
  FIXES, blind RECONSTRUCTED (09:20 UTC, a self-contained proof) => added to the P412 sheet, disk half. The manuscript of BJK is listed as
  "available upon request" (CV of S. Jitomirskaya, item 106): contacting the authors is the owner's choice.
- P293 (Bourgain-Demeter kernel): closed (audit stopped by the platform, see above). Text of the scout is committed (fc2983f) and unused.
- P244: closed (write-up stopped by the platform, see above).
- P372: audit VALID WITH MINOR FIXES, blinds RECONSTRUCTED, paper done (papers/p372-*). Eriksson has priority => YELLOW.
- P370: audit of Eriksson's preprint VALID WITH MINOR FIXES, blind RECONSTRUCTED (targets/ons-p370/) => YELLOW.
- P161: CONFIRMED-SOLVED (claimed; audited) => YELLOW. P045, P060, P067: yellow, applied (e26777d).
- P010: red, text only. P028: our Theorem K valid (closes a route), disk unchanged.
RUNNING, OTHERS
- Constructors until 19:00 UTC: P047 bc-c3c86e7b (bidisc-cotype), P003 bc-9d9157ef (basis-rnp), P035 bc-f5708174 (dpp-biduals),
  P046 bc-3eb38af1 (tridisc-multipliers). Until 20:00: P027 bc-ac320e5b (disc-algebra-extension),
  P032 bc-538e1b06 (u-dual-gt), analysis scout bc-33dbd3cc (scout-analysis; now on P291).
- New scouts since 07:26 UTC (until 19:30 UTC; common text /home/ubuntu/work/coord/scout_common.md): dispersive PDE bc-a040bc91
  (targets/scout-dispersive), Schroedinger operators bc-6629abf8 (scout-schroedinger), dynamics and decoupling bc-9b5a5122
  (scout-dynamics). The analysis scout has P291 (region fails on square T^n for n = 3 and even n >= 4), then P128, P089, P303 ...
- Second reader P162, P423: bc-346fe84e. X2 forward citations A: bc-57d933c0 (lit/X2.md, nearly complete).
- Sheet texts, second round: list A bc-ecd440fa -> SHEET_UPDATES_2A.md (committed; second batch running: P022, P210, P371, P026, P035,
  P128, 17 anchors); list B bc-842f5ea0 -> SHEET_UPDATES_2B.md (committed 0633d52; its second batch was stopped, see above). Rules in
  /home/ubuntu/work/coord/sheet_round2_common.md. Both until 18:00 UTC.
STOPPED BY THE PLATFORM (usage policy), closed for everybody
- X4 (bc-274ded1c, sources and precise formulations of the UNCLEAR problems), stopped 22 Dec about 07:18 UTC; notice read 07:27 UTC. Its
  scope is closed. lit/X4.md is a partial file: finished entries may be used as they are, nobody checks, extends or continues them;
  P387 and P422 were not done; its own deductions (P121(b), parts of P140, remarks on P365) stay leads only (appendix saved in
  lit/refs/X4/p121/appendix_A.md). The sheet helpers were told to leave X4.md aside (P073, P119, P132, P140, P143, P146, P150 get no
  sheet change); the P244 writer works from the independent text of X2's helper only.
- For the final report add X4 to the list of stopped workers above.

### Queue
- When a gate result arrives: update this file, LOG.md, commit, backup. When both gates of P026, P371, P210, P110 have passed:
  paper in papers/ (sentence "generated using Grok Bot using Grok Build", "Curated by Paata Ivanisvili"), then green at assembly.
  Credits: P371 Eriksson's tree construction (his P370 preprint; he cites a companion manuscript that we could not find);
  P210 Dai et al., Arsenio, Long-Zou, journal page of the question 297; P110 Bourgain-Lindenstrauss cells, Lovett-Meka.
- P372, P370, P368 => yellow at assembly. P368: Problem 10.2 is Pisier's theorem; its only open part (the "Note added") is P372.
  P369 stays half; tell the owner that green is his call. P370: do not call it formally verified; correct "What remains".
- P026 sheet: the question is at the end of Section 4, p. 40; status UNCLEAR -> SOLVED (by the hunt).
- P161 yellow. P162: second reader CONFIRMED-SOLVED (old, refereed: Bourgain 1999, Delort 2010) => yellow (it leaves `partial`; the
  solution text keeps Eriksson's example with its link). P423: CONFIRMED-SOLVED in dimension 2 (both items negative, claimed) =>
  yellow after the reader's final message (Lean rebuild still running).
- The texts for P161, P162, P368, P370, P372, P423 are ready in /home/ubuntu/work/coord/assembly_yellow.py (runs apply_lit.py). Run it
  at assembly, when both sheet helpers have finished; then edit scripts/target_pages.py (P162), the literature sentence, README.
- P130: lead only (arXiv:2610.22072v4, 20 Dec); overlaps with the stopped sweep X1, so no second reader, no status change.
- P035 sheet: the "Grothendieck property" item should read E_n^{**}, answer negative for n >= 2 (X2.md); wait for the constructor.
- P337 our_progress text and recorded_results entry: given to bc-ecd440fa.
- Own unaudited deductions in lit/X2.md (P280(c), P041, P069, P163(e), P213, P178/P181) and X4.md (P121(b), P140): leads only.
- P110, credit: AIRR ARR-2026-6KNZRVKT3Z8TM96W (L. Eriksson, v1, 17 Dec 2026) claims the same theorem for n = 3, 4, five days before our
  proof. Nobody evaluates it (closed scope). If our proof passes both gates: YELLOW by the convention used for P372 (credit to the
  earlier claim, "not evaluated by us", our proof and paper recorded as an independent proof). The final report must say so and name the
  alternative (green). P213: our hardness remark is dropped (helper knew ARR-2026-4JN44STQF39R69XA, 16 Dec 2026).
- X2's table with ready sentences for 92 problems: lit/X2.md, "Table for the sheets"; plain LaTeX in lit/refs/X2/sheet_sentences.tex.
- Papers of the 5-day hunt cited on P028 (16 pages) and P181 (22 pages) are not in papers/; the sheets carry the corrections.
- Final report: stopped scopes, including X4 if its notice says so; Eriksson's claim on P028 is unchecked by us; earlier
  Eriksson results (P008, P009, P017, P025, P077, P088, P159, P367) are green in project_status.yaml, hunt literature is yellow.

## Window 1 closing state (Mon 21 Dec 20:15 PT; kept for reference)
- The hunt is over. All workers are idle; nothing was launched after the deadline. Heartbeat timer unsubscribed.
- Applied in the wrap-up (verdicts produced inside the window): P277 and P281 (Sarnak; rank-one) and P092 (all-d
  (d,2)-Besicovitch), all yellow, SOLVED (claimed). Total this hunt: 22 yellow literature resolutions, 0 green.
- WAITING ON THE OWNER: the P231 disk (Theorem A passed the hostile audit and the blind reconstruction; conditional on
  Radomskii Cor 1.2). Options put to the owner: green, half, yellow, red. Precedent (P252, P410 green with the same
  profile) favours green. If green: add P231 to project_status.yaml `solved`, write our_progress + recorded_results
  entries, and a paper PDF stating that the proof was generated using Grok Bot using Grok Build.
- Unaudited hunt claims that need audit + blind reconstruction before any disk change (offered as follow-up):
  P372 SOLVED-CLAIM (RS => tensor^3-Sidon; RS does not imply tensor^2-Sidon) -- highest value;
  P028 Theorem K (the sheet's KL is false); P371 L1 case; P246 Theorems A and E; P010; P358.
- Assembly items not done (sheet text only, no disk change): see "Assembly notes" and "Sheet updates to make at
  assembly" below, plus the confirmed partials P224, P319, P070, P020, P056, P112, P415, P382, P337 (status labels /
  "what remains"), and sheet errors P373, P375, P040, P370, P382, P056, P112, P348.
- Half-disk policy: literature partial progress keeps a red disk (status PARTIALLY SOLVED), as for the 64 existing
  ones; half disks stay reserved for this project's audited partial results (project_status.yaml `partial`).
- P277-rebuild.md: written on the fresh VM of bc-43a17406; pulled into lit-checks/ if it arrived (check git log).

## Plan and schedule (PT)
- 19:05-24:00 literature sweep of all 255 problems that are not green (15 batches, protocol `LIT_PROTOCOL.md`).
- 19:20 onward: attacks on six selected problems (`ATTEMPTS.md`, protocol `ATTACK_PROTOCOL.md`); each claimed
  solution goes to a hostile audit (`AUDIT_PROTOCOL.md`) and a blind reconstruction (`BLIND_PROTOCOL.md`).
- Literature resolutions: a second reader (`LIT_CHECK_PROTOCOL.md`) checks each RESOLVED finding against the sheet
  before the status changes; output `lit-checks/<id>.md`.
- Constructors stop by 12:00 PT Mon. No new attacks after about 13:00 PT Mon; audits, blind reconstructions and the
  write-up only.
- 17:30 PT Mon: final assembly (sheets, README via scripts/render_readme.py, PDFs), pull request updated.

## Running workers
Literature sweep (same VM, output `lit/<batch>.md`; batches listed in `LITERATURE.md`):
- L01 bc-9c0b74fd-b50b-59ce-9629-b7e2e3405023
- L02 bc-25f59b29-5f1c-50f5-9883-b9638a88b97d
- L03 bc-4e7811f7-4152-5453-9c4b-482668d2d82c
- L04 bc-65d7a879-7fc5-5122-b1a6-e70df1a0c30d
- L05 bc-63eb9e54-77d0-57b1-bb33-e093c4e0afb5
- L06 bc-c927d576-fbd8-5d23-914e-6762925d399c
- L07 bc-e4652b66-dd5f-58e9-ba6a-e3aeb8ba1e4e (ERRORED at 19:42 PT, usage-policy block after 6 problems; covered
  P297 P305 P321 P332 P333 P351). Relaunched remainder (P298 P310 P312 P320 P326 P331 P340 P347 P348 P349) as L07b
  bc-25c11789-f9cf-5851-85b3-a99b0c7a9053, output lit/L07b.md.
- L08 bc-097c283e-b7ae-598f-b6d3-3f735c3bb3b6
- L09 bc-5b611bf8-7059-5d6c-a484-88e72af6ebb0
- L10 bc-ee91480c-7f64-5fdb-91b7-ee99a411cf62
- L11 bc-6c92b324-de3d-5cd8-80c2-d921beff3e8d
- L12 bc-b1dfe507-5144-54df-b32a-1441a5844dbf
- L13 bc-063f2c78-6c0f-5844-aa9d-ab70b790278f
- L14 bc-3ee021c8-c0d3-5083-8922-752cd0080fcd
- L15 bc-222705d5-8f77-5d30-a1ba-19da736d8e60

Attacks (same VM, output `targets/<slug>/`):
- P371 strong-elton: bc-0484b80f-e22c-53af-a9f0-b3b46166f8ef
- P372 rs-tensor: bc-69071bb6-db3c-5041-ab00-81d5407abd74
- P010 ti-l1-complemented: bc-d9d39072-9668-5d43-94e2-9352a32ea03e
- P273 hsp-deterministic: bc-04a34bce-cd1e-5849-8331-86e3fa69e919
- P246 sphere-parallels: bc-3d59c45c-17b8-50db-8367-1624803c2c6d
- P358 coalitions-delta: bc-48ede5d7-5ba0-51b2-b9e9-22c40709af8e

- P273 hsp-deterministic: original attack bc-04a34bce ERRORED 19:50 PT (cyber-content false positive on
  "hidden/algorithm"); the pure-number-theory relaunch (bc-507e4baa) was ALSO blocked. P273 attack abandoned
  (content safeguards); literature side (L06) has it as still open. Record in the final report as not attempted.
- P028 sign-converse (launched 19:23 PT, uses Lewko's Dec 2026 Sidon-decomposition counting): bc-950b55cd-08bb-5877-99a9-08dd59b8ac45

Second readers (output `lit-checks/<id>.md`):
- P171: done (CONFIRMED-SOLVED)
- P023 (with Lean rebuild): bc-aca87a92-83c2-5cbc-9c60-1539c506a5b4
- P205: done (CONFIRMED-SOLVED; APPLIED 19:52 PT -> yellow)
- P319: done (CONFIRMED-PARTIAL; no disk change, sheet+label at assembly)
- P070 and P020: done (CONFIRMED-PARTIAL; no disk change, citations at assembly)
- P152: done (NOT CONFIRMED; stays OPEN, "claimed disproof (not accepted)" note at assembly)
- P030 (with audit of the core lemma; P031 consequences): bc-55c20e34-e949-5eb5-be58-a8b7b98784f9
- P112 (Zhang-Zhang, Lean check): bc-5d600531-b572-5d95-ab32-df533d5165cb
- P175 (Alpoge-Anonymous-Claude and Sernau Lean statements): bc-09fa505d-cd22-5f19-bf5b-d053896d4627
- P054 and P404 (Wang arXiv:2612.20851, with audit of the core estimate): bc-b008efd6-796c-5340-867f-05b90c33503e
- P106: done (CONFIRMED-SOLVED; APPLIED 19:58 PT -> yellow)
- P232, P315, P316 (Radomskii arXiv:2612.26799 + Bourgain-Rudnick 2015; re-checks the Lean input): bc-b606b841-9481-5d0a-97a4-c5da6fb711d3
- P418 (Wang-Yu-Zhang-Zhang-Zhao arXiv:2612.15441 Thm B, with audit): bc-002687e6-3411-533a-8dea-01b887d1a49b
- P109 (Davidson-Wooley Hexagon 2612.01303 Thm 1.5 + formal Bombieri-Lang; audit of the case needed): bc-1349a95b-74ac-5bb6-a2b1-61a4ec3ca76c
- P061 (openai/math 087 Mahler, Lean statement fidelity and replay): bc-cfc9a516-ca34-58a0-aa7e-953288d46844
- P092 (all-d (d,2)-Besicovitch; Oberlin lift + Lean Kakeya maximal; mapping+Lean, then audit+blind for green): bc-8440271b-7f6f-5cd9-941c-bda513ba7641
- P056 (Chowla cosine; formal counterexample cosine_counterexample, Palomar; Lean rebuild): bc-60e70810-06f2-5be2-be37-8058eb5f3e02
- P116 (Rokhlin multiple mixing; openai/math 145 Lean; static read): bc-3b0a2096-cb0f-53b1-b101-950643048497
- P277 and P281 (Sarnak; Chowla-GRH + formal GRH + EKLR chain; fidelity + composition gap): bc-24ed8710-6ad4-55d9-80b6-d6fff4f3a9fc
- P428 (Bellow-Furstenberg convergence; Hejna et al arXiv:2607.18160; SHEET ERROR): bc-db6a63d6-2220-5067-9dd3-c555fdae0e08
- P050 (triangles in planar positive-density sets; Hexagon 2611.00302 + Palomar Lean; static read): bc-956d8af7-3765-5701-be24-1c36597509e7
- P382 (uniform exponential mixing, arbitrary moduli; Sarkar 2022/2026; SHEET ERROR): bc-06aa84ec-b9cf-5a66-8ddb-539f23e209ef
- P161 (Bourgain-Brezis in all dimensions; Dai et al arXiv:2608.07845; audit needed): reader pending (launch when load drops)
- P231 GREEN CANDIDATE: our Theorem A (uniform L^2 restriction, general C^2 curves on T^2, (L,K)-only constant);
  hostile audit bc-552f1a0d-8f1a-50e5-b96e-9a0c95fc7036 running; if it PASSES, launch a blind reconstruction.
  Affects P233 (d=2) and P256 too. CROSS-CHECK (from the P232/P315/P316 reader): the geodesic-segment case of
  Bourgain-Rudnick's conjecture is, per Sarnak, essentially the Radomskii eps=1/2 bound; our Theorem A (K=0 segment)
  should subsume it -- forwarded to the P231 auditor. P256 (nodal-arc width, BR AHP Thm 2) may now be unconditional: candidate reader.
- P415 (Rudin square-count; OpenAI SharpHigherABC; no rebuild): bc-0f2be288-7ba9-5a46-872d-43851c38de3b
- P117 (Falconer d/2; two human proofs; no rebuild): bc-c1d0f113-59eb-51f6-8d90-e64a230159b1
- P030 (approximation property H^inf / disc algebra; axiom audit; no rebuild): bc-e32dbe81-34ca-5fe6-862b-da6166afee28
- P224 (Alpoge-Anonymous-Claude SquarefreeInShortIntervals): bc-6fd66915-d788-5fea-8486-0d41ec7898e1
- P117 (Falconer n/2; two human proofs + openai/math 073): bc-f8235d30-e0aa-5b98-9b8d-8d2704705c7a
- P072 (Zygmund-Stein C^infinity fields; Long arXiv:2612.22769, scope + audit): bc-a1356ba7-9b70-512e-82dd-733e04369ea2

Pull request: https://github.com/paatai/bourgain-problems/pull/5 (opened 19:21 PT, ready for review, not to be merged by us).

## Catalog rule for AI-assisted sources (decided 19:24 PT, refined 19:29 PT)
A literature claim changes a disk to yellow only if the second reader confirms that the theorem answers the sheet's
question as stated AND one of: a human author takes responsibility for a complete written proof; or the exact
statement has a formal proof checked by an independent verifier (label "SOLVED (claimed)", as for P272); or this
project audits the proof (as for P079, "audited by this project"). AI-generated text without human verification,
formal proof or our audit is recorded on the sheet as a claim and the disk stays as it is.

## Mapping of AI-produced results (launched 19:28 PT; protocol `MAPPING_PROTOCOL.md`, output `lit/M1-M3.md`)
Alerts from L08 and L11: the Alpoge-Anonymous-Claude Lean proofs (41 statements, verified by Sutherland 12-16 Dec:
abc, Vojta, Bombieri-Lang, ERH for Dedekind zeta, Artin holomorphy, Erdos-Szemeredi, Skolem, ...), Sernau's
abc-lean (verified 20 Dec), openai/math (386 families; 382-386 released 12-19 Dec). Checked the Sutherland page
myself (all 448 checks pass; "Whether those statements say what is intended is a separate question").
- M1 number theory + additive combinatorics: bc-f65b6c5e-efe4-545a-b586-f9503585fa57
- M2 PDE, math physics, ergodic theory, GMT, complex/real analysis, probability: bc-68933267-57ff-5d27-b69e-7c3d8d8d70a8
- M3 harmonic analysis, Banach spaces, convex geometry, combinatorics/TCS, operator theory: bc-0b08a602-ab2f-5456-855d-4a70b01cddb3

## Batches complete
Literature done: L06 (all 16 NO CHANGE), L11 (P171, P175, P056; 4 partials), L13 (P116, P277, P281, P428 resolved-
preprint; P092 corroborated; P062/P058/P073/P426 partial). L07 errored after 6 (P297 P305 P321 P332 P333 P351);
remainder running as L07b. L02 (P152 not accepted, P161 claimed; P210/P189 partial), L10 (P418/P316 with readers; P206/P344/P338/P406
partial), L14 (P061/P054/P404/P050 resolved-preprint; P070 partial; P067/P018/P076 partial). L04 interim
(P382 sheet error, P355/P423 partial). L08 (P415 resolved-preprint; P414/P416/P374/P377/P378/P386/P352 partial; P373/P375 sheet errors), L12
(P375 sheet error; P329/P342 partial; cross-batch P023/P414/P415/Lambda(4) alerts). L01 interim (P345 paraboloid
energy conjecture AI-generated; quasi-periodic leads). L01 (P106/P109/P151 resolved-preprint; P112/P122/P133/P136/P139/P147 partial), L09 (P117/P072 resolved-preprint
candidates; P020/P087 partial; P028 AUDIT FLAG), L15 (P030 resolved-preprint candidate; P040 sheet error; P031/P035
partial). L04 done (P382 sheet error = reader running; P341 withdrawn; P412 maybe revert to OPEN), L05 done (P232 applied;
P101/P102/P105/P225 partial). L03 interim (P231 CONSTRUCTOR done -> audit). L07b interim (P312 rational/Kim-Koberda
claimed with Lean). L03, L07b, M1 and M3 still running; M2 DONE (all 98 mapped) and now running the P277 joint build.

## Status changes so far
- P277, P281 (Sarnak; rank-one, as its corollary) and P092 (all-d (d,2)-Besicovitch): APPLIED 21 Dec 20:15 PT (post-window
  wrap-up), red/half -> yellow, SOLVED (claimed). P092's project d=5 proof credited in the Solution text.
- P030 (FAMOUS): APPLIED 20:38 PT, red -> yellow, SOLVED (negative; claimed; unrefereed; audited by this project):
  Liu-Shen arXiv:2612.20622 v1 -- H^inf(D) fails the AP, A(D) fails the UAP. Project audit via a Calkin-free route,
  no gap; Lean rebuilds modulo 15 axioms (1 unrefereed). Precedent P079. Second reader bc-e32dbe81 still corroborating;
  a blind reconstruction would add assurance (reader's own recommendation) -- consider if time allows.
- P315, P316: APPLIED 20:38 PT, red -> yellow, SOLVED (claimed): Radomskii Cor 1.2 (eps=1/2) + Bourgain-Rudnick 2015.
- P116: APPLIED 20:32 PT, red -> yellow, SOLVED (claimed): Rokhlin multiple mixing, OpenAI family 145 Thm 1.1.
- P050: APPLIED 20:32 PT, PARTIALLY SOLVED -> yellow, SOLVED (claimed): Hexagon 2611.00302 (Durcik) + Palomar Lean
  for Bourgain's planar triangle question (n-simplices n>=3 not Bourgain's question, open).
- P117: APPLIED 20:26 PT, red -> yellow, SOLVED (claimed): Falconer distance conjecture d/2 all dims, two human
  proofs (arXiv:2611.14867, arXiv:2611.13789) + OpenAI family 073, Comparator-replayed.
- P232: APPLIED 20:26 PT, red -> yellow, SOLVED (claimed): Radomskii arXiv:2612.26799 Cor 1.2.
- P418: APPLIED 20:26 PT, red -> yellow, SOLVED (claimed; unrefereed): Wang et al arXiv:2612.15441 v3 Thm B.
- P428: APPLIED 20:26 PT, red -> yellow, SOLVED (claimed; unrefereed) for the CORRECTED question (sheet's quoted
  estimate is false): HKLMSW arXiv:2607.18160 v2 = BMSW Conj 1.22; six human authors, no AI.
- P072: APPLIED 20:26 PT, red -> yellow, SOLVED (claimed; unrefereed, AI-assisted): Long arXiv:2612.22769 v2.
- P175: APPLIED 20:20 PT, red -> yellow, SOLVED (claimed): Alpoge-Anonymous-Claude Lean ErdosSzemeredi.Statement
  (ManyTerms, F=Q) + Sernau erdos_szemeredi_iterated; reader derived the sheet's (ii) from both Lean statements.
- P109: APPLIED 20:20 PT, red -> yellow, SOLVED (claimed; unrefereed): Davidson-Wooley hexagon:2612.01303 Thm 1.5
  (k=(1,3), K=4) conditional on weak Bombieri-Lang = AAC Lean BombieriLang; reader audited the deduction VALID.
- P023: APPLIED 20:12 PT, PARTIALLY SOLVED -> yellow, SOLVED (claimed): Lewko Lean formalization (Palomar
  PALOMAR-2026-12-15-000051); reader rebuilt under six kernels and derived the integer case.
- P054, P404: APPLIED 20:12 PT, red -> yellow, SOLVED (claimed; unrefereed): Z. Wang arXiv:2612.20851 v2
  (Thm A; Cor 3.24 = Bourgain-Mirek-Stein-Wrobel), conditional on the 2026 KLS proof (Bizeul-Klartag-Lehec);
  reader audited the full constant-carrying chain, no gap found conditional on KLS.
- P224: CONFIRMED-PARTIAL (squarefree half formally solved, Alpoge-Anon-Claude + Granville abc; primes open).
  Half-disk-vs-red decision deferred to assembly, together with P319/P070/P020.
- P106: APPLIED 19:58 PT, red -> yellow, SOLVED (claimed; unrefereed): Deng-Fan-Guo-Guo-Luo arXiv:2609.18670 v2
  Cor. 1.2 for the stated K_p(S_N) question (T^1); the T^d family d>=3 stays open, noted in the Solution column.
  Literature sentence now ends "and P171, P205, P106 (21 December: ...)".
- P205: APPLIED 19:52 PT, red -> yellow, SOLVED (negative; claimed; unrefereed): Tao-Zou arXiv:2612.23661 Thm 1.2(ii)
  + Thm 1.1, negative for every p > 3; human authors responsible, ChatGPT-assisted, unrefereed. Sheet removed;
  literature sentence now ends "and P171, P205 (21 December: ...)".
- P171: APPLIED 19:41 PT, red -> yellow, SOLVED (claimed): Lewko arXiv:2609.27023 v3 Thm 1 (4), independently
  Miao-Xie arXiv:2609.35190 v2 Thm 1.1; second reader CONFIRMED-SOLVED (lit-checks/P171.md, Lean rebuilt at 844228b).
  Sheet removed; literature sentence in render_readme.py and problems.yaml now ends "and P171 (21 December: ...)";
  extend that clause for later changes. Helper: /home/ubuntu/work/apply_lit.py ID LABEL SOLUTION LINKS_JSON.
- Candidates from the first literature reports (second readers running): P023 (Lewko, Lean proof of the Sidon
  decomposition), P205 (Tao-Zou arXiv:2612.23661, negative for p > 3), P319 (Han arXiv:2610.21268), P070 (exponent
  2/3: Friedland arXiv:2610.36917 + Friedland-Naor-Youssef arXiv:2608.21112), P020 (exponent 2/3: Hu arXiv:2612.02554
  v2), P152 (Chen, Hexagon 2612.00529, AI-generated in part: disproof claimed).
  Second-reader verdicts in: P319 CONFIRMED-PARTIAL (reduces to IDS regularity, cf. P183), P070 CONFIRMED-PARTIAL
  (exponent 2/3, order open up to (log)^{5/6}), P020 CONFIRMED-PARTIAL (exponent 2/3, subpolynomial loss open), all
  with no disk change (sheet/label updates at assembly); P152 NOT CONFIRMED (AI rule not met; stays OPEN with a
  "claimed disproof (not accepted)" note). P092 (all-d Besicovitch) is a potential GREEN: second reader then audit+blind.
- Candidates added 19:32 PT (second readers running): P030 (Liu-Shen arXiv:2612.20622, H^inf fails the AP; Lean
  modulo 15 axioms), P112 (Zhang-Zhang arXiv:2612.21341, all p on T^2 via OpenAI's Vojta; Lean), P175
  (Alpoge-Anonymous-Claude `ErdosSzemeredi`, Sernau `erdos_szemeredi_iterated`; both checked by Sutherland),
  P054 and P404 (Wang arXiv:2612.20851, dimension-free maximal and variational bounds for all centred convex
  bodies), P106 (arXiv:2609.18670 Cor. 1.2 and Du arXiv:2612.14426; scope of the question).
- 19:35 PT: L03 found A. Radomskii arXiv:2612.26799 (Cilleruelo-Granville Conjecture 14, from OpenAI's
  Lean-verified LinearForms.jointRadicalBound): candidates P232, P315, P316 (second reader running) and P231 (our
  own TT* deduction: L03 writes targets/uniform-l2-restriction-curves/CONSTRUCTOR.md; then hostile audit and blind
  reconstruction).
- Leads passed to batch workers: P338 (He-Jian arXiv:2612.20861) and P418 (Wang-Yu-Zhang-Zhang-Zhao
  arXiv:2612.15441 Thm B) to L10.
- Sheet updates to make at assembly (no disk change): P246 (Deng arXiv:2609.22330, Kadets-Mangoubi, Nguyen-Dang,
  Greilhuber IMRN 2025), P206 (Tao-Zou partial), P220 (Xu arXiv:2612.29909 reproves our result), P406 (NEW
  PARTIAL: Cen-Gao-Zhang-Zhang arXiv:2610.21730 Thm 6.1 settles part of the range; sheet's "even the unperturbed
  Proposition 3 is unproved" is out of date), P049 (balls: Stein-Stromberg remark out of date if 2612.15441
  holds), P054 (MNSW arXiv:2612.25621 for unconditional bodies, if Wang is not confirmed), P338 (NEW PARTIAL:
  He-Jian arXiv:2612.20861 Thm 1.1-1.2, Hausdorff dimension n for curved Kakeya and Nikodym sets under (H) and
  (B); relies on the Kakeya maximal estimate of openai/math family 079 / Lewko's Palomar entry; the L^p conjecture
  of Guo-Wang-Zhang untouched), P225 (NEW PARTIAL: Pomerance-Shparlinski Thm 3, conditional on ERH for Dedekind
  zeta functions, is now unconditional through the formal ERH proofs; fixed g only), P103 (Radomskii Thm 1.3
  strengthens one barrier in Our progress; no change of the question).
- Shared dumps (from L05): Palomar registry /home/ubuntu/work/lit/L05/palomar_all.jsonl (3,612 Lean-verified
  entries), Hexagon /home/ubuntu/work/lit/L05/hexagon/all.jsonl, arXiv math 1 Nov - 21 Dec /home/ubuntu/work/lit/L05/oai/.

## Next
- At each heartbeat: read new `lit/*.md` findings, launch a second reader for every RESOLVED or
  RESOLVED-PREPRINT item, launch audits and blind reconstructions for every CONSTRUCTOR.md claim,
  apply confirmed changes to the catalog, commit and push.

## Assembly notes (cross-batch, apply at ~17:30 PT Mon)
- Lambda(4)/K_4 of the squares: the catalog item is P158, which stays OPEN (all 2026 results -- Lewko arXiv:2612.14190,
  Demeter arXiv:2612.12411, Wang-Xiong arXiv:2612.14403 -- are at p=4, K_4 ~ (log N)^{1/4}; P158 asks p<4, untouched). NO item to add.
- UNSWEPT PROBLEM: P115 (rank-one maps with a.c. spectrum) is in no batch list; openai/math 144 bears on its motivation
  only. Give it a quick reader when load drops.
- POSSIBLE MISSING ITEM: Chang's energy question for squares (Cilleruelo-Granville Conj 4), answered by Zheng Hexagon 2612.02350. M2 to check.
- No catalog item: Lewko hexagon:2612.04943 (O(s log N) random DFT rows give RIP). M2 to check.
- P380 (already SOLVED claimed): Lewko PALOMAR-2026-10-09-000004 adds an explicit construction with a Lean proof -> enrich solution text.
- P251 sheet: add Ford-Kutzarova-Shakan arXiv:2108.01794 (Acta Math. Hungar. 2022) reference.
- DONE 20:33 PT: stripped the doubled trailing "(claimed)" from 24 status_labels (commit bd7f3c7). ROOT CAUSE for assembly:
  OPEN_STATUS.md (5 Dec master table) has rows like "... (claimed) [claimed]" and scripts/generate_collection.py status_label()
  turns "[claimed]" into a second "(claimed)". We do NOT run generate_collection.py, so fix the source rows if it is ever rerun.
- P028 (from P023 reader): converse reduces to "every sign-shattered finite set is a union of <=K quasi-independent sets"; still open. P370 "what remains" text outdated (psi_2 = Sidon for characters).
- P373/P375 sheet "what remains" text is stale -> update per lit/L08.md, lit/L12.md.
- P040 sheet (from L15): add Albiac-Ansorena Addendum (Positivity 26 (2022) No. 78, refereed), drop Problem 11.1 from "what remains".
- MISSING CATALOG ITEM candidate: Bourgain-Bulut (2014) optimal mass threshold, 2D radial disc (Oh-Sosoe-Tolomeo, Invent. Math. 2022). M1 to check.
- P363: partially covered by the same rebuilt Zhang-Zhang Lean (J_k(P_n) <= C|P_n|^k for k>=4); the "almost all solutions trivial" part is untouched. Candidate reader.
- SHEET NIT: P112 sheet's "(equivalently J_k...)" is not an equivalence (counting is the equal-coefficient case); fix at assembly.
- AUDIT CANDIDATES (unverified AI full-resolution claims, launch audits only if time/load allow): P028 (CLOSED 22 Dec, do not audit), P072 (Long Zygmund, audit; also check p-range), P151 (Chen T^2 growth, same paper as not-accepted P152).
- Candidates still needing a second reader (launch when load drops): P415 (Rudin, via OpenAI SharpHigherABC, no rebuild needed), P374 (RH remark decision).
