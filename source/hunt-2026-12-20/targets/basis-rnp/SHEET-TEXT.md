# SHEET-TEXT: texts for P003

Written on 22 December 2026 by the writer of the paper. State: 18:26 UTC. These texts belong to the version of the paper of 18:24 UTC (24 pages, code **D1-A2-B1**; `PAPER-NOTES.md`, Section 14). The sheet in the repository has my texts of 17:10 UTC, parts (a) and (b) word for word.

## What is new since 17:10 UTC

Two sentences for the sheet:

| Place | Change |
|---|---|
| (a), "How the proof was checked", the line after `% GATE` | new sentence after the hint: "`The requests to the last two workers also listed known theorems that may be used, among them Rosenthal's \(\ell^1\) theorem.`" |
| (d), new: "Previous results", item on Lopez and Mena | the version for sets of the theorem of Ghoussoub and Maurey; a known result, without a label |

Changes in texts that are for later:

| Place | Change |
|---|---|
| paragraph on the note about the CCP | 13 pages; new sentences on the checks of the note; the definition of the CCP is replaced by a pointer to "Previous results", so that the sheet stays at 5 pages |
| line for the case that the last blind attempt succeeds | the same new sentence on the known theorems; "three of these proofs" for "the first three proofs", which was not clear |

Nothing else is changed: not (b), not (c), not (e), and not the optional remark S3. S3 uses only Lemma H of `PCP-PARTIAL-2.md` and Proposition 5 of Girardi and Johnson. It uses neither Corollary 5 nor Theorem 4 (i) of `PCP-PARTIAL-3.md`.

## (a) Section "Our progress" of `problems/p003-*/problem.tex`

It replaces the whole present section, from `\section{Our progress}` to the line before `\bigskip\noindent\footnotesize Prepared with ...`.

