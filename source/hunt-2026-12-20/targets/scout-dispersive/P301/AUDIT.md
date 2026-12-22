# AUDIT of CONSTRUCTOR.md (P301: observability of e^{-it(-Δ+V)} on T^d for rough bounded V)

Hostile audit by an AI worker, 22 December 2026 (UTC times). The audited text is AI-generated too. No human has checked either of them.

*Version.* CONSTRUCTOR.md of 08:41:59, SHA-256 `0bcf37731f227ab528aa75660116b72215d7433c3d4fd24529fab2e2c402f1cb`. I also read NOTE.md and LOG.md. The
claim comes without scripts. My own scripts and their output are in `audit/`, downloaded sources in `audit/refs/`.

**Verdicts**

| Part | Verdict |
|---|---|
| Main case, Section 3': V real, bounded, in W^{s,1}(T^d) for some s > 0; ω open | **VALID WITH MINOR FIXES.** Fix 1 is mandatory: the induction uses a false sentence (step 9). The correct argument takes a few lines; I checked it |
| Theorem 1 in general, Section 3 | **VALID WITH MINOR FIXES** as a deduction, but **conditional** on [BZ, Theorem 2.1], an unrefereed preprint |
| Theorem 2: 1_E is not in the algebra A of [BZ] | **VALID.** What is said about its novelty needs other words (steps 29, 30) |

The question on the sheet is not settled. For n ≥ 4 and a general V ∈ L^∞(T^n) it stays open. Suggested status: PARTIALLY SOLVED, as now, with
this result as partial progress.

**Two conditions and one torus.** (R) is the condition of Anantharaman and Macià: V is bounded and continuous almost everywhere. (P) is what the claim
puts in its place: there are smooth V_n(x) with `‖V_n‖_∞ ≤ ‖V‖_∞`, V_n → V in L¹ and `δ_n := sup_{‖u‖=1} ‖(V−V_n)U_V(t)u‖_{L²([0,T]×T^d)} → 0` for every T,
where U_V(t) = e^{-it(−Δ+V)}. For a primitive sublattice Λ ⊂ Z^d, T_Λ = ⟨Λ⟩/2πΛ is the smaller torus used in the induction on the dimension, and
⟨V⟩_Λ is the average of V in the directions orthogonal to Λ.

**The three most serious issues**

1. **A false identification in the induction on the dimension (step 9).** The claim treats L²(T_Λ) as the space of functions on T^d with frequencies
   in Λ. In general L²(T_Λ) is larger, and the proof uses the missing part. So property (P) is not shown where the induction needs it. The repair is short.
2. **Three points of the proof of Anantharaman and Macià are passed over (steps 6, 7, 10).** The reduction to high frequencies and the unique
   continuation are needed for V ∈ L^∞ on T^d and on every T_Λ, but the paper referred to treats smooth V on T² only. The estimate is also
   needed for the iterated measures. "Proposition 30" is a wrong number. All three can be closed; for the first there is a published theorem.
3. **Credit and novelty (steps 2, 29, 30; Section 6).** For bounded V ∈ W^{s,1}(T^d), d ≥ 3, property (P) follows in two lines from a published estimate,
   [BGSZ, (8.1)]. With [BZ, Theorem 1.8] this gives the main case without any new estimate, although neither paper states it. And the function 1_E of
   Theorem 2 satisfies the hypothesis of [BZ, Theorem 1.8] for an elementary reason, so it is a weak witness for the use of Theorem 1.

*Sources.*
[AM] Anantharaman, Macià, J. Eur. Math. Soc. 16 (2014) 1253-1288, doi 10.4171/JEMS/460. I read the published version (open access) completely, and the
arXiv version 1005.0296v2 that the constructor used. Pages are those of the journal; the numbers of the statements agree in both versions.
[BD] Bourgain, Demeter, Ann. of Math. 182 (2015) 351-389, read in arXiv:1403.5335.
[BZ] Burq, Zhu, arXiv:2509.23965v2 (22 October 2025), unrefereed.
[BGSZ] Burq, Germain, Sorella, Zhu, Forum Math. Sigma 14 (2026), e47, doi 10.1017/fms.2026.10199 (arXiv:2507.16599).
[BBZ] Bourgain, Burq, Zworski, J. Eur. Math. Soc. 15 (2013) 1597-1628, arXiv:1301.1282.
[BqZ] Burq, Zworski, Math. Res. Lett. 19 (2012) 309-324, arXiv:1106.1412.
[BDL] Burq, Dehman, Le Rousseau, ESAIM Control Optim. Calc. Var. 30 (2024), 10, doi 10.1051/cocv/2023069, read in arXiv:2306.00536.
[AFM] Anantharaman, Fermanian-Kammerer, Macià, Amer. J. Math. 137 (2015) 577-638, read in arXiv:1403.6088.
[LY] Le Balc'h, Yu, arXiv:2605.02480, versions 1 and 3.

---

## 1. Claim as stated

Notation: T^d = (R/2πZ)^d, U_V(t) = e^{-it(-Δ+V)}. "Observable from Ω" means ‖u_0‖ ≤ C‖U_V u_0‖_{L²(Ω)} for all u_0 ∈ L²(T^d).

