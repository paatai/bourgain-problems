# P047: replacements for the sheet and the status files that belong to the version of the paper with the section on strips

Written 22 December 2026. **Status: entered by the coordinator on 22 December 2026, 18:25 UTC, together with the paper of 27 pages (`draft/p047-v2-final.tex`). Do not enter it again.**

After the comparison (AUDIT-CONSTRUCTOR-2.md, Section 13.5) W2 was changed and W3 was added, because the script for the README replaces "|" by "/". W1 is given as it was entered, also with abs(...). The file that the auditor compared is `audit/final-1750/SHEET-TEXT-2.md`.

Base: the files as they were installed before 18:25 UTC (paper with 18 pages; S1-S6, Y1, Y2 of `draft/SHEET-CHANGES.md` are entered). Every old text below occurred exactly once in its file. Z1-Z8 are for `problems/p047-cotype-finite-cotype-d2/problem.tex`, W1 is for `project_status.yaml`, W2 is for `problems.yaml`, W3 is for `scripts/target_pages.py`. The replacements do not overlap, so the order does not matter.
Tested on scratch copies: the sheet has 5 pages and no overfull boxes; both YAML files parse. `recorded_results.yaml`, the title and the keywords need no change. `README.md` repeats the texts of the two YAML files and was generated again.

What the addition says, limits first: it does not answer either question of Bourgain. It concerns a special class of functionals (all carried by one strip), and for this class the constant does not depend on the width of the strip.

Label of the whole entry, also for the strips: "audited, not independently reconstructed".

Z6-Z8 and the year in W1, W2 correct the credit for the inequality with the factor C_kappa n^kappa: the first source, with proof, is Bourgain, Trans. Amer. Math. Soc. 286 (1984), Proposition 4.4. They are correct independently of the section on strips.

## Z1 (problem.tex, section "Our progress", new paragraph directly before "Idea of the proof")

Old:

```latex
The analogous statement for \(p=1\) would imply that \(A(D^2)^*\) has cotype 2; it is open.

\emph{Idea of the proof.}
```

New:

```latex
The analogous statement for \(p=1\) would imply that \(A(D^2)^*\) has cotype 2; it is open.

\emph{Strips.} The following statement concerns only a special class of functionals: a strip has one scale, and we do not know what happens for couplings of \(x\) and \(y\) on many scales. Let \(0<\delta\le1\) and \(K\ge1\). If functionals \(f_1,\dots,f_n\) on \(A(D^2)\) are given by integration against functions \(F_j\) that all vanish outside the strip \(|e^{ix}-e^{iy}|<\delta\) (or all outside the strip \(|e^{ix}-e^{-iy}|<\delta\)) and satisfy \(|F_j|\le K\,\|f_j\|/\delta\), then \((\sum\|f_j\|^2)^{1/2}\le C\,(1+\log K)\,\E\|\sum\varepsilon_jf_j\|\) in \(A(D^2)^*\), where \(\E\) is the mean over all signs \(\varepsilon_j=\pm1\) and \(C\) is an absolute constant that does not depend on \(\delta\) or \(n\); both questions of Bourgain (cotype 2 and finite cotype of \(A(D^2)^*\)) stay open. The same holds with \(b(e^{iy})\) or its complex conjugate in place of \(e^{iy}\), where \(b\) is an inner function with \(b(0)=0\). For such functionals (2) gives only the constant \(C\,(1+\log K+\log\frac1\delta)\).

\emph{Idea of the proof.}
```

## Z2 (problem.tex, the same section, paragraph "Idea of the proof")

Old:

```latex
The choice \(1-q\approx1/(1+\log k)\) gives the logarithm. References:
```

New:

```latex
The choice \(1-q\approx1/(1+\log k)\) gives the logarithm. For strips the weight in \(y\) changes with \(x\), and the projection in \(x\) is used only on the scales below \(\delta\), where its kernel decays faster; the scales above \(\delta\) are treated separately. References:
```

## Z3 (problem.tex, the same section, paragraph "Novelty")

Old:

```latex
and (1), (2), (3) are new.
```

New:

```latex
and (1), (2), (3) are new. We did not find the statement on strips in the literature that we could access.
```

## Z4 (problem.tex, the same section, last paragraph, number of pages; the installed paper has 18 pages)

Old:

```latex
(18 pages, 2026,
```

New:

```latex
(27 pages, 2026,
```

## Z5 (problem.tex, the same section, last paragraph)

Old:

```latex
(one attempt was stopped by the platform before it gave a result). The paper is not refereed,
```

New:

```latex
(one attempt was stopped by the platform before it gave a result). The part on strips (Section~7 of the paper) was added later. The same worker audited it separately and found no gap in the proofs; it has not been independently reconstructed either. The paper is not refereed,
```

## Z6 (problem.tex, the same section, paragraph "Credit"; first source, D6 of the audit)

Old:

```latex
it follows from an inequality of Bourgain (1985). See ``Evidence''.
```

New:

```latex
it follows from an inequality of Bourgain (1984). See ``Evidence''.
```

## Z7 (problem.tex, "Evidence", item "Product measures"; first source, D6 of the audit)

Old:

```latex
is an interpolation inequality for the twofold Riesz projection and product measures.
```

New:

```latex
is an interpolation inequality for product measures, with a projection that replaces the twofold Riesz projection (with proof: Proposition~4.4, pp.~327--328, of his paper in Trans.\ Amer.\ Math.\ Soc.\ 286 (1984)).
```

## Z8 (problem.tex, the same item)

Old:

```latex
(This is not stated there; the short argument is in
```

New:

```latex
(This is not stated in these two papers; the short argument is in
```

## W1 (project_status.yaml)

Old:

```yaml
it follows from an inequality of Bourgain (1985); 22 December 2026,
```

New:

```yaml
it follows from an inequality of Bourgain (1984). For the special class of functionals given by functions F_j that all vanish outside the strip abs(x-y) < delta and satisfy abs(F_j) <= K ||f_j||/delta the cotype 2 inequality holds with the constant C(1+log K), which does not depend on delta (added later, audited separately); 22 December 2026,
```

## W2 (problems.yaml)

Old:

```yaml
    for n tensors, κ > 0, it follows from an inequality of Bourgain (1985)'
```

New:

```yaml
    for n tensors, κ > 0, it follows from an inequality of Bourgain (1984). For the special class of functionals
    given by functions F_j that all vanish outside the strip abs(x-y) < δ and satisfy abs(F_j) ≤ K‖f_j‖/δ the cotype 2
    inequality holds with the constant C(1+log K), which does not depend on δ (added later, audited separately)'
```

## W3 (scripts/target_pages.py)

Old:

```python
(Bourgain, 1984 and 1985)",
```

New:

```python
(Bourgain, 1984 and 1985). With an additional factor C_κ n^κ for n tensors, κ > 0, it follows from an inequality of Bourgain (1984). For the special class of functionals given by functions F_j that all vanish outside the strip abs(x-y) < δ and satisfy abs(F_j) ≤ K‖f_j‖/δ the cotype 2 inequality holds with the constant C(1+log K), which does not depend on δ (added later, audited separately)",
```
