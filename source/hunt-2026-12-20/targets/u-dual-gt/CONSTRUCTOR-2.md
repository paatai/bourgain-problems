# P032, part 2: if U* has the Grothendieck property, then U* has cotype 2

> **Note added later.** The question was answered later, in the negative: see CONSTRUCTOR-3.md and papers/p032-uniformly-convergent-taylor-series-dual.pdf. U* has neither the Grothendieck property nor finite cotype. So the implication "Grothendieck property implies cotype 2" for U* is empty. Lemma 1 (complemented copies of l^infinity_n(U) in U), its corollary and Proposition 2 do not depend on the answer.

**REMARK (conditional statement).** This does not answer Bourgain's question whether U* has the Grothendieck property (GP), and it does not
reduce the question to one about cotype: cotype 2 of U* would not give (GP). Shown here: *if* U* has (GP), *then* U* has cotype 2. Whether
U* has cotype 2, or at least a finite cotype, is also a question of Bourgain (Lecture Notes in Math. 1043 (1984), Problem 1.1). So a positive
answer to P032 would answer that question positively, and a proof that U* does not have cotype 2 would answer P032 negatively.

*What is known.* The implication is a known principle. Kislyakov (Algebra i Analiz 7:1 (1995), p. 65) states: if every operator from Y to L^1
is 2-summing and Y contains uniformly complemented copies of (Y ⊕ ... ⊕ Y)_∞ (n summands, n = 1, 2, ...), then Y* has cotype 2. The argument
is due to T. Figiel and G. Pisier; see Bourgain, Acta Math. 152 (1984), Proposition 2.9, for spaces X ≅ (X ⊕ X ⊕ ...)_1. So Theorem 3 below is
this principle together with Lemma 1. Lemma 1 (the complemented copies in U) was not found in the literature; for the disc algebra A one
has even A ≅ (A ⊕ A ⊕ ...)_{c_0} (Wojtaszczyk, quoted by Bourgain, loc. cit., Proposition 2.10(ii)). For general spaces it is an open problem
whether (GP) implies cotype 2 (Kislyakov, Algebra i Analiz 3:4 (1991), p. 59), so something like Lemma 1 is needed.

Worker-generated (AI), not refereed. Lemma 1 and its proof were found by another AI worker of the same project and are written out
here in full. Written 22 December 2026, audited on the same day by a further AI worker ("valid with minor fixes") and revised after
the audit (last section).

Notation: U is the space of f in the disc algebra with uniformly convergent Taylor series, ‖f‖_U = sup_n‖S_nf‖_∞.
f^(k) is the k-th Taylor coefficient, S_j f = Σ_{k≤j} f^(k)ζ^k, S_{−1}f = 0. (GP) is Bourgain's Grothendieck property: X has (GP) if every
bounded operator X → ℓ² is 1-summing. By the closed graph theorem there is then a constant C with π_1(v) ≤ C‖v‖ for all v: X → ℓ²; we
call C a (GP)-constant of X. ℓ^∞_n(U) is U^n with the norm max_l‖f_l‖_U, and ℓ^1_n(X) is X^n with the norm Σ_l‖x_l‖.


## Lemma 1. ℓ^∞_n(U) is complemented in U, with a constant that does not depend on n

**Lemma 1.** For every n ≥ 1 there are linear operators J: ℓ^∞_n(U) → U and P: U → ℓ^∞_n(U) with PJ = I, ‖J‖ ≤ 3, ‖P‖ ≤ 3.

*Proof.* For m ≥ 1 let F_m(ζ) = Σ_{|k|<m} (1 − |k|/m) ζ^k = (1/m)|Σ_{0≤k<m} ζ^k|² be the Fejér kernel. So F_m ≥ 0, ∫F_m = 1, F_m(1) = m,
and F_m(ζ) = 0 if ζ^m = 1, ζ ≠ 1. Fix n and put

    z_l = e^{2πil/n}  (0 ≤ l < n),     N = 2n²,     M = 4N,     φ_l(ζ) = (1/n) ζ^{(2l+1)n} F_n(ζ z̄_l).

