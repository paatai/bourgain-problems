<!-- Blind reconstruction for P218, statements F and G (dominant modes; d = 1, every hopping). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3ce22679) that saw only
the statement, not our proof; sent in parts, last one 15:44 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

# BLIND-FG: statements F and G

Statements saved: Tue Dec 22 03:21:56 PM UTC 2026

## 0. The statements, word for word

SETTING FOR STATEMENT F. As before ((P1) to (P4), H, (NLS)), with these two changes: the centre x_n of the mode n is a site at which |ψ_n| is maximal, and (P1) is replaced by the stronger assumption |ψ_n(x_n)|^2 >= c (1+|x_n|)^{-1} for all n.

DEFINITION. Let p >= 1 be an integer. The mode j is called p-dominant if
   4(p+1) Σ_x ψ_j(x)^{2p} ψ_n(x)^2 <= Σ_x ψ_j(x)^{2p+2}   for all modes n ≠ j.

STATEMENT F. Let p >= 1, λ ≠ 0. There is a > 0 depending only on p, d, μ, and there is R_0 >= 1 depending on H and p, such that the following holds. Let S = {s_1, s_2, ...} be an infinite set of p-dominant modes with |x_{s_1}| >= R_0 and |x_{s_{i+1}}| >= 2|x_{s_i}| for all i; put η_s := δ^2 e^{-4a|x_s|} for s in S. For all sufficiently small δ > 0 there is a compact set O in Y := Π_{s in S} [η_s, 2η_s] whose complement in Y has normalised product measure tending to 0 as δ -> 0, with the following property. For every y in O there are a continuous injective map U_y : T^S -> l^2(Z^d) and a vector ω(y) in R^S whose components are linearly independent over Q, such that for every φ in T^S the function u(t) := U_y(φ + tω(y)) is a solution of (NLS) for all real t. Moreover, uniformly in φ and y, |<U_y(φ),ψ_s> - y_s^{1/2} e^{-iφ_s}| <= (1/2) y_s^{1/2} for s in S, and |U_y(φ)(x)| <= Cδ e^{-a|x|} for all x in Z^d.

STATEMENT G (independent of the setting above). Let d = 1, let ε ≠ 0 be an arbitrary real number, let (V_x), x in Z, be independent and identically distributed with a bounded density of compact support, and let H = εΔ + V on l^2(Z), (Δu)(x) = u(x+1) + u(x-1). Almost surely H has pure point spectrum with simple eigenvalues; let ψ_n be its real normalised eigenfunctions and x_n a site at which |ψ_n| is maximal. Then almost surely, for every integer p >= 1, the set of the centres x_n of the p-dominant modes has positive lower density in Z; in particular there are infinitely many p-dominant modes. (Standard facts on one-dimensional random Schroedinger operators may be quoted: positivity of the Lyapunov exponent, localization with exponentially decaying eigenfunctions with a polynomial factor in the centre, spectral averaging, ergodicity.)

TASK. Begin with statement F, then G. Write into a new file /tmp/blind/BLIND-FG.md: the statements word for word with the output of `date -u`, then the proofs or refutations. For F it is enough to list exactly which places of your first proof use that the modes are good, and to give a complete proof of each of these places under the new assumption; say explicitly that you checked all other places. Reread everything as a hostile referee. Work in short steps and save often.
Verdict separately for F and G: RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (with a counterexample).

===========================================================================

# PART F

Numbers like 2.2, Lemma 4.1, (5.2) refer to my first text BLIND.md. ⟨t⟩ = 1+|t|. We are in the situation "case (I)" of that text (R_S = 0, w_n = δe^{-2a|x_n|}, η_s = w_s²), with
the same parameters 2.3; in particular a := μ/(20000p), M := 1250p, μ' := μ/2. As there, C = constants depending on H, d, p, λ (now also on the c of the new (P1)), never on δ, ν, y, φ or a mode; C_p depends on p only. "Depending on H" includes the constants in (P1)-(P4), in particular c.

## F.0 Result and the list of the places that use goodness

Statement F is true. The words "θ-good" (or its consequence ψ_s(x_s)² >= 1-θ) are used in BLIND.md at exactly three places:
 (A1) 2.2: change of the centres x_n (the centre of a good mode was defined as the site with ψ_n(x)² >= 1-θ).
 (A2) Lemma 4.1: the twist inequality.
 (A3) Lemma 6.1, part "Slope" and the measure bound after it: only because Lemma 4.1 is quoted there, with the lower bound (p/2)|λ|η_s^{p-1}.
All other occurrences are comments (introduction, §1, §9, §10). (P1) is not used anywhere in BLIND.md; now it is used in (F.1) only.
(A1) disappears: in the new setting the centres are the ones for which (P2), (P3), (P4) are assumed. So (2.1), (2.2) hold with D := 2d+2, A_1 := 2A_0 and (P4) holds as it stands. (That
 different s ∈ S have different centres follows from |x_{s_{i+1}}| >= 2|x_{s_i}|, |x_{s_1}| >= R_0 >= 1.) (A2), (A3) are replaced by Lemma F1 and F.2 below. F.3 goes through all the other places.
If one prefers to read (P2)-(P4) with other centres x_n^{old}, and x_n = a maximum of |ψ_n|, nothing changes either: by (P3) half of the mass of ψ_n lies in {|y-x_n^{old}| <= C(1+log⟨x_n^{old}⟩)}, so max|ψ_n|² >= c'(1+log⟨x_n^{old}⟩)^{-d}, and then (P3) gives
 |x_n-x_n^{old}| <= C(1+log⟨x_n^{old}⟩); so (2.1), (2.2), (P4) hold for x_n with A_1 := 2A_0+1 and other constants, as in 2.2. (The value of A_1 plays no role in BLIND.md.)

## F.1 The twist for p-dominant modes (replaces Lemma 4.1)

For modes j, n put Q_{jn} := Σ_xψ_j(x)^{2p}ψ_n(x)²; so Q_{jj} = Σ_xψ_j(x)^{2p+2}, and "j is p-dominant" means 4(p+1)Q_{jn} <= Q_{jj} for all n ≠ j. By the new (P1)
 (F.1)   Q_{jj} >= ψ_j(x_j)^{2p+2} >= c^{p+1}⟨x_j⟩^{-(p+1)}.
