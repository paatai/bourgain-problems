# P217: texts for the sheet, the status files and the README (22 December 2026)

Written by the constructor (AI) after AUDIT-C.md, AUDIT-AB.md, AUDIT-PAPER.md and BLIND.md. Proposal only: no sheet and no status file
was changed. The sentences keep to AUDIT-PAPER.md, Section 11, and AUDIT-AB.md, Section 6.3.

The paper: `papers/p217-long-lubotzky-reid-property-tau.tex` and `.pdf`, 28 pages.

The LaTeX blocks of (a), (b) and (d) use only macros that the sheet already defines. They were compiled in a copy of the sheet. The lines in
(c) are ASCII, without "|", "[" and "]" (except for the list of keywords), and were read back with a YAML parser.

**One decision for the coordinator: the disk.** The header of `project_status.yaml` and the README say that a green disk needs a hostile audit
AND a blind reconstruction. For P217 the blind reconstruction is complete for subgroups of SL(2,C) only. For general n it assumes Theorem 3.1 of
Becker and Breuillard (unrefereed), and the proof of the main step in the paper (Proposition 14) was not reconstructed. So under the rule as it
is written the general case does not have the second gate. There are two consistent ways:

1. P217 goes to `solved`, and the README says in the paragraph on the counts: "P217 is a full proof that passed hostile audits; its blind
   reconstruction is complete for subgroups of SL(2,C) and conditional for the general case."
2. P217 goes to `partial` until Proposition 14 is reconstructed. The line in (c) can be used unchanged.

## (a) Section "Our progress" for `problems/p217-long-lubotzky-reid-conjecture/problem.tex`

It replaces the section "Our progress" (now: "No progress yet.").

