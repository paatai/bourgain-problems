# P014 — a reduction, for the constructor who has P014 (scout-analysis, 22 Dec 2026, 06:52 UTC)

Status: own short argument, not audited. No literature search made for it. I do not work on P014 further.

Question (Bourgain, PAMS 81 (1981), section 4, remark 4, as quoted on the sheet): X_n finite dimensional, (+)_inf X_n
has the Dunford-Pettis property (DPP); does (+)_inf X_n^* have it?

## Proposition A

Let X_1, X_2, ... be finite dimensional. If W = (+)_inf X_n fails the DPP, then
(+)_{inf, m} Z_m^* fails the DPP, where Z_m^* = (X_1^* + ... + X_m^*)_1 (finite l_1-sums).

Proof. W = V^* with V = ((+) X_n^*)_1. Take x_k -> 0 weakly in W and x_k^* -> 0 weakly in W^* = V^** with
<x_k, x_k^*> = 1 for all k; pass to a subsequence so that (x_k^*) is a basic sequence with constant <= 2.
Fix m. By the principle of local reflexivity (for V, the span of x_1^*,...,x_m^* in V^** and the span of x_1,...,x_m in V^*)
there is a linear T_m : span(x_1^*,...,x_m^*) -> V, ||T_m|| <= 2, with <x_j, T_m x_k^*> = <x_j, x_k^*> for j, k <= m. Let P_L be the
norm one projection of V onto the first L summands; choose L_m with |<x_k, P_{L_m} T_m x_k^*> - 1| <= 1/m for k <= m.
Put u_k = (u_k^m)_m, u_k^m = P_{L_m} T_m x_k^* in Z_{L_m}^* for m >= k, and u_k^m = 0 for m < k. For finite scalar sequences
||sum a_k u_k|| <= 2 sup_m ||sum_{k <= m} a_k x_k^*|| <= 4 ||sum a_k x_k^*||. So x_k^* -> u_k extends to a bounded operator, and u_k -> 0 weakly
in (+)_{inf,m} Z_{L_m}^*. Let U be a free ultrafilter and v_k(z) = lim_{m, U} <x_k|_{first L_m coordinates}, z_m> for z in (+)_{inf,m} Z_{L_m}^*.
The map W -> ((+)_{inf,m} Z_{L_m}^*)^* defined by this formula is linear with norm <= 1, so v_k -> 0 weakly. But <v_k, u_k> = 1. Finally
(+)_{inf,m} Z_{L_m}^* is 1-complemented in (+)_{inf,m} Z_m^* (choose L_m strictly increasing). QED

## What it gives

Apply A to the sequence X_n^* : if (+)_inf X_n^* fails the DPP, then (+)_{inf,m} (X_1 + ... + X_m)_1 fails it. Hence:

* the answer to the question is YES for every sequence (X_n) whose finite l_1-sums (X_1 + ... + X_m)_1 are uniformly isomorphic to uniformly
  complemented subspaces of the spaces (X_i)_{i in I_m, inf}, I_m disjoint finite sets (for example X_n = l_1^n(E_n) with E_n
  1-complemented in E_{n+1});
* in general the only thing that can go wrong is the passage from (X_n) to finite l_1-sums:
  "(+)_inf X_n has the DPP" => "(+)_{inf,m} (X_1 + ... + X_m)_1 has the DPP"  implies a positive answer.

First test case: X_n = l_inf^n(l_1^n). (+)_inf X_n is a complemented subspace of l_inf(l_1) = (l_1(c_0))^*, which has the DPP by Bourgain's theorem in
the same paper. The question becomes: does (+)_inf l_1^n(l_inf^n) have the DPP?

## Why a negative answer looks possible

The passage from X to L^1(X) is exactly where the DPP is known to break down: as I remember it, M. Talagrand, "La propriete de Dunford-Pettis
dans C(K,E) et L^1(E)", Israel J. Math. 44 (1983), gives a space E with E^* Schur such that C([0,1],E) and L^1([0,1],E^*) fail the DPP (LEAD ONLY: not fetched,
not read). Weakly null sequences in an l_1-sum need not be weakly null coordinatewise with uniform control: the bad sets move with the coordinate.
So a natural plan for a counterexample is a finite dimensional, uniform version of Talagrand's space: X_n = l_inf^{N_n}(E_n^*) or X_n = E_n^* with multiplicity N_n,
E_n finite dimensional sections of E; then (+)_inf X_n^* fails the DPP, and what has to be proved is a uniform DPP for E_n^* (Schur is not enough,
because it is not a local property).
