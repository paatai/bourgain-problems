# P181: texts for the sheet and the status files (22 December 2026)

Written for the paper `papers/p181-ginzburg-landau-minimizers-modulus-jacobian.tex` and `.pdf` (it answers Open Problems 4 and 1; see also `P178/SHEET-TEXT.md`).
The wording follows the lists of allowed and forbidden sentences in `AUDIT-A.md`, `AUDIT-B.md` and `../P178/AUDIT-C.md`, and Section 5 of `LIT.md`.
The LaTeX blocks use only macros that the sheet already defines. They were compiled in a copy of the sheet.
Before the installation: check the number of pages of the paper (31 in v-install-3; it was 30 in v-install-1).

## (a) The label, in two variants

- Gates passed (audits A and B valid; Theorems B and C each reconstructed twice): `\textbf{Label: verified (passed hostile audit and blind reconstruction).}`
- Audit only: `\textbf{Label: passed hostile audit (two audits; no complete blind reconstruction yet).}`

In the second case also delete in (b), last paragraph, the sentence that begins with "The estimates (2) and (3)".

## (b) New section "Our progress"

It replaces the whole present section.

```latex
\section{Our progress}
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

Open Problem~4 has a positive answer for all boundary data in \(H^{1/2}\). Let \(G\subset\R^3\) be a bounded domain with smooth boundary; it is not needed that \(\partial G\) is simply connected. There is a constant \(C_G\), which depends only on \(G\), such that for all \(g\in H^{1/2}(\partial G;S^1)\), all \(0<\varepsilon<1\) and all minimizers \(u_\varepsilon\)
\[
\int_G\bigl|\nabla|u_\varepsilon|\bigr|^2dx+\int_GV_\varepsilon(u_\varepsilon)\,dx\le C_G\Bigl(1+\int_G|\nabla w|^2dx\Bigr),\qquad V_\varepsilon(u)=\frac{(1-|u|^2)^2}{4\varepsilon^2}.
\]
Here \(w\) is the harmonic extension of \(g\), so that \(\int_G|\nabla w|^2\) is equivalent to the square of the \(H^{1/2}\) seminorm of \(g\). In particular \(|u_\varepsilon|\) is bounded in \(H^1(G)\).

\emph{Idea of the proof.} (1) For every solution with \(|u|\le1\), not only for minimizers, \(\int_G|\nabla|u||^2\le3\int_G|\nabla w|^2+C_G\int_GV_\varepsilon(u)\). So it is enough to bound the potential energy. (2) Let \(e_\varepsilon(u)=\frac12|\nabla u|^2+V_\varepsilon(u)\) and let \(d(x)\) be the distance to \(\partial G\). Then \(\int_Ge_\varepsilon(u_\varepsilon)/\log(2+d(x)/\varepsilon)\,dx\le C_G(1+\int_G|\nabla w|^2)\). To see this, one compares \(u_\varepsilon\) in the layers \(\{d<h\}\) with averaged projections. Hardy's inequality gives a differential inequality in \(h\), and it is sufficient because its constant \(\frac6{\pi^2}+\frac38=0.983\) is smaller than one. (3) For a minimizer \(u\) in a ball \(B_R\) and \(\varepsilon\le R/2\) the potential energy in \(B_{R/2}\) is at most \(C/\log(R/\varepsilon)\) times the energy in \(B_R\), whatever the energy is. For all solutions this was known with the additional factor \(\log(2+E/\log(1/\varepsilon))\), where \(E\) is the energy (Bethuel, Orlandi and Smets 2005). (4) The estimates (2) and (3) are combined by a covering of \(G\) by balls whose radii are comparable to \(d(x)\).

\emph{What was known.} In the interior of \(G\) the bound follows from Bethuel, Orlandi and Smets (Ann. Sc. Norm. Super. Pisa 2005). In dimension two it is known for all \(g\) in \(H^{1/2}\) (Monteil, Rodiac and Van Schaftingen, Arch. Ration. Mech. Anal. 242 (2021) 875--935, Theorem 7.3), and for smooth \(g\) since 1994 (Bethuel, Brezis and H\'elein for star-shaped \(G\); Struwe removed this restriction). For \(g\) in \(H^{1/2}\) it follows from a lower bound for the energy of every map with trace \(g\) (Proposition 6.2 of the same paper). For the target \(S^1\) the authors attribute this lower bound to Sandier (J. Funct. Anal. 152 (1998) 379--403, Theorem 2; erratum, ibid. 171 (2000) 233). As far as we know, the bound up to the boundary in dimension three for general \(g\) and the estimates (2) and (3) are new. The search was limited; in particular we could not read Section 13.6 of the book of Brezis and Mironescu, ``Sobolev maps to the circle'' (2021).

\emph{Earlier partial results of this project (6 December 2026).} For phase perturbations of \(x'/|x'|\) on solids of revolution, and for data in the class \(\mathcal R_0\) with two singular points on strictly convex domains, the minimal energy is \(\pi L\log(1/\varepsilon)+O(1)\), where \(L\) is the distance between the two singular points; for \(g=x'/|x'|\) the constant term is known exactly. The new paper does not contain these expansions. The upper bounds are in substance due to Sandier (2001). On strictly convex domains and for the data described above under ``Evidence'' the lower bounds are due to him as well.

The proofs are written up in the paper ``Ginzburg--Landau minimizers with \(H^{1/2}\) boundary data: bounds for the modulus and for the Jacobian'' (31 pages, 2026, \texttt{papers/}\allowbreak\texttt{p181-ginzburg-landau-}\allowbreak\texttt{minimizers-modulus-}\allowbreak\texttt{jacobian.pdf}). It also answers Open Problem~1 (sheet of P178). They were generated by an AI system (Grok Bot using Grok Build). Two AI agents, which were asked to find errors, read the part on Open Problem~4 and found none. The estimates (2) and (3) were each proved again twice by AI agents that saw only the statement, known facts from the literature, a short list of points to check and, in one of the two cases, one sentence that outlines our proof. All these agents use the same AI model. The paper is not refereed, and no human has checked it. The earlier partial results are in the paper ``The modulus of Ginzburg--Landau minimizers with \(H^{1/2}\) boundary data: partial answers to a question of Bourgain, Brezis and Mironescu'' (22 pages, 2026).
```

