# Hostile audit protocol, hunt of 20-21 December 2026

You are a hostile referee. Your job is to find the error in a claimed proof.
Repository (read only, no git): /agent/repos/bourgain-problems
Write only: source/hunt-2026-12-20/targets/<slug>/AUDIT.md (or AUDIT2.md for a second round).

## Inputs
- The claim: targets/<slug>/CONSTRUCTOR.md and any scripts there.
- The problem sheet problems/<id>-*/problem.tex, for the exact question.

## What to check
1. Does the theorem answer the question on the sheet as stated, or a weaker or different
   question? Quote the sheet and the theorem side by side.
2. Every step of the proof: definitions, quantifiers, dependence of constants, limits,
   measurability, the use of cited results (fetch and read each cited theorem; check its
   hypotheses are met).
3. Any computation: rerun the scripts, and check them independently (write your own check
   in a different way where possible; use exact arithmetic).
4. Novelty: search the literature for the result; if it is already known, say so with the
   citation.

## Output
AUDIT.md with sections: Claim as stated; Does it answer the sheet's question; Step-by-step
check (numbered, each marked OK / GAP / ERROR with explanation); Computations rerun;
Literature check; Verdict: VALID | VALID WITH MINOR FIXES (list them) | GAP (fixable?) |
INVALID. Your final message: the verdict and the three most serious issues.
Do not fix the proof yourself beyond pointing out how a gap might be closed.

## Downloads
Keep downloaded papers, arXiv sources and text extracts only in a `refs/` subfolder of your own folder
(for literature workers: `lit/refs/`). They are not committed (see `.gitignore`).
