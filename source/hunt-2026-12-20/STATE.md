# STATE (resume file; keep current)

Last updated: 2026-12-21 22:05 PT (extension running).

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

### Workers (model claude-opus-5-6, max effort; updated 21 Dec 22:05 PT)
FINISHED
- P372 hostile audit  bc-ad048b5b -> targets/rs-tensor/AUDIT.md: Thm 1 VALID WITH MINOR FIXES (F1, F3, F4), Thm 5 VALID
  (F2 wording). Blind Thm 1 bc-d6cdeb88 -> BLIND-thm1.md RECONSTRUCTED. Blind Thm 5 bc-1d6fc657 -> BLIND-thm5.md
  RECONSTRUCTED. => both gates passed. Open: priority/credit vs L. Eriksson AIRR ARR-2026-7PS6KN0T34826TC6 (15 Dec).
- P371 audit bc-8deab0d7 -> targets/strong-elton/AUDIT.md: Thm 1 (L_1 case) VALID WITH MINOR FIXES; modest special case.
- P028 audit of OUR claims (first task of bc-03cf74b8, finished 05:43 UTC, before its second task was stopped)
  -> targets/sign-converse/AUDIT.md: Thm K VALID (Key Lemma KL is false); Thms 1, 3 valid with
  attribution fixes. Sheet sentence in AUDIT.md 7; the 16-page note must be corrected too.
- P225 second reader bc-b4e36dd8 -> lit-checks/P225.md: CONFIRMED-PARTIAL.
- P161 reader + audit bc-88ba0a54 -> lit-checks/P161.md: CONFIRMED-SOLVED (claimed; audited by this project) => YELLOW.
- P256 -> lit-checks/P256.md: CONFIRMED-PARTIAL (reader finished P256 before it was stopped).
- P022 blind bc-b504fc0a -> targets/h-infinity-alpha/BLIND.md: RECONSTRUCTED (two proofs; also: log n is the right order
  for this example). Audit bc-40a630ae still running.
- P371 general case bc-0484b80f -> targets/strong-elton/CONSTRUCTOR2.md: SOLVED CLAIM (negative for every gamma < 1).
  The coordinator checked Sections 4 and 5 (Theorems 1 and 1C) line by line (07:00 UTC): correct.
- P010 audit bc-ceff18eb -> targets/ti-l1-complemented/AUDIT.md (06:30 UTC): VALID WITH MINOR FIXES, but Theorems 1 and 8 are
  known and the rest are short corollaries of known results. Decision: NO half disk, P010 stays red; sheet text only
  (AUDIT.md 6.3 lists what the literature record misses).
- P370 audit bc-69071bb6 -> targets/ons-p370/AUDIT-eriksson.md (06:33 UTC): L. Eriksson, AIRR ARR-2026-2BW50K12FP9PRBJT
  (15 Dec 2026, AI-developed, unrefereed): VALID WITH MINOR FIXES (editorial). It answers P370 as asked, negatively. The Lean
  files cover only a finite combinatorial core, not the theorem: do not call it formally verified.
- P026 constructor bc-663f6f6b -> targets/min-norm-lifting/CONSTRUCTOR.md (06:30 UTC): SOLVED CLAIM, answer YES up to an
  absolute constant. The coordinator checked every step of Sections 1-6 (06:40 UTC): no error found.
RUNNING
- P371 audit (general case)     bc-64eaeadc-5826-5e79-816d-c26c7e507efa -> targets/strong-elton/AUDIT2.md
- X2 forward citations A    bc-57d933c0-345e-5dd2-82af-d0d806846bd1 -> lit/X2.md; asked to write the P210 claim to
  targets/bb-bounded-primitives/CONSTRUCTOR.md and to clarify P024 (Bourgain, Publ. Math. Orsay 83-01, exp. 3).