*Properties of the φ_l.*
(1) Σ_l|φ_l(ζ)| = (1/n)Σ_lF_n(ζz̄_l) = 1 for ζ ∈ T, because Σ_l z̄_l^k = 0 for 0 < |k| < n.
(2) φ_l(z_i) = δ_{il}: z_i^{(2l+1)n} = 1, F_n(1) = n, and F_n vanishes at the n-th roots of unity ≠ 1.
(3) φ_l has its spectrum in [2ln+1, (2l+2)n−1]. So the spectra of φ_0, ..., φ_{n−1} are disjoint, increasing, and contained in [1, N−1].
(4) |S_jφ_l| ≤ (1/n)Σ_{|k|<n}(1 − |k|/n) = 1 on T for all j.
(5) ‖Σ_l a_lφ_l‖_U ≤ 2 max|a_l| for scalars a_l. By (3) a partial sum of Σa_lφ_l is Σ_{l<l_0}a_lφ_l + a_{l_0}S_jφ_{l_0} for some l_0 and j;
    now use (1) and (4).

*The operator J.* For f = (f_0, ..., f_{n−1}) ∈ ℓ^∞_n(U) put

    (Jf)(ζ) = Σ_l φ_l(ζ) f_l(ζ^M) = Σ_{k≥0} ζ^{kM} b_k(ζ),      b_k = Σ_l f_l^(k) φ_l.

b_k has its spectrum in [1, N−1] and N < M, so the blocks kM + [1, N−1] are disjoint and increasing. For k ≥ 0 and 0 ≤ j < M

    S_{kM+j}(Jf)(ζ) = Σ_l φ_l(ζ) (S_{k−1}f_l)(ζ^M) + ζ^{kM} S_jb_k(ζ).

By (1) the first term is at most max_l‖f_l‖_U in modulus. By (5) the second one is at most 2max_l|f_l^(k)| ≤ 2max_l‖f_l‖_U. So all partial
sums of Jf are bounded by 3max_l‖f_l‖_U. For k → ∞ the first term converges uniformly to Σ_lφ_l(ζ)f_l(ζ^M), because the Taylor
series of the finitely many f_l converge uniformly, and the second one tends to 0 uniformly, because f_l^(k) → 0. So Jf ∈ U and ‖J‖ ≤ 3.

*The operator P.* Let V = 2F_{2N} − F_N. So V^(k) = 1 for |k| ≤ N and V^(k) = 0 for |k| ≥ 2N. For g ∈ U, 0 ≤ i < n and w ∈ T put

    (Pg)_i(w) = (1/M) Σ_{ζ^M=w} g(ζ) V(z_iζ̄).

Norm: for m ≤ M we have (1/M)Σ_{ζ^M=w}F_m(z_iζ̄) = 1, since (1/M)Σ_{ζ^M=w} ζ^k = 0 unless M divides k, and only k = 0 occurs in
|k| < m ≤ M. Hence |(Pg)_i(w)| ≤ ‖g‖_∞ (1/M)Σ_{ζ^M=w}(2F_{2N}+F_N)(z_iζ̄) = 3‖g‖_∞.
Coefficients: for g = ζ^m, (1/M)Σ_{ζ^M=w} ζ^mV(z_iζ̄) = Σ_{|k|<2N, M | m−k} V^(k)z_i^k w^{(m−k)/M}. Since 2N = M/2, at most one k occurs in
the sum. By linearity and continuity, for all g ∈ U and all integers K

    (6)   (Pg)_i^(K) = Σ_{|k|<M/2} g^(KM+k) V^(k) z_i^k.

For K < 0 all indices KM + k are negative, so (Pg)_i^(K) = 0 and (Pg)_i is analytic. Let K ≥ 0 and L = KM + M/2. In (6), the coefficients
with number K' ≤ K use only g^(m) with m < L, and those with K' > K use only g^(m) with m > L. So S_K(Pg)_i = (P S_Lg)_i, and therefore
‖S_K(Pg)_i‖_∞ ≤ 3‖S_Lg‖_∞ ≤ 3‖g‖_U. Likewise ‖S_K(Pg)_i − S_{K'}(Pg)_i‖_∞ ≤ 3‖S_Lg − S_{L'}g‖_∞ → 0 as K, K' → ∞, since g ∈ U. So
(Pg)_i ∈ U and ‖P‖ ≤ 3.

