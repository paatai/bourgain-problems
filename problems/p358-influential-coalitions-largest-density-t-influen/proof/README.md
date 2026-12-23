# Small coalitions and projections of subsets of the Boolean cube

[Manuscript](paper/P358-Small-Coalitions.pdf) · [LaTeX source](paper/Coalitions.tex) · [Main theorems](Lean/P358.lean) · [Quantitative extension](Lean/RateWideTheorem.lean) · [Kernel replay](Lean/voting-verification.txt)

## What is proved

Take any Boolean rule on $n$ independent fair votes. Let $p$ be its probability of returning one. The coalition $S$ is chosen before the vote. After seeing all votes outside $S$, the coalition may complete the ballot in any way. The probability that a winning completion exists is $J_S^+$. Its excess over $p$ is the positive influence $I_S^+$.

For any fixed $C>0$, if $p\ge n^{-C}$, one can choose a sequence of coalitions with $|S|/n\to0$ and $J_S^+\to1$. There is no monotonicity assumption. More generally, fix $0<\alpha,\varepsilon<1$ and
$$
0<\delta<\min\left(1,\frac1{100}\log\frac1{1-\alpha}\right).
$$
For all sufficiently large $n$, if $p\ge\exp(-(\log n)^{1+\delta})$, then some $S$ of size exactly $\lfloor\alpha n\rfloor$ satisfies $J_S^+>1-\varepsilon$. All logarithms are natural. The choice $\delta=1/2000$ works at $\alpha=1/10$.

These statements address two questions from [Bourgain, Kahn and Kalai](https://theoryofcomputing.org/articles/v020a004/), collected as P358 in [Paata Ivanisvili's repository](https://github.com/paatai/bourgain-problems).

* For [the question on page 3](https://theoryofcomputing.org/articles/v020a004/v020a004.pdf#page=3), polynomial density and $p\le1/2$ give $I_S^+>1/2-\varepsilon$ for a group of exactly $\lfloor n/10\rfloor$ voters. The upper bound on $p$ matters here. For instance, the constant-one function has zero positive influence.
* For [Question 2.1](https://theoryofcomputing.org/articles/v020a004/v020a004.pdf#page=6), suppose $p<1/2$ and $I_S^+<\lambda$ whenever $|S|\le\alpha n$, for fixed $0<\alpha,\lambda<1/2$. Taking $\varepsilon=1/2-\lambda$ gives $p<\exp(-(\log n)^{1+\delta})$. This rules out the proposed polynomial range. The optimal density remains undetermined.

## From the paper to Lean

Lean represents the cube by `Fin n → Bool`. The formal `force` is the measure of all full ballots admitting a winning completion by changing only the votes in $S$. Each outside assignment occurs $2^{|S|}$ times, so this is precisely the normalized size of the projection. The identity `P358.force_eq` reads $J_S^+=I_S^++p$.

| Manuscript result | Declaration |
| --- | --- |
| Theorem 1, one sequence with both limits | [`P358.sublinear_coalitions`](Lean/P358.lean) |
| Theorem 1, any prescribed fraction and error | [`P358.polynomial_coalitions`](Lean/P358.lean) |
| Theorem 2, the smaller density range | [`P358.Wide.superpolynomial`](Lean/RateWideTheorem.lean) |
| Theorem 2 at a tenth of the voters | [`P358.Wide.tenth`](Lean/RateWideTheorem.lean) |
| Proposition 1, the estimate with constant $1/60$ | [`P358.Wide.local_gain`](Lean/RateWideLocal.lean) |
| The one-tenth question | [`P358.one_tenth`](Lean/P358.lean) |
| Question 2.1, bounds for each cap below $1/2$ | [`P358.density_upper`](Lean/P358.lean) and [`P358.Wide.density_ceiling`](Lean/RateWideTheorem.lean) |
| Negation of the proposed universal polynomial possibility | [`P358.no_polynomial_possibility`](Lean/P358.lean) |

In the last two rows the formal parameters are the influence cap and the shortfall of the coalition fraction from $1/2$. Thus the paper's $(\lambda,\alpha)$ corresponds to $(\lambda,1/2-\alpha)$ in `NoInfluentialCoalition`.

[The audit](Lean/VotingChecks.lean) restates the two submitted definitions in separate namespaces and proves their negations directly from the results above. Check `SubmittedCoalition.negative_answer` and `SubmittedDensity.negative_answer` to see the quantifiers without the auxiliary notation.

## Reading the argument

1. **Restrictions.** The entropy calculation in Section 2 is in [RateSparseMasks](Lean/RateSparseMasks.lean) and [RateSparseGain](Lean/RateSparseGain.lean). The second calculation compares predictions made using two independent observations of the same ballot. See [RateSparseBias](Lean/RateSparseBias.lean) and [RateSparseBiasProjection](Lean/RateSparseBiasProjection.lean).
2. **Choosing the indices.** In Section 3 an index can depend on the ballot and the revealed coordinates, while the set attached to each possible index is fixed. The two list sizes are used under different probability measures. See [the erasure bound](Lean/RateSparseErasure.lean), [the test against product marginals](Lean/RateSparseTest.lean), [the covering argument](Lean/RateSparseCore.lean), [the rare event](Lean/RateSparseRare.lean) and [their combination](Lean/RateSparseConclusion.lean).
3. **Summing over scales.** [The parameter bounds](Lean/RateWideParams.lean) and [the sum](Lean/RateWideGain.lean) give [the local estimate](Lean/RateWideLocal.lean). The quantity $B$ of the paper is `gainSum` in [RateSharp](Lean/RateSharp.lean).
4. **From local to global.** [The minimization argument](Lean/RateWideProject.lean) uses [the budget estimate](Lean/RateWideBudget.lean). The paper ends with a martingale proof of the required influence estimate. Lean uses [monotone compression](Lean/Prediction.lean) and [`greedy_reaches_one_minus_eps`](Lean/RateAnalyticBounds.lean). The polynomial case also has a [separate reduction](Lean/RateSparseGeneral.lean). The final statements agree. The kernel checks the Lean arguments, including their hypotheses, and does not check the prose derivation of (4.7).

## Reproducing the checks

The [log](Lean/voting-verification.txt) records source hashes, Lean 4.33.1, strict compilation, 13 axiom reports and kernel replay of all 55 project modules including the audit. Every inspected declaration depends only on `propext`, `Classical.choice` and `Quot.sound`. The package pins Mathlib v4.33.1 and excludes compiled objects.

With Git, Elan, Python 3 and uv available, run the following from the extracted directory.

```sh
cd Lean
lake exe cache get
uv run --no-project python verify_voting.py
```

The verifier compiles fresh copies in a temporary directory with warnings as errors and calls `leanchecker --verbose` for each module. It defaults to one worker. Set `P358_WORKERS` for parallel checking if memory permits. To reuse an existing matching Mathlib installation, set `LEAN_PROJECT` to the absolute path of its Lake project and skip the cache command.

For the paper, run `pdflatex -halt-on-error Coalitions.tex` three times from `paper/`. The default source prints centered page numbers. To reproduce the distributed folios instead, run the following from that directory.

```sh
for i in 1 2 3
do
  pdflatex -halt-on-error -jobname Coalitions '\def\externalfolios{1}\input{Coalitions.tex}'
done
uv run --no-project --with pypdf --with reportlab python folios.py P358-Small-Coalitions.pdf
```

This is an unsigned research draft. AI systems assisted with finding the argument, formalization, writing and review. Priority and independent human review are outstanding.
