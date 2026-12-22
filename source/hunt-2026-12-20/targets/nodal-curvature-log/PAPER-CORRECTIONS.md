# Corrections to the P257 paper (applied)

22 December 2026, constructor (AI, Grok Build). **All 24 pairs "old / new" below are applied: parts A, B, C (16 pairs) at 12:59 UTC, part F (8 pairs, after the second audit) at 16:38 UTC.**

| Version | tex, sha256 | pdf, sha256 | Pages | Read by |
|---|---|---|---|---|
| 11:38 UTC, `audit/paper/paper_v1.tex` | `9e152e0d77fd15b4cce473bf4640600fb81c7ea65494180f518fbee35d2cb372` | `1c547ad7a5ffe8aee290ccd14333734a482961e3bb9c929664e9416c3745d8b6` | 18 | first auditor (`AUDIT.md`) |
| 12:59 UTC, parts A to C, `audit-second/paper-54bf1883.tex` | `54bf1883ac712fda7127564db1f83607ac5ec0871ca1b74b4d8e4b7f504ce87e` | `16dcaba384cdff4252f824654b89899837514abcd252f819d085acb08c98f520` | 19 | second auditor (`AUDIT-SECOND.md`) |
| **16:38 UTC, parts A to C and F, `papers/p257-total-curvature-nodal-lines-linear-bound.tex` and `.pdf`** | `3fad0ce9c073d90e37cc18082384687dc43303d295de7e48cbb603be821a1676` | `639ed686ef3ad90853a627da5f0cad5eacb788a92c529d50b5472a600537304f` | 19 | second auditor, comparison of the places changed by part F (`AUDIT-SECOND.md`, Section 10: the verdict VALID holds) |

- `python3 scripts/apply_paper_corrections.py OUT.tex` applies all pairs to the first version and compares the result with the file in `papers/`.
- `audit/paper/part_hashes.sh`, Sections 2 to 8: `921e49d1…` for all three versions. Section 1.2: `756ddb23…` for the first two versions, as in Section 8.5 of the first audit, and
  `d5d9434d…` for the third one, because W2 and W5 add two remarks in parentheses after Theorem 2.
- `python3 scripts/compare_versions.py audit-second/paper-54bf1883.tex PAPER.tex`: all theorems, propositions, lemmas, proofs and displays, the abstract and the bibliography are the same in the second and in the
  third version. Only the source lines 103 (Section 1.2), 139 (Section 1.3, "Growth") and 819 (Provenance) are different.

**Mathematics: no correction.** I derived every step of the printed text again on 22 December, 12:30 UTC (Sections 2 to 8 with all numerical constants)
and found no error. The corrections below concern credit and the list of open points.

## A. Credit (should go in)

**A1. Section 1.3, "Length".** The exponent 3/4 can be cited at its source. Read: Corollary 1.3 of Donnelly and Fefferman (1990), in a text extraction
of the paper, because the site of the AMS refuses access. It is stated there for every compact connected surface with a smooth metric.

old

```latex
which is due to Donnelly and Fefferman (see \cite{LM18}) and to Dong \cite[Theorem~4.2]{Don92}.
```

new

```latex
which is due to Donnelly and Fefferman \cite[Corollary~1.3]{DF90} and to Dong \cite[Theorem~4.2]{Don92}.
```

**A2. Section 1.3, "Dong's function".** The bound \(S_\varphi\le C_ME\) is older than Dong's paper. Read: Corollary 3.4 of the same paper of 1990: if \(F\) vanishes
to order \(n_\nu+1\) at the singular points, then \(\sum n_\nu\le c_{13}\lambda\). Dong writes that his results generalize and improve similar results there.

old

```latex
The lower bound for its Laplacian is \cite[Theorem~3.3]{Don92}, and the bound for $S_\vphi$ in \eqref{eq:thm1} is \cite[Corollary~3.6]{Don92}. We include the short proof.
```

new

```latex
The lower bound for its Laplacian is \cite[Theorem~3.3]{Don92}. The bound for $S_\vphi$ in \eqref{eq:thm1} is due to Donnelly and Fefferman \cite[Corollary~3.4]{DF90}. Dong derived it from the properties of his function \cite[Corollary~3.6]{Don92}, and we include this short proof.
```

**A3. Section 1.3, "Growth".** The local bound for the length, the second inequality in (4.1), is known. Read: formula (4) in Section 3.4 of the survey of Logunov
and Malinnikova, which credits Roy-Fortin, Donnelly and Fefferman (1990), and Nazarov, Polterovich and Sodin.

old

```latex
We need one half of this result, with other radii, and we include a proof.
```