*PJ = I.* Let f ∈ ℓ^∞_n(U) and K ≥ 0. The spectrum of Jf lies in the union of the blocks K'M + [1, N−1]. An index KM + k with |k| < M/2 =
2N lies in such a block only for K' = K: for K' < K we have K'M + N − 1 < KM − 3N, and for K' > K we have K'M + 1 > KM + 4N. So by (6)
and V^(k) = 1 for |k| ≤ N

    (PJf)_i^(K) = Σ_{1≤k≤N−1} b_K^(k) z_i^k = b_K(z_i) = Σ_l f_l^(K) φ_l(z_i) = f_i^(K). ∎

**Corollary.** For every n the operators P*: ℓ^1_n(U*) → U* and J*: U* → ℓ^1_n(U*) satisfy J*P* = I and have norms at most 3. So ℓ^1_n(U*) is
9-complemented in U*, uniformly in n. (The dual of ℓ^∞_n(U) is ℓ^1_n(U*).)


## Proposition 2 (Figiel-Pisier). Uniform (GP) for ℓ^1_n(X) implies cotype 2

This is the argument of Figiel and Pisier. Bourgain (Acta Math. 152, Proposition 2.9) refers for it to their paper in C. R. Acad. Sci. Paris 279
(1974), 611-614, and to the end of Wojtaszczyk's paper in Duke Math. J. 46 (1979), 635-644. The proof is repeated here because we need it
with a uniform constant for the spaces ℓ^1_n(X), not only for X ≅ (X ⊕ X ⊕ ...)_1.

**Proposition 2.** Let X be a Banach space and C a constant such that π_1(v) ≤ C‖v‖ for all n and all bounded v: ℓ^1_n(X) → ℓ². Then for all
x_1, ..., x_N ∈ X

    ( Σ_i ‖x_i‖² )^{1/2} ≤ 2C E‖Σ_i ε_ix_i‖        (ε_i independent random signs).

*Proof.* Let x_i ≠ 0. Choose ξ_i ∈ X* with ‖ξ_i‖ = 1 and ξ_i(x_i) = ‖x_i‖. Let Ω = {−1,1}^N with the uniform probability; ε_1, ..., ε_N are the
coordinates. L^1(Ω;X) is isometric to ℓ^1_n(X), n = 2^N. For a ∈ ℓ²_N with |a|_2 ≤ 1 let

    v_a: L^1(Ω;X) → ℓ²_N,      v_a(F) = ( a_i ξ_i(E[ε_iF]) )_i.

|ξ_i(E[ε_iF])| ≤ E‖F‖ for every i, so ‖v_a‖ ≤ 1 and π_1(v_a) ≤ C. We test this with F_i = ε_ix_i, i = 1, ..., N. Since E[ε_jε_i] = δ_{ij},
v_a(F_i) = a_i‖x_i‖e_i. For the weak ℓ^1-norm of (F_i) let G be in the unit ball of the dual space L^∞(Ω;X*). For suitable complex
numbers δ_i of modulus 1

    Σ_i |E⟨G, ε_ix_i⟩| = |E⟨G, Σ_i δ_iε_ix_i⟩| ≤ E‖Σ_i δ_iε_ix_i‖ ≤ 2E‖Σ_i ε_ix_i‖.

The last step is the contraction principle, applied to the real and imaginary parts of the δ_i. So Σ_i|a_i|‖x_i‖ = Σ_i|v_a(F_i)| ≤
2C E‖Σε_ix_i‖. Take the supremum over a. ∎


## Theorem 3. The question is equivalent to its version with cotype 2

