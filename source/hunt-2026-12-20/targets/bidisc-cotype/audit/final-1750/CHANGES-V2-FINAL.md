# Final form of version 2 of the paper: list of changes for the comparison

22 December 2026. The comparison is requested by the coordinator (instruction of 16:36 UTC), until 18:30 UTC.

| file | sha256 |
|---|---|
| `draft/p047-v2-final.tex` | `584f2c16dc6ae027885422505d4fe767d5386dd84de9a82f18ea76e814fdd686` |
| `draft/p047-v2-final.pdf` | `5943ec5fd6dab56c03fb394f352b465e67841b62d8da3fbf26665146346685c3` |
| `SHEET-TEXT-2.md` | `2ed0c75bda69a4f79d95309761380cb55a4d1f4aae1b6ee53bf8fb29f95ade2f` |

Base: `draft/p047-v2.tex` (`022b565f…`, 26 pages), which you compared in Section 9 of your report. The final form has 27 pages.
Report used: `AUDIT-CONSTRUCTOR-2.md`, `10384c16…` (= `audit/AUDIT-CONSTRUCTOR-2-frozen-1640.md`).
All changes against `draft/p047-v2.tex` are listed here. The changes of that file against the installed paper (`9083c297…`) are listed in `CHANGES.md`.

## 1. Entered word for word

D1, D2, D3, D4, D5, D6 (a)-(d), D7. A script reads the old and the new texts from Section 9 of the report; every old text occurred exactly once.

## 2. Own changes

### E1. Abstract (all functionals have the same strip, as in Corollary 4.1)

Old:

```latex
represented by functions which vanish outside the strip $|x-y|<\delta$, or outside $|x+y|<\delta$, and are bounded by
```

New:

```latex
represented by functions which all vanish outside the strip $|x-y|<\delta$, or all outside $|x+y|<\delta$, and are bounded by
```

### E2. Section 1.5 (wording of Section 10 of the report)

Old:

```latex
We did not find Theorem~\ref{thm:local} and Corollary~\ref{cor:strips} in these sources either.
```

New:

```latex
We did not find Theorem~\ref{thm:local} and Corollary~\ref{cor:strips} in the literature that we could access.
```

### E3. Section 7, first paragraph, before D2 (the second change of the method, Section 8, No. 1 of the report)

Old:

```latex
In this section we use a weight that changes with $x$.
```

New:

```latex
In this section we use a weight that changes with $x$, and a projection in $x$ whose kernel decays faster.
```

### E4. Section 7.5: the stronger form of Proposition 8 (your Section 6, item 1)

Section 7.5 is new from its first sentence to the end of the section. **Please check this text line by line; it is the only new proof.** The first statement (Psi = 1) is the old one. Added:

* Second statement: `|Psi| >= 1`, `int |Psi| <= A` imply `int ||(R F)(x,.)||_E dx >= c_A log(1/delta)`. The proof is your sketch with these details:
  * `||phi_x - V_N phi_x||_inf <= sum_{l>N/2} (l+1) rho^l <= C`, because the Taylor coefficients of `Psi^{-1/2}` have absolute value at most 1.
  * `P_rho * |phi| <= 3|phi|` with a proof (triangle inequality, `P_rho = (1-rho^2)|phi|^2`, Cauchy-Schwarz inequality).
  * For large delta the bound `>= ||f||_* = 1` is used. It needs that `R F` represents `f`; `Psi^{1/2}` is only in `H^2` here, so this is said explicitly and not quoted from Section 4.2.
* The first statement is now a special case (A = 1); its separate proof is gone.
* The remark on finite rank is replaced by a simpler one. The functional is `f(g) = sum_{0<=k<=N} rho^k ghat(k,N-k)`, so it has rank at most `N+1`. With `N = ceil(delta^{-2})` we have `log(N+1) <= C log(1/delta)`, and the truncation at `k_0` is not needed.
* New last sentence: the proposition concerns only the method, and we do not know whether the logarithm in Corollary 1.2 is needed.
* Not used: the remark on the indicator of the strip (numerical), and item 2 of your Section 6.

Numerical sanity check (not a proof): the identity (7.21) for random outer functions, delta = 1/2, 1/4, 1/8: relative error at most 6e-15. `P_rho * |phi| / |phi|` is at most 1.3 for delta = 1/2, ..., 1/32.

### E5. Provenance

Old:

```latex
Section~\ref{sec:strips} was added later. It was audited separately, and there is no independent reconstruction of it. The other proofs have not been independently reconstructed either;
```

New:

```latex
Section~\ref{sec:strips} was added later. The same AI worker audited it separately, step by step, in an earlier version, and found no gap in the proofs. This second audit led to corrections of two explanations, and the second part of Proposition~\ref{prop:loss} comes from it. There is no independent reconstruction of Section~\ref{sec:strips}. The other proofs have not been independently reconstructed either;
```

## 3. Sheet and status files (`SHEET-TEXT-2.md`), compared with `audit/draft-1615/SHEET-TEXT-2.md`

Base is now the installed sheet (S1-S6, Y1, Y2 entered). Every old text occurs exactly once in the installed files.

* Z1: your public sentence of Section 11 word for word (as LaTeX). Before it one sentence with the limits; after it the case of `b` and the comparison with (2).
* Z2: not changed. Z3: wording of Section 10. Z4: 27 pages. Z5: agrees with the Provenance.
* Z6, Z7: D6 (e), word for word. Z8: "(This is not stated there;" becomes "(This is not stated in these two papers;", because Z7 adds a second paper.
* W1, W2: (1984); "that all vanish outside the strip".

## 4. The second proof of Corollary 4.1 (`audit/STRIPS-SECOND-PROOF.md`, `de967a3e…`)

I checked (S1)-(S7) completely and found no gap. The paper keeps the present proof. The second proof is not mentioned in the paper.