As in §4, y_T is the action vector with J_s = y_s for s ∈ T and J_n = 0 otherwise.

LEMMA F1. Let S be as in Statement F with R_0 >= R_0(H,p), and let δ be small. For all finite T ⊂ S, y ∈ Y, s ∈ T: λ^{-1}∂_s²Z(y_T) > 0 and
   |∂_s²Z(y_T)| - Σ_{u∈T, u≠s}|∂_s∂_uZ(y_T)| - 2 sup_{n∉S}|∂_s∂_nZ(y_T)|  >=  (p/4)|λ| Q_{ss} η_s^{p-1}  >=  c_1⟨x_s⟩^{-(p+1)}η_s^{p-1},     c_1 := (p/4)|λ|c^{p+1}.
Proof. Leading part. By Prop. 3.3(iv) Z_{p+1}(J) = (λ/(p+1))Σ_xf((ψ_n(x)²J_n)_n), f(v) := Σ_{|α|=p+1}((p+1)!/α!)²v^α. So for all modes n
   ∂_s∂_nZ_{p+1}(y_T) = (λ/(p+1))Σ_xψ_s(x)²ψ_n(x)²(∂_s∂_nf)(v),   v_u = y_uψ_u(x)² for u ∈ T, v_u = 0 otherwise.
∂_s∂_nf = Σ_{|β|=p-1}c_βv^β with β = α-e_s-e_n and 0 <= c_β <= C_p. The term β = (p-1)e_s has c_β = (p+1)p if n = s (α = (p+1)e_s), and c_β = (p+1)²p if n ≠ s (α = pe_s+e_n, (p+1)!/α! = p+1).
Every other β with v^β ≠ 0 contains some u ∈ T∖{s}; this happens only for p >= 2, and the sum of these v^β is <= W(x)Y(x)^{p-2}, where W(x) := Σ_{u∈T,u≠s}y_uψ_u(x)², Y(x) := y_sψ_s(x)²+W(x). Therefore
 (F.2)   λ^{-1}∂_s²Z_{p+1}(y_T) = p y_s^{p-1}Q_{ss} + r_s,     λ^{-1}∂_s∂_nZ_{p+1}(y_T) = p(p+1)y_s^{p-1}Q_{sn} + r_n  (n ≠ s),
         0 <= r_n <= C_pΣ_xψ_s(x)²ψ_n(x)²W(x)Y(x)^{p-2} for p >= 2 and all modes n;   r_n = 0 for p = 1.
 (i) s is p-dominant: p(p+1)Q_{sn} <= (p/4)Q_{ss} for all n ≠ s. (This is the only use of dominance.)
 (ii) Claim: Σ_{u∈T,u≠s}Q_{su} <= ε_s and Σ_{n∈N}r_n <= ε_sη_s^{p-1} with ε_s := C⟨x_s⟩^{C}e^{-(μ/8)|x_s|}, C depending on H, p only. Let X := {x : |x-x_s| <= |x_s|/4}.
   For u ∈ S, u ≠ s, m := max(|x_u|,|x_s|), lacunarity gives |x_u-x_s| >= m/2, so |x-x_u| >= m/2-|x_s|/4 >= m/4 for x ∈ X, and by (2.2) ψ_u(x)² <= C⟨x_u⟩^{2A_1}e^{-(μ/2)m} <= C⟨x_u⟩^{2A_1}e^{-(μ/4)|x_u|}e^{-(μ/4)|x_s|}. As |x_{s_i}| >= 2^{i-1},
   Σ_{u∈S}⟨x_u⟩^{2A_1}e^{-(μ/4)|x_u|} <= C with C independent of S. Hence
 (F.3)   Σ_{u∈S,u≠s}ψ_u(x)² <= Ce^{-(μ/4)|x_s|}  for x ∈ X;       Σ_{x∉X}ψ_s(x)² <= C⟨x_s⟩^{2A_1}e^{-(μ/4)|x_s|}
   (for x ∉ X, (2.2) gives ψ_s(x)² <= C⟨x_s⟩^{2A_1}e^{-2μ|x-x_s|} <= C⟨x_s⟩^{2A_1}e^{-(μ/4)|x_s|}e^{-μ|x-x_s|}). As |ψ_s| <= 1 and Σ_nψ_n(x)² = 1,
     Σ_{u∈T,u≠s}Q_{su} <= Ce^{-(μ/4)|x_s|}Σ_{x∈X}ψ_s(x)² + Σ_{x∉X}ψ_s(x)² <= C⟨x_s⟩^{2A_1}e^{-(μ/4)|x_s|}.
   Let p >= 2. Then Σ_nr_n <= C_pΣ_xψ_s(x)²W(x)Y(x)^{p-2}. For x ∈ X: y_u <= 2δ² and (F.3) give W(x) <= Cδ²e^{-(μ/4)|x_s|} = Cη_se^{-(μ/4-4a)|x_s|} <= Cη_se^{-(μ/8)|x_s|} (4a <= μ/8), Y(x) <= Cη_s; these x contribute <= Cη_s^{p-1}e^{-(μ/8)|x_s|}.
   For x ∉ X: W, Y <= 2δ² and (F.3): contribution <= Cδ^{2(p-1)}⟨x_s⟩^{2A_1}e^{-(μ/4)|x_s|} = Cη_s^{p-1}⟨x_s⟩^{2A_1}e^{-(μ/4-4a(p-1))|x_s|}, and 4a(p-1) <= μ/8. This proves the claim.