new

```latex
We need one half of this result, with other radii, and we include a proof. The other half follows from a bound for the length of $Z$ in one disc, like the second bound in \eqref{eq:localsharp}; this bound is known, too, see formula~(4) in \cite[Section~3.4]{LM19}.
```

**A4. Bibliography, two new entries** (the first after [DF88], the second after [LM18]).

old

```latex
\bibitem[LM18]{LM18}
```

new

```latex
\bibitem[DF90]{DF90} H.~Donnelly and C.~Fefferman, \emph{Nodal sets for eigenfunctions of the Laplacian on surfaces}, J. Amer. Math. Soc. \textbf{3} (1990), no.~2, 333--353.

\bibitem[LM18]{LM18}
```

old

```latex
\bibitem[NPS05]{NPS05}
```

new

```latex
\bibitem[LM19]{LM19} A.~Logunov and E.~Malinnikova, \emph{Review of Yau's conjecture on zero sets of Laplace eigenfunctions}, in: Current Developments in Mathematics 2018, 179--212; arXiv:1908.01639. We use the numbering of the arXiv version.

\bibitem[NPS05]{NPS05}
```

**A5. Abstract and Section 1.2: say for which functions the logarithm is necessary.** Proposition 4 is about harmonic functions, that is, about the case \(V=0\) of
Theorem 3. The abstract speaks of discs in which the eigenfunction \(\varphi\) has the doubling exponent \(N\) and says that "for a single disc the logarithm is necessary".
This can be read as a statement about eigenfunctions, and that is not proved.

old

```latex
the total curvature is at most $C(1+N)\log(2+N)$, and for a single disc the logarithm is necessary. Then we show
```

new

```latex
the total curvature is at most $C(1+N)\log(2+N)$; in this local bound the logarithm is necessary, already for harmonic functions. Then we show
```

old

```latex
in which the logarithm appears only together with the number of critical points. For a single disc the logarithm is necessary:
```

new

```latex
in which the logarithm appears only together with the number of critical points. In the local theorem the logarithm is necessary, already for harmonic functions:
```

## B. Small changes (B1 and B3 recommended, B2 if the page limit permits)

**B1. Section 1.5: lower bounds, and the name of the conjecture.** The sheet names lower bounds as open, the paper does not yet. That there is no lower bound
in terms of \(E\) alone is noted by Bourgain and Rudnick in Section 1.2, with \(\sin nx\).

old

```latex
For smooth metrics the question is reduced to the bound $\cH^1(Z)\le C_M\sqrt E$ that is claimed in \cite{OAI26}.
```

new

```latex
For smooth metrics the question is reduced to the upper bound $\cH^1(Z)\le C_M\sqrt E$ in Yau's conjecture, which is claimed in \cite{OAI26}. There is no lower bound for $K_\vphi$ in terms of $E$ alone, because $K_\vphi=0$ for $\vphi=\sin kx$ on the flat torus \cite[Section~1.2]{BR11}. We do not know whether every compact real-analytic surface has eigenfunctions with $K_\vphi\ge c_ME$ for arbitrarily large $E$.
```

**B2. Section 1.3, "Total curvature": a later question that Theorem 2 answers on real-analytic surfaces.** Read: arXiv:1509.00228v2, Section 2.3, last item (page 10), and
the definition (6) of the conormal cycle (page 4). The length formula is mine: the two curves \((x,\pm\nu(x))\) have the speed \(\sqrt{1+\kappa^2}\) in the unit
cotangent bundle.

old

```latex
As far as we know, no other bound for general real-analytic surfaces has been published.
```

new

```latex
As far as we know, no other bound for general real-analytic surfaces has been published. Dang and Rivi\`ere \cite[Section~2.3]{DR18} ask for upper bounds on the conormal cycle of a deterministic nodal set. If $Z$ is a smooth curve on a surface, then its unit conormal bundle has the length $2\int_Z\sqrt{1+\kappa^2}\,d\cH^1\le2(\cH^1(Z)+K_\vphi)$, so Theorem~\ref{thm:analytic} gives such a bound for eigenfunctions on real-analytic surfaces.
```

old

```latex
\bibitem[Don92]{Don92}
```

new

```latex
\bibitem[DR18]{DR18} N.~V.~Dang and G.~Rivi\`ere, \emph{Equidistribution of the conormal cycle of random nodal sets}, J. Eur. Math. Soc. \textbf{20} (2018), no.~12, 3017--3071; arXiv:1509.00228. We use the numbering of the arXiv version~v2.

\bibitem[Don92]{Don92}
```

