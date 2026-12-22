# P128: texts for the sheet, the yaml files and the README, version 3

22 December 2026, 18:04 UTC. **DRAFT: nothing of this has been applied, and nothing may be applied before the open gates (table below) are closed.** Written by an AI agent together with the new version of the paper.
The texts replace the texts of `../p128-uniqueness-sets/SHEET-TEXT.md` (15:11 UTC), which are on the sheet now. The disk of P128 stays half: *the class S_3 is characterized, the class U is open.* `status` and `status_label` in `problems.yaml` stay `OPEN`.

There are two variants. **Part 1 is the complete text without the new theorem on Cantor sets in U. Part 2 has the blocks that are different if this theorem is in the paper.** Both variants were compiled in a copy of the sheet: 5 pages, no warnings, no overfull boxes; the
yaml lines were parsed; the README texts are plain ASCII without `*`, `|`, `[`, `]`.

**Gates**

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| (1), sufficiency (Theorem 5(a) of the paper) | passed, `AUDIT-PART2.md` (17:23 UTC) | **open**: two are running |
| (1), necessity | passed, `AUDIT.md`; a case of a known criterion | none of its own; part of the two that are running |
| (1), geometric form and invariance (Corollary 6) | found by the auditor (`audit-part2/GEOMETRIC-FORM.md`); checked by the author (`PART2-RESPONSE.md`) and by the writer of the paper (`CHECK-GEOMETRIC-FORM.md`) | none |
| (2): E_* finite; (3); (4); (5) as on the present sheet | passed | passed, except: E_* uncountable, and "finite sum of eps_j^2 implies not in S_3" (audit only) |
| (2), last clause ("these two conditions together are not sufficient", second half of Example 21) | **open**: new, by the writer of the paper; a short consequence of Section 6 of the paper | none |
| only in Part 2: (5), condition for E in U (Theorem 7 and Corollary 8 of the paper) | **open**: first verdict "valid with minor fixes" (`../p128-u-cantor/AUDIT.md`), not finished | **open**: running |

The states are written into the label, into "State of the checks" and into the two yaml texts. They must be changed when a gate closes, and only to what has really happened.

**Wording.** The label is the one that the auditor accepts (`AUDIT-PART2.md`, Section 7). The sentence in words in (1) is his public sentence. That the gap of the quotation concerns U and stays open is said in "Our progress", in "What remains" and in both yaml texts, as he requires.

**Paper.** Draft without U: 34 pages, sha256 of the .tex 6313c91f92b7e4fe68473bde0e486e404d5509796f0bf60d3430386b3ac63405; with U: 45 pages, 5375c36809055708489a52210aca1b8a5204a8983d34686ce7a1c70c061243a7. Not in `papers/`.

# Part 1. Without the new theorem on U

## (a) Section "Our progress"

Replaces the whole section, from `\section{Our progress}` to the line before `\bigskip\noindent\footnotesize Prepared with Grok Bot and Cursor agents.`

