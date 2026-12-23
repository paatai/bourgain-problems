# P032: a remark on operators from U into spaces of cotype 2

> **Note added later.** The question was answered later, in the negative: see CONSTRUCTOR-3.md and papers/p032-uniformly-convergent-taylor-series-dual.pdf. Where this file says that the question is open, it is out of date. The theorem of this file does not depend on the answer.

**REMARK, NOT AN ANSWER.** Bourgain's question "does U* have the Grothendieck property?" stays open. Shown here: let Y be a Banach
space of cotype 2 and let T: U → Y be a 2-summing operator that has a Pietsch measure on {0,1,...,∞} × T (for the embedding
f ↦ (S_nf)_n) whose marginal on the circle has a density w ∈ L^p, p > 1. Then

    π_2(T) ≤ C(p,ε,Y) ‖w‖_p^ε ‖T‖      for every ε > 0                                          (Theorem 1).

This bound is uniform only for classes of operators for which ‖w‖_p stays bounded, for example for the rotation-invariant operators,
which satisfy π_2(T) ≤ C(Y)‖T‖ (Corollary 2). For a general operator Theorem 1 gives no new bound (Section 5).

*What is known.* No novelty is claimed. Theorem A below is in print up to wording: it is the operator form of an interpolation formula
of Kislyakov and Xu (1996) and, in dual form, a proposition of Kislyakov (1988). It follows in a few lines from Vinogradov's weak-type
inequality for functionals on U (1976). The step from Theorem A to Theorem 1 is the usual extrapolation argument (Maurey, Bourgain,
Pisier). Corollary 2 is known for multipliers into sequence spaces with an unconditional canonical basis. Details in Section 6.