```latex
\section{Our progress}
\textbf{Label: answered positively for the RNP (AI-generated proof, audited by AI, not checked by a human). The question for the PCP stays open.}

For the RNP the answer to the question is yes, for real and for complex Banach spaces. Verified for real scalars (passed hostile audit and blind reconstruction). For complex scalars the proof only passed the audits. See ``How the proof was checked'' below.

\emph{Theorem 1.} Let \(X\) be a real or complex Banach space that fails the RNP. Then \(X\) has a closed subspace that fails the RNP and has a Schauder basis with constant at most \(58\).

\emph{In which sense this answers the question.} Diestel and Uhl (1976) and Bourgain (1980, Problem~1) ask whether \(X\) has the RNP if all its subspaces with a Schauder basis have it. Theorem~1 is the contraposition of this statement. The RNP passes to closed subspaces. So a Banach space, real or complex, has the RNP if and only if all its closed subspaces with a Schauder basis have it.

\emph{Theorem 2.} Let \(X\) be a real Banach space that fails the convex point of continuity property (CPCP, Bourgain's property \((*)\)). Then \(X\) has a closed subspace that has a Schauder basis and fails the point of continuity property (PCP), and hence the RNP.

\emph{Idea of the proof of Theorem~1.} The proof starts from a tree of points of \(X\), as in Bourgain's proof for finite-dimensional decompositions: every point is almost a convex combination of its children, and the differences between the points and their children span the blocks of a decomposition. In our version every point has its own block and two groups of children, and children from different groups are separated. At every point we choose at random one child from each group. This gives a random dyadic subtree that uses at most two vectors of every block. For every point of the subtree we take the averages over the points that lie \(n\) levels below it. If all these averages converge, then their limits form a divergent bounded dyadic martingale in the span of blocks of dimension at most \(2\), and this span has a basis. If some of them diverge, then \(X\) does not have type \(p\) for any \(p>1\), because the increments of the averages are sums of many small vectors from different blocks. By a theorem of Pisier, \(X\) then contains the spaces \(\ell_1^n\) uniformly. A telescoping sum with vectors from copies of \(\ell_1^n\) puts the averages, up to a small error, into a subspace with a basis.

\emph{What was known.} With finite-dimensional decompositions in place of bases the theorem is Bourgain's (1980). For bases the answer was known to be yes in the following cases: \(X\) is a dual space (Bourgain, as reported by Diestel in 1978; we found no published proof); \(X\) fails the complete continuity property (Wessel 1987; by the review Zbl 0664.46017 also Ghoussoub, Godefroy and Maurey); \(X\) fails the PCP and does not contain \(\ell^1\) (Ghoussoub and Maurey 1988); \(X\) fails the PCP and satisfies a local condition, property \((*\text{-}K)\), which holds for Banach lattices and for spaces without finite cotype (Girardi and Johnson 1995); \(X\) is a Banach lattice (by the previous case and a theorem of Ghoussoub and Maurey 1985, as quoted by Argyros and Petrakis); \(X\) has an unconditional finite-dimensional decomposition (if such a space fails the RNP, then it contains \(c_0\); see James 1993). For spaces that fail the RNP and have the CPCP, Girardi and Johnson write that their technique ``seems not to work'' (p.~214). We found no earlier proof of Theorem~1 or of Theorem~2. Theorem~1 contains our earlier partial result on spaces without finite cotype.

\emph{What stays open.} The PCP version of the question: if \(X\) has the CPCP and fails the PCP, then Theorem~1 gives a subspace with a basis that fails the RNP, but perhaps none that fails the PCP. For closed subspaces of \(L_1(\mu)\), and more generally of Banach lattices that do not contain \(c_0\), the question has a positive answer for the PCP, too. In these spaces the RNP and the PCP are equivalent: for \(L_1(\mu)\) by a theorem of Bourgain and Rosenthal (1980, quoted by Mart{\'{\i}}nez-Abej{\'{o}}n, Odell and Popov 2005, p.~176), and for lattices by a theorem of Ghoussoub and Maurey (1985, quoted by Argyros and Petrakis 1991, p.~20). So the subspace in Theorem~1 fails the PCP. The CPCP version: it is known for spaces that do not contain \(\ell^1\) (L{\'{o}}pez-P{\'{e}}rez and Soler Arias 2011), and in Theorem~2 we only show that the subspace fails the PCP. The question of Girardi and Johnson for the complete continuity property is not treated.

\emph{How the proof was checked.} Theorem~1 passed two independent hostile audits by other AI workers. The same two workers audited the proof of Theorem~2; the second one knew that the first audit of this proof had been positive, but not its details. This worker also wrote formal proofs of Theorem~1 for real scalars and of Theorem~2 in Lean~4 with Mathlib (\texttt{papers/}\allowbreak\texttt{ancillary/}\allowbreak\texttt{p003/}). That the formal statements have the same meaning as these two statements was checked only by AI workers. The proofs are written for real scalars. For Theorem~1 a section of the paper lists the changes for complex scalars; both audits included this list.
% GATE (blind reconstruction): only the next line changes when more results are there.
Three other AI workers, who had not seen the proofs, gave complete proofs for real scalars. One of them proved Theorem~1 for spaces that have the CPCP, without a hint; but the request named Bourgain's theorem and tools for its proof in this case (an operator from \(L_1\) to \(X\), the images of the probability densities on a set, small convex combinations, the order of the choices). The others proved Theorem~2, one without a hint and one with this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum \(h=h^1+\dots+h^q\) plus a telescoping noise \(\eta(\zeta^t-\zeta^{t-1})\) from a copy of \(\ell_1^n\) is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' The requests to the last two workers also listed known theorems that may be used, among them Rosenthal's \(\ell^1\) theorem. Already the two proofs without a hint together give Theorem~1 for all real spaces, but not the constant~\(58\). One of the two auditors read the three proofs line by line and found no error. One more attempt, for Theorem~1, has not led to a proof so far. This worker has the following hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''

The proofs are written up in the paper ``The Radon--Nikod\'ym property is determined by subspaces with a Schauder basis'' (24 pages, 2026, \texttt{papers/}\allowbreak\texttt{p003-}\allowbreak\texttt{schauder-}\allowbreak\texttt{bases-}\allowbreak\texttt{radon-}\allowbreak\texttt{nikodym-}\allowbreak\texttt{property.pdf}). They were generated by an AI system (Grok Bot using Grok Build). The paper is not refereed, and no human has checked it.
```

