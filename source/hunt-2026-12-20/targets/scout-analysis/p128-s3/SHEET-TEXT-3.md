# P128: texts for the sheet, the yaml files and the README, version 3

22 December 2026, 19:50 UTC. Nothing of this has been applied. Written by an AI agent together with the new version of the paper.
The texts replace the texts of `../p128-uniqueness-sets/SHEET-TEXT.md` (15:11 UTC), which are on the sheet now. The disk of P128 stays half: *the class S_3 is characterized, the class U is open.* `status` and `status_label` in `problems.yaml` stay `OPEN`.

There are two variants. **Part 1 is the complete text without the new theorem on Cantor sets in U. Part 2 has the blocks that are different if this theorem is in the paper (it is in the version of the paper that is named below).** Both variants were compiled in a copy of the sheet: 5 pages, no warnings, no overfull boxes; the
yaml lines were parsed; the README texts are plain ASCII without `*`, `|`, `[`, `]`.

**State of the checks** (numbers of the paper with U)

| Statement | Hostile audit | Second proof by an agent that did not see ours |
|---|---|---|
| (1), sufficiency (Theorem 5(a)) | passed, `AUDIT-PART2.md`; Section 9 there: the text of the paper is released | none: three agents tried it, no complete proof (the last one works until 22:45 UTC; if it finishes, see "If (1) is reconstructed" below) |
| (1), necessity | passed, `AUDIT.md`; a case of a known criterion | none |
| (1), geometric form and invariance (Corollary 6) | found by the auditor (`audit-part2/GEOMETRIC-FORM.md`); checked by the author (`PART2-RESPONSE.md`) and by the writer of the paper (`CHECK-GEOMETRIC-FORM.md`) | none |
| (2): E_* finite; (3); (4); (5) as on the present sheet | passed | passed (blind), except: E_* uncountable, and "finite sum of eps_j^2 implies not in S_3" (audit only) |
| (2), last clause ("these two conditions together are not sufficient", second half of Example 23) | passed, `AUDIT-PART2.md`, Section 9 | none |
| only in Part 2: (6), the conditions for E in U (Theorem 7 and Corollary 8) | passed, `../p128-u-cantor/AUDIT.md`. The auditor read the earlier text of the proofs, then compared Section 12 of the paper with it line by line (Section 7 of his report): valid | Theorem 7(a), with the case beta < 1: second proof in `../p128-u-cantor/BLIND.md` by an agent that saw only the statement, three earlier facts and one sentence of hint that names the main ideas; this second proof was audited, too (Section 8 of `AUDIT.md`). Theorem 7(b), the last condition in (6): none |

The states are written into the label, into "State of the checks" and into the two yaml texts. They may be changed only to what has really happened. No human has checked anything.

**Words.** "Blind reconstruction" and "independently reconstructed" are not used for (6): the agent had three facts and a hint. What it saw is said in "State of the checks" and in the two yaml texts.
The label is the one that the auditor accepts (`AUDIT-PART2.md`, Section 7). The sentence in words in (1) is his public sentence. That the gap of the quotation concerns U and stays open is said in "Our progress", in "What remains" and in both yaml texts, as he requires.
Item (6) and the clause on Cantor sets in "What remains" (Part 2) are the sentences that the auditor of the U part accepts (`../p128-u-cantor/AUDIT.md`, Sections 6.3, 7.5 and 8.7); only his number (4) is now (5).

**If (1) is reconstructed.** Then these texts change (label; "State of the checks"; the two yaml texts). Old, then new:

```text
; the characterization was not independently reconstructed
; the sufficiency in the characterization was proved again by another agent that had one sentence of hint

The characterization (1) was audited, but not independently reconstructed. 
Another AI agent, which had not seen this proof, proved the sufficiency in (1) again. It saw only the statement, the statements of four earlier results of the paper and one sentence of hint, which names the main ideas. 

the characterization was audited, but not independently reconstructed
the sufficiency in the characterization was proved again by another agent that saw only the statement, four earlier results and one sentence of hint that names the main ideas
```