## (c) New paragraph "What remains"

```latex
\paragraph{What remains}
The bound up to the boundary for general \(g\in H^{1/2}(\partial G;S^1)\) was open, as far as we know; it is proved in the section ``Our progress'' (not refereed). We do not know whether \(\int_GV_\varepsilon(u_\varepsilon)\) converges as \(\varepsilon\to0\), and we do not know the best constants.
```

## (d) Addition to "Evidence"

After the paragraph that begins with "interior bound":

```latex
Status in the literature (search of 22~December 2026): the interior bound follows from Bethuel, Orlandi and Smets (2005). In dimension two the bound is known for all \(g\in H^{1/2}\): A.~Monteil, R.~Rodiac, J.~Van Schaftingen, ``Ginzburg--Landau relaxation for harmonic maps on planar domains into a general compact vacuum manifold'', Arch. Ration. Mech. Anal. 242 (2021) 875--935, Theorem 7.3 (iii). No paper was found that answers the question up to the boundary in dimension three for general \(g\in H^{1/2}\).
```

The present remark "(ours, unaudited): ... Sandier's two theorems give a positive answer to OP 4 for his data" can be deleted. The new result contains it.

## (e) `project_status.yaml`

Gates passed: one line under `solved:`, and delete the present line of P181 under `partial:`.