```latex
\section{Our progress}
\textbf{Label: partial result: the class \(S_3\) is characterized, the class \(U\) is open (AI-generated proofs, passed hostile audit; the blind reconstruction of the characterization is running; not checked by a human).}

{\sloppy The results are of 22~December 2026. Points of the unit circle \(\T\) are given by their angles, and \(|x-y|\) is the distance on \(\T\). Let \(\mathcal H^1\) be the space of real functions that are harmonic in the open unit disc and \(C^1\) up to \(\T\). A closed set \(E\subset\T\) is in \(U\) if \(u\in\mathcal H^1\) and \(u=D_nu=0\) on \(E\) imply \(u=0\). It is in \(S_3\) if \(u\mapsto D_nu|_E\) maps \(\{u\in\mathcal H^1:u|_E=0\}\) onto \(C(E)\). The gap that is named in the quotation, between \(m(E)=0\) and ``\(E'\) is finite'', concerns \(U\), and it stays open. Let \(E'\) be the set of limit points of \(E\) and \(E''=(E')'\). The gaps of \(E\) are its complementary arcs. A limit point of \(E\) is one-sided if it is an end point of a gap, and two-sided otherwise.\par}

\emph{Theorem.}
\begin{itemize}
\item[(1)] \emph{Characterization of \(S_3\).} For \(x\in E\) let \(f_x(\theta)=\operatorname{dist}(\theta,E)\sin^{-2}((x-\theta)/2)\). A non-empty closed set \(E\subset\T\) is in \(S_3\) if and only if it has length zero and there is \(c>0\) such that \(\int_\T|f_x-f_y|\,d\theta\ge c\) for all \(x,y\in E\) with \(x\ne y\) (the integral may be infinite). Equivalently, \(E\) has length zero, and there are \(A<\infty\) and \(c>0\) such that for all \(x,y\in E\) with \(x\ne y\)
\[
\int_{|\theta-x|<A|x-y|}\frac{\operatorname{dist}(\theta,E)}{|\theta-x|^2}\,d\theta+\int_{|\theta-y|<A|x-y|}\frac{\operatorname{dist}(\theta,E)}{|\theta-y|^2}\,d\theta\ge c .
\]
In words: of any two points of \(E\) at least one sees a fixed amount of gaps within a distance comparable to the distance between the two points. So \(S_3\) is invariant under bi-Lipschitz homeomorphisms of \(\T\).
\item[(2)] Let \(E\) have length zero, and let \(E_*\) be the set of all \(x\in E\) with \(\int_\T f_x\,d\theta<\infty\). If \(E_*\) is finite, then \(E\in S_3\), hence \(E\notin U\). If \(E_*\) is uncountable, then \(E\notin S_3\). If \(E_*\) is countably infinite, both cases occur. A set of length zero in \(U\) is not in \(S_3\), and by a theorem of Carleson it is not a Beurling--Carleson set; but these two conditions together are not sufficient for \(E\in U\).
\item[(3)] Let \(E\) have length zero and let its second derived set \(E''\) be finite, not empty, and consist of one-sided limit points. If \(\sum_{b\in E_*}\operatorname{dist}(b,E'')^{1/2}<\infty\), then \(E\notin U\). If \(E''\) is one point \(a\) and \(E_*\) converges to it geometrically (\(E_*\) is finite, or its points can be numbered so that \(\limsup_k|b_{k+1}-a|/|b_k-a|<1\)), then \(E\in S_3\). Both conditions are best possible in the following sense: if \(b_k\in(0,2\pi)\) decreases strictly to \(0\) and \(\sum_kb_k^{1/2}=\infty\), then some countable closed set \(E\) on one side of \(0\) with \(E'=\{0\}\cup\{b_k\}\) is in \(U\); if \(\sup_kb_{k+1}/b_k=1\), some such set is not in \(S_3\). The theorem does not decide each individual set.
\item[(4)] For a non-empty closed set \(E\subset\T\) the following are equivalent: \(E\) has only finitely many two-sided limit points; every image of \(E\) under a homeomorphism of \(\T\) is in \(S_3\); no such image is in \(U\).
\item[(5)] Let \(E\) be a symmetric Cantor set of length zero whose \(j\)-th step removes the middle part of relative length \(\varepsilon_j\), and let \(P_k=\prod_{j\le k}(1-\varepsilon_j)\). Then \(E\in S_3\) if and only if \(\sum_j\varepsilon_j^2=\infty\). If \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k\log(1/\eta_k)=\infty\) with \(\eta_k=\sum_{j>k}\varepsilon_j^2\), then \(E\in U\). If \(\sum_j\varepsilon_j^2<\infty\) and this upper limit is finite, the theorem does not decide whether \(E\in U\); if \(\sum_kP_k<\infty\), then \(E\) is a Beurling--Carleson set and hence not in \(U\).
\end{itemize}

{\sloppy \emph{State of the checks.} The sufficiency in (1) was found last. Its proof passed a hostile audit: a second AI agent checked it line by line and found no error and no gap. The equivalent geometric form and the invariance were found by the auditor and checked by two other agents. The blind reconstruction of (1) by two other agents, which see only the statement, is running. (2)--(5) passed the hostile audit and, in the form of that time, a blind reconstruction (another AI agent, which saw only the statements, proved them on its own), with these exceptions, which were found later: the statement on uncountable \(E_*\) in (2) and, in (5), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\), passed the hostile audit only (the auditor had found the implication in (5) independently, with other proofs); the last clause of (2) was added by the agent that wrote the paper and has not been audited yet.\par}

{\sloppy \emph{A converse that fails.} Vymenets proved that a countable closed set is in \(S_3\) if it has only finitely many points of zero porosity (Zap. Nauchn. Sem. POMI 222 (1995), Theorem~2, p.~115), and he writes there that he does not know whether the converse is true. It is false: there is a countable closed set in \(S_3\) with infinitely many points of zero porosity. (A point \(x\in E\) has zero porosity if the longest arc in \(\{|\theta-x|<r\}\setminus E\) has length \(o(r)\) as \(r\to0\).) For a correction to the same paper, which follows from (3), see ``Evidence''.\par}

\emph{Idea of the proof.} If \(u\in\mathcal H^1\) vanishes on \(E\), then \(\Phi=z(u_x-iu_y)\) is in the disc algebra, \(\operatorname{Re}\Phi=D_nu\) on \(\T\), and \(\operatorname{Re}\Phi(x)-\operatorname{Re}\Phi(y)\) is at most \(\int_\T|f_x-f_y|\,d\theta\cdot\max_\T|\operatorname{Im}\Phi|/4\pi\) for \(x,y\in E\); this gives the necessity in (1). For the sufficiency one has to show that a measure on \(E\) which is almost invisible in the gaps of \(E\) is small: on most Whitney arcs of the gaps the contributions of its different parts cannot cancel, by a stopping-time argument over dyadic arcs for the far parts, and by compactness and unique continuation for the near parts. For one-sided sets one uses Blaschke products in the complement of an arc, and the sets in \(U\) come from a completeness theorem of Akhieser's type for the functions \(\cot((b_k-\theta)/2)\) and, for Cantor sets, from Jensen's inequality.

{\sloppy \emph{Credit and what was known.} The necessity in (1) is the case of two point masses, in explicit form, of the known criterion for \(E\in S_3\) in terms of measures (4.5 and 4.5.2 in the paper of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets; for the necessity also Vymenets, Lemma~17, p.~116). The sufficiency says that in this criterion two point masses are enough. The idea to compare two points of \(E\) is taken from the proof of Lemma~18, p.~119, of Vymenets; from this lemma one can also deduce the statement on uncountable \(E_*\) in (2) and, in (5), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\). The five authors proved that porous sets and sets with finitely many two-sided limit points are in \(S_3\) (Theorem~1 and 4.7 of their paper), and Bourgain proved that there are countable sets in \(U\) (Theorem~3 there). These sufficient conditions for \(S_3\), and the theorem of Vymenets quoted above, are contained in (2). If \(u\) is prescribed on \(E\), too, then the porous sets are the answer (Theorem~1 there). The scheme of the proof for finite \(E_*\) in (2) is that of 4.5--4.7 there, and the construction of the sets in \(U\) in (3) follows Bourgain. As far as we know, the sufficiency in (1), its geometric form and the invariance, and (2)--(5) are new; the thesis of Vymenets (Bordeaux, 1994), which is on the same subject, was not seen.\par}

\emph{What stays open.} No characterization of \(U\) is known. See ``What remains''.

{\sloppy The proofs are written up in the paper ``Null sets of uniqueness and free interpolation for harmonic functions in the disc'' (34 pages, 2026, \texttt{papers/\allowbreak p128-null-sets-\allowbreak uniqueness-\allowbreak harmonic-functions.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build) and has not been checked by a human.\par}
```

