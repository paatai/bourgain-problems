# P191: texts for the sheet and the status files after the second note (22 December 2026)

Curated by Paata Ivanisvili

Status: ENTERED. The coordinator entered part (a) at 18:42 UTC and parts (b) and (c) at 19:24 UTC. Checked by the author at 19:46 and
19:55 UTC: all eleven texts of part (b) are on the sheet, each exactly once, and the texts of part (c) are in `README.md`,
`problems.yaml` and `project_status.yaml`. Part (e) is new and is NOT to be entered now.

Written by an AI worker (Grok Build), 22 December 2026

The second note: `papers/p191-stability-small-data-affine-nonlinearity.tex` and `.pdf`, 13 pages, "All small analytic data are stable beyond
every power of 1/eps only for affine nonlinearities". It proves Theorem 5 below.

**What was checked by whom.** The proof was audited line by line in the longer version `next/frozen/CONSTRUCTOR-frozen-1528.md` (`next/AUDIT.md`: valid with
minor fixes, no gap). All parts were proved a second time by another AI agent that saw the statement and a hint of one sentence
(`next/BLIND-B.md`). The auditor then compared the shorter text of the note with the audited version and read it line by line
(`next/AUDIT.md`, section 8, 19:13 UTC: valid with minor fixes, no error in the proof). The final note contains his corrections: tex
sha256 38627069447c404899fea6fa4257908a41cd50f4be81eb8d660efb3b96b7b5ef, 13 pages.

The coordinator entered the sentence of part (a) at 18:42 UTC. The changes of part (b) were then tested again in a copy of this new sheet
(`problems/p191-bourgain-s-optimal-nekhoroshev-type-stability-ti/problem.tex`, sha256 4f6f2fc2...) and compiled: every old text occurs
exactly once, no warnings, no overfull boxes. The sheet has 4 pages now, and 5 pages with (b).

## (a) The sentence with "is necessary" (entered on the sheet, 18:42 UTC)

It stands on the sheet in the paragraph "In which sense this answers the item".

Old:

```latex
A condition like \(\varphi''(0)\ne0\) is necessary, because the cubic equation on the circle is integrable (see ``What remains'').
```

New, if Theorem 5 is not yet on the sheet:

```latex
Some condition that excludes the cubic equation is necessary, because this equation is integrable (see ``What remains'').
```

New, if Theorem 5 is on the sheet: number 7 in part (b).

## (b) Theorem 5 on the sheet

Every old text occurs exactly once. The label line of the section stays as it is ("Theorem 4 below passed only the audit"), because
Theorem 5 has passed both the audit and the blind reconstruction. The text of number 4 is `next/audit/sheet_sentence.tex` with two changes:
"(audit and blind reconstruction by other AI agents)" instead of "(audit only, no blind reconstruction)", and "for the defocusing cubic
equation and s = 1" in (iii), because Maspero's weights are (1+|n|)^sigma e^(a|n|).

**1.** Old:

```latex
On (3): for the NLS on the circle with \(\varphi''(0)\ne0\) the answer is no in Gevrey and analytic norms, see ``Our progress''.
```

New:

```latex
On (3): for the NLS on the circle with a local nonlinearity \(\varphi\) that is not affine the answer is no in Gevrey and analytic norms, see ``Our progress''.
```

**2.** Old:

```latex
with a local nonlinearity \(\varphi\), \(\varphi''(0)\ne0\), if the solution is measured in the Gevrey or analytic norm of the datum.
```

New:

```latex
with a local nonlinearity \(\varphi\) that is not affine, if the solution is measured in the Gevrey or analytic norm of the datum.
```

**3.** Old:

```latex
where \(\varphi\) is real analytic near \(0\) and \(\varphi''(0)\ne0\), for example the cubic--quintic equation.
```

New:

```latex
where \(\varphi\) is real analytic near \(0\). In Theorems~1 to~4 let \(\varphi''(0)\ne0\), for example the cubic--quintic equation.
```

**4.** Insert after Theorem 4, that is after `For \(p=1\) Theorems~2 and~4 show a sharp change at the exponent \(4\).`, a blank line and the text

```latex
\emph{Theorem 5} (audit and blind reconstruction by other AI agents). For periodic data the condition \(\varphi''(0)\ne0\) can be removed. Let \(\varphi\) be real analytic near \(0\) and not affine, and let \(q\) be the least \(j\ge2\) with \(\varphi^{(j)}(0)\ne0\). (i) For \(p=1\) and every \(A>1\) there is \(c>0\) such that for all small \(\varepsilon\) all \(u_0\) with \(\|u_0\|_{a,s,1}\le\varepsilon\) satisfy \(\|u(t)\|_{a,s,1}\le A\varepsilon\) for \(|t|\le c\,\varepsilon^{-2q}\). (ii) For all \(0<a'<a\), \(B>0\), \(\delta>0\) and all small \(\varepsilon>0\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,p}\le\varepsilon\) whose solution satisfies \(\|u(t)\|_{a',s,p}\ge\varepsilon^{-B}\) for some \(0<t\le\varepsilon^{-2q-\delta}\). (iii) If \(\varphi\) is affine (the linear or the cubic equation), then for \(p=1\) all small data are stable for all times; for the defocusing cubic equation and \(s=1\) this is Corollary~1.3 of Maspero. So for \(p=1\) all small data are stable for longer than every power of \(1/\varepsilon\) if and only if \(\varphi\) is affine near \(0\). The proof uses the Birkhoff coordinates of the cubic equation (A.~Maspero, Nonlinearity 31 (2018), 1981--2030, Theorems~1.1 and~1.2) as a black box. Part~(i) is an easy consequence of Maspero's theorem, and for \(\varphi'(0)=0\) growth by a fixed factor is an easy variant of the mechanism of Gr\'ebert and Thomann.
```

