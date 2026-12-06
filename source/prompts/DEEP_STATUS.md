# Deep status template (used for candidate targets)
ROLE: DEEP STATUS + STATE OF THE ART for one candidate target. Mandatory gate before any attack.
1. Read the original statement in the source (TeX text under /agent/work/arxiv/txt/ when available) and quote it
   verbatim with location. Note exact hypotheses/normalizations.
2. Search the later literature up to Dec 2026, recording every query: arXiv API (ti:/abs: keyword searches,
   https://export.arxiv.org/api/query?search_query=...), Semantic Scholar citations of the source
   (https://api.semanticscholar.org/graph/v1/paper/arXiv:<id>/citations?fields=title,year,externalIds,abstract&limit=500
   or DOI:<doi>), Google Scholar / web search via WebSearch, MathOverflow, surveys, authors' recent papers.
   Read any paper that might solve it (abstract AND main theorem statement).
3. Verdict: SOLVED (citation + exact statement) / PARTIALLY SOLVED (what remains, precisely) / STILL OPEN (most
   recent source stating openness, quoted, with year).
4. State of the art: exact best known results (exponents, constants, special cases) with citations; known
   counterexamples/limits; the methods used; what a genuinely NEW partial result would look like (special
   cases, exponent improvements, counterexamples to sub-questions) and which of those look feasible in ~40 h.
Output: targets/<slug>/STATUS.md. Return: verdict + 10-line state of the art + top 3 feasible new-result ideas.
