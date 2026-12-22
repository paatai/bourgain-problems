# Addendum to CONSTRUCTOR-3.md: further consequences

Worker-generated (AI), not refereed; audited by another AI worker (AUDIT-3.md, Section 11); not checked by a human. 22 December 2026. Since version 5 of the paper, Corollary 3(b) and (c) are in the paper as Corollary 2(iv) (`CHANGES-PAPER-2.md`). Everything here depends on Theorem 1 of CONSTRUCTOR-3.md or on its proof; the notation is the same. This is
a separate file so that CONSTRUCTOR-3.md stays unchanged during its audit.


## A. Bourgain's problems on U in the Linear and Complex Analysis Problem Book

J. Bourgain, "Some questions on the structure of the space of uniformly convergent Fourier series", Problem 1.1 in Lecture Notes in Math. 1043 (1984), pp. 5-7, asks the
following. (I know this text only from extracts of scans with OCR errors; the words in brackets are restorations. The problem is also in the 1994 edition, LNM 1573, Problem 1.2, whose text I have
not seen.)

    PROBLEM 1: Does U* have any cotype [q] < ∞? Is U* of cotype 2?
    PROBLEM 2: Assume E a [ρ]-complemented subspace of U, of [finite] dimension n. Is it true that E contains [ℓ^∞_m]-subspaces for m ~ n? How well can E be embedded as a complemented
    subspace of ℓ^∞?

For the disc algebra A in place of U the answers are positive: A* has cotype 2, E contains ℓ^∞_m with m ~ n, and E is complemented in ℓ^∞ with a constant ≤ Cρlog n (Bourgain, Acta Math. 152 (1984)).

**Corollary 3.** Let C be the constant of Theorem 1. For every n ≥ 2 there is an n-dimensional subspace E of U that is the range of a projection of norm at most C and is C-isomorphic to ℓ^1_n. So:
(a) (Problem 1) U* has no finite cotype.
(b) (Problem 2, first question) If E contains a subspace that is λ-isomorphic to ℓ^∞_m, then m ≤ 8C²λ². So the answer is no: m does not grow with n.
(c) (Problem 2, second question) If v: E → ℓ^∞ and u: ℓ^∞ → E satisfy uv = id_E, then ‖u‖‖v‖ ≥ n^{1/2}/(K_GC). This is the worst possible order, since every n-dimensional space is the range of a
projection of norm at most n^{1/2} in a space ℓ^∞(Γ) that contains it (Kadec and Snobar).

*Proof.* Let J, Q be as in Theorem 1, and let E = J(ℓ^1_n). JQ is a projection of U onto E, ‖JQ‖ ≤ C, and J: ℓ^1_n → E has the inverse Q|_E. (a) is Corollary 2(a). (b) ℓ^1_n satisfies
(Σ‖x_i‖²)^{1/2} ≤ 8^{1/2}E‖Σε_ix_i‖ (Minkowski's inequality and Khintchine's inequality with the constant 2^{1/2}, applied to real and imaginary parts). Applied to the images in ℓ^1_n of the unit
vectors of ℓ^∞_m this gives m^{1/2} ≤ 8^{1/2}Cλ.
(c) The identity of ℓ^1_n is Q|_E·u·v·J. By Grothendieck's theorem every operator S: ℓ^∞ → ℓ^1_n satisfies π_2(S) ≤ K_G‖S‖. So π_2(id_{ℓ^1_n}) ≤ K_G‖Q‖‖u‖‖v‖‖J‖. And π_2(id_{ℓ^1_n}) ≥ n^{1/2}: this
is shown by the vectors x_i in the proof of Corollary 2(c). ∎


## B. The two-sided space

Let U(T) be the space of all continuous functions f on T with S_nf = Σ_{|k|≤n}f^(k)e(kt) → f uniformly, with the norm sup_{n≥0}‖S_nf‖_∞.

**Corollary 4.** Theorem 1 and Corollaries 2 and 3 hold for U(T) in place of U (with other absolute constants).