- X4 unclear-problem sources bc-274ded1c-d75f-5a00-b447-535a78002aa7 -> lit/X4.md
- P022 audit                bc-40a630ae-5225-5642-8bf6-e3d28059c958 -> targets/h-infinity-alpha/AUDIT.md
- P026 audit                    bc-c4e16545-4bbf-5cea-97f1-38188bf929d3 -> targets/min-norm-lifting/AUDIT.md
- P026 blind (cloud)            bc-d13fa541-4f5d-55a6-92f2-631ef13812ba -> BLIND.md in its final message (statements: the
  one-sided inequality with the cone R_+^n, and Bourgain's question itself)
- P027 constructor          bc-ac320e5b-82db-5d5b-bf22-59c2616a4e96 -> targets/disc-algebra-extension/
- P014 constructor          bc-20a67136-e7d2-54db-8bd9-8cd8196860c9 -> targets/dpp-duals/ (until 19:00 UTC)
- P046 constructor          bc-3eb38af1-f9df-5493-987f-9f089ef147b1 -> targets/tridisc-multipliers/ (until 19:00 UTC)
- P035 constructor          bc-f5708174-847c-5a96-8712-d4f8ce90cd18 -> targets/dpp-biduals/ (until 19:00 UTC)
- P003 constructor          bc-9d9157ef-d827-5775-88f2-e99d01d0b2b7 -> targets/basis-rnp/ (until 19:00 UTC; PCP case first)
- P047 constructor          bc-c3c86e7b-5f13-5c94-a114-2d4d9519659b -> targets/bidisc-cotype/ (until 19:00 UTC)
- P032 constructor          bc-538e1b06-446b-5883-a4b5-48a6a21bd372 -> targets/u-dual-gt/
- Scout analysis            bc-33dbd3cc-59ac-515c-ae9a-57f23596e3ae -> targets/scout-analysis/
- P371 blind (cloud)        bc-6970bde5-ecf4-5415-a3cc-6edc20769c4f -> BLIND.md in its final message (statement: every
  gamma < 1, M, beta: unit vectors in l_inf^N with RS(gamma), no partition into M beta-good sets)
- P370 blind (cloud)        bc-493fb768-5833-596d-a4ea-c86236a1b94b -> BLIND.md in its final message (statement: a
  uniformly bounded psi_2 orthonormal system that is not a finite union of Sidon systems)
- Second reader P045 P060 P067  bc-1687419f-cbc2-5d47-859f-a373a92b4a29 -> lit-checks/P045.md, P060.md, P067.md
- Second reader P162 P423       bc-346fe84e-732a-5c3a-80c3-26fd20fddef4 -> lit-checks/P162.md, P423.md
- P217 write-up (tau)           bc-97e14527-4650-5259-b865-c951def135ca -> targets/llr-tau/CONSTRUCTOR.md (by 14:00 UTC)
- P257 write-up (E^{3/2})       bc-4c17a8f8-dd26-5a1a-a7b2-2212d31ce3db -> targets/nodal-curvature/CONSTRUCTOR.md (14:00)
- P210 audit                    bc-cb58da79-c651-5f47-9d8e-bfb0ced35f25 -> targets/bb-bounded-primitives/AUDIT.md
- P210 blind, non-integer s     bc-a99e7468-9fe8-5113-a42a-eda7c864a8d0 (cloud) -> BLIND.md in its final message
- P210 blind, integer s         bc-3816e8cc-08a2-5354-9d55-1b85316bd49b (cloud) -> BLIND.md in its final message
- P217 blind (cloud)            bc-a0c40739-c238-5ee8-9e0e-23a9fe9eda1e -> BLIND.md in its final message (parts A, B)
- P257 blind (cloud)            bc-989c760a-3d9b-5972-a4d2-ae0ac9556467 -> BLIND.md in its final message
- P372 paper                bc-028f6eb7-294d-5332-92ce-7f4def06b66d -> papers/p372-tensor-powers-rademacher-sidon.tex/.pdf
  (fixes F1-F4; leaves the line "% ERIKSSON: to be completed by the coordinator" in the credit section)
- Sheet text updates        bc-ecd440fa-0d59-5ca6-93c1-509610b38a88 -> problems/*/problem.tex, problems.yaml (texts and
  OPEN -> PARTIALLY SOLVED labels only, no disk change), change table SHEET_UPDATES.md. Not in its list (coordinator
  does them): P246, P256, P286, P287, P363, P370, P371, P372, P368, P369, P024, P161, P210, P022.

### Queue
- P372 at assembly: YELLOW, see below; then P368 (note part) and P369 texts (F6 of the audit). Priority: Eriksson, AIRR ARR-2026-7PS6KN0T34826TC6 v1 (15 Dec 2026) proves both statements with better constants,
  six days before ours. Theorem and proof read at the source by the coordinator; X5's interim message (before it was stopped) reported no gap. Paper writer told to present ours as a
  second, independent proof. Disk: YELLOW (literature solution, credit Eriksson; independent proof by this project
  audited and blind-reconstructed). No comparison of the two proofs (closed with X5); credit facts only.
- P370: audit finished, blind running. P371: audit of CONSTRUCTOR2.md (bc-64eaeadc) and blind (bc-6970bde5) running;
  credit Eriksson's tree construction (his P370 preprint) and say that he cites a companion manuscript that we could not find.
- P210: targets/bb-bounded-primitives/CONSTRUCTOR.md is complete (06:22 UTC): all 0 < s < n, both readings of W^{s,p},
  R^n, torus, Lipschitz domains; self-contained for integer s too. The coordinator checked Parts I and II line by line
  (06:35 UTC): no error found. Audit and two blinds running. If they pass: GREEN (paper needed; credit Dai et al.,
  Arsenio, Long-Zou). Journal page of the question is 297, not 291.
- P217: after the write-up, hostile audit (same VM). The coordinator checked the SL(2,C) argument: correct given
  Breuillard-Gamburd Cor. 1.1. Disk: half if (A) passes both gates; the general case is conditional on arXiv:2608.00755.
- P257: after the write-up, hostile audit. The disk is already half; the text improves from exp(C sqrt E) to E^{3/2}.
- P045, P060, P067, P162, P423: yellow if the second reader confirms.
- P130: lead only (arXiv:2610.22072v4, 20 Dec); overlaps with the stopped sweep X1, so no second reader, no status change.
- X2 text updates (NEW PARTIAL and SHEET ERROR entries of lit/X2.md): a helper applies them when X2.md is complete.
- P022: if audit and blind pass: green.
- P368: YELLOW together with P372. Its Problem 10.2 is Pisier's theorem (psi_2: 2-fold tensor Sidon); its only open part, the
  "Note added" (does Rademacher-Sidon give 2- or 3-fold tensor Sidon?), is P372: 3-fold yes, 2-fold no. Same credits as P372.
- P369: stays half. Update its text ("Open: whether RS systems have Sidon two- or three-fold tensors" is now settled by P372).
  Final report: tell the owner that Problem 10.3 as stated is answered by us (both gates passed on 5 Dec) and that the main
  open point behind the half disk is now settled, so green is his call. Do not change the disk.
- P370: YELLOW (literature solution, audited by this project), SOLVED (claimed), negative; credit L. Eriksson. Correct the sheet's
  "What remains" (for characters psi_2 already implies Sidon; quasi-independent decomposition is P023).
- P026: if audit and blind pass: GREEN (paper needed). Sheet: the question is at the end of Section 4, p. 40, not Section 3;
  status UNCLEAR -> SOLVED (by the hunt). Before calling it new: two Handbook chapters (Kislyakov; Gamelin-Kislyakov).
- P010: red; correct the sheet from AUDIT.md 6.3 (Dor 1975 as quoted by Bourgain p. 133; Orsay 81-08 exp. 6 Thm IV.1 and
  Lefevre-Li 2001; Host-Mela-Parreau 1986; Speckhofer arXiv:2609.16735; problem restated as open in 1981 and 1989).
- P371 (L_1 case): text only; P028 sheet + note correction (KL false).
- P161 yellow; P225, P256 sheet text (P225 OPEN -> PARTIALLY SOLVED if the label rule allows).
- Assembly backlog (sheet text only): see "Assembly notes" and "Sheet updates to make at assembly" below.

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