**Paper.** Without U: 34 pages, sha256 of the .tex 6f89fd238bbb77371bd455fd77363609281a160dbd64d13de11f3f0e2dbeacd0; with U: 46 pages, 2c5d4f5c024f99831d170d34e5dedad86f0b67ff6a5a00deb434d8b9963d162c. The file name is the same as that of the paper that is in `papers/` now, so the new version replaces it.

# Part 1. Without the new theorem on U

## (a) Section "Our progress"

Replaces the whole section, from `\section{Our progress}` to the line before `\bigskip\noindent\footnotesize Prepared with Grok Bot and Cursor agents.`

```latex
\section{Our progress}
\textbf{Label: partial result: the class \(S_3\) is characterized, the class \(U\) is open (AI-generated proofs, passed hostile audit; the characterization was not independently reconstructed; not checked by a human).}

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
\item[(5)] Let \(E\) be a symmetric Cantor set of length zero whose \(j\)-th step removes the middle part of relative length \(\varepsilon_j\). Let \(P_k=\prod_{j\le k}(1-\varepsilon_j)\) and \(\eta_k=\sum_{j>k}\varepsilon_j^2\). Then \(E\in S_3\) if and only if \(\sum_j\varepsilon_j^2=\infty\). If \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k\log(1/\eta_k)=\infty\), then \(E\in U\). If \(\sum_j\varepsilon_j^2<\infty\) and this upper limit is finite, the theorem does not decide whether \(E\in U\); if \(\sum_kP_k<\infty\), then \(E\) is a Beurling--Carleson set and hence not in \(U\).
\end{itemize}

{\sloppy \emph{State of the checks.} The sufficiency in (1) was found after (2)--(5). Its proof passed a hostile audit: a second AI agent checked it line by line and found no error and no gap. The equivalent geometric form and the invariance were found by the auditor and checked by two other agents. The characterization (1) was audited, but not independently reconstructed. (2)--(5) passed the hostile audit and, in the form of that time, a blind reconstruction (another AI agent, which saw only the statements, proved them on its own), with these exceptions, which were found later: the statement on uncountable \(E_*\) in (2) and, in (5), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\), passed the hostile audit only (the auditor had found the implication in (5) independently, with other proofs); the last clause of (2) was added by the agent that wrote the paper and passed the hostile audit.\par}

{\sloppy \emph{A converse that fails.} Vymenets proved that a countable closed set is in \(S_3\) if it has only finitely many points of zero porosity (Zap. Nauchn. Sem. POMI 222 (1995), Theorem~2, p.~115), and he writes there that he does not know whether the converse is true. It is false: there is a countable closed set in \(S_3\) with infinitely many points of zero porosity. (A point \(x\in E\) has zero porosity if the longest arc in \(\{|\theta-x|<r\}\setminus E\) has length \(o(r)\) as \(r\to0\).) For a correction to the same paper, which follows from (3), see ``Evidence''.\par}

\emph{Idea of the proof.} If \(u\in\mathcal H^1\) vanishes on \(E\), then \(\Phi=z(u_x-iu_y)\) is in the disc algebra, \(\operatorname{Re}\Phi=D_nu\) on \(\T\), and \(\operatorname{Re}\Phi(x)-\operatorname{Re}\Phi(y)\) is at most \(\int_\T|f_x-f_y|\,d\theta\cdot\max_\T|\operatorname{Im}\Phi|/4\pi\) for \(x,y\in E\); this gives the necessity in (1). For the sufficiency one has to show that a measure on \(E\) which is almost invisible in the gaps of \(E\) is small: on most Whitney arcs of the gaps the contributions of its different parts cannot cancel, by a stopping-time argument over dyadic arcs for the far parts, and by compactness and unique continuation for the near parts. For one-sided sets one uses Blaschke products in the complement of an arc, and the sets in \(U\) come from a completeness theorem of Akhieser's type for the functions \(\cot((b_k-\theta)/2)\) and, for Cantor sets, from Jensen's inequality.

{\sloppy \emph{Credit and what was known.} The necessity in (1) is the case of two point masses, in explicit form, of the known criterion for \(E\in S_3\) in terms of measures (4.5 and 4.5.2 in the paper of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets; for the necessity also Vymenets, Lemma~17, p.~116). The sufficiency says that in this criterion two point masses are enough. The idea to compare two points of \(E\) is taken from the proof of Lemma~18, p.~119, of Vymenets; from this lemma one can also deduce the statement on uncountable \(E_*\) in (2) and, in (5), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\). The five authors proved that porous sets and sets with finitely many two-sided limit points are in \(S_3\) (Theorem~1 and 4.7 of their paper), and Bourgain proved that there are countable sets in \(U\) (Theorem~3 there). These sufficient conditions for \(S_3\), and the theorem of Vymenets quoted above, are contained in (2). If \(u\) is prescribed on \(E\), too, then the porous sets are the answer (Theorem~1 there). The scheme of the proof for finite \(E_*\) in (2) is that of 4.5--4.7 there, and the construction of the sets in \(U\) in (3) follows Bourgain. As far as we know, the sufficiency in (1), its geometric form and the invariance, and (2)--(5) are new; the thesis of Vymenets (Bordeaux, 1994), which is on the same subject, was not seen.\par}

\emph{What stays open.} No characterization of \(U\) is known. See ``What remains''.

{\sloppy The proofs are written up in the paper ``Null sets of uniqueness and free interpolation for harmonic functions in the disc'' (34 pages, 2026, \texttt{papers/\allowbreak p128-null-sets-\allowbreak uniqueness-\allowbreak harmonic-functions.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build) and has not been checked by a human.\par}
```