```yaml
  P181: 'positive answer to Open Problem 4 of Bourgain, Brezis and Mironescu (Publ. Math. IHES 2004) for all boundary data: for every bounded domain G in R^3 with smooth boundary there is a constant C_G such that every minimizer u_eps of the Ginzburg-Landau energy with trace g in H^{1/2}(dG;S^1) satisfies int_G abs(grad abs(u_eps))^2 + (1/(4 eps^2)) int_G (1-abs(u_eps)^2)^2 <= C_G (1 + abs(g)^2_{H^{1/2}}) for all 0 < eps < 1; the interior bound was known (Bethuel, Orlandi and Smets 2005), and in dimension two the bound for all g in H^{1/2} (Monteil, Rodiac and Van Schaftingen 2021); as far as we know the bound up to the boundary in dimension three is new; 22 December 2026, AI-generated proof, passed two hostile audits by AI and blind reconstruction (the two main estimates twice each, once without a hint), not refereed, not checked by a human'
```

Audit only: the present line under `partial:` is replaced by

```yaml
  P181: 'positive answer to Open Problem 4 of Bourgain, Brezis and Mironescu (2004) for all boundary data in H^{1/2}, not yet reconstructed independently: the modulus of the minimizers is bounded in H^1(G), up to the boundary, and the potential energy is bounded, for all g and all 0 < eps < 1; the interior bound was known (Bethuel, Orlandi and Smets 2005); 22 December 2026, AI-generated proof, passed two hostile audits by AI, audit only, not refereed, not checked by a human'
```

## (f) `problems.yaml`

`status` and `status_label` stay (PARTIALLY SOLVED is the status in the literature).

```yaml
  our_progress: 'verified (passed hostile audit and blind reconstruction): positive answer for all boundary data: for every bounded domain G in R^3 with smooth boundary, all g in H^{1/2}(dG;S^1), all 0 < eps < 1 and all minimizers, the Dirichlet integral of abs(u_eps) and the potential energy are at most C_G (1 + abs(g)^2_{H^{1/2}}), up to the boundary; the interior bound was known (Bethuel, Orlandi and Smets 2005); AI-generated proof, not refereed'
```

Audit only: replace the beginning by `passed hostile audit (two audits, no blind reconstruction yet): positive answer ...`.

## (g) `recorded_results.yaml`

The date is the time of the commit.

```yaml
P181:
  date: '2026-12-22 HH:MM'
  title: H^1 bound for the modulus of Ginzburg-Landau minimizers up to the boundary, for all H^{1/2} boundary data (positive answer to BBM Open Problem 4)
  keywords: [Ginzburg-Landau energy, minimizers, vortex lines, "H^{1/2} boundary data", a priori estimates up to the boundary, potential energy, Hardy inequality, averaged projections, repulsion of vortex lines]
```

## (h) One public sentence

> For every smooth bounded domain G in R^3 there is a constant C_G such that for all g in H^{1/2}(dG;S^1) and all 0 < eps < 1 every minimizer u_eps of the Ginzburg-Landau energy with trace g satisfies int_G abs(grad abs(u_eps))^2 + (1/(4 eps^2)) int_G (1-abs(u_eps)^2)^2 <= C_G (1 + abs(g)^2_{H^{1/2}}). This answers Open Problem 4 of Bourgain, Brezis and Mironescu (2004) positively. The proof has been checked internally and has not been refereed.

Shorter: "Open Problem 4 of Bourgain, Brezis and Mironescu (2004) has a positive answer: the modulus of Ginzburg-Landau minimizers with boundary data in H^{1/2} is bounded in H^1 up to the boundary (AI-generated proof, not refereed)."

## (i) Sentences that must not be used

"for all solutions" or "for critical points"; "for all maps with energy <= M log(1/eps)"; "the minimal energy is pi L log(1/eps) + O(1)" for general g; "the logarithm in the theorem of Bethuel, Orlandi and Smets is removed" without "for minimizers"; "sharp" or "optimal constant"; "OP 4 was open until now" without "as far as we know"; "we prove a conjecture of Bethuel, Orlandi and Smets"; "the potential energy converges to (pi/2) L_G(g)"; "all four open problems of the paper are solved"; "verified by experts"; "published".