Worker-generated (AI), not refereed. Written 22 December 2026, audited on the same day by a second AI worker ("valid with minor
fixes") and revised after the audit (Section 7).


## 0. The question and its exact form

U is the space of all f in the disc algebra whose Taylor series converges uniformly on the circle T, with the norm
‖f‖_U = sup_{n≥0} ‖S_n f‖_∞, S_n f = Σ_{k≤n} f^(k) z^k. Bourgain (ICM 1983, p. 948): "It is not known whether or not U* has the
Grothendieck property." By his definition (p. 945) a Banach space X has the Grothendieck property (GP) if B(X, ℓ²) = Π_1(X, ℓ²).
So the question is whether U* is a GT space in Pisier's terminology.

**Lemma 0** (known: Kislyakov 1991, Theorem 3.2.1). For a Banach space X the following are equivalent: (i) X* has (GP); (ii) every
bounded operator X → L^1 is 2-summing.

So the question is: *is every bounded operator from U to L^1 2-summing?* The space L^1 has cotype 2. The statements below treat
operators from U into an arbitrary space Y of cotype 2. By the closed graph theorem (ii) gives a constant C with π_2(T) ≤ C‖T‖ for
all T: X → L^1, where the measure space is arbitrary; similarly for (i).

*Proof of Lemma 0 (for completeness).* (i) ⇒ (ii). Let π_1(v) ≤ C‖v‖ for all v: X* → ℓ²_m and all m. Let T: X → ℓ^1_n. Since π_2(T) is the
supremum of π_2(Tu) over all m and all u: ℓ²_m → X with ‖u‖ ≤ 1, fix such a u and put R = u*T*: ℓ^∞_n → ℓ²_m. Then π_1(R) ≤ π_1(u*)‖T‖ ≤
C‖T‖. By Pietsch there is a probability measure μ on {1,...,n} with ‖Rx‖ ≤ C‖T‖ ∫|x|dμ. So R = Bj, where j: ℓ^∞_n → L^1(μ) is the
canonical map and ‖B‖ ≤ C‖T‖. Taking adjoints, Tu = j*B* with j*: L^∞(μ) → ℓ^1_n, j*g = gμ. For g_1, ..., g_M ∈ L^∞(μ)

    Σ_k ‖g_kμ‖² = Σ_k ( ∫|g_k|dμ )² ≤ ∫ Σ_k|g_k|² dμ ≤ ‖Σ_k|g_k|²‖_∞,

so π_2(j*) ≤ 1 and π_2(Tu) ≤ C‖T‖. Hence π_2(T) ≤ C‖T‖ for all T: X → ℓ^1_n. For T: X → L^1(ν) and finitely many x_i apply this to E T,
where E is the conditional expectation onto a finite algebra of sets of finite measure (restricted to a set of finite measure), and
let the algebra increase.

(ii) ⇒ (i). Let π_2(T) ≤ C'‖T‖ for all T: X → L^1. First let v = u* with u: ℓ²_m → X. Let x_1*, ..., x_N* ∈ X* with Σ_i|x_i*(x)| ≤ 1
for ‖x‖ ≤ 1, and w: X → ℓ^1_N, wx = (x_i*(x))_i. So ‖w‖ ≤ 1. Choose unit vectors h_i ∈ ℓ²_m with x_i*(uh_i) = ‖u*x_i*‖ and let
B: ℓ^1_N → ℓ²_m, Be_i = h_i. Then Bwu: ℓ²_m → ℓ²_m has the trace Σ_i x_i*(uh_i) = Σ_i ‖u*x_i*‖. By Pietsch, wu = A'i, where
i: ℓ²_m → L²(μ') is the canonical map for a probability measure μ' on the unit ball of (ℓ²_m)*, with Hilbert-Schmidt norm at most 1, and
A': L²(μ') → ℓ^1_N has norm ‖A'‖ ≤ π_2(wu). The operator BA' between Hilbert spaces has the Hilbert-Schmidt norm π_2(BA') ≤
π_2(B)π_2(wu). So the trace is at most π_2(B)π_2(wu) ≤ K_G C'‖u‖, because π_2(B) ≤ π_1(B) ≤ K_G by Grothendieck's theorem. This is
π_1(u*) ≤ K_G C'‖u‖ (the weak 1-norm of (x_i*) in X* can be computed on the unit ball of X). A general v: X* → ℓ²_m coincides on given
x_1*, ..., x_N* with some u*, ‖u‖ ≤ (1+ε)‖v‖, by local reflexivity. A general v: X* → ℓ² is the pointwise limit of its first m
coordinates. ∎


## 1. Notation and inputs

m is the normalized Lebesgue measure on T; L^p = L^p(T, m); f^(k) are the Fourier coefficients; P_+ is the Riesz projection.

K = N* × T with N* = {0, 1, 2, ...} ∪ {∞} (one-point compactification), S_∞ f = f. For f ∈ U the function (Jf)(n,ζ) = S_nf(ζ) is
continuous on K, and J: U → C(K) is an isometric embedding. So by Pietsch, for every 2-summing T: U → Y there is a probability measure
μ on K with

    (1.1)   ‖Tx‖² ≤ π_2(T)² ∫_K |Jx|² dμ       for all x ∈ U.

σ_N is the N-th Fejér mean. It commutes with S_n and with rotations, it is a contraction on every L^p and on U, and σ_N x → x in U for
every x ∈ U: the set {S_nx : n ∈ N*} is compact in C(T), and σ_N → id uniformly on compact subsets of C(T). So polynomials are
dense in U.

Inputs.

(CH) (Carleson-Hunt) For 1 < p < ∞ there is c_p with ‖sup_{n∈N*}|S_nx|‖_p ≤ c_p‖x‖_p for all analytic polynomials x. We choose c_p so
large that also ‖P_+φ‖_p ≤ c_p‖φ‖_p (M. Riesz).

(V) (Vinogradov) There is C_V such that for every F ∈ U* with F(z^k) = 0 for all large k the polynomial g(ζ) = Σ_k F(z^k)ζ^k satisfies

    sup_{s>0} s·m{|g| > s} ≤ C_V ‖F‖_{U*}.

This is Theorem II(a) of Vinogradov 1976. There it is stated for G(z) = Σ_n z^n ∫ ζ̄^n(1−ζ̄z)^{−1}dμ_n(ζ), |z| < 1, with the bound
C Σ_n‖μ_n‖ on every circle |z| = ρ < 1. The two forms agree: f ↦ (R_nf)_n, R_nf = f − S_{n−1}f, embeds U into c_0(C(T)), and ‖f‖_U ≤
2 sup_n‖R_nf‖_∞. So by the Hahn-Banach theorem F(f) = Σ_n ∫R_nf(ζ̄)dμ_n(ζ) with Σ_n‖μ_n‖ ≤ 2‖F‖. Hence F(z^k) = Σ_{n≤k}∫ζ̄^k dμ_n(ζ) and g = G.

(M) (Maurey) Let S be an operator from a Banach space into a space Y of cotype 2 and let 2 < q < ∞. Then π_2(S) ≤ B_q C_2(Y) π_q(S), where
B_q is the constant of Khintchine's inequality in L^q and C_2(Y) is the cotype 2 constant of Y.


## 2. Statements

**Theorem A.** Let 1 < r < q < ∞. Let Y be a Banach space, T: U → Y a bounded operator, and suppose that ‖Tx‖ ≤ D‖x‖_{L^r} for all
analytic polynomials x. Then

    ‖Tx‖ ≤ C(r,q) ‖T‖^{1−r/q} D^{r/q} ‖x‖_{L^q}      for all x ∈ U.

In particular T is q-summing with π_q(T) ≤ C(r,q)‖T‖^{1−r/q}D^{r/q}. If Y has cotype 2 and q > 2, then also
π_2(T) ≤ B_qC_2(Y)C(r,q)‖T‖^{1−r/q}D^{r/q}.

**Theorem 1.** Let Y be a Banach space of cotype 2, let T: U → Y be 2-summing and let μ be a probability measure on N* × T with (1.1).
Suppose that the image of μ under (n,ζ) ↦ ζ has a density w ∈ L^p(T), 1 < p ≤ ∞. Then for every ε > 0

    π_2(T) ≤ C ‖w‖_p^ε ‖T‖,

where C depends only on p, ε and the cotype 2 constant of Y.

**Corollary 2 (rotation-invariant operators).** Let Y have cotype 2, and let T: U → Y be a bounded operator with ‖T(f_η)‖ = ‖Tf‖ for all
f ∈ U and η ∈ T, where f_η(z) = f(ηz). Then ‖Tf‖ ≤ C(Y) ‖T‖ ‖f‖_{L²} for all f ∈ U. In particular T is 2-summing with π_2(T) ≤
C(Y)‖T‖.

(The number 3 is not used: Corollary 3 of the first version was trivial, see Section 7.)

**Corollary 4 (averages over rotations, every operator).** Let Y have cotype 2 and let T: U → Y be bounded. Then for every f ∈ U

    ( ∫_T ‖T(f_η)‖² dm(η) )^{1/2} ≤ C(Y) ‖T‖ ‖f‖_{L²}.

Remarks. (a) In Theorem 1 the only point is that C does not depend on T: π_2(T) < ∞ is assumed. For Bourgain's question one needs a
bound that does not depend on w at all.
(b) Corollaries 2 and 4 have no a priori hypothesis that T is 2-summing. For a Hilbert space Y they are Parseval's identity.
(c) Corollary 2 is false without cotype 2: for q > 2 the inclusion U → L^q is bounded and rotation-invariant, but it is not
bounded for the L²-norm.
(d) For the disc algebra in place of U, and with no condition on μ, the bound π_2(T) ≤ C(Y)‖T‖ is Bourgain's theorem (Kislyakov
1991, Theorem 1.4.5).


## 3. Proof of Theorem A

Let T ≠ 0; then D > 0. Fix N and y* ∈ Y* with ‖y*‖ ≤ 1, and put F = y*∘T∘σ_N. So F ∈ U*, ‖F‖ ≤ ‖T‖, and F(z^k) = 0 for k > N. Let
g(ζ) = Σ_{k≤N} F(z^k)ζ^k. Then for x ∈ U

    (3.1)   y*(Tσ_Nx) = F(x) = Σ_{k≤N} x^(k)F(z^k) = ∫ x(ζ) g(ζ̄) dm(ζ).

(a) By (V), m{|g| > s} ≤ A/s for all s > 0, with A = C_V‖T‖.

(b) ‖g‖_{r'} ≤ B with B = c_rD: for a trigonometric polynomial φ

    |∫ φ(ζ)g(ζ̄)dm| = |∫ (P_+φ)(ζ)g(ζ̄)dm| = |y*(Tσ_NP_+φ)| ≤ D‖σ_NP_+φ‖_r ≤ c_rD‖φ‖_r.

(c) We have 1 < q' < r'. If g ≠ 0, then for every λ > 0

    ∫|g|^{q'}dm = q'∫_0^∞ s^{q'−1}m{|g|>s}ds ≤ (q'/(q'−1)) A λ^{q'−1} + (q'/(r'−q')) B^{r'} λ^{q'−r'}.

For λ^{r'−1} = B^{r'}/A this gives ‖g‖_{q'} ≤ C(r,q) A^{1−r/q}B^{r/q}. (The exponent of B is (1/q')·r'(q'−1)/(r'−1) = r/q, and that of A is
(1/q')(1 − (q'−1)/(r'−1)) = 1/q' − (r−1)/q = 1 − r/q.)

By (3.1) and Hölder's inequality |y*(Tσ_Nx)| ≤ ‖x‖_q‖g‖_{q'}. Take the supremum over y* and let N → ∞; since σ_Nx → x in U, the first
statement follows. For the second one let x_1, ..., x_M ∈ U with Σ_i|φ(x_i)|^q ≤ 1 for all φ in the unit ball of U*. The evaluations at the
points of T belong to this ball, so Σ_i‖x_i‖_q^q = ∫Σ_i|x_i|^q dm ≤ 1. So the inclusion U → L^q has the q-summing norm at most 1. The third
statement follows from (M). ∎


## 4. Proofs of Theorem 1 and of the corollaries

**Proof of Theorem 1.** Let r = 2p' ∈ [2,∞) and let x be an analytic polynomial. By (1.1), Hölder's inequality and (CH)

    ‖Tx‖² ≤ π_2(T)² ∫ sup_n|S_nx|² w dm ≤ π_2(T)² ‖w‖_p ‖sup_n|S_nx|‖_r² ≤ c_r² π_2(T)² ‖w‖_p ‖x‖_r².

So the hypothesis of Theorem A holds with D = c_rπ_2(T)‖w‖_p^{1/2}. For q > r we get

    π_2(T) ≤ C ‖T‖^{1−r/q} ( π_2(T)‖w‖_p^{1/2} )^{r/q},       C = C(p, q, C_2(Y)).

Since π_2(T) < ∞, we can divide: π_2(T) ≤ C' ‖w‖_p^{r/(2(q−r))} ‖T‖. As ‖w‖_p ≥ ‖w‖_1 = 1, it suffices to choose q so large that
r/(2(q−r)) ≤ ε. ∎

**Proof of Corollary 2.** T_N = Tσ_N: U → Y has finite rank, so it is 2-summing; ‖T_N‖ ≤ ‖T‖, and ‖T_N(f_η)‖ = ‖T_Nf‖ since σ_N commutes with
rotations. Let μ be a measure as in (1.1) for T_N and let ν be its image on N*. We have S_n(f_η)(ζ) = S_nf(ηζ). So for all η

    ‖T_Nf‖² = ‖T_N(f_η)‖² ≤ π_2(T_N)² ∫ |S_nf(ηζ)|² dμ(n,ζ).

Averaging over η ∈ T we see that (1.1) holds for T_N with ν×m in place of μ. The image of ν×m on T has the density w = 1. By Theorem 1 (p = ∞,
ε = 1) π_2(T_N) ≤ C(Y)‖T_N‖ ≤ C(Y)‖T‖. Therefore

    ‖T_Nf‖² ≤ π_2(T_N)² ∫ ‖S_nf‖²_{L²} dν(n) ≤ C(Y)²‖T‖²‖f‖²_{L²}.

Let N → ∞. The last statement follows since the inclusion U → L² has the 2-summing norm at most 1. ∎

**Proof of Corollary 4.** For f ∈ U the map η ↦ f_η from T to U is continuous (this is clear for polynomials, they are dense, and rotations are
isometries of U). So (T~f)(η) = T(f_η) defines an operator T~: U → L²(T;Y) with ‖T~‖ ≤ ‖T‖. We have (T~(f_ξ))(η) = (T~f)(ξη), so ‖T~(f_ξ)‖ =
‖T~f‖. The space L²(T;Y) has cotype 2 (integrate the cotype inequality of Y over T). Apply Corollary 2 to T~. ∎


## 5. What this does and does not settle

What follows for a possible counterexample. Let Y_i be spaces of cotype 2 with uniformly bounded cotype 2 constants (for example
Y_i = L^1), and T_i: U → Y_i with ρ_i = π_2(T_i)/‖T_i‖ → ∞. Then the T_i are not all rotation-invariant, and for every choice of Pietsch
measures with marginals w_i and every p > 1, ‖w_i‖_p tends to infinity faster than any power of ρ_i (‖w_i‖_p = ∞ if w_i is not in L^p).

Not settled:
- Bourgain's question. Nothing here decides whether U* has the Grothendieck property.
- The condition w ∈ L^p alone means nothing; only the size of ‖w‖_p matters. Let V_N be a de la Vallée Poussin kernel: V_N^(k) = 1 for
  |k| ≤ N, ‖V_N‖_1 ≤ 3, ‖V_N‖_∞ ≤ CN. If μ is a Pietsch measure for T_N = Tσ_N, then ‖T_Nx‖² = ‖T_N(x∗V_N)‖² ≤ 3π_2(T_N)²∫|S_nx|²dμ', where μ' is the
  convolution of μ with |V_N| in the circle variable. It has mass at most 3, and its marginal has a density at most CN. So up to an
  absolute constant every T_N is in the class of Theorem 1 (and π_2(T) ≤ sup_Nπ_2(T_N)), but the resulting bound C_εN^ε‖T‖ is worse than
  the trivial one:
- *Trivial bound.* On polynomials of degree at most N with the norm of U, π_2(T) ≤ C(Y)(log(N+2))^{1/2}‖T‖. Proof: by Bernstein's inequality the
  norm is attained up to a factor 2 on a set of at most C(N+2)² points of N*×T. So if Σ_i|φ(x_i)|² ≤ 1 for all φ in the unit ball of U*,
  then E‖Σ_iε_ix_i‖_U² ≤ C log(N+2) for random signs ε_i, and the cotype 2 of Y gives (Σ_i‖Tx_i‖²)^{1/2} ≤ C(Y)(log(N+2))^{1/2}‖T‖.
- The open case is that of Pietsch measures whose marginal on the circle concentrates. The extreme case is a measure on N*×{1}, i.e.
  the weighted sums Σ_np_n|S_nx(1)|².
- The question is about operators from U* to ℓ². The corollaries are about operators from U to Y. Nothing is claimed here about
  rotation-invariant operators on U*.
- Nothing is claimed here about the cotype of U* (see CONSTRUCTOR-2.md).
- A_∞ majorants do not help: if the marginal has a majorant W with ‖W‖_1 ≤ M that is an A_∞ weight with a fixed constant, then
  ‖W‖_{1+δ} ≤ C M by the reverse Hölder inequality, and Theorem 1 applies already. The proofs for the disc algebra use other
  majorants, and these proofs use that the disc algebra is an algebra. Bourgain (p. 948) says after his results on U: "The results stated
  above indicate a restriction in extending the methods of disc algebra to the space U."


## 6. Literature

Read at the places given:
- J. Bourgain, Proc. ICM Warszawa 1983, 945-951: definition of (GP), Vinogradov's inequality for functionals on U (p. 947), the
  question (p. 948).
- S. A. Vinogradov, Dokl. AN SSSR 230:3 (1976), 508-511: Theorem II, the weak-type inequality (V); Theorem III: for non-negative d_k,
  c(Σd_k²)^{1/2} ≤ sup{Σ|f^(k)|d_k : ‖f‖_U ≤ 1} ≤ (Σd_k²)^{1/2}. This is Corollary 2 for the operators f ↦ (d_kf^(k))_k from U to ℓ^1.
- S. V. Kislyakov, Q. Xu, Real interpolation and singular integrals, Algebra i Analiz 8:4 (1996), 75-109, p. 94: Proposition 4 and the
  Remark after it, which contains the formula (H^p, U_A^∞)_{θ,s} = H^{q,s}, 1/q = (1−θ)/p, 1 < p < ∞. For s = q this is Theorem A in terms of
  spaces.
- S. V. Kislyakov, Fourier coefficients of continuous functions and a class of multipliers, Ann. Inst. Fourier 38:2 (1988), 147-183,
  p. 177 and p. 181: an interpolation inequality for functionals on translation-invariant spaces that satisfy Vinogradov's
  inequality; for U it is the bound for ‖g‖_{q'} in Section 3.
- F. Lust-Piquard, Enveloppe inconditionnelle d'un espace de Banach et factorisation de multiplicateurs, Publ. Math. Orsay 81-08 (1981),
  exposé 6, pp. VI.7 and VI.18: the smallest sequence space with 1-unconditional canonical basis that contains U is ℓ². So every
  multiplier from U into such a space is one from ℓ², and no cotype is needed. This is another special case of Corollary 2.
- G. Pisier, A simple proof of a theorem of Jean Bourgain, Michigan Math. J. 39 (1992), 475-484 (arXiv:math/9201228): Propositions 3 and 4
  and the extrapolation argument.
- S. V. Kislyakov, Absolutely summing operators on the disc algebra, Algebra i Analiz 3:4 (1991), 1-77: Corollary 1.2.4 (Maurey's theorem),
  Theorem 1.4.5 (Bourgain's theorem), Theorem 3.2.1 (Lemma 0). The space U is not mentioned.
- S. F. Saccone, Proc. AMS 128 (2000), 1813-1823: the reflexive subspaces of U* have finite cotype. He quotes the stronger result of
  Bourgain that they embed in some L^p, 1 ≤ p < 2, and so have cotype 2.

Not read by me, named after the audit report: S. Kwapień, A. Pełczyński, Michigan Math. J. 25 (1978), 173-181, which treats translation-invariant
operators from the disc algebra into a Hilbert space.

Not accessible: J. Bourgain, C. R. Acad. Sci. Paris 295 (1982), 623-625, and Sém. Initiation à l'Analyse 1982/83, exposé 14, both on U;
S. V. Kislyakov, Handbook of the Geometry of Banach Spaces 1, 871-898. So "not found in the literature" would be the most that one can say
about Theorem 1 and Corollaries 2 and 4 in this generality.


## 7. Changes after the audit

The audited first version has the sha256 03745a8317a91cac378a18e64716f04f6ffbcb4474e3bb8eb430e63687aae670. Its proofs were found correct.
Changes:
1. Attribution of Theorem A and Corollary 2; the sentence "I did not find Theorem A" was removed. The long proof of Theorem A by a
   truncation lemma (a form of Proposition 4 of Kislyakov-Xu with a full proof) was replaced by the short proof from Vinogradov's
   inequality. This proof was given by the auditor and, independently, by another AI worker who saw only the statements. It gives the
   bound by ‖x‖_{L^q}, which is stronger than the bound of π_q(T).
2. The status line contains the factor ‖w‖_p^ε and says when the bound is uniform.
3. Corollary 3 (multipliers from U into L^p, 1 ≤ p ≤ 2) was deleted. It is trivial: all three spaces of multipliers in it are ℓ^∞.
4. Section 5: "weighted versions do not help" is now restricted to A_∞ majorants; Bourgain's sentence on the restriction is quoted.
5. Section 5: the statement on counterexamples now assumes uniformly bounded cotype 2 constants.
6. Section 5: it is said that nothing is claimed about operators on U*.
7. Section 6: the works of Vinogradov (1976) and Kislyakov (1988) are described correctly.
8. (M) is stated with its constant.
9. Remark (a) was reworded.
10. Lemma 0 is attributed to the literature.
11. The reference to Saccone's paper was corrected.