**Theorem 3.** If U* has (GP) with constant C, then U* has cotype 2: (Σ_i‖φ_i‖²)^{1/2} ≤ 18C E‖Σ_iε_iφ_i‖ for φ_i ∈ U*. So the following are
equivalent:
(i) U* has the Grothendieck property (Bourgain's question);
(ii) U* has the Grothendieck property and cotype 2;
(iii) every bounded operator from U to L^1 is 2-summing, and U* has cotype 2.

*Proof.* Let v: ℓ^1_n(U*) → ℓ² be bounded. By the Corollary v = (vJ*)P*, and vJ*: U* → ℓ². So π_1(v) ≤ π_1(vJ*)‖P*‖ ≤ C‖v‖‖J*‖‖P*‖ ≤ 9C‖v‖.
Proposition 2 with X = U* gives the first statement. (i) ⇔ (ii) is clear now. (i) ⇔ "every bounded operator from U to L^1 is 2-summing" is
Lemma 0 of CONSTRUCTOR.md. ∎

**A more concrete form of the question.** By Kislyakov 1995, p. 65 (quoted there from Pisier's book on factorization of operators), the space
Y* has (GP) and cotype 2 if and only if there is C such that every finite rank operator from the span Rad ⊂ L^1 of the Rademacher functions
to Y extends to an operator from L^1 to Y with norm at most C times the original norm. By Theorem 3, for Y = U this extension property is
equivalent to a positive answer to P032.

**What this does not give.** It does not decide whether U* has cotype 2 or finite cotype. For finite cotype Lemma 1 is not needed: every
space X with (GP) has finite cotype. Otherwise X contains the spaces ℓ^∞_N, N = 1, 2, ..., uniformly and hence uniformly complemented. So
π_1(v) ≤ C'‖v‖ would hold for all N and all v: ℓ^∞_N → ℓ², with C' independent of N. But the normalized discrete Fourier transform v(f) =
(N^{−1}Σ_xf(x)e^{−2πikx/N})_k has ‖v‖ ≤ 1, and the N point masses have the weak ℓ^1-norm 1 and images of norm N^{−1/2}, so π_1(v) ≥ N^{1/2}.


## Where to attack

1. Lemma 1, (4) and (5): only one block φ_{l_0} is cut by a partial sum; all blocks before it appear completely, and (1) bounds them.
2. The two terms in the formula for S_{kM+j}(Jf): the first one is a partial sum of f_l in the variable ζ^M. That is where the U-norm (and
   not only the sup norm) of f_l is used.
3. (6): the window |k| < M/2 of one coefficient K does not overlap with the window of K+1. That is why S_K(Pg)_i depends only on
   S_{KM+M/2}g.
4. Proposition 2: the constant for the complex weak ℓ^1-norm (factor 2). It is not needed for real scalars.


## Sources

Read at the places given: Bourgain, Proc. ICM 1983, pp. 945 and 948; Bourgain, Acta Math. 152 (1984), 1-48, Propositions 2.9, 2.10, Corollary
2.11; Kislyakov, Algebra i Analiz 3:4 (1991), 1-77, p. 59; Kislyakov, Algebra i Analiz 7:1 (1995), 62-91, p. 65. Bourgain's Problem 1.1 (Some
questions on the structure of the space of uniformly convergent Fourier series, Lecture Notes in Math. 1043 (1984), 5-7) is known to me only
from text extracts of scans, not from the printed page. Not read: the papers of Figiel-Pisier and Wojtaszczyk, Pisier's book.


## Changes after the audit

The audited first version has the sha256 d5955fb822d1be9d86aa36127f9ec7fd1ca7e8a0319c1836658a9afbe82e8275. All its steps were found correct, with
the stated constants. The statements and proofs of Lemma 1, Proposition 2 and Theorem 3 are unchanged. Changes:
1. Theorem 3 is attributed to the principle in Kislyakov 1995, p. 65; the open general problem is mentioned.
2. The sources of Proposition 2 are given.
3. Bourgain's Problem 1.1 is mentioned.
4. "It says nothing about finite cotype" was replaced by the correct statement, with the reason.
5. "REDUCTION" was replaced by "REMARK (conditional statement)".
6. References to internal files were removed. The paragraph on the extension property was added, following a suggestion of the auditor.
