# P128: texts for the sheet, the yaml files and the README

22 December 2026, final version (15:11 UTC; replaces the one of 14:57 UTC, sha256 6fe9c0bd..., which the auditor read completely: ../p128-s3/AUDIT.md, Section 12, item 9). Changed after that: the credit of (5) in part (a), a bracket on
Vymenets in the line for project_status.yaml, and the explanations outside the code blocks. Written by an AI agent together with the paper `papers/p128-null-sets-uniqueness-harmonic-functions.pdf`. Nothing in this file has been applied to the
sheet. The literature verdict stays **OPEN** (half disk). All LaTeX blocks below were compiled together in a copy of the sheet (pdflatex, 4 pages, no warnings, no overfull boxes).

**Sources of the wording.** AUDIT.md, Section 8 (statements), Section 4.8 and 10.5 (correction, long form) and the changes S1 to S9 of Section 10.5. Different from these strings are only: in S2 "Section~10" instead of "Section~9", because the
correction is now Section 10 of the paper; in S9 the number of pages, 22; in S5 the sentence on Lemma 18, which now also covers statement (5). Additions are named at each part.

**Gate status.**

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| (1), (2), (3), (4) without the next line | passed (AUDIT.md) | passed (BLIND.md) |
| (4), the implication from a finite sum of eps_j^2 to E not in S_3 | passed (../p128-s3/AUDIT.md, Corollary B); the auditor had found it independently, with two other proofs (AUDIT.md, 10.3) | none |
| (5), both parts (Theorem A of ../p128-s3/PART1.md; corrected file ../p128-s3/CONSTRUCTOR.md) | passed (../p128-s3/AUDIT.md, valid with minor fixes: the credit; the fix is included) | none |

The auditor also read the paper completely and found no error: AUDIT.md, Section 10 (version of 13:25 UTC), and ../p128-s3/AUDIT.md, Section 12 (all changes up to 14:57 UTC). After that only his two last fixes, some credits and references were entered.

## (a) Section "Our progress"

Replaces the two lines `\section{Our progress}` and `No progress yet.`

Additions to the sentences of the audit: the definitions in the paragraph before the theorem, the paragraph "State of the checks", statement (5), the words "not empty" in (2), the definition of "zero porosity", the paragraph "Idea of the proof", and the
paragraph "Credit and what was known". In this paragraph the sentences on (5) follow ../p128-s3/AUDIT.md, Sections 7, 8 (F1) and 12 (P2); they were compared with the page images of ABGHV, pp. 558-559, and of Vymenets, pp. 116 and 119-122. The first line is longer than usual, because (5) and
one implication in (4) had no blind reconstruction.