## (b) Section "Previous results"

Two changes. First, in the paragraph "Correction to the literature" the number of the section. Old, then new:

```latex
are in Section~10 of the paper named under ``Our progress''
are in Section~12 of the paper named under ``Our progress''
```

Second (optional), the source of the corollary of Carleson's theorem: the paper of the five authors states it, too (Geom. Funct. Anal. 5 (1995), 1.5.2, p. 540: "Carl ∩ U = ∅"). Old, then new:

```latex
is a non-uniqueness set (Vymenets, pp. 119--120, Corollary).
is a non-uniqueness set (paper of the five authors, 1.5.2, p.~540; Vymenets, pp.~119--120, Corollary).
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
  P128: 'the class S_3 is characterized, the class U is open. A closed set E on the circle is in S_3 if and only if it has length zero and the functions f_x(t) = dist(t,E) / sin^2((x-t)/2), x in E, have mutual L^1 distances that are bounded below by a positive constant; equivalently, it has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points; so S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity is a special case of a known criterion. For U there are only partial results on sets of length zero: E is not in U if f_x is integrable for only finitely many x in E; if the second derived set of E is finite and consists of one-sided limit points, there is a Blaschke condition for E not in U, best possible for the family of all sets with given limit points; no image of E under a homeomorphism of the circle is in U if and only if E has only finitely many two-sided limit points; a symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite, and there is a condition for such a set to be in U. No characterization of U is known, and the gap that is named in the quotation concerns U and stays open; 22 December 2026, AI-generated, passed hostile audit; the characterization was audited, but not independently reconstructed; not checked by a human'
```

**problems.yaml**, field `our_progress` of P128 (README table):

```yaml
  our_progress: 'the class S_3 is characterized, the class U is open (AI-generated, passed hostile audit; the characterization was audited, but not independently reconstructed; not checked by a human). Let E be a closed set on the circle and, for x in E, let f_x(t) = dist(t,E) / sin^2((x-t)/2). (1) E is in S_3 if and only if it has length zero and the integrals of abs(f_x - f_y) over the circle, x and y different points of E, are bounded below by a positive constant (they may be infinite). Equivalently, E has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points. So S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity in (1) is a special case of a known criterion. (2) Let E have length zero. If f_x is integrable for only finitely many x in E, then E is in S_3, hence not in U; if it is integrable for uncountably many x, then E is not in S_3. (3) Let the second derived set of E be one point a that E approaches from one side only, and let b_1, b_2, ... be the points x of E with integrable f_x. If the sum of dist(b_k,a)^(1/2) converges, then E is not in U; if b_k tends to a geometrically, then E is in S_3. Both conditions are best possible for the family of all sets with given limit points, but they do not decide each individual set. (4) E has only finitely many two-sided limit points if and only if every image of E under a homeomorphism of the circle is in S_3, and if and only if no such image is in U. (5) A symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite. There is also a condition for such a set to be in U, but it does not decide all cases. No characterization of U is known; the gap that is named in the quotation concerns U and stays open. Also a correction to a proposition and two examples in a paper of Vymenets (1995); the existence theorems of that paper and the theorem of Bourgain remain true'
```

