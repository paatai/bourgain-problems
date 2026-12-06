# BOURGAIN72 common protocol (read fully before doing anything)

Owner: Paata Ivanisvili (analysis). Window: Sat Dec 5 2026 10:35 PT -> Tue Dec 8 2026 10:35 PT
(18:35 UTC Dec 5 -> 18:35 UTC Dec 8). All log timestamps in PT (UTC-8).

Repo: /agent/repos/bourgain72 (local git, branch main). Persistent mirror (bundle + tarball): /cursor/stores/bot/bourgain72/
(run `bash /agent/repos/bourgain72/scripts/sync.sh` after committing). Only the coordinator commits unless told
otherwise; subagents write files and report back.

## Goal
1. CATALOG.md: Jean Bourgain's papers and every explicitly stated open problem / question / conjecture in them,
   with the exact quote and its location (section / remark / page).
2. OPEN_STATUS.md: for each candidate, SOLVED (citation) / PARTIALLY SOLVED (what remains) / STILL OPEN (searches
   done + most recent source confirming openness). Never attack a solved problem.
   EXCLUDED: Bourgain's L1 question treated in arXiv:2407.04835 (Ivanisvili-Stone, "Sharpening the gap between
   L^1 and L^2 norms"); the owner already handled it. Precisely: J. Bourgain, "On the spectral type of Ornstein's
   class one transformations", Israel J. Math. 84 (1993) 53-63, asks whether there is eps>0 with
   || |S|^{-1/2} sum_{j in S} e(j theta) ||_{L^1[0,1]} <= 1 - eps for all finite S in Z, |S|>1 (Aistleitner,
   Math. Z. 2013, showed eps <= 1 - sqrt(pi)/2), including its special case S = squares. Mark it
   EXCLUDED-OWNER; do not attack it or its direct variants.
3. Attack 3-6 ranked STILL OPEN targets (precise, checkable, plausible in 72h).

## Catalog entry format (catalog/*.md)
```
### <ID>  <short name>
- Paper: <authors>, "<title>", <journal/arXiv id>, <year>. Link: <url>
- Location: <section / remark / page / theorem number>
- Quote: "<exact statement, verbatim; LaTeX ok>"
- Type: question | problem | conjecture | "it would be interesting" | implicit (only if explicit wording absent)
- Area: <e.g. harmonic analysis / Banach spaces / NT / PDE / combinatorics / ergodic / spectral / geometry>
- Source of text: <arXiv full text | journal pdf | secondary source quoting it (name it)>
- First impression: <famous/hard | niche | concrete-finite | numerically testable>; status guess (unverified)
```
If the exact wording could not be read (paywall), say so explicitly and quote the best secondary source verbatim
with its citation. Never invent quotes. Never paraphrase inside quotation marks.

## Status entry format (OPEN_STATUS.md)
```
### <ID>  <short name>  -- STATUS: SOLVED | PARTIALLY SOLVED | STILL OPEN | UNCLEAR
- Evidence: <citations with arXiv ids / DOIs, exact result proved, year>
- What remains (if partial): <precise>
- Searches done: <queries: arXiv listing/full-text, Google Scholar cited-by, MathOverflow, surveys, Tao's blog...>
- Most recent source confirming openness: <citation, year, quote if possible>
```

## Attack standards (hard-math-attack)
- One locked note per target: targets/<slug>/NOTE.md (statement with citation, known results with exact exponents,
  case split, forbidden/false routes, every claim tagged PROVED / CONDITIONAL / NUMERICAL / FAILED / CONJECTURE).
- Independent mechanisms first; no cross-talk on the first pass (do not read other attackers' files for that
  target until your first pass is written).
- Replace "can't prove it" with the smallest concrete missing lemma, and attack that lemma.
- Nothing is PROVED until (a) a hostile auditor tries to break it and (b) an independent fresh agent does a blind
  reconstruction from the original hypotheses only, and both rate it VALID; record both in targets/<slug>/AUDIT.md.
- Check every cited theorem's exact hypotheses. Never overclaim. Numerics are evidence, not proof; computer-
  assisted steps must use exact rational or certified interval arithmetic, with scripts committed.
- A partial result counts only if genuinely new (new special case, improved exponent, counterexample to a
  sub-question) and checked as not already known.

## Hygiene
- No company names in any math writing. Author on any paper: Paata Ivanisvili. A final disclosure line may say the
  work was done with Grok Bot and Cursor agents. Never write any company email anywhere.
- Do not contact anyone, post, comment, or submit anywhere. Read-only use of the web.
- Large downloads (pdfs, full texts) go to /agent/work/ (not committed). Commit only notes, small extracts, code.