```latex
\section{Our progress}
\textbf{Label: partial results (passed hostile audit; (1)--(4) also passed blind reconstruction, except for one implication in (4)); the question stays open.}

{\sloppy The results are of 22~December 2026. They concern closed sets of length zero and do not characterize \(U\) or \(S_3\). Points of the unit circle \(\T\) are given by their angles. Let \(\mathcal H^1\) be the space of real functions that are harmonic in the open unit disc and \(C^1\) up to \(\T\). A closed set \(E\subset\T\) is in \(U\) if \(u\in\mathcal H^1\) and \(u=D_nu=0\) on \(E\) imply \(u=0\). It is in \(S_3\) if \(u\mapsto D_nu|_E\) maps \(\{u\in\mathcal H^1:u|_E=0\}\) onto \(C(E)\). Let \(E'\) be the set of limit points of \(E\) and \(E''=(E')'\). A limit point of \(E\) is one-sided if it is an end point of a complementary arc of \(E\), and two-sided otherwise.\par}

{\sloppy \emph{State of the checks.} (1)--(4) passed a hostile audit and a blind reconstruction (another AI agent, which saw only the statements, proved them on its own), except for one implication in (4): if \(\sum_j\varepsilon_j^2<\infty\), then \(E\notin S_3\). This implication and (5) were found later. Both passed the hostile audit, but had no blind reconstruction; the auditor had found the implication independently, with other proofs.\par}

\emph{Theorem.}
\begin{itemize}
\item[(1)] For a closed set \(E\subset\T\) of length zero let
\[
M_E(x)=\int_\T\frac{\operatorname{dist}(\theta,E)}{\sin^2((x-\theta)/2)}\,d\theta\quad(x\in E),\qquad E_*=\{x\in E:M_E(x)<\infty\}.
\]
If \(E_*\) is finite, then \(E\in S_3\), hence \(E\notin U\). So a null set in \(U\) has infinitely many points \(x\) with \(M_E(x)<\infty\). (By Carleson's theorem it is also not a Beurling--Carleson set; neither condition implies the other.)
\item[(2)] Let \(E\) have length zero and let its second derived set \(E''\) be finite, not empty, and consist of one-sided limit points. If \(\sum_{b\in E_*}\operatorname{dist}(b,E'')^{1/2}<\infty\), then \(E\notin U\). If \(E''\) is one point \(a\) and \(E_*\) converges to it geometrically (\(E_*\) is finite, or its points can be numbered so that \(\limsup_k|b_{k+1}-a|/|b_k-a|<1\)), then \(E\in S_3\). Both conditions are best possible in the following sense: if \(b_k\in(0,2\pi)\) decreases strictly to \(0\) and \(\sum_kb_k^{1/2}=\infty\), then some countable closed set \(E\) on one side of \(0\) with \(E'=\{0\}\cup\{b_k\}\) is in \(U\); if \(\sup_kb_{k+1}/b_k=1\), some such set is not in \(S_3\). The theorem does not decide each individual set.
\item[(3)] For a non-empty closed set \(E\subset\T\) the following are equivalent: \(E\) has only finitely many two-sided limit points; every image of \(E\) under a homeomorphism of \(\T\) is in \(S_3\); no such image is in \(U\).
\item[(4)] Let \(E\) be a symmetric Cantor set of length zero whose \(j\)-th step removes the middle part of relative length \(\varepsilon_j\), let \(P_k=\prod_{j\le k}(1-\varepsilon_j)\) and \(\eta_k=\sum_{j>k}\varepsilon_j^2\). Then \(E\in S_3\) if and only if \(\sum_j\varepsilon_j^2=\infty\). If \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k\log(1/\eta_k)=\infty\), then \(E\in U\). If \(\sum_j\varepsilon_j^2<\infty\) and this upper limit is finite, the theorem does not decide whether \(E\in U\); if \(\sum_kP_k<\infty\), then \(E\) is a Beurling--Carleson set and hence not in \(U\).
\item[(5)] Let \(E\) have length zero, and for \(x,y\in E_*\) let \(D_E(x,y)=\int_\T\operatorname{dist}(\theta,E)\,\big|\sin^{-2}((x-\theta)/2)-\sin^{-2}((y-\theta)/2)\big|\,d\theta\). If \(E\in S_3\), then there is \(c>0\) such that \(D_E(x,y)\ge c\) for all \(x,y\in E_*\) with \(x\ne y\). If \(E_*\) is uncountable, then \(E\notin S_3\). If \(E_*\) is countably infinite, both cases occur. So for \(S_3\) only the sets of length zero with a countably infinite \(E_*\) stay open.
\end{itemize}

{\sloppy \emph{A converse that fails.} Vymenets proved that a countable closed set is in \(S_3\) if it has only finitely many points of zero porosity (Zap. Nauchn. Sem. POMI 222 (1995), Theorem~2, p.~115), and he writes there that he does not know whether the converse is true. It is false: there is a countable closed set in \(S_3\) with infinitely many points of zero porosity. (A point \(x\in E\) has zero porosity if the longest arc in \(\{|\theta-x|<r\}\setminus E\) has length \(o(r)\) as \(r\to0\).) For a correction to the same paper, which follows from (2), see ``Evidence''.\par}

\emph{Idea of the proof.} If \(u\in\mathcal H^1\) vanishes on \(E\), then \(\Phi=z(u_x-iu_y)\) is in the disc algebra, \(\operatorname{Re}\Phi=D_nu\) on \(\T\), and \(M_E(x)\) measures how strongly \(\operatorname{Im}\Phi\) controls \(\operatorname{Re}\Phi(x)\) for \(x\in E\); near the points with \(M_E=\infty\) a selection of small arcs gives bounded test functions, and they show that only the points of \(E_*\) matter for \(S_3\); (5) holds because \(\operatorname{Re}\Phi(x)-\operatorname{Re}\Phi(y)\) is at most \(D_E(x,y)\max_\T|\operatorname{Im}\Phi|/4\pi\) for \(x,y\in E_*\). For one-sided sets one uses Blaschke products in the complement of an arc, and the sets in \(U\) come from a completeness theorem of Akhieser's type for the functions \(\cot((b_k-\theta)/2)\) and, for Cantor sets, from Jensen's inequality.

{\sloppy \emph{Credit and what was known.} Aleksandrov, Bourgain, Giesecke, Havin and Vymenets proved that porous sets and sets with finitely many two-sided limit points are in \(S_3\) (Theorem~1 and 4.7 of their paper), and Bourgain proved that there are countable sets in \(U\) (Theorem~3 there). These sufficient conditions for \(S_3\), and the theorem of Vymenets quoted above, are contained in (1). The scheme of the proof of (1) is that of 4.5--4.7 in the paper of the five authors, and the construction of the sets in \(U\) in (2) follows Bourgain. The condition on \(D_E\) in (5) is the case of two point masses, in explicit form, of the known criterion for \(E\in S_3\) in terms of measures (4.5 and 4.5.2 in the paper of the five authors; Vymenets, Lemma~17, p.~116). The idea to compare two points of \(E\) is taken from the proof of Lemma~18, p.~119, of Vymenets; there the two points are very close to each other. From this lemma one can also deduce the statement on uncountable \(E_*\) in (5) and, in (4), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\). As far as we know, (1)--(4) and the statement on uncountable \(E_*\) are new; the thesis of Vymenets (Bordeaux, 1994), which is on the same subject, was not seen.\par}

\emph{What stays open.} The question itself: no characterization of \(U\) or of \(S_3\) is known. See ``What remains''.

{\sloppy The proofs are written up in the paper ``Null sets of uniqueness and free interpolation for harmonic functions in the disc'' (22 pages, 2026, \texttt{papers/\allowbreak p128-null-sets-\allowbreak uniqueness-\allowbreak harmonic-functions.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build) and has not been checked by a human.\par}
```

