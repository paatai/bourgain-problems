# AUDIT-C: Theorem C of CONSTRUCTOR.md (P217, the Long-Lubotzky-Reid conjecture)

Hostile audit by an AI worker, 22 December 2026 (UTC times). Scope: **Theorem C**, the version from refereed inputs only. That is
Sections 2.3 to 2.5, 3, 5 and 7 of CONSTRUCTOR.md and what they use (also 4.2, Step 3). Theorems A and B, novelty and the literature
are audited by someone else. BLIND.md was not opened. No human has checked this report.

*Version.* I read the file between 08:30 and 08:57. It was changed at 09:22 (credit; new Section 12). I compared the text I had read
with the new file (SHA-256 `50c86c6a0742098d591cae8a7ec8da638a758a449336bc208af9d91db27faa43`): lines 121-823, that is Sections 2 to 7, are identical.

**Verdict: VALID WITH MINOR FIXES.** I went through the proof three times and found no gap in the constructor's own argument. The
fixes concern the cited inputs. The most important one: the published proof of [SGV], Proposition 8 and Corollary 6, uses a theorem
of Varjú whose published proof contains an error that has been acknowledged in print (by Longo and Salehi Golsefidy, who say that it can be corrected).
Moreover, Theorem C needs these results for prime moduli only, and for these there are other published sources; I checked that they fit
(Section 4, Issue 1).

---

## 1. Claim as stated

Theorem B, line 627, and Theorem C, line 656:

> "Let n ≥ 1 and let Γ be a finitely generated subgroup of GL(n,C) whose Zariski closure is semisimple (connected or not). Then Γ has
> normal subgroups N_1 ⊃ N_2 ⊃ ... of finite index with ∩_j N_j = {1} such that Γ has property τ with respect to {N_j}."

> "**Theorem C.** The statement of Theorem B holds without any condition. The inputs are [SGV], [Nori], [CM] and textbook facts."

## 2. Does it answer the sheet's question

| Sheet P217 | Theorem C |
|---|---|
| "any finitely generated subgroup Γ of GL(n, C) with semi-simple Zariski closure" | every n ≥ 1, every f.g. Γ ⊂ GL(n,C), closure semisimple, connected or not |
| "has a co-final (nested) L = {N_i} of finite index normal subgroups" | N_1 ⊃ N_2 ⊃ ..., normal in Γ, finite index, ∩ N_j = {1} |
| "for which Γ has property τ with respect to L" | property τ with respect to {N_j}, for every finite symmetric generating set |
| "It seems reasonable to believe that moduli q = p^n and the proof of our theorem may provide an approach." | not used: N_j comes from products of j different primes p_1 < ... < p_j, a very sparse sequence |
| "What remains: Γ ≤ GL_n(C) with transcendental entries." | included |

**Yes, for the conjecture itself, in its stronger reading (co-final and nested). No, for the suggested route through p^n.** Nothing is proved
about moduli p^n; the constructor says so in 8.2. The sheet's own (unaudited) remark that the transcendental case "seems to reduce to p-adic spectral gap for
non-algebraic dense subgroups, which is open" concerns that route only: with a new prime in each step, one never needs more than reduction modulo p.