## (b) Section "Previous results"

Only one change: in the paragraph "Correction to the literature" the number of the section. Old, then new:

```latex
are in Section~10 of the paper named under ``Our progress''
are in Section~12 of the paper named under ``Our progress''
```

The line on the verdict, the other corrections of the evidence and "Most recent source confirming openness" stay as they are: the two quotations of Vymenets there are about U.

## (c) "What remains"

Replaces the text of this item.

```latex
{\sloppy A characterization of \(U\), for example by necessary and sufficient metric conditions. (For \(S_3\) such a characterization is stated under ``Our progress'', 22~December 2026; the notation is explained there.) In particular, the gap that is named in the quotation, between \(m(E)=0\) and ``\(E'\) is finite'', concerns \(U\) and stays open. A set of length zero in \(U\) is not in \(S_3\) and not a Beurling--Carleson set, but these two conditions together are not sufficient. Open is, for example, whether \(E\in U\) for an individual one-sided set with \(E_*=\{b_k\}\) and \(\sum_kb_k^{1/2}=\infty\) (the size of the gaps matters); for sets whose second derived set is infinite or has two-sided limit points; and for a symmetric Cantor set of length zero with \(\sum_j\varepsilon_j^2<\infty\), \(\sum_kP_k=\infty\) and \(\limsup_kP_k\log(1/\eta_k)<\infty\).\par}
```