**recorded_results.yaml**: title line and keywords. The date is Pacific time: 09:23 PT is the end of the hostile audit of the characterization (17:23 UTC). If the date is to be the time of the last check, take the end of the later reconstruction.

```yaml
P128:
  date: '2026-12-22 09:23'
  title: 'A characterization of the class S_3 (free interpolation for harmonic functions in the disc) and partial results on the uniqueness sets U (question of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets)'
  keywords: [free interpolation, uniqueness sets, Cauchy problem for the Laplace equation, disc algebra, Marcinkiewicz integral, porosity, bi-Lipschitz maps, Cantor sets]
```

# Part 2. Blocks that are different with the new theorem on U

## (a) Section "Our progress"

The complete section again. Different are the end of item (5), the new item (6), "State of the checks", the last sentence of the idea, the sentence on what is new and the number of pages.

```latex
\section{Our progress}
\textbf{Label: partial result: the class \(S_3\) is characterized, the class \(U\) is open (AI-generated proofs, passed hostile audit; the characterization was not independently reconstructed; not checked by a human).}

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
\item[(5)] Let \(E\) be a symmetric Cantor set of length zero whose \(j\)-th step removes the middle part of relative length \(\varepsilon_j\). Let \(P_k=\prod_{j\le k}(1-\varepsilon_j)\) and \(\eta_k=\sum_{j>k}\varepsilon_j^2\). Then \(E\in S_3\) if and only if \(\sum_j\varepsilon_j^2=\infty\). If \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k\log(1/\eta_k)=\infty\), then \(E\in U\). If \(\sum_kP_k<\infty\), then \(E\) is a Beurling--Carleson set and hence not in \(U\).
\item[(6)] Let \(E\) be a symmetric Cantor set of length zero as in (5). If \(\varepsilon_j=O(1/j)\) and \(\limsup_kkP_k=\infty\), then \(E\in U\). In particular, suppose that \(\beta=\lim_jj\varepsilon_j\) exists in \([0,\infty]\). Then \(E\in U\) if \(\beta<1\), and \(E\notin U\) if \(\beta>1\); the second part is a theorem of Carleson. The case \(\beta=1\) is not decided, for example \(\varepsilon_j=1/(j+1)\). Also \(E\in U\) if \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k(\eta_k+\sup_{j>k}\varepsilon_j)^{-1/2}=\infty\); this contains the sufficient condition in (5).
\end{itemize}

{\sloppy \emph{State of the checks.} The sufficiency in (1) was found after (2)--(5). Its proof passed a hostile audit: a second AI agent checked it line by line and found no error and no gap. The equivalent geometric form and the invariance were found by the auditor and checked by two other agents. The characterization (1) was audited, but not independently reconstructed. (2)--(5) passed the hostile audit and, in the form of that time, a blind reconstruction (another AI agent, which saw only the statements, proved them on its own), with these exceptions, which were found later: the statement on uncountable \(E_*\) in (2) and, in (5), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\), passed the hostile audit only (the auditor had found the implication in (5) independently, with other proofs); the last clause of (2) was added by the agent that wrote the paper and passed the hostile audit; (6) was found last; the proofs of its two conditions for \(E\in U\) passed one hostile audit (a further AI agent checked them line by line and found no gap and no error); the first of them, with the case \(\beta<1\), was reconstructed by an AI agent that saw only the statement, three earlier facts (among them the sufficient condition in (5) with a sketch of its proof) and one sentence of hint, which names the main ideas; the agent that had checked (6) also checked this second proof line by line and found no error; the second condition was not reconstructed.\par}

{\sloppy \emph{A converse that fails.} Vymenets proved that a countable closed set is in \(S_3\) if it has only finitely many points of zero porosity (Zap. Nauchn. Sem. POMI 222 (1995), Theorem~2, p.~115), and he writes there that he does not know whether the converse is true. It is false: there is a countable closed set in \(S_3\) with infinitely many points of zero porosity. (A point \(x\in E\) has zero porosity if the longest arc in \(\{|\theta-x|<r\}\setminus E\) has length \(o(r)\) as \(r\to0\).) For a correction to the same paper, which follows from (3), see ``Evidence''.\par}

\emph{Idea of the proof.} If \(u\in\mathcal H^1\) vanishes on \(E\), then \(\Phi=z(u_x-iu_y)\) is in the disc algebra, \(\operatorname{Re}\Phi=D_nu\) on \(\T\), and \(\operatorname{Re}\Phi(x)-\operatorname{Re}\Phi(y)\) is at most \(\int_\T|f_x-f_y|\,d\theta\cdot\max_\T|\operatorname{Im}\Phi|/4\pi\) for \(x,y\in E\); this gives the necessity in (1). For the sufficiency one has to show that a measure on \(E\) which is almost invisible in the gaps of \(E\) is small: on most Whitney arcs of the gaps the contributions of its different parts cannot cancel, by a stopping-time argument over dyadic arcs for the far parts, and by compactness and unique continuation for the near parts. For one-sided sets one uses Blaschke products in the complement of an arc, and the sets in \(U\) come from a completeness theorem of Akhieser's type for the functions \(\cot((b_k-\theta)/2)\) and, for Cantor sets, from Jensen's inequality and a contour integral, which shows that the fields of the small gaps are much smaller than their size alone would give.

{\sloppy \emph{Credit and what was known.} The necessity in (1) is the case of two point masses, in explicit form, of the known criterion for \(E\in S_3\) in terms of measures (4.5 and 4.5.2 in the paper of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets; for the necessity also Vymenets, Lemma~17, p.~116). The sufficiency says that in this criterion two point masses are enough. The idea to compare two points of \(E\) is taken from the proof of Lemma~18, p.~119, of Vymenets; from this lemma one can also deduce the statement on uncountable \(E_*\) in (2) and, in (5), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\). The five authors proved that porous sets and sets with finitely many two-sided limit points are in \(S_3\) (Theorem~1 and 4.7 of their paper), and Bourgain proved that there are countable sets in \(U\) (Theorem~3 there). These sufficient conditions for \(S_3\), and the theorem of Vymenets quoted above, are contained in (2). If \(u\) is prescribed on \(E\), too, then the porous sets are the answer (Theorem~1 there). The scheme of the proof for finite \(E_*\) in (2) is that of 4.5--4.7 there, and the construction of the sets in \(U\) in (3) follows Bourgain. As far as we know, the sufficiency in (1), its geometric form and the invariance, and (2)--(6) are new, except for the case \(\beta>1\) in (6); the thesis of Vymenets (Bordeaux, 1994), which is on the same subject, was not seen.\par}

\emph{What stays open.} No characterization of \(U\) is known. See ``What remains''.

{\sloppy The proofs are written up in the paper ``Null sets of uniqueness and free interpolation for harmonic functions in the disc'' (46 pages, 2026, \texttt{papers/\allowbreak p128-null-sets-\allowbreak uniqueness-\allowbreak harmonic-functions.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build) and has not been checked by a human.\par}
```

