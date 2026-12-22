# SHEET-TEXT: texts for P003

Written on 22 December 2026 by the writer of the paper. State: 15:23 UTC, for the version of the paper of 15:23 UTC (23 pages). State of the blind reconstructions: **A2 and B3**. The disk becomes green.

(d), the corrections on the origin of the question and on dual spaces, is on the sheet since 13:35 UTC. It is not repeated here.

## What the green disk rests on

**`BLIND-C.md` does not prove the whole Theorem 1.** Its statement has the hypothesis that X has the CPCP. Theorem 1 of the paper does not have it. The other spaces are covered by `BLIND-B2.md`, and this worker had a hint.

| Part of Theorem 1, real scalars | Blind proof | Hint |
|---|---|---|
| X has the CPCP | `BLIND-C.md` | none |
| X fails the CPCP (this is Theorem 2) | `BLIND-B2.md` | one line; it names main ideas of our proof |

Together the two proofs give Theorem 1 for all real spaces, without the constant 58. For complex scalars there is no reconstruction. So the sentence "Theorem 1 was reconstructed without a hint" is not right. All texts below say that one of the two cases was reconstructed with a hint. (a) quotes the hints.

## If one more reconstruction succeeds

In (a) the line after `% GATE` changes. Take the line from here. The codes are those of `PAPER-NOTES.md`, Section 8. Please read the three checks there first.

**A1 and B3**: `BLIND-C2.md` (Theorem 1 with a hint) has a proof, too:

```latex
Three other AI workers, who had not seen the proofs, gave complete proofs for real scalars. Two of them proved Theorem~1 for spaces that have the CPCP, one without a hint and one with this hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.'' The third one proved Theorem~2 with this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum \(h=h^1+\dots+h^q\) plus a telescoping noise \(\eta(\zeta^t-\zeta^{t-1})\) from a copy of \(\ell_1^n\) is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' Together these proofs give Theorem~1 for all real spaces, but not the constant~\(58\). They were not audited. One more attempt, for Theorem~2 without a hint, has not led to a proof so far.
```

**A2 and B1**: `BLIND-B.md` (Theorem 2 without a hint) has a proof, too:

```latex
Three other AI workers, who had not seen the proofs, gave complete proofs for real scalars. One of them proved Theorem~1 for spaces that have the CPCP, without a hint. The others proved Theorem~2, one without a hint and one with this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum \(h=h^1+\dots+h^q\) plus a telescoping noise \(\eta(\zeta^t-\zeta^{t-1})\) from a copy of \(\ell_1^n\) is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' Together these proofs give Theorem~1 for all real spaces, but not the constant~\(58\). They were not audited. One more attempt, for Theorem~1, has not led to a proof so far. This worker has the following hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''
```

**A1 and B1**: both have a proof:

```latex
Four other AI workers, who had not seen the proofs, gave complete proofs for real scalars. Two of them proved Theorem~1 for spaces that have the CPCP, one without a hint and one with this hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.'' The others proved Theorem~2, one without a hint and one with this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum \(h=h^1+\dots+h^q\) plus a telescoping noise \(\eta(\zeta^t-\zeta^{t-1})\) from a copy of \(\ell_1^n\) is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' Together these proofs give Theorem~1 for all real spaces, but not the constant~\(58\). They were not audited.
```

With B1 (both cases then have a proof without a hint) also delete these words:

- in the second paragraph of (a): "`, one of two cases with a hint`"
- in both lines of (c): "`, for spaces that fail the CPCP only with a hint`"
- in (e): "`, in one of two cases with a hint`"

## Before use

