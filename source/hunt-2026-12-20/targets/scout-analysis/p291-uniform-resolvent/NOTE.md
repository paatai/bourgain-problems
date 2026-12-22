# P291 — NOTE (scout-analysis, 22 Dec 2026)

## Statement

Dos Santos Ferreira-Kenig-Salo (DKS) question, as recorded by Bourgain-Shao-Sogge-Yao (BSSY), arXiv:1204.3927, (1.1) and (1.5):
can the uniform bound ||u||_{L^{2n/(n-2)}} <= C ||(Delta_g + zeta) u||_{L^{2n/(n+2)}} hold on
R_opt = {|Im zeta| >= delta} together with R^-_delta? BSSY: negative for Zoll manifolds. The sheet lists "tori" as what remains.

## Why this is not constant-chasing

The question asks whether a bound holds at all, on a region given by a scale (|Im zeta| >= delta). The answer here is
qualitative: the norms are unbounded.

## Plan (carried out)

1. A positivity argument. On the line Im zeta = delta, the imaginary part of the resolvent dominates (1/delta) P_k.
   So a uniform resolvent bound would give sup_k ||P_k||_{2 -> p} < infinity, with P_k the projection onto one eigenspace.
2. Average over k with a smooth weight supported on k = 0 (mod M). By the triangle inequality, the hypothesis gives an
   inequality for the smoothed kernel. Poisson summation evaluates both sides exactly as X -> infinity. The outcome is
   that a local factor Lambda(M) (finite exponential sums mod M) must stay bounded.
3. Compute Lambda at primes with Gauss sums:
   * n even: the isotropic vectors give Lambda(s) >= 1 + c/s;
   * n = 3: Lambda(s^2) >= 1 + 1/s - 1/s^2.
   Since the sum of 1/s over primes diverges, Lambda(M) is unbounded.

## Obstacles / limits

* Odd n >= 5: the local factors are 1 + O(s^{-1-2/(n-2)}), so the product converges and the method decides nothing.
* Irrational (generic) tori: the method does not apply.
* For n = 3 and n = 4 the result is close to BSSY's own criterion (Theorem 1.2) combined with the classical irregularity
  of r_3 and r_4. For even n >= 6 BSSY's counting criterion holds, so the obstruction here is a different one.

Result: CONSTRUCTOR.md. Sanity scripts (not part of the proof): check_sums.py, local_factor.py and their .out files.