**B3. Section 7.2, shorter.** Theorem 1.2 of Donnelly and Fefferman (1988) is stated for all eigenvalues (page 161, read as an image). The remark on eigenvalues in a bounded
interval is only a precaution, and it can be said in fewer lines.

old

```latex
(This bound is of interest for large eigenvalues. For eigenvalues in a bounded interval $[1,E_0]$ the bound $\cH^1(Z)\le C$ is elementary. There are finitely many such eigenvalues, and $N(z_0)$ is a continuous function of $z_0\in\bar D_1$ and of $\vphi$ in the unit sphere of the eigenspace. So $N(z_0)$ is bounded, and we can use the second bound in \eqref{eq:localsharp} in finitely many discs $D(z_0,r)$.)
```

new

```latex
(This bound is of interest for large eigenvalues. There are only finitely many eigenvalues in a bounded interval $[1,E_0]$. For them $N(z_0)$ is bounded by continuity and compactness, and the second bound in \eqref{eq:localsharp}, used in finitely many discs, gives $\cH^1(Z)\le C$.)
```

## C. After the gates (added at 12:57 UTC, after the final audit report and `BLIND.md`)

The auditor read the parts A, B, D, E and the last section of this file in the state of 12:39 UTC (sha256 `28f2c3c4…`). Part C is new. None of its changes is in
Section 1.2 or in Sections 2 to 8, so the two hashes of `audit/paper/part_hashes.sh` do not depend on it.

**C1. Section 1.4: credit to Zelditch (F3 (b) of the audit).** Read in the PDF of 15 August 2017 on the author's page, pages 309 and 310. (13.5) says that the geodesic curvature of
a nodal line is \(\frac12\partial_\nu\log|\nabla\varphi|^2\). Remark 13.2 says that it would be interesting to bound \(\frac12\int_\Omega\Delta\log|\nabla\varphi|^2dA\), and it points to Dong's function.

old

```latex
This explains why $v$ appears, but we do not use this formula.)
```

new

```latex
This explains why $v$ appears, but we do not use this formula. A formula of this kind, with $\log|\nabla\vphi|^2$, and its relation to Dong's function are in Zelditch's manuscript \cite[Section~13.2, (13.5) and Remark~13.2]{Zel17}.)
```

old

```latex
\end{thebibliography}
```

new

```latex
\bibitem[Zel17]{Zel17} S.~Zelditch, \emph{Eigenfunctions of the Laplacian of Riemannian manifolds}, manuscript, version of 15 August 2017, available at \url{https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf}. The book appeared as \emph{Eigenfunctions of the Laplacian on a Riemannian Manifold}, CBMS Regional Conf. Ser. in Math. \textbf{125}, Amer. Math. Soc., 2017. We have seen only the manuscript, and we use its numbering.

\end{thebibliography}
```

**C2. Section 1.3: the two older bounds in one sentence (F8 of the audit).** The first bound is on the sheet P257, which quotes an AI-generated note of 32 pages. This note is
not a file of the repository (checked on all branches), so the text says "recorded in the repository" and not "a note in the repository". The second bound is in the folder `../nodal-curvature/`.

old

```latex
An earlier note of this project had the weaker bound $K_\vphi\le\exp(C_M\sqrt E)$ on real-analytic surfaces; for the question of Bourgain and Rudnick it is superseded by Theorem~\ref{thm:analytic}.
```

new

```latex
Two weaker bounds on real-analytic surfaces, both AI-generated, are recorded in the repository that contains this paper (\url{https://github.com/paatai/bourgain-problems}): $K_\vphi\le\exp(C_M\sqrt E)$, from an earlier note, and $K_\vphi\le C_ME^{3/2}$. For the question of Bourgain and Rudnick they are superseded by Theorem~\ref{thm:analytic}.
```

**C3. Provenance (F7 of the audit).** The first and the third sentence of the new second paragraph below use the words that the auditor accepts. The comparison of the two proofs
follows the table in Section 8.6 of the audit. The first change adds Section 6 of the paper: Lemmas 16 and 17 are Lemma 7 and Proposition 8 of `../nodal-curvature/BLIND.md`, with small changes
(`CONSTRUCTOR.md`, section 12, says this; the paper did not).

old

```latex
comes from an earlier proof of the weaker bound $C_ME^{3/2}$ in the same project.
```

new

```latex
and the two lemmas in Section~\ref{sec:growth} come from the earlier proof of the weaker bound $C_ME^{3/2}$ that is mentioned in Section~\ref{subsec:known}.
```

old

