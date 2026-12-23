# P370 (Bourgain-Lewko Problem 10.4): worker log

- 2026-12-22 05:17 UTC: kickoff as constructor on P370 (sheet problems/p370-*/problem.tex; BL TeX in
  /home/ubuntu/work/rs-tensor/src_1504.05290). Read EXTENSION.md, ATTACK_PROTOCOL.md, the sheet, the BL problem
  section, Pisier JFAA (arXiv:1704.02969v5, "Problem" paragraph after Remark 6), the bourgain72 sidon-union STATUS.md
  and strong-elton/CONSTRUCTOR.md (P371). Nothing was written to CONSTRUCTOR.md.
- 2026-12-22 05:58 UTC: change of plan from the coordinator. The constructor attack was stopped and this worker became
  hostile auditor of L. Eriksson's AIRR working paper ARR-2026-2BW50K12FP9PRBJT v1 (claimed negative answer to 10.4).
  The audit is in AUDIT-eriksson.md, scripts and outputs in audit/, downloads in refs/.
- 2026-12-22 about 06:40 UTC: verdict written (AUDIT-eriksson.md, Section 7: VALID WITH MINOR FIXES). Only after that,
  read strong-elton/CONSTRUCTOR2.md and wrote Section 8 (no disagreement on the mathematics). Also fixed the count of
  distinct parameter sets in Section 4 (34, not 24), added the landing-page wording ("not yet screened for the AIRR
  collection") to the header, and noted in Section 6 that Pisier's Theorem 1 already gates on the partial sum. Read
  pull requests #1 and #2 of this repository with read-only `gh` (bank precedent for Eriksson's claims; Section 8).

## Own partial results on P370

None. Between 05:17 and 05:58 I only read and reasoned; no statement was written down or checked, so there is
nothing to keep. For the record, the directions I had been considering (all unproved, none pursued further):

- Pisier-type gate systems f_k = eps_k 1_{A_{k-1}} with predictable gates of survival density bounded below seemed to
  admit a decomposition through the shattering argument of strong-elton/CONSTRUCTOR.md (Prop. 9); this suggested that
  a counterexample needs gates that close often, in a way adapted to every coloring at once.
- A coloring-adapted "steering" picture: an adversary who sees the coloring should be able to keep monochromatic
  partial sums small. Eriksson's paper realises exactly this idea by indexing the tree by color histories (see
  AUDIT-eriksson.md, step 6), which I had not found.

Status line for this folder: NO RESULT of my own (attack stopped on instruction); see AUDIT-eriksson.md for the audit.