1. **Numbers.** The constant 58 and 23 pages. The paper has 23 pages in all four cases A1/A2, B1/B3.
2. **Audits.** Theorem 1 and the list of changes for complex scalars (Section 4.4 of the paper) passed two independent hostile audits: `AUDIT-C.md`, Part B, and `AUDIT-C2.md`, Section 7. Theorem 2 passed one: `AUDIT-C2.md`, Section 7.4. Since the version of 13:57 UTC, which the second auditor read completely, three places of the paper have changed, none of them in Sections 2-7. See `PAPER-NOTES.md`, Section 12.
3. **Label.** It has the form of the label of P010. "Verified for real scalars" is the recommendation of `AUDIT-C2.md`, Section 10.1; I added the words on the hint.
4. **RNP and PCP.** The title of the sheet names both properties. The quoted Problem 1 is only about the RNP. The label, the first words of both lines in (c), the title line in (c), and (b) say that the question for the PCP stays open.
5. In `problems.yaml` the `status` stays OPEN, because it is the literature verdict (as for P010).
6. The text of `our_progress` also stands in `scripts/target_pages.py`, dictionary `OUR`, key `"P003"`. Please change both.
7. **Tests.** (a) and (b) were compiled in copies of the present sheet for all four cases: 5 pages each, no overfull or underfull boxes, no undefined references. The YAML lines were read by PyYAML. In a copy outside the repository `scripts/render_readme.py` gave a green disk and the link to the paper.

## (a) Section "Our progress" of `problems/p003-*/problem.tex`

It replaces the whole present section, from `\section{Our progress}` to the line before `\bigskip\noindent\footnotesize Prepared with ...`.

```latex
\section{Our progress}
\textbf{Label: answered positively for the RNP (AI-generated proof, audited by AI, not checked by a human). The question for the PCP stays open.}

For the RNP the answer to the question is yes, for real and for complex Banach spaces. Verified for real scalars (passed hostile audit and blind reconstruction, one of two cases with a hint). For complex scalars the proof only passed the audits. See ``How the proof was checked'' below.

\emph{Theorem 1.} Let \(X\) be a real or complex Banach space that fails the RNP. Then \(X\) has a closed subspace that fails the RNP and has a Schauder basis with constant at most \(58\).

\emph{In which sense this answers the question.} Diestel and Uhl (1976) and Bourgain (1980, Problem~1) ask whether \(X\) has the RNP if all its subspaces with a Schauder basis have it. Theorem~1 is the contraposition of this statement. The RNP passes to closed subspaces. So a Banach space, real or complex, has the RNP if and only if all its closed subspaces with a Schauder basis have it.

\emph{Theorem 2.} Let \(X\) be a real Banach space that fails the convex point of continuity property (CPCP, Bourgain's property \((*)\)). Then \(X\) has a closed subspace that has a Schauder basis and fails the point of continuity property (PCP), and hence the RNP.

\emph{Idea of the proof of Theorem~1.} The proof starts from a tree of points of \(X\), as in Bourgain's proof for finite-dimensional decompositions: every point is almost a convex combination of its children, and the differences between the points and their children span the blocks of a decomposition. In our version every point has its own block and two groups of children, and children from different groups are separated. At every point we choose at random one child from each group. This gives a random dyadic subtree that uses at most two vectors of every block. For every point of the subtree we take the averages over the points that lie \(n\) levels below it. If all these averages converge, then their limits form a divergent bounded dyadic martingale in the span of blocks of dimension at most \(2\), and this span has a basis. If some of them diverge, then \(X\) does not have type \(p\) for any \(p>1\), because the increments of the averages are sums of many small vectors from different blocks. By a theorem of Pisier, \(X\) then contains the spaces \(\ell_1^n\) uniformly. A telescoping sum with vectors from copies of \(\ell_1^n\) puts the averages, up to a small error, into a subspace with a basis.

\emph{What was known.} With finite-dimensional decompositions in place of bases the theorem is Bourgain's (1980). For bases the answer was known to be yes in the following cases: \(X\) is a dual space (Bourgain, as reported by Diestel in 1978; we found no published proof); \(X\) fails the complete continuity property (Wessel 1987; by the review Zbl 0664.46017 also Ghoussoub, Godefroy and Maurey); \(X\) fails the PCP and does not contain \(\ell^1\) (Ghoussoub and Maurey 1988); \(X\) fails the PCP and satisfies a local condition, property \((*\text{-}K)\), which holds for Banach lattices and for spaces without finite cotype (Girardi and Johnson 1995); \(X\) is a Banach lattice (by the previous case and a theorem of Ghoussoub and Maurey 1985, as quoted by Argyros and Petrakis); \(X\) has an unconditional finite-dimensional decomposition (if such a space fails the RNP, then it contains \(c_0\); see James 1993). For spaces that fail the RNP and have the CPCP, Girardi and Johnson write that their technique ``seems not to work'' (p.~214). We found no earlier proof of Theorem~1 or of Theorem~2. Theorem~1 contains our earlier partial result on spaces without finite cotype.

\emph{What stays open.} The PCP version of the question: if \(X\) has the CPCP and fails the PCP, then Theorem~1 gives a subspace with a basis that fails the RNP, but perhaps none that fails the PCP. The CPCP version: it is known for spaces that do not contain \(\ell^1\) (L{\'{o}}pez-P{\'{e}}rez and Soler Arias 2011), and in Theorem~2 we only show that the subspace fails the PCP. The question of Girardi and Johnson for the complete continuity property is not treated.

\emph{How the proof was checked.} Theorem~1 passed two independent hostile audits by other AI workers, and Theorem~2 passed one. The proof is written for real scalars. A section of the paper lists the changes for complex scalars; both audits included this list.
% GATE (blind reconstruction): only the next line changes when more results are there.
Two other AI workers, who had not seen the proofs, gave complete proofs for real scalars. One of them proved Theorem~1 for spaces that have the CPCP, without a hint. The other one proved Theorem~2 with this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum \(h=h^1+\dots+h^q\) plus a telescoping noise \(\eta(\zeta^t-\zeta^{t-1})\) from a copy of \(\ell_1^n\) is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' Together these proofs give Theorem~1 for all real spaces, but not the constant~\(58\). They were not audited. Two more attempts have not led to a proof so far: one for Theorem~2 without a hint, and one for Theorem~1 with this hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''

The proofs are written up in the paper ``The Radon--Nikod\'ym property is determined by subspaces with a Schauder basis'' (23 pages, 2026, \texttt{papers/}\allowbreak\texttt{p003-}\allowbreak\texttt{schauder-}\allowbreak\texttt{bases-}\allowbreak\texttt{radon-}\allowbreak\texttt{nikodym-}\allowbreak\texttt{property.pdf}). They were generated by an AI system (Grok Bot using Grok Build). The paper is not refereed, and no human has checked it.
```

