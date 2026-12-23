# SHEET-TEXT-2: P010

Written on 22 December 2026 by the constructor (AI, Grok Build). Proposal only: no sheet and no status file was changed. The texts belong to the paper
`papers/p010-translation-invariant-subspaces-isomorphic-l1.pdf` ("Translation invariant subspaces of L^1(G) isomorphic to L^1(G) are complemented").
The LaTeX blocks were compiled together in a scratch copy of the sheet (5 pages, no warnings, the changed pages were looked at). The YAML lines were read back with a parser.

**Both gates are passed.** Two blind reconstructions are complete (14:12 and 14:14 UTC). The hostile audit (`AUDIT-2.md`, Section 12.7, 14:57 UTC) gives the verdict
VALID, "no required change left", for the final text of the paper (sha256 of the .tex `3f228b4025529e6e1eb39d992fb511656ed4dcee7a4418a53a82053d444dcac8`). Its one change for this file (Section 12.10 there) is entered. So the [GATE] marks of the earlier version of this
file were removed.

For the coordinator:

1. **Label.** I use the label that you gave: "Answered positively (AI-generated proof, audited by AI, not checked by a human)". The other rows of the README say "verified (passed hostile audit and blind reconstruction)". The audit
   (Section 9.6) does not accept "verified" without the words "AI-generated, not refereed".
2. **Literature verdict.** It stays OPEN with "evidence corrected on 22 December 2026": it is the verdict on the literature, and we found no earlier answer.
3. **Public wording.** The sentence accepted by the audit (its Section 9.5) is at the end of (d).

## (a) Section "Our progress" (replaces "No progress yet.")

```latex
\section{Our progress}
\textbf{Label: answered positively (AI-generated proof, audited by AI, not checked by a human).}

The answer to Problem~5 is yes.

\emph{Notation.} \(G\) is a compact abelian group with dual group \(\Gamma\). The spaces \(L^1_\Lambda\), the coset ring and quasi-Cohen sets are explained under ``Previous results''. Scalars are complex; for real scalars Theorem~1 follows by complexification.

\emph{Theorem 1.} If a translation-invariant subspace \(E\) of \(L^1(G)\) is isomorphic to \(L^1(G)\), then \(E\) is complemented in \(L^1(G)\).

\emph{Theorem 2.} Let \(\Lambda\subset\Gamma\) be quasi-Cohen, and let \(Q\) be the quotient map from \(L^1(G)\) onto \(L^1(G)/L^1_\Lambda\). Then exactly one of the following two statements holds. (i) \(L^1_\Lambda\) is complemented in \(L^1(G)\). (ii) There are different elements \(x_1,x_2,\dots\) of \(\Gamma\setminus\Lambda\) such that \(\max_j|a_j|\le\|\sum_ja_jQ(x_j)\|\le2\max_j|a_j|\) for all finite sequences of complex numbers \(a_j\). So in case (ii) the quotient space contains a copy of \(c_0\).

\emph{Theorem 3.} For every \(\Lambda\subset\Gamma\) the following are equivalent: \(L^1_\Lambda\) is complemented in \(L^1(G)\); every bounded operator from \(L^1_\Lambda\) to a Hilbert space is 1-summing; \(\Lambda\) is quasi-Cohen and \(L^1_\Lambda\) is complemented in its second dual.

\emph{Idea of the proof.} Let \(\Lambda\) be quasi-Cohen and not in the coset ring, and let \(B=\Gamma\setminus\Lambda\). The closure of the set of characters in the weak* topology of \(L^\infty(|\mu|)\), where \(\mu\) is the measure that belongs to \(\Lambda\), is a compact semigroup. In general \(p-p\ne0\) for its elements. By a criterion of Host and Parreau there is a point \(p\) in the closure of \(B\) such that all points \(p+k(p-p)\), \(k\ge1\), are in the closure of \(\Lambda\). The paper contains another proof of this criterion, by the Cantor--Bendixson rank as for stable sets in model theory. Now choose \(x_1,x_2,\dots\) in \(B\) one after the other, close to \(p\). Then all sums \(\sum\varepsilon_jx_j\) with \(\varepsilon_j\in\{-1,0,1\}\), \(\sum\varepsilon_j=1\) and at least three nonzero terms are in \(\Lambda\). If \(|a_j|\le1\), an average of Riesz products is a function of norm at most 2 that has the Fourier coefficient \(a_j\) at \(x_j\) and whose transform vanishes at all other points of \(B\). This proves (ii). In case (ii) \(L^1_\Lambda\) is not complemented in its second dual, by an argument of Kwapie{\'{n}} that Kalton and Pe{\l}czy{\'{n}}ski published in 1997. So it is not isomorphic to \(L^1(G)\). With the necessary condition above this proves Theorem~1.

\emph{How close known results come.} The main step is the criterion of Host and Parreau (1978, 1986). For the groups \(\Gamma\) in which all elements have order at most 2, Theorem~1 also follows from a theorem of Cheung, Hatami, Zhao and Zilberstein (2024) and the results above. As far as we could see, Problem~5 is not mentioned in these papers. We found no earlier answer, but the search was incomplete (see above).

\emph{What stays open.} The proof gives no explicit bound for the norm of a projection onto \(E\) in terms of the Banach--Mazur distance of \(E\) and \(L^1(G)\). Groups that are not compact or not abelian are not treated.

{\sloppy The proofs are written up in the paper ``Translation invariant subspaces of \(L^1(G)\) isomorphic to \(L^1(G)\) are complemented'' (9 pages, 2026, \texttt{papers/}\allowbreak\texttt{p010-translation-}\allowbreak\texttt{invariant-subspaces-}\allowbreak\texttt{isomorphic-l1.pdf}). They were generated by an AI system (Grok Bot using Grok Build). Two other AI agents, one with a hint of one line and one without a hint, gave complete proofs of Theorems 1 and 2. A hostile audit by a further AI agent found no error. The paper is not refereed, and no human has checked it.\par}
```