## (b) Corrections of the section "Previous results"

**1. Location.** On the printed page 533 the quotation is in Section 0.6 "Main Results". Replace the line `\paragraph{Location.} \S{}0.4--0.5, p. 533` by

```latex
\paragraph{Location.} \S{}0.6 (``Main Results''), p. 533
```

**2. Line on the verdict.** Replace the line that begins with "Literature verdict recorded on" by

```latex
Literature verdict recorded on 5~December 2026: \textbf{OPEN}; evidence corrected on 22~December 2026; the item ``What remains'' was revised on the same day after the results under ``Our progress''.
```

**3. Countable uniqueness sets.** In "Evidence", after the sentence that ends with "while every countable porous closed subset of T is a non-uniqueness set.", insert as a new paragraph the long form of the correction. This is the final text of
AUDIT.md, 10.5 (with S1 and S2), word for word, except for the number of the section. The short form is not used any more.

```latex
{\sloppy \emph{Correction to the literature (22~December 2026).} As printed, the Proposition on p.~101 and the explicit null set on p.~102 of Yu.~Vymenets, Zap. Nauchn. Sem. POMI 222 (1995), 78--123, are not correct: all points of these sets lie on one side of the limit point \(1\), and none of these sets is in \(U\). (The first display on p.~104 leaves out the complementary arc on the other side of \(1\).) Both statements become true if the complex conjugate points are added to the set. The example on p.~120 has the same defect (that set is in \(S_3\)); the statement that it illustrates (there are closed null sets outside both \(U\) and \(S_3\)) is true. The existence theorems of the paper (Theorems \(1\) and \(1'\) and the corollary on logarithmic potentials, which contains the statement quoted above), which are deduced there from this Proposition, remain true, with points on both sides of the limit point. Bourgain's theorem (Theorem~3 of the 1995 paper in Geom. Funct. Anal.) is not affected. A proof that these sets are not in \(U\), and the ideas of the proofs of what remains true, are in Section~10 of the paper named under ``Our progress''. The Russian original was read, not the English translation. This correction was found by an AI system and checked by a second one, not by a human and not by the author of the paper.\par}
```

**4. The classes C^s.** In "Evidence", after "(Vymenets, pp. 119--120, Corollary).", insert as a new paragraph (checked on the page image of p. 126)

```latex
{\sloppy The question is special for \(C^1\): if in the definition of \(U\) the class \(C^1\) is replaced by \(C^s\) of the closed disc with \(1<s\le\infty\), then the uniqueness sets are exactly the closed sets that are not Beurling--Carleson sets (Yu.~Ya.~Vymenets, Algebra i Analiz 7:4 (1995), 123--156, p.~126).\par}
```

The last sentence of "Evidence" ("No later work (the translation has 0 recorded citations).") stays.

**5. Most recent source confirming openness.** Replace the text of this item by the following. New is the second source. The original words on p. 124 are: "описание множеств единственности для гармонических функций класса C¹(Clos D) неизвестно".

```latex
{\sloppy Vymenets 1995 (Zap. Nauchn. Sem. POMI 222, abstract): "the structure of sets mentioned in the title is not trivial"; on p. 80 he says that a geometric description of the uniqueness sets remains unknown. In his second paper of the same year, "On the uniqueness and free interpolation of harmonic functions in the unit disk", Algebra i Analiz 7:4 (1995), 123--156 (St.~Petersburg Math. J. 7:4 (1996), 595--618), p.~124, he writes: "a description of the uniqueness sets for harmonic functions of the class \(C^1(\operatorname{Clos}\mathbb D)\) is unknown" (our translation). Nothing later.\par}
```

## (c) "What remains"

