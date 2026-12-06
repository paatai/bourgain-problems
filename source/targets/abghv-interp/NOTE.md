# abghv-interp: LOCKED NOTE (coordinator, 2026-12-05 13:35 PT). Workers: do not edit; write your own files.

## 1. Problem (citation)
A. Aleksandrov, J. Bourgain, M. Giesecke, V. Havin, Yu. Vymenets, "Uniqueness and free interpolation for logarithmic
potentials and the Cauchy problem for the Laplace equation in R^2", GAFA 5 (1995) 529-571 (scan pages under
/agent/work/abghv/). Definitions (quoted in targets/abghv-interp/STATUS.md Sec. 1.1): porosity por(E) (largest c such
that every arc I contains an E-free subarc J with m(J) >= c m(I)); H^1 (harmonic in D, C^1 up to T) with norm
max(|u(1)|, ||D_tau u||_C, ||D_n u||_C); C^1(E) quotient norm; constants b_0 = b_1 = b_2 (eq. (3)); duality (5) of
Sec. 2.5.2 whose least constant is b_0(E). Statements:
- Sec. 0.3.2: find psi, Psi with psi(por E) <= b_k(E) <= Psi(por E), psi ~ Psi; b_0(E) >= A log(1/por E) (4);
  "The question of whether the opposite estimate is true remains open."
- Sec. 1.5.1: "We believe that b_0(E) ~ log(1/por(E))".  Sec. 3.4: "The following estimate looks very plausible:
  b(E) ~ log [1/por(E)]".  Vymenets (Algebra i Analiz 7:4 (1995), p. 131): conjectures gamma_{H_1}(E) <= C log(1/por E)
  and gamma_{A^1}(E) <= C/por E.  Roots of unity: b_0(E_n) ~ log n is Vymenets' Theorem 2 (SOLVED, 1995).
Openness: STATUS.md (no work since 1995 on the general conjecture).

## 2. Target claims (CLAIM until audited)
A (Theorem A) two-sided geometric grids E^(N) = {1} U {e^{+-i 2^{-j}(1+k/N)} : j >= 1, 0 <= k <= N}:
  1/(16N) <= por(E^(N)) <= 1/(4N+2) and b_0(E^(N)) >= 4 log2 * N. Hence b_0 >~ por^{-1}: the conjecture b_0 <~
  log(1/por) is FALSE.
B (Theorem B) dyadic blocks filled with middle-delta Cantor sets E_delta: por(E_delta) ~ delta and
  b_0(E_delta) >= log2/delta^2, so b_0 >~ por^{-2}; Vymenets' gamma_{A^1} <= C/por is false; no psi ~ Psi exists
  (Sec. 0.3.2 negative answer, at least for monotone Psi).
C (Proposition C) multi-scale lower bound b_0(E) >~ min(L, L/Q) (L = number of scales, Q = gap energy).
D (secondary) roots of unity: b_0(E_n) = (2/pi) log n + O(log log n) (sharp constant), if provable.
E (stretch) explicit upper bound sup_{por >= delta} b_0 <~ delta^{-K}.

## 3. Load-bearing steps (audit checklist; STATUS.md 5.7)
1. Lemma 1: b_0(E) >= b_2(E) >= inf_c ||s - c||_1 / (||h||_1 + ||s - h~||_1) for h in Re H^1, s in Step (prove from
   the definitions; check int h~ psi~ = int h psi for psi in A; check |E| = 0 for porous E; check normalizations of
   H^1 norm (u(1) term) and of C^1(E)).
2. The explicit conjugate pair g = cot(t/2) 1_{gamma<|t|<beta} = h~ and the uniform bound ||h||_1 <= C_h.
3. Step-error bound by half-oscillation; telescoping cot x - cot 2x = 1/sin 2x; Cantor gap energy sum sigma^2.
4. Porosity two-sided bounds (elementary case analysis).
5. Limits J -> infinity with ||h||_1 bounded.

## 4. Forbidden / false routes
- Do not claim the roots-of-unity order log n as new (Vymenets 1995). Numerical porosity values are evidence only;
  the proofs must use the rigorous bounds.

## 5. Claim ledger
- A, B, C: CLAIM (deep-status sketches, numerics consistent). D: CLAIM (numerics). E: open.
