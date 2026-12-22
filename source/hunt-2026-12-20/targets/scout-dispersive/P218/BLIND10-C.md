<!-- Blind reconstruction: P218, Theorem F (tori of full dimension for the cubic equation, all eigenmodes excited), third reconstruction; result: RECONSTRUCTED, with thin rings (ratio 1.01^(1/beta)) in place of a natural number A; the route is not the one of the hint.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-a3679af5-d8b3-57ce-9246-a4f911ad6895) that saw only the statement, and one sentence of hint (open the modes near the boundary of two rings together with the next ring, after a Birkhoff normal form of a fixed high order; the proof does not follow it), not our proof; last part sent 20:07 UTC, 22 December 2026;
5 part(s), joined here without changes by the coordinator. No human has checked this text. -->

THEOREM F, independent proof. FINAL TEXT, part 1 of 5 (20:07 UTC, 22 Dec 2026; this replaces the interim state). File: /tmp/blind/BLIND-F.md (copy BLIND-F_final.md).

VERDICTS: (i) RECONSTRUCTED. (ii)-(iv) RECONSTRUCTED. (v) RECONSTRUCTED (even pointwise in t). One change of scales, allowed by you: ratio of the radii (1.01)^{1/β} instead of a natural number A, law ρ_n^0=exp(-R_m^β) on these thin rings. With natural A: (i), (iii) literal after grouping rings, only the law varies inside a thick ring. The statement is not false. My route is NOT the one of the hint: all modes are opened from the start, normal form of order 4 only, one KAM step per ring, and V AND τ are used together as parameters (Fubini).
(Section 0 of the file = your statement word for word, start 18:45 UTC by my clock; not repeated here.)

## 1. Could it be false? What I prove. Scales

**Check for falsity.** The dangerous points are: (a) V is fixed, so k·E cannot be moved; (b) the twist matrix T_{nb} = (2-δ_{nb})Σ_xψ_n(x)²ψ_b(x)² of the averaged cubic term could be singular for special V, and resonant pairs of eigenfunctions have E_+-E_- stationary in V; (c) modes near the boundary of two rings; (d) number of small divisors. None of them kills the statement. For (a), (b): the claim is for almost every V and most τ, so by Fubini one may use V AND τ as parameters, and there is an exact algebraic dichotomy (Lemma 5.1): with v_i := Σ_nk_nψ_n(i)² = ∂(k·E)/∂V_i (up to exponentially small terms) one has Σ_nT_{bn}k_n = 2Σ_iψ_b(i)²v_i - (Σ_xψ_b(x)^4)k_b. So if no V_i moves k·E, then the action ρ_b moves k·ω. This holds for ALL k and ALL modes, resonant or not. For (c): all modes are opened from the beginning (maximal tori, no normal directions), so rings have no boundary problem except exponentially small linear couplings. Hence I prove the statement. My route differs from the hint.

**THEOREM F' (what is proved).** Theorem F holds with one change: the ratio A of the radii is (1+ς)^{1/β}, ς = 10^{-2}, instead of a natural number, i.e. R_m := (1+ς)^{m/β}L, m >= 1; ρ_n^0 = exp(-R_m^β) for n∈S^(m), ℓ_m = R_m^{(1+β)/2} as in the statement. All of (i)-(v) hold literally with this R_m, and with better constants: (ii) measure >= 1-1/L; (iii) |ω_n-E_n| <= exp(-0.9R_{m-1}^β); (v) even pointwise, |⟨ψ_n,u(t)⟩-ρ_n^{1/2}e^{-i(θ_n+ω_nt)}| <= ρ_n^{1/2}/1000 for all t∈R, n∈S, and the same with 1/500 for φ_n.
**Remark (natural A).** Let A∈N with A^β >= 3, j_0 := ⌈β log A/log(1.01)⌉, 1+ς := A^{β/j_0}; then ς∈[0.0098,0.01] and everything below works for such ς. Since R_{j_0m} = A^mL, the unions S^(j_0(m-1)+1)∪...∪S^(j_0m) satisfy (i), (iii) literally with the radii A^mL; only the law differs: ρ_n^0 = exp(-R_j^β) for n in the thin ring j, which lies between exp(-(A^mL)^β) and exp(-(A^{m-1}L)^β). For β <= log(1.01)/log 2 = 0.01435... even the literal statement holds with A = 2: take ς := 2^β-1 <= 0.01, and if ς < 0.0098 replace ϑ, ϑ_1 below by ς/10, ς/10^4 (the margins which are then small are all proportional to ς and positive; measure exponents 0.9ςa_{l-1} and 0.2ςa_l).

**Notation.** |x| := |x|_∞, B(r) := {|x|<=r}; |x-y|_1 >= ||x|-|y||. ⟨f,g⟩ = Σf_xg_x is bilinear, ^T is the transpose, ||·|| the l²- or operator norm. C: constants depending on d,D_0,V_*,ε,β,λ only; "L large": L >= L_0(d,D_0,V_*,ε,β,λ), never depending on m,l,τ,V (V enters only through "almost every V, L>=L_0(V)" in Borel-Cantelli and in (P2)-(P4)). From BLIND.md I quote: Lemma 2.4 (𝔼Q_Ω(x,y) <= C_2b^{|x-y|_1} for every finite Ω, Q_Ω(x,y)=Σ_a|φ_a(x)φ_a(y)|, b = C|ε|^{1/2} <= (1000d)^{-1}e^{-2} <= e^{-8.9}), Lemma 3.1 (counting; reproved below), and the bracket conventions of Section 4. ε_0 is the minimum of the ε_0 of BLIND.md and of (P2)-(P4).

**Scales.** ς∈[0.0098,0.01], ϑ := 10^{-3}, ϑ_1 := 10^{-6}. a_m := R_m^β = (1+ς)^mL^β for m >= -2; so a_{m+1} = (1+ς)a_m. w_m := ⌈ℓ_m⌉, r_m := ⌊R_m⌋-2w_m (m>=1). As β<1: ℓ_m/a_m -> ∞ uniformly in m>=0 as L->∞, and w_m/(R_m-R_{m-1}) -> 0. All volumes |B(R_{m+2})| are <= e^{ϑ_1a_m/100} for L large.
 Linear small quantities: σ_m := e^{-ϑ_1a_m}, M_m := e^{ϑ_1a_m}, δ'_m := e^{-20ϑ_1a_m}.
 KAM quantities: ι_l := e^{-1.2a_l} (size of I), γ_l := e^{-2.3a_l} (size of the perturbation), κ_l := e^{-(1+2ϑ)a_l} (small divisors), δ_l := e^{-(1+3ϑ)a_l} (radius of the parameter polydiscs, l>=0), ϱ_n := e^{-0.48a_m} (size of |q_n|, n∈S^(m)), strips s_n := 10^{-2}a_m, n∈S^(m).
All inequalities between exponents used below were checked in exact arithmetic (exponentsF.py, for both end points of ς); factors e^{Cϑ_1a} and polynomials in R_l are absorbed by the margins.

## 2. The basis (ψ_n). Proof of (i)

**The event (L_m), m>=1.** Ann_m := {r_m-2w_m < |x| <= r_m+2w_m}.
 (L1) for the cube B(R_m): |Σ_{i<=j}c_iE_i| >= σ_m for all j<=4, all c∈Z^j∖0 with |c|_1<=4 and all different eigenvalues E_1,...,E_j of H_{B(R_m)};
 (L2) the eigenvalues of H_{Ann_m} have mutual distances >= σ_m, and Q_{Ann_m}(x,y) <= M_mb^{|x-y|_1}.
