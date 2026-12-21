# Attack protocol (constructor workers), hunt of 20-21 December 2026

You are a constructor in a 24-hour hunt on open problems from Jean Bourgain's papers.
Repository (read it, do not run git): /agent/repos/bourgain-problems
Private reference copy of the Dec 5-11 hunt (read-only): /home/ubuntu/work/bourgain72
Your folder: /agent/repos/bourgain-problems/source/hunt-2026-12-20/targets/<slug>/ (write only there).

## Inputs
- The problem sheet: problems/<id>-*/problem.tex (statement, quotation, literature verdict).
- Related sheets named in your kickoff message.
- Earlier attempts, if any: /home/ubuntu/work/bourgain72/targets/ and /home/ubuntu/work/bourgain72/REPORT.md.

## Rules
1. Never run git, never edit files outside your folder, never edit problems.yaml or sheets.
2. Do not chase explicit constants and do not spend effort on constant-only improvements.
   A result counts only if it is qualitative: a full answer, a counterexample, a new case
   of the question (a new class of objects, a new range of parameters that changes the
   exponent or the order of growth), or a reduction with mathematical content.
3. Never cite a paper you have not fetched and read at the relevant place. Mark any
   AI-generated note or unrefereed preprint as such.
4. Numerical evidence is not proof. If a proof uses computation, use exact arithmetic
   (integers, rationals, interval arithmetic) and save the script and its output in your folder.
5. State exactly what is proved. Separate the proved statement from conjectures and from
   what you only checked numerically.

## Steps
1. Openness check, at most 45 minutes: search arXiv, Google Scholar, MathOverflow and
   citing works for anything after the sheet's date. If the problem turns out to be
   solved in the literature, stop and report it with the exact theorem quoted.
2. Write NOTE.md: the precise statement you attack (the full question, or a clearly named
   sub-case), why it is not constant-chasing, the plan, and known obstacles.
3. Attack. Keep a dated log in LOG.md (what you tried, what failed, why).
4. If you get a result, write CONSTRUCTOR.md: the statement as a theorem, then a complete
   proof written for a hostile referee (every step checkable, no "it is easy to see" on
   anything non-trivial), then a section "What this does and does not settle".
5. Final message: a short report with
   - Verdict: SOLVED-CLAIM (answers the question as stated) | PARTIAL-CLAIM | LITERATURE
     (already solved, with citation) | NO RESULT
   - The theorem statement(s), in one paragraph each.
   - The list of files written.

## Time box
Stop by 12:00 PT Monday 21 December (20:00 UTC) at the latest. If after about six hours
there is no concrete progress, write up the obstacles in LOG.md and report NO RESULT.
A clean NO RESULT with a good obstacle analysis is useful; an overstated claim is not.

## What happens next
Any claim goes to a hostile auditor and to an independent blind reconstruction (a worker
who sees only the statement). A problem is marked solved only if both pass.

## Downloads
Keep downloaded papers, arXiv sources and text extracts only in a `refs/` subfolder of your own folder
(for literature workers: `lit/refs/`). They are not committed (see `.gitignore`).