## (b) The paragraph "What remains"

It replaces the present paragraph, from `\paragraph{What remains}` to the line before `\paragraph{Most recent source confirming openness}`. The present words "It is known in the dual settings above" go away with it. They are not exact for the RNP and the PCP (`AUDIT-C2.md`, Section 10.1).

```latex
\paragraph{What remains}
In the literature: whether every space that fails the RNP has a subspace with a basis that fails the RNP, and the same question for the PCP. For dual spaces Bourgain answered the first question positively (reported by Diestel, see ``Evidence''). With finite-dimensional decompositions in place of bases both questions have a positive answer: for the RNP this is Theorem 2 of Bourgain's paper (p.~136, just before Problem 1), and for the PCP it is Proposition 5.4 of J. Bourgain, "La propri{\'{e}}t{\'{e}} de Radon--Nikodym", Publ. Univ. Pierre et Marie Curie 36 (1979), as quoted by Girardi and Johnson. For the RNP the section ``Our progress'' gives a proof that the answer is yes; it is AI-generated, and no human has checked it. The question for the PCP stays open.

{\sloppy Suppose that a real Banach space \(X\) fails the PCP and that all subspaces of \(X\) with a basis have the PCP. By the results above and by Theorem~2 in the section ``Our progress'', \(X\) has the CPCP (convex point of continuity property) and finite cotype, contains \(\ell^1\), and is not isomorphic to a Banach lattice.\par}
```

## (c) Lines for the lists

**`project_status.yaml`**: delete the present line `P003` under `partial:`, and put this line under `solved:`.

```yaml
  P003: 'for the Radon-Nikodym property (RNP) a positive answer, for real and for complex Banach spaces, to a question of Diestel and Uhl (1976) that Bourgain repeated as Problem 1 (Studia Math. 1980): every real or complex Banach space that fails the RNP has a closed subspace with a Schauder basis that fails the RNP; the same question for the point of continuity property (PCP) stays open; addition: if the space is real and fails the convex point of continuity property (CPCP), the subspace can be chosen without the PCP; no earlier proof found; 22 December 2026, AI-generated proof, passed two hostile audits by AI (the addition: one), verified for real scalars (passed hostile audit and blind reconstruction, for spaces that fail the CPCP only with a hint), not refereed, not checked by a human'
```

