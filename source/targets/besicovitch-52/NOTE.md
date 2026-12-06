# besicovitch-52: LOCKED NOTE (coordinator, 2026-12-05 13:22 PT). Workers: do not edit; write your own files.

## 1. Problem (citation)
J. Bourgain, "Besicovitch type maximal operators and applications to Fourier analysis", GAFA 1 (1991) 147-187,
Remark (3.5), p. 161 (checked on page image by deep-status worker): "although the statement is most likely true, the
problem is open in general (the case d >= 5 is open, to the best of the author's knowledge)." Statement: an
(n,k)-Besicovitch set (subset of R^n containing a translate of every k-plane) has positive Lebesgue measure; the
smallest open case is (n,k) = (5,2).
Known: positive measure for k > n/2 (Falconer), 2^{k-1}+k >= n (Bourgain), (1+sqrt2)^{k-1}+k > n (Oberlin 2010, "best
result so far" per Li, arXiv:2610.33734v2, Dec 1 2026, Sec. 1.1); (5,2)-sets have full Hausdorff dimension (Oberlin
2007). Openness: targets/besicovitch-52/STATUS.md.

## 2. Target claim (CLAIM until audited)
C1 Every (5,2)-Besicovitch set has positive measure; more precisely the 2-plane maximal operator N^2 on R^5 (sup over
   translates of averages over unit 2-discs, as a function on G(5,2) with Haar measure) is bounded on L^p for some
   (all) p > 3. Proposed proof (deep status): Bourgain's lift / Oberlin's Proposition "bourgainrecursive" / Li's
   Theorem 1.4 reduces (5,2) to a Kakeya MAXIMAL estimate in R^4 of the form ||M_delta g||_{L^p(S^3)} <~
   delta^{-alpha/p} ||g||_{L^p(R^4)} with alpha < 1 (dimension 4 - alpha > 3); inputs: Guth-Zahl (Proc. LMS 2018,
   'technical statement analogous to a maximal function estimate at dimension 3+1/40'), Katz-Zahl ('A Kakeya maximal
   function estimate in four dimensions using planebrushes', dimension 3.059 -> corrected 3.0496 in v3; check the
   published version), later unrefereed improvements (do not rely on unrefereed inputs for the main theorem).
C2 Corollaries: (5,2,t)- and (6,3,t)-type thresholds for fractal direction sets; table of (n,k,t).
C3 Conditional statement from an unrefereed local smoothing manuscript (label CONDITIONAL; secondary).

## 3. Load-bearing checks (each must be resolved explicitly)
L1 The exact hypothesis of the lift: which maximal operator (directions on S^3 with what measure; tubes of what
   eccentricity; sup over translates), which L^p -> L^p or L^p -> L^q form, which range of p, global vs local, how the
   dyadic sum converges (alpha < 1 strictly after epsilon losses).
L2 The exact conclusion of the R^4 input (Katz-Zahl / Guth-Zahl): is it a genuine maximal function bound
   ||f*_delta||_{L^p(S^3)} <~ delta^{1-4/d-eps} ||f||_p at p = d (or weak type / restricted type)? Does it hold for all
   f (not only for tubes satisfying Wolff axioms / polynomial Wolff axioms)? If restricted-type, does interpolation
   or a weak-type argument give what L1 needs? Check the v3 correction ('two-ends' reduction requires a <= d).
L3 The conversion of constants/exponents and the final summation.
L4 Novelty: why do Oberlin (2006-2010), Li (2026) and others still call (5,2) open? Find any statement of the form
   'a Kakeya maximal estimate in R^4 at dimension > 3 would imply (5,2)' and check whether it is known that the
   available R^4 estimates are of the wrong form.

## 4. Forbidden / false routes
- Mixed-norm X-ray estimates (Wolff, Laba-Tao) are borderline (alpha = 1) and do not feed the lift.
- Hausdorff-dimension-only results (no maximal estimate) do not suffice.
- Do not cite unrefereed 2026 inputs for the main claim.

## 5. Claim ledger
- C1: CLAIM (deep-status desk check; red flag: experts still call it open).
