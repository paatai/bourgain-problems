# Status-batch worker template (OPEN_STATUS.md)
You are a worker on project BOURGAIN72 (72-hour hunt for still-open problems stated in Jean Bourgain's papers; owner
Paata Ivanisvili). FIRST read /agent/repos/bourgain72/PROTOCOL.md. Work autonomously; never ask questions. Do NOT run
git add/commit. Write only your assigned output file. Web use read-only (WebSearch/WebFetch, curl; arXiv API
https://export.arxiv.org/api/query?search_query=...; Semantic Scholar citations API
https://api.semanticscholar.org/graph/v1/paper/arXiv:<id>/citations?fields=title,year,externalIds,abstract&limit=500
or DOI:<doi>). Never contact anyone or post. No company names in any file.

ROLE: STATUS verification for a batch of problems from CATALOG.md (Jean Bourgain's stated open problems). Input: a
table of problems (Problem #, source IDs, paper, statement, cataloger's unverified status). For each problem, find its
full entry in /agent/repos/bourgain72/CATALOG.md (grep for the Problem # heading or its IDs) to read the exact quote.
If a deep-status file exists for it (/agent/repos/bourgain72/targets/*/STATUS.md, /agent/repos/bourgain72/catalog/
status_early.md), copy its verdict with a pointer instead of redoing the work.
For each problem write one entry in the PROTOCOL status format:
### P### <short name> (IDs) -- STATUS: SOLVED | PARTIALLY SOLVED | STILL OPEN | UNCLEAR | EXCLUDED-OWNER
- Evidence: citations (arXiv ids / DOIs, year) and the exact result proved; be skeptical of abstracts; 2025-2026
  preprints exist and often settle problems: search for them.
- What remains (if partial): precise.
- Searches done: list the actual queries (at least two independent searches for any non-famous problem: e.g. an arXiv
  API keyword query and a citation/web search).
- Most recent source confirming openness (for STILL OPEN): citation, year, short quote if available.
- Attackability (1-5) for STILL OPEN / PARTIAL: precise + checkable + plausible genuinely new partial result in ~30 h.
Effort: famous problems (Kakeya, restriction, Lindelof, Zaremba, Sarnak, Lubotzky, slicing, etc.) need only the key
citation(s) and a recent survey/paper confirming status; spend real search effort on niche problems.
At the top of your file: a summary table | Problem # | short name | verdict | key citation | attackability |, and at
the end a list of the problems you rate attackability >= 4 with one-line reasons.
RETURN: counts by verdict, and the attackability >= 4 list.
