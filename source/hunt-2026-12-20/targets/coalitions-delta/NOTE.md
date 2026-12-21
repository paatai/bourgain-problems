# NOTE: P358, influential coalitions of size (1/2 - delta)n (BKK, ToC 20 (2024), Question 2.1)

Worker: constructor, hunt 2026-12-20. Folder: `targets/coalitions-delta/`. Written 2026-12-21 at 04:03 UTC (file
time). Corrected at 04:17 UTC: this time stamp (it said ~04:20), the c_delta remark in Section 2 and the source for
the junta bound in Section 7 (see LOG.md).

## 1. Notation (as in BKK, arXiv:1409.3033v1, eq. (I+), read in `refs/bkk_arxiv_v1.tex` lines 286-335)

For f: {0,1}^n -> {0,1}, mu(f) = E f. For S in [n], T = [n] \ S:

- J^+_S(f) = Pr_x[ there is y with y_T = x_T and f(y) = 1 ] = 2^{-|T|} |F_{|T}|, where F = f^{-1}(1);
- I^+_S(f) = J^+_S(f) - E f (influence of S towards one).
- I_j(f) = Pr_x[f(x) != f(x + e_j)] and I(f) = sum_j I_j(f) (so the edge-isoperimetric inequality reads
  I(f) >= 2 mu log2(1/mu) for mu <= 1/2, equality for subcubes; BKK Theorem 2.1).
- For monotone increasing g and R in [n]: g_{R->1}(x) := g(x OR 1_R) (a function on {0,1}^n in which the coordinates of
  R are dummies). For monotone g, J^+_R(g) = mu(g_{R->1}).

## 2. The statements attacked

**Question 2.1 (BKK, ToC 2024; arXiv v1 Question prop4).** For fixed alpha, delta > 0, what is the largest
t* = t*(alpha, delta; n) in (0, 1/2) such that some f with E f = t has I^+_S(f) < alpha for every S of size
(1/2 - delta)n? Known: exp(-n^{1-c_delta}) <= t* for some c_delta > 0 (BKK, arXiv v1 abstract item (3), random
k-CNFs; by the heuristic count in LOG.md, random CNFs cannot give c_delta above about log2(1 + 2 delta)) and
t* <= n^{-beta(alpha, delta)} (BKK Theorem 1.3 for small delta, KKL/BKK Theorem 2.4 for large delta).

**Fixed-beta question (BKK, end of Section 1).** Is there a fixed beta > 0 and functions f with E f > n^{-beta} such that
no S of size 0.1 n has influence Omega(1)? As literally stated, f = 1 (E f = 1) is a trivial yes (all influences of a
constant function vanish), so the meaningful version requires n^{-beta} <= E f <= 1/2 (as in Question 2.1). Call the
negative answer NEG:

> NEG: for every C > 0 and a, eps in (0,1) and n >= n_0(C, a, eps), every f: {0,1}^n -> {0,1} with E f >= n^{-C}
> has S with |S| <= a n and J^+_S(f) >= 1 - eps.

NEG (with a = 1/2 - delta, eps = 1/2 - alpha) gives t*(alpha, delta) = n^{-omega(1)} for every fixed delta; with
a = 0.1 it is the negative answer to the fixed-beta question.

## 3. Openness check (protocol step 1): OPEN

- Citers of BKK (OpenAlex/arXiv, checked in the first hour): Alon-Moshkovitz-Solomon "Traces of hypergraphs" (2019),
  Byzantine agreement (2022), "Small shadow partitions" (arXiv 2410.22040), Chattopadhyay-Gurumukhani (2609.16401) and
  Friedgut (2610.03086) on small coalitions. None addresses Question 2.1 or the fixed-beta question.
- Kahn-Kalai, "Thresholds and expectation thresholds" (arXiv math/0603218), and the Theory of Computing version of
  BKK: same question, no progress. The project sheet records "No progress yet".
- Verdict: OPEN.

## 4. Do the P359 constructions transfer? (asked first by the coordinator)

Yes, trivially, but they give NO improvement for fixed delta. J^+_S(f) is monotone in S, so any f with
max_{|S| = n/2} J^+_S(f) <= alpha also has I^+_S(f) < alpha for all |S| <= (1/2 - delta)n. The P359 minority products
(b blocks of size 2r+1, F = sets meeting every block in at most r points; max_{|S|=n/2} J^+_S = (1-2^{-(r+1)})^{b/2},
P359 Theorem 1(b)) with b ~ 2^{r+2} ln(1/alpha) give, for every fixed alpha and every delta >= 0,

  t*(alpha, delta) >= 2^{-(1+o(1)) n / (2 log2 n)},

and the random-lines products give t*(alpha, delta) >= exp(-O_alpha(n (log log n)^2/(log n)^2)). For fixed delta > 0
BKK's random CNF gives the much larger exp(-n^{1-c_delta}). The transferred bounds only win when delta = delta(n) -> 0
(roughly delta <~ log log n / log n). So: not a qualitative improvement for the question as posed.

## 5. Why this is not constant-chasing

Targets are qualitative: (i) t* = n^{-omega(1)} for fixed delta, i.e. NEG-type statements; (ii) the order of
log log(1/t*) / log n (BKK's lower bound is exp(-n^{1-c}), their upper bound polynomial); (iii) constructions with
E f >= exp(-n^eps) for every eps, quasi-polynomial or polynomial density. No constant in any exponent is a target.

## 6. Plan

1. Upper-bound route. BKK Theorem 1.3 combines a greedy phase (large total influence) with a Sauer-Shelah phase and
   breaks down when delta >~ 1/C. The greedy phase fails exactly for nearly isoperimetric functions
   (I(g) <= K mu log2(1/mu)). Structure theorems for such functions are the Kahn-Kalai stability conjecture
   (Kahn-Kalai Conjecture 6(a) in arXiv math/0603218 = Conjecture 4.1(a) of the CPC version; Falik-Samorodnitsky
   Conjecture 1.4; Ellis's Conjecture 3.3 for general sets). Step 1: prove rigorously that (a weak form of) this
   conjecture implies NEG, and find the weakest form that suffices. Step 2: try to prove that weak form.
2. Construction route: look for spread nearly isoperimetric functions (they are the only possible counterexamples
   to NEG by step 1).
3. If neither gives an unconditional result: write up the reduction as a PARTIAL claim with complete proofs.

## 7. Known obstacles (details in LOG.md)

- The multiplicative-excess stability conjecture at p = 1/2 is open: KLLM (arXiv 1906.05568, JAMS 37 (2024)) say it
  "was open even for C-optimal functions" and that the known uniform-measure results [Keller-Lifshitz 1703.10116,
  Keevash-Long 1703.10122] "are substantially weaker"; those handle only additive excess I <= 2mu(log2(1/mu) + M),
  M = O(1). Keller-Lifshitz show the DNF-width form (their Conjecture 1.4) is false; the boosting form is not refuted.
- Friedgut's junta theorem in the sparse form (Keller-Lifshitz Theorem 1.5, `refs/keller_lifshitz_1703.10116.txt`
  l. 134-141) gives eps mu-approximating juntas of size (1/mu)^{O(K/eps)}: useless for polynomially small mu.
- Fourier/noise-stability arguments (Jensen on the spectral level) only give boosting sets of size ~ n/2; this is the
  source of BKK's delta ~ 1/C.
- Random CNFs (BKK) cannot be pushed below n^{1-log2(1+2delta)-o(1)} clauses-density exponent; product and gadget
  constructions keep the resilience ratio of their blocks (P359 product principle), so they do not beat exp(-n^{theta}).
