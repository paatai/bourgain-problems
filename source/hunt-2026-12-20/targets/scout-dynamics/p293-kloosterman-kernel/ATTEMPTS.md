# P293 — attempts that did not lead to a proof

1. Rigorous disproof at x = 0 via M_0 + R_Q with a bound R_Q = o(M_0). Failed: R_Q is a sum over moduli q ∈ [Q,2Q] of Salié-type sums (dual frequencies m ≠ 0). The Weil bound for each q gives |R_Q| ≲ M_0 up to constants (same order), not o(M_0). Worse, terms with |m|² a nonzero square are coherent (they equal 2cos(2πLs/p) for prime p, see `scripts/salie_check.py`), so R_Q is genuinely of the order of M_0, and for n = 5 it cancels most of M_0 numerically.

2. Lower bound through a test function, ‖K^Q‖_∞ ≥ |⟨K^Q, ψ⟩|/‖ψ‖_1, with ψ a bump of width 1/N or 1/Q at 0, or ψ the sphere kernel of another radius λ'. Failed: averaging in x at any scale ≥ 1/Q does not remove the m ≠ 0 dual frequencies (their x-shifts m/q are ≍ 1/N); the choice ψ = K_{λ'} gives only ≈ N^{(n−4)/2} at Q = N.

3. Averaging over λ = L², L in a dyadic range, to complete the congruence sums. Failed: the moduli d ≍ Q ≥ N are as large as the range of L, so the sums stay incomplete (same obstacle as in 1).

4. Moving to Q = N^{1+δ}, δ < 1/(2n−1), where M_0 still exceeds Q^{(n−2)/2} by N^{(1−δ(2n−1))/2}. Not useful: the number of relevant dual frequencies grows (|m_j| ≲ N^δ), and the non-square terms still need cancellation of Σ_q Σ_{ν² ≡ m̃ (q)} e(Lν/q) at frequency L ≍ q^{1−δ'}, outside the range of the Hooley / Duke–Friedlander–Iwaniec type theorems I know (they allow only small frequencies).

5. Not tried for lack of time: computing all coherent terms (|m|² ∈ {0, 1, 4, 9, …}) as an explicit asymptotic K^Q(0) ≈ Q^{(n−1)/2}F_n(Q/N) and comparing F_n with the data; this would explain the n = 5 cancellation and sharpen the numerical claim, but not prove it.