Higher part. Claim: (iii) Σ_{r=p+2}^{M}Σ_{n∈N}|∂_s∂_nZ_r(y_T)| <= Cδ²η_s^{p-1}⟨x_s⟩^{-(p+1)}. By Prop. 3.3(iii) ∂_s∂_nZ_r(y_T) is a sum over r-tuples that contain s and n, of (a number <= r²) × Z_{r;·} × (r-2 factors y_u). If t is the diameter of the tuple, all its centres have |x_u| >= |x_s|-t, so
   y_u <= 2w_u² <= 2δ²e^{-4a|x_s|+4at}. With |Z_{r;·}| <= C⟨|x_s|+t⟩^{C}e^{-μ't} and (3.1) the sum over n and over the tuples is <= Cδ^{2(r-2)}e^{-4a(r-2)|x_s|}⟨x_s⟩^{C}Σ_t⟨t⟩^{C}e^{-(μ'-4aM)t}, and 4aM = μ/4 < μ'. As r-2 >= p, this is <= C⟨x_s⟩^{C}δ^{2p}e^{-4ap|x_s|} = Cδ²η_s^{p-1}·⟨x_s⟩^{C}e^{-4a|x_s|} <= Cδ²η_s^{p-1}⟨x_s⟩^{-(p+1)}.
Sum. r_s >= 0 may be dropped. As η_s <= y_s <= 2η_s, (i)-(iii) show that the left side of the Lemma is
   >= |λ|{ p y_s^{p-1}Q_{ss} - 2(p/4)y_s^{p-1}Q_{ss} - C_pε_sη_s^{p-1} } - Cδ²η_s^{p-1}⟨x_s⟩^{-(p+1)}  >=  |λ|η_s^{p-1}{ (p/2)Q_{ss} - C_pε_s } - Cδ²η_s^{p-1}⟨x_s⟩^{-(p+1)}.
By (F.1), C_pε_s <= (p/8)Q_{ss} for |x_s| >= R_0 if R_0 = R_0(H,p) is large (exponential against polynomial), and Cδ²⟨x_s⟩^{-(p+1)} <= (p/8)|λ|Q_{ss} if δ is small. This gives (p/4)|λ|Q_{ss}η_s^{p-1}. In the same way λ^{-1}∂_s²Z(y_T) >= (p-p/8)η_s^{p-1}Q_{ss} > 0. ∎

## F.2 The measure estimate (replaces the second half of the proof of Lemma 6.1)

