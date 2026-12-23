# Paper 2 (all dimensions): texts for the sheets and the README (22 December 2026; state: final version v4 of the paper)

For `papers/p181-ginzburg-landau-minimizers-all-dimensions.tex` and `.pdf`. **Only for the case that all gates of paper 2 are passed.**
Both LaTeX blocks use only macros of the sheets. They were compiled in copies of the two present sheets without errors: 7 printed lines (P181), 4 printed lines (P178). With the new paragraph the sheet of P181 has 4 pages (now 3; the last page then has 5 lines); the sheet of P178 keeps 3 pages.
Final version of the paper: 26 pages.

- `.tex`: sha256 a242d83e5585fe9ceb1139046f406b261e3c73b17f24df39c37f3bbe0e7079f4
- `.pdf`: sha256 592dfc9a0827d1434bc8bd0ac9f543cf6359d1d748584ac830514f1b7545f863
- Files before the installation: `versions/v4.tex` and `versions/v4.pdf` in the build directory. Files after it: `papers/p181-ginzburg-landau-minimizers-all-dimensions.tex` and `.pdf`.

## (a) Sheet of P181, section "Our progress"

New paragraph directly before "The proofs are written up in the paper". The label of the section stays as it is.

```latex
\emph{Every dimension.} In bounded smooth domains \(G\subset\R^N\), \(N\ge2\), the integrals over \(G\) of \(V_\varepsilon(u_\varepsilon)\), \(|\nabla|u_\varepsilon||^2\), \(|Ju_\varepsilon|\) and, for every \(\alpha>0\), \((1-|u_\varepsilon|^2)^\alpha|\nabla u_\varepsilon|^2\) are at most \(C(1+\int_G|\nabla w|^2)\) for all minimizers and all \(0<\varepsilon<1\), where \(C\) depends only on \(G\) and \(\alpha\). For fixed \(g\), \(|u_\varepsilon|\to1\) in \(H^1(G)\) if and only if the minimal energy is \(o(\log(1/\varepsilon))\). For \(N=2\) and fixed \(g\) most of these bounds were known. Second paper (26 pages, 2026, \texttt{papers/}\allowbreak\texttt{p181-ginzburg-landau-}\allowbreak\texttt{minimizers-all-}\allowbreak\texttt{dimensions.pdf}), AI-generated, not refereed; read by AI referees; the main estimates were proved again by AI agents from their statements, one with a hint.
```

## (b) Sheet of P178, section "Our progress"

New paragraph directly before "The proofs are written up in the paper".

```latex
\emph{Every dimension.} For minimizers in bounded smooth domains \(G\subset\R^N\), \(N\ge2\), the bound holds as well, and for fixed \(g\) and \(\varepsilon\to0\) the integral of \(|Ju_\varepsilon|\) is comparable with the potential energy, up to \(o(1)\) (second paper, see the sheet of P181; AI-generated, not refereed). For \(N=2\) and smooth \(g\) the bound is due to Comte and Mironescu.
```

## (c) README, one line for each text (append to the present text, before "[paper (PDF)]")

P181: `; second paper (audited by AI, not refereed): the same bounds for minimizers in every dimension N >= 2, also for the integrals of (1-abs(u_eps)^2)^alpha abs(grad u_eps)^2, alpha > 0 (for N = 2 and fixed g mostly known) [second paper (PDF)](papers/p181-ginzburg-landau-minimizers-all-dimensions.pdf)`

P178: `; second paper (audited by AI, not refereed): the bound for minimizers in every dimension N >= 2 (for N = 2 and smooth g due to Comte and Mironescu) [second paper (PDF)](papers/p181-ginzburg-landau-minimizers-all-dimensions.pdf)`

## (d) What the label may cover

"verified (passed hostile audit and blind reconstruction)" may be used for Theorem 1 and for Theorem 2 with N = 3 and simply connected boundary. The interior estimates were reconstructed with one sentence of hint, the bound at the boundary and Theorem 2 for N = 3 without a hint. Theorem 1 follows from the two estimates by a covering (Sections 8.1, 8.2); for N other than 3 this short step was only audited.
For Theorem 2 (c), (d) with N other than 3 or general G, for the Jacobian as fourth quantity in (b) and for Proposition 8.4 the right label is "passed hostile audit" (see ADDENDA.md, E14). The texts above are written so that they do not claim more.

## (e) Not to be used

"Open Problems 1 and 4 were open in every dimension"; "new in dimension 2" (there only the uniform dependence on g is new, as far as we know); anything on lim of the potential for N >= 3 or on lim of the Jacobian integral; the limit of the potential for N = 2 as a new result (known for smooth g and star-shaped G, Lefter-Radulescu 1996); Theorem 2 (a) for the potential in the interior as new (Pigati-Stern 2023, Theorem 1.1); statements with L_G(g) for N other than 3 or for a boundary that is not simply connected; "for all solutions"; "proves (or disproves) the conjecture of Bethuel, Orlandi and Smets".