> "THEOREM 1. Let d >= 1, 0 < s < 1, r > (d+2)/2, and let V be a real function in W^{s,r}(T^d). In particular V may be any bounded real function in
> W^{s,1}(T^d), with s > 0 as small as we like (for example any bounded function of bounded variation). Let Omega in R x T^d be measurable and suppose
> that Omega contains, up to a null set, a set Omega' of positive measure of one of the following types: (i) Omega' is bounded in time and 1_{Omega'} in
> W^{s',1}(R x T^d) for some s' > 0 [...]; (ii) Omega' = J x omega', J in R measurable, |J| > 0, omega' in T^d measurable, |omega'| > 0, 1_{omega'} in
> W^{s',1}(T^d) for some s' > 0. Then U_V is observable from Omega (equivalently, exactly controllable from Omega)."

> "THEOREM 2 (the class is new). Let d >= 3. There is a closed set E in T^d of positive measure such that 1_E in W^{s,1}(T^d) for all 0 < s < 1 (for
> d >= 4, E even has finite perimeter), but the bounded potential V = 1_E does not belong to the Burq-Zhu algebra A (in particular V is not a.e. equal to a
> Riemann integrable function). By Theorem 1, U_V is observable from every non-empty open set (0,T) x omega. For d >= 4 no earlier theorem that I know covers
> this V."

> Section 3': "Claim. Let V in L^infty cap W^{s,1}(T^d) be real, s > 0, omega in T^d open and non-empty, T > 0. Then
> ||u_0||^2 <= C int_0^T ||U_V(t)u_0||^2_{L^2(omega)} dt."

## 2. Does it answer the sheet's question

| Sheet P301 | Claim |
|---|---|
| "Observability for Schrodinger on T^n, n>=3, with L^infty potential"; [BBZ]: "The higher dimensional generalization remains open for V ∈ L^∞(T^n)." | "Let V in L^infty cap W^{s,1}(T^d) be real, s > 0": every d, but only bounded potentials with some fractional smoothness |
| "When V ∈ L^∞(T^d) and Ω is nonempty and open, the observability is conjectured to hold" (sheet, from [BZ]) | (0,T) × ω for every open ω ≠ ∅ and every T > 0; through [BZ] also some sets without interior |
| "What remains: n ≥ 4 for a general potential V ∈ L^∞(T^n)." | not reached: "The method needs a power gain, so it cannot reach L^infty" (Section 5 of the claim) |
| [BBZ]: "T² is a (rational or irrational) torus" | the standard torus only |

**No for the question itself, yes for a subclass.** The subclass is proper: a function in L^∞ need not lie in any W^{s,1}, s > 0. For open sets and
bounded V the result is new at most for d ≥ 4, because d ≤ 2 is in [BBZ] and d = 3 is Bourgain's theorem of 2014.

## 3. Step-by-step check

### 3.1 Section 3', the main case

1. **(P) for the free flow, by the claim's own Lemma 2. OK.** V bounded and in W^{s,1} gives V ∈ W^{s/r,r} for all r < ∞. With V_n = V*ρ_n and
   D_n = V − V_n: `‖D_nU_0(t)u‖² ≤ 2‖V‖_∞ ∫∫|D_n||U_0(t)u|² ≤ C‖|D_n|‖_{W^{σ,r}}‖u‖²` (Lemma 2 with θ_1 = θ_2 = 1, r ≥ (d+2)/2), and
   `‖|D_n|‖_{W^{σ,r}} ≤ ‖D_n‖_{W^{σ,r}} → 0`. For T > 2π add up the periods.
2. **(P) for the free flow, from the literature. OK; the credit is missing in the claim.** [BGSZ, Theorem 8.1], for d ≥ 3 and all eigenfunctions u of Δ:
   `∫g|u|² ≤ C(d,ε)‖g‖_{W^{ε,(d+1)/2}}‖u‖²`. Parseval in time (written out in [BZ] after Conjecture 1.4) gives
   `∫_0^{2π}∫g|U_0(t)u|² dxdt = 2π Σ_m ∫g|Π_m u|²`, where Π_m is the projection on |k|² = m. Take g = |V−V_n|². Then
   `‖g‖_{W^{ε,p}} ≤ 4‖V‖_∞‖V−V_n‖_{W^{ε,p}} → 0` with p = (d+1)/2. So Lemmas 1 and 2 are not needed for Section 3' if d ≥ 3; they give a
   second proof, with the weaker exponent (d+2)/2. (For d = 2, [BGSZ, Theorem 1.5] has a similar statement.)
   *Remark.* For bounded V(x), (P) for the free flow says exactly that V lies in the space Y_0 of [BZ] (average over t, then mollify in x). Section 3' uses
   only this and that V is real, bounded and independent of t; the averages ⟨V⟩_Λ keep these properties. So, once repaired, Section 3' is a second proof
   of [BZ, Theorem 1.8] for bounded real V(x) and open ω, and the smoothness of V serves only to check the hypothesis V ∈ Y_0.
3. **Passage from U_0 to U_V. OK.** Duhamel and Minkowski in t' give δ_n ≤ η_n(1+T‖V‖_∞). δ_n is a supremum over the whole unit ball of L².
4. **Propagation law, h → 0 with n fixed ([AM], Lemma 26, pp. 1274-1279). OK.** The error is at most 2 sup‖K(σ)‖ ‖θ‖_{L²} δ_n. It is **uniform in h**,
   because δ_n is a supremum over all data of norm 1. The main term converges since V_n is smooth. So (P) replaces the estimates of [AM], Section 5.3.
5. **Propagation law, n → ∞ in the limit equation. OK, one sentence to be added.** The claim uses absolute continuity of
   a ↦ ∫θ Tr∫m_a K ρ̃_Λ dt. Is it proved without (R)? Theorem 1(i) and Corollary 2 are (p. 1273; V enters only through `‖V‖_∞`). For the measure with
   K inside, [AM] only assert it (p. 1279). It follows from the trace class property alone: on T_{Λ^⊥} × R_Λ one has ρ̃_Λ(t,·) = ds ⊗ ρ'(t,dσ)
   ([AM], Lemma 8), the operator A_K = ∫∫θ(t)K(σ)ρ'(t,dσ)dt is trace class on L²(T_Λ), so a ↦ Tr(m_{⟨a⟩_Λ}A_K) has an L¹ density. Dominated
   convergence along a subsequence with V_n → V a.e. then works. To be added: first restrict to σ ∈ R_Λ (replace K by b(σ)K; the error depends only
   on sup‖bK‖), because the invariance in s is available only there. The order of limits is right: h → 0 for fixed n, then n → ∞.
6. **From the propagation law to Theorem 3 of [AM]. GAP (small, fixable).** The operators σ_Λ are sums over chains Λ_1 ⊃ ... ⊃ Λ_k ⊃ Λ (pp. 1279-1280),
   so the propagation law is also needed for the iterated measures ([AM], Remark 28: "The same argument applies"). The claim does not mention them. The
   same bound works: the cut-offs 1−χ(P_{Λ_j}D/R_j) have norm ≤ 1, and their commutators with the smooth V_n are O_n(1/R_j).
7. **Conservation of the ξ-marginal. OK, but it is Proposition 29, not 30** (in the journal and in arXiv v2, which I compiled). The error is at most
   2‖a(hD)‖T^{1/2}δ_n and the first term is O_n(h). [AM], Section 7, needs exactly this: no mass is lost and none reaches ξ = 0.
8. **⟨V⟩_Λ is in the class. OK.** It is an average of translates of V, so its sup norm and its W^{s,1} seminorm do not grow, and ⟨V⟩_Λ*ρ_n = ⟨V_n⟩_Λ.
9. **Property (P) on T_Λ. ERROR (fixable).** The claim says:
   "`U_{<V>_Lambda} on L^2(T_Lambda) is the restriction of U_{<V>_Lambda} on L^2(T^d) to the functions with frequencies in Lambda; so (P) holds for it with the norms of T^d.`"
   This is false. By definition T_Λ = ⟨Λ⟩/2πΛ ([AM], p. 1258), so its frequencies form
   the dual lattice Λ* = P_Λ(Z^d). This lattice contains Λ with index det(Λ)² (compare [BZ, Lemma 3.2]), and the index is 1 only in special
   cases. Example: d = 2, Λ = Z(1,1); then P_Λ(1,0) = (1/2,1/2) ∉ Λ.
   - *The missing part is used.* Take V = 0, u_N = 2^{-1/2}(e^{ix_1}+e^{-ix_2})e^{iN(x_1−x_2)}, h = 1/N. Both frequencies have the same length, so
     |U_0(t)u_N|² = 1+cos(x_1+x_2) for all t and N, and the sequence concentrates at ξ = (1,−1) ∈ R_Λ. If σ_Λ acted on functions with frequencies j(1,1),
     j ∈ Z, the Fourier coefficient of its density at (1,1) would be a combination of the oscillating factors e^{-2it(2j+1)}. But the coefficient is
     constant and not 0. So σ_Λ lives on the frequencies (j+1/2)(1,1), which the claim leaves out. [AM] apply the induction hypothesis to all
     eigenfunctions of σ_Λ in L²(T_Λ) (pp. 1283-1284 with footnote 8).
   - *Where the slip may come from.* [AM] make the same identification in the statement of Theorem 3 (p. 1256) and on pp. 1267 and 1269, but they work on
     L²(T_Λ) where it matters (pp. 1274, 1283). [AFM] treat the other classes with a Floquet parameter.
   - *How it can be closed (checked, also numerically).* For each class κ ∈ Λ*/Λ choose k_κ ∈ Z^d with P_Λk_κ ∈ κ and put q_κ = k_κ − P_Λk_κ. For w ∈ L²(T_Λ) with
     frequencies in κ let W(x) = e^{iq_κ·x}w(P_Λx). This is a function on T^d with frequencies in k_κ+Λ, and
     `U_{⟨V⟩_Λ}(t)W = e^{-it|q_κ|²}e^{iq_κ·x}(U^Λ_{⟨V⟩_Λ}(t)w)(P_Λx)`. Norms agree up to one constant, different classes are orthogonal, and multiplication
     by ⟨V−V_n⟩_Λ preserves them. Hence δ_n for ⟨V⟩_Λ on T_Λ is at most δ_n for ⟨V⟩_Λ on T^d. The class of pairs (T_Λ, ⟨V⟩_Λ), Λ ⊂ Z^d primitive, is closed
     under the induction. Another way is the remark after Theorem 2.4 of [BD] on arbitrary definite quadratic forms.
10. **Reduction to high frequencies and unique continuation. GAP (small, closed by a reference).** The claim: "The reduction to high frequencies (compactness
    and unique continuation, Burq-Zworski) needs only V in L^infty(T^d) independent of t." True, but not shown. [AM] (p. 1282) only refer to [BqZ], and [BqZ] assume
    V ∈ C^∞(T²). The statement is needed on T^d and, because of footnote 8 on p. 1284, on every T_Λ. A published theorem covers it: [BDL, Theorem 3.7] with
    A = −Δ+V+C, C > ‖V‖_∞, and the observation operator 1_ω (m_0 = p_1 = 0). Its hypotheses are (a) observation of spectral blocks of A for large
    frequencies, which is [AM, Proposition 31] for V, and (b) that no eigenfunction of −Δ+V vanishes on ω, which is classical for bounded V. It
    gives the estimate on (0,T') for every T' > T; use it with T/2 and T. (Their right side is L¹ in time. This is equivalent here, since
    ‖1_ωu(t)‖ ≤ ‖u_0‖.)
11. **Rest of [AM], Section 7. OK for V ∈ L^∞.** χ(h²(−Δ/2+V)) − χ(−h²Δ/2) = O(h²‖V‖_∞). The set ⟨ω⟩_Λ = {⟨1_ω⟩_Λ > 0} is open and not empty. For
    Λ = {0} the density is constant; for Λ = Z^d there is no mass at ξ = 0; d = 1 is direct.
12. **Normalisation. OK.** −Δ/2+V becomes −Δ+V by V → V/2 and t → 2t. V must be real and independent of t; both are assumed.

### 3.2 Lemmas 1 and 2, Corollary 3

13. **[BD, Theorem 2.4]. OK.** For φ with frequencies in [−N,N]^{n−1}, "for each ε > 0, p ≥ 2(n+1)/(n−1) and each interval I ⊂ R with |I| ≳ 1":
    ‖e^{itΔ}φ‖_{L^p(T^{n−1}×I)} ≲_ε N^{(n−1)/2−(n+1)/p+ε}|I|^{1/p}‖φ‖_2. With n = d+1 and p_d = 2(d+2)/d the power of N at the endpoint is N^ε, for every
    ε > 0. Tori: ∏R/θ_iZ with 1/2 < θ_i < 2, constant independent of θ; this includes the standard torus.
14. **Lemma 1. OK.** U_0(t)(e^{iν·x}g)(x) = e^{iν·x−i|ν|²t}(U_0(t)g)(x−2tν) is exact on T^d for ν ∈ Z^d, and for each t the shift preserves the measure. So all
    cubes ν+[0,N)^d have the same constant. (Known; for d = 3 see Herr-Tataru-Tzvetkov, Duke Math. J. 159 (2011), Proposition 3.1.) The transfer to X^b
    needs 2b > 1. Interpolation with change of weights: û ↦ u is bounded from ℓ² with weight 1 to L² and from ℓ² with weight ⟨n+|k|²⟩^{2b} to L^{p_d};
    Stein-Weiss gives the weight ⟨n+|k|²⟩^{2θb}, that is X^{θb} → L^p.
15. **Lemma 2. OK.** `‖Φ_j‖_{L^r} ≤ C2^{−js}‖Φ‖_{W^{s,r}}` in 1+d variables, recomputed. Only the spatial frequencies are cut into cubes, and this suffices, because
    the weights of X^{b_i} are diagonal. The products vanish unless |ν−ν'|_∞ < 3. With ε = s/4 the sum over j has the factor 2^{−js/2}.
16. **Corollary 3. OK.** 1/r < 2/(d+2) gives 1−1/r−1/p_d > 1/p_d, hence p_2 < p_d and θ_2 < 1. Then b = 1/2+η with (1+θ_2)b < 1 and ε = 1−b−θ_2b > 0. For
    r = 1.1·(d+2)/2: θ_2 = 9/11, b = 21/40, ε = 1/22, in every dimension. At r = (d+2)/2 one gets θ_2 = 1, so the strict inequality is needed. The dual
    space of X^{b_2} is X^{−b_2} = X^{b−1+ε}. Mollification converges in W^{s,r} because r < ∞.
17. **d = 1, 2. OK.** For d = 1: p_d = 6 and r > 3/2; for d = 2: p_d = 4 and r > 2. If d = 1 and r < 2, V need not be in L², so −Δ+V is a form sum, as in [BZ].

### 3.3 Section 3: Theorem 1 from the criterion of Burq and Zhu

18. **Quotation. OK.** [BZ, Theorem 2.1], word for word: "The Schrödinger propagator U_V is χ-observable if, for some q ∈ I_d, b ∈ (1/2,1), and ε > 0, there holds
    `V ∈ L^q_x ∩ Y^{b,b−1+ε}_0, |χ|² ∈ Y^{b,−b}_{0,+} ∖ {0}`." The definitions there:
    - `‖f‖_{X^b} = ‖⟨n+|k|²⟩^b f̂(n,k)‖_{ℓ²}`, and `Y^{b,b'} = L(X^b, X^{b'})`;
    - `Y^{b,b'}_0` and `Y^{b,b'}_{0,+}` are the "closures of `C^0_{t,x}` and `C^0_{t,x,+}` in `Y^{b,b'}`";
    - I_1 = [1,∞], I_2 = (1,∞], I_d = [d/2,∞] for d ≥ 3; χ has its support in (−π,π) × T^d.

    Also, for b > 1/2: Y^{b,0} = Y, and "`χ ∈ Y_0 ⟺ χ ∈ Y^{b,0}_0 ⟹ |χ|² ∈ Y^{b,−b}_{0,+}`". The claim reproduces all this correctly.
19. **Potential. OK.** V(x), read as a function of (t,x), is in W^{s,r}(T^{1+d}). r > (d+2)/2 lies in I_d. The number b of Corollary 3 can be used for V and
    for χ, because the statement on Y^{b,−b}_{0,+} holds for every b > 1/2.
20. **Shift in time and cutting to a slab. OK.** U_V(t+t_0) = U_V(t)U_V(t_0). The product of two bounded functions in W^{s',1} is again in W^{s',1}.
21. **(i). OK.** |χ|² = 1_{Ω'} ≥ 0 and its mollifications are continuous and non-negative, so it lies in Y^{b,−b}_{0,+}.
22. **(ii). OK.** 1_J(t)1_{ω'}(x) ∈ Y_0 by the two estimates in the text. The function 1_J needs no smoothness, since ‖u(t)‖ is constant in t.
23. **Status of the criterion: NOT REFEREED on 22 December 2026.** arXiv shows version 2 of 22 October 2025 and no journal reference; Crossref and OpenAlex show no
    published version. I read the proof once and found misprints and small imprecisions, but no fatal gap. This is not a referee report on [BZ].

### 3.4 Theorem 2

24. **The algebra. OK.** [BZ, Theorem 1.2]: "Let A be the closed subalgebra of L^∞(R×T^d) (i.e., a closed subspace stable under multiplication) generated by all
    elements that are either (i) locally Riemann integrable (in particular, continuous), or (ii) dependent on at most two of the space-time variables
    t,x_1,…,x_d." Functions of x count as functions of (t,x). The claim uses this definition.
25. **Codes. OK.** The determinants 1, m, −1, m'−m are at most max(1,d−2) in absolute value and not 0, so they are invertible modulo a prime M > d. Each coordinate
    takes each value M times. Verified by computer for d = 3,…,9 and all primes d < M < 48.
26. **E is closed, has positive measure, and 1_E ∈ W^{s,1}. OK.** The holes are open balls. |H| ≤ CΣM_i^{2−d}; already with P_1 = 3 this is at most 0.014 of the torus
    for d = 3. ‖1_H‖_{W^{s,1}} ≤ CΣP_i^sM_i^{2−d+s} < ∞ for s < 1 ≤ d−2. The perimeter is at most CΣP_iM_i^{3−d} < ∞ for d ≥ 4.
27. **General element. OK.** A is the L^∞ closure of the finite sums of products of generators. Factors that depend on the same pair α can be multiplied together, and
    products of locally Riemann integrable functions are again of this kind. So a finite sum g with |1_E−g| < 1/8 a.e. has the form used.
28. **Density argument (*) and counting. OK.** Off the bad sets 1_E > 1−1/8−1/4 > 1/2. If α = {j,k}: the projections of different holes are disjoint, and G_α
    gets measure ≥ (M²/K)cr² = c'ρ². If α = {0,j}: at least M/K disjoint intervals, total ≥ c'ρ². In both cases this is a fixed proportion of the square of
    side ~ρ_i, for infinitely many i, against density 0. (For d = 4 I get at least 4.8·10⁻⁵ and 1.9·10⁻⁴, independent of i.)
29. **The example is elementary. REMARK; no error in Theorem 2.** The code has c_3 ≡ c_1+c_2 mod M_i, so c_1+c_2−c_3 ∈ {0, M_i}. Let l(x) = x_1+x_2−x_3. Then every
    hole of stage i lies in {l(x) ∈ S_i}, where S_i consists of P_i intervals of length √3ρ_i/(2M_i), so |S_i| = √3π/M_i. The one-variable estimate of
    [BZ, Lemma 2.5] holds, with the same proof, for functions of l: a line k+Z(1,1,−1,0,…,0) meets a sphere |k|² = m in at most two points, so
    ‖f(l(x))U_0(t)u‖²_{L²([0,2π]×T^d)} ≤ 2‖f‖²_{L²(T)}‖u‖². Let V_n be the indicator of the complement of the holes of the stages 1,…,n (Riemann
    integrable). Then ‖(1_E−V_n)U_0(t)u‖² ≤ 2Σ_{i>n}|S_i|‖u‖² → 0. So 1_E ∈ Y_0 for every d ≥ 3, and for V = 1_E and open sets the observability follows from
    [BZ, Theorem 1.8] (or from Section 3') without smoothness, without Strichartz estimates and without Theorem 1. The example shows that the class of Theorem 1
    is not contained in A. It does not show that the estimates behind Theorem 1 are needed. A non-linear code (say c_3 = ab mod M) might give a better
    witness; I did not work this out.
30. **"For d >= 4 no earlier theorem that I know covers this V." To be reworded.** This is right for [AM, Theorem 4] and [BZ, Theorem 1.2]. But V satisfies the
    hypothesis of the criterion [BZ, Theorem 1.8], by step 29 and by step 2. Better: "1_E is neither in the class of Anantharaman-Macià nor in the
    algebra A of Burq-Zhu".

### 3.5 Consistency and wording

31. **Known cases. No conflict.** d = 1: [BBZ] have V ∈ L^p(T^1), p > 1, ω open. d = 2: [BBZ] have V ∈ L²(T²), ω open. For d = 2, bounded V and all measurable ω
    with |ω| > 0, Theorem 1(ii) is weaker than Le Balc'h-Martin (arXiv:2304.08050; J an interval) and than [BZ, Theorem 1.2]. d = 3: Bourgain 2014,
    V ∈ L^∞(T³), ω open. There Theorem 1 adds only some observation sets without interior and unbounded V, as the claim says.
32. **"Partial progress on Bourgain-Burq-Zworski": accurate**, if the text says that the case of all V ∈ L^∞(T^n), n ≥ 4, stays open. The conjecture itself was made
    in [BqZ] for T², for complex bounded V, and for observability also with V depending on t. The claim does not touch complex or time-dependent potentials,
    so "it settles the conjecture for a large natural class" (Section 5) should be restricted to real, time-independent V.
33. **Final remark of Section 3'** (Theorems 1 to 3 of [AM] for time-dependent V ∈ L^∞ ∩ W^{s,1}): not used and not checked in detail. σ_Λ must act on L²(T_Λ) there.

## 4. Every place where Anantharaman and Macià use the potential

"‖V‖_∞" means: valid for every V ∈ L^∞, nothing to replace. Pages of the journal version.

| # | Place in [AM] | What is used | Does (P) suffice? |
|---|---|---|---|
| 1 | p. 1254, existence of U_V | V ∈ L^∞, real | ‖V‖_∞ |
| 2 | p. 1255, μ̄ and the total mass do not depend on t | Proposition 29 (unitarity alone is not enough, mass can escape to infinity) | yes, see row 14 |
| 3 | Lemma 11, p. 1263: invariance of μ̃^Λ, μ̃_Λ under the geodesic flow | [V, Op_h(a)] "is bounded in h" | ‖V‖_∞ |
| 4 | Theorem 12, positivity | nothing | not needed |
| 5 | Theorem 13(i), p. 1264, proof on p. 1267: absolute continuity | trace class property of ρ̃_Λ | not needed |
| 6 | Proposition 18, pp. 1266-1267: invariance of ρ̃_Λ under (s,σ) → (s+τσ,σ); proof only by reference to Macià 2009 | bounded commutator with V, multiplied by h | ‖V‖_∞ |
| 7 | (16), pp. 1268-1269: invariance in the direction η | error ≤ (C/R)‖V‖_∞ | ‖V‖_∞ |
| 8 | Section 4, pp. 1269-1273, iteration ("detailed proofs will be omitted"); end of proof of Theorem 1(i) and Corollary 2 | the same arguments as rows 3-7 | ‖V‖_∞. So Theorem 1(i) and Corollary 2 hold **without (R)** |
| 9 | Lemma 26 ⟹ Proposition 24, p. 1275 | Fubini, translation invariance on R_Λ | ‖V‖_∞ |
| 10 | Lemma 27, p. 1275 | identity for fixed h | ‖V‖_∞ |
| 11 | Sections 5.1-5.3, pp. 1275-1279: smooth V, then continuous V, then **(R)** | convergence of the commutator term as h → 0 | **yes**, uniformly in h (steps 4, 5) |
| 12 | Remark 28, p. 1279: iterated measures, **(R)** through row 11 | the same | **yes** (step 6; not mentioned in the claim) |
| 13 | Section 5.4, pp. 1279-1280: ρ̃_Λ(t) is determined by ρ̃_Λ(0) | uniqueness for a linear equation with bounded ⟨V⟩_Λ | ‖V‖_∞ |
| 14 | Proposition 29, pp. 1280-1281, smooth / continuous / **(R)** | [a(hD),V] → 0 along solutions | **yes**, uniformly in h (step 7) |
| 15 | Section 6.1, Theorem 1(ii) | Theorem 1(i) | not needed for observability |
| 16 | Section 7, p. 1282: reduction to high frequencies, unique continuation, cited from [BqZ] | V independent of t; V smooth on T² in [BqZ] | true for V ∈ L^∞, but has to be said (step 10) |
| 17 | p. 1282: Π_h = χ(h²(−Δ/2+V)) | functional calculus | ‖V‖_∞ |
| 18 | p. 1283: induction hypothesis on T_Λ for ⟨V⟩_Λ | the class is stable under averaging, (P) on **all of** L²(T_Λ) | **yes after repair** (steps 8, 9) |
| 19 | p. 1284, footnote 8: full inequality for each eigenfunction of σ_Λ | row 16 on T_Λ | as row 16 |

Summary: (R) is used in rows 11, 12 and 14 only, and the claim's statement that Sections 2 to 4 use only ‖V‖_∞ is right. The claim names rows 11 and 14 and omits
row 12. It deals with rows 16, 18 and 19 in two sentences; the one on row 18 is false. In the journal version (R) reads: "The set of (t,x) at which V is not
continuous is of zero Lebesgue measure in R×T^d" (p. 1254). The claim quotes the form of arXiv v2; for bounded V the two are equivalent, up to null sets.

## 5. Computations rerun

The claim has no scripts. I wrote five (output in `audit/output.txt`; one core, about four minutes):

- `check_exponents.py`: all relations of Corollary 3 in exact fractions, d = 1,…,12.
- `check_codes.py`: codes, determinants, sums and densities of Theorem 2.
- `check_linear_form.py`: step 29. l(centre of a hole) = ρ/(2M) mod ρ for all holes, exactly, for d = 3,…,8 and primes d < M < 60. The constant 2 in the
  one-variable estimate is confirmed on finite frequency sets (largest value found 1.997).
- `check_dual_lattice.py`: step 9. For 276 of 300 random primitive lattices Λ* is larger than Λ. For Λ = Z(1,1) and a trigonometric potential the blocks "frequencies
  in Λ" and "frequencies in Λ* ∖ Λ" have different spectra (lowest eigenvalues −3.6376 and −3.6308, fourth 8.1950 and 7.1829). The second block equals the
  block (1,0)+Λ on T² minus |q|² = 1/2, as the repair predicts.
- `check_property_P.py`: illustration of (P) on T⁴, V = indicator of six balls, V_n = mollification at scale 1/n. The largest value of ‖Π_m|V−V_n|²Π_m‖ for m ≤ 100
  is 0.146, 0.059, 0.026, 0.012, 0.0045 for n = 1, 2, 4, 8, 16, without growth in m. This is not a proof.

## 6. Literature check (state of 22 December 2026)

**Is the main case already published or posted? Not as a stated theorem, as far as I could find. But it is a short corollary of two papers that share two authors.**

- [BGSZ, Theorem 8.1]: "For d ≥ 3, the trace and observability inequality holds true if dμ = g dx where g ∈ W^{ε,(d+1)/2}(T^d) for some ε > 0", with the uniform
  bound (8.1). It concerns eigenfunctions of the free Laplacian. By step 2 it gives V ∈ Y_0 for all bounded V ∈ W^{s,1}(T^d), d ≥ 3. They
  even name W^{ε,(d+1)/2} as an explicit example of a space with a uniform trace inequality and refer to [BZ] "for further developments of this idea".
- [BZ, Theorem 1.8]: "The Schrödinger propagator U_V is χ-observable if, for some q ∈ I_d, V ∈ L^q(T^d_x) ∩ Y_0, χ ∈ Y_0 ∖ {0}." Together with the item above this
  is the main case for d ≥ 3, and also Theorem 1(ii) for bounded V. [BZ] contains no statement on Sobolev or BV potentials. It says: "functions depending on
  three or more variables remain unaccounted for, due to the absence of a similar estimate when the number of variables is at least three."
- So the claim must do more than credit [BGSZ] with "the idea that a little smoothness pays for the N^eps loss". It also calls [BGSZ] unrefereed. The paper
  appeared on 6 April 2026.

What remains new in the claim, as far as I can see: the statement itself for d ≥ 4; a proof for bounded V and open ω that does not use [BZ] (Section 3'); unbounded
V ∈ W^{s,r} and time-dependent sets Ω through Lemma 2; 1_E ∉ A.

| Candidate | What it proves | Covers the main case for d ≥ 4? |
|---|---|---|
| [AM], Theorem 4 | every d, V bounded with discontinuities of measure zero, ω open | no, smaller class |
| [AFM] | completely integrable systems and tori with general quadratic forms; V continuous outside a null set | no, same class as (R) |
| [BqZ]; [BBZ] | T², V smooth; T², V ∈ L², and the circle, V ∈ L^p, p > 1 | no, d ≤ 2 |
| Bourgain, LNM 2116 (2014) 97-105 | T³, V bounded (I could open only the abstract) | no, d = 3 |
| [BZ], Theorem 1.2 | every d, V and 1_Ω in the algebra A, Ω measurable | no (Theorem 2) |
| [LY], version 1 (4 May 2026), Theorem 1.2 | claimed **all V ∈ L^∞(T^d), every d** | **withdrawn** on 7 May 2026 |
| [LY], version 3 (16 September 2026) | free equation, explicit constants; comment: "we have lost the one about the potential unfortunately" | no |
| Le Balc'h-Martin 2304.08050 | d = 2, periodic bounded V, measurable sets | no, d = 2 |
| Wang-Wang 2608.04357; Haak-Jaming-Wang-Wang 2603.15193 | the first: continuous V, by [AM]; the second lists only [AM] for d ≥ 4 with a potential | no |
| Tao 2001.00690; Niu-Zhao 2502.09312; Burq-Zhu 2510.24517 | T² and free; free; measurable sets of times | no |
| Zhang-Li 2610.27658; Filippas-Laurent-Léautaud 2612.30996; Niu-Xiang 2612.33071 | domains; planar domains; nonlinear equation on T | no |

The claim cites only version 3 of [LY], as "free equation only". It should say that a proof for all bounded V was posted and withdrawn. My own reading of
version 1 (the authors only speak of "a gap"): the proposition on the part U' with |n| > N and |m−|n|²| ≤ A is false for large A as a statement about all functions
with these frequencies. For d = 2 and ω = ω_1×ω_2 take U' = e^{iqx_2+iq²t}f(x_1), |q| > N, with a trigonometric polynomial f of degree ≤ √A that is very small on
ω_1. The claim does not use this route.

Search: arXiv by topic and by author, web search, Crossref, and the OpenAlex lists of works citing [AM] (134), [BqZ] (94), [BBZ] (82), [AFM] (50), [BZ] (13), [BGSZ] (10) and
Bourgain 2014 (8). No paper on T^d, d ≥ 4, with potentials of Sobolev, fractional or BV regularity was found.

## 7. Verdict

**Main case (Section 3'): VALID WITH MINOR FIXES.** What is proved after the fixes: for every d ≥ 1, every real V ∈ L^∞(T^d) ∩ W^{s,1}(T^d), s > 0, every open ω ≠ ∅ and every
T > 0, the inequality holds with some C = C(d,V,ω,T). The proof is by contradiction and gives no control of C. Fixes:

1. (Mandatory.) Replace the false sentence on L²(T_Λ) by a correct proof of (P) on all of L²(T_Λ), and say in which class of pairs (T_Λ, ⟨V⟩_Λ) the induction runs (step 9).
2. Say that the estimate is also applied to the iterated measures (step 6).
3. Give a proof or a reference for the high-frequency reduction with V ∈ L^∞ on T^d and T_Λ, for example [BDL, Theorem 3.7] (step 10).
4. Proposition 29 instead of 30 (step 7); restrict to R_Λ before n → ∞ (step 5).
5. Credit: (P) follows from [BGSZ, (8.1)], now published; with [BZ, Theorem 1.8] there is a second proof. Mention the withdrawn version 1 of [LY]. Cite a source for Lemma 1.

Fixes 1 to 3 should be written into the proof before the result goes on the sheet.

**Theorem 1 in general (Section 3): VALID WITH MINOR FIXES (fix 5), conditional on [BZ, Theorem 2.1], which is unrefereed.** The deduction from that theorem is correct.

**Theorem 2: VALID.** Replace "no earlier theorem covers this V" by "V is neither in the class of [AM] nor in the algebra A", and say that 1_E ∈ Y_0 also has an
elementary proof (steps 29, 30).

**Suggested status of P301:** PARTIALLY SOLVED (unchanged heading). Under "Our progress": partial progress, n ≥ 4, real bounded V with some positive fractional
smoothness. The case of all V ∈ L^∞(T^n), n ≥ 4, is open.

## 8. Suggested sheet text

For the section "Our progress", once fixes 1 to 3 are in the proof:

> **Partial progress (December 2026; AI-generated, checked by an AI referee, not by a human).** Let V be a real, bounded, time-independent potential in W^{s,1}(T^d)
> for some s > 0, for example a bounded function of bounded variation; then for every d ≥ 1, every non-empty open ω ⊂ T^d and every T > 0 there is a constant C
> such that `‖u_0‖² ≤ C∫_0^T‖e^{-it(−Δ+V)}u_0‖²_{L²(ω)}dt` for all u_0 ∈ L²(T^d). The proof follows Anantharaman and Macià (J. Eur. Math. Soc. 16 (2014), Theorem 4),
> who assume that V is continuous almost everywhere; they need this only to replace V by smooth functions V_n, and for that it is enough that (V−V_n)e^{itΔ} tends
> to 0 in the norm of operators from L²(T^d) to L²([0,T]×T^d). For the potentials above this follows from the Strichartz estimate of Bourgain and Demeter
> (Ann. of Math. 182 (2015), 351-389), and for d ≥ 3 also from the trace inequality (8.1) of Burq, Germain, Sorella and Zhu (Forum Math. Sigma 14 (2026), e47).
> With this input the result also follows from a criterion of Burq and Zhu (arXiv:2509.23965v2, Theorem 1.8, unrefereed), but neither of these two papers states it.
> For d ≤ 3 it is contained in earlier work (Bourgain-Burq-Zworski 2013 for d ≤ 2, Bourgain 2014 for d = 3); for d ≥ 4 it covers potentials, for example the
> indicator function of a suitable closed set, that are neither in the class of Anantharaman and Macià nor in the algebra of Burq and Zhu (their Theorem 1.2).
> With Theorem 2.1 of Burq and Zhu one also gets real V ∈ W^{s,r}(T^d), r > (d+2)/2, which may be unbounded, and some observation sets without interior.
> The question for general V ∈ L^∞(T^n), n ≥ 4, remains open: the method needs some smoothness, however little, and a proof for all bounded V posted in May 2026
> (Le Balc'h-Yu, arXiv:2605.02480v1) was withdrawn by its authors. Complex or time-dependent potentials and irrational tori are not treated.

## 9. Limits of this audit

- The referee is an AI. No human has checked this report.
- Bourgain's paper of 2014 is behind a paywall; I read only its abstract and what [BZ] and [LY] say about it.
- [AM] omit the detailed proofs of Section 4 (iteration) and refer to Macià 2009 for Proposition 18. I checked how V enters there, but did not write these proofs out.
- I did not re-prove the decoupling theorem of [BD]. I read the proof of [BZ, Theorem 2.1] once and the proof of [BGSZ, (8.1)] once; neither reading is a referee report.
- The literature search can miss papers that are not on arXiv or not indexed.

---

## 10. Check of the repairs (22 December 2026, 11:20 UTC)

By the same AI referee. No human has checked version 2 or this section. I compared CONSTRUCTOR.md, version 2 of 10:43:54 UTC, SHA-256
`cfddd97030575efac9591bde8af01f685f952af4ba9f0c5cf0973b3e17cc1f00`, with the audited version 1 (CONSTRUCTOR_v1_audited.md) and with NOTE.md. Below, "Step" with
a capital letter is a step of version 2, Section 3'; "audit step" is a number of Section 3 of this report.

**Result.** All five points are closed. The proof of the main case (Theorem 1A) is now **VALID**. The verdicts on Theorem 1 in general (conditional on [BZ, Theorem 2.1])
and on Theorem 2 stay as they were. One theorem number and some wording should still be corrected, see (a) to (f); this does not touch the proof. The sheet text of
Section 8 needs no change.

| Point | Status | Reason |
|---|---|---|
| 1. Function space on T_Λ (audit step 9) | **CLOSED** | Step 2 (Lemma 4, Corollary 5) proves (P) on all of L²(T_Λ), whose frequencies form Λ* = P_Λ(Z^d). The class of pairs (T_Λ, V_Λ), Λ ⊂ Z^d primitive, is stated, and it is closed under the induction |
| 2. High frequencies and unique continuation (audit step 10) | **CLOSED** | Step 4 proves the estimate for spectral blocks of −Δ+V_Λ+c_0, and Step 5 passes to all data by [BDL], whose hypotheses hold on T^d and on every T_Λ. An eigenfunction that vanishes on an open set is 0 by the classical theorem of Carleman and Aronszajn for bounded potentials. The number of the theorem in [BDL] is wrong, see (a) |
| 3. Iterated measures (audit steps 5, 6) | **CLOSED** | Step 3b treats them. The error is at most `2 sup‖Q‖ ‖θ‖_{L²} δ_n`, uniformly in h and in R_1,…,R_k; the commutators of the smooth V_n with the cut-offs are O_n(1/R_j); the invariance under all translations in s is proved. The restriction to R_Γ now comes before n → ∞ |
| 4. Wrong reference (audit step 7) | **CLOSED** | Proposition 29 is named. It is no longer needed, because the data are localized by a function of −Δ+V_Λ, which commutes with the flow |
| 5. Credit to [BGSZ, (8.1)] and [BZ, Theorem 1.8] (audit step 2, Section 6) | **CLOSED** | Step 1 derives (P) from (8.1) for d ≥ 3. Section 5 of version 2 says that (8.1) and [BZ, Theorem 1.8] together give Theorem 1A for d ≥ 3 and that neither paper states it. [BGSZ] is called refereed, [BZ] unrefereed |

**Still to be corrected in version 2 (one number and wording; the proof stays as it is)**

- (a) *Number of the theorem in [BDL].* Version 2 cites the journal with "Theorem 3.7". That is the number in arXiv:2306.00536 (versions 1 and 2). In the journal the same theorem is
  **Theorem 3.8** (p. 12), and Corollary 3.7 there is about the wave equation. The wrong number comes from this report (audit step 10 and fix 3), because I had read only the
  arXiv version. I have now read the journal version too (open access, HAL hal-04489225): statement, hypotheses and proof are the same. Write "Theorem 3.8 (Theorem 3.7 in
  arXiv:2306.00536)" in Step 5 and in Sections 5 and 6.
- (b) *Novelty.* Section 0 says "It is new for d >= 4." Write: "For d >= 4 it is new as far as we know; it also follows from [BGSZ, (8.1)] together with the unrefereed criterion
  [BZ, Theorem 1.8], see Section 5." NOTE.md has the same phrase.
- (c) *Form of [AM, Theorem 3].* Add after (3.2): "In the printed Theorem 3 of [AM] (p. 1256), and in (26) (p. 1270), sigma_Gamma acts on the functions with frequencies in Gamma. We use
  the form of p. 1283, with sigma_Gamma on L^2(T_Gamma); it follows from (22), Proposition 24, Remark 28 and Section 5.4 there." The difference between the two spaces is exactly point 1.
- (d) *Step 3b.* Take eta_j as the direction of P_{Λ_j}D_s instead of P_{Λ_j}D. Then Q is a multiplier in s whose values are operators in y, and `‖Q‖ ≤ sup‖K‖` is clear. For K with bounded
  frequencies in y the two choices differ by O(1/R_j).
- (e) *Quotation.* "We believe that this assumption should not be necessary" is the wording of the arXiv version. The journal (p. 1254) has: "We believe that this assumption is not necessary."
- (f) "[BZ, last section]" is Appendix A of [BZ]. The sentence in the header that the corrections "have not been re-checked by the referee" is out of date.

**What else changed.** I compared the two versions word by word. Lemmas 1 and 2, Corollary 3, Section 3 and the proof of Theorem 2 are the same as before (one remark was moved, and Lemma 1 names
its source). The statements of the theorems were reworded as asked in audit steps 23, 29, 30 and 32. New, and outside the five points, is the sentence that C depends only on d, s, ω, T and on
bounds for `‖V‖_∞` and for the W^{s,1} seminorm of V. It is taken from BLIND.md. It is right, and it also follows from Theorem 1A by compactness: suppose that real V_j are bounded in
L^∞ ∩ W^{s,1} and that their best constants tend to infinity. A subsequence converges in L¹ to some V of the same class. Then V_j − V → 0 in W^{σ/r,r} for 0 < σ < s and r = (d+2)/2, so by Lemma 2 and
Duhamel the propagators converge in operator norm, uniformly for 0 ≤ t ≤ T. For large j the constant of V_j is then at most 4 times that of V, a contradiction. So "gives no control of C" in Section 7
is right only in the sense that there is no explicit bound.

**Sheet text.** Nothing has to be changed. The condition "once fixes 1 to 3 are in the proof" is met, so the text of Section 8 can be used as it stands. I compared it with the sheet as it is since
11:08 UTC and found no contradiction. (The sheet describes the potentials of [AM] in the words of arXiv v2, the text in the words of the journal; for bounded V this is the same class up to null sets.)
Optional, after the first sentence: "The constant C can be chosen to depend only on d, s, ω, T and on bounds for ‖V‖_∞ and for the W^{s,1} seminorm of V." If the project later presents the proof of
BLIND.md instead of Section 3', the sentence "The proof follows Anantharaman and Macià ..." has to be changed, and BLIND.md needs its own audit first.

**Computations.** `audit/check_repairs.py`, output in `audit/check_repairs.txt` (one core, one minute). Λ* = P_Λ(Z^d) for 400 random primitive lattices, d = 2,…,6. Lemma 4 (b) for
Λ = Z(1,1,0,0)+Z(0,1,2,1), index 11, with a trigonometric potential: the solutions on T⁴ and on T_Λ, computed by two different methods, agree for all 11 classes up to 1.2·10⁻⁹. The ratios in (a) and (c)
equal c_Λ up to relative errors below 10⁻⁹. The author's `code/check_twist.py`, run again, gives the same output.

**Not checked.** BLIND.md, except Lemmas 5, 6.1 and 6.2, which version 2 names as alternatives in Step 5. These are correct there, if (3.3) of version 2 takes the place of Proposition 4 of BLIND.md in the proof
of Lemma 6.2. In particular I did not check the set E of finite perimeter for d = 3 (BLIND.md, Part II), which version 2 mentions in Section 4, Remark (2); Theorem 2 does not use it. I did not write out the
detailed proofs that [AM] omit in their Section 4; version 2 says that it relies on the published statements there.

---

## 11. Final paper (22 December 2026, 14:22 UTC)

By the same AI referee. No human has checked the paper or this section. I read `papers/p301-schroedinger-observability-rough-potentials.tex`, version of 13:21:14 UTC, SHA-256
`40c59463ef7b1f47ebb3de4b99ca77ff750a2397fa0f6bc37a3eb6140b7fc9f8`, twice completely and Sections 2 to 7 a third time, and I recomputed every formula. The PDF (14 pages, SHA-256
`dc555ac874f90987a47822a32246698a4979c41e60e52cb1b966cbe89087593b`) is the compiled file. Numbers of theorems and formulas are those of the PDF, abbreviations like [BGSZ26] those of the paper.

**Verdict: VALID WITH MINOR FIXES.** No step of a proof has to be changed.

- **Theorems 1 and 5** (main proof, Sections 2 to 6, uniform constant): **VALID**.
- **Theorem 2** (closed set E, d ≥ 3): **VALID**.
- **Theorem 3** (unbounded potentials, more general observation sets): **VALID as a conditional statement**. The condition is [BZ25, Theorem 2.1], which is not refereed.
- **Section 9** is an outline of the proof that I audited in Sections 3 and 10 of this report, and it agrees with it.

Five corrections are required. They concern credit, wording and one interval in a quotation. The most important one is fix 1: Section 1.3 calls a method new that [BGSZ26] used for eigenfunctions in
the proof of its Theorem 8.1. I had not seen this before: my earlier sections mention only the formula (8.1) of that paper, not the method of its proof.

### Line by line

| Place | Result | What I checked |
|---|---|---|
| Lemma 4 | OK | (a) The average over z gives a constant C(d,s). (b), (c) The projection to frequencies in Λ and the truncation V_M (kernel J ≥ 0 with integral 1) are averages of translates of V, so B does not grow. (2.4) follows from the L¹ and the L^∞ bound. (d) Kolmogorov and Riesz |
| Theorem 5 implies Theorem 1; rank 0 | OK | C depends on ω only through the radius of a ball. Rank 0 is an exact formula |
| Lemma 6 | OK | [BD15, Theorem 2.4] is quoted for the right torus, with the right endpoint p_d and with the loss N^ε. Galilean shift; transfer to `H_0^Λ` by (2.2) |
| Lemma 7, cut-offs | OK | The constants depend on V only through B. (2.7) is exact |
| Lemma 8 | OK | See point 3 |
| Lemma 9 | OK | Gram matrix, path argument, all exponents: κ = d(2d+1)+1, a_d = (c+1)(d−1)+2c+d+3. a_d and m_d depend only on d. The argument also excludes infinite clusters |
| Lemma 10 | OK | See point 1 |
| Proposition 11 | OK | A cluster that meets the shell Z contains a point of length at least N/2, and N/2 > N^{1/2} = M^{a_d}, so it has lower rank. The change to the lattice `Λ_Ω`, to the averaged potential and to the restricted graph is right. C_1 = 8C_0, and N_0 is uniform |
| Lemma 12 | OK | The commutators sum up to `C_2 4^(-K)`; C_2 is uniform |
| Lemma 13 | OK | See point 5 |
| Lemma 14 | OK | Finite dimension by Proposition 11 and Lemma 12 for the time T'; invariance under the flow; an eigenfunction that vanishes on the open set where b ≠ 0 |
| Section 6, Case 1 | OK | Truncated at ℓ_j, the potential V_j has all its frequencies in Λ', which has lower rank. So the induction hypothesis applies on every coset of Λ' |
| Section 6, Case 2 | OK | Finitely many cosets up to vectors orthogonal to Λ; weak limit; u = 0 by Lemma 14; finite rank of `χ_0(4^(-K) H_0^Λ)`; first j → ∞, then K → ∞ |
| Section 7 (Theorem 2) | OK | (F1), (F2), measure, fractional seminorm, perimeter, the covering (7.1), both cases of α, the remark at the end |
| Lemmas 15, 16, Theorem 3 | OK (conditional) | Exponents, θ_2 < 1, hypotheses (a) and (b) of the quoted theorem. The shorter proof of case (ii) is right: the first part of the bound for h_n is small in L¹ in time and is treated with `sup_t ‖u(t)‖ ≤ C‖u‖_{X^b}`, the second with Lemma 16 |
| Section 9 | OK (outline) | [AM14] Lemma 26, Remark 28, Proposition 29 are the journal numbers; [BDL24, Theorem 3.8] is right |

### The points named in the assignment

1. *Normal form, (3.3) and (3.4).* Right for every M ≥ 1. For different clusters at distance at most M the values of |n|² differ by more than M^d. So `‖S‖ ≤ M^(-d) (3M)^(d/2) B`, and `[H_0,S] = W − D`
   holds exactly. Integration in t gives the factor 2+2TB. In (3.4) the entries of b² at distance more than M give `T M^(-1) ‖b²‖_*`, the other entries give `(2+2TB) M^(-d) ‖b²‖_*`.
2. *Uniformity in V.* Right. V enters every constant only through B, and B is bounded by the L^∞ norm and the W^{s,1} seminorm (Lemma 4(a)). The class is closed under everything that the proof does with V:
   averages over sublattices, truncation, translation, limits. The constants depend on d, s, b, T, B, not on Λ, n_0, V, u_0. N_0, C_1 and C_2 are fixed before the contradiction argument of Section 6 begins.
3. *Truncation.* M = N^δ with δ = 1/(2a_d). The part of the solution in the shell has Strichartz norm at most `C N^ε (1+TB) ‖u_0‖`, the rest is `O(N^(-2))` in L². Hölder with 1/2 = 1/(d+2) + 1/p_d and (2.4)
   give the operator norm error `C (N^ε M^(-s/(d+2)) + N^(-2)) = C (N^(-ε) + N^(-2))` for ε = δs/(2(d+2)). Right.
4. *Induction hypothesis.* It is assumed for all primitive Λ of rank r' < r, all cosets, all V in 𝒱_B(Λ), all T and all B, with one constant for each triple (r',T,B). It is used with the same T and B in
   Proposition 11 and in Case 1, and with shorter times in Lemma 14. There are no lower-dimensional tori in this proof: all functions stay on T^d, in the spaces `L²_{n_0+Λ}`, and the observation function b
   (smooth, not zero) is the same in the whole induction. So ω is never projected, and the difference between Λ and P_ΛZ^d (audit step 9) is not a difficulty here; it enters only in Case 2, where it is treated.
5. *Unique continuation.* Lemma 13 is the classical theorem for φ in H² with |Δφ| ≤ c_0|φ|. The paper proves it (Carleman estimate with the weight e^(2τ/|x|)), so nothing is quoted. It is used only for
   eigenfunctions of −Δ+V with V real and bounded. The proof is right, also for d = 1.
6. *Theorem 2.* Right, see the table. For V = 1_E itself the estimate already follows from the criterion [BZ25, Theorem 1.8]; the paper says this only at the end of Section 7, see fix 7.
7. *Theorem 3.* That it is conditional is said in the heading of the theorem, in the sentence before it, in the abstract and in the title of Section 8.
8. *Quotations, credit, "as far as we know".* The quotations are verbatim and the theorem numbers are right, except for the interval in fix 4. "As far as we know" occurs five times. Four are right: Theorem 1 is new
   for d ≥ 4 (twice), the case of all bounded V is open, the uniform integrability for eigenfunctions is open. The fifth, on the method, is wrong, see fix 1.

### Required fixes

**Fix 1 (Section 1.3, "The method"; credit).** [BGSZ26], proof of Theorem 8.1 for d ≥ 3 (pp. 22-23, formula (8.2)): the frequencies of an eigenfunction lie on a sphere of radius ρ. The clusters have distance more
than N = C_n ρ^(2/(n+2)!). The density g is split into P_N g and (1−P_N)g. The first part couples only points of the same cluster and is treated by induction on the dimension, with a constant that depends on g only
through its norm. For the second part Hölder and the decoupling theorem of Bourgain and Demeter lose N^(ε/2), and the smoothness of g gains N^(−ε). These are the steps (1) and (2) of Section 1.5 of the paper, for
eigenfunctions instead of the evolution equation. So only the use for a rough potential in the equation can be called new. The abstract claims nothing new about the method and can stay.

Old:

```tex
New, as far as we know, is the way in which the smoothness of $V$ is used: we truncate $V$ at a small power of the frequency of the data. For this we need an induction hypothesis that is uniform also in the potential. (For $d=2$ compare \cite[Proposition~5.1]{BBZ13}.)
```

New:

```tex
The way in which we use the smoothness of $V$ is close to the proof of \cite[Theorem~8.1]{BGSZ26}. There the frequencies of an eigenfunction lie on a sphere of radius $\rho$, and a density is truncated at a small power of $\rho$; the smooth part is treated by clusters and an induction on the dimension, and the rest by the decoupling theorem of \cite{BD15}, whose loss $\rho^\eps$ is compensated by the smoothness of the density. As far as we know, this argument has not been used before for a rough potential in an observability estimate. It needs an induction hypothesis that is uniform also in the potential. (For $d=2$ compare the remark on continuous potentials in the introduction of \cite{BZ12}, and \cite[Proposition~5.1]{BBZ13}.)
```

**Fix 2 (abstract).** For d ≤ 2 the sentence is false: every bounded function of x is then a function of at most two variables and belongs to the algebra of Burq and Zhu.

Old:

```tex
The class contains indicator functions of closed sets that belong neither to the class of potentials of Anantharaman and Maci\`a (2014) nor to the algebra of Burq and Zhu (2025).
```

New:

```tex
For $d\ge3$ our class of potentials contains indicator functions of closed sets that belong neither to the class of Anantharaman and Maci\`a (2014) nor to the algebra of Burq and Zhu (2025).
```

**Fix 3 (Provenance, two places).** The text describes the state before this check.

Old:

```tex
the proof of case~(ii) there was shortened later.
```

New:

```tex
the proof of case~(ii) there was shortened later, and the second agent accepted the shorter proof too.
```

Old:

```tex
Of this proof the second agent checked only Lemmas~\ref{lem:glue}, \ref{lem:ucp} and~\ref{lem:invisible}; it also confirmed the uniformity of the constant by a different compactness argument. The first agent read the whole proof and found no gap, and an AI agent checked every step again when this paper was written.
```

New:

```tex
The first agent read the whole proof and found no gap, and an AI agent checked every step again when this paper was written. Then the second agent checked the first complete version of the paper line by line, including this proof. It found no error in the proofs and asked for corrections of wording and credit, which are made here. Earlier it had confirmed the uniformity of the constant by a different compactness argument.
```

**Fix 4 (Section 8, quotation of [BZ25, Theorem 2.1]).** Burq and Zhu assume in (1.6) that the support of χ is contained in (−π,π) × T^d. For a measurable set whose closure reaches t = ±π this is not satisfied. The proof
of Theorem 3 uses only sets in (−3,3) × T^d.

Old:

```tex
let $\Om'\subset(-\pi,\pi)\times\T^d$ be measurable, $|\Om'|>0$.
```

New:

```tex
let $\Om'\subset(-3,3)\times\T^d$ be measurable, $|\Om'|>0$.
```

**Fix 5 (Section 1.2, definition of 𝒜 and [BZ25, Theorem 1.2]).** A locally Riemann integrable function of (t,x) need not be bounded in t, so it need not be in L^∞. And V does not depend on t in [BZ25].

Old:

```tex
that contains all locally Riemann integrable functions of $(t,x)$ and all bounded measurable functions
```

New:

```tex
that contains all bounded locally Riemann integrable functions of $(t,x)$ and all bounded measurable functions
```

Old:

```tex
prove observability for real $V\in\cA$.
```

New:

```tex
prove observability for all real potentials $V=V(x)$ that belong to $\cA$ as functions of $(t,x)$.
```

### Optional fixes

Fixes 6 to 8 concern credit, and I recommend them. Fixes 9 to 12 only make the reading easier.

**Fix 6 (abstract).** The introduction says this under "A shorter way"; a reader of the abstract alone does not see it.

Old:

```tex
For $d\ge4$ it is new as far as we know, and the case of all bounded potentials stays open.
```

New:

```tex
For $d\ge4$ it is new as far as we know, although it can also be deduced from a trace inequality of Burq, Germain, Sorella and Zhu (2026) and an unrefereed criterion of Burq and Zhu (2025). The case of all bounded potentials stays open.
```

**Fix 7 (Section 1.2, after Theorem 2).**

Old:

```tex
For $d\ge4$ our set $E$ has finite perimeter.
\end{theorem}

The last theorem is conditional.
```

New:

```tex
For $d\ge4$ our set $E$ has finite perimeter.
\end{theorem}

For $V=1_E$ itself the estimate \eqref{eq:obs} also follows from the more general criterion \cite[Theorem~1.8]{BZ25} alone, see the remark at the end of Section~\ref{sec:example}.

The last theorem is conditional.
```

**Fix 8 (Section 1.1).** [BZ12], introduction: "The methods of this paper can be extended to the case of V ∈ C⁰(T²) by first showing that the constant in the high frequency estimate (3.1) is independent of V for V in a
bounded subset of L^∞ and then using approximation and a perturbation argument." Fix 1 refers to this remark.

Old:

```tex
proved \eqref{eq:obs} for $d=2$ and $V\in C^\infty(\T^2)$ and conjectured it for bounded $V$.
```

New:

```tex
proved \eqref{eq:obs} for $d=2$ and $V\in C^\infty(\T^2)$, remarked that the method extends to continuous $V$, and conjectured the estimate for bounded $V$.
```

**Fix 9 (Section 8, after the first sentence).** The letters b and θ change their meaning.

Old:

```tex
In this section $\T^{1+d}=\T_t\times\T^d$ with $\T_t=\R/2\pi\Z$.
```

New:

```tex
In this section $\T^{1+d}=\T_t\times\T^d$ with $\T_t=\R/2\pi\Z$. From here on $b$ is an exponent and $\theta,\theta_1,\theta_2$ are numbers in $[0,1]$; the functions $b$ and $\theta$ of Section~\ref{sec:prep} do not occur any more.
```

**Fix 10 (end of the proof of Lemma 10).** The proof treats f in the domain of H_0.

Old:

```tex
This proves \eqref{eq:nf2}.
```

New:

```tex
This proves \eqref{eq:nf2} for these $f$, and by density for all $f$.
```

**Fix 11 (proof of Lemma 10, domain of H_0).** The reason was missing.

Old:

```tex
(By \eqref{eq:schur} the operator $(1+H_0)S(1+H_0)^{-1}$ is bounded, so $S$ preserves the domain of $H_0$.)
```

New:

```tex
(Since $1+|P_\La n|^2\le2(1+|n-n'|^2)(1+|P_\La n'|^2)$, the operator $(1+H_0)S(1+H_0)^{-1}$ is bounded by \eqref{eq:schur}, and so $S$ preserves the domain of $H_0$.)
```

**Fix 12 (before Theorem 3).** Burq and Zhu assume that −Δ+V is essentially self-adjoint on C^∞. For d ≥ 2 or r ≥ 2 this is true by the theorem of Kato and Rellich, and the closure is the form sum. Only for d = 1 and
3/2 < r < 2 can V fail to be in L².

Old:

```tex
If $V$ is not bounded, then $-\Delta+V$ is defined as a form sum.
```

New:

```tex
If $V$ is not bounded, then $-\Delta+V$ is defined as a form sum. (For $d\ge2$ or $r\ge2$ this is the closure of $-\Delta+V$ on $C^\infty(\T^d)$, the operator in \cite{BZ25}.)
```

I tested all fixes on a copy outside the repository: every old text occurs exactly once, and the file compiles without warnings. With the required fixes alone, and also with all fixes, the paper has 15 pages. The same
texts are in `audit/paper/fixes.json`.

### Texts for the sheet

**SHEET-PAPER.md** (SHA-256 `6fd9fe7320c7cf79f3815cb26dc6466626d14fb3de95fd9780e1a063a5d06e61`) is right except for the two sentences on the audit, which are out of date, and the number of pages.

- Old: "The proof described above passed a hostile audit by another AI agent. Of the main proof the auditor checked only three lemmas; the other steps were checked by the AI agents that read it and wrote it up."
  New: "The proof described above is outlined in Section~9 of the paper. Both proofs passed a hostile audit by another AI agent."
- Old: "(14 pages, 2026, …)". New: the number of pages of the final version (15 with the fixes above).
- Optional. "Quotes only the Strichartz estimate" is a little too strong, because standard theorems are quoted too. The paper itself says "the only theorem on dispersive equations that we use".

The whole corrected paragraph (it compiles in the sheet):

```tex
{\sloppy The proofs are written up in the paper ``Observability of the Schr\"odinger equation on tori for rough bounded potentials'' (15 pages, 2026, \texttt{papers/}\allowbreak\texttt{p301-schroedinger-}\allowbreak\texttt{observability-}\allowbreak\texttt{rough-}\allowbreak\texttt{potentials.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build). The main proof of the paper is not the one described above but the one found in the blind reconstruction: an induction on the rank of sublattices of \(\Z^d\). Its only input from the literature on dispersive equations is the Strichartz estimate of Bourgain and Demeter, and it gives the uniform constant. The proof described above is outlined in Section~9 of the paper. Both proofs passed a hostile audit by another AI agent. The statements for unbounded potentials and for observation sets without interior are conditional on the unrefereed preprint of Burq and Zhu. The paper is not refereed, and no human has checked it.\par}
```

**The writer's proposal** ("A second proof, found in the blind reconstruction, is the main proof of the paper ..."). I had only these words, not the whole text. They are right in content. But "second proof" is misleading:
in the paper "A second proof of the estimate (outline)" is the title of Section 9, and that is the other proof, the one through Anantharaman and Macià. Write "Another proof, found in the blind reconstruction, is the
main proof of the paper". The paragraph above already says the same, so only one of the two texts should go on the sheet. I recommend the paragraph above.

**The sheet itself** (`problem.tex`, section "Our progress") needs no other change. It does not claim a new method, and the label "verified (passed hostile audit and blind reconstruction)" stays right.

### Computations and limits

`audit/paper/check_paper.py`, output in `check_paper.out.txt` (one core, 48 seconds): (3.3), (3.4) and the bound for S in nine cases with d = 1, 2, 3; the largest quotients of left and right side are 0.035, 0.011 and 0.119,
and `[H_0,S] = W − D` holds up to 10⁻¹⁴. For d = 2 the clusters of rank 2 lie in |n| ≤ 5.4, 20.8, 67.2 for M = 2, 3, 4. (2.7) holds up to 2·10⁻¹⁶. The exponents were checked exactly for d ≤ 8. For Λ of rank 1 in d = 2 the smallest
eigenvalue of the observability form is positive in all cases and tends to T times the mean of b² for long lattice vectors, as Case 1 predicts. `audit/paper/check_carleman.py`: the identities in the proof of Lemma 13 hold up to
10⁻¹⁵ for d = 1, 2, 3. These are tests of formulas, not proofs.

**Not checked.** Of [Bo14] I read only the abstract, and [Ja90] I could not open; the paper says the same about itself. I read the proofs of [BZ25, Theorem 2.1] and [BGSZ26, Theorem 8.1], but this was not a referee's check.
[AM14] omits the detailed proofs of its Section 4; only the outline in Section 9 depends on them. I judged the text of the paper and did not compare it line by line with BLIND.md; the other set E in BLIND.md, Part II, is not
used in the paper, and I did not check it. The search on arXiv finds only part of the literature, so "as far as we know" is all that can be said about Theorem 1.