## (d) yaml files and README

**project_status.yaml**, list `partial`, replaces the line of P128:

```yaml
  P128: 'the class S_3 is characterized, the class U is open. A closed set E on the circle is in S_3 if and only if it has length zero and the functions f_x(t) = dist(t,E) / sin^2((x-t)/2), x in E, have mutual L^1 distances that are bounded below by a positive constant; equivalently, it has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points; so S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity is a special case of a known criterion. For U there are only partial results on sets of length zero: E is not in U if f_x is integrable for only finitely many x in E; if the second derived set of E is finite and consists of one-sided limit points, there is a Blaschke condition for E not in U, best possible for the family of all sets with given limit points; no image of E under a homeomorphism of the circle is in U if and only if E has only finitely many two-sided limit points; a symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite, and there is a condition for such a set to be in U. No characterization of U is known, and the gap that is named in the quotation concerns U and stays open; 22 December 2026, AI-generated, passed hostile audit, the blind reconstruction of the characterization is running, not checked by a human'
```

**problems.yaml**, field `our_progress` of P128 (README table):

```yaml
  our_progress: 'the class S_3 is characterized, the class U is open (AI-generated, passed hostile audit, the blind reconstruction of the characterization is running, not checked by a human). Let E be a closed set on the circle and, for x in E, let f_x(t) = dist(t,E) / sin^2((x-t)/2). (1) E is in S_3 if and only if it has length zero and the integrals of abs(f_x - f_y) over the circle, x and y different points of E, are bounded below by a positive constant (they may be infinite). Equivalently, E has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points. So S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity in (1) is a special case of a known criterion. (2) Let E have length zero. If f_x is integrable for only finitely many x in E, then E is in S_3, hence not in U; if it is integrable for uncountably many x, then E is not in S_3. (3) Let the second derived set of E be one point a that E approaches from one side only, and let b_1, b_2, ... be the points x of E with integrable f_x. If the sum of dist(b_k,a)^(1/2) converges, then E is not in U; if b_k tends to a geometrically, then E is in S_3. Both conditions are best possible for the family of all sets with given limit points, but they do not decide each individual set. (4) E has only finitely many two-sided limit points if and only if every image of E under a homeomorphism of the circle is in S_3, and if and only if no such image is in U. (5) A symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite. There is also a condition for such a set to be in U, but it does not decide all cases. No characterization of U is known; the gap that is named in the quotation concerns U and stays open. Also a correction to a proposition and two examples in a paper of Vymenets (1995); the existence theorems of that paper and the theorem of Bourgain remain true'
```

**recorded_results.yaml**: title line and keywords. The date is Pacific time: 09:23 PT is the end of the hostile audit of the characterization (17:23 UTC). If the date is to be the time of the last gate, take the end of the later reconstruction.

```yaml
P128:
  date: '2026-12-22 09:23'
  title: 'A characterization of the class S_3 (free interpolation for harmonic functions in the disc) and partial results on the uniqueness sets U (question of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets)'
  keywords: [free interpolation, uniqueness sets, Cauchy problem for the Laplace equation, disc algebra, Marcinkiewicz integral, porosity, bi-Lipschitz maps, Cantor sets]
```

# Part 2. Blocks that are different with the new theorem on U


## (a) Section "Our progress"

The complete section again. Different are the label, item (5), "State of the checks", the last sentence of the idea and the number of pages.