Replace the text of this item by the following. It contains S6; the sentences on S_3 are an addition, they follow from (1) and (5).

```latex
{\sloppy a characterization of \(U\) and of \(S_3\) (for example by necessary and sufficient metric conditions); the question is open-ended. Partial results of 22~December 2026 are stated under ``Our progress''; the notation is explained there. For \(S_3\) only the sets of length zero for which \(E_*\) is countably infinite are left; it is not known whether the necessary condition in (5) is also sufficient. For \(U\) there is no such reduction. Open is, for example, whether \(E\in U\) for an individual one-sided set with \(E_*=\{b_k\}\) and \(\sum_kb_k^{1/2}=\infty\) (the size of the gaps matters); for sets whose second derived set is infinite or has two-sided limit points; and for a symmetric Cantor set of length zero with \(\sum_j\varepsilon_j^2<\infty\), \(\sum_kP_k=\infty\) and \(\limsup_kP_k\log(1/\eta_k)<\infty\).\par}
```

## (d) Lines for the yaml files and the README

README.md is written by `scripts/render_readme.py` from the three yaml files, so the texts go there. In `problems.yaml` the fields `status` and `status_label` of P128 stay `OPEN`. The script finds the paper by its file name.

**project_status.yaml**, list `partial` (with S7; the words on uncountably many points and on the checks are additions):

```yaml
  P128: 'partial results on closed sets of length zero in the classes U and S_3: if only finitely many points x of E have a finite Marcinkiewicz integral M_E(x), then E is in S_3, hence not in U; if the second derived set of E is finite and consists of one-sided limit points, a Blaschke condition for E not in U, and, if it is one point, a geometric condition for E in S_3, both best possible for the family of all sets with given limit points; E has only finitely many two-sided limit points if and only if all images of E under homeomorphisms of the circle are in S_3; a symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite, and there is a condition for such a set to be in U; if M_E(x) is finite for uncountably many points x of E, then E is not in S_3, so for S_3 only the sets with a countably infinite set of such points stay open; no characterization of U or of S_3 is known, the question stays open; 22 December 2026, passed hostile audit and blind reconstruction, except for two statements on S_3 that were found later and passed hostile audit only (both can also be deduced from a lemma of Vymenets): the case of a finite sum for the Cantor sets, and the case of uncountably many points with finite M_E'
```

**Paragraph for the README table** (field `our_progress` of P128 in `problems.yaml`; plain ASCII, without the characters `*`, `|`, `[`, `]`; with S8; item (5) and the words on the checks are additions):

```yaml
  our_progress: 'verified (passed hostile audit; (1) to (4) also passed blind reconstruction, except for the case of a finite sum in (4)), partial results; the question stays open, no characterization of U or of S_3 is known. (1) Let E be a closed set of length zero on the circle and M_E(x) the integral of dist(t,E) / sin^2((x-t)/2) over the circle. If M_E(x) is finite for only finitely many points x of E, then E is in S_3, hence not in U; so a null set in U has infinitely many such points. (2) Let the second derived set of E be one point a that E approaches from one side only, and let b_1, b_2, ... be the points of E with finite M_E. If the sum of dist(b_k,a)^(1/2) converges, then E is not in U; if b_k tends to a geometrically, then E is in S_3. Both conditions are best possible for the family of all sets with given limit points, but they do not decide each individual set. (3) E has only finitely many two-sided limit points if and only if every image of E under a homeomorphism of the circle is in S_3, and if and only if no such image is in U. (4) A symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite (if the sum is finite, this also follows from a lemma of Vymenets); there is also a condition for such a set to be in U, but it does not decide all cases. (5) If M_E(x) is finite for uncountably many points x of E, then E is not in S_3 (this can also be deduced from a lemma of Vymenets); so for S_3 only the sets of length zero with a countably infinite set of such points stay open. Also a correction to a proposition and two examples in a paper of Vymenets (1995); the existence theorems of that paper and the theorem of Bourgain remain true'
```

**Title line and keywords for the list of results** (`recorded_results.yaml`). The date is Pacific time: the audit of (1) to (4) ended at 12:04 UTC and the blind reconstruction at 11:41 UTC on 22 December 2026, the later one is 04:04 PT. The audit of (5) and of the
later implication in (4) was finished at about 14:50 UTC, that is 06:50 PT; the date of the main results is kept.

```yaml
P128:
  date: '2026-12-22 04:04'
  title: 'Closed sets of length zero in the classes U and S_3: uniqueness and free interpolation for harmonic functions in the disc (partial results on a question of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets)'
  keywords: [uniqueness sets, free interpolation, Cauchy problem for the Laplace equation, disc algebra, Marcinkiewicz integral, porosity, Cantor sets, Blaschke condition]
```