By (P5) (M=4; M=2) and BLIND Lemma 2.4 with Chebyshev, P((L_m) fails) <= C R_m^Cσ_m^s+C_2|Ann_m|²/M_m <= e^{-s_1ϑ_1a_m}, s_1>0. The sum over m>=1 is <= e^{-s_1ϑ_1L^β/2}, summable over L=2^i. So for a.e. V and all large L: V∈𝔏 := 𝔏_L := {V: (L_m) holds for all m>=1}.

**2.1 The boundary spaces W_m.** Take the grid of mesh h'_m := largest power of 2 <= e^{-20ϑ_1a_m}/100 for the variables V|_{Ann_m}. In every cell which contains a point with (L2) fix one such point V^c. Let φ_a, e_a be the eigenpairs of H_{Ann_m}(V^c) and I_m := {a: Σ_{|x|<=r_m}φ_a(x)² >= 1/2} ("inner" eigenvectors). For complex V, |V-V^c|_∞ < e^{-10ϑ_1a_m}, let 𝔓_a(V) = (2πi)^{-1}∮_{|z-e_a|=σ_m/2}(z-H_{Ann_m}(V))^{-1}dz. On these circles |(z-H_{Ann_m}(V^c))^{-1}(x,y)| <= (2M_m/σ_m)b^{|x-y|_1}, and the Neumann series with Σ_yb^{|x-y|_1}b^{|y-y'|_1} <= |Ann_m|b^{|x-y'|_1} gives
 (2.1) |𝔓_a(V)(x,y)-φ_a(x)φ_a(y)| <= e^{-6ϑ_1a_m}b^{|x-y|_1}, Σ_a|𝔓_a(V)(x,y)| <= 2M_mb^{|x-y|_1}.
𝔓_a(V) = χ_aχ_a^T, ⟨χ_a,χ_a⟩=1, ||χ_a-φ_a|| <= e^{-5ϑ_1a_m} (as in BLIND 2.6), Σ_a𝔓_a(V)=1. If a∈I_m then Σ_{|z|<=r_m}|χ_a(z)|² >= 0.49, so |χ_a(x)χ_a(y)| <= 2.1Σ_{|z|<=r_m}|χ_a(x)χ_a(z)|; for a∉I_m the same with |z|>r_m. Hence Q'_m(V) := Σ_{a∈I_m}𝔓_a(V) satisfies
 (2.2) |Q'_m(x,y)| <= 5M_m|Ann_m|b^{|x|-r_m} if |x|>r_m; |(1-Q'_m)(x,y)| <= 5M_m|Ann_m|b^{r_m-|x|} if |x|<=r_m (and the same with |y|).
Let ann_m := {r_m-w_m<|x|<=r_m+w_m}, C_m := 1_{ann_m}Q'_m1_{ann_m}, η := e^{-8ℓ_m}. By (2.2) and b^{w_m} <= e^{-8.9ℓ_m}: 1_{ann_m}Q'_m1_{|x|<=r_m-w_m} = -1_{ann_m}(1-Q'_m)1_{|x|<=r_m-w_m} and Q'_m1_{|x|>r_m+w_m} have norm <= η; as Q'_m²=Q'_m, ||C_m²-C_m|| <= 3η. From (z-C)(C+z-1) = z²-z-(C²-C) the resolvent of C_m is bounded by 10 on |z-1|=1/2, so P_{W_m}(V) := (2πi)^{-1}∮_{|z-1|=1/2}(z-C_m)^{-1}dz is an analytic symmetric idempotent on l²(ann_m) with ||P_{W_m}-C_m|| <= 50η. Put
 Y_m := l²(B(r_m-w_m))⊕W_m, P_{Y_m} := 1_{B(r_m-w_m)}+P_{W_m}, Y_0 := {0}. For real V these are orthogonal projections. ||P_{Y_m}|| <= 1.1.
 (2.3) ||[H_V,P_{Y_m}(V)]|| <= e^{-7ℓ_m}.
Proof. Let Q̂ := 1_{B(r_m-2w_m)}+Q'_m. By (2.2) ||P_{Y_m}-Q̂|| <= 60η (on {r_m-2w_m<|x|<=r_m-w_m} Q'_m is 1 up to η, beyond r_m+w_m it is 0 up to η). Q'_m commutes with H_{Ann_m}(V). The hopping across |x|=r_m-2w_m sees Q̂=1 up to O(η), the hopping across |x|=r_m+2w_m sees Q̂=0 up to O(η). So ||[H,Q̂]|| <= Cη, and ||[H,P_{Y_m}]|| <= Cη. ∎

(continued in part 2 of 5)

THEOREM F, independent proof. FINAL TEXT, part 2 of 5

**2.2 The ring spaces.** For L large Y_{m-1} ⊂ l²(B(r_{m-1}+w_{m-1})) ⊂ l²(B(r_m-w_m)) ⊂ Y_m. X_m := Y_m⊖Y_{m-1}, P_{X_m} := P_{Y_m}-P_{Y_{m-1}}. So X_m ⊂ l²(𝔸_m), 𝔸_m := {r_{m-1}-w_{m-1} < |x| <= r_m+w_m} (𝔸_1 := B(r_1+w_1)), and P_{X_m} depends on V|_{Ann_{m-1}∪Ann_m} only. For real V: ⊕_mX_m = l²(Z^d) because ∪_mY_m ⊃ ∪_ml²(B(r_m-w_m)).
Let V^0∈𝔏 be real, N_m := dim X_m <= |𝔸_m|, S^(m) := {(m,j): 1<=j<=N_m}, S := ∪_{m>=1}S^(m), S_l := ∪_{m<=l}S^(m), m(n) := m for n∈S^(m). (ψ_n,E_n), n=(m,j)∈S^(m): orthonormal real eigenvectors and eigenvalues (increasing in j) of P_{X_m}HP_{X_m} on X_m. **(ψ_n)_{n∈S} is an orthonormal basis of l²(Z^d).** By (2.3)
 (2.4) ||(H-E_n)ψ_n|| = ||(1-P_{X_m})HP_{X_m}ψ_n|| <= e^{-6ℓ_{m-1}} for n∈S^(m) (m>=1; for m=1 even e^{-7ℓ_1});
 (2.5) B_{nn'} := ⟨ψ_n,Hψ_{n'}⟩ is 0 if n≠n' are in the same ring or if |m(n)-m(n')|>=2 (supports not adjacent), and |B_{nn'}| <= ||[H,P_{Y_m}]|| <= e^{-6ℓ_m} if m(n)=m, m(n')=m+1.
*Comparison with the cube.* For n∈S^(m-1)∪S^(m): suppψ_n ⊂ B(r_m+w_m), so H_{B(R_m)}ψ_n=Hψ_n and ||(H_{B(R_m)}-E_n)ψ_n|| <= e^{-6ℓ_{m-2}} (ℓ_0 := R_0^{(1+β)/2}, ℓ_{-1} analogously; if m<=2 use ℓ_1). As the eigenvalues of H_{B(R_m)} have distances >= σ_m (L1), exactly one of them, e(n), is within σ_m/2 of E_n, |e(n)-E_n| <= e^{-6ℓ_{m-2}}, and its eigenvector has overlap² >= 1-e^{-11ℓ_{m-2}} with ψ_n; by Bessel n -> e(n) is injective on S^(m-1)∪S^(m). So (L1) gives
 (2.6) |E_n-E_{n'}| >= σ_m/2 (n≠n'), |E_{n_1}+E_{n_2}-E_{n_3}-E_{n_4}| >= σ_m/2 if {n_1,n_2}≠{n_3,n_4}, for all indices in S^(m-1)∪S^(m).