```latex
\textbf{GATE: AUDIT.} A hostile audit by another AI agent is in progress. Its result will be described here.

\textbf{GATE: BLIND RECONSTRUCTION.} A blind reconstruction by other AI agents is in progress. Its result will be described here.

The paper is unrefereed and has not been checked by a human.
```

new

```latex
Another AI agent checked every step of the paper and found no gap. After this check only credits, remarks and the wording about the logarithm were changed. A further AI agent, which had seen only the statements, found a different proof of Theorem~\ref{thm:smooth}, of the bound $K_\vphi\le C_ME$ and, for harmonic functions, of Theorem~\ref{thm:local}. The two proofs differ in the local bound and in the summation over the discs. The charts, the function $F$, the use of Dong's function and the idea of Section~\ref{sec:growth} are the same. The second part of Theorem~\ref{thm:analytic} (polygons), Theorem~\ref{thm:local} with $V\ne0$ and Propositions~\ref{prop:log} and~\ref{prop:order} passed the first check only.

Theorem~\ref{thm:analytic} depends on Theorem~1.2 of Donnelly and Fefferman \cite{DF88}. The constant $C_M$ is not computed. The paper is unrefereed and has not been checked by a human.
```

## D. CONSTRUCTOR.md (not the paper)

**D1. Lemma 14, last sentence.** It says that the formula "integral plus exterior angles" is false for (1.14) if the curvature of \(M\) is positive. The auditor notes that it is
false in general, also on a flat torus. The paper has this already (Remark at the end of Section 7, with an example on the flat torus). I change the sentence together with
the corrections of the final report, so that the auditor's copy stays valid until then.

## E. Considered and not proposed

- An explicit constant on \(\mathbb R^2/\mathbb Z^2\) from the bound of Rudnick and Wigman for nodal points with given normal direction (J. Spectr. Theory 10 (2020), Theorem 1.2).
  It would need the integration over the direction and a remark on their proof, and it is not about general surfaces.
- A reference for \(|\kappa|=\frac12|\partial_\nu v|\) (Section 1.4). It is a one-line computation that the proof does not use. A formula of this kind, with
  \(\log|\nabla\varphi|^2\), is (13.5) in the manuscript of Zelditch's book on eigenfunctions (version of 15 August 2017). The auditor asks for it as a matter of credit, so it is now in the paper (C1).

## Test of the scratch copy

- A, B1 and B3 together: 18 pages, no overfull box, no undefined reference. The same with a longer Provenance (about 8 lines instead of 4).
- All pairs together: 19 pages; only 7 lines of the bibliography are on the last page. The limit is 18 pages, so B2 goes in only if I can save about 5 lines
  elsewhere without loss, or if the coordinator prefers 19 pages. (He does.)
- Final file, with part C: 19 pages, no overfull box, no undefined reference, every page looked at.

## F. After the second audit (W1 to W6 of `AUDIT-SECOND.md`, Section 6; applied at 16:38 UTC)

The texts are those of the auditor, in the state of his report of 16:40 UTC. **One place is not in his words: the beginning of W6.** The reason is given there. No theorem, constant or proof is changed.

**W1. Section 1.3, "Growth": credit for Lemma 16.** Exact text of the auditor. I read both places again before I entered it: (1.7) in arXiv:math/0402412v2, page 5, is a two-sided bound; its
left inequality is the bound that is meant here, and the text says "This result goes back to Gelfond [11] (cf. [24], [14], and [18, Theorem 3])", where [24] is Robertson (1939). Lemma 3.2.1 in
arXiv:1408.7101v2, page 11, is derived there from Theorem 1 (iii) of Robertson. The papers of Gelfond (1934) and Robertson (1939) I have not seen, and the text cites them only through these two places. The auditor opened the paper of Gelfond later; the note under his W1 says that "goes back to Gelfond" is right also for the method.

old

```latex
We need one half of this result, with other radii, and we include a proof.
```

new

```latex
We need one half of this result, with other radii, and we include a proof. The main step, the bound for the growth of a harmonic function by the number of its sign changes on a circle (Lemma~\ref{lem:carath}), is classical. It goes back to Gelfond and to Robertson; see \cite[(1.7)]{NPS05} and Lemma~3.2.1 in the arXiv version of \cite{RF15}.
```

