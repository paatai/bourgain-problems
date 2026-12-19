# Bourgain problems on Left to Solve

[Left to Solve](https://lefttosolve.com/) hosts mathematical statements and proof attempts in Lean 4. This index connects the problem sheets to that work. The collection's status disks follow its own review process.

## Proposals

Submitted by [@artnoage](https://github.com/artnoage) from 16 December 2026. A maintainer reviews each [proposal](https://lefttosolve.com/submit) before it appears on the [public list](https://lefttosolve.com/proposed). No proposal had been decided by 19 December.

| Sheet | Question sent for review | Status on 19 December 2026 |
| --- | --- | --- |
| [P010](problems/p010-translation-invariant-l1-isomorphs-complemented/problem.pdf) | Complemented translation-invariant isomorphs of $L^1(G)$, complex scalars | P-0100, sent 19 December, awaiting review |
| [P046](problems/p046-l1-multipliers-d3-fold-riesz-projection/problem.pdf) | $\ell^1$-multipliers of the tridisc algebra are exactly the $\ell^2$ systems | P-0101, sent 19 December, awaiting review |
| [P046](problems/p046-l1-multipliers-d3-fold-riesz-projection/problem.pdf) | Proposition 3 for the threefold Riesz projection on $\mathbb T^3$ | P-0102, sent 19 December, awaiting review |
| [P109](problems/p109-periodic-airy-kdv-strichartz-estimate-l/problem.pdf) | Periodic Airy estimate in $L^8$ with loss $N^\varepsilon$ | P-0097, sent 18 December, awaiting review |
| [P158](problems/p158-squares-lambda-p-p-rudin/problem.pdf) | Squares are a $\Lambda(p)$ set for every $2<p<4$ | P-0098, sent 18 December, awaiting review |
| [P175](problems/p175-erdos-szemeredi-z-k-fold-version/problem.pdf) | The integer sum–product conjecture for every fixed $k\ge 2$ | P-0090, sent 17 December, awaiting review |
| [P232](problems/p232-cilleruelo-granville-lattice-points-short-arcs/problem.pdf) | Uniform bounds for lattice points on arcs of length $R^\delta$ for every $0<\delta<1$ | Sent, receipt unavailable |
| [P269](problems/p269-mcmullen-s-trace-question-cf-semigroups/problem.pdf) | Traces with digits in a bounded alphabet, determinant-one version | P-0091, sent 17 December, awaiting review |
| [P286](problems/p286-ripley-statistic-lattice-points-sphere/problem.pdf) | Pairs of close lattice points on the sphere (Ripley statistic) | P-0094, sent 18 December, awaiting review |
| [P287](problems/p287-nearest-neighbour-spacing-sphere-exponential/problem.pdf) | Nearest-neighbour spacings on the sphere tend to the exponential law | P-0095, sent 18 December, awaiting review |
| [P288](problems/p288-minimal-spacing-lattice-points-s/problem.pdf) | Minimum chord distance on the sphere for $n\not\equiv 0,4,7\pmod 8$ | P-0092, sent 17 December, awaiting review |
| [P289](problems/p289-covering-radius-n-o-s/problem.pdf) | Covering radius $N^{-1/2\pm\varepsilon}$ of lattice points on the sphere | P-0096, sent 18 December, awaiting review |
| [P300](problems/p300-points-thin-strips-n-points-unit-square-o-every/problem.pdf) | Can $n$ points in the unit square meet every strip of half-width $1/n$ in at most a constant number of points? | P-0083, sent 16 December, awaiting review |
| [P335](problems/p335-sum-free-multiplicative-subgroups-p-q/problem.pdf) | Prime-field upper bound only. Must every multiplicative subgroup of size at least $p^{2/3+\varepsilon}$ contain an additive triple for sufficiently large primes $p$? | P-0085, sent 16 December, awaiting review |
| [P339](problems/p339-uniform-expansion-sl-p-cayley-graphs/problem.pdf) | Uniform expansion of Cayley graphs of $\mathrm{SL}_2(\mathbb F_p)$ for all primes and all generating sets of each fixed size | P-0086, sent 16 December, awaiting review |
| [P358](problems/p358-influential-coalitions-largest-density-t-influen/problem.pdf) | No influential coalition of size $n/10$ at density above $n^{-\beta}$ | P-0103, sent 19 December, awaiting review |
| [P358](problems/p358-influential-coalitions-largest-density-t-influen/problem.pdf) | Polynomial density with no influential coalition of size $(1/2-\delta)n$ | P-0104, sent 19 December, awaiting review |
| [P376](problems/p376-markoff-mod-p-graphs-expanders/problem.pdf) | Uniform vertex expansion for the Markoff graphs modulo primes under the three Vieta involutions | P-0084, sent 16 December, awaiting review |
| [P394](problems/p394-gaps-between-sums-two-squares-n-eps/problem.pdf) | Gaps between consecutive sums of two squares for every $\varepsilon>0$ | P-0093, sent 17 December, awaiting review |

P010, P046 and P358 follow the scope notes in [#4](https://github.com/paatai/bourgain-problems/pull/4). Scheduled for 20 December: P075, P321, P371, P393 and P414. Lean drafts for all of these are in the [drafts index](https://github.com/artnoage/open-math-agents/tree/e7e68ec1977b5d70f97b0d7096c543da2ff6f3fe/drafts/bourgain).


## Lean drafts

The [eight Lean drafts](https://github.com/artnoage/open-math-agents/tree/f1d935cb34c32495c65c3f496a4cf6c2ae333283/drafts/bourgain) cover P300, P335, P339 and P376 above, plus the four questions below. They compile with Lean 4.33.1 and the Mathlib version used by Left to Solve. Each file leaves one theorem open for a proof.

| Sheet | Scope of draft |
| --- | --- |
| [P175](problems/p175-erdos-szemeredi-z-k-fold-version/problem.pdf) | The integer sum–product conjecture for every fixed $k\ge 2$ |
| [P269](problems/p269-mcmullen-s-trace-question-cf-semigroups/problem.pdf) | The determinant-one version for some digit alphabet $\{1,\ldots,H\}$. See also [Question 8.1](papers/p327-local-global-conjecture-traces.pdf). |
| [P288](problems/p288-minimal-spacing-lattice-points-s/problem.pdf) | Minimum chord distance on the unit sphere for $n\not\equiv 0,4,7\pmod 8$ |
| [P394](problems/p394-gaps-between-sums-two-squares-n-eps/problem.pdf) | Gaps between consecutive sums of two squares for every exponent $\varepsilon>0$ |

## Existing statements

These entries come from other sources. The links point to the precise statements on Left to Solve so readers can compare their scope with each sheet.

| Sheet | Lean statement | Scope |
| --- | --- | --- |
| [P061](problems/p061-mahler-conjecture-reverse-santalo-constant/problem.pdf) | [Mahler volume product](https://lefttosolve.com/p/wpc-mahler-conjecture) | Origin-symmetric convex bodies |
| [P116](problems/p116-rokhlin-s-multiple-mixing-problem/problem.pdf) | [Rokhlin multiple mixing](https://lefttosolve.com/p/arxiv-2411.07234) | All orders of mixing |
| [P117](problems/p117-falconer-distance-set-conjecture-n-threshold/problem.pdf) | [Falconer distance sets](https://lefttosolve.com/p/wp-falconer-s-conjecture) | Compact sets of Hausdorff dimension greater than half the ambient dimension |
| [P226](problems/p226-furstenberg-s-measure-conjecture-context-only/problem.pdf) | [Furstenberg ×2 and ×3](https://lefttosolve.com/p/wp-furstenberg) | Ergodic invariant probability measures |
| [P277](problems/p277-sarnak-s-moebius-disjointness-conjecture/problem.pdf) | [Sarnak Möbius disjointness](https://lefttosolve.com/p/wp-sarnak-conjecture) | Continuous observables on compact metric systems of zero topological entropy |
| [P341](problems/p341-selberg-s-eigenvalue-conjecture/problem.pdf) | [Selberg eigenvalue conjecture](https://lefttosolve.com/p/wp-selberg-s-1-4-conjecture) | Congruence subgroups, including principal congruence subgroups |
| [P378](problems/p378-frobenius-markov-uniqueness/problem.pdf) | [Markov number uniqueness](https://lefttosolve.com/p/wp-uniqueness-conjecture-for-markov-numbers) | Normalized Markoff triples with the same largest coordinate |
| [P415](problems/p415-refined-rudin-24n-maximizes-squares/problem.pdf) | [Refined Rudin conjecture](https://lefttosolve.com/p/RudinsConjecture.rudins_conjecture_strong) | The progression beginning at 1 with step 24 attains the maximum for $N\ge 6$ |