## (b) The paragraph "What remains"

It replaces the present paragraph, from `\paragraph{What remains}` to the line before `\paragraph{Most recent source confirming openness}`.

```latex
\paragraph{What remains}
In the literature: whether every space that fails the RNP has a subspace with a basis that fails the RNP, and the same question for the PCP. For dual spaces Bourgain answered the first question positively (reported by Diestel, see ``Evidence''). With finite-dimensional decompositions in place of bases both questions have a positive answer: for the RNP this is Theorem 2 of Bourgain's paper (p.~136, just before Problem 1), and for the PCP it is Proposition 5.4 of J. Bourgain, "La propri{\'{e}}t{\'{e}} de Radon--Nikodym", Publ. Univ. Pierre et Marie Curie 36 (1979), as quoted by Girardi and Johnson. For the RNP the section ``Our progress'' gives a proof that the answer is yes; it is AI-generated, and no human has checked it. The question for the PCP stays open.

{\sloppy Suppose that a real Banach space \(X\) fails the PCP and that all subspaces of \(X\) with a basis have the PCP. By the results above, by Theorem~2 and by the paragraph ``What stays open'' in the section ``Our progress'', \(X\) has the CPCP (convex point of continuity property) and finite cotype, contains \(\ell^1\), and is not isomorphic to a closed subspace of a Banach lattice that does not contain \(c_0\); in particular, it is isomorphic neither to a Banach lattice nor to a subspace of \(L_1(\mu)\).\par}
```

## (d) One sentence for "Previous results"

In the item on G. Lopez and J. F. Mena, directly after "`(N. Ghoussoub, B. Maurey, J. Funct. Anal. 78 (1988) 271--305, Theorem IV.6, as quoted there on p.~1183).`" and before "`In general the question was open:`". Without a label, because it is a known result:

```latex
There is also a version for sets: if a closed bounded subset of \(X\) fails the PCP and contains no sequence equivalent to the unit vector basis of \(\ell^1\), then \(X\) has a subspace with a Schauder basis that fails the PCP. This follows from G. L{\'{o}}pez P{\'{e}}rez, J. A. Soler Arias, Israel J. Math. 191 (2012) 347--361, Theorem 2.4 (known to us from a review and from the thesis of J. A. Soler Arias, Granada 2012).
```

This is the text of `AUDIT-PCP-3.md`, Section 8. Only the last bracket is mine: the article itself was not open to us, and other items of the list say the same for their sources.

## (c) Lines for the lists

**`project_status.yaml`**, under `solved:`

```yaml
  P003: 'for the Radon-Nikodym property (RNP) a positive answer, for real and for complex Banach spaces, to a question of Diestel and Uhl (1976) that Bourgain repeated as Problem 1 (Studia Math. 1980): every real or complex Banach space that fails the RNP has a closed subspace with a Schauder basis that fails the RNP; the same question for the point of continuity property (PCP) stays open; addition: if the space is real and fails the convex point of continuity property (CPCP), the subspace can be chosen without the PCP (for real spaces there are formal proofs of the theorem on the RNP and of this addition in Lean 4); no earlier proof found; 22 December 2026, AI-generated proof, passed two hostile audits by AI (also the addition), verified for real scalars (passed hostile audit and blind reconstruction), not refereed, not checked by a human'
```

**README table** (field `our_progress` of P003 in `problems.yaml`; the same text, without the quotation marks, in `scripts/target_pages.py`):

```yaml
  our_progress: 'answered positively for the RNP (AI-generated proof, audited by AI, not refereed, not checked by a human), the question for the PCP stays open: every real or complex Banach space that fails the Radon-Nikodym property (RNP) has a closed subspace with a Schauder basis (constant at most 58) that fails the RNP. This answers Problem 2 of Diestel and Uhl (1976), which Bourgain repeated as Problem 1 (1980). The same question for the point of continuity property (PCP) is not answered. Addition: if the space is real and fails the convex point of continuity property (CPCP), the subspace can be chosen without the PCP (for real spaces there are formal proofs of the theorem on the RNP and of this addition in Lean 4). Verified for real scalars (passed hostile audit and blind reconstruction); for complex scalars the proof only passed the audits. Known before: the theorem with finite-dimensional decompositions in place of bases (Bourgain 1980), and bases for dual spaces (Bourgain, as reported by Diestel in 1978), for spaces that fail the complete continuity property (Wessel; Ghoussoub, Godefroy and Maurey), for spaces without the PCP that do not contain l^1 (Ghoussoub and Maurey) or satisfy a local condition (Girardi and Johnson), and for Banach lattices. We found no earlier proof of the general case'
```

