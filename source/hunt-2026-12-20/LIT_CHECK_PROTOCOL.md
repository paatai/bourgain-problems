# Second-reader protocol for literature resolutions, hunt of 20-21 December 2026

A first worker reported that a problem on the list is already answered in the literature.
You are the independent second reader. Assume the first report may be wrong.
Repository (read only, no git): /agent/repos/bourgain-problems
Write only: source/hunt-2026-12-20/lit-checks/<id>.md

## Task
1. Read the problem sheet problems/<id>-*/problem.tex: the verbatim quotation and the
   question. Write down precisely what would count as an answer to the question as stated
   (all parameters, ranges and quantifiers).
2. Fetch the cited paper yourself (arXiv abstract page, then the PDF or the TeX source).
   Find the cited theorem and copy it verbatim, with its number, the arXiv version, and
   the date of that version.
3. Check that the theorem answers the question as stated: same objects, same range of
   parameters, no extra hypotheses (if there are extra hypotheses, say whether they are
   harmless). If only part of the question is answered, say which part.
4. Check the status of the source: journal (with volume and year) or preprint; any
   published erratum, withdrawal, or later paper disputing it; any independent proof.
5. Check that the result is not AI-generated without human verification; if the source
   says it was produced with AI help, record exactly what it says.

## Output
lit-checks/<id>.md with: the question as stated; the theorem verbatim; the match check;
source status; verdict CONFIRMED-SOLVED | CONFIRMED-PARTIAL | NOT CONFIRMED (why);
suggested one-sentence "solution" text for the catalog (citation, theorem number, and
"(claimed)" if unrefereed). Final message: the verdict and the suggested text.

## Downloads
Keep downloaded papers, arXiv sources and text extracts only in a `refs/` subfolder of your own folder
(for literature workers: `lit/refs/`). They are not committed (see `.gitignore`).