**2.3 Analytic dependence on V.** Let V^0∈𝔏. For complex V, |V-V^0|_∞<δ'_m, the matrix h_m(V) := P_{X_m}H_VP_{X_m}+10(V_*+1)(1_{𝔸_m}-P_{X_m}) on l²(𝔸_m) is analytic, and since P_{Y_m},P_{Y_{m-1}} are analytic and bounded on a polydisc of radius >= e^{-11ϑ_1a_m}, ||h_m(V)-h_m(V^0)|| <= e^{-8ϑ_1a_m} << σ_m. The E_n are eigenvalues of h_m(V^0) with distances >= σ_m/2 (and far from 10(V_*+1)). So the Riesz projections on |z-E_n|=σ_m/4 are analytic, of rank one, symmetric, = ψ_n(V)ψ_n(V)^T with ψ_n(V)∈X_m(V), normalized by ⟨ψ_n(V),ψ_n(V)⟩=1 and continuity from V^0. We get functions E_n(V),ψ_n(V), analytic on |V-V^0|_∞<δ'_m, real for real V, depending only on V_x with r_{m-1}-2w_{m-1}<|x|<=r_m+2w_m, with ⟨ψ_n,ψ_{n'}⟩=δ_{nn'}, ||ψ_n||<=1.1, and (2.4), (2.5) for complex V too (same proof). Along a segment dE_n = ⟨ψ_n,dVψ_n⟩+2⟨dψ_n,(H-E_n)ψ_n⟩ (as ⟨dψ_n,ψ_n⟩=0); with Cauchy for dψ_n and (2.4):
 (2.7) |E_n(V)-E_n(V^0)| <= 2|V-V^0|_∞; for real V: |∂_{V_i}E_n-ψ_n(i)²| <= e^{-5ℓ_{m-1}} for all i.
S_l and these functions do not change (up to signs of ψ_n, which play no role) if V^0 is replaced by another point of 𝔏 in the same cells of the grids of mesh h'_1,...,h'_l.