**List of results** (entry P003 of `recorded_results.yaml`: title line and 8 keywords; the date is yours). Not changed:

```yaml
P003:
  date: 'YYYY-MM-DD HH:MM'
  title: 'A positive answer to a question of Diestel and Uhl (1976) that Bourgain repeated as Problem 1 (1980): the Radon-Nikodym property is determined by subspaces with a Schauder basis (the question for the point of continuity property stays open)'
  keywords: [Radon-Nikodym property, Schauder basis, finite-dimensional decomposition, point of continuity property, convex point of continuity property, bounded martingales, type of Banach spaces, random dyadic trees]
```

The link to the paper appears by itself, because the file name begins with `papers/p003-`.

## (e) Sentences for announcements

> An AI-generated, unrefereed proof, which no human has checked, shows that a real or complex Banach space has the Radon-Nikodym property if all its closed subspaces with a Schauder basis have it; this answers with yes a question that Diestel and Uhl asked in 1976 and that Bourgain repeated as Problem 1 in 1980.
>
> The proof passed two independent hostile audits and, for real scalars, a blind reconstruction by other AI workers.
>
> Known before were the same statement with finite-dimensional decompositions in place of bases and the case of dual spaces, both due to Bourgain, and other special cases (Wessel, Ghoussoub-Godefroy-Maurey, Ghoussoub-Maurey, Girardi-Johnson). We found no earlier proof of the general statement. The same questions for the PCP, the CPCP and the CCP are not settled.

These parts must stay in every shorter form: AI-generated, unrefereed, not checked by a human; the question of Diestel and Uhl (1976); "we found no earlier proof"; the question for the PCP is open.

## Optional: the remark on the PCP (S3)

`AUDIT-PCP-2.md` is final (16:29 UTC, VALID WITH MINOR FIXES). So S3 may be used, with the label "audit only" that is in the text. It is a paragraph of its own in (a), directly after "What stays open". The wording is that of `AUDIT-PCP-2.md`, Section 7, with the credits to Girardi and Johnson (1995, Proposition 5), Szarek (1987, Proposition 5.5) and Pelczynski (1971). I added the definition of l_2(X), the word "closed", the words "for some K", and the last sentence. S2 of my older file is contained in S3 and is not needed any more.

```latex
\emph{Remark on the PCP. Audit only (AI-generated; one hostile audit by another AI worker, who also checked a second write-up of the same proof; no blind reconstruction; not checked by a human).} Let \(X\) be a real or complex Banach space, and suppose that there is a constant \(C\) such that every finite-dimensional subspace of \(X\) is \(C\)-isomorphic to a subspace of every closed finite-codimensional subspace of \(X\). If \(X\) fails the PCP, then \(X\) has a closed subspace with a Schauder basis that fails the PCP. In particular, any Banach space \(X\) has the PCP if and only if every closed subspace of \(\ell_2(X)\) with a Schauder basis has it. Here \(\ell_2(X)\) is the space of all sequences \((x_i)\) in \(X\) with \(\sum\|x_i\|^2<\infty\). The new part is a lemma: such spaces have, for some \(K\), the local property \((*\text{-}K)\) of Girardi and Johnson, and their Proposition~5 (1995) then gives the subspace. The proof of the lemma is a variant, with Haar functions, of constructions of Pe{\l}czy{\'{n}}ski (1971) and Szarek (1987, Proposition~5.5). We did not find the result in the literature. The proof is not in the paper.
```

## Later: when the note on the CCP is public

