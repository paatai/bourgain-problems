# AUDIT of u-dual-gt/CONSTRUCTOR.md (P032, "Grothendieck property of U*")

Auditor: AI worker (hostile audit, working alone), 22 December 2026.
Audited file: `CONSTRUCTOR.md`, sha256 `03745a8317a91cac378a18e64716f04f6ffbcb4474e3bb8eb430e63687aae670`
(frozen copy with the same sha256: `audit/CONSTRUCTOR.audited.md`). The claim was not changed.
All sections up to "Verdict" cover only that file. `CONSTRUCTOR-2.md` is audited in the section "CONSTRUCTOR-2" at the end, which also has one public paragraph for both files.
`BLIND.md` appeared in the same folder during the audit; I neither read nor audited it.

## Summary

**Verdict: VALID WITH MINOR FIXES.** I found no error and no gap in any proof. Theorem A, and with it Theorem 1 and Corollaries 2 and 4, is
also confirmed by a second, shorter proof from a published theorem (section "A shorter proof"). The fixes concern wording, attribution and one
empty corollary. "Minor" refers to the mathematics: fixes 1 to 3 must be made before anything is made public.

**The question on the sheet is not answered**, and the claim says so.

The three most serious points:
1. **Novelty.** Theorem A is, up to wording, in print. It is the operator form of the Remark after Proposition 4 of Kislyakov-Xu (1996), on the same
   page 94 as the proposition that the claim quotes; in dual form it is a Proposition of Kislyakov (1988, p. 181). It also follows in a few lines from
   Vinogradov's weak-type inequality for functionals on U (1976), which Bourgain himself quotes on p. 947, one page before the question. The claim does
   not mention the 1976 paper and lists the 1981 paper as "not read". Lemmas A and B are not needed. Corollary 2 is known for multipliers into
   sequence spaces with an unconditional canonical basis, even without cotype (Lust-Piquard 1981). For Theorem 1 and for Corollary 2 in general I found
   no source.
2. **The status line says more than is proved.** "The bound that a positive answer needs holds for all operators whose Pietsch measure has an L^p
   density" leaves out the factor ‖w‖_p^ε, and this factor is the whole question: for *every* bounded T the operator Tσ_N (which sees only the
   coefficients up to N) has, up to an absolute constant, a Pietsch measure with a density at most CN. So without the factor the sentence would be
   a positive answer. With the factor Theorem 1 gives C_ε N^ε for Tσ_N, which is worse than the trivial bound C(log N)^{1/2}.
3. **Corollary 3 is true but empty.** All three multiplier spaces are ℓ^∞, for a trivial reason (step 12).

**Label: a remark, no half disk** (reasons in the last section but one).


## Claim as stated

U = functions in the disc algebra with uniformly convergent Taylor series, ‖f‖_U = sup_n‖S_nf‖_∞; (GP) for X: B(X,ℓ²) = Π_1(X,ℓ²).
- Lemma 0: X* has (GP) iff every bounded operator X → L^1 is 2-summing.
- Lemma A, Lemma B: truncation of all tails R_nf at once (Lemma B = Kislyakov-Xu, Proposition 4, in another form).
- Theorem A: ‖Tx‖ ≤ D‖x‖_{L^r} on polynomials implies π_q(T) ≤ C(r,q)‖T‖^{1−r/q}D^{r/q}, 1 < r < q < ∞, any Banach space Y.
- Theorem 1: Y of cotype 2, T: U → Y 2-summing with a Pietsch measure on N*×T whose circle marginal has a density w ∈ L^p, p > 1. Then
  π_2(T) ≤ C(p,ε,Y)‖w‖_p^ε‖T‖.
- Corollary 2: rotation-invariant T: U → Y satisfy ‖Tf‖ ≤ C(Y)‖T‖‖f‖_{L²}. Corollary 3: U, the disc algebra and H² have the same Fourier
  multipliers into L^p, 1 ≤ p ≤ 2. Corollary 4: (∫‖T(f_η)‖²dm(η))^{1/2} ≤ C(Y)‖T‖‖f‖_{L²} for every bounded T.


## Does it answer the sheet's question

| Sheet (Bourgain, ICM 1983, p. 948) | Claim |
|---|---|
| "It is not known whether or not U* has the Grothendieck property." By Lemma 0: is there a constant C with π_2(T) ≤ C‖T‖ for **all** bounded T: U → L^1? | "The question … is NOT answered." Theorem 1: π_2(T) ≤ C(p,ε,Y)‖w‖_p^ε‖T‖ for those T that have a Pietsch measure with circle marginal w ∈ L^p, p > 1. |

**No.** The theorem is about a subclass of operators, and the bound is uniform only when ‖w‖_p stays bounded. The target spaces are the right ones: a positive answer would give the bound for every Y of
cotype 2, not only for L^1 (Pisier, CBMS 60, Proposition 6.2, as quoted by Lefèvre-Li 2001, Remark 1.4).

Bourgain's next sentence matters for the weight of the claim: "The results stated above indicate a restriction in extending the methods of disc
algebra to the space U." The results above are Proposition 7 and Corollary 8 (the disc algebra has no Besselian basis, U has one), and he says that
the proof of Proposition 7 relies on Proposition 4, the change of density: for every integrable Δ ≥ 1 there are a majorant of comparable mass and an
analytic projection that is bounded on L^p and of weak type (1,1) with respect to this majorant. So, as I read it, the obstacle for U is this step. The
claim treats densities for which this step is not needed.


## Step-by-step check

Every step was recomputed by hand, twice. In brackets: the number of the point of attack in the task.