**README table** (field `our_progress` of P003 in `problems.yaml`):

```yaml
  our_progress: 'answered positively for the RNP (AI-generated proof, audited by AI, not refereed, not checked by a human), the question for the PCP stays open: every real or complex Banach space that fails the Radon-Nikodym property (RNP) has a closed subspace with a Schauder basis (constant at most 58) that fails the RNP. This answers Problem 2 of Diestel and Uhl (1976), which Bourgain repeated as Problem 1 (1980). The same question for the point of continuity property (PCP) is not answered. Addition: if the space is real and fails the convex point of continuity property (CPCP), the subspace can be chosen without the PCP. Verified for real scalars (passed hostile audit and blind reconstruction, for spaces that fail the CPCP only with a hint); for complex scalars the proof only passed the audits. Known before: the theorem with finite-dimensional decompositions in place of bases (Bourgain 1980), and bases for dual spaces (Bourgain, as reported by Diestel in 1978), for spaces that fail the complete continuity property (Wessel; Ghoussoub, Godefroy and Maurey), for spaces without the PCP that do not contain l^1 (Ghoussoub and Maurey) or satisfy a local condition (Girardi and Johnson), and for Banach lattices. We found no earlier proof of the general case'
```

**List of results** (entry P003 of `recorded_results.yaml`: title line and 8 keywords; the date is yours):

```yaml
P003:
  date: 'YYYY-MM-DD HH:MM'
  title: 'A positive answer to a question of Diestel and Uhl (1976) that Bourgain repeated as Problem 1 (1980): the Radon-Nikodym property is determined by subspaces with a Schauder basis (the question for the point of continuity property stays open)'
  keywords: [Radon-Nikodym property, Schauder basis, finite-dimensional decomposition, point of continuity property, convex point of continuity property, bounded martingales, type of Banach spaces, random dyadic trees]
```

The link to the paper appears by itself, because the file name begins with `papers/p003-`.

## (e) Sentences for announcements

The first and the last part are the text that `AUDIT-C2.md`, Section 11.4, accepts, word for word.

> An AI-generated, unrefereed proof, which no human has checked, shows that a real or complex Banach space has the Radon-Nikodym property if all its closed subspaces with a Schauder basis have it; this answers with yes a question that Diestel and Uhl asked in 1976 and that Bourgain repeated as Problem 1 in 1980.
>
> The proof passed two independent hostile audits and, for real scalars, a blind reconstruction by other AI workers, in one of two cases with a hint.
>
> Known before were the same statement with finite-dimensional decompositions in place of bases and the case of dual spaces, both due to Bourgain, and other special cases (Wessel, Ghoussoub-Godefroy-Maurey, Ghoussoub-Maurey, Girardi-Johnson). We found no earlier proof of the general statement. The same questions for the PCP, the CPCP and the CCP are not settled.

These parts must stay in every shorter form: AI-generated, unrefereed, not checked by a human; the question of Diestel and Uhl (1976); "we found no earlier proof"; the question for the PCP is open.

## Sentences that should not be used

- "Theorem 1 was reconstructed without a hint": this is right only for real spaces that have the CPCP.
- "The question for the RNP and the PCP is answered", or "the RNP, the PCP and the CPCP are determined by the subspaces with a basis": only the RNP.
- "We solved a problem posed by Bourgain in 1980": the question is not his, and the status is missing.
- "Problem 1 is solved", without "AI-generated, unrefereed, not checked by a human" next to it.
- "The proof has been verified" or "the theorem is established", without saying by whom.
- "X has the CPCP if and only if every subspace with a basis has the PCP": this is false (the space B_infinity has a basis and the CPCP and fails the PCP).
- "Every Banach space without the RNP contains a bounded dyadic tree": this is false (Bourgain and Rosenthal).
- "Nothing was known for spaces with the CPCP": the case of dual spaces was known.
- Any sentence about good or best basis constants. The constant in the paper is 58, and it is not the best one.
- "New theorem" or "first proof" as a fact; only "we found no earlier proof".
- Theorem 2 for complex spaces: it is not treated.
- "The blind reconstruction confirms the complex case": the reconstructions are for real scalars only.