**2.4 All eigenfunctions of H are reached.** Let V∈𝔏 satisfy (P2)-(P4), L>=L_0(V). Let n∈S^(m), ψ_n=Σ_jc_jφ_j, c_j=⟨φ_j,ψ_n⟩; Σ_j|c_j|²(e_j-E_n)² <= e^{-12ℓ_{m-1}}. If |x_j|>2R_m then |c_j| <= ||φ_j1_{B(R_m)}|| <= C_V(1+|x_j|)^Ce^{-μ|x_j|/2}, and with the counting bound the total mass of these j is <= e^{-μR_m/2} <= e^{-10ℓ_{m-1}}. The j with |x_j|<=2R_m and |e_j-E_n|>=e^{-3ℓ_{m-1}} have total mass <= e^{-6ℓ_{m-1}}. Two different j with |x_j|<=2R_m and |e_j-E_n|<e^{-3ℓ_{m-1}} would contradict |e_i-e_j|>=γ_V(1+2R_m)^{-τ}. So there is exactly one such j=:j(n), |c_{j(n)}|² >= 1-2e^{-6ℓ_{m-1}}, and with the right sign of φ_n:=±φ_{j(n)}: ||ψ_n-φ_n|| <= 2e^{-3ℓ_{m-1}} <= exp(-ℓ_{m-1}/3).
*Injective:* j(n)=j(n')=j for n≠n' contradicts Σ_n|⟨φ_j,ψ_n⟩|²<=1. *Surjective:* if j≠j(n) for all n, then |⟨φ_j,ψ_n⟩|² <= 1-|c_{j(n)}|² <= 2e^{-6ℓ_{m(n)-1}} for every n, and by Parseval in the COMPLETE basis (ψ_n): 1=Σ_n|⟨φ_j,ψ_n⟩|² <= Σ_mN_m2e^{-6ℓ_{m-1}} < 1 for L large, a contradiction. So n -> φ_n is a bijection onto all eigenfunctions. With 2.2, (2.4) and 𝔸_m ⊂ {R_{m-2}<|x|<=R_m} (L large): **(i) is proved.** ∎

## 3. Galerkin systems, Birkhoff normal form of order 4, action-angle variables

**3.1 Galerkin truncation.** Let V^0∈𝔏 and l>=1. For q,q̂∈C^{S_l} put u=Σ_{n∈S_l}q_nψ_n, û=Σ_{n∈S_l}q̂_nψ_n and
 ℍ^{<=l}(q,q̂) := ⟨û,Hu⟩+(λ/2)Σ_x(u_xû_x)² = H_2+H_B+H_4, H_2=Σ_nE_nq_nq̂_n, H_B=Σ_{n≠n'}B_{nn'}q̂_nq_{n'}, H_4=(λ/2)ΣC_{n_1n_2n_3n_4}q_{n_1}q_{n_2}q̂_{n_3}q̂_{n_4} (ordered quadruples), C_{n_1n_2n_3n_4}=Σ_xψ_{n_1}ψ_{n_2}ψ_{n_3}ψ_{n_4}(x).
Bracket {F,G} = -iΣ_n(∂_{q_n}F∂_{q̂_n}G-∂_{q̂_n}F∂_{q_n}G), X_G: q'_n=-i∂_{q̂_n}G, q̂'_n=i∂_{q_n}G, dF/dt={F,G} along X_G. For real V and q̂=q̄ the flow of ℍ^{<=l} is the Galerkin system iu' = P_{Y_l}(Hu+λ|u|²u) on Y_l=span{ψ_n: n∈S_l}.
|C|<=1.5, and C=0 unless the rings of the four indices differ pairwise by <=1. The part {n_1,n_2}={n_3,n_4} of H_4 is
 H_4^{int} = (λ/2)Σ_{n,b}T_{nb}q_nq̂_nq_bq̂_b, **T_{nb} := (2-δ_{nb})Σ_xψ_n(x)²ψ_b(x)²**; H_4^{nr} := H_4-H_4^{int}.
T is symmetric, |T_{nb}|<=3, T_{nb}=0 if |m(n)-m(b)|>=2.
𝒟 := {|q_n|<ϱ_n, |q̂_n|<ϱ_n}. For a polynomial G=Σg_{αα'}q^αq̂^{α'} let ‖G‖ := Σ|g_{αα'}|ϱ^{α+α'} (>= sup_𝒟|G|). The index [μ] denotes the part of H_B, H_4, H_4^{nr}, F consisting of the monomials whose outermost ring is exactly μ; their modes lie in the rings μ-1, μ.
 F := Σ_{ {n_1,n_2}≠{n_3,n_4} }(iλC/(2Δ))q_{n_1}q_{n_2}q̂_{n_3}q̂_{n_4}, Δ=E_{n_1}+E_{n_2}-E_{n_3}-E_{n_4}; so {H_2,F}=-H_4^{nr}.
By (2.6), (2.7) |Δ|>=σ_μ/4 for the monomials of F^{[μ]}, for all complex V with |V-V^0|_∞<δ'_μ. F^{<=l} := Σ_{μ<=l}F^{[μ]}, Φ_4^{<=l} := time-1 map of X_{F^{<=l}}.

**Lemma 3.1.** (L large.) On 𝒟/2: ℍ^{<=l}∘Φ_4^{<=l} = H_2+H_4^{int}+R^{<=l}, R^{<=l}=Σ_{m=1}^lR^{[m]}, where R^{[m]} does not depend on l, depends only on q_n,q̂_n (n∈S_m) and on V|_{B(R_m)}, is analytic for |V-V^0|_∞<δ'_m, and |R^{[m]}| <= e^{-2.75a_m}. Moreover for n∈S^(m), m<=l:
 (3.1) |q_n∘Φ_4^{<=l}-q_n| <= ϱ_ne^{-0.93a_m}; |q_n∘Φ_4^{<=l+1}(q,q̂)-q_n∘Φ_4^{<=l}((q,q̂)|_{S_l})| <= 2ϱ_ne^{-0.95a_l}; Φ_4^{<=l} is 2-Lipschitz for the norm sup_n max(|q_n|,|q̂_n|)/ϱ_n; the same for q̂_n.
Proof. *Size of F.* Let X_μ := max over n∈S^(μ-1)∪S^(μ) of ϱ_n^{-1}max(‖∂_{q_n}F^{[μ]}‖,‖∂_{q̂_n}F^{[μ]}‖). There are <=CN³ monomials containing n, so X_μ <= C|λ|N³σ_μ^{-1}e^{-0.48(3a_{μ-1}-a_μ)} <= e^{-0.95a_{μ-1}}, and Σ_μX_μ <= X_* := e^{-0.94a_0}. The vector field of F^{<=l} at n∈S^(m) is <= ϱ_n(X_m+X_{m+1}) <= ϱ_ne^{-0.93a_m}. So the flow starting in 𝒟/2 exists and stays in (3/4)𝒟 for complex |t|<=e^{0.9a_0}; (3.1), first part. By Cauchy the field is 1/10-Lipschitz in the weighted sup norm: last part. The fields of F^{<=l+1} and F^{<=l} differ on the modes of S_l only by F^{[l+1]}, i.e. by <=ϱ_nX_{l+1}: Gronwall gives the second part.

(continued in part 3 of 5)

THEOREM F, independent proof. FINAL TEXT, part 3 of 5 (rest of the proof of Lemma 3.1, Sections 3.2 and 4)

*Lie series.* G∘Φ_4^{<=l} = Σ_j ad^jG/j!, ad G:={G,F^{<=l}} (Taylor series in t, radius >1). With ad H_2=-H_4^{nr}:
 R^{<=l} = H_B+Σ_{j>=1}[ad^j(H_B+H_4)/j!-ad^jH_4^{nr}/(j+1)!].
Expand every factor into its parts [μ]: sums over sequences (m_0;m_1,...,m_j) of {..{G^{[m_0]},F^{[m_1]}}..,F^{[m_j]}}, m_i<=l. R^{[m]} := the sum over the sequences with max m_i=m. This is independent of l and depends on modes and on V only up to ring m.
*Estimate.* For a polynomial G' of degree <=D: ‖{G',F^{[μ]}}‖ <= DX_μ‖G'‖, and the bracket vanishes unless G' contains a mode of ring μ-1 or μ. Let A_j(m) be the sum of the norms over sequences with max=m after j brackets, G one of H_B,H_4,H_4^{nr}. If the maximum m occurs for the first time at the last place m_j, the contracted mode is in ring m-1, so the sequence before has max exactly m-1. Therefore
 A_j(m) <= (2j+2)[X_*A_{j-1}(m)+X_mA_{j-1}(m-1)], A(0):=0.
For G=H_4,H_4^{nr}, j=1: the two factors share a mode, so |m_0-m_1|<=1 and the 6 remaining modes lie in rings >=m-2: A_1(m) <= CN^7σ_m^{-1}e^{-0.48·6a_{m-2}} <= e^{-2.8a_m}. For G=H_B: A_0(m) <= N²e^{-6ℓ_{m-1}} <= e^{-2.9a_m} and hence A_1(m)<=e^{-2.8a_m}. Since X_me^{-2.8a_{m-1}} <= e^{-0.9a_0}e^{-2.8a_m}, induction gives A_j(m) <= Π_{i=2}^j(2i+2)·(2e^{-0.9a_0})^{j-1}e^{-2.8a_m}. The sum over j with the factors 1/j! is <= 2e^{-2.8a_m}. ∎

**3.2 Action-angle variables.** ρ_n^0=e^{-a_m} for n∈S^(m), ρ*_n := τ_nρ_n^0, τ_n∈[1,2]. For complex ρ with |ρ_n-ρ*_n|<ρ_n^0/4 let Θ: q_n=(ρ_n+I_n)^{1/2}e^{-iθ_n}, q̂_n=(ρ_n+I_n)^{1/2}e^{iθ_n}. If |I_n|<ρ_n^0/8 and |Im θ_n|<s_n=10^{-2}a_m, then |q_n|,|q̂_n| <= 1.6e^{-a_m/2+s_n} <= ϱ_n/2. Θ is symplectic for {F,G}=Σ(∂_{θ_n}F∂_{I_n}G-∂_{I_n}F∂_{θ_n}G) (BLIND, Section 4). Define for ALL n∈S
 (3.2) Ω_n := E_n+λΣ_{b∈S}T_{nb}ρ_b (only rings m(n)-1, m(n), m(n)+1 contribute),
 𝔥_l(θ,I) := Σ_{n∈S_l}Ω_nI_n+(λ/2)Σ_{n,b∈S_l}T_{nb}I_nI_b+R^{<=l}∘Θ on (θ,I)∈(C/2πZ×C)^{S_l}. Then
 (3.3) ℍ^{<=l}∘Φ_4^{<=l}∘Θ = const+𝔥_l-Σ_{n∈S^(l)}ϖ_nI_n, ϖ_n:=λΣ_{b∈S^(l+1)}T_{nb}ρ_b, |ϖ_n|<=e^{-a_l};
 (3.4) 𝔥_{l+1} = 𝔥_l+Σ_{n∈S^(l+1)}Ω_nI_n+λΣ_{n∈S^(l),b∈S^(l+1)}T_{nb}I_nI_b+(λ/2)Σ_{n,b∈S^(l+1)}T_{nb}I_nI_b+R^{[l+1]}∘Θ.
(The mean field of ring l+1 on ring l is put into Ω from the start; so no term I_{old}ρ_{new} will appear later. This is important: such a term would be too large.)

## 4. The KAM iteration (finite dimensional, one step per ring)

Parameters p=(V,ρ); base point p^0=(V^0,ρ*), V^0∈𝔏. 𝔻_l := {p: |V_x-V^0_x|<δ_l for all x, |ρ_n-ρ*_n|<min(δ_l,ρ_n^0/4) for all n}, l>=0. As δ_{l-1}<<δ'_{l+1}, all linear objects of the rings <=l+1 are analytic on 𝔻_{l-1}.
t_l := 1/(8l²), ν_l := 1-Σ_{1<=j<l}t_j∈(3/4,1]. D_l^{(c)} := {(θ,I): |Im θ_n|<(ν_l-ct_l/4)s_n, |I_n|<(1-c/8)ι_l, n∈S_l}, c=0,1,2,3, D_l:=D_l^{(0)}. ι_l<=ρ_n^0/16 for n∈S_l.
|k|_s := Σs_n|k_n|, K_l := 160a_l/t_l, 𝒦_l := {k∈Z^{S_l}: |k|_s<=K_l}.

**Lemma 4.1.** Σ_ke^{-(t_l/8)|k|_s} <= e^{ϑ_1a_l/10} (all finitely supported k), #𝒦_l <= e^{ϑ_1a_l}, |k|_1 <= e^{ϑ_1a_l/10} on 𝒦_l.
Proof. For t=c/l²: Σ_ke^{-t|k|_s}=Π_ncoth(ts_n/2). At most Cl^{2d/β} modes have ts_n<=1 (ring m has <=|B(R_m)| modes, a_m=R_m^β); each contributes <=C log(l+1) to the logarithm; the others contribute Σ4e^{-ts_n}<=Cl^{2d/β}. Cl^{2d/β+1}<=ϑ_1(1+ς)^lL^β/20 for all l>=1, L large. For #𝒦_l use t=ϑ_1/(2560l²), tK_l=ϑ_1a_l/2. Last claim: |k|_1<=|k|_s. ∎

**(SD_l)** at p^0: |k·ω^{(l)}(p^0)| >= κ_l for all k∈𝒦_l∖0. (No other small divisor occurs from here on.)
**Induction hypothesis (IH_l)** (p^0 with V^0∈𝔏 and (SD_1),...,(SD_{l-1})): there are symplectic maps Φ_j: D_j^{(3)}->D_j^{(2)}, 1<=j<l, analytic in p∈𝔻_j, such that with Φ^{(l)} := Φ_1∘...∘Φ_{l-1} (Φ_j acts on the variables of S_j, identity on the others), for p∈𝔻_{l-1} on D_l
 (4.1) 𝔥_l∘Φ^{(l)} = e_l+⟨ω^{(l)},I⟩+P_l, |P_l|<=γ_l, ω_n^{(l)}=Ω_n+Σ_{m(n)<=j<l}ω_n^{[j]}, Σ_{n∈S_j}|ω_n^{[j]}|<=e^{-1.1a_j} on 𝔻_{j-1}.
P_l is analytic on 𝔻_{l-1}×D_l; P_l,ω^{(l)} depend only on V|_{B(R_{l+1})} and ρ_n, n∈S_{l+1}; everything is real for real arguments.
*Start l=1:* Φ^{(1)}=id, P_1=(λ/2)Σ_{S_1}T_{nb}I_nI_b+R^{[1]}∘Θ, |P_1|<=2|λ|N_1²ι_1²+e^{-2.75a_1}<=γ_1.

**The step.** Assume (IH_l), (SD_l) at p^0. Let p∈𝔻_l.
(a) *Divisors on 𝔻_l.* By (2.7) |E_n(V)-E_n(V^0)|<=2δ_l; λΣT_{nb}ρ_b changes by <=CNδ_l; ω^{[j]} is analytic on 𝔻_{j-1}, whose radii in the variables on which it depends are >=min(δ_{j-1},ρ_b^0/4)>=e^{-(1+ς)a_j}/4, so by the Schwarz lemma it changes by <=8e^{-1.1a_j}e^{(1+ς)a_j}δ_l<=e^{-0.08a_j}δ_l. With |k|_1<=e^{ϑ_1a_l/10}: |k·ω^{(l)}(p)-k·ω^{(l)}(p^0)|<=e^{ϑ_1a_l}δ_l<=κ_l/2, so |k·ω^{(l)}(p)|>=κ_l/2 on 𝔻_l, k∈𝒦_l∖0.
(b) *Generator.* P_l=P^{low}+P^{high}, P^{low}=P^0(θ)+⟨P^I(θ),I⟩ the Taylor polynomial of degree 1 in I. |P^{low}|<=2γ_l, |P^{high}|<=3γ_l on D_l, and by the Schwarz lemma
 (4.2) |P^{high}(θ,I)|<=3γ_lr² if |I_n|<=rι_l.
|P^0_k|<=γ_le^{-ν_l|k|_s}, Σ_n|P^I_{k,n}|<=(γ_l/ι_l)e^{-ν_l|k|_s}. F_l := Σ_{k∈𝒦_l∖0}(ik·ω^{(l)})^{-1}(P^0_k+⟨P^I_k,I⟩)e^{ik·θ}. As #𝒦_l<=e^{ϑ_1a_l}: |F_l|<=φ_l:=e^{-1.297a_l} on D_l, and with N_l:=e_l+⟨ω^{(l)},I⟩, {N_l,F_l}=-ω^{(l)}·∂_θF_l:
 (4.3) {N_l,F_l}+P^{low} = P^0_0+⟨ω^{[l]},I⟩+𝓔_l, ω^{[l]}:=P^I_0, |𝓔_l|<=2γ_le^{-t_lK_l/8}Σ_ke^{-t_l|k|_s/8}<=e^{-10a_l} on D_l^{(1)}.
So Σ_n|ω_n^{[l]}|<=γ_l/ι_l=e^{-1.1a_l} on 𝔻_{l-1}.
(c) *Flow.* On D_l: |∂_{θ_n}F_l|<=e^{ϑ_1a_l}φ_l<=e^{-1.296a_l}<ι_l/8, |∂_{I_n}F_l|<=φ_l/ι_l=e^{-0.097a_l}<t_ls_n/4. So Φ_l^t (|t|<=1) maps D_l^{(3)} into D_l^{(2)}, and Φ_l:=Φ_l^1 moves every θ_n by <=e^{-0.097a_l} and every I_n by <=e^{-1.296a_l}. If |G|<=g on D_l^{(1)}, then on D_l^{(2)}
 |{G,F_l}|<=|S_l|(4g(t_ls_n)^{-1}e^{-0.097a_l}+8gι_l^{-1}e^{-1.296a_l})<=ge^{-0.095a_l}.
(d) *New Hamiltonian.* On D_l^{(3)}: (N_l+P_l)∘Φ_l = N_l+P^0_0+⟨ω^{[l]},I⟩+P_l^+, P_l^+=P^{high}+𝓔_l+Q_l, Q_l=∫_0^1{(1-t){N_l,F_l}+P_l,F_l}∘Φ_l^tdt, |Q_l|<=8γ_le^{-0.095a_l}.
(e) *Adding ring l+1.* D_{l+1}⊂D_l^{(3)} in the old variables. Φ^{(l+1)} maps D_{l+1} into {|Im θ_n|<s_n,|I_n|<ρ_n^0/8}, does not move the variables of ring l+1, and moves those of ring l only by Φ_l. By (3.4)
 𝔥_{l+1}∘Φ^{(l+1)} = e_{l+1}+⟨ω^{(l+1)},I⟩+P_{l+1}, P_{l+1}=P_l^++[λΣ_{n∈S^(l),b∈S^(l+1)}T_{nb}I_nI_b+(λ/2)Σ_{n,b∈S^(l+1)}T_{nb}I_nI_b+R^{[l+1]}∘Θ]∘Φ^{(l+1)},
with ω_n^{(l+1)}=ω_n^{(l)}+ω_n^{[l]} (n∈S_l), =Ω_n (n∈S^(l+1)). On 𝔻_l×D_{l+1}, by (4.2) with r=ι_{l+1}/ι_l=e^{-1.2ςa_l}:
 |P_{l+1}| <= 3e^{-(2.3+2.4ς)a_l}+e^{-10a_l}+8e^{-2.395a_l}+C|λ|N²ι_lι_{l+1}+e^{-2.75a_{l+1}} <= e^{-2.3(1+ς)a_l} = γ_{l+1}
(the term C|λ|N²ι_lι_{l+1} bounds both quadratic terms, |I_n∘Φ_l|<=ι_l for n∈S^(l); ι_lι_{l+1}<=e^{-2.411a_l}; 2.3(1+ς)<=2.323; the critical margin is 0.1ςa_l in the first term). (IH_{l+1}) holds. ∎

(continued in part 4 of 5)

THEOREM F, independent proof. FINAL TEXT, part 4 of 5 (Sections 5 and 6.1)

## 5. The small divisor conditions: measure in (V,τ) jointly

**Lemma 5.1 (dichotomy, no hypothesis on V).** Let V be real, k∈Z^{S_l}∖0, b the first index with |k_b|=|k|_∞, v_i:=Σ_{n∈S_l}k_nψ_n(i)², β_b:=Σ_xψ_b(x)^4 >= 1/|suppψ_b| >= 1/|𝔸_{m(b)}|. Then
 (5.1) (Tk)_b := Σ_{n∈S_l}T_{bn}k_n = 2Σ_iψ_b(i)²v_i-β_bk_b.
So (A) |v_i|>=β_b|k|_∞/4 for some i∈suppψ_b, or (B) |(Tk)_b|>=β_b|k|_∞/2.
Proof. (5.1) is the definition of T. If (A) fails, |2Σψ_b(i)²v_i|<β_b|k|_∞/2. The bound for β_b is Cauchy-Schwarz: 1=(Σψ_b²)²<=|suppψ_b|Σψ_b^4. ∎

**Lemma 5.2.** Let p^1 be a base point as in (IH_l) and f_k:=k·ω^{(l)} on 𝔻_{l-1}(p^1). For real p in the polydisc with half the radii and m':=m(b): |∂_{V_i}f_k-v_i|<=|k|_∞e^{-0.09a_{m'-2}} for i∈suppψ_b, and |∂_{ρ_b}f_k-λ(Tk)_b|<=|k|_∞e^{-0.08a_{m'-1}}. For L>=L_0(λ,...): (A) implies |∂_{V_i}f_k|>=β_b|k|_∞/8, (B) implies |∂_{ρ_b}f_k|>=|λ|β_b|k|_∞/4.
Proof. V_i with i∈𝔸_{m'} enters E_n, ψ_n only for m(n)∈{m'-1,m',m'+1}. By (2.7) Σk_n∂_{V_i}E_n=v_i+O(|k|_∞N e^{-5ℓ_{m'-2}}). In λΣk_nT_{nb'}ρ_{b'} only rings between m'-2 and m'+2 depend on V_i, |∂_{V_i}T|<=C/δ'_{m'+2}, ρ_{b'}<=2e^{-a_{m'-2}}: O(|k|_∞e^{-0.9a_{m'-2}}). ω^{[j]} depends on V|_{B(R_{j+1})}; |i|>R_{m'-2}, so only j>=max(1,m'-2) count; Cauchy with radius δ_{j-1}/2: |∂_{V_i}Σ_nk_nω_n^{[j]}|<=2|k|_∞e^{-1.1a_j}e^{(1+3ϑ)a_{j-1}}<=2|k|_∞e^{-0.097a_j}; sum over j. - ρ_b enters Ω_n linearly with coefficient λT_{nb}; ω^{[j]} depends on ρ_b only if j>=max(1,m'-1), and its radius in ρ_b is >=min(δ_{j-1},ρ_b^0/4)/2>=e^{-(1+ς)a_j}/8, so |∂_{ρ_b}Σ_nk_nω_n^{[j]}|<=8|k|_∞e^{-0.09a_j}. As β_b>=cR_{m'}^{-d}, all errors are <=min(1,|λ|)β_b|k|_∞/100 for L large depending on λ (this is the only use of λ≠0). ∎

**Cells.** Take τ∈[1,2]^{N×N} independent of V with Lebesgue measure; ρ_n=τ_nρ_n^0 for n∈S⊂N×N. 𝒢_l: dyadic cells in the variables V_x, |x|<=R_{l+1}, of mesh in [δ_{l-1}/64,δ_{l-1}/16] (this refines all grids of 2.1 for the rings <=l+1), and, on V-cells containing a point of 𝔏 (there S_{l+1} is constant), in τ_n, n∈S_{l+1}, such that ρ_n has mesh in [μ_n/64,μ_n/16], μ_n:=min(δ_{l-1},ρ_n^0/4). 𝒢_{l+1} refines 𝒢_l. A cell is *admissible* if it contains a point p^1 with V^1∈𝔏 and (SD_1),...,(SD_{l-1}); it lies in 𝔻_{l-1}(p^1) with radii/16.
**One function per cell.** On an admissible cell the functions E_n,ψ_n,T,ω^{(l)} do not depend on the choice of p^1: they are produced by the same formulas (same V^c, I_m, S_{l+1}, 𝒦_j; Fourier coefficients, division by ik·ω^{(j)}, time-1 maps), so two versions coincide near common points and then, by analyticity, on the (convex) intersection of the polydiscs, which contains the cell; a change of sign of ψ_n is a shift θ_n->θ_n+π and changes neither T nor ω^{[j]}. In particular (SD_l) at a point p of the cell says |f_k(p)|>=κ_l for this ONE function f_k.
**Proposition 5.3.** ℬ_l := {(V,τ): V∈𝔏, (SD_1),...,(SD_{l-1}) hold, (SD_l) fails} has P⊗dτ-measure <= e^{-0.0015a_l}.
Proof. ℬ_l is contained in the union over k∈𝒦_l∖0 and the admissible cells of {p in the cell: |f_k(p)|<κ_l}. In every cell there are <=e^{ϑ_1a_l} such k. For given cell and k choose (A) or (B), and i, at one reference point; v_i and (Tk)_b vary on the cell by <=|k|_∞e^{Cϑ_1a_{l+1}}δ_{l-1}, much less than β_b|k|_∞, so on the whole cell |∂_{V_i}f_k|>=β_b|k|_∞/16 or |∂_{ρ_b}f_k|>=|λ|β_b|k|_∞/8.
 (A), i fixed: on a line in direction V_i there are <=C/δ_{l-1} cells, in each of them {|f_k|<κ_l} is an interval of length <=32κ_l/β_b, density <=D_0. Total: CR_l^dκ_l/δ_{l-1}, κ_l/δ_{l-1}=e^{-(ς-ϑ+2ϑς)a_{l-1}}<=e^{-0.0088a_{l-1}}.
 (B): on a line in direction τ_b there are <=64ρ_b^0/μ_b+2<=C(ρ_b^0/δ_{l-1}+1) cells, in each {|f_k|<κ_l} has τ_b-length <=16κ_l/(|λ|β_bρ_b^0). Total: C|λ|^{-1}R_l^d(κ_l/δ_{l-1}+κ_l/ρ_b^0), and κ_l/ρ_b^0<=e^{-(1+2ϑ)a_l+a_l}=e^{-0.002a_l} because b∈S_l.
Sum over i (<=|B(R_{l+1})| values), over b, and over the <=e^{ϑ_1a_l} vectors k of each cell. ∎
**Conclusion.** Σ_l(P⊗dτ)(ℬ_l)<=e^{-0.0014L^β}. By Fubini and Chebyshev P(V∈𝔏, |{τ: some (SD_l) fails}|>1/L)<=Le^{-0.0014L^β}, summable over L=2^i. By Borel-Cantelli and Section 2: for a.e. V and all large L=2^i, V∈𝔏 and **T_V := {τ∈[1,2]^S: (SD_l) for all l>=1} has measure >= 1-1/L.** (All sets are measurable: countable unions of cells, analytic functions on them; T_V depends only on τ_n, n∈S.)

## 6. The limit; proof of (ii)-(v)

Fix V as above (also (P2)-(P4)), τ∈T_V, p^0=(V,ρ), ρ_n=τ_nρ_n^0. All (IH_l) hold with this base point; from now on p=p^0 and all variables are real, q̂=q̄ (F^{<=l} is real on q̂=q̄, all Φ_j are real).
**6.1 Definition of U.** Ξ_l := Φ_4^{<=l}∘Θ∘Φ^{(l)}, U_l(θ) := Σ_{n∈S_l}[q_n∘Ξ_l](θ|_{S_l},0)ψ_n, θ∈T^S.
Norm |(θ,I)|_j := max_{n∈S_j}max(|θ_n|,|I_n|/ι_j); |·|_j<=|·|_l on S_j for j<=l. By 4(c) and Cauchy (distances to the boundary of D_j^{(3)}: t_js_n/4 and ι_j/8, only polynomially small in j) Φ_j-id has size <=e^{-0.096a_j} and Lipschitz constant <=e^{-0.09a_j} in |·|_j near real points with |I_n|<=ι_j/2. **A mode n∈S^(m) is moved only by the Φ_j with j>=m.** So:
 (a) θ_n∘Φ^{(l)}(θ,0)-θ_n = O(Σ_{j>=m}e^{-0.097a_j}), |I_n∘Φ^{(l)}(θ,0)|<=Σ_{j>=m}e^{-1.296a_j}<=ρ_n^0e^{-0.29a_m};
 (b) if z,z' are two such points and n∈S^(m), m<=l, then (apply Φ_{l-1},...,Φ_m, in the norms |·|_{l-1},...,|·|_m; for m=l nothing moves) the n-components of Φ^{(l)}(z),Φ^{(l)}(z') differ in θ_n by <=2|z-z'|_l, in I_n by <=2ι_m|z-z'|_l<=ρ_n^0|z-z'|_l; hence q_n∘Θ∘Φ^{(l)} differs by <=4ρ_n^{1/2}|z-z'|_l<=8ϱ_n|z-z'|_l.
Φ^{(l+1)}(θ,0)=Φ^{(l)}(Φ_l(θ,0)) on S_l. With (b) and (3.1), for n∈S_l: |q_n∘Ξ_{l+1}(θ,0)-q_n∘Ξ_l(θ,0)|<=ϱ_n(16e^{-0.096a_l}+2e^{-0.95a_l})<=ϱ_ne^{-0.09a_l}, and |q_n∘Ξ_{l+1}|<=ϱ_n on ring l+1. As Σ_{n∈S}ϱ_n<=e^{-0.47L^β}: sup_θ||U_{l+1}(θ)-U_l(θ)||<=e^{-0.08a_l}. So **U_l -> U uniformly, U: T^S -> l² is continuous** for the product topology. With q_n(θ):=⟨ψ_n,U(θ)⟩, (a) and (3.1) (ϱ_ne^{-0.93a_m}<=e^{-1.4a_m}):
 (6.1) **|q_n(θ)-ρ_n^{1/2}e^{-iθ_n}| <= ρ_n^{1/2}/1000 for ALL θ∈T^S, ALL n∈S.**
Hence sup||U||²<=3Σρ_n^0->0 (L->∞). If R_{m-1}<|x|<=R_m (|x|<=R_1 if m=1), only rings m, m+1 meet x: |U(θ)_x|<=CN_{m+1}e^{-a_m/2}<=Ce^{-0.49a_m}<=Ce^{-|x|^β/3}.

(continued in part 5 of 5)

THEOREM F, independent proof. FINAL TEXT, part 5 of 5 (Sections 6.2-6.4, 7, 8). This is my final result for Theorem F.

**6.2 Frequencies, (iii).** ω_n:=Ω_n+Σ_{j>=m(n)}ω_n^{[j]}(p^0). For k∈Z^S∖0 of finite support choose l with suppk⊂S_l, |k|_s<=K_l: |k·ω|>=κ_l-|k|_∞Σ_{j>=l}e^{-1.1a_j}>=e^{-1.002a_l}-2|k|_∞e^{-1.1a_l}>0 for l large (k fixed). And |ω_n-E_n|<=6|λ|N_{m+1}·3e^{-a_{m-1}}+2e^{-1.1a_m}<=e^{-0.9a_{m-1}}<=exp(-R_{m-1}^β/2) for n∈S^(m) (T_{nb}≠0 only for b in the rings >=m-1). **(iii) holds.**
**6.3 The equation, (iv).** Let u_l(t):=U_l(θ+tω^{(l)}). By (3.3), (4.1): ℍ^{<=l}∘Ξ_l=const+⟨ω^{(l)},I⟩+G_l, G_l:=P_l-Σ_{n∈S^(l)}ϖ_nI_n (Φ^{(l)} does not move ring l). Ξ_l is symplectic and (θ+tω^{(l)},0) is an orbit of ⟨ω^{(l)},I⟩, so
 i∂_tu_l = P_{Y_l}(Hu_l+λ|u_l|²u_l)+g_l, g_l = -iΣ_n(DΞ_l·X_{G_l})_{q_n}ψ_n at (θ+tω^{(l)},0).
|X_{G_l}|_l<=2γ_l/ι_l+max|ϖ_n|+2γ_l/ι_l<=5e^{-a_l}; with the Lipschitz bounds of 6.1 the q_n-component is <=Cϱ_ne^{-a_l}; so ||g_l||<=e^{-0.9a_l}. Integrate over [0,t] and let l->∞: u_l(s)->u(s):=U(θ+sω) for every s (uniform convergence of U_l, continuity of U, ω_n^{(l)}->ω_n for each n), ||u_l||<=1, H is bounded, the cubic map is Lipschitz on bounded sets of l², P_{Y_l}->1 strongly. So u(t)=u(0)-i∫_0^t(Hu+λ|u|²u)ds; u is continuous, hence u∈C^1(R;l²) solves (1).
**6.4 Independence, (v), injectivity.** By (iii) and Weyl, (1/T)∫_0^TG(θ+tω)dt->∫_{T^S}G for every G∈C(T^S) (trigonometric polynomials are dense). With G(φ)=q_n(φ)e^{i(φ_n-θ_n)}: c_n=e^{-iθ_n}g_n, g_n:=∫q_n(φ)e^{iφ_n}dφ, |g_n-ρ_n^{1/2}|<=ρ_n^{1/2}/1000 by (6.1). For φ_n: |⟨φ_n-ψ_n,U⟩|<=2e^{-3ℓ_{m-1}}<=ρ_n^{1/2}/1000, since ℓ_{m-1}/a_m->∞. **(v) holds** (even pointwise in t).
If U(θ)=U(θ'), then by uniqueness for (1) U(θ+tω)=U(θ'+tω) for all t, so c_n agree: e^{-iθ_n}g_n=e^{-iθ'_n}g_n, g_n≠0, θ=θ'. So U is injective, by compactness a homeomorphism onto U(T^S); {θ+tω} is dense in T^S by (iii), so the closure of the orbit is U(T^S); t->U(θ+tω) is a uniform limit of l²-valued trigonometric polynomials, i.e. Bohr almost periodic. **Theorem F' is proved.** ∎

## 7. Rereading as a hostile referee

**7.1 What depends on what.**
- 𝔏: on V only. Ann_m, W_m, Y_m: V|_{Ann_m}; X_m, ψ_n, E_n (n∈S^(m)): V_x with r_{m-1}-2w_{m-1}<|x|<=r_m+2w_m <= R_m. Number N_m of labels: constant on the V-cells which meet 𝔏.
- F^{[μ]}, R^{[μ]}: V|_{B(R_μ)}, not on ρ, not on l. Ω_n (n∈S^(m)): rings m-1,m,m+1 of V and ρ. ω^{(l)}, P_l, (SD_l): V|_{B(R_{l+1})}, ρ_n (n∈S_{l+1}). So every stage is a finite dimensional problem with finitely many parameters.
- V and τ are independent; E_n, ψ_n, S do not depend on τ. T_V is a section of a measurable set in (V,τ).
**7.2 Modes near the boundary of two rings.** They are ordinary modes: ψ_n∈X_m is an exact eigenvector of the compression P_{X_m}HP_{X_m}, and the boundary spaces W_m are chosen (almost H-invariant, (2.3)) so that nothing is left between X_m and X_{m+1}. The price is the linear coupling B_{nn'}<=e^{-6ℓ_m}, ℓ_m>>a_m, which is thrown into the remainder: ||H_B^{[m]}||<=e^{-2.9a_m}. Resonances between modes of neighbouring rings are excluded by (2.6), which is proved for S^(m-1)∪S^(m) together, by comparison with ONE cube B(R_m).
**7.3 Small divisors.** Only two kinds: (1) Δ=E_{n_1}+E_{n_2}-E_{n_3}-E_{n_4} (P5 with M<=4; loss σ_m^{-1}=e^{10^{-6}a_m}); (2) k·ω^{(l)}, 0≠k∈𝒦_l. All modes of S_l are tangential, so there are no Melnikov conditions, and the new ring enters with its own angles. (2) is NOT deduced from (P5) (k has unbounded support); it uses the parameters. Resonant pairs (example V_1=V_2, k=(1,-1), v=0): then Tk=-(β_1k_1,β_2k_2)≠0, so ρ moves k·ω although no V_i does. This is the place where my argument needs λ≠0 and the averaging over τ.
 κ_l is smaller than the smallest action e^{-a_l} by e^{-0.002a_l}. That the step still closes is due to: remainder of order 6 (e^{-2.75a_l}), ι_l²=e^{-2.4a_l}, and the small ratio a_{l+1}/a_l<=1.01. With a large ratio, order 4 would not suffice (monomials with one new and five old modes); this is what the high order normal form of the hint is for. I avoid it.
**7.4 Boundary terms.** H_B (see 7.2); ϖ_n (mean field of the not yet opened ring l+1 on ring l): present in 𝔥_l, absent in ℍ^{<=l}; it is an error e^{-a_l} in the Galerkin equation only (6.3) and tends to 0. Without this device 𝔥_{l+1}-𝔥_l would contain λT_{nb}ρ_bI_n (n in ring l, b in ring l+1), and after composition with Φ_l its θ-dependent part ρ_b|I_n∘Φ_l-I_n|~e^{-(1+ς+1.296)a_l}=e^{-2.306a_l} would exceed γ_{l+1}=e^{-2.323a_l}.
**7.5 Uniformity.** C, L_0 do not depend on l, m, number of modes: numbers of modes enter as N<=e^{ϑ_1a/100}, #𝒦_l<=e^{ϑ_1a_l}, |k|_1<=e^{ϑ_1a_l/10}; analyticity losses are t_l~l^{-2} (summable), strips stay >=(3/4)s_n. Lipschitz constants: Π(1+e^{-0.09a_j})<=2. All sums over rings are geometric or better. Conditions "L large" are finitely many inequalities of the form poly(l,R_l)<=e^{ca_l}, l>=1.
**7.6 Limit and limit equation.** Only finite dimensional maps are composed; the limit is taken for the l²-valued functions U_l (uniform convergence), then in the integrated equation. No analysis on infinite dimensional phase space is used. T^S has the product topology; U is a uniform limit of functions of finitely many angles.
**7.7 Hypotheses.** |ε|<=ε_0: only for Lemma 2.4 (b<=e^{-8.9}) and (P2)-(P4). λ≠0: (B) of Lemma 5.2; L_0 depends on λ (β_b|λ| against e^{-0.08a_{m'-1}}) and tends to infinity for λ->0. Almost every V: for fixed (ε,λ,β).
**7.8 Every eigenfunction.** 2.4 uses completeness of (ψ_n) and Parseval, not a counting by centres; no eigenfunction can be lost.
**7.9 Checks by computer** (not part of the proof). exponentsF.py: 25 exponent inequalities, exact fractions, for ς=0.0098 and 0.01, no failure. checkF.py, checkF2.py: ω-E=λTρ against a direct integration of a 6-site chain with a resonant pair: relative error 2·10^{-4}; identity (5.1) and the dichotomy; the construction of 2.1-2.2 for d=1, ε=0.02, radii 60,75,95,120: spectrum of C_m within 3·10^{-15} of {0,1}, ||[H,P_{Y_m}]||<=10^{-11}, (ψ_n) orthonormal, n->j(n) injective, all eigenfunctions with centre inside B(r_m) reached.
**7.10 Notes for a comparison with another proof** (heuristic, not part of my proof). (1) If A^β>3, a new mode n near the boundary of the rings m, m+1 is driven by three old modes with amplitude ~e^{-3a_m/2}, which is much LARGER than ρ_n^{1/2}=e^{-A^βa_m/2}. So for large A the pointwise statement (6.1) is false there; only the Fourier-Bohr coefficient at the frequency ω_n can be close to ρ_n^{1/2}e^{-iθ_n}. A proof with large A must first remove the terms LINEAR in the new modes (a translation depending on the old angles, divisors k·ω+Ω_n) before it introduces action-angle variables for them. With my thin rings this problem does not occur. (2) The mean field of the new ring on the old frequencies (7.4). (3) Analyticity and Cauchy estimates are in ρ_b, not in τ_b: derivatives in τ_b carry the factor ρ_b^0, which is why κ_l<<ρ_b^0 is needed for every b∈S_l. (4) The set of excluded parameters must be estimated with one function k·ω^{(l)} per cell, not one per base point.

## 8. Verdict

- **(i): RECONSTRUCTED** (radii R_m=(1.01)^{m/β}L; with natural A after grouping of rings, Remark in Section 1).
- **(ii)-(iv): RECONSTRUCTED**, law ρ_n^0=exp(-R_m^β) on these rings, measure >=1-1/L.
- **(v): RECONSTRUCTED**, even pointwise in t with constants 1/1000 and 1/500.
Essential claim (ALL eigenfunctions of H excited, rationally independent frequencies, V fixed, actions as parameters): proved.
NOT claimed for β>0.0143: the literal combination "A natural AND ρ_n^0=exp(-(A^mL)^β) constant on the thick ring"; with natural A my law varies inside the thick ring between exp(-(A^mL)^β) and exp(-(A^{m-1}L)^β). For the literal combination my normal form of order 4 does not suffice (7.3); I did not work that case out.
Differences from the hint: all modes open from the start; thin rings and a normal form of order 4 only; one KAM step per ring; V and τ used together as parameters (Fubini), with the dichotomy "V_i or ρ_b moves k·ω".

END OF TEXT. Files in /tmp/blind/: BLIND-F.md (= BLIND-F_final.md), exponentsF.py, checkF.py, checkF2.py. Constraints kept: repository not opened, no web search, no git, no other agents.
