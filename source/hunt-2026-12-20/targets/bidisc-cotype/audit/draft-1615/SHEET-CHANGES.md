# P047: replacements for the sheet and the status files (independent of the section on strips)

Written 22 December 2026, 16:15 UTC. Every old text below occurs exactly once in the present files `problems/p047-cotype-finite-cotype-d2/problem.tex`, `project_status.yaml` and `problems.yaml`.
I tested all replacements on scratch copies: the sheet has 5 pages and no overfull boxes, and both YAML files parse. I did not change the files.

S1–S3 come from Section 7 of `AUDIT.md`. S4, S5, Y1, Y2 give the credit that is explained in `NOTE-BOURGAIN-P9.md`. S6 is the new number of pages of `draft/p047-corrected-2.pdf`.

## S1 (Correction 6 of the audit)

Old:

```latex
Bourgain gives another proof in the paper of this sheet (Section~2, Corollary~4, pp.~282--283: the \(\ell^1\)-multipliers of \(A(D^2)\) are the square summable systems), and an extension (Proposition~7, p.~284,
```

New:

```latex
Bourgain presents this theorem in the paper of this sheet (Section~2, Corollary~4, pp.~282--283: the \(\ell^1\)-multipliers of \(A(D^2)\) are the square summable systems; the inequality on which the proof is based is derived in Section~4), and he gives an extension (Proposition~7, p.~284,
```

## S2 (Suggestion 6 of the audit)

Old:

```latex
The question on cotype 2 corresponds to \(p=1\).
```

New:

```latex
The analogous statement for \(p=1\) would imply that \(A(D^2)^*\) has cotype 2; it is open.
```

## S3 (Suggestion 7 of the audit)

Old:

```latex
with respect to the signs and \(y\), with a constant of order \(1/(1-q)\). This half of the scheme is due to Bourgain.
```

New:

```latex
with respect to the signs and \(y\). This half of the scheme is due to Bourgain; the paper shows that the constant is of order \(1/(1-q)\).
```

## S4 (new credit, paragraph "Credit")

Old:

```latex
one for each \(m\ge0\) (Bourgain, 1984 and 1985); see ``Evidence''.
```

New:

```latex
one for each \(m\ge0\) (Bourgain, 1984 and 1985). With an additional factor \(C_\kappa n^\kappa\), where \(n\) is the number of tensors and \(\kappa>0\) is arbitrary, it follows from an inequality of Bourgain (1985). See ``Evidence''.
```

## S5 (new credit, last item but one of the list of sources)

Old:

```latex
This contains the cotype 2 inequality, with the maximum over the signs, for the elementary tensors \(e^{-imx}\otimes b_m\) with arbitrary \(b_m\).
```

New:

```latex
This contains the cotype 2 inequality, with the maximum over the signs, for the elementary tensors \(e^{-imx}\otimes b_m\) with arbitrary \(b_m\).
\item \emph{Product measures.} Proposition~9 (p.~285) of the paper of this sheet is an interpolation inequality for the twofold Riesz projection and product measures. Suppose that \(f_j\) is given by integration against \(F_j\) with \(|F_j(x,y)|\le K\,\|f_j\|\,u(x)V(y)\), where the probability densities \(u\) and \(V\) do not depend on \(j\). Then Proposition~9 implies the cotype 2 inequality for \(f_1,\dots,f_n\) with a constant \(C_\kappa K^\kappa\) for every \(\kappa>0\). (This is not stated there; the short argument is in Section~1.5 of the paper cited in ``Our progress''.) For \(n\) elementary tensors one gets the constant \(C_\kappa n^\kappa\), and hence the cotype \(q\) inequality for elementary tensors for every \(q>2\).
```

## S6 (number of pages)

Old:

```latex
(17 pages, 2026,
```

New:

```latex
(18 pages, 2026,
```

## Y1 (project_status.yaml)

Old:

```yaml
and for the tensors e^(-imx) (x) b_m (Bourgain, 1984 and 1985); 22 December 2026,
```

New:

```yaml
and for the tensors e^(-imx) (x) b_m (Bourgain, 1984 and 1985); with an additional factor C_kappa n^kappa for n tensors, kappa > 0, it follows from an inequality of Bourgain (1985); 22 December 2026,
```

## Y2 (problems.yaml)

Old:

```yaml
1981) and for the tensors e^{-imx}⊗b_m (Bourgain, 1984 and 1985)'
```

New:

```yaml
1981) and for the tensors e^{-imx}⊗b_m (Bourgain, 1984 and 1985). With an additional factor C_κ n^κ
    for n tensors, κ > 0, it follows from an inequality of Bourgain (1985)'
```
