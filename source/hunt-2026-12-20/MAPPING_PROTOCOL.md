# Mapping protocol: AI-produced results of Oct-Dec 2026 against the catalog

Since the catalog's sweep of 10 December 2026, several large collections of AI-produced results appeared. Some come
with machine-checked Lean proofs. This protocol maps them against the 255 problems that are not green.
Repository (read only, no git): /agent/repos/bourgain-problems
Write only: source/hunt-2026-12-20/lit/<M1|M2|M3>.md. Downloads in source/hunt-2026-12-20/lit/refs/ (not committed).
Local copies: /home/ubuntu/work/formal/contents.md (openai/math manuscript map with abstracts, 386 families),
/home/ubuntu/work/formal/formalization.yaml (its Lean catalogue), /home/ubuntu/work/formal/history.md.

## Sources to map
1. openai/math (github.com/openai/math): 756 manuscripts in 386 families by an OpenAI model; about 42% of top-line
   results have Lean formalizations (lean/formalization.yaml, Comparator challenges). Some families are
   unformalized, and the README says unformalized results "could have issues". Releases after 9 December: families
   382 to 386 (12-19 December). Earlier families may also be unmapped: the 10 December sweep used only a few of
   them (local smoothing, Kakeya, restriction, Bochner-Riesz, entropy duality).
2. Alpoge-Anonymous-Claude: 41 Lean statements announced by L. Alpoge on 7 December 2026, with proofs released on
   12 December. A. V. Sutherland verified all of them (https://math.mit.edu/~drew/alpoge-anon-claude/, readable
   edition github.com/AndrewVSutherland/alpoge-anon-claude). The README lists 62 further theorems, and 60 of them
   have standalone checked statements. The 41 include abc over Q and over number fields, Szpiro, Vojta,
   Bombieri-Lang, uniform and effective Mordell, effective Roth and subspace, Zilber-Pink, torsion, Serre
   uniformity, Skolem, Erdos-Szemeredi, the extended Riemann hypothesis (Dedekind zeta functions) and Artin
   holomorphy.
3. L. Sernau, readable rewrite lsernau/abc-lean (287 theorems, commit 6b1a33c, 18 December), verified by
   Sutherland on 20 December (https://math.mit.edu/~drew/abc-lean/). Also Sutherland's pages for openai/math
   families: math.mit.edu/~drew/abc, /vojta, /zilber-pink, /erh.
4. Earlier: L. Alpoge's Lean proof of RH and GRH for Dirichlet L-functions (20 November 2026), already used for P272
   and P389.

## Task
For each problem in your group (listed in the kickoff message):
1. Read its sheet's question (problems/<id>-*/problem.tex, the Question and "What remains" parts).
2. Decide whether a result in the sources answers it, or makes a known conditional result unconditional (for
   example, a theorem of Bourgain proved under GRH, abc, or Bombieri-Lang, where the hypothesis is now a checked
   theorem), or gives partial progress.
3. For every candidate, open the manuscript or the Lean statement. Quote the theorem, and record its formalization
   status: whether a Lean proof of that exact theorem exists, who checked it, and whether a Comparator or
   Sutherland check exists. Check that the formal statement says what the question asks.

## Catalog rule (the coordinator applies it; you only report)
- A formal proof of a statement that matches the question, checked by an independent verifier: candidate for
  "SOLVED (claimed)" (yellow), as for P272.
- An unformalized AI-written manuscript: candidate only if a human expert has verified it publicly, or if the
  project audits it. Otherwise the claim is recorded on the sheet and the disk does not change.
- Conditional theorem plus a checked proof of the hypothesis: candidate, if the conditional theorem is in a refereed
  paper (or checked by us) and the formal statement of the hypothesis covers exactly what the theorem uses. Note
  whether the version of GRH, RH or abc proved is the one needed: Dirichlet, Dedekind, Hecke, Artin, GL(2), or
  explicit constants.

## Output (append as you go)
One entry per problem with a hit, in the same format as LIT_PROTOCOL.md (Sheet, Searches, Findings, Verdict, Why,
Confidence). Verdicts: RESOLVED-FORMAL | RESOLVED-UNFORMALIZED | CONDITIONAL-NOW-UNCONDITIONAL | NEW PARTIAL |
NO HIT. Problems with no hit go in one line at the end. Your final message lists the hits in a table, strongest first.