## (b) Number of the section in the correction (new wording)

```latex
are in Section~13 of the paper named under ``Our progress''
```

## (c) "What remains"

```latex
{\sloppy A characterization of \(U\), for example by necessary and sufficient metric conditions. (For \(S_3\) such a characterization is stated under ``Our progress'', 22~December 2026; the notation is explained there.) In particular, the gap that is named in the quotation, between \(m(E)=0\) and ``\(E'\) is finite'', concerns \(U\) and stays open. A set of length zero in \(U\) is not in \(S_3\) and not a Beurling--Carleson set, but these two conditions together are not sufficient. Open is, for example, whether \(E\in U\) for an individual one-sided set with \(E_*=\{b_k\}\) and \(\sum_kb_k^{1/2}=\infty\) (the size of the gaps matters); for sets whose second derived set is infinite or has two-sided limit points; and for a symmetric Cantor set of length zero with \(\sum_j\varepsilon_j^2<\infty\) and \(\sum_kP_k=\infty\) to which none of the sufficient conditions in (5), in (6) and in Theorem~7 of the paper named there applies, for example \(\varepsilon_j=1/(j+1)\).\par}
```

## (d) yaml files

`project_status.yaml`, then `problems.yaml`. The title and the keywords are the same as in Part 1; the date in `recorded_results.yaml` would be 2026-12-22 10:12 (Pacific time; end of the hostile audit of (6), 18:12 UTC), or the end of the last reconstruction.