I read the definitions in the published version of [LLR], pp. 152-153. "Co-final" is defined there by ∩ = {1}. (It cannot mean "cofinal
among all subgroups of finite index": for a free group that would give the full property τ, which is false.) "Property τ with respect to L"
and "(n,k,c)-expander", with the vertex boundary ∂A = {v : d(v,A) = 1}, agree with (τ) in Section 1.2. The family may be chosen
freely, so a very sparse family is legitimate.

## 3. Step-by-step check

### 3.1 The inputs, read at the source

1. **[SGV], Corollary 6** (arXiv v3, p. 4). Quotation exact. Hypotheses: k a number field, S finite and symmetric, Zariski closure
   semisimple, square-free ideals with large prime factors. Not assumed: connected, simply connected, k = Q. Used once (Step 1), for Δ = s(ψ(Γ_1)) ⊂
   GL_N(K) and for single prime ideals of degree one. The closure of Δ is computed in Step 0. **OK** as a citation; for its proof see Issue 1.
2. **[SGV], Proposition 8** (pp. 4-5). Quotation exact. Hypotheses: 𝐆 connected and perfect over Q, Γ f.g. and Zariski dense in 𝐆(Q), q square-free
   and prime to the denominators. δ depends only on ε and 𝐆. μ and ν are *arbitrary* probability measures on π_q(Γ). Used once (Step 3), for
   𝐆 = 𝒢_Q, Γ = Λ, q = p. 𝐆 and Λ are fixed before p, φ and b, so there is one δ. The measures ν_j do not come from Λ, and need not.
   **OK** as a citation; for its proof see Issues 1 and 2.
3. **[Nori]**, Theorem B(1), Theorem C, Lemma 3.5, Remark 3.6(v), compared with the page images. Theorem B is for *all* subgroups of GL_n(F_p),
   p > c_2(n); Theorem C for all subgroups, p ≥ n. Used with n = N, and in Case 3 of Lemma 7 with n = dim 𝔤_{i_0} ≤ N². **OK.**
4. **Lang-Weil, [CM] Theorem 7.1**: absolutely irreducible F_q-variety of dimension r > 0, q > 2(r+1)δ². Used for X_𝔭 with a degree bound that
   does not depend on 𝔭. **OK.**
5. **Group schemes over Z, Stacks 0559, 05F7, 07NA, Chebotarev, Bezout**: hypotheses satisfied. **OK.**
6. **Representations of SL(2,F_p) have dimension ≥ (p−1)/2** (4.2, Step 3). The set of eigenvalues of σ(u) is stable under ζ → ζ^{a²}. **OK.**

### 3.2 Section 3 (elementary lemmas)

7. **(3.1).** All diagonal entries of Av^ℓ are μ^{*ℓ}(ker π). **OK.**
8. **Lemma 1(a).** Recomputed: 4h²/k² ≤ 8(1−λ); lower end −1 + 2/k because 1 ∈ S_1. **OK.**
9. **Lemma 1(b), (c).** ‖sf−f‖² = 2|sA ∖ A| for f = 1_A − |A|/|Q|. Gives the expander definition of [LLR]. **OK.**
10. **Lemma 2, surjectivity.** Goursat for arbitrary finite groups. A common non-trivial quotient R of H_j and Q_{j−1} has a non-trivial irreducible
    representation; it is one of H_j, so |R| ≥ 1 + d_j² > Π_j ≥ |R|. Simplicity is not needed. **OK.**
11. **Lemma 2, gap.** U and V are invariant. A non-zero eigenspace in V has no non-zero H_j-invariant vector, so its dimension is ≥ d_j. Then
    d_jλ^{2q} ≤ |Q_j|(1/|H_j| + (1−κ)^{2q}) ≤ 2Π_j ≤ d_j^{1/2}. 2q ≤ 2log|H_j|/κ needs log|H_j| ≥ 2, which holds since |H_j| ≥ 17. Result
    exp(−κ/(4B)), and by induction the same number bounds the norm on U: **nothing is lost as j grows. OK.** This is the key step.
12. **Lemma 3.** The mean over cosets of Q_1 commutes with left translations because Q_1 is normal. Both parts recomputed. **OK.**
13. **Lemma 4.** Maximal ideal of A[1/b] ⊗ Q; primes that split completely. **OK.**

### 3.3 Section 5

14. **5.1.** Γ_0 = Γ ∩ G^0 is normal, f.g., Zariski dense in G^0. **OK.**
15. **5.2.** 𝒢 ⊂ SL_{N,Z}; flatness principle; η_α over Z[1/m]; (5.1); Λ Zariski dense. m depends on 𝒢 ⊂ SL_N and on choices over Q only. **OK.**
16. **(F1).** E_i(exp(t log x)) has degree ≤ (N−1)deg E_i in t and the p zeros 0, ..., p−1, so it vanishes for large p. Lie Λ̃_p ⊃ 𝔤_p by (5.1), so
    Λ̃_p = 𝒢_p, and Theorem B(1) gives Λ_p = H_p. The bound for p is uniform. **OK.**
17. **(F2).** Index ≤ 2^{N−1} is 3.6(v) for the group Λ_p. H_p may be a proper subgroup of 𝒢(F_p) (PGL_2, SO_4); this is respected everywhere. **OK.**
18. **(F3).** A non-trivial representation of H_p is non-trivial on some η_{α,p}(SL(2,F_p)). p + 1 ≤ ((p−1)/2)² for p ≥ 7. **OK.**
19. **(F4).** Induction over hyperplane sections, Bezout. C_M = M∏ deg E_i does not depend on p. **OK.**
20. **(F5).** det(f_i(g_j)) ≠ 0 for some g_j ∈ Λ; the relations have coefficients in Q and reduce for almost all p. **OK.**
21. **Lemma 7, (5.2) and (α).** 𝔤_p is the direct sum of the reductions 𝔤_{i,p}. By Burnside over Q and (F1) the image of H_p spans ⊕ End(𝔤_{i,p}), so
    the H_p-invariant subspaces are the partial sums. **OK.**
22. **Lemma 7, (β) and M_0.** M_0 = N·J! depends on N only. It is fixed before D and before the last enlargement of m. exp(q_0 ad e_α), exp(q_0 ad f_α)
    do not commute on 𝔤_i. (The entry in question is divisible by the primes p ≤ J, so these are among the excluded primes.) **OK.**
23. **Lemma 7, Case 1.** W = 𝔤_p ⇒ H̃ = 𝒢_p ⇒ H ⊃ H^+ = 𝒢(F_p)^+ = H_p. **OK.**
24. **Lemma 7, Case 2.** g(x) = ℓ(x w adj x), degree ≤ N; zero on H because H permutes its elements of order p. **OK.**
25. **Lemma 7, Case 3.** If x ∈ H and x^p = 1, then log x ∈ W commutes with 𝔤_{i_0,p}, so ρ_{i_0}(x) = 1. Hence p ∤ |ρ_{i_0}(H)|: an element of
    order p lifts to an element of p-power order, and this has order p as p ≥ N. Theorem C then gives a commutative normal subgroup of index ≤ J. C = 0 on H × H.
    C(x̄,ȳ) ≠ 0 for the reductions of x_{i_0}, y_{i_0} ∈ Λ. The choice of g covers both possibilities (F(·,h_0) ≢ 0 for some h_0 ∈ H, or F(x̄,·) = 0 on H).
    W = 0 is included. The three cases are exhaustive, since "invariant under 𝒢_p" implies "invariant under H_p". **OK.**
26. **5.5, (5.3).** Both directions checked; uses that A contains the coefficients of ψ and ψ^{-1}. ker r_φ is normal in all of Γ. **OK.**
27. **5.5, Γ_1.** Characteristic in Γ_0, so normal in Γ; f.g.; dense; ρ_φ(Γ_1) ⊂ H_p for every φ and large p. **OK.**
28. **Lemma 8.** φ(a_1) ≠ 0 makes the D vectors independent over F_p, hence over F̄_p, so no g from Lemma 7 vanishes on ρ_φ(Γ_1). **OK.**
29. **Proposition 9.** The h_j run through all of Γ ∖ {1}, not only Γ_1; h_j ∉ ker r_{φ_j}; b_j is fixed first, then p_j and φ_j. The conditions on p_j are lower bounds
    that depend on p_1, ..., p_{j−1} only. B = 2d_G. Lemma 3 is applied with Q_1 ≅ ∏H_{p_i}. The constant for (τ) does not depend on j. **OK.**

### 3.4 Section 7

30. **Order of the constants** (line 673). Followed through the text; no constant depends on a later one. **OK.**
31. **Step 0.** If g vanishes on Δ and not on 𝒢_K, then g mod 𝔭 vanishes on H_p and not on 𝒢_p for almost all 𝔭 of degree one, against (F2) and (F4). **OK.**
32. **Step 1.** The vector c̄ is found *after* reduction modulo 𝔭; c is never reduced. So the bound is uniform in c ∈ C^D. p ∈ (X/2,X], X = exp(λ_0ℓ/d_G),
    c_1 = λ_0/d_G. Edges counted with multiplicity when s∘ψ is not injective on S_1. **OK.**
33. **Step 2, (7.1), (7.2).** Correct also when M_a is not unique and det M_a = 0. At most w homomorphisms over each point of F_p^r. r = 0 is treated. **OK.**
34. **Step 2, heights.** Linear in ℓ: deg ≤ wuδ_0, |q_a| ≤ 2^w w! Y_1^w, u = ℓM_0D. **OK.**
35. **Step 2, good φ.** |q_a| ≤ p^{1/2} < p, so q̄_a ≠ 0. Union bound over ≤ k^{ℓD} ≤ p^{1/8} determinants: at most p^{r−1/2} bad φ. **OK.**
36. **Step 2, #Hom(A,F_p) ≥ ½p^r.** K_0 is algebraically closed in Frac(A), so the generic fibre is geometrically irreducible. The degree bound
    δ_1 = ∏ max(1,deg G_i) does not depend on 𝔭. **OK.**
37. **Step 2, φ(b) ≠ 0.** At most C_b p^{r−1} homomorphisms kill b. C_b enters only through the lower bound for p, not through κ. **OK.**
38. **(G1), (G2).** For H ⊂ H_p proper, all D × D determinants on E vanish modulo φ, hence in A because φ is good, so E lies on one hypersurface
    over C, and Step 1 applies. **OK.**
39. **Step 3, cosets.** μ^{*ℓ_1}(yH)² ≤ μ^{*2ℓ_1}(H) by symmetry; all cosets, all l ≥ ℓ_1. ε_0 = c_1c_2/(4d_G) < 1. **OK.**
40. **Step 3, flattening.** At most k_0 steps, k_0 depends on ε_0 and δ only. ‖ν_0‖_2² ≤ |H_p|^{−ε_0} from H = {1}. **OK**, given Proposition 8.
41. **Step 3, multiplicity.** 2εd_G ≤ 1/16; |λ|^{2L_0} ≤ p^{−1/2}; 4L_0 ≤ 2^{k_0+1}c_2 log p. κ = 1 − exp(−1/(2^{k_0+1}c_2)) does not depend on p, φ, b. **OK.**
42. **Conclusion.** Proposition 10 ⇒ (UG) ⇒ Proposition 9 ⇒ Theorem C. Finite Γ is treated in 1.2. **OK.**

No step is marked GAP or ERROR.

## 4. Issues

### Issue 1 (most serious; repairable). An input rests on a proof with an acknowledged error

*The chain.* [SGV], p. 33: "Proposition B and Theorem C together imply Proposition 26, when G is semisimple". Proposition 26 gives Proposition 8;
Propositions 7 and 8 give Theorem 1 and Corollary 6. Proposition B is Proposition 14 of Varjú, "Expansion in SL_d(O_K/I), I square-free",
J. Eur. Math. Soc. 14 (2012) 273-305.

*The error.* B. Longo and A. Salehi Golsefidy, "Towards super-approximation in positive characteristic", J. London Math. Soc. 105 (2022) 1200-1261, read as
arXiv:1908.07014v2, p. 32 (the file is in the constructor's refs/, but he does not mention the point; [Var12] is the paper just cited):

> "It should be pointed out that there is an error in the proof of [Var12, Corollary 14]. Our modified axioms help us to resolve this issue;
> Varjú has also communicated to us a way to correct the proof without changing the original assumptions."

On p. 33 they replace the assumption (A4) of Varjú (ℓ²-flattening for each factor) by a product theorem for each factor and say that this resolves the error.
Longo's thesis (2016, escholarship.org/uc/item/33w4d38c) says the same. I found no erratum.

*Where it is (my reading).* The only corollary in that part of Varjú's paper is Corollary 19 (JEMS p. 294, arXiv p. 24), so "14" is probably a misprint. Its proof applies
(A4) to a measure λ_m of which only λ_m(gH) < L·D^{−δ″} is known, where D may be as small as |G_i|^δ. So the gain δ′ from (A4) depends on δ, while δ is chosen later in terms of δ′.

*What it touches.* Step 3 if 𝒢 has at least two simple factors. Step 1 in general, even for 𝒢 = SL_2, because the closure of Δ in the restriction of scalars from K to Q
usually has several factors. It does not touch Proposition 7 of [SGV] (escape), nor Proposition 8 for q = p and one simple factor: this is (A4), proved directly in
[SGV], pp. 39-40.

*Can one use the corrected theorem?* Not directly: Proposition 33 of Longo and Salehi Golsefidy assumes pairwise non-isomorphic factors, so it does not literally cover SL(2,F_p) × SL(2,F_p).

*Repair.* Theorem C needs only **prime** moduli, so the number of factors is bounded. For this case two published sources avoid Varjú's Proposition 14:

- [BGGT] Breuillard-Green-Guralnick-Tao, JEMS 17 (2015) 1367-1434 (read as arXiv:1309.1975v2), Theorem 8.1, p. 49: "Let G be a product of finite simple (or quasisimple) groups of Lie
  type and suppose that A a K-approximate subgroup of G. Then either |A| ⩾ |G|/K^C, or there is a proper subgroup H of G and x ∈ G such that |A ∩ xH| ⩾ |A|/K^C, where C > 0 is a
  constant depending only on the rank of G." Almost direct products (p. 48) and isomorphic factors are allowed.
- [Br] E. Breuillard, "Approximate subgroups and super-strong approximation", in: Groups St Andrews 2013, LMS Lecture Note Ser. 422 (2015), 1-50 (read as arXiv:1407.3158v2). The constructor
  already cites it in Step 1, for its Theorem 7.2.

**R1, Step 3 without Proposition 8.** Apply [Br], Proposition 3.1 (the Bourgain-Gamburd machine for an arbitrary finite group G_0) to G_0 = H_p and μ_φ. (It is stated for the uniform measure on a symmetric
generating set; the proof works for every symmetric probability measure whose support generates G_0.) It has three hypotheses, for all quotients G of G_0:

- (i) faithful representations of G have dimension ≥ |G|^β. This is (F3), since |H_p| ≤ (p+1)^{d_G}.
- (ii) every |G|^δ-approximate subgroup of G has at least |G|^{1−ε} elements or is contained in at most [G:H]^ε/|G|^δ left cosets of a subgroup H. This is [Br], Section 4.15, a consequence of
  [BGGT], Theorem 8.1; it applies because for p ≥ 5 H_p is an almost direct product of a bounded number of quasi-simple groups.
- (iii) μ^{*n}(H) ≤ [G:H]^{−κ} for some even n ≤ log|G| and all subgroups H. This is (G2) with n = ℓ(p) and κ = ε_0;
  ℓ(p) ≤ c_2 log p < log|G| for every non-trivial quotient G.

The conclusion is a lower bound for the spectral gap in terms of β, κ and δ(ε), ε = min(β,κ)/4. So the bound is uniform in p, φ and b, and with 1 ∈ S_1 this is Proposition 10.
R1 replaces everything in Step 3 after (G2).

**R2, Step 1 without Corollary 6.** The statement needed is in [Br], Remark 6.5: "if Γ is a Zariski-dense subgroup of G(K) for some number field K and semisimple algebraic K-group G, then the
quotients of Γ modulo prime ideals of O_K will be expanders." Its proof uses a theorem (5.1 there) whose source is quoted as "in preparation". A route through refereed results only:
let M be the Zariski closure of Δ in Res_{K/Q} SL_N. M^0 projects onto each conjugate of 𝒢, so it is semisimple. [SGV], Proposition 7, for Δ ∩ M^0 gives a finite symmetric set S′ ⊂ Δ ∩ M^0 with
escape from all proper subgroups modulo p at every even time ≥ log p. For 𝔭 | p of degree one, reduction modulo 𝔭 factors through reduction modulo p; the image of Δ ∩ M^0 is H_p for large p, as proper
subgroups of H_p have index ≥ (p+1)/2; preimages of proper subgroups are proper with the same index. This is hypothesis (iii) for S′ on H_p, and (i), (ii) are as in R1. So S′ has a uniform gap on H_p,
hence also S_1, because S′ consists of words of bounded length in S_1 and 1 ∈ S_1.

*What I verified for R1 and R2.* The proof of [Br], Proposition 3.1, given the flattening lemma ([BGGT], Proposition A.1); the proof of [BGGT], Theorem 8.1, given the product theorem for one factor
(Breuillard-Green-Tao, Pyber-Szabó), including isomorphic factors and central quotients; the hypotheses (i)-(iii). A brute-force test for PSL(2,5)² is in Section 5. One slip in [Br], Section 4.15: the value given for δ is too large, the argument there
needs (C+1)δ ≤ ηε²/(2r). This is harmless, only the existence of δ matters.

*Why not simply quote [Br], Theorem 7.2, for Step 1?* It contains the claim. But its printed proof passes to a number field without saying what becomes of the subvariety V, which may have transcendental
coefficients. The constructor's argument (c̄ is found after the reduction) settles exactly this. His proof should stay; only the input should be changed.

*Fix:* mention the error and the correction, or (better) base Steps 1 and 3 on R1 and R2. Then "from refereed inputs only" is true without a reservation.

### Issue 2 (minor; repairable). Isogeny type in the proof of [SGV], Proposition 8

[SGV] treat π_p(Γ) as a *direct* product of quasi-simple groups (pp. 9, 31 and assumption (A0), p. 38). If G^0 is not simply connected, H_p can be a central product that is not direct,
for example for SO(4), of type (SL_2 × SL_2)/±(1,1). The *statement* of Proposition 8 has no such restriction, so the constructor's citation is legitimate, but a reader who
checks the black box will stumble here. Any of the following closes the point.

- R1; both sources allow almost direct products explicitly.
- Pull the measures back along ι: 𝒢̃(F_p) → H_p with finite kernel Z_p. Then ‖μ̃‖_2² = ‖μ‖_2²/|Z_p|, pull-back commutes with convolution, proper subgroups go to proper subgroups (𝒢̃(F_p) is
  perfect), and [𝒢̃(F_p) : H̃] ≤ |Z_p|·[H_p : ι(H̃)]. So the hypotheses hold upstairs with ε/2, and the conclusion holds downstairs. Tested numerically (Section 5).
- Replace Γ_1 and S_1 by their full preimages in the simply connected cover. (The paper has a remark of this kind for connected G, its Remark `rem:cover`.)

### Issue 3 (minor). The remark "Second refereed source for Step 3" is not correct as it stands (lines 820-821)

It says that the machine is Proposition 3.1 of [BGGT] with their Theorem 8.1. But hypothesis (ii) of that proposition is the product theorem for one factor, which *fails* if there are two or more simple
factors; [BGGT] say so on pp. 48, 53 ("does not hold as such") and 54. The right reference is Proposition 3.1 and Section 4.15 of [Br], where hypothesis (ii) is formulated with cosets of subgroups, or the
modified "Phase II" of [BGGT], pp. 53-54. The case of several factors matters, since Step 3 is stated for all 𝒢.

### Issue 4 (scope). The route p^n

The one-line question on the sheet ends with "via moduli p^n". The theorem settles the conjecture and not this approach. This should be said wherever the result is announced. The question of
a p-adic spectral gap for groups with transcendental entries stays open.

### Small remarks

- Section 10(a): none of the 12 cases satisfies hypothesis (iii) of Lemma 2, d_2 ≥ 4Π_2², and in the last six the computed bound is > 1, that is empty. So the table does not test the lemma as stated. My
  Part A does (Section 5).
- Step 2 enlarges m and A after Steps 0 and 1. "Nothing is affected" is correct; one could add that s extends to A[1/m] because K has characteristic 0.
- The same three citations are in papers/p217-long-lubotzky-reid-property-tau.tex: lines 572 (Corollary 6), 646 (Proposition 8) and 713 (the remark of Issue 3). I looked at the paper for these citations only.

## 5. Computations rerun

All runs on one core. These are sanity checks in small cases; they are not evidence for asymptotic statements.

| script | what is tested | result |
|---|---|---|
| scripts/specialisation_gap.py (constructor) | table 10(b) | rerun identical up to timings (audit-c/rerun_specialisation_gap.out) |
| scripts/product_gap.py (constructor) | table 10(a) | rerun complete, all 12 cases identical up to timings (audit-c/rerun_product_gap.out) |
| audit-c/lemma2_exact.py, A | Lemma 2 with **(i)-(iii) all satisfied**: Z/2 × SL(2,37), Z/2 × SL(2,41), Z/3 × SL(2,73), six cases, norms by twisted averages | norm ≤ exp(−κ/(4B)) in all six |
| audit-c/lemma2_exact.py, B | (3.1), Lemma 1(a), (c), brute force over subsets, 60 random groups of order 2 to 18 | 0 violations |
| audit-c/lemma2_exact.py, C | Lemma 3, 40 groups with a normal subgroup | 0 violations |
| audit-c/lemma7_cases.py | (F1), (F2), (α), (β) and the three cases of Lemma 7 with the polynomials g and C written out: SL_2 and PGL_2 (p = 7, 11, 13), SL_2×SL_2 and SO_4 (p = 7), SL_3 (p = 5) | 1289 different subgroups (Case 1: 13, Case 2: 516, Case 3: 760), all assertions hold |
| audit-c/step2_counts.py | Step 2 for A = Z[√2,x,y]/(y²−x³−√2x−1): #Hom(A,F_p), (7.1), also with a redundant generating system (det M_a = 0 in 93 of 300 cases), (7.2), growth of heights | all hold; heights grow linearly in ℓ and stay far below the bounds |
| audit-c/product_theorem.py | **The repaired statement of Issue 1**: [BGGT], Theorem 8.1, for two isomorphic factors, G = PSL(2,5)². Part A: the two cases of its proof for 400 sets near graphs of automorphisms. Part B: the statement for 1393 further sets (balls, unions and double cosets of subgroups, random sets, A_1 × G_2, complements), all maximal subgroups | A: all assertions hold (37 graphs, 363 others). B: with K = \|A³\|/\|A\| the exponent C = 1 suffices for every set. The version with "A is small or large" instead of cosets needs exponents up to 2.2 for sets that generate G, in line with Issue 3 |
| audit-c/pullback.py | Issue 2, the pull-back to SL(2,5) × SL(2,5): identities, 3000 random subgroups | identities up to 2·10^{−18}, no violation |
| audit-c/several_factors.py | Lemma 8 and the gap for a dense group in SL_2 × SL_2: Γ = ⟨(u,u),(v_τ,v_{τ²})⟩, all τ → t ∈ F_p | p = 5, 7, 11: the image is proper exactly for t = 0 and t = 1 (t = 1 gives the diagonal). For all other t the norm on ℓ²_0 is at most 0.971, 0.928, 0.929 (medians 0.921, 0.922, 0.911), and never larger on the central product |

## 6. Literature check (only for the inputs of Theorem C)

- Search for errata to [SGV] and to Varjú's paper: none found (arXiv histories, web search). Found instead: the statement of Longo and Salehi Golsefidy in Issue 1.
- Avni-Gelander, arXiv:2510.03492v2 (preprint), Theorem 1.5(3), read in the downloaded text: it is as quoted in 8.3 and gives Proposition 10 for connected, simply connected closures. Their
  proof (Theorem 2.11, Remark 2.12, Lemma 2.8) uses [Br], Propositions 3.1 and 6.1 and Theorem 7.2, not [SGV]. So Issue 1 does not touch it. (For their hypothesis (ii) with several
  simple factors, [Br], Section 4.15, is the more precise reference.) I did not check their proof as a whole.
- Novelty: not my task.

## 7. What I did not check

1. The proofs inside the black boxes. Read, but not verified in detail: [SGV], Proposition 7; [BGGT], Proposition A.1. Not read: the product theorems of Breuillard-Green-Tao and Pyber-Szabó,
   the proofs of Nori's Theorems B and C, [CM], SGA3.
2. Whether Varjú's own correction works; it is not published as far as I know. R1 and R2 avoid it.
3. Journal versions. [SGV], [BGGT], [Br], [CM] and Longo-Salehi Golsefidy were read as arXiv versions. For Varjú's paper the published text was compared at Corollary 19.
4. Theorems A and B, priority, credit, Section 12, and the paper in papers/ (its Proposition 14 is stronger than Proposition 10).
5. Any numerical test of Proposition 10 for large p. The primes that can be reached are far too small.

## 8. Verdict

**VALID WITH MINOR FIXES.**

1. Sections 2.3 and 7: mention the error in the published proof of Varjú's Proposition 14 and its status; preferably replace Proposition 8 in Step 3 by R1 and Corollary 6 in Step 1 by R2.
2. Section 7, Step 3: one sentence on groups that are not simply connected (Issue 2). It is not needed if R1 is used.
3. Lines 820-821 (and line 713 of the paper): replace [BGGT], Proposition 3.1, by [Br], Proposition 3.1 and Section 4.15 (Issue 3).
4. Wherever the result is announced: the conjecture is proved, the route through p^n is not (Issue 4).

If the constructor adopts R1 and R2, they become part of the proof and should be written out in full and checked by someone other than me.