*Proof.* Use the same f_j; for an analytic polynomial the norms of U and U(T) coincide. Choose q in Section 6 so large that also q − κM > L for all κ in the spectra of the functions Φ^b, b ∈ {−1,0,1}^n. For
f ∈ U(T) put f_e(t) = f(t) + f(−t) and Λ'_j(f) = ∫f_e(t)e(−qt)H(t)ReΦ_j(Mt)dt. Then ‖f_e‖_∞ ≤ 2‖f‖, and for r > L

    ∫f_e(t)e(−rt)D_L(t)dt = Σ_{|j−r|≤L}( f^(j) + f^(−j) ) = S_{r+L}f(1) − S_{r−L−1}f(1),

which is at most 2‖f‖ in absolute value. So Step 3 gives Σ_j|Λ'_j(f)| ≤ 2(4+1)‖f‖ = 10‖f‖. Finally Λ'_i(f_j) = Λ_i(f_j): the function f_j(−t)e(−qt)H(t)ReΦ_i(Mt) has only negative frequencies if q is
large, because f_j(−t) has its frequencies in (−∞,0] and e(−qt)H(t)ReΦ_i(Mt) in (−∞,0). ∎


## C. The mechanism without U: two sup norms

The proof has a simple core that does not involve partial sums. For a finite abelian group G with normalized counting measure and X ≥ 1 let Z_X(G) be the space of all functions f on G with the norm

    ‖f‖ = max( ‖f‖_∞ , X‖f̂‖_∞ ).

The norm of the functional f ↦ ∫fg is ‖g‖_* = min{ ‖g_1‖_1 + X^{−1}‖g_2‖_A : g = g_1 + g_2 }, ‖g‖_A = Σ|ĝ|.

**Proposition 5.** For every n ≥ 2 there are a finite abelian group G and X ≥ 1 such that ℓ^1_n is C-complemented in Z_X(G), with C ≤ 8.

*Proof.* Let 𝓑, B and c_β be as in Section 4 of CONSTRUCTOR-3.md. Let p be an odd prime that is larger than all numbers |c_β(j)|, and let G = (Z/5Z)^n × F_p^𝓑. For (x,y) ∈ G put

    Φ_j(x,y) = e(x_j/5) φ_j(y),     φ_j(y) = Π_{β∈𝓑} e(c_β(j)y_β²/p).

For s ≢ 0 mod p all Fourier coefficients of y ↦ e(sy²/p) on F_p have the absolute value p^{−1/2} (Gauss sums), so the A-norm of this function is p^{1/2}; for s = 0 the A-norm is 1. So |Φ_j| = 1 and
|Φ̂_j| ≤ p^{−B/2}. We take X = p^{B/2}; then ‖Φ_j‖ ≤ 1 in Z_X(G). For |b| ≥ 2 we have ‖Φ^b‖_A ≤ p^{(B−1)/2}, because ⟨c_β,b⟩ = 0 for at least one β. Also ∫Φ^b = 0 for b ≠ 0, ∫Φ_iconj Φ_j = δ_{ij} and ∫Φ_iΦ_j = 0
for all i, j, because of the variables x_j. For θ ∈ {±1}^n let P_θ = Π(1 + θ_jReΦ_j) ≥ 0. As in (6.3)

    Σ_jθ_jReΦ_j = P_θ − Σ_{|b|≠1}θ^b2^{−|b|}Φ^b,     so     ‖Σ_jθ_jReΦ_j‖_* ≤ 1 + p^{−B/2}(1 + 3^np^{(B−1)/2}) ≤ 2

for p large. Hence Σ_j|∫f·ReΦ_j| ≤ 4‖f‖ for f ∈ Z_X(G) (real and imaginary parts), while ∫Φ_iReΦ_j = ½δ_{ij}. So x ↦ Σx_jΦ_j and f ↦ (2∫f·ReΦ_j)_j give the claim. ∎

So the space of functions on a finite group with the maximum of just two sup norms, that of f and a multiple of that of f̂, contains uniformly complemented copies of ℓ^1_n, and the dual norms
inf{‖g_1‖_1 + X^{−1}‖ĝ_2‖_{ℓ^1}} do not have a uniform finite cotype. CONSTRUCTOR-3.md transfers this to U: a function e(qt)χ(t)g(Mt) has a norm in U of at most sup_K‖P_{≤K}g‖_∞ + 5X_L‖ĝ‖_∞, and for M large the functionals
f ↦ ∫f(t)e(−qt)H(t)g(Mt)dt have norms at most about ‖g‖_* with X = X_L/2. The windows are needed only for the partial sums of g.
