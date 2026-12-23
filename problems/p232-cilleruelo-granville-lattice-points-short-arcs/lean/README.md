# P232 · Lattice points on short circular arcs in Lean

**Claimed, audit pending.** Prepared by Vaios Laschos with AI assistance, including Codex. The local kernel checks below are separate from the collection’s review process.

This project proves [Cilleruelo and Granville, *Close Lattice Points on Circles*, Conjecture 12.1](https://dms.umontreal.ca/~andrew/PDF/closelattice.pdf#page=25), listed as [P232 in the Bourgain collection](https://github.com/paatai/bourgain-problems/blob/main/problems/p232-cilleruelo-granville-lattice-points-short-arcs/problem.pdf).

For every real ε > 0 there is a natural number B such that every closed arc of length at most $R^{1-\varepsilon}$ on the circle of radius R > 0 centered at the origin contains at most B integer lattice points.

With $\delta=1-\varepsilon$ this is the exponent convention in the sheet. The bound is uniform over the starting angle, the length, and the radius. The angle interval may cross $2\pi$. For $0<R<1$ there are no lattice points. For $R\ge 1$ and $\varepsilon\ge 1$, monotonicity reduces the question to the range $0<\delta<1$.

Artyom Radomskii's [*Lattice points on short arcs and divisors in short intervals*](https://arxiv.org/abs/2612.26799), Corollary 1.2, gives the same conclusion. His paper also covers positive definite integral binary quadratic forms. This independent Lean development treats the circle. Both arguments draw on OpenAI's work on Vojta's conjecture. No priority claim is intended.

## Inspect the target first

* [AllRadii.lean](AllRadii.lean) proves `ShortArc.conjecture_12_1` for all positive ε and R.
* [P232.lean](P232.lean) proves `ShortArc.integer_pairs` for $0<\delta<1$ and $R\ge1$. It uses the interval of angles $[a,a+L/R]$ and both integer coordinates. The conclusion includes finiteness of the set. This file also gives the Gaussian-integer version.
* [Audit.lean](Audit.lean) prints the statements and dependencies. [verification.txt](verification.txt) contains the output. There is no unproved input hypothesis. Each axiom report lists only `propext`, `Classical.choice` and `Quot.sound`.

The proof gives existence of a uniform bound without an effective numerical value. The verification is local. Independent mathematical review and any priority assessment are separate from these checks.

## Reproduce

From this directory, with elan, Git, Bash and GNU coreutils installed, run

```bash
bash fetch-deps.sh
lake exe cache get
bash verify.sh
```

The first command fetches a fixed CRX revision, applies [the Mathlib compatibility patch](mathlib-435.patch) and checks hashes against the locally tested sources. It creates `vendor/` and refuses to replace an existing directory. Subsequent runs need only `bash verify.sh`.

The toolchain is Lean 4.35.0. Mathlib is pinned at `56a005855ea17e0b0958f73ec801ae140b0a1679`. The verification script checks the inputs, builds `Audit`, checks the axiom reports, and replays all seven proof modules with `leanchecker`. Some imports emit deprecation warnings. For an optional second implementation set `LEAN4LEAN` to the absolute path of [lean4lean](https://github.com/digama0/lean4lean/tree/b73a4e74c5a6ac59800d64c08f79d3f3b746dd0c) compiled with the same toolchain. It checked 115 declarations against their imports on the local run.

For a separate replay including transitive dependencies run `bash replay-export.sh`. It exports `ShortArc.integer_pairs`, the nontrivial range, and feeds the same file to `leanchecker` and `leanchecker-paranoid`. Both accepted it locally. Allow about 1 GB of temporary storage.

## Argument

Fix a lattice point w and put $x=|z-w|^2/(4R^2)$ for each other lattice point z on the arc. These rational numbers have a common denominator and $x(1-x)$ is a rational square. At most two z give any one x.

[ChordData.lean](ChordData.lean) states an algebraic obstruction for tuples of these numbers. [ChordLocal.lean](ChordLocal.lean) selects between x and x−1 at each place. The square identity makes the difference of the two valuations even. A nonzero difference contributes enough to cover the local charge. The remaining primes that can incur a charge divide the common denominator. At the real place the small chord lengths force a positive contribution.

[ChordObstruction.lean](ChordObstruction.lean) applies a proved logarithmic Jacobian estimate to a family avoiding arbitrary nonzero polynomials. This contradicts the local lower bound. Consequently every tuple with sufficiently large denominator lies on a fixed hypersurface. [ChordGeometry.lean](ChordGeometry.lean) uses a Cartesian grid to bound the number of distinct coordinates by the polynomial degree. [ArcGeometry.lean](ArcGeometry.lean) contains the analytic facts about arcs and a lattice box bound for small radii.

## Sources and adaptations

The imported mathematical result combines [OpenAI's integer Jacobian bound](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Geometry/Jacobian/IntegerBound.lean#L21) and [the truncated chart inequality](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Geometry/Boundary/TruncatedCosts.lean#L302). We use [CRX's Access.lean](https://github.com/max-otc/crx-erdos-782/blob/5963ea671c48632623a740ffb9e18551007b6729/Access.lean). The generic specialization argument draws on GridDescent and GridVojta from [CRX's proof for Erdős problem 782](https://github.com/max-otc/crx-erdos-782/tree/5963ea671c48632623a740ffb9e18551007b6729). The arc application has different samples, charts, local estimates and geometric reduction.

* `vendor/Access.lean` and the 521 Lean files in `vendor/OAI` come from CRX revision `5963ea671c48632623a740ffb9e18551007b6729`. OpenAI's source revision is `0a7d702ba75db81ba09de7600adeefcd637588c1`. The two theorem source files linked above match the OpenAI originals byte for byte.
* The fetch script preserves both Apache 2.0 licenses as `vendor/CRX-LICENSE` and `vendor/OAI/LICENSE`, together with [the compatibility notes](https://github.com/max-otc/crx-erdos-782/blob/5963ea671c48632623a740ffb9e18551007b6729/OAI/PATCHES.md). The additional patch replaces a renamed XOR lemma with an associativity proof and adds two imports. It marks each modified file. The theorem statements are unchanged.
* The original CRX manifest is saved as `vendor/OAI/SHA256SUMS.upstream`. [check-deps.sh](check-deps.sh) pins the hash of the new manifest and the hash of `Access.lean`, then checks every listed source.