```latex
\section{Our progress}
\textbf{Label: partial result: the class \(S_3\) is characterized, the class \(U\) is open (AI-generated proofs, passed hostile audit, except for the new condition for \(E\in U\) in (5), whose audit is not finished; the blind reconstructions of this condition and of the characterization are running; not checked by a human).}

{\sloppy The results are of 22~December 2026. Points of the unit circle \(\T\) are given by their angles, and \(|x-y|\) is the distance on \(\T\). Let \(\mathcal H^1\) be the space of real functions that are harmonic in the open unit disc and \(C^1\) up to \(\T\). A closed set \(E\subset\T\) is in \(U\) if \(u\in\mathcal H^1\) and \(u=D_nu=0\) on \(E\) imply \(u=0\). It is in \(S_3\) if \(u\mapsto D_nu|_E\) maps \(\{u\in\mathcal H^1:u|_E=0\}\) onto \(C(E)\). The gap that is named in the quotation, between \(m(E)=0\) and ``\(E'\) is finite'', concerns \(U\), and it stays open. Let \(E'\) be the set of limit points of \(E\) and \(E''=(E')'\). The gaps of \(E\) are its complementary arcs. A limit point of \(E\) is one-sided if it is an end point of a gap, and two-sided otherwise.\par}

\emph{Theorem.}
\begin{itemize}
\item[(1)] \emph{Characterization of \(S_3\).} For \(x\in E\) let \(f_x(\theta)=\operatorname{dist}(\theta,E)\sin^{-2}((x-\theta)/2)\). A non-empty closed set \(E\subset\T\) is in \(S_3\) if and only if it has length zero and there is \(c>0\) such that \(\int_\T|f_x-f_y|\,d\theta\ge c\) for all \(x,y\in E\) with \(x\ne y\) (the integral may be infinite). Equivalently, \(E\) has length zero, and there are \(A<\infty\) and \(c>0\) such that for all \(x,y\in E\) with \(x\ne y\)
\[
\int_{|\theta-x|<A|x-y|}\frac{\operatorname{dist}(\theta,E)}{|\theta-x|^2}\,d\theta+\int_{|\theta-y|<A|x-y|}\frac{\operatorname{dist}(\theta,E)}{|\theta-y|^2}\,d\theta\ge c .
\]
In words: of any two points of \(E\) at least one sees a fixed amount of gaps within a distance comparable to the distance between the two points. So \(S_3\) is invariant under bi-Lipschitz homeomorphisms of \(\T\).
\item[(2)] Let \(E\) have length zero, and let \(E_*\) be the set of all \(x\in E\) with \(\int_\T f_x\,d\theta<\infty\). If \(E_*\) is finite, then \(E\in S_3\), hence \(E\notin U\). If \(E_*\) is uncountable, then \(E\notin S_3\). If \(E_*\) is countably infinite, both cases occur. A set of length zero in \(U\) is not in \(S_3\), and by a theorem of Carleson it is not a Beurling--Carleson set; but these two conditions together are not sufficient for \(E\in U\).
\item[(3)] Let \(E\) have length zero and let its second derived set \(E''\) be finite, not empty, and consist of one-sided limit points. If \(\sum_{b\in E_*}\operatorname{dist}(b,E'')^{1/2}<\infty\), then \(E\notin U\). If \(E''\) is one point \(a\) and \(E_*\) converges to it geometrically (\(E_*\) is finite, or its points can be numbered so that \(\limsup_k|b_{k+1}-a|/|b_k-a|<1\)), then \(E\in S_3\). Both conditions are best possible in the following sense: if \(b_k\in(0,2\pi)\) decreases strictly to \(0\) and \(\sum_kb_k^{1/2}=\infty\), then some countable closed set \(E\) on one side of \(0\) with \(E'=\{0\}\cup\{b_k\}\) is in \(U\); if \(\sup_kb_{k+1}/b_k=1\), some such set is not in \(S_3\). The theorem does not decide each individual set.
\item[(4)] For a non-empty closed set \(E\subset\T\) the following are equivalent: \(E\) has only finitely many two-sided limit points; every image of \(E\) under a homeomorphism of \(\T\) is in \(S_3\); no such image is in \(U\).
\item[(5)] Let \(E\) be a symmetric Cantor set of length zero whose \(j\)-th step removes the middle part of relative length \(\varepsilon_j\), and let \(P_k=\prod_{j\le k}(1-\varepsilon_j)\). Then \(E\in S_3\) if and only if \(\sum_j\varepsilon_j^2=\infty\). If \(\varepsilon_j=O(1/j)\) and \(\limsup_kkP_k=\infty\), then \(E\in U\). So \(E\in U\) if \(\limsup_jj\varepsilon_j<1\), and, by Carleson's theorem, \(E\notin U\) if \(\liminf_jj\varepsilon_j>1\). The example \(\varepsilon_j=1/(j+1)\) stays open. There are two more general conditions for \(E\in U\) in the paper.
\end{itemize}

{\sloppy \emph{State of the checks.} The sufficiency in (1) was found last. Its proof passed a hostile audit: a second AI agent checked it line by line and found no error and no gap. The equivalent geometric form and the invariance were found by the auditor and checked by two other agents. The blind reconstruction of (1) by two other agents, which see only the statement, is running. (2)--(5) passed the hostile audit and, in the form of that time, a blind reconstruction (another AI agent, which saw only the statements, proved them on its own), with these exceptions, which were found later: the statement on uncountable \(E_*\) in (2) and, in (5), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\), passed the hostile audit only (the auditor had found the implication in (5) independently, with other proofs); the last clause of (2) was added by the agent that wrote the paper and has not been audited yet; the condition for \(E\in U\) in (5) was found last; its hostile audit found no error so far, and it is not finished; its blind reconstruction is running.\par}

{\sloppy \emph{A converse that fails.} Vymenets proved that a countable closed set is in \(S_3\) if it has only finitely many points of zero porosity (Zap. Nauchn. Sem. POMI 222 (1995), Theorem~2, p.~115), and he writes there that he does not know whether the converse is true. It is false: there is a countable closed set in \(S_3\) with infinitely many points of zero porosity. (A point \(x\in E\) has zero porosity if the longest arc in \(\{|\theta-x|<r\}\setminus E\) has length \(o(r)\) as \(r\to0\).) For a correction to the same paper, which follows from (3), see ``Evidence''.\par}

\emph{Idea of the proof.} If \(u\in\mathcal H^1\) vanishes on \(E\), then \(\Phi=z(u_x-iu_y)\) is in the disc algebra, \(\operatorname{Re}\Phi=D_nu\) on \(\T\), and \(\operatorname{Re}\Phi(x)-\operatorname{Re}\Phi(y)\) is at most \(\int_\T|f_x-f_y|\,d\theta\cdot\max_\T|\operatorname{Im}\Phi|/4\pi\) for \(x,y\in E\); this gives the necessity in (1). For the sufficiency one has to show that a measure on \(E\) which is almost invisible in the gaps of \(E\) is small: on most Whitney arcs of the gaps the contributions of its different parts cannot cancel, by a stopping-time argument over dyadic arcs for the far parts, and by compactness and unique continuation for the near parts. For one-sided sets one uses Blaschke products in the complement of an arc, and the sets in \(U\) come from a completeness theorem of Akhieser's type for the functions \(\cot((b_k-\theta)/2)\) and, for Cantor sets, from Jensen's inequality and a contour integral, which shows that the fields of the small gaps are much smaller than their size alone would give.

{\sloppy \emph{Credit and what was known.} The necessity in (1) is the case of two point masses, in explicit form, of the known criterion for \(E\in S_3\) in terms of measures (4.5 and 4.5.2 in the paper of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets; for the necessity also Vymenets, Lemma~17, p.~116). The sufficiency says that in this criterion two point masses are enough. The idea to compare two points of \(E\) is taken from the proof of Lemma~18, p.~119, of Vymenets; from this lemma one can also deduce the statement on uncountable \(E_*\) in (2) and, in (5), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\). The five authors proved that porous sets and sets with finitely many two-sided limit points are in \(S_3\) (Theorem~1 and 4.7 of their paper), and Bourgain proved that there are countable sets in \(U\) (Theorem~3 there). These sufficient conditions for \(S_3\), and the theorem of Vymenets quoted above, are contained in (2). If \(u\) is prescribed on \(E\), too, then the porous sets are the answer (Theorem~1 there). The scheme of the proof for finite \(E_*\) in (2) is that of 4.5--4.7 there, and the construction of the sets in \(U\) in (3) follows Bourgain. As far as we know, the sufficiency in (1), its geometric form and the invariance, and (2)--(5) are new; the thesis of Vymenets (Bordeaux, 1994), which is on the same subject, was not seen.\par}

\emph{What stays open.} No characterization of \(U\) is known. See ``What remains''.

{\sloppy The proofs are written up in the paper ``Null sets of uniqueness and free interpolation for harmonic functions in the disc'' (45 pages, 2026, \texttt{papers/\allowbreak p128-null-sets-\allowbreak uniqueness-\allowbreak harmonic-functions.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build) and has not been checked by a human.\par}
```