**5.** Old:

```latex
Let \(\varphi'(0)\ne0\) and \(\varphi''(0)\ne0\). By the theorem of Liu and Xiang
```

New:

```latex
Let \(\varphi'(0)\ne0\), and let \(\varphi\) be not affine. By the theorem of Liu and Xiang
```

**6.** Old:

```latex
By Theorem~1, ``most'' cannot be replaced by ``all'' here.
```

New:

```latex
By Theorems~1 and~5, ``most'' cannot be replaced by ``all'' here.
```

**7.** Old:

```latex
Some condition that excludes the cubic equation is necessary, because this equation is integrable (see ``What remains'').
```

New:

```latex
The condition that \(\varphi\) is not affine is necessary, because the cubic equation on the circle is integrable (see ``What remains'').
```

**8.** Old:

```latex
For Theorem~4 we use chains of such resonances with common low modes.
```

New:

```latex
For Theorem~4 we use chains of such resonances with common low modes. For Theorem~5 we first pass to the Birkhoff coordinates of the cubic equation, in which the cubic part of the equation gives only frequencies, and we tune the amplitudes of the low modes in these coordinates.
```

**9.** Old:

```latex
The case that \(\varphi''(0)=0\) and \(\varphi\) is not affine. Nonlocal equations
```

New:

```latex
Odd and even data, if \(\varphi''(0)=0\) and \(\varphi\) is not affine. Nonlocal equations
```

**10.** Old:

```latex
{\sloppy The proofs are written up in the paper
```

New:

```latex
{\sloppy The proofs of Theorems~1 to~4 are written up in the paper
```

**11.** Old:

```latex
The paper is not refereed, and no human has checked the proof.\par}
```

New:

```latex
Theorem~5 is proved in the note ``All small analytic data are stable beyond every power of \(1/\varepsilon\) only for affine nonlinearities'' (13 pages, 2026, \texttt{papers/}\allowbreak\texttt{p191-stability-small-data-}\allowbreak\texttt{affine-nonlinearity.pdf}), which was generated by the same AI system. One AI agent audited a longer version of this proof and found no gap. Another AI agent, which saw only the statement and a hint of one sentence, found a complete proof of its own. The paper and the note are not refereed, and no human has checked the proofs.\par}
```

## (c) Status files and README

The title, the keywords and the disk (half) can stay.

**README** (`our_progress` in problems.yaml): insert after the sentence that ends with "even if the solution is measured in a narrower strip,
however narrow.":

```text
For periodic data the condition on the second derivative can be removed (second note, passed hostile audit and blind reconstruction): if phi is real analytic near 0 and not affine, and q is the least j >= 2 with nonzero j-th derivative at 0, then the stronger form holds with eps^(-2q-delta) in place of eps^(-4-delta), and for the l^1 norms all small data are stable up to the time c eps^(-2q). So for the l^1 norms all small data are stable for longer than every power of 1/eps if and only if phi is affine near 0.
```

**`project_status.yaml`**: insert after "even if the solution is measured in a narrower strip;":

```text
 for periodic data the condition on the second derivative can be removed: if phi is not affine near 0 and q is the least j >= 2 with nonzero j-th derivative at 0, the stronger form holds with eps^(-2q-delta), and for the l^1 norms all small data are stable for longer than every power of 1/eps if and only if phi is affine near 0 (second note, passed hostile audit and blind reconstruction);
```

This text contains no apostrophe, so it can stand inside the YAML single quotes. Please do not write phi''(0) there.

## (d) Sentences that should not be used

- "P191 is solved"; "Bourgain's conjecture is decided"; "Bourgain's time is optimal" or "is not optimal".
- "Stable if and only if integrable" without "all small data" and without the norm.
- "Small solutions of non-affine equations are unstable" without "some".
- "The optimal time is eps^(-2q)" if phi'(0) is not 0. There the upper bound is eps^(-2q-delta) for every delta > 0.
- Theorem 5 for Dirichlet or Neumann conditions if q >= 3. This is not proved.
- Anything about Sobolev norms, blow-up, growth in L^infinity or H^1, or an energy cascade.
- "New: stability up to eps^(-2q)" or "new: growth for phi'(0) = 0". Both are easy consequences of known work (Maspero; Grebert and Thomann).
- "A condition like phi''(0) != 0 is necessary".

## (e) Only if `next/SYMMETRIC.md` passes an audit: odd and even data

`next/SYMMETRIC.md` contains a proof of (B2) and (B3) for odd data and for even data (Dirichlet and Neumann conditions), for every q >= 2.
Nobody except its author has checked it, and it is not in the note. Until it has passed an audit, the sheet must stay as it is. After that
two texts change. The statement who checked it, and where the proof is printed, must then be added too.

**1.** Old:

```latex
For periodic data the condition \(\varphi''(0)\ne0\) can be removed.
```

New:

```latex
The condition \(\varphi''(0)\ne0\) can be removed, for periodic data and also for odd data and for even data (Dirichlet and Neumann conditions).
```

**2.** Old:

```latex
Odd and even data, if \(\varphi''(0)=0\) and \(\varphi\) is not affine. Nonlocal equations
```

New:

```latex
Nonlocal equations
```