```yaml
  P128: 'the class S_3 is characterized, the class U is open. A closed set E on the circle is in S_3 if and only if it has length zero and the functions f_x(t) = dist(t,E) / sin^2((x-t)/2), x in E, have mutual L^1 distances that are bounded below by a positive constant; equivalently, it has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points; so S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity is a special case of a known criterion. For U there are only partial results on sets of length zero: E is not in U if f_x is integrable for only finitely many x in E; if the second derived set of E is finite and consists of one-sided limit points, there is a Blaschke condition for E not in U, best possible for the family of all sets with given limit points; no image of E under a homeomorphism of the circle is in U if and only if E has only finitely many two-sided limit points; a symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite, and if eps_j = b/(j+1) for all large j, it is in U for b < 1; for b > 1 it is not in U by a theorem of Carleson, and the case b = 1 is open. No characterization of U is known, and the gap that is named in the quotation concerns U and stays open; 22 December 2026, AI-generated, passed hostile audit; the result for Cantor sets with eps_j = b/(j+1), b < 1, was reconstructed by an AI agent that saw only the statement, three earlier facts and one sentence of hint that names the main ideas; the characterization was audited, but not independently reconstructed; not checked by a human'
```

```yaml
  our_progress: 'the class S_3 is characterized, the class U is open (AI-generated, passed hostile audit; the result for Cantor sets with eps_j = b/(j+1), b < 1, was reconstructed by an AI agent that saw only the statement, three earlier facts and one sentence of hint that names the main ideas; the characterization was audited, but not independently reconstructed; not checked by a human). Let E be a closed set on the circle and, for x in E, let f_x(t) = dist(t,E) / sin^2((x-t)/2). (1) E is in S_3 if and only if it has length zero and the integrals of abs(f_x - f_y) over the circle, x and y different points of E, are bounded below by a positive constant (they may be infinite). Equivalently, E has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points. So S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity in (1) is a special case of a known criterion. (2) Let E have length zero. If f_x is integrable for only finitely many x in E, then E is in S_3, hence not in U; if it is integrable for uncountably many x, then E is not in S_3. (3) Let the second derived set of E be one point a that E approaches from one side only, and let b_1, b_2, ... be the points x of E with integrable f_x. If the sum of dist(b_k,a)^(1/2) converges, then E is not in U; if b_k tends to a geometrically, then E is in S_3. Both conditions are best possible for the family of all sets with given limit points, but they do not decide each individual set. (4) E has only finitely many two-sided limit points if and only if every image of E under a homeomorphism of the circle is in S_3, and if and only if no such image is in U. (5) A symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite. There are conditions for such a set to be in U. If eps_j = b/(j+1) for all large j, then it is in U for b < 1; for b > 1 it is not in U by a theorem of Carleson; the case b = 1 is not decided. No characterization of U is known; the gap that is named in the quotation concerns U and stays open. Also a correction to a proposition and two examples in a paper of Vymenets (1995); the existence theorems of that paper and the theorem of Bourgain remain true'
```