## (b) Number of the section in the correction (new wording)

```latex
are in Section~13 of the paper named under ``Our progress''
```

## (c) "What remains"

```latex
{\sloppy A characterization of \(U\), for example by necessary and sufficient metric conditions. (For \(S_3\) such a characterization is stated under ``Our progress'', 22~December 2026; the notation is explained there.) In particular, the gap that is named in the quotation, between \(m(E)=0\) and ``\(E'\) is finite'', concerns \(U\) and stays open. A set of length zero in \(U\) is not in \(S_3\) and not a Beurling--Carleson set, but these two conditions together are not sufficient. Open is, for example, whether \(E\in U\) for an individual one-sided set with \(E_*=\{b_k\}\) and \(\sum_kb_k^{1/2}=\infty\) (the size of the gaps matters); for sets whose second derived set is infinite or has two-sided limit points; and for some symmetric Cantor sets of length zero with \(\sum_j\varepsilon_j^2<\infty\) and \(\sum_kP_k=\infty\). If \(\varepsilon_j=O(1/j)\), the open case is exactly that \(kP_k\) is bounded and \(\sum_kP_k=\infty\); an example is \(\varepsilon_j=1/(j+1)\).\par}
```

## (d) yaml files

`project_status.yaml`, then `problems.yaml`. The title and the keywords are the same as in Part 1.