Lemma 6.1 holds without change: the normalised measure of O_ν∖O_ν^♭ is <= e^{-0.02ρN_ν}. The part "Extension" of its proof does not use Lemma 4.1. In the part "Slope" let k ∈ 𝒦_ν, e, f = k·\tilde ω+e, s with |k_s| = max|k_u| >= 1, and y, y' ∈ Y_ν that differ
only in the coordinate s, as there. Integrate Lemma F1 (T = S_ν) along the segment from y' to y: ∂_s²Z has a constant sign, |k_u| <= |k_s|, and by Weyl's inequality each of the at most two eigenvalues in e changes by at most ∫sup_{n∉S}|∂_s∂_nZ| + ||\tilde Q(y)-\tilde Q(y')||. So
   |f(y)-f(y')| >= |k_s||y_s-y_s'|{ c_1⟨x_s⟩^{-(p+1)}η_s^{p-1} - Σ_{j<ν, s∈S_j}CN_j^De^{-0.8ρN_j} }.
The last sum is <= Cδ^{35p}e^{-70ap|x_s|} (shown there) = Cδ^{33p+2}e^{-(66p+4)a|x_s|}η_s^{p-1} <= Cδ^{33p}⟨x_s⟩^{-(p+1)}η_s^{p-1} <= (c_1/2)⟨x_s⟩^{-(p+1)}η_s^{p-1} for δ small. So |f(y)-f(y')| >= (c_1/2)⟨x_s⟩^{-(p+1)}η_s^{p-1}|y_s-y_s'|, and for fixed other
coordinates {y_s ∈ [η_s,2η_s] : |f| < γ_ν} lies in an interval of length <= (4/c_1)⟨x_s⟩^{p+1}η_s^{-(p-1)}γ_ν. After division by η_s and Fubini: {|f| < γ_ν} has normalised measure
   <= C⟨x_s⟩^{p+1}η_s^{-p}γ_ν <= CN_ν^{p+1}δ^{-2p}e^{4apN_{ν+1}}γ_ν <= CN_ν^{p+1}e^{-0.0322ρN_ν},      because k_s ≠ 0 implies |x_s| <= N_{ν+1} <= 2N_ν.
The new factor N_ν^{p+1} is absorbed like the number e^{C log²N_ν} of conditions: the total is <= e^{C log²N_ν-0.032ρN_ν} <= e^{-0.02ρN_ν} for δ small. ∎

## F.3 All other places of BLIND.md (each one was checked again under the new assumptions)

What the rest of the proof uses about the modes: orthonormal real basis; (2.1), (2.2), (P4), sup|E_n| < ∞ for ALL modes; about S only: |x_{s_1}| >= R_0 >= 1, |x_{s_{i+1}}| >= 2|x_{s_i}| (so |x_{s_i}| >= 2^{i-1}), η_s = w_s², and the twist (now Lemma F1). In detail:
 2.1    Constants: they may now depend on the constant c of the new (P1), too. Nothing else.
 2.3    Parameters, (2.3), (2.4): definitions and arithmetic; #S_ν <= 3+log_2N_ν from |x_{s_i}| >= 2^{i-1}. No property of ψ_s.
 2.4    Hamiltonian form: only that (ψ_n) is a real orthonormal basis.
 3.1-3.3 Kernels, Lemma 3.1, Lemma 3.2, Prop. 3.3, (3.3): statements about all modes, S does not occur. Inputs (2.1), (2.2), (P4), sup|E_n|. Unchanged.
 5.1    Lemma 5.1: a statement about one number y_s ∈ [η_s,2η_s] with η_s = w_s². Unchanged.
 5.2    Induction hypotheses and start: Prop. 3.3(v), Lemma 5.1, (2.3). Unchanged.
 5.3    Lemma 5.2: (5.2), (B), (2.4), (3.3), #B_ν <= CN_ν^D from (2.1). The twist is not used (the conditions (5.2) are imposed, not proved). Unchanged.
 5.4    Lemma 5.3: (2.4). Lemma 5.4: Prop. 3.3(iii), (3.1), |x_s| > 2N_ν for s ∈ S∖S_ν. Unchanged.
 5.5    Lemma 5.5: weights only. Unchanged.
 6      "Extension": bounds (B), h_j, (2.4). "Slope": changed, see F.2. "Number of conditions": #S_ν <= 3+log_2N_ν. Definition of O and the sum over ν: unchanged, the complement has measure <= Cδ^{2p}.
 7.1-7.3 Domains, convergence, equation of motion: bounds of §5, |z_s| = y_s^{1/2} < 2w_s, (3.3), continuity of X_{H'} on ℓ^∞_{a/2}. Unchanged.
 8      (1) (2.1); (2) Prop. 3.3(ii); (3) Prop. 3.3(i), 7.2, (2.2); (4) (5.2) with e = 0 and the products of kind (2) of Lemma 5.4; (5) uniqueness for (NLS) in ℓ² and (4). Unchanged.
So the proof of case (I) in BLIND.md, with Lemma 4.1 replaced by Lemma F1 and Lemma 6.1 proved as in F.2, proves Statement F for all p >= 1, with a = μ/(20000p). ∎

Remarks. (1) R_0 is used only in Lemma F1 (ii) and through R_0 >= 1; it depends on H and p, not on λ, S, δ. (2) The stronger form of (P1) is not essential: the proof needs only some polynomial lower bound of
 max_x ψ_s(x)², so the old (P1) would do. Even (P3) alone is enough (see the end of F.0).
(3) Where the number 4(p+1) comes from: with p(p+1)Q_{sn} <= (p/4)Q_{ss} the two normal frequencies in e cost at most half of the diagonal term; 2(p+1)Q_{sn} <= (1-ε')Q_{ss} with a fixed ε' > 0 would be enough.

# PART G

The notation of this part is independent of Part F and of BLIND.md. ||·|| is the norm of ℓ², <·,·> the scalar product; all functions are real; |A| is the Lebesgue measure of A ⊂ R.

## G.0 Result and idea

Statement G is true, for every ε ≠ 0. Idea: choose two values v_0 < v_1 at which the density "lives". If V_x ≈ v_0 for 1 <= |x| <= L (L large) and V_0 ≈ v_1, then near 0 the operator looks like Δ+v_0+(v_1-v_0)δ_0, which has exactly ONE
square summable eigenfunction φ_0 (exponentially localised, with a length that does not depend on L). (1) If H has an eigenfunction ψ_j close to φ_0, every other mode is orthogonal to it and must therefore be small near 0 (compactness): so j is p-dominant.
(2) Such a ψ_j exists with positive probability. The only danger is a resonance with far away states of almost the same energy. We avoid it by using the energy E as parameter instead of V_0: for most E the solutions that decay at ±∞ can be glued at 0, and the glued function is an
eigenfunction for the value V_0 = v(E); the map v is bi-Lipschitz on the good set of energies, so the good values of V_0 have positive measure. (3) Ergodic theorem.
Quoted facts: positivity of the Lyapunov exponent for every fixed energy (Furstenberg), Oseledets' theorem, Lebesgue's density theorem, Birkhoff's ergodic theorem; and, from the statement, that H has almost surely pure point spectrum with simple eigenvalues.

## G.1 Reductions and notation

ε = 1 without loss of generality: (Uψ)(x) := (-1)^xψ(x) satisfies U(εΔ+V)U^{-1} = -εΔ+V, so we may take ε > 0; and ε^{-1}H = Δ+ε^{-1}V has the same eigenfunctions as H, with ε^{-1}V_x i.i.d. with a bounded density of compact support. Neither operation changes ψ_n(x)², so centres and p-dominance are unchanged.
Let π be the density of V_x, D := sup π, π = 0 outside [-C_0,C_0]; P := product measure on Ω := [-C_0,C_0]^Z, a compact metrisable space. H_V := Δ+V for V ∈ Ω; ||H_V|| <= 2+C_0. H_Vu = Eu at the site x reads
 (G.1)   u(x+1)+u(x-1) = (E-V_x)u(x).
Wronskian: if u, u' satisfy (G.1) (same E, V) at x, then u(x)u'(x+1)-u(x+1)u'(x) = u(x-1)u'(x)-u(x)u'(x-1). So two solutions on a half-line that are both in ℓ² are proportional (the Wronskian is constant and tends to 0).
𝒫 := {v : π(v) > 0} has positive measure, so by Lebesgue's theorem it has infinitely many density points. Fix two of them, v_0 < v_1. For every r > 0: P(|V_x-v_0| <= r) > 0, and |[v_1-r,v_1+r]∖𝒫|/(2r) -> 0 as r -> 0.

## G.2 The ideal operator

w := v_1-v_0 > 0; κ_0 > 0 is defined by 2 sinh κ_0 = w; E_0 := v_0+2cosh κ_0; ζ_κ(x) := e^{-κ|x|} (κ > 0), ||ζ_κ||² = coth κ; φ_0 := ζ_{κ_0}/||ζ_{κ_0}||. H_∞ := Δ+V^∞ with V^∞_x := v_0 (x ≠ 0), V^∞_0 := v_1. One checks H_∞φ_0 = E_0φ_0.

LEMMA G1. If 0 ≠ u ∈ ℓ²(Z) and H_∞u = Eu, then E = E_0 and u is a multiple of φ_0.
Proof. For x >= 1, (G.1) has constant coefficients. A solution on {0,1,2,...} which tends to 0 is 0 unless z²-(E-v_0)z+1 = 0 has a real root z with 0 < |z| < 1, and then it is u(0)z^x. The same holds for x <= 0 with the same z. As u ≠ 0, u(x) = u(0)z^{|x|} with u(0) ≠ 0,
and (G.1) at x = 0 gives 2z+v_1 = E = v_0+z+1/z, i.e. 1/z-z = w > 0. So z > 0, z = e^{-κ_0}, E = E_0. ∎

## G.3 An eigenfunction close to φ_0 is p-dominant

LEMMA G2. For every p >= 1 there is τ_p ∈ (0,1) such that the following holds. Let V ∈ Ω, |V_x-v_0| <= τ_p for 1 <= |x| <= 1/τ_p, |V_0-v_1| <= τ_p, and let ψ be a normalised eigenfunction of H_V with ||ψ-φ_0|| <= τ_p. Then
 (a) |ψ(x)| < |ψ(0)| for all x ≠ 0;     (b) 4(p+1)Σ_xψ(x)^{2p}u(x)² <= Σ_xψ(x)^{2p+2} for every normalised eigenfunction u of H_V that is orthogonal to ψ.
Proof. (a) φ_0(x) <= e^{-κ_0}φ_0(0) for x ≠ 0 and |ψ(x)-φ_0(x)| <= τ_p for all x. So (a) holds if 2τ_p < (1-e^{-κ_0})φ_0(0).
(b) Suppose that no τ_p works. Then for all large integers k there are V^k ∈ Ω and normalised eigenfunctions ψ^k ⊥ u^k of H_{V^k}, H_{V^k}u^k = E^ku^k, which satisfy the assumptions with 1/k instead of τ_p and violate (b). So V^k_x -> V^∞_x for every x, ||ψ^k-φ_0|| -> 0, |E^k| <= 2+C_0.
Passing to a subsequence, E^k -> E and u^k -> u weakly in ℓ², in particular u^k(x) -> u(x) for every x. Letting k -> ∞ in (G.1) at each site gives H_∞u = Eu, u ∈ ℓ². By Lemma G1 u = cφ_0 (c = 0 allowed). But
   0 = <u^k,ψ^k> = <u^k,φ_0>+<u^k,ψ^k-φ_0> -> <u,φ_0> = c.
So u = 0: u^k(x) -> 0 for every x. As |ψ^k| <= 1 and ||u^k|| = 1, for every ℓ
   Σ_xψ^k(x)^{2p}u^k(x)² <= Σ_{|x|<=ℓ}u^k(x)² + sup_{|x|>ℓ}ψ^k(x)^{2p} <= Σ_{|x|<=ℓ}u^k(x)² + (e^{-κ_0ℓ}+1/k)^{2p};
k -> ∞ and then ℓ -> ∞ shows that the left side tends to 0. But Σ_xψ^k(x)^{2p+2} -> Σ_xφ_0(x)^{2p+2} > 0, because the norm of ℓ^{2p+2} is at most the norm of ℓ². So (b) holds for large k, a contradiction. ∎

## G.4 Decaying solutions on a half-line

Let L >= 1, E ∈ R, V ∈ Ω. For a unit vector e = (e_1,e_2) ∈ S¹ let u_e : {L,L+1,...} -> R be the solution of (G.1) for x >= L+1 with u_e(L) = e_1, u_e(L+1) = e_2. Put M_L(E,V) := inf_{e∈S¹}Σ_{x>=L}u_e(x)² ∈ [1,∞].
 (α) (e,E,V) -> Σ_{x>=L}u_e(x)² is a supremum of continuous functions (partial sums). So the infimum is attained, and sets like {(e,E,V) : Σ_{x>=L}u_e(x)² <= T} are closed.
 (β) If M_L(E,V) < ∞, there is, up to the sign, exactly one e ∈ S¹ with u_e ∈ ℓ² (Wronskian). Call it e^+(E,V).
 (γ) M_L(E,V) and e^+(E,V) depend only on V_x, x >= L+1. For fixed E the law of M_L(E,·) under P does not depend on L (translation invariance of P).
 (δ) For every fixed E, M_L(E,·) < ∞ P-almost surely: V_x is not deterministic, so the Lyapunov exponent is positive (Furstenberg), and by Oseledets' theorem almost surely there is an exponentially decaying solution.

LEMMA G3. (a) Let W ⊂ R be a compact interval, |W| > 0. Then m_W(T) := |W|^{-1}∫_WP(M_L(E,·) > T)dE does not depend on L, and m_W(T) -> 0 as T -> ∞.
(b) Let E ∈ R, 0 < β <= 1/4 and let z >= 1 be a number. Then P( M_L(E,·) < ∞ and |e^+_1z-e^+_2| < β ) <= 6Dβ.
Proof. (a) (γ), (δ) and dominated convergence. (b) Let u := u_{e^+} ∈ ℓ². Its restriction to {L+1,L+2,...} is an ℓ² solution of (G.1) for x >= L+2, so by (β), (γ) (for L+1) the direction of (u(L+1),u(L+2)) is a function of V_x, x >= L+2. If u(L+1) = 0, then |e^+_1| = 1, e^+_2 = 0 and |e^+_1z-e^+_2| = z > β.
Otherwise t := e^+_1/e^+_2 = u(L)/u(L+1) = E-V_{L+1}-b with b := u(L+2)/u(L+1), which is independent of V_{L+1}. If |e^+_1z-e^+_2| < β, then |tz-1| < β(1+t²)^{1/2} <= β(1+|t|), hence |t|(z-β) < 1+β, |t| < 2, |tz-1| < 3β, |t-1/z| < 3β.
So, given V_x for x >= L+2, V_{L+1} lies in an interval of length 6β; this has probability <= 6Dβ. ∎

## G.5 Crossing the inner region

g := cosh κ_0-1 > 0; κ_* > 0 is defined by 2cosh κ_* = 2+g; C_1 := coth κ_* (> 1). Let 0 < r <= g/2, W := [E_0-r,E_0+r], 0 < η <= g/2, L >= 1, 𝒞 := {V ∈ Ω : |V_x-v_0| <= η for 1 <= |x| <= L}. For E ∈ W we have E-v_0 >= 2+2g-r >= 2+g; define κ(E) >= κ_* by 2cosh κ(E) = E-v_0.
For E ∈ W, V ∈ 𝒞, 1 <= |x| <= L:  E-V_x >= 2+2g-r-η >= 2+g.
Let s be the solution of (G.1) for 1 <= x <= L with s(0) = 0, s(1) = 1. By induction s(x+1) >= (2+g)s(x)-s(x-1) >= (1+g)s(x) for 1 <= x <= L. So s(L) >= (1+g)^{L-1} and z(E,V) := s(L+1)/s(L) >= 1+g. z is a continuous function of E and V_1,...,V_L.
For T >= 1, 0 < β <= 1/4 let 𝒢^+ be the set of all (E,V) ∈ W×𝒞 for which there is e ∈ S¹ with Σ_{x>=L}u_e(x)² <= T and |e_1z(E,V)-e_2| >= β. (Then e = ±e^+(E,V).)

LEMMA G4. Let (E,V) ∈ 𝒢^+. There is exactly one ψ^+ ∈ ℓ²({0,1,2,...}) with ψ^+(0) = 1 and (G.1) for all x >= 1, and with θ := T^{1/2}β^{-1}(1+g)^{-(L-1)}, C_2 := 1/g+(1-e^{-2κ_*})^{-1/2}
   ||ψ^+-ζ_{κ(E)}||_{ℓ²(x>=0)} <= ς := (2/g²)η(1+θ)+(1+1/g)θ+C_2e^{-κ_*L}.
Proof. Extend u := u_{e^+} to 0 <= x < L by (G.1) at x = L, L-1, ..., 1. The Wronskian u(x)s(x+1)-u(x+1)s(x) is the same for x = 0 and x = L:  u(0) = u(L)s(L+1)-u(L+1)s(L) = s(L)(e^+_1z-e^+_2). So |u(0)| >= β(1+g)^{L-1} > 0. Put ψ^+ := u/u(0). Uniqueness: two such functions are proportional
(Wronskian) and equal at 0. Clearly Σ_{x>=L}ψ^+(x)² <= T/u(0)² <= θ². Let ||·||_L be the norm of ℓ²({1,...,L}), Δ_L the restriction of Δ to {1,...,L} with zero boundary values, A := 2cosh κ(E)-Δ_L. As ||Δ_L|| < 2, A >= 2cosh κ_*-2 = g. (G.1) for ψ^+ and for ζ := ζ_{κ(E)} (which solves (G.1) for x >= 1 with v_0 instead of V_x) says on {1,...,L}
   Aψ^+ = (V-v_0)ψ^+ + δ_1 + ψ^+(L+1)δ_L,      Aζ = δ_1 + ζ(L+1)δ_L.
The first equation gives g||ψ^+||_L <= η||ψ^+||_L+1+θ, so ||ψ^+||_L <= 2(1+θ)/g. The difference gives g||ψ^+-ζ||_L <= 2η(1+θ)/g+θ+e^{-κ_*(L+1)}. Finally the norm of ψ^+-ζ on {x > L} is <= θ+e^{-κ_*L}(1-e^{-2κ_*})^{-1/2}, and ψ^+-ζ = 0 at x = 0. ∎
By reflection (V^R_x := V_{-x}) we define 𝒢^- := {(E,V) : (E,V^R) ∈ 𝒢^+} and for (E,V) ∈ 𝒢^- the function ψ^- on {0,-1,-2,...}: the unique ℓ² solution of (G.1) for x <= -1 with ψ^-(0) = 1; it has the same distance <= ς from ζ_{κ(E)}.

## G.6 Gluing at 0; V_0 as a function of E

The definitions of 𝒞, 𝒢^±, ψ^± do not involve V_0. Write V = (V_0,V'), V' := (V_x)_{x≠0}, and regard 𝒢 := 𝒢^+∩𝒢^- as a set of pairs (E,V'). For (E,V') ∈ 𝒢 let ψ_E = ψ_{E,V'} ∈ ℓ²(Z) be ψ^+ on x >= 0 and ψ^- on x <= 0, and
 (G.2)   v(E) = v(E,V') := E-ψ_E(1)-ψ_E(-1).
LEMMA G5. (a) Let (E,V') ∈ 𝒢 and V_0 = v(E,V'). Then H_Vψ_E = Eψ_E, and ||ψ_E-ζ_{κ(E)}|| <= 2ς.
(b) If (E,V'), (E',V') ∈ 𝒢, then v(E)-v(E') = (E-E')<ψ_E,ψ_{E'}>. If ς <= 1/(16C_1), then |v(E)-v(E')| >= ½|E-E'|.
(c) |v(E)-v_1| <= C_1r+2ς on 𝒢.      (d) 𝒢 is compact, and v is continuous on 𝒢.
Proof. (a) (G.1) holds at x ≠ 0 by construction, and at x = 0 it is (G.2), because ψ_E(0) = 1. The bound is Lemma G4 for both sides.
(b) Let H' be H_V with V_0 replaced by 0. Then H'ψ_E = Eψ_E-v(E)δ_0 (at x = 0 the left side is ψ_E(1)+ψ_E(-1) = E-v(E)). H' is bounded and symmetric and ψ_{E'}(0) = 1, so E<ψ_{E'},ψ_E>-v(E) = <ψ_{E'},H'ψ_E> = <H'ψ_{E'},ψ_E> = E'<ψ_{E'},ψ_E>-v(E'). Moreover <ζ_{κ(E)},ζ_{κ(E')}> >= 1 (the term x = 0)
 and ||ζ_{κ(E)}||² = coth κ(E) <= C_1, so <ψ_E,ψ_{E'}> >= 1-2·2ςC_1^{1/2}-(2ς)² >= 1/2.
(c) v_*(E) := E-2e^{-κ(E)} = v_0+2sinh κ(E) satisfies v_*(E_0) = v_1 and dv_*/dE = coth κ(E) ∈ (1,C_1]; and |v(E)-v_*(E)| <= |ψ_E(1)-e^{-κ(E)}|+|ψ_E(-1)-e^{-κ(E)}| <= 2ς.
(d) By (α) the set of all (e,E,V') with (E,V') ∈ W×𝒞, Σ_{x>=L}u_e(x)² <= T, |e_1z-e_2| >= β is compact. 𝒢^+ is its projection, hence compact. On this set (e,E,V') -> u_e(1)/u_e(0) = ψ^+(1) is continuous and constant on the fibres {±e^+} of the projection, so ψ^+(1) is a continuous function on 𝒢^+. The same for ψ^-(-1) on 𝒢^-. ∎

## G.7 The good configurations have positive probability

PROPOSITION G6. For every p >= 1 there is a compact set 𝒲_p ⊂ Ω with P(𝒲_p) > 0 such that for every V ∈ 𝒲_p the operator H_V has a normalised eigenfunction ψ for which V, ψ satisfy the assumptions of Lemma G2.
Proof. Choice of the parameters, in this order (g, κ_*, C_1, C_2 depend only on v_0, v_1; τ_p is the number of Lemma G2):
 1. r ∈ (0,g/2] such that 2C_1r <= τ_p, ||ζ_{κ(E)}-ζ_{κ_0}|| <= τ_p/4 for |E-E_0| <= r (note κ(E_0) = κ_0), and |J∖𝒫| <= r/4 for J := [v_1-2C_1r,v_1+2C_1r]. The last condition holds for all small r, because |J| = 4C_1r and v_1 is a density point of 𝒫. Now W = [E_0-r,E_0+r], |W| = 2r, is fixed.
 2. T >= 1 with 2m_W(T) <= 1/8 (Lemma G3(a); T does not depend on L), and β ∈ (0,1/4] with 12Dβ <= 1/8.
 3. η ∈ (0,g/2] with η <= τ_p and 4η/g² <= m := min(1/(16C_1), C_1r/2, τ_p/8), and then an integer L >= 1/τ_p with ς <= m. This is possible, because for fixed T, β, η one has θ -> 0 and ς -> 2η/g² <= m/2 as L -> ∞.
Let G(V') := {E ∈ W : (E,V') ∈ 𝒢}, a compact set. Fix E ∈ W. 𝒞 and z(E,V) depend only on V_x with 1 <= |x| <= L; M_L(E,·) and e^+(E,·) depend only on V_x with x >= L+1. So, by independence and Lemma G3(b) (for each fixed value z(E,V) >= 1),
   P( V ∈ 𝒞, (E,V) ∉ 𝒢^+ ) <= P(𝒞)( P(M_L(E,·) > T)+6Dβ ).
The same holds for 𝒢^-, because P is invariant under V -> V^R. With Fubini
   ∫_𝒞|W∖G(V')|dP <= P(𝒞)|W|(2m_W(T)+12Dβ) <= P(𝒞)|W|/4.
So 𝒞_1 := {V ∈ 𝒞 : |G(V')| >= |W|/2} satisfies P(𝒞_1) >= P(𝒞)/2, and P(𝒞) > 0 because P(|V_x-v_0| <= η) > 0. Let V ∈ 𝒞_1. By Lemma G5(b) the inverse of v : G(V') -> v(G(V')) is Lipschitz with constant 2, so |v(G(V'))| >= |W|/4 = r/2. By Lemma G5(c) v(G(V')) ⊂ [v_1-C_1r-2ς,v_1+C_1r+2ς] ⊂ J.
As |J∖𝒫| <= r/4, we get |v(G(V'))∩𝒫| >= r/4 > 0, and hence ∫_{v(G(V'))}π(v)dv > 0.
Put 𝒲_p := {V ∈ 𝒞 : V_0 = v(E,V') for some E ∈ G(V')}. It is compact: it is the image of the compact set 𝒢 under the continuous map (E,V') -> (v(E,V'),V'), intersected with Ω. V_0 has the density π and is independent of V' (and the conditions V ∈ 𝒞, V ∈ 𝒞_1 do not involve V_0), so by Fubini
   P(𝒲_p) >= ∫_{𝒞_1}( ∫_{v(G(V'))}π(v)dv )dP > 0.
Let V ∈ 𝒲_p, V_0 = v(E,V'). Then |V_x-v_0| <= η <= τ_p for 1 <= |x| <= L, where L >= 1/τ_p; |V_0-v_1| <= C_1r+2ς <= 2C_1r <= τ_p; ψ := ψ_E/||ψ_E|| is a normalised eigenfunction of H_V (Lemma G5(a)). Finally ||ψ_E-ζ_{κ_0}|| <= 2ς+τ_p/4 <= τ_p/2, and since ||ζ_{κ_0}|| >= 1,
||ψ-φ_0|| <= 2||ψ_E-ζ_{κ_0}||/||ζ_{κ_0}|| <= τ_p. ∎

## G.8 Conclusion

For y ∈ Z let (S_yV)_x := V_{x+y}. If ψ is an eigenfunction of H_{S_yV}, then x -> ψ(x-y) is an eigenfunction of H_V with the same eigenvalue. The shift is ergodic for P. By Birkhoff's theorem there is a set Ω_1 of full measure such that for all V ∈ Ω_1 and all integers p >= 1
   lim_{N->∞} (2N+1)^{-1}#{ |y| <= N : S_yV ∈ 𝒲_p } = P(𝒲_p) > 0,
and such that for V ∈ Ω_1 the operator H_V has pure point spectrum (its eigenvalues are always simple, by the Wronskian). Let V ∈ Ω_1 and S_yV ∈ 𝒲_p. By Prop. G6, Lemma G2 and translation, H_V has a normalised eigenfunction ψ such that |ψ| has its only maximum at y and
   4(p+1)Σ_xψ(x)^{2p}u(x)² <= Σ_xψ(x)^{2p+2} for all normalised eigenfunctions u ⊥ ψ of H_V.
As the eigenvalues are simple, ψ = ±ψ_j for exactly one mode j, and ψ_n ⊥ ψ_j for all n ≠ j. So j is p-dominant and x_j = y. Therefore the set of the centres of the p-dominant modes contains {y : S_yV ∈ 𝒲_p}, and its lower density is >= P(𝒲_p) > 0. This holds almost surely for all p >= 1 at the same time. ∎

Remarks. (1) The factor 4(p+1) can be replaced by any constant (Lemma G2 shows that the quotient of the two sides tends to 0). (2) The density depends on p: for a fixed mode j the inequality fails for all large p, because Σψ_j^{2p}ψ_n²/Σψ_j^{2p+2} tends to a positive limit for some n ≠ j. (3) The lower density is positive on each half-line, too (one-sided ergodic averages).
(4) The argument uses neither a localisation bound with polynomial factors nor a Wegner or Minami estimate; the usual "spectral averaging" is replaced by the exact identity in Lemma G5(b); in the limit E' -> E it says dv/dE = ||ψ_E||², the familiar first order perturbation formula dE/dV_0 = ψ(0)²/||ψ||² read backwards.

# Hostile rereading

Part F.
1. Are all uses of goodness found? BLIND.md was searched for "good", "θ", "1-θ", "Lemma 4.1", and §§2-8 were reread line by line: only (A1)-(A3) use it; all other occurrences are comments. The twist enters the proof only through the slope step of Lemma 6.1.
2. Is the weaker twist c_1⟨x_s⟩^{-(p+1)}η_s^{p-1} enough? It costs one factor ⟨x_s⟩^{p+1} in the measure, and k_s ≠ 0 forces |x_s| <= N_{ν+1}, so this is <= CN_ν^{p+1}, harmless against e^{-0.0322ρN_ν}. The Lipschitz errors of c^{(j)}, Q^{(j)} are smaller than the twist by the factor Cδ^{33p} (F.2).
3. Dominance is used only for n ∉ S (at most two such frequencies occur in e). For u ∈ S the sum of the couplings is exponentially small in |x_s| by lacunarity (F.3), without dominance.
4. The terms with β ≠ (p-1)e_s (p >= 2) are non-negative, contain a factor of another site of S and are exponentially small in |x_s|; so r_s may be dropped and the r_n are harmless.
5. R_0 depends on H (including the constant c of (P1)) and p only: the comparison C_pε_s <= (p/8)Q_{ss} contains neither λ nor δ. |x_s| >= |x_{s_1}| >= R_0 for all s ∈ S. λ enters only the smallness of δ.
6. The sign of λ^{-1}∂_s²Z is positive on all of Y, so the lower bound may be integrated along a segment.
7. The centre of a mode need not be unique; any maximum may be taken.

Part G.
1. Lemma G2: τ_p depends only on p, v_0, v_1, C_0. The potential is arbitrary outside |x| <= 1/τ_p, and the other mode u^k may run away to infinity; that is the case u = 0 and is allowed. All eigenvalues are <= 2+C_0 in modulus.
2. Order of the choices: τ_p, r, T, β, η, L. T and β do not depend on L (Lemma G3(a), translation invariance); η and L are chosen last. No circularity.
3. Independence: 𝒞 and z depend on V_x, 1 <= |x| <= L; M_L and e^+ on V_x, x >= L+1; in Lemma G3(b) b depends on V_x, x >= L+2, and V_{L+1} is integrated; the set G(V') does not depend on V_0, so V_0 can be integrated last.
4. Measurability: 𝒢, G(V'), v(G(V')), 𝒲_p are compact; |G(V')| is upper semicontinuous in V'.
5. The gluing is exact: for V_0 = v(E,V') the function ψ_E is an eigenfunction of H_V, not an approximate one (Lemma G5(a)); Lemma G5(b) needs ς <= 1/(16C_1), which holds by the choice in step 3.
6. Dominance must hold against ALL other modes. Lemma G2(b) covers every normalised eigenfunction orthogonal to ψ, near or far, and every other mode is orthogonal to ψ = ±ψ_j.
7. Birkhoff is applied to one set 𝒲_p of positive probability for each p, and a countable intersection over p is taken; the lower density is >= P(𝒲_p) > 0.
8. Only two density points of {π > 0} are used, so gaps in the support or an irregular density do no harm.

Numerical checks (they are not part of the proof; the small scripts are not reproduced here).
 F: the coefficients p and p(p+1) in (F.2) (that is c_β/(p+1)) and the exponents in F.2 were checked with a computer algebra program for p = 1,...,5.
 G, mechanism: ε = 1, 3000 sites, V uniform on [0,0.5], but V_x ∈ [0,0.002] for 1 <= |x| <= L and V_0 ∈ [0.498,0.5]. The mode close to φ_0 has its centre at 0, and the quotient 4(p+1)max_nΣψ_j^{2p}ψ_n²/Σψ_j^{2p+2} (p-dominant means <= 1) has over 5 samples the medians, for p = 1, 2, 3:
   L = 10: 3.46, 4.08, 4.62;   L = 40: 1.05, 1.19, 1.37;   L = 100: 0.46, 0.53, 0.60;   L = 200: 0.23, 0.26, 0.31;   L = 400: 0.12, 0.14, 0.16,  so it tends to 0 (about like 1/L), as Lemma G2 says.
 G, formulas: the identity in Lemma G5(b) holds to 10 digits, and ψ_E solves H_Vψ = Eψ for V_0 = v(E) with residual 4·10^{-16}. u(0) = s(L)(e_1z-e_2) and the bound of Lemma G4 were tested on 300 random samples: relative error 2·10^{-14}; the distance is always <= ς (at most 0.006ς).
 G, ordinary samples: V uniform on [0,D], ε = 1, 3000 sites, fraction of p-dominant modes for p = 1, 2, 3: D = 20: 0.40, 0.43, 0.39; D = 8: 0.09, 0.11, 0.08; D = 4: 0.009, 0.012, 0.006; D = 2: none found. This agrees with the statement: the density is positive but very small for weak disorder.

# VERDICT

Statement F: RECONSTRUCTED, for all p >= 1, with a = μ/(20000p); complete proof = BLIND.md with (A1)-(A3) replaced as in F.0-F.2. No gap known.
Statement G: RECONSTRUCTED, for all ε ≠ 0 and all p >= 1; complete proof in G.1-G.8. Quoted: positivity of the Lyapunov exponent for each fixed energy (Furstenberg), Oseledets' theorem, Lebesgue's density theorem, Birkhoff's ergodic theorem, almost sure pure point spectrum (from the statement). No gap known.
I saw only the statements; I did not open the repository, did not search the web, and used no git.

Time log (UTC, 22 December 2026, from `date -u`): 15:21 statements saved; until 15:33 Part F and G.0-G.3; 15:34 G.4-G.8 and numerical checks; 15:35-15:41 hostile rereading, corrections of notation, verdicts;
 final version 15:41.