```latex
\section{Our progress}
\textbf{Label: full proof, passed hostile audits; the blind reconstruction is complete for subgroups of SL(2,C) and conditional for the general case.}

We prove the conjecture, in the stronger form with a nested family.

\emph{Theorem} (Theorem~2 of the paper). Let \(\Gamma\) be a finitely generated subgroup of \(GL(n,\C)\), \(n\ge1\), whose Zariski closure is semisimple, connected or not. Then \(\Gamma\) has normal subgroups \(N_1\supset N_2\supset\cdots\) of finite index with \(\bigcap_jN_j=\{1\}\) such that \(\Gamma\) has property \(\tau\) with respect to \(\{N_j\}\). This means that the Cayley graphs of the groups \(\Gamma/N_j\) with respect to a fixed finite generating set of \(\Gamma\) form a family of expanders.

\emph{Subgroups of \(SL(2,\C)\)} (Theorem~1 of the paper). If \(\Gamma\subset SL(2,\C)\) is finitely generated and not virtually solvable, then there are primes \(p_1<p_2<\cdots\) and surjective homomorphisms \(\rho_j:\Gamma\to SL(2,\F_{p_j})\) such that the groups \(N_j=\ker\rho_1\cap\dots\cap\ker\rho_j\) have these properties, and \(\Gamma/N_j\) is isomorphic to \(SL(2,\F_{p_1})\times\dots\times SL(2,\F_{p_j})\).

\emph{In which sense this answers the question.} The source repeats the conjecture of Long, Lubotzky and Reid and suggests the moduli \(p^n\) as an approach to it. The theorem is the conjecture itself, for all groups that it names. We do not use the approach: our quotients \(\Gamma/N_j\) come from infinitely many different primes. For groups with transcendental entries we prove nothing about the moduli \(p^n\).

\emph{Idea of the proof.} Let \(A\subset\C\) be a finitely generated ring with \(\Gamma\subset GL(n,A)\). Every ring homomorphism \(A\to\F_p\) gives a homomorphism \(\Gamma\to GL(n,\F_p)\); we call it a reduction modulo \(p\). For every \(\gamma\ne1\) in \(\Gamma\) there are infinitely many primes \(p\) with a reduction that does not kill \(\gamma\). So we can choose primes \(p_1,p_2,\dots\) and reductions one after the other such that the \(j\)-th element of \(\Gamma\setminus\{1\}\) survives modulo \(p_j\). Let \(N_j\) be the common kernel of the first \(j\) reductions. Property \(\tau\) needs two things. (1) The single reductions have a spectral gap that does not depend on \(j\). For \(SL(2,\C)\) this follows from the theorem of E.~Breuillard and A.~Gamburd (2010) on uniform expansion in \(SL(2,p)\). In general the method of Bourgain and Gamburd shows it for most reductions. (2) The gap passes to the products. For this the primes have to grow very fast. After passing to a subgroup of finite index in \(\Gamma\), every non-trivial representation of the \(j\)-th factor has a much larger dimension than the order of the product of the factors before it. So the new eigenvalues have high multiplicity, and a trace estimate bounds them by a constant less than \(1\) that does not depend on \(j\).

\emph{What was known.} If the matrix entries lie in a number field, the conjecture was known: for Zariski dense subgroups of \(SL_d(\Z)\) by the theorem of Bourgain and Gamburd (2008, 2009) on the moduli \(p^n\), and in general by theorems of A.~Salehi Golsefidy and P.~P.~Varj\'u (2012, square-free moduli) and of Salehi Golsefidy (2017, powers of one prime ideal). It was also known for some classes with transcendental entries, for example for groups with Kazhdan's property~(T). For all groups that are not virtually solvable there were infinite families with property \(\tau\), but their intersection can be non-trivial (Long, Lubotzky and Reid 2008 for \(SL(2,\C)\); E.~Breuillard 2015, for a subgroup of finite index; M.~Conder, A.~Lubotzky, J.~Schillewaert and F.~Thilmany 2022). The main step for general \(n\) is that most reductions have a uniform spectral gap. If the Zariski closure is connected and simply connected, this is a theorem of N.~Avni and T.~Gelander (preprint, arXiv:2510.03492). We give a proof for all semisimple Zariski closures that uses only published results. As far as we know, new are the families from different reductions along a very sparse sequence of primes, and the main step for the other semisimple Zariski closures.

\emph{What stays open.} The approach of the source: whether for transcendental entries the images of \(\Gamma\) modulo all powers of one prime have a uniform spectral gap (see ``What remains'' above). Property \(\tau\) with respect to all congruence subgroups of \(\Gamma\); this is a question of Lubotzky (Question~4 in the paper of Salehi Golsefidy and Varj\'u). Explicit constants. Zariski closures that are perfect but not semisimple.

{\sloppy The proofs are written up in the paper ``Property \(\tau\) for linear groups along nested co-final families: on a conjecture of Long, Lubotzky and Reid'' (28 pages, 2026, \texttt{papers/}\allowbreak\texttt{p217-long-lubotzky-}\allowbreak\texttt{reid-property-tau.pdf}). They were generated by an AI system (Grok Bot using Grok Build). Three AI agents that had no part in finding the proof audited it: the first an earlier version of the proof for general \(n\), the second the proof for \(SL(2,\C)\) in the working notes, the introduction and the literature, the third the whole paper. They found no error in the argument itself; their remarks on the printed proofs of some quoted results are taken into account in the paper (Sections 2.2 and 7.2). A fourth AI agent knew only the statements and two theorems on uniform expansion. It found a complete proof for \(SL(2,\C)\), and for general \(n\) a proof that is conditional on a theorem of O.~Becker and E.~Breuillard (arXiv:2608.00755, Theorem~3.1, unrefereed). So there is no blind reconstruction of the proof of the main step for general \(n\). The paper is not refereed, and no human has checked the proof.\par}
```

## (b) New paragraph "What remains" of the same sheet

It replaces the present paragraph, whose remark on the p-adic spectral gap is wrong.

```latex
\paragraph{What remains}
In the literature: \(\Gamma\le GL_n(\C)\) with transcendental entries. We found no source that states the general case either way. The section ``Our progress'' reports a proof for all these groups; it was generated by AI, it is not refereed, and no human has checked it. An earlier version of this sheet said that this case seems to reduce to a \(p\)-adic spectral gap. That was wrong: such a gap would be enough, but it is not needed, because the conjecture asks for one family and the family can be chosen, for example with infinitely many different primes. Only the approach through the moduli \(p^n\) needs it: embed the ring generated by the matrix entries in \(\Z_p\) for a suitable prime \(p\), and ask whether the images of \(\Gamma\) in \(GL_n(\Z/p^j\Z)\), \(j=1,2,3,\dots\), have a uniform spectral gap. As far as we know, this is open in general for transcendental entries. For some groups known results give the answer yes: for groups with property~(T), and for the group generated by \(SL_2(\Z)\) and \(\mathrm{diag}(t,t^{-1})\) with \(t\) transcendental (Bourgain--Gamburd, CRAS 2008, p.~620, applied to \(SL_2(\Z)\)). Our proof does not use the moduli \(p^n\), and it proves nothing about them for transcendental entries.
```

## (c) Status files and README

**`project_status.yaml`**, one line (for the list see the decision above):