**W2. Section 1.2, after Theorem 2: curves regarded as curves in R^k.** Text of the auditor, except for the last clause. His first version ended with "and this is of order $E$, too"; he withdrew it at 16:32 UTC,
because it is only an upper bound. His second version, "and this is at most $C_ME$ with another constant $C_M$", does not fit the paper, where $C_M$ depends only on $M$ and its metric: here the constant depends also on the
immersion. Example: \((x,y)\mapsto(\frac1n\cos nx,\frac1n\sin nx,\cos y,\sin y)\) is an isometric immersion of the torus \((\mathbb R/2\pi\mathbb Z)^2\) in \(\mathbb R^4\); for \(\varphi=\sin y\) we have \(E=1\) and \(K_\varphi=0\), but the
total curvature of \(Z\) in \(\mathbb R^4\) is \(4\pi n\). So the last clause is now "and this is at most $C'E$, where $C'$ depends also on the immersion". The auditor checked the example and took over this clause in his report (16:40 UTC).

old

```latex
The first statement is about (1.13), applied to the regular part of $Z$, and the second one covers (1.14) and (1.15).
```

new

```latex
The first statement is about (1.13), applied to the regular part of $Z$, and the second one covers (1.14) and (1.15). (If $M$ is isometrically immersed in some $\R^k$ and the curves are regarded as curves in $\R^k$, then $\|\ddot\gamma\|\le|\kappa|+C$ with a bound $C$ for the second fundamental form. So the total curvature in $\R^k$ is at most $K_\vphi+C\,\cH^1(Z)$, and this is at most $C'E$, where $C'$ depends also on the immersion.)
```

**W3. Section 1.3, "Growth": exact form of the theorem of Roy-Fortin.** Exact text of the auditor. Read again: Theorem 1 of arXiv:1408.7101v2, formula (1.3.1).

old

```latex
Roy-Fortin \cite[Theorem~1]{RF15} proved that $\cH^1(Z)$ is comparable to $\sqrt E(1+\text{this mean value})$.
```

new

```latex
Roy-Fortin \cite[Theorem~1]{RF15} proved that $c_M\sqrt E\,a\le\cH^1(Z)\le C_M\sqrt E(1+a)$, where $a$ is this mean value.
```

**W4. Section 1.3, "Growth": credit for Lemma 17.** Exact text of the auditor. Read again: formula (4) in Section 3.4 of arXiv:1908.01639; its left inequality bounds the doubling index in a disc by the
length of the nodal set in a larger disc.

old

```latex
this bound is known, too, see formula~(4) in \cite[Section~3.4]{LM19}.
```

new

```latex
this bound is known, too, see formula~(4) in \cite[Section~3.4]{LM19}. The left inequality there is a version of Lemma~\ref{lem:growth}.
```

**W5. Section 1.2, after Theorem 2: eigenspaces of dimension one.** Exact text of the auditor.

old

```latex
Since $C_M$ does not depend on the eigenfunction, the first statement covers limits of this kind, too.
```

new

```latex
Since $C_M$ does not depend on the eigenfunction, the first statement covers limits of this kind, too. (If the eigenspace is one-dimensional, then there is no such perturbation, but the second statement applies.)
```

**W6. Provenance, second paragraph, three places.** Text of the auditor (W6a in his final version of 16:37 UTC, with his optional sentence), except for the beginning of the first place. He writes "Two other AI agents checked every
step of the paper, the second one without having seen the report of the first one." After his verdict he did read this report, for his Section 9. So I use the words of the coordinator: he gave his verdict before he had read
the first report. The auditor accepted this sentence (`AUDIT-SECOND.md`, Section 10).
What I checked for the other sentences: the statement that the blind agent received is copied at the beginning of `BLIND.md`; its Theorem 3 has the bound \(C(1+N+n\log(2+n))\), which is the first inequality in (4.1). Both
auditors say that they derived the second proof and found no gap (`AUDIT.md`, Section 8.6; `AUDIT-SECOND.md`, Section 9.3).

old

```latex
Another AI agent checked every step of the paper and found no gap. After this check only credits, remarks and the wording about the logarithm were changed. A further AI agent, which had seen only the statements,
```

new

```latex
Two other AI agents checked every step of the paper. The second one gave its verdict before it had read the report of the first one. Neither of them found a gap. After the first check only credits, remarks and the wording about the logarithm were changed, and after the second check only credits, quotations and remarks. A further AI agent, which had seen only the statements, with the local bound in the form of the first inequality in \eqref{eq:localsharp},
```

old

```latex
the use of Dong's function and the idea of Section~\ref{sec:growth} are the same.
```

new

```latex
the use of Dong's function and the idea of Section~\ref{sec:growth} are the same. The two agents that checked the paper also read the second proof and found no gap in it.
```

old

```latex
and Propositions~\ref{prop:log} and~\ref{prop:order} passed the first check only.
```

new

```latex
and Propositions~\ref{prop:log} and~\ref{prop:order} passed the two checks, but they are not part of the second proof.
```