**Only then**, and only if its audit and its label stay as they are now. The auditor of the note read the version before the final one. **So he has to read the changed lines of the final version first** (list: my message on the note, and `second-final.diff` in the folder of the note). The note is "Local bases far out in Banach spaces, and the complete continuity property". Three changes:

1. In (a), at the end of "What stays open", replace the sentence "`The question of Girardi and Johnson for the complete continuity property is not treated.`" by "`For the question of Girardi and Johnson on the complete continuity property see the next paragraph.`"
2. In (a), directly after "What stays open", add the following paragraph. It contains S3; so do not use S3 as well.
3. In (e), the last sentence becomes: "The same questions for the PCP and the CPCP are not settled."

```latex
\emph{A separate note on the CCP and the PCP (AI-generated, not refereed, not checked by a human).} Girardi and Johnson (1995, p.~207) asked the same question for the complete continuity property (CCP, defined in ``Previous results''). The note answers it with yes: every real or complex Banach space that fails the CCP has a closed subspace with a Schauder basis that fails the CCP. The main step is that every infinite-dimensional Banach space has the local property \((**\text{-}K)\) of Girardi and Johnson with \(K=25\). The rest follows the proof of their Corollary~4. For the PCP the same method gives a special case. Let \(X\) be a real or complex Banach space, and suppose that there is a constant \(C\) such that every finite-dimensional subspace of \(X\) is \(C\)-isomorphic to a subspace of every closed finite-codimensional subspace of \(X\). If \(X\) fails the PCP, then \(X\) has a closed subspace with a Schauder basis that fails the PCP. In particular, any Banach space \(X\) has the PCP if and only if every closed subspace of \(\ell_2(X)\) with a Schauder basis has it. Here \(\ell_2(X)\) is the space of all sequences \((x_i)\) in \(X\) with \(\sum\|x_i\|^2<\infty\). The step from the local property to the subspace is Proposition~5 of Girardi and Johnson. The constructions are variants of those of Pe{\l}czy{\'{n}}ski (1971) and Szarek (1987). We found no earlier proof of these results. 
% GATE (note on the CCP): the next line changes when the results are there.
Another AI worker audited the note and found no error in the proofs. Two further AI workers proved the result on the CCP again. They were given the statements and the names of some standard tools, and one of them also a hint of one sentence. 
The note is ``Local bases far out in Banach spaces, and the complete continuity property'' (13 pages, 2026, \texttt{papers/}\allowbreak\texttt{p003-}\allowbreak\texttt{local-}\allowbreak\texttt{bases-}\allowbreak\texttt{complete-}\allowbreak\texttt{continuity.pdf}).
```

## If the last blind attempt succeeds (A1 and B1)

`BLIND-C2.md` (Theorem 1 for spaces that have the CPCP, with a hint) is the only blind that has no proof. If it gets one, only the line after `% GATE (blind reconstruction)` changes. The other texts stay as they are, because this part of Theorem 1 already has a proof without a hint (`BLIND-C.md`). First look at the request in `BLIND-C2.md`: if it had more than the statement and the hint, for example a list of known facts, then the line must say so.

```latex
Four other AI workers, who had not seen the proofs, gave complete proofs for real scalars. Two of them proved Theorem~1 for spaces that have the CPCP, one without a hint and one with this hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.'' The requests to these two workers also named Bourgain's theorem and tools for its proof in this case (an operator from \(L_1\) to \(X\), the images of the probability densities on a set, small convex combinations, the order of the choices). The others proved Theorem~2, one without a hint and one with this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum \(h=h^1+\dots+h^q\) plus a telescoping noise \(\eta(\zeta^t-\zeta^{t-1})\) from a copy of \(\ell_1^n\) is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' The requests to the last two workers also listed known theorems that may be used, among them Rosenthal's \(\ell^1\) theorem. Already two proofs without a hint together give Theorem~1 for all real spaces, but not the constant~\(58\). One of the two auditors read three of these proofs line by line and found no error.
```

## What the green disk rests on

| Part of Theorem 1, real scalars | Blind proof without a hint | Blind proof with a hint |
|---|---|---|
| X has the CPCP | `BLIND-C.md` | `BLIND-C2.md`, no proof so far |
| X fails the CPCP (this is Theorem 2) | `BLIND-B.md` | `BLIND-B2.md` |