```yaml
  P217: 'the conjecture of Long, Lubotzky and Reid itself: every finitely generated subgroup of GL(n,C) with semisimple Zariski closure, connected or not, has property tau with respect to a nested family of normal subgroups of finite index with trivial intersection, namely the common kernels of reductions modulo a very sparse sequence of different primes; the moduli p^n suggested by Bourgain and Gamburd are not used, and for transcendental entries nothing is proved about them; for connected and simply connected closures the main step is due to Avni and Gelander (preprint, arXiv:2510.03492); property tau for all congruence subgroups stays open; 22 December 2026, full proof, passed hostile audits; the blind reconstruction is complete for subgroups of SL(2,C) and conditional for the general case'
```

**README table** (`our_progress` in problems.yaml), one paragraph:

```text
full proof, passed hostile audits; the blind reconstruction is complete for subgroups of SL(2,C) and conditional for the general case: a proof of the conjecture of Long, Lubotzky and Reid, in the stronger form with a nested family. Every finitely generated subgroup Gamma of GL(n,C) with semisimple Zariski closure, connected or not, has a decreasing sequence of normal subgroups N_j of finite index with trivial intersection such that the Cayley graphs of the quotients Gamma/N_j are a family of expanders (property tau). The N_j are the common kernels of reductions modulo different primes p_1, ..., p_j from a very sparse sequence. The approach of Bourgain and Gamburd through the moduli p^n is not used, and for transcendental entries nothing is proved about it. Known before: entries in a number field (Bourgain-Gamburd, Salehi Golsefidy-Varju, Salehi Golsefidy) and some other classes; for connected and simply connected closures the main step of the general case is due to Avni and Gelander (preprint, arXiv:2510.03492). Property tau for all congruence subgroups stays open
```

**`recorded_results.yaml`** (list of results): title line and keywords. The time is that of the last gate, AUDIT-PAPER.md (12:09 UTC).

```yaml
P217:
  date: '2026-12-22 04:09'
  title: 'Property tau along a nested co-final family for every finitely generated linear group with semisimple Zariski closure (conjecture of Long, Lubotzky and Reid, 2008)'
  keywords: [property tau, expander graphs, linear groups, semisimple algebraic groups, spectral gap, random walks on finite groups, reduction modulo primes, Kleinian groups]
```

## (d) Optional repairs on the same sheet

1. **Evidence, third item.** The sheet prints LaTeX commands as text ("\curvearrowright", "\em"). The wording below is that of the abstract of arXiv:1602.00403v2:

```latex
\item Salehi Golsefidy, arXiv:1602.00403 (IMRN 2017), "Super-approximation, I: p-adic semisimple case": for \(\Gamma\subset GL_{n_0}(k)\), k a number field, "Assuming that the Zariski-closure of \(\Gamma\) is semisimple, we prove that the family of left translation actions \(\{\Gamma\curvearrowright\Gamma_{\mathfrak p}\}_{\mathfrak p\in\mathcal C(\Gamma)}\) has uniform spectral gap."
```

2. **Evidence, fourth item** ("Remark (ours, unaudited): this gives property tau along the nested cofinal p-adic congruence family ..."). The remark is correct and was checked in the audits. With the second source:

```latex
\item This gives property \(\tau\) with respect to the kernels of the reductions modulo the powers of one prime ideal, a nested and co-final family. So the conjecture holds if the entries of \(\Gamma\) lie in a number field. It also follows, with square-free moduli, from Corollary~6 of A.~Salehi Golsefidy and P.~P.~Varj\'u, "Expansion in perfect groups", Geom. Funct. Anal. 22 (2012), 1832--1891, arXiv:1108.4900.
```

3. **Evidence, new last item:**

```latex
\item\sloppy Added on 22~December 2026: N.~Avni, T.~Gelander, "Mixed identities in linear groups --- effective version", arXiv:2510.03492 (preprint), Theorem~1.5: if the Zariski closure of \(\Gamma\) is connected, simply connected and semisimple, then most homomorphisms from the ring of the matrix entries to \(\F_p\) map \(\Gamma\) to finite groups that are expanders with a uniform constant; here \(p\) runs through the large primes that split completely in a certain number field. Property \(\tau\) and co-final families are not mentioned there.
```

4. **Most recent source confirming openness.** New text:

```latex
none explicit found. LLR (2008), \S4.2, p.~157, state the conjecture, and Bourgain and Gamburd (2008, 2009) repeat it. A.~Salehi Golsefidy and P.~P.~Varj\'u (2012) record a stronger question of Lubotzky on all congruence subgroups (Question~4); it is open as far as we know.
```

5. **Area.** In problems.yaml the area of P217 is "Banach spaces and functional analysis". "Additive combinatorics" (as for P197) or "Other" (as for P236, expansion modulo square-free q) would fit better.