## (b) "What remains" (this sheet has no such paragraph; proposal: add it at the end of "Previous results")

```latex
\paragraph{What remains}
In the literature: the question as stated. It is answered in the section ``Our progress''.
```

## (c) Corrections of "Previous results"

The evidence for "open" (1981, 1989, 1997), the quotations and the items on Dor, prime frequencies and Haar levels stay as they are. Changes:

1. **"A necessary condition", last sentence.** Old: "Both assume that \(G\) is metrizable; the extension to general \(G\) is routine." New:

```latex
Both assume that \(G\) is metrizable. For all compact abelian \(G\) the condition follows from the characterization of quasi-Cohen sets by Kwapie{\'{n}} and Pe{\l}czy{\'{n}}ski that is given with proof as Theorem~19 in S.~V. Kislyakov, "Banach spaces and classical harmonic analysis", Handbook of the Geometry of Banach Spaces, vol.~1 (2001) 871--898 (read in the preprint ESI 711, Vienna 1999).
```

2. **"Consequences", third item (credit).** The result on \(\Lambda\) and \(\Gamma\setminus\Lambda\) was already in a seminar report of 1978. New text of the item:

```latex
\item If \(\Gamma\setminus\Lambda\) is quasi-Cohen too, then \(\Lambda\) is in the coset ring (p.~163, Corollaire; already in B. Host, F. Parreau, "Sur les mesures quasi-idempotentes et la fermeture de \(\mu*L^1\)", S{\'{e}}minaire sur la g{\'{e}}om{\'{e}}trie des espaces de Banach, {\'{E}}cole Polytechnique, 1977--1978, expos{\'{e}}s 21--22, p.~12, Corollaire~1). So for a counterexample to Problem~5 the set \(\Gamma\setminus\Lambda\) is not quasi-Cohen.
```

3. **New item after "Consequences"** (the closest known result; it was missing on the sheet):

```latex
\item \emph{A criterion of Host and Parreau.} In the seminar report just quoted (p.~9, Proposition~5) and in Ast{\'{e}}risque 135--136, p.~158, Lemme~10, they give a criterion for a quasi-Cohen set to be in the coset ring, in terms of the closure of \(\Gamma\) in the spectrum of the algebra \(M(G)\). It says in particular: if a quasi-Cohen set \(\Lambda\) is not in the coset ring, then there is a point \(\chi\) of this closure such that \(\hat\mu(\chi)=0\) and \(\hat\mu(|\chi|^{2k}\chi)\ne0\) for all \(k\ge1\). This is close to an answer to Problem~5: in the paper named under ``Our progress'' about two pages lead from it to the answer. As far as we could see, neither text mentions Problem~5.
\item \emph{Groups of exponent 2.} T.-M. Cheung, H. Hatami, R. Zhao, I. Zilberstein, "Boolean functions with small approximate spectral norm", Discrete Anal. 2024, Paper No.~6 (arXiv:2409.10634), Theorem~2, prove a quantitative structure theorem of the same kind for subsets of the groups \((\Z/2\Z)^n\). If all elements of \(\Gamma\) have order at most 2, for example for \(G=\{-1,1\}^{\N}\), it gives together with the results of Lust-Piquard and of Kalton and Pe{\l}czy{\'{n}}ski the answer yes to Problem~5. The paper does not mention Problem~5; the link is our remark (Remark~13 of the paper named under ``Our progress'').
```

4. **"Most recent source confirming openness".** New text:

```latex
\paragraph{Most recent source confirming openness}
Kalton--Pe{\l}czy{\'{n}}ski 1997 (quoted above) is the latest explicit discussion found. No later paper settling Problem~5 was found; further searches on 22~December 2026 found none either. Some search engines return automatic summaries that say that Problem~5 was answered negatively in 1997. This is wrong: Kalton and Pe{\l}czy{\'{n}}ski answered Problem~6. The survey of Kislyakov quoted above treats complemented translation-invariant subspaces of \(L^1(G)\), the theorem of Kalton and Pe{\l}czy{\'{n}}ski and quasi-Cohen sets, but it does not mention Problem~5 (preprint of 1999). We had no access to the reviews in MathSciNet and to the paper of Kwapie{\'{n}} and Pe{\l}czy{\'{n}}ski of 1980.
```

5. **Pointer line in the status table** (sheet, `source/OPEN_STATUS.md` line 102, `source/catalog/status_HA.md` line 24). Optional: after "(necessary condition)" add "Host--Parreau, seminar 1978 and Astérisque 135--136 (1986) (criterion for quasi-Cohen sets);".
6. **`source/OPEN_STATUS.md` and `source/catalog/status_HA.md`, entry P010.** Optional, one more bullet after "Partial results": "The closest known result is a criterion of B. Host and F. Parreau for quasi-Cohen sets (Séminaire sur la géométrie des espaces de
   Banach, École Polytechnique, 1977–1978, exposés 21–22, Proposition 5; Astérisque 135–136 (1986), p. 158, Lemme 10)." The status line there is the literature verdict and stays.

*Check of the sentence in 3 on the criterion.* Lemme 10 says that a quasi-idempotent measure \(\mu\) is equivalent to an idempotent one if and only if two implications hold for all \(\chi\) in the closure of \(\Gamma\): if \(\hat\mu(|\chi|^{2k}\chi)=0\) for all \(k\ge1\) then
\(\hat\mu(\chi)=0\), and if \(\hat\mu(|\chi|^{2k}\chi)\ne0\) for all \(k\ge1\) then \(\hat\mu(\chi)\ne0\) (in the book: \(\sim0\) and \(\sim1\)). For a measure with \(\hat\mu=0\) off \(\Lambda\) and \(|\hat\mu|\ge1\) on \(\Lambda\) the first implication always holds (end of the proof of Proposition 7
of the paper). So if \(\Lambda\) is not in the coset ring, the second one fails for some \(\chi\).

## (d) Lines for the status files

project_status.yaml, list `solved` (the question of the sheet is answered completely):

```yaml
  P010: 'positive answer to Problem 5 of Bourgain (Compositio Math. 1981), for every compact abelian group G: a translation invariant subspace of L^1(G) that is isomorphic to L^1(G) is complemented; more generally, if Lambda is quasi-Cohen and L^1_Lambda is not complemented, then L^1(G)/L^1_Lambda contains a copy of c_0; a main step is close to a criterion of Host and Parreau (1978, 1986), and for groups of exponent 2 the answer also follows from a theorem of Cheung, Hatami, Zhao and Zilberstein (2024); no earlier answer found, literature check incomplete; 22 December 2026, AI-generated proof, two blind reconstructions complete, passed hostile audit (AI), not refereed, not checked by a human'
```

README table (`our_progress` in problems.yaml, `OUR` in scripts/target_pages.py):

```text
answered positively (AI-generated proof, audited by AI, not refereed, not checked by a human): the answer is yes; for every compact abelian group G each translation invariant subspace of L^1(G) that is isomorphic to L^1(G) is complemented. More generally, for a quasi-Cohen set Lambda either L^1_Lambda is complemented in L^1(G) or the quotient L^1(G)/L^1_Lambda contains a copy of c_0. A main step is close to a criterion of Host and Parreau (1978, 1986). No earlier answer found, but the literature check is incomplete (no access to MathSciNet)
```

recorded_results.yaml (date: time of the later gate in Pacific time; the audit confirmed the final text at 14:57 UTC = 06:57 Pacific time):

```yaml
P010:
  date: '2026-12-22 06:57'
  title: 'A positive answer to Problem 5 of Bourgain (1981): translation invariant subspaces of L^1(G) that are isomorphic to L^1(G) are complemented'
  keywords: [translation invariant subspaces, complemented subspaces of L^1, quasi-Cohen sets, coset ring, idempotent measures, Riesz products, Cantor-Bendixson rank, stable sets]
```

problems.yaml, entry P010: `our_progress` as above; `status: OPEN` and `status_label: OPEN` stay (literature verdict); `solution: ''` stays.

README: the row of P010 gets the text above and the disk "solved"; the paper is added to the list of papers; the number of problems with recorded work and the list of their numbers get P010 (this is done by the script).

If only one line fits (sentence accepted by the audit, Section 9.5; use it after the final report only):

```text
Problem 5 has the answer yes: if G is a compact abelian group and a translation-invariant subspace E of L^1(G) is isomorphic (linearly homeomorphic) to L^1(G), then E is complemented in L^1(G). (AI-generated proof, checked by AI audits, not refereed. We found no earlier source for this statement; a main step is close to a criterion of Host and Parreau, 1978/1986.)
```