`BLIND-C.md` and `BLIND-B.md` together give Theorem 1 for all real spaces, without the constant 58. No single worker proved the whole Theorem 1. For complex scalars there is no reconstruction. The auditor of `AUDIT-D.md` read the three blind proofs line by line (Section 13 there): no error, no gap.

**What the workers were given besides the statement.** `BLIND-C.md` and `BLIND-C2.md`: also a paragraph with Bourgain's theorem on finite-dimensional decompositions and tools for its proof in this case (an operator T from L_1 to X, the sets C(A), small convex combinations, functionals before points), and the names of two special cases (non-trivial type; l_1^n uniformly). `BLIND-B.md` and `BLIND-B2.md`: also a list of known facts that may be used (Bourgain's theorem on finite-dimensional decompositions; Rosenthal's l_1 theorem and the theorem of Bourgain, Fremlin and Talagrand; James' distortion theorem; larger finite-dimensional spaces with a good basis, by Pelczynski and by Johnson, Rosenthal and Zippin), and a remark that the difficulty is that the finite-dimensional spaces in Bourgain's construction may have no good bases. `BLIND-B2.md` had the hint as well.

## Before use

1. **Numbers.** The constant 58 and 24 pages.
2. **Audits.** Theorem 1 and the list of changes for complex scalars (Section 4.4 of the paper): `AUDIT-C.md`, Part B, and `AUDIT-C2.md`, Section 7. Theorem 2: `AUDIT-B.md` (older form) and `AUDIT-C2.md`, Section 7.4 (printed form), by one auditor; `AUDIT-D.md` (printed form), by the auditor of `AUDIT-C.md`. S1 is not a new theorem and has the label of Theorem 1 (`AUDIT-PCP.md`, Section 7).
3. **Formal proofs.** They cover Theorem 1 for real scalars (RNP by vector measures) and Theorem 2 (RNP by vector measures and in the form (R3)): the constant 58, no unproved hypothesis, only the three standard axioms of Lean. Another worker compared the formal statements with the paper (`audit-C2/LEAN-STATEMENTS.md`). The texts name the folder `papers/ancillary/p003/`; it is in the repository.
4. **RNP and PCP.** The title of the sheet names both properties. The quoted Problem 1 is only about the RNP. The label, the first words of both lines in (c), the title line in (c), and (b) say that the question for the PCP stays open. S1, S3 and the note do not change this: for the PCP they are about special spaces.
5. In `problems.yaml` the `status` stays OPEN, because it is the literature verdict (as for P010).
6. **Tests.** (a), (b) and (d) were compiled in copies of the present sheet, without a remark, with S3, and with the paragraph on the note, each also with the line for the last blind attempt: 5 pages each, no overfull or underfull boxes, no undefined references. With the paragraph on the note page 5 is full; one more line would give a sixth page. The YAML lines were read by PyYAML.

## Sentences that should not be used

- "Theorem 1 was reconstructed by one blind worker": two workers proved the two halves.
- "Two independent audits of Theorem 2", or "three auditors": there were two auditors, and both audited both theorems. The second auditor of Theorem 2 knew that the first audit had been positive (`AUDIT-D.md`, Sections 0 and 10, No. 4).
- "Theorem 2 was proved again without a hint", without the sentence on the list of known theorems.
- The version for sets in (d) as a result of this project: it is known (Lopez Perez and Soler Arias 2012).
- "The answer to the question of Diestel and Uhl was checked by a computer": the formal proofs cover real spaces only, and a computer checks the proof, but not the meaning of the statement.
- "The question for the RNP and the PCP is answered", or "the RNP, the PCP and the CPCP are determined by the subspaces with a basis": only the RNP.
- "The question for the PCP is answered": it stays open in general.
- "We prove that the RNP and the PCP are equivalent for subspaces of L_1": this is known (Bourgain and Rosenthal 1980). New is only what Theorem 1 adds to it.
- "A new method for the PCP": the method is that of Bourgain, Rosenthal, and Girardi and Johnson.
- S3 without the credit to Girardi and Johnson (1995, Proposition 5), or without "audit only".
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