1. **Lemma 0 [7]: OK**, both directions.
   (i)⇒(ii): π_2(T) = sup π_2(Tu) over u: ℓ²_m → X, ‖u‖ ≤ 1; R = u*T* factors through L^1(μ) by Pietsch on ℓ^∞_n; π_2(j*) ≤ 1 by the Cauchy-Schwarz
   inequality; the passage from ℓ^1_n to L^1(ν) by conditional expectations is correct for arbitrary measure spaces, because finitely many
   functions have σ-finite support.
   (ii)⇒(i): trace duality; the Hilbert-Schmidt norm of the canonical map ℓ²_m → L²(μ') is at most 1; Grothendieck's theorem is used only for
   ℓ^1_N → ℓ²_m; local reflexivity is applied to v*: ℓ²_m → X** with finitely many functionals, which is the standard statement. Only ℓ^1_N ⊂ L^1 is used,
   so it does not matter which infinite-dimensional L^1 is meant. The proof works for real and for complex scalars; here everything is complex.
   The lemma is known: Kislyakov 1991, Theorem 3.2.1 (p. 57, "X is a (GT)*-space iff X* is a GT-space", with proof); see also Bourgain, Acta Math. 152
   (1984), Corollary 2.7 ("B(A, l^1) = Π_2(A, l^1), or equivalently, A* verifies the Grothendieck theorem"). It should be cited.

2. **Input (CH): OK.** R_nf = P_+f − S_{n−1}P_+f, and S_{n−1}P_+f is a symmetric partial sum of P_+f ∈ L^p. Carleson-Hunt and M. Riesz give c_p for 1 < p < ∞.

3. **Input (M), Maurey [4]: OK.** The exact statement is: X any Banach space, Y of cotype 2, 2 < q < ∞; then π_2(S) ≤ B_q C_2(Y) π_q(S), where B_q is
   Khintchine's constant and C_2(Y) the cotype 2 constant. Sources that I read: Pisier 1992, Proposition 4 (with a short proof); Kislyakov 1991,
   Corollary 1.2.4 (p. 14). So the constant depends only on q and C_2(Y).

4. **Lemma A, setting [1]: OK.** For h ∈ L^1(ℓ^1_{N+1}) every R_nh_n = z^nP_+(z^{−n}h_n) lies in L^{1/2} and is the boundary function of a function in H^{1/2}. Such a
   function vanishes a.e. iff all its Taylor coefficients vanish. So "Vh = 0" for the coefficients and for the boundary function are the same, and V is
   linear on L^1(ℓ^1). The sum over n is finite.
   Cases: A = 0 is trivial. If B ≤ A, then u' = h and ‖h‖ ≤ A + ‖v‖_{L^1(ℓ^1)} ≤ A + B ≤ 2A, since m is a probability measure. If B > A > 0, then λ > A, as the
   decomposition needs.

5. **Lemma A, Steps 1 to 3 [1]: OK.** V: L^p(ℓ^1) → H^p has norm ≤ c_{p'} by duality with φ^#; no N enters. VΠ = 0. After the modulation g_n = z^{−n}u_n the
   Calderón-Zygmund decomposition is made for the scalar function F = Σ_n|u_n|, once for all n. The exponents are right: ‖u^g‖_{L^p(ℓ^1)} ≤ (2λ)^{1/p'}A^{1/p} and
   λ^{1/p'}A^{1/p} = B, which is (3.1). The identity (3.2) is correct.

6. **Lemma A, Step 4 [1]: OK.** R_n(z^nb) = z^nP_+b, so the same operator P_+ acts for every n. |(1−ω̄ζ)^{−1} − (1−c̄_jζ)^{−1}| = |ω−c_j|/(|ω−ζ||c_j−ζ|), and
   |ω−ζ| ≥ c|c_j−ζ| for ω ∈ I_j, ζ ∉ 3I_j. The interchange of the sums is correct: for each of the finitely many n the partial sums over j converge in L^1, their
   images under P_+ converge in L^{1/2}, hence a.e. along a subsequence, and one subsequence serves all n ≤ N. The sum over n is taken inside, in the ℓ^1-norm:
   Σ_n‖b_{j,n}‖_1 = ‖b_j‖_{L^1(ℓ^1)}. The constants do not depend on N.

7. **Lemma A, Step 5 [1]: OK.** Coordinate 0 of (3.2) gives Vu^b = u^b_0 − u_0 − v_0 + v'_0. The first two terms have L^1-norms ≤ 2A and ≤ A. For the last two, Hölder
   on |Ω*| ≤ 3A/λ gives (3A/λ)^{1/p'}·CB = C(A/B)B = CA. This is where Vh = 0 is needed, and it is used correctly.

8. **Lemma B [2]: OK.**
   - M is weak*-closed: its conditions are conditions on the Fourier coefficients of Y_n and of Y_n + G_n, so they are tested against bounded functions. The set
     of pairs (F,G) with the two norm bounds is convex and weak*-compact (1 < r < ∞). A closed convex and a compact convex set that are disjoint are strictly
     separated by a weak*-continuous functional, i.e. by a pair (φ,ψ) of functions in the preduals. This is (4.1).
   - Y_∞ is a complex linear space, so Re⟨Y,φ−ψ⟩ is bounded below on it only if ⟨Y,φ−ψ⟩ = 0. With Y = J^Nz^k this is Vh = 0 for h = ψ−φ.
   - ψ − v' = φ + u'. The left side is in L^{r'}(ℓ^1), the right side in L^1(ℓ^1), so the pairing may be split into the part with f (bounded) and the part with g (in L^r).
   - N → ∞: |y_N| = |R_0y_N| ≤ C_1t gives weak* compactness; both bounds pass to weak limits.
   - Agreement with Kislyakov-Xu: K-closedness of (J(H^r), J(U_A^∞)) in (L^r(ℓ^∞), L^∞(ℓ^∞)), applied to Jx = 1_{x^#≤t}Jx + 1_{x^#>t}Jx, is Lemma B up to constants. The
     attribution is correct.

9. **Theorem A [3]: OK**, in the whole range 1 < r < q < ∞, with the constant 3C_1(r)c_q.
   - The evaluations at points ζ ∈ T are in the unit ball of U*, so Σ_i|x_i(ζ)|^q ≤ 1. This is all that is used of the weak q-norm, and it is enough:
     Σa_i ≤ c_q^q by (CH).
   - y_i is only in H^∞ with bounded tails, not in U; T is applied only to σ_Ny_i, a polynomial with ‖σ_Ny_i‖_U ≤ 2C_1t_i. z_i is only in H^r; D is used only for
     the polynomial σ_Nz_i. T_Nx_i → Tx_i since σ_Nx_i → x_i in U.
   - Exponents: 2C_1‖T‖t_i + C_1Dt_i^{1−q/r}a_i^{1/r} = 3C_1‖T‖^{1−r/q}D^{r/q}a_i^{1/q}; recomputed.
   - The proof even gives the stronger statement ‖Tx‖ ≤ C‖T‖^{1−r/q}D^{r/q}‖x‖_{L^q}.

10. **Theorem 1 [5]: OK.** r = 2p' ∈ [2,∞), D = 2c_rπ_2(T)‖w‖_p^{1/2}; the exponent of ‖w‖_p after the division is r/(2(q−r)), which tends to 0 as q → ∞. For p = ∞: p' = 1, r = 2,
    no change. π_2(T) < ∞ is a hypothesis, so the division is allowed. w ≥ 0 with ∫w = 1 gives ‖w‖_p ≥ 1, which is used to replace the exponent by ε. By step 3 the
    constant depends only on p, ε and the cotype 2 constant of Y.

11. **Corollary 2 [6]: OK.** T_N = Tσ_N has finite rank, so π_2(T_N) < ∞, and σ_N commutes with rotations. Averaging (1.1) over η gives (1.1) for T_N with the measure ν×m, whose
    marginal is w = 1. The last step uses only ‖S_nf‖_{L²} ≤ ‖f‖_{L²}. The limit N → ∞ is correct. For a Hilbert space Y the corollary (and Corollary 4) is just Parseval, with
    constant 1; the cotype 2 case needs the theorem.

12. **Corollary 3 [6]: TRUE BUT EMPTY.** By the closed graph theorem (used correctly) T is bounded. ‖z^k‖_U = 1, so |λ_k| = ‖Tz^k‖_{L^p} ≤ ‖T‖ and (λ_k) is bounded. Then
    (λ_kf^(k)) ∈ ℓ² for every f ∈ H², and H² ⊂ L^p for p ≤ 2. Conversely every bounded sequence is a multiplier. So all three multiplier spaces are ℓ^∞, and neither
    Corollary 2 nor Carleson's theorem is involved.

13. **Corollary 4 [6]: OK.** η ↦ f_η is continuous into U; L²(T;Y) has the same cotype 2 constant as Y; (T~(f_ξ))(η) = (T~f)(ξη).

14. **Remarks (b), (c) and the trivial bound in §6: OK.** π_2(T) ≤ C(Y)(log(N+2))^{1/2}‖T‖ on polynomials of degree ≤ N is correct; source: Kislyakov 1981, Lemma 6, p. 92.

15. **§6, other sentences: two overclaims**, see fixes 4 and 5.

I looked for a counterexample to the statements themselves (dependence on N, a hidden use of T ∈ Π_2, functions y ∉ U, the end point p = ∞, singular Pietsch measures) and
found none.


## A shorter proof of Theorem A

This is not a repair; the proof in the claim is complete. It is an independent confirmation, and it shows how close the result is to the literature.

**Vinogradov (1976, Theorem II(a)).** For F ∈ U* the function g_F = Σ_kF(z^k)ζ^k satisfies ‖g_F‖_{L^{1,∞}} ≤ C‖F‖_{U*}.

Let ‖Tx‖ ≤ D‖x‖_{L^r} on polynomials, y* ∈ B_{Y*}, F = y*∘T, g = g_F. Then
- ‖g‖_{1,∞} ≤ C‖T‖ (Vinogradov) and ‖g‖_{r'} ≤ c_rD (Hahn-Banach and M. Riesz);
- splitting the integral of |g|^{q'} at one height gives ‖g‖_{q'} ≤ C‖T‖^{1−r/q}D^{r/q};
- F(x) = ∫x(ζ)g(ζ̄)dm(ζ), so |y*(Tx)| ≤ ‖x‖_q‖g‖_{q'}, hence ‖Tx‖ ≤ C‖T‖^{1−r/q}D^{r/q}‖x‖_{L^q}, and the inclusion C(T) → L^q has π_q ≤ 1.

This is Theorem A, without Lemmas A and B.

*By interpolation.* T_N = Tσ_N has norm ≤ D on H^r and ≤ 2‖T‖ on U_A^∞. By (H^r,U_A^∞)_{θ,q} = H^q for 1/q = (1−θ)/r (Kislyakov-Xu, Remark after Proposition 4) its norm on
H^q is at most CD^{r/q}‖T‖^{1−r/q}.

*Corollary 2 directly.* Let K be the norm of T_N from L² to Y. Then K ≤ π_2(T_N) (averaged Pietsch measure) ≤ C_Yπ_4(T_N) (Maurey) ≤ C‖T‖^{1/2}K^{1/2} (Theorem A, r = 2, q = 4).
So K ≤ C²‖T‖.


## Computations rerun

The claim uses no computation.

- **Own check of Lemma A** (`audit/check_lemmaA.py`, output `audit/check_lemmaA.out`): the construction of Steps 1 to 3 carried out literally on a grid of 8192 points for random
  data with Vh = 0, N = 2, 8, 32, 128, 384 and p = 1.25, 2, 4 (342 trials). Largest values: ‖u'‖/‖u‖ = 1.26, ‖v'‖/‖v‖ = 1.47; |Vu'|, |Vv'| ≤ 2.4·10^{−14}; no growth with N. A sanity
  check on random data, not a proof.
- **The constructor's scripts** (`scripts/gap_search.py`): a heuristic search, marked "NOT A PROOF", for the square of the best constant in π_2(T) ≤ C‖T‖ for operators into ℓ² (weaker than
  the question) on polynomials of degree < n with the norm of U or of A. I reran one case (`--space U --n 4 --steps 60 --starts 48`, output `audit/rerun_gap_U_4.txt`): identical to
  `scripts/out/gap_U_4.txt` except for the running time. The values rise slowly, for U from 1.42 (n = 4) to 1.61 (n = 24), for A from 1.33 (n = 4) to 1.50 (n = 32); the run
  for U with n = 32 was not finished. This is no evidence in either direction: a growth of logarithmic order cannot be recognised for such n. The claim rightly does not cite it.


## Literature check

### Is the result known?

| Statement of the claim | Where it is, or what comes closest |
|---|---|
| Lemma 0 | Known: Kislyakov 1991, Theorem 3.2.1. |
| Lemma B | Kislyakov-Xu 1996, Proposition 4 (attributed in the claim). |
| Theorem A | **In print up to wording.** Kislyakov-Xu 1996, p. 94, Remark: (H^p,U_A^∞)_{θ,s} = H^{q,s}, 1/q = (1−θ)/p, 1 < p < ∞. Kislyakov 1988, p. 181, Proposition: ‖M_{xy}F‖_p ≤ C‖F‖_{Y*}^θ‖M_{xy}F‖_q^{1−θ}, 1/p = θ + (1−θ)/q, for translation-invariant Y. For Y = U_A (which satisfies the hypothesis by Vinogradov, p. 177) and M_{xy} the Riesz projection this is the inequality for g in the short proof, with the same exponent. The same paper has such an inequality for the norm of U* already on p. 153, with a slightly worse exponent. |
| Theorem 1 | No source found that states it. The scheme (interpolation inequality, Maurey, absorption of π_2) is that of Bourgain and of Pisier 1992 for the disc algebra; with the Remark above it takes half a page. |
| Corollary 2 | Not found in this generality. **Known special cases:** (a) Tf = (d_kf^(k)) ∈ ℓ^1: Vinogradov 1976, Theorem III, α_0(Σd_k²)^{1/2} ≤ sup{Σ\|f^(k)\|d_k : ‖f‖_{U_A} ≤ 1}. (b) Tz^k = λ_ke_k, where (e_k) is the canonical, unconditional basis of a sequence space F: Lust-Piquard 1981, pp. VI.7 and VI.16-18; every multiplier from U_A to F is one from ℓ² to F, **and no cotype of F is needed**. Analogues for the disc algebra and for C_Λ(G): Kwapień-Pełczyński 1978 and 1980; Wojtaszczyk 1990 (Bergman spaces). |
| Corollary 3 | Trivial. |
| Corollary 4 | Not found; it is Corollary 2 for L²(T;Y). |
| The question itself | No answer found. I found no source after 1984 that mentions the question for U*. Bourgain's related question on the cotype of U* is in the problem book of 1984 and probably also in its new edition of 1994, see "CONSTRUCTOR-2". |

### Sources read (at the relevant places, on page images where a formula mattered)

*On U:*
- **J. Bourgain**, Proc. ICM Warszawa 1983, 945-951. P. 947: "D. Oberlin derived from A. Vinogradov's inequality [27] ‖C_+[μ]‖_{1,∞} ≤ const‖μ‖_{U*} …"; [27] is Vinogradov 1976. P. 946: for
  the disc algebra the density Δ "is in general not a weight in the sense of B. Muckenhoupt … This difficulty is avoided by constructing new 'analytic projections', using the log
  modular property of A".
- **S. A. Vinogradov**, Dokl. AN SSSR 230:3 (1976), 508-511 = Soviet Math. Dokl. 17 (1976), 1323-1327 (Zbl 0361.42002), complete. Theorem II: weak type for all functionals on U_A, by the
  adjoint of the tail operator (Carleson-Hunt) and the modulation ζ̄^n, i.e. the two ideas of Lemma A. Theorem III: see the table.
- **S. A. Vinogradov**, Trudy MIAN 155 (1981), 7-40 (Zbl 0468.30036), pp. 7-10 and 15, the rest searched: proofs of the above; nothing on summing operators. The claim lists it as not
  read; it is freely available on mathnet.ru.
- **H. Queffélec**, L'inégalité de Vinogradov et ses conséquences, Publ. Math. Orsay 81-08 (1981), exposé 4 (Zbl 0497.42003), as text and partly on page images: Vinogradov's inequality with a complete proof.
- **F. Lust-Piquard**, Enveloppe inconditionnelle d'un espace de Banach et factorisation de multiplicateurs, ibid., exposé 6 (Zbl 0477.46015), pp. VI.3-VI.7 and VI.15-VI.20. Theorem IV.2 and its applications: the
  smallest sequence space with 1-unconditional canonical basis that contains U(T), and the one that contains U^+(T) = U_A, is ℓ² up to an equivalent norm, by Vinogradov's inequality and the
  cotype 2 of L^p, 0 < p < 1. (The notion is used again in A. Costé, F. Lust-Piquard, Colloq. Math. 51 (1987), 43-66, Zbl 0646.47024; U does not occur there.)
- **S. V. Kislyakov**, Trudy MIAN 155 (1981), 77-94 (Zbl 0506.42006): p. 84 Vinogradov's theorem for functionals on U; p. 85, Lemma 3, interpolation between weak L^1 and L² for such
  functionals; p. 92, Lemma 6, the bound (log k)^{1/2}; p. 93 ‖Tf‖ ≤ π_2(T)‖f‖_2 for operators that commute with a group action, quoted from Pełczyński, Studia Math. 33 (1969), 63-70.
- **S. V. Kislyakov**, Ann. Inst. Fourier 38:2 (1988), 147-183 (Zbl 0607.42004), pp. 147-159 and 176-181 (p. 153, p. 177, p. 181): see the table.
- **S. V. Kislyakov, Q. Xu**, Algebra i Analiz 8:4 (1996), 75-109 (Zbl 0908.42007), pp. 76-77, 88-95. The proof of Proposition 4 refers to Vinogradov and to Rubio de Francia, Ruiz and Torrea.
- **D. M. Oberlin**, Michigan Math. J. 27 (1980), 309-313: Rudin-Carleson theorem for U from Vinogradov's inequality; no operators.
- **M. Déchamps-Gondim**, Sém. Bourbaki 623 (1984), Theorems 1.16, 1.17: U* is weakly sequentially complete, its reflexive subspaces embed in L^p, 1 < p ≤ 2; nothing on (GP) of U*.
- **P. Wojtaszczyk**, Canad. Math. Bull. 33 (1990), 151-161 (Zbl 0737.46006). Theorem 6: multipliers from the disc algebra into the Bergman spaces B_p, 0 < p ≤ 2, by factorization through ℓ²; this uses Bourgain's
  theorem that A* has cotype 2. Proposition 8 is about U and is proved by a separate, weaker argument (U has no complemented copy of ℓ^1). So Corollary 2 for U does not seem to have been common
  knowledge in 1990.
- **S. F. Saccone**, J. Funct. Anal. 148 (1997), 86-116, and Proc. AMS 128 (2000), 1813-1823: nothing on (GP) of U*.
- **P. Lefèvre, D. Li, H. Queffélec, L. Rodríguez-Piazza**, J. Funct. Anal. 188 (2002), 272-291, and arXiv:0912.3133: U_Λ has finite cotype iff Λ is a Sidon set; Pietsch measures are averaged over
  translations. Nothing on operators from U into cotype 2 spaces (the automatic summary of a search engine attributes such a theorem to this paper; it is not there). P. Lefèvre's habilitation,
  section on U: a list of known results, no mention of (GP) of U*.
- **A. M. Olevskii**, Russian Math. Surveys 40:3 (1985), §1: Vinogradov's inequality with a sketch of proof; no operators. **P. Ivanishvili, S. V. Kislyakov**, Zap. POMI 376 (2010), 25-47: I looked at
  the first pages only; correction theorems, not about this question.

*On the disc algebra and in general:*
- **J. Bourgain**, Acta Math. 152 (1984), text searched: U does not occur.
- **S. V. Kislyakov**, Algebra i Analiz 3:4 (1991), 1-77 (Zbl 0761.47006): Corollary 1.2.4, Theorem 1.4.5, Theorem 3.2.1; and Algebra i Analiz 7:1 (1995), 62-91 (Zbl 0847.46008), pp. 64-65: an inequality
  π_q(T) ≤ Cπ_p(T)^{1−α}‖T‖^α implies that the dual is a GT space. U does not occur in either.
- **G. Pisier**, A simple proof of a theorem of Jean Bourgain, Michigan Math. J. 39 (1992), 475-484, arXiv:math/9201228: Proposition 3 (interpolation inequality), Proposition 4 (Maurey), absorption. Not cited in
  the claim.
- **S. Kwapień, A. Pełczyński**, Michigan Math. J. 25 (1978), 173-181 (Zbl 0391.46041), as text: Theorem 2 (translation-invariant M: A → H² is p-summing for some p < 1 iff its symbol is in ℓ²), Theorem 3
  (π_1(M*) ≤ K‖M‖ for translation-invariant M: H² → A, i.e. the invariant case of (GP) for A*), and "It is an open question whether every bounded linear operator from H² into A has 1-absolutely summing
  adjoint." So for the disc algebra the invariant case was known years before Bourgain's theorem, by Kolmogorov's inequality and Maurey's theorem. I checked that both proofs carry over to U with
  Vinogradov's inequality in place of Kolmogorov's.
- **A. Pełczyński**, Commutative harmonic analysis and Banach spaces, 7th Winter School on Abstract Analysis, Prague 1979, 48-52 (dml.cz): summary of Kwapień-Pełczyński 1980. Theorem 3.2: for a Marcinkiewicz set Λ
  every translation-invariant operator L²(G) → C_Λ has a 1-summing adjoint; Theorem 3.3 is the counterpart for operators from C_Λ. U is not of this form and does not occur.
- **S. V. Kislyakov**, Banach spaces and classical harmonic analysis (Handbook of the Geometry of Banach Spaces 1, 871-898), read as preprint ESI 711 (1999), sections 6-13 and 20-24, the rest searched. Section 8,
  "Invariant Grothendieck theorem", Theorem 10, is the theorem of Kwapień and Pełczyński: for a quasi-Marcinkiewicz set E every translation-invariant operator L²(G) → C_E(G) has a 1-summing adjoint; Section 9 extends
  it to spaces of smooth functions. U occurs only in Section 24 ("the still mysterious space U", weak sequential completeness of U*). Nothing on (GP) or on the cotype of U*.
- **T. W. Gamelin, S. V. Kislyakov**, Uniform algebras as Banach spaces (same Handbook, 671-706), read as preprint ESI 710 (1999), Theorem 4.5 with the text on U_A, Theorem 5.1 and Section 6, the rest searched: U_C and U_A are tight
  subspaces of a C(K) space, with a description of their biduals; for the disc algebra C_A ≅ (C_A ⊕ C_A ⊕ …)_{c_0} and, by this and Bourgain's theorem, cotype 2 of the dual. Nothing of this kind for U.
- **G. Pisier**, survey on Grothendieck's theorem, arXiv:1101.4195: U does not occur. **K. Kazaniecki, P. Pakosz, M. Wojciechowski**, arXiv:1912.00686: the little Grothendieck theorem for invariant operators on L^1
  is called an obvious well known property. **P. Lefèvre, D. Li**, Colloq. Math. 89 (2001), on quasi-Cohen sets: U does not occur.

Searches: zbMATH (log in `audit/refs/zb_log.txt`), arXiv and web, with U or "uniformly convergent" together with cotype, Grothendieck, absolutely summing, multipliers, translation-invariant operators, and by author.

### Not read

- Only the review or abstract: Lefèvre-Rodríguez-Piazza, Math. Ann. 338 (2007), 11-31; Obermaier, Colloq. Math. 164 (2021); Kislyakov, Zap. LOMI 92 (1979). Only the title: Kislyakov, Dokl. AN SSSR 292 (1987), 29-33.
- Not accessible to me, in the order of importance:
  - **Bourgain, C. R. Acad. Sci. Paris 295 (1982), 623-625** (Zbl 0504.42004, no review), **and Sém. Initiation à l'Analyse 1982/83, exp. 14** (16 pages, Zbl 0571.46033), both on U. The review of the second
    names only results on weak convergence in U* and on the reflexive subspaces of U*. Both are older than, or of the same time as, the sentence "It is not known …", so they will not contain the answer, but they
    could contain special cases. Gallica may have the volume of 1982; it refuses requests from this machine (error 403), so somebody with a browser should look.
  - Kwapień-Pełczyński, Math. Nachr. 94 (1980), 303-340 (I know it only from Pełczyński's summary and from Lust-Piquard's quotation).
  - Hruščev-Vinogradov, Lecture Notes in Math. 864 (1981), 171-213; Pisier, CBMS 60 (1986); Wojtaszczyk, Duke Math. J. 46 (1979), 635-644, and his book Banach Spaces for Analysts; the biographical article on
    Vinogradov (Oper. Theory 113, 2000).
- Correction (12:45 UTC): the first version listed the two chapters of the Handbook here. The ESI preprints were already in another folder of this hunt; they change nothing in the verdict.
- Therefore I can say "not found", not "new". Lust-Piquard's exposé turned up only in the last search; another precedent for Corollary 2 would not surprise me.


## Fixes

The first three are necessary for any public text.

1. **Attribution of Theorem A and Corollary 2.** Cite Vinogradov 1976 (Theorems II and III), the Remark after Proposition 4 in Kislyakov-Xu, the Proposition on p. 181 of Kislyakov 1988, Lust-Piquard 1981
   for multipliers, Kwapień-Pełczyński 1978 for the invariant case, Pisier 1992 for the scheme. Replace "I did not find Theorem A …" by a sentence that says that Theorem A is a reformulation of these
   results. Recommended: replace §3 and §4 by the short proof above; Lemmas A and B then become superfluous.
2. **Status line.** Write the bound with its constant, π_2(T) ≤ C(p,ε,Y)‖w‖_p^ε‖T‖, and say that it is uniform only for ‖w‖_p bounded.
   Why the factor matters: let T: U → Y be bounded and T_N = Tσ_N, so T_Nz^k = 0 for k > N. Let V_N be a de la Vallée Poussin kernel: V_N^(k) = 1 for |k| ≤ N, ‖V_N‖_1 ≤ 3, ‖V_N‖_∞ ≤ CN. If μ is a
   Pietsch measure for T_N, then ‖T_Nx‖² = ‖T_N(x∗V_N)‖² ≤ 3π_2(T_N)²∫|S_nx|²dμ', where μ' is the convolution of μ with |V_N| in the circle variable; its mass is at most 3, and its marginal has a density
   at most CN. So every T_N is in the class up to an absolute constant, and π_2(T) ≤ sup_Nπ_2(T_N).
3. **Corollary 3.** Delete it, or say that it is trivial. Accordingly: the status line ("and all Fourier multipliers"), the last sentence of Remark (d) ("It implies Corollary 3 for A, but not for the smaller
   space U"), and the two places in §6. A version with content needs a target space Y for which the obvious condition sup_k|λ_k|‖z^k‖_Y < ∞ is not sufficient. Example: by Corollary 2, U, the disc algebra
   and H² have the same multipliers into the Bergman spaces B_p, 1 ≤ p ≤ 2; Wojtaszczyk 1990 describes them for H² (Proposition 4) and for the disc algebra (Theorem 6), not for U. If this is used, it has
   to be written out and checked, also for novelty.
4. **§6, "Weighted versions of the argument do not help".** Only majorants in A_∞ are excluded by the reason given. The proofs for the disc algebra use other majorants. Say "A_∞ majorants do not help", and quote Bourgain's own
   sentence on the restriction (p. 948).
5. **§6, "faster than any power of π_2(T_i)/‖T_i‖".** This needs uniformly bounded cotype 2 constants of the target spaces Y_i (true for Y_i = L^1, the case that matters).
6. **Corollary 2 and the form of the question.** The corollary is about operators U → Y. The question is about operators U* → ℓ². The claim proves nothing explicitly about rotation-invariant operators on U*. Say so, or add
   the statement with a proof. (For u: ℓ² → U, ue_k = λ_kz^k, Corollary 4 applied to f = Σ±λ_kz^k and Khintchine's inequality give π_1(u*) ≤ C‖u‖. This is the analogue of Theorem 3 of Kwapień-Pełczyński.)
7. **§7.** "These results concern moduli of Fourier coefficients, not operators" is misleading for Kislyakov 1988, see the table. "Not read: Vinogradov's paper of 1981" should be replaced by a citation of the 1976 paper, which has
   the inequality.
8. **Input (M).** State the constant: B_qC_2(Y). Then item 6 of §8 can go, and the statement in fix 5 has a proof.
9. **Remark (a).** "The exponent ε cannot be the issue" is unclear. Suggestion: "For the question one needs a bound that does not depend on w at all."
10. **Lemma 0.** Cite Kislyakov 1991, Theorem 3.2.1.
11. **References.** Saccone's second paper is Proc. AMS 128 (2000), 1813-1823, not 127 (1999); the sheet has the same wrong reference. It proves only finite cotype for the reflexive subspaces of U_A*; that they
    embed in L^p, and so have cotype 2, is Bourgain's result, quoted there.


## Public sentence

**Accepted (one sentence):**

> Remark, not an answer: for every Banach space Y of cotype 2, every bounded operator T: U → Y with ‖T(f(η·))‖ = ‖Tf‖ for all rotations η satisfies π_2(T) ≤ C(Y)‖T‖, and every 2-summing operator
> T: U → Y that has a Pietsch measure on {0,1,…,∞}×𝕋 (for the embedding f ↦ (S_nf)_n) whose marginal on the circle has a density w ∈ L^p, p > 1, satisfies π_2(T) ≤ C(p,ε,Y)‖w‖_p^ε‖T‖ for every
> ε > 0; both statements follow from Vinogradov's weak-type inequality for functionals on U (1976), the Carleson-Hunt theorem, Maurey's theorem and the usual extrapolation argument, and whether U* has
> the Grothendieck property remains open.

If a shorter text is needed, this part of it is also acceptable:

> Remark, not an answer: for every Banach space Y of cotype 2, every bounded operator T: U → Y with ‖T(f(η·))‖ = ‖Tf‖ for all rotations η satisfies π_2(T) ≤ C(Y)‖T‖; this follows from Vinogradov's
> weak-type inequality for functionals on U (1976) and Maurey's theorem, and whether U* has the Grothendieck property remains open.

**Not acceptable:**
- "P032 is partially solved", "U* has the Grothendieck property for a large class of operators", or anything similar.
- "The bound that a positive answer needs holds for all operators whose Pietsch measure has an L^p density" (the factor ‖w‖_p^ε is missing; without it the sentence would be a positive answer, see fix 2).
- "U, the disc algebra and H² have the same Fourier multipliers into L^p" as a result (trivial).
- "New", "first", or "we prove" for Theorem A; "new" for Theorem 1 or Corollaries 2 and 4 without the precedents and the list of sources that were not accessible.
- "U* has the Grothendieck property for rotation-invariant operators" (not stated and not proved in the claim, see fix 6).
- "Weighted methods cannot work for U" (only A_∞ majorants are excluded).
- "A counterexample must have a singular Pietsch measure" (for a sequence of operators only ‖w_i‖_p → ∞ for every p > 1 follows).
- "Numerical experiments support a positive answer."


## Advice on the label

**A remark. No half disk.** Reasons:

1. *It is close to known results.* Theorem A is in print up to wording. Theorem 1 and Corollaries 2 and 4 follow from it by the standard argument in half a page. The main tool is quoted by Bourgain one page before the question.
2. *It avoids the difficulty.* For the disc algebra the case of L^p densities is the easy part (Kolmogorov, M. Riesz, Maurey), and its invariant case was a paper of nine pages in 1978, which left the general case open. What makes
   Bourgain's theorem hard is the change of density for arbitrary Δ, and his sentence on the "restriction" says, as I read it, that this is where U differs. The claim has no information on that step.
3. *It gives no new bound of π_2(T) for a general operator.* On polynomials of degree at most N it is weaker than the trivial (log N)^{1/2}. This does not change if one keeps track of the constants: with
   c_q = O(q) and B_q = O(q^{1/2}) the same proof gives (1+log‖w‖_p)^{3/2} in place of ‖w‖_p^ε, i.e. (log N)^{3/2}. Corollary 4 holds for every bounded operator, but it is an average over rotations and says
   nothing about π_2(T).
4. *The corollaries weigh less than it seems.* Corollary 3 is empty. Corollary 2 is known for multipliers into sequence spaces with unconditional canonical basis.

*In favour of the half disk* one could say: all rotation-invariant operators, an infinite-dimensional class, are excluded as a source of counterexamples; I found no source that says this in full
generality, and Wojtaszczyk treated U by a separate argument in 1990. That is worth a sentence on the sheet, for example under "Previous results" or as a remark. It is not a step towards the general case.

*What could justify the half disk, if proved:* a bound o((log N)^{1/2}) for all operators on polynomials of degree at most N; the bound for all operators from U into ℓ² (weaker than the question, because ℓ²
embeds in L^1); a bound without a condition on the density, even only for Pietsch measures on {∞}×T or on N*×{1}; a decision whether U* has cotype 2 (for A* this came with (GP); for U* a negative decision would
answer the question, see "CONSTRUCTOR-2"). I came across nothing on these points for U, but I did not search for each of them separately.


## Verdict

**VALID WITH MINOR FIXES** (`CONSTRUCTOR.md`; list above; fixes 1 to 3 before publication). All proofs are correct. The question of the sheet stays open. Label: remark.


## CONSTRUCTOR-2

Added at the request of the coordinator (12:40 UTC). Audited file: `CONSTRUCTOR-2.md`, sha256 `d5955fb822d1be9d86aa36127f9ec7fd1ca7e8a0319c1836658a9afbe82e8275` (frozen copy with the same sha256:
`audit/CONSTRUCTOR-2.audited.md`). The claim was not changed.

**Claim.** Lemma 1: for every n there are J: ℓ^∞_n(U) → U and P: U → ℓ^∞_n(U) with PJ = I and ‖J‖, ‖P‖ ≤ 3. Theorem 3: if U* has (GP) with constant C, then U* has cotype 2 with constant 18C. So the question of
P032 is equivalent to "U* has (GP) and cotype 2".

**Verdict: VALID WITH MINOR FIXES.** Every step is correct, with the stated constants. The fixes concern attribution and wording. The question on the sheet is not answered: the statement is conditional.

### Check

1. **The functions φ_l, (1) to (5): OK.** Their spectra [2ln+1, (2l+2)n−1] are disjoint and increasing. So a partial sum cuts at most one φ_l; the complete ones before it are bounded together by (1), the cut one by (4).
2. **J, all partial sums: OK.** Every index is kM+j with k ≥ 0, 0 ≤ j < M, and S_{kM+j}(Jf) = Σ_lφ_l(ζ)(S_{k−1}f_l)(ζ^M) + ζ^{kM}S_jb_k(ζ) is correct, also for j ≥ N and for k = 0. First term: ≤ max‖f_l‖_U by (1); this needs the
   norm of U, not only the sup norm, of f_l. Second term: ≤ 2max|f_l^(k)| ≤ 2max‖f_l‖_U by (5). Both converge uniformly as k → ∞, so Jf ∈ U and ‖J‖ ≤ 3.
3. **P: OK.** V = 2F_{2N} − F_N has V^ = 1 on |k| ≤ N and V^ = 0 for |k| ≥ 2N = M/2. The mean of F_m over the M-th roots of w is 1 for m ≤ M, so P has norm ≤ 3 in the sup norm. In (6) the windows KM + (−M/2, M/2) of
   different K are disjoint. Hence (Pg)_i is analytic and S_K(Pg)_i = (PS_Lg)_i with L = KM + M/2, and this gives both ‖P‖ ≤ 3 in the norm of U and the uniform convergence of the partial sums.
4. **PJ = I: OK.** The window of K meets the spectrum of Jf only in KM + [1, N−1], where V^ = 1. So (PJf)_i^(K) = b_K(z_i) = Σ_lf_l^(K)φ_l(z_i) = f_i^(K) by (2).
5. **Corollary: OK.** (ℓ^∞_n(U))* = ℓ^1_n(U*) and J*P* = (PJ)* = I.
6. **Proposition 2: OK, constant 2C.** L^1(Ω;X) = ℓ^1_n(X) isometrically, n = 2^N. ‖v_a‖ ≤ |a|_2 ≤ 1, because |ξ_i(E[ε_iF])| ≤ E‖F‖. v_a(ε_ix_i) = a_i‖x_i‖e_i. The weak ℓ^1-norm of (ε_ix_i)_i in L^1(Ω;X) is at most
   2E‖Σε_ix_i‖, by the contraction principle for the real and the imaginary parts of the δ_i. For real scalars the constant is C.
7. **Theorem 3: OK.** v = (vJ*)P* gives π_1(v) ≤ C·3‖v‖·3 = 9C‖v‖, then Proposition 2 gives 18C. (iii) is Lemma 0 of `CONSTRUCTOR.md`, audited above.

*Numerical check* (`audit/check_lemma1_part2.py`, output `.out`; own script, P is evaluated from its definition, not from (6)), n = 2, …, 5: PJ = I and S_K(Pg)_i = (PS_Lg)_i up to 8·10^{−14}; largest ratios found 1.13 for J and
0.81 for P (the bounds are 3). A sanity check, not a proof.

### Is it in the literature?

- **The reduction to cotype 2: yes, as a general principle.** Kislyakov, Algebra i Analiz 7:1 (1995), p. 65 (page image read, my translation): "Very often (counterexamples are unknown) the space dual to a GT*-space Y has
  cotype 2. In any case this is so if Y contains uniformly complemented copies of the spaces (Y ⊕ … ⊕ Y)_∞ (n summands, n = 1, 2, …); the latter holds if, for example, Y ~ c_0(Y) or Y ~ ℓ^∞(Y)." Y is a GT*-space iff Y* has (GP). So
  Theorem 3 is this sentence plus Lemma 1. For X isomorphic to its ℓ^1-sum it is Proposition 2.9 of Bourgain, Acta Math. 152 (1984) ("due to Figiel and Pisier … is well known"); the same in Déchamps-Gondim, Sém. Bourbaki 623 (1984).
- **Lemma 1, or something like it, is needed.** Whether every space with (GP) has cotype 2 is an open problem: Bourbaki 623; Kislyakov, Algebra i Analiz 3:4 (1991), p. 59 (there also: it is enough that ℓ^1(X) has the Orlicz property);
  D. Pérez-García, I. Villanueva, Ark. Mat. 42 (2004), 153-171 ("it remains an open question whether this must always happen").
- **The complementation of (U ⊕ … ⊕ U)_∞, or of the c_0-sum, in U: not found.** For the disc algebra A ≅ (A ⊕ A ⊕ …)_{c_0} is known: Wojtaszczyk, Studia Math. 65 (1979), 147-173, asks it (Problem 5.2) and proves H^∞ ≅ (ΣH^∞)_∞ (Theorem 1.7);
  Bourgain's Proposition 2.10(ii) quotes it from Wojtaszczyk's two papers of 1979. I looked for U in: Bourgain, ICM 1983, and On bases in the disc algebra, Trans. AMS 285 (1984), 133-139 (copy from the Web Archive;
  A and U are not isomorphic, Banach-Mazur distances); Bourbaki 623; Wojtaszczyk 1979 (Studia) and 1990, and Lecture Notes in Math. 1470 (1991), 60-67, on the L^1 analogue of U (full-text queries only); Saccone 1997 and 2000;
  the two Handbook chapters; Lefèvre's habilitation; zbMATH and web searches. Not accessible: Lefèvre-Rodríguez-Piazza, Math. Ann. 338 (2007) (abstract and review only), the most likely place; Wojtaszczyk's Duke paper and
  his book; Bourgain's C. R. note of 1982. So: "not found", not "new".
- **The cotype of U\* is a question of Bourgain himself.** Some questions on the structure of the space of uniformly convergent Fourier series, Lecture Notes in Math. 1043 (1984), Problem 1.1, pp. 5-7: "PROBLEM 1: Does U* have any cotype q < ∞? Is U* of
  cotype 2?", and "These questions are solved for the disc algebra A … Their solution for the space U probably requires different techniques." This is the problem of sheet P119 (1994 edition: Lecture Notes in Math. 1573, Problem 1.2; I have not seen that text). I know the text of
  1984 only from OCR extracts of two scans (`lit/refs/X2/notes/c3.md`; my own queries: `audit/refs/ia_fts_problem1.1.txt`); compare it with the printed page before it is quoted verbatim in public. The extracts mention
  neither (GP) nor the complementation. With Theorem 3: a positive answer to P032 would answer Problem 1 positively, and "U* does not have cotype 2" would answer P032 negatively.

### Fixes

1. **Attribution of Theorem 3.** Cite Kislyakov 1995, p. 65, for the version with uniformly complemented copies, and Kislyakov 1991, p. 59, for the open general problem. As far as I can see, what the file adds to the literature is Lemma 1 only.
2. **Source of Proposition 2.** Bourgain refers to Figiel and Pisier, C. R. Acad. Sci. Paris 279 (1974), 611-614, and to the remarks at the end of Wojtaszczyk, Duke Math. J. 46 (1979), 635-644. Give these references.
3. **Mention Bourgain's Problem 1.1** (sheet P119). It is the reason why the statement is worth a line.
4. **"It says nothing about finite cotype" is misleading.** By Theorem 3, if U* has no finite cotype, the answer to P032 is NO. This does not need Lemma 1: every space X with (GP) has finite cotype (Pisier, CBMS 60, Corollary 6.13, as quoted by
   Pérez-García and Villanueva). Reason: otherwise X contains ℓ^∞_N for all N, uniformly and so uniformly complemented, and π_1(v) ≤ C'‖v‖ would hold for all v: ℓ^∞_N → ℓ² and all N; but the normalized Fourier transform
   v(f) = (N^{−1}Σ_xf(x)e^{−2πikx/N})_k has ‖v‖ ≤ 1 and, by testing on the N point masses, π_1(v) ≥ N^{1/2}. Write: "It does not decide whether U* has cotype 2 or finite cotype."
5. **"STATUS: REDUCTION".** Write "REMARK (conditional statement)". P032 is not reduced to a question about cotype: cotype 2 of U* would not give (GP).
6. In a public version remove the references to internal files (`NOTE.md`, `lit/refs/…`).

Optional: by Kislyakov 1995, p. 65 (from Pisier's book), "Y* has (GP) and cotype 2" holds iff every finite rank operator from the span of the Rademacher functions in L^1 to Y extends to L^1 with a uniform bound. With Theorem 3 this property of Y = U is
equivalent to a positive answer to P032. This is a more concrete form of the question than (ii).

### Accepted sentence for the sheet

> Remark, not an answer: if U* has the Grothendieck property, then U* has cotype 2, because ℓ^∞_n(U) is complemented in U with a constant independent of n, and for spaces with such complemented copies the implication is known (Kislyakov, Algebra i Analiz
> 7:1 (1995), p. 65; the argument is due to Figiel and Pisier, see Bourgain, Acta Math. 152 (1984), Proposition 2.9); whether U* has cotype 2 is also a question of Bourgain (Lecture Notes in Math. 1043 (1984), Problem 1.1).

**Not acceptable:** "U* has cotype 2" without the condition; "P032 is equivalent to Bourgain's Problem 1.1", or "is reduced to" it (only one direction is proved); "new" for the implication; "new" for Lemma 1 (say "not found in the literature").

### One public paragraph for both files (95 words)

> Remark, not an answer (AI-generated, unrefereed). (a) If U* has the Grothendieck property, then U* has cotype 2 (whether it does is a further question of Bourgain: Lecture Notes in Math. 1043 (1984), Problem 1.1). Indeed, ℓ^∞_n(U) is
> complemented in U uniformly in n, and a known argument of Figiel and Pisier applies. (b) If Y is a Banach space of cotype 2, then every bounded operator T: U → Y with ‖T(f(η·))‖ = ‖Tf‖ for all rotations η satisfies π_2(T) ≤ C(Y)‖T‖, by
> Vinogradov's weak-type inequality for functionals on U (1976) and Maurey's theorem.

The same in LaTeX:

```latex
\emph{Remark, not an answer (AI-generated, unrefereed).} (a) If \(U^*\) has the Grothendieck property, then \(U^*\) has cotype~2
(whether it does is a further question of Bourgain: Lecture Notes in Math.\ 1043 (1984), Problem~1.1). Indeed,
\(\ell^\infty_n(U)\) is complemented in \(U\) uniformly in \(n\), and a known argument of Figiel and Pisier applies.
(b) If \(Y\) is a Banach space of cotype~2, then every bounded operator \(T\colon U\to Y\) with
\(\|T(f(\eta\,\cdot))\|=\|Tf\|\) for all rotations \(\eta\) satisfies \(\pi_2(T)\le C(Y)\|T\|\), by Vinogradov's weak-type
inequality for functionals on \(U\) (1976) and Maurey's theorem.
```

### Label

Unchanged: a remark, no half disk. The statement is conditional, the general principle is in print, and nothing is decided about U*. It is useful as a link between the sheets P032 and P119, and the accepted sentence fits on both.
