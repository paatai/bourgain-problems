# Literature sweep protocol (20-21 December 2026)

You check whether problems from this collection have been resolved in the literature. Read this file fully first.

## Inputs
- Repository (read-only for you, except your output file): `/agent/repos/bourgain-problems`.
- The sheet of problem `Pxxx` is `problems/pxxx-*/problem.tex` (sections Statement, Previous results, Our progress).
  The verbatim quotation and the Question paragraph define what counts as a resolution.
- `problems.yaml` has one entry per problem (`status`, `status_label`, `our_progress`).
- The detailed literature status of 10-11 December 2026, with the searches done then, is in
  `/home/ubuntu/work/bourgain72/OPEN_STATUS.md` (read-only; search it for `### Pxxx`). The final sweep of that hunt
  (`/home/ubuntu/work/bourgain72/catalog/final_sweep_dec10.md`) covered arXiv up to 9 December 2026 04:03 UTC for
  Bourgain mentions and certain keywords, and it still missed things (example: P171, below).
- Do not repeat old searches blindly. Concentrate on (1) papers that appeared after about 1 November 2026, and above
  all after 9 December 2026; (2) results the earlier sweep missed, in any year; (3) consequences of the major
  2025-2026 results listed below.

## Major 2025-2026 results known to this project (check their consequences for your problems)
- Lewko, arXiv:2609.27023 v3 (Oct 2026), Theorem 1, inequality (4): for p prime, P a finite set of points of F_p^2,
  L a finite set of lines, I(P,L) <= 3(|P||L|)^{2/3} + |P| + |L| + |P||L|/p (sharp prime-field Szemeredi-Trotter;
  independently Miao-Xie, arXiv:2609.35190, with unspecified constants). This project's audit (10 Dec 2026) found the
  proof correct and rebuilt its Lean formalization. It answers P171 (Bourgain-Katz-Tao's eps = 1/6), which the earlier
  sweep missed. Look for other problems it settles (sum-product, expansion, incidence questions over F_p).
- L. Alpoge's proof of the Riemann hypothesis and of GRH for Dirichlet L-functions (formal proof in Lean, 20 Nov 2026;
  RH certified 21 Nov 2026, the GRH part kernel-checked only; accounts: Fukui arXiv:2611.38553, B. Liu
  arXiv:2611.38136). Bourgain results proved under RH or GRH for Dirichlet L-functions become unconditional; RH for
  other L-functions (GL(2), Hecke characters of other fields, etc.) is NOT covered.
- Wang-Zahl, the Kakeya set conjecture in R^3 (arXiv:2502.17655, 2025).
- Anything else major you find (say what it is and where).

## How to search
- arXiv API: `curl -s "https://export.arxiv.org/api/query?search_query=...&sortBy=submittedDate&sortOrder=descending&max_results=50"`
  (fields ti:, abs:, au:, all:; AND/OR/ANDNOT). Abstract pages `https://arxiv.org/abs/<id>`; sources
  `https://arxiv.org/e-print/<id>` (tar or gzip of TeX); PDFs `https://arxiv.org/pdf/<id>`.
- OpenAlex: works citing the source paper (`https://api.openalex.org/works?filter=cites:W...,from_publication_date:2024-01-01`),
  title search (`https://api.openalex.org/works?search=...`), and DOI lookups. Crossref and zbMATH Open
  (`https://api.zbmath.org/`) also work. Semantic Scholar rate-limits; use it sparingly.
- The WebSearch and WebFetch tools, MathOverflow, authors' pages, survey papers, problem lists (Erdos problems site,
  Left to Solve, etc.).
- Put downloads under `/home/ubuntu/work/lit/<BATCH>/` (not in the repository).

## What counts
- A resolution is a published or posted proof that answers the sheet's question as stated (or the question exactly as
  Bourgain posed it in the verbatim quotation). Check hypotheses, normalizations, ranges and quantifiers against the
  quotation. A result for a special case, a weaker form, or with an extra hypothesis is partial progress, not a
  resolution.
- Never cite anything you have not fetched and read. Quote the exact theorem (number and statement) from the paper
  itself (abstract page plus the PDF or TeX). Record whether it is refereed (journal) or a preprint, and whether the
  author is a person or an AI system; an unverified or AI-generated note is recorded as such and is not a resolution
  by itself.
- If the sheet itself misstates the problem or the previous results, report it (SHEET ERROR).

## Output
Write to your own file `source/hunt-2026-12-20/lit/<BATCH>.md`, appending one entry per problem as soon as you finish it
(so partial work survives), in this format:

```
### Pxxx  <short title>
- Sheet: <status in problems.yaml>; question in one line: <...>
- Searches (dates are Dec 2026): <queries and sources, briefly>
- Findings: <citations with arXiv id / DOI, exact theorem quoted, date, refereed or not>
- Verdict: RESOLVED | RESOLVED-PREPRINT | NEW PARTIAL | NO CHANGE | SHEET ERROR
- Why: <how the finding matches or fails to match the question; hypotheses compared>
- Confidence: high | medium | low
```

Rules: do not edit any other file; do not run git commands (the checkout is shared with other workers); do not contact
anyone, post, comment or submit anything (read-only web use). Spend about 10-15 minutes per problem unless a real
candidate appears, in which case take the time to verify it properly. Stop after about 4 hours even if unfinished,
and say which problems were not reached.

## Final message
End with a table: ID | verdict | citation (one line each), followed by the path of your file. List every RESOLVED,
RESOLVED-PREPRINT and SHEET ERROR item first, with the exact theorem and the link.

## Downloads
Keep downloaded papers, arXiv sources and text extracts only in a `refs/` subfolder of your own folder
(for literature workers: `lit/refs/`). They are not committed (see `.gitignore`).

## Update 21 December 2026, 03:28 UTC: AI-produced results with Lean proofs
The earlier line saying that RH for other L-functions is not covered is out of date. See the source list in
`MAPPING_PROTOCOL.md`: the Alpoge-Anonymous-Claude statements (verified by Sutherland; they include abc, Vojta,
Bombieri-Lang, ERH for Dedekind zeta functions, Artin holomorphy, Erdos-Szemeredi and Skolem), Sernau's abc-lean, and
openai/math (386 families, about 42% formalized). Three mapping workers (M1-M3) compare these collections with the
whole catalog. You still record any hit you find in your batch. For an AI-produced source, always record whether the
exact theorem has a checked formal proof, and whether any human has verified it.