```yaml
  P128: 'the class S_3 is characterized, the class U is open. A closed set E on the circle is in S_3 if and only if it has length zero and the functions f_x(t) = dist(t,E) / sin^2((x-t)/2), x in E, have mutual L^1 distances that are bounded below by a positive constant; equivalently, it has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points; so S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity is a special case of a known criterion. For U there are only partial results on sets of length zero: E is not in U if f_x is integrable for only finitely many x in E; if the second derived set of E is finite and consists of one-sided limit points, there is a Blaschke condition for E not in U, best possible for the family of all sets with given limit points; no image of E under a homeomorphism of the circle is in U if and only if E has only finitely many two-sided limit points; a symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite, and it is in U if limsup j eps_j < 1, but not if liminf j eps_j > 1. No characterization of U is known, and the gap that is named in the quotation concerns U and stays open; 22 December 2026, AI-generated, passed hostile audit (the audit of the condition for Cantor sets in U is not finished), the blind reconstructions of the two new results are running, not checked by a human'
```

```yaml
  our_progress: 'the class S_3 is characterized, the class U is open (AI-generated, passed hostile audit (the audit of the condition for Cantor sets in U is not finished), the blind reconstructions of the two new results are running, not checked by a human). Let E be a closed set on the circle and, for x in E, let f_x(t) = dist(t,E) / sin^2((x-t)/2). (1) E is in S_3 if and only if it has length zero and the integrals of abs(f_x - f_y) over the circle, x and y different points of E, are bounded below by a positive constant (they may be infinite). Equivalently, E has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points. So S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity in (1) is a special case of a known criterion. (2) Let E have length zero. If f_x is integrable for only finitely many x in E, then E is in S_3, hence not in U; if it is integrable for uncountably many x, then E is not in S_3. (3) Let the second derived set of E be one point a that E approaches from one side only, and let b_1, b_2, ... be the points x of E with integrable f_x. If the sum of dist(b_k,a)^(1/2) converges, then E is not in U; if b_k tends to a geometrically, then E is in S_3. Both conditions are best possible for the family of all sets with given limit points, but they do not decide each individual set. (4) E has only finitely many two-sided limit points if and only if every image of E under a homeomorphism of the circle is in S_3, and if and only if no such image is in U. (5) A symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite. If eps_j is at most C/j and the numbers k P_k are unbounded, where P_k is the product of 1 - eps_j over j up to k, then it is in U; so eps_j = b/(j+1) gives a set in U for b < 1 and a set outside U for b > 1, and b = 1 is open. No characterization of U is known; the gap that is named in the quotation concerns U and stays open. Also a correction to a proposition and two examples in a paper of Vymenets (1995); the existence theorems of that paper and the theorem of Bourgain remain true'
```
