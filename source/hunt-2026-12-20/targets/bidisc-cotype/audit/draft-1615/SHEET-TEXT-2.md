# P047: additions for the sheet and the status files if the paper with the section on strips is published

Written 22 December 2026. **Do not use this file before the audit of the section on strips has ended with a positive verdict and the version with 26 pages is in `papers/`.**

First enter `draft/SHEET-CHANGES.md` (credit to Bourgain 1985, Proposition 9, and the corrections of the audit), then the replacements below. Every old text then occurs exactly once.
Tested on scratch copies of the present files: the sheet has 5 pages and no overfull boxes; both YAML files parse. `recorded_results.yaml`, the title and the keywords need no change.

What the addition says, limits first: it does not answer either question of Bourgain. It concerns a special class of functionals (carried by one strip), and for this class the constant does not depend on the width of the strip.

Label: the label of the whole entry stays "audited, not independently reconstructed". The part on strips was audited separately.

## Z1 (section "Our progress", new paragraph directly before "Idea of the proof")

Old:

```latex
The analogous statement for \(p=1\) would imply that \(A(D^2)^*\) has cotype 2; it is open.

\emph{Idea of the proof.}
```

New:

```latex
The analogous statement for \(p=1\) would imply that \(A(D^2)^*\) has cotype 2; it is open.

\emph{Strips.} The following statement concerns a special class of functionals of unbounded rank. It answers neither question: a strip has only one scale, and we do not know what happens for couplings of \(x\) and \(y\) on many scales. Let \(0<\delta\le1\), and let every \(f_j\) be given by integration against a function \(F_j\) that vanishes outside the strip \(|e^{ix}-e^{iy}|<\delta\) and satisfies \(|F_j|\le K\,\|f_j\|/\delta\). Then the cotype 2 inequality holds for \(f_1,\dots,f_n\) with the constant \(C\,(1+\log K)\), which does not depend on \(\delta\), whereas (2) gives only \(C\,(1+\log K+\log\frac1\delta)\). The same holds if \(e^{iy}\) is replaced by \(e^{-iy}\), or by \(b(e^{iy})\) or its complex conjugate for an inner function \(b\) with \(b(0)=0\).

\emph{Idea of the proof.}
```

## Z2 (the same section, paragraph "Idea of the proof", after "gives the logarithm.")

Old:

```latex
The choice \(1-q\approx1/(1+\log k)\) gives the logarithm. References:
```

New:

```latex
The choice \(1-q\approx1/(1+\log k)\) gives the logarithm. For strips the weight in \(y\) changes with \(x\), and the projection in \(x\) is used only on the scales below \(\delta\), where its kernel decays faster; the scales above \(\delta\) are treated separately. References:
```

## Z3 (the same section, paragraph "Novelty")

Old:

```latex
and (1), (2), (3) are new.
```

New:

```latex
and (1), (2), (3) are new. We did not find the statement on strips in the literature either.
```

## Z4 (the same section, last paragraph, number of pages; replaces S6)

Old:

```latex
(18 pages, 2026,
```

New:

```latex
(26 pages, 2026,
```

## Z5 (the same section, last paragraph)

Old:

```latex
(one attempt was stopped by the platform before it gave a result). The paper is not refereed,
```

New:

```latex
(one attempt was stopped by the platform before it gave a result). The part on strips (Section~7 of the paper) was added later; it was audited separately, and there is no independent reconstruction of it. The paper is not refereed,
```

## W1 (project_status.yaml)

Old:

```yaml
it follows from an inequality of Bourgain (1985); 22 December 2026,
```

New:

```yaml
it follows from an inequality of Bourgain (1985). For the special class of functionals given by functions F_j that vanish outside the strip |x-y| < delta and satisfy |F_j| <= K ||f_j||/delta the cotype 2 inequality holds with the constant C(1+log K), which does not depend on delta (added later, audited separately); 22 December 2026,
```

## W2 (problems.yaml)

Old:

```yaml
C_κ n^κ
    for n tensors, κ > 0, it follows from an inequality of Bourgain (1985)'
```

New:

```yaml
C_κ n^κ
    for n tensors, κ > 0, it follows from an inequality of Bourgain (1985). For the special class of functionals
    given by functions F_j that vanish outside the strip |x-y| < δ and satisfy |F_j| ≤ K‖f_j‖/δ the cotype 2
    inequality holds with the constant C(1+log K), which does not depend on δ (added later, audited separately)'
```
