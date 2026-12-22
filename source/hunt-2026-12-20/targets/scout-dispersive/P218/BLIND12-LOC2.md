<!-- Blind reconstruction: P218, localization with explicit constants in every dimension (32 d^2 D_0 |eps| < 1); result: reconstructed with exactly the stated constants.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3ce22679-9a0c-5636-a766-c2e001d05bff) that saw only the statement (no hint; the constants were part of the statement; the agent had proved the case d = 1 before), not our proof; last part sent 19:07 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

FINAL REPORT, localization in Z^d at large disorder with explicit constants. Part 1 of 2.

VERDICT: RECONSTRUCTED, with exactly the stated constants q = 2d(8D_0|ε|)^{1/2} and C = max(1, D_0(2V_*+4d|ε|)) (the second entry is always >= 1, so the max is not needed). All of it is proved: every finite Λ of arbitrary shape, all d >= 1, laws that need not be identical, the same bound (same C, q) on l^2(Z^d), almost surely pure point spectrum and exponentially decaying eigenfunctions. No gap known. As a by-product: 8(2d-1)²D_0|ε| < 1 is already enough, and for d >= 2 even D_0|ε| <= c/(d log d) (Remarks (2), (3) in part 2).

The complete text of BLIND-LOC2.md follows: sections 0-5 here, sections 6-10 in part 2.

----- BLIND-LOC2.md, part 1 of 2 -----
# BLIND-LOC2: localization in Z^d at large disorder, explicit constants, laws that need not be identical

Statement saved: Tue Dec 22 07:02:06 PM UTC 2026

## 0. The statement, word for word

SETTING. d >= 1. V = (V_x), x in Z^d, independent real random variables; V_x has a density bounded by D_0, and |V_x| <= V_*; they need NOT be identically distributed. ε ≠ 0 real. For a finite set Λ in Z^d let H_Λ be the restriction of H = εΔ + V, (Δu)_x = Σ_{|y-x|_1=1} u_y, to l^2(Λ) with zero boundary conditions, and let ψ_n be its real normalized eigenfunctions (almost surely the spectrum is simple). |x| = |x|_1.

STATEMENT. Suppose 32 d^2 D_0 |ε| < 1. Then there are C, μ > 0 depending only on d, ε, D_0, V_* such that for EVERY finite set Λ in Z^d and all x, y in Λ
   E Σ_n |ψ_n(x)||ψ_n(y)| <= C e^{-μ|x-y|}.
More precisely this holds with e^{-μ} = q := 2d (8 D_0 |ε|)^{1/2} < 1 and C = max(1, D_0 (2V_* + 4d|ε|)). The same bound (same C, μ) holds for H on l^2(Z^d) and its eigenfunctions, and H has almost surely pure point spectrum with exponentially decaying eigenfunctions.

===========================================================================

## 1. Result, and could it be false?

The statement is true with exactly the stated constants. Checks made before the proof:
* Scaling (V,ε) -> (cV,cε): D_0 -> D_0/|c|, V_* -> |c|V_*. So D_0ε, D_0V_*, q, C and the condition are invariant, and eigenfunctions do not change. Consistent.
* V_*: the condition 32d²D_0|ε| < 1 (that is q < 1) does not contain V_*, and rightly so: the decay of the resolvent (Lemma 1) is uniform in all real energies and uses only the bound D_0. V_* enters only through the length 2V_*+4d|ε| of the interval that contains all eigenvalues, i.e. in C.
* C >= 1 is automatic: 1 = ∫g_x <= 2V_*D_0. So C = D_0(2V_*+4d|ε|), and the "max" is not needed.
* Different laws, arbitrary shape of Λ: the proof integrates one V_x at a time, uses only its density bound, and removes one site at a time. So any finite set Λ, connected or not, is allowed.
* d = 1: the condition is 32D_0|ε| < 1; no contradiction to BLIND-LOC.md (localization for all ε, with a worse rate).
Method: fractional moments (Aizenman and Molchanov) with the exponent 1/2, and averaging over one potential value with the energy as parameter. Everything is proved below.

## 2. Conventions

𝔼 is the expectation, E an energy. g_x is the density of V_x, 0 <= g_x <= D_0, g_x = 0 outside [-V_*,V_*]. β := (8D_0)^{1/2}, so q = 2dβ|ε|^{1/2} < 1. K := V_*+2d|ε|; ||H_Λ|| <= K for all Λ, since ||Δ_Λ|| <= 2d. "Neighbours" have distance 1. (a+b)^{1/2} <= a^{1/2}+b^{1/2} for a, b >= 0 is used without comment.
 (2.1)  ∫g_x(v)|v-a|^{-1/2}dv <= β  for every a ∈ R.
Proof. Let t := 1/(2D_0), h(v) := |v-a|^{-1/2}, g_0 := D_0 on |v-a| < t and 0 elsewhere. Then ∫g_0 = 1 = ∫g_x and (g_x-g_0)(h-t^{-1/2}) <= 0 everywhere, so ∫g_xh <= ∫g_0h = 4D_0t^{1/2} = (8D_0)^{1/2}. ∎ (For V_x uniform on an interval and a = its centre there is equality.)

## 3. Fractional moments of the resolvent

Let Λ be finite and E ∈ R. det(H_Λ-E) is a polynomial in (V_x)_{x∈Λ} with the leading term ΠV_x, so its zero set is a null set: for almost all V, E is not an eigenvalue of H_Λ, and G_Λ(x,y;E) := <δ_x,(H_Λ-E)^{-1}δ_y> is defined.
LEMMA 1. For every finite Λ, every E ∈ R and all x, y ∈ Λ:  𝔼|G_Λ(x,y;E)|^{1/2} <= βq^{|x-y|}.
Proof. Induction on the number of sites of Λ. Let Λ' := Λ∖{x} and let N_x be the set of the neighbours of x in Λ' (at most 2d). For almost all V, E is neither an eigenvalue of H_Λ nor of H_{Λ'}, and inversion of the block matrix (the block {x} and the block Λ') gives
 (3.1)  G_Λ(x,x;E) = 1/(V_x-Γ(E)),     Γ(E) := E+ε²Σ_{w,w'∈N_x}G_{Λ'}(w,w';E),
 (3.2)  G_Λ(x,y;E) = -εG_Λ(x,x;E)Σ_{w∈N_x}G_{Λ'}(w,y;E)  for y ∈ Λ'.
Γ(E) and the sum in (3.2) depend only on V' := (V_z)_{z∈Λ'} and are independent of V_x. If y = x, (3.1) and (2.1) (integration over V_x) give the bound β. If y ≠ x, integrate first over V_x and use (2.1), then the induction hypothesis for Λ', |w-y| >= |x-y|-1 and q < 1:
   𝔼|G_Λ(x,y;E)|^{1/2} <= β|ε|^{1/2}Σ_{w∈N_x}𝔼|G_{Λ'}(w,y;E)|^{1/2} <= β|ε|^{1/2}·2d·βq^{|x-y|-1} = βq^{|x-y|}.
(For Λ = {x} only the first case occurs; this is the start of the induction. If N_x is empty, the sums are 0.) ∎

## 4. Averaging over one potential value

Let Λ be finite, x ≠ y in Λ, and Λ', N_x, V', Γ as in §3. Put
   R(E) := -εΣ_{w∈N_x}G_{Λ'}(w,y;E),     P_Λ(x,y) := Σ_n|ψ_n(x)|^{3/2}|ψ_n(y)|^{1/2}   (ψ_n: any orthonormal basis of eigenfunctions of H_Λ).
LEMMA 2. For every V' and with V_x = v:  ∫g_x(v)P_Λ(x,y)dv = ∫g_x(Γ(E))|R(E)|^{1/2}dE.
Proof. V' is fixed, σ' is the finite spectrum of H_{Λ'}, b := ε1_{N_x} ∈ ℓ²(Λ'), H(v) := H_Λ with V_x = v. For ψ = (ψ(x),ψ'), ψ' ∈ ℓ²(Λ'), the equation H(v)ψ = Eψ says
 (4.1)  (v-E)ψ(x)+<b,ψ'> = 0,     ψ(x)b+(H_{Λ'}-E)ψ' = 0.
Let E ∉ σ'. By (4.1) E is an eigenvalue of H(v) if and only if v = E+<b,(H_{Λ'}-E)^{-1}b> = Γ(E). Then it is simple, ψ' = -ψ(x)(H_{Λ'}-E)^{-1}b, so ψ(y) = R(E)ψ(x), and ψ(x)^{-2} = 1+||(H_{Λ'}-E)^{-1}b||² = Γ'(E) for ||ψ|| = 1. Hence |ψ(x)|^{3/2}|ψ(y)|^{1/2} = ψ(x)²|R(E)|^{1/2} = |R(E)|^{1/2}/Γ'(E).
Let E ∈ σ'. For each such E there is at most one v such that H(v) has an eigenfunction ψ for E with ψ(x) ≠ 0: if H(v_i)ψ_i = Eψ_i (i = 1,2), then 0 = <ψ_1,H(v_2)ψ_2>-<H(v_1)ψ_1,ψ_2> = (v_2-v_1)ψ_1(x)ψ_2(x). So, except for finitely many v, all eigenfunctions of H(v) with eigenvalues in σ' vanish at x and contribute 0 to P_Λ(x,y). Therefore P_Λ(x,y) = Σ_{E∉σ', Γ(E)=v}|R(E)|^{1/2}/Γ'(E) for almost all v. On each component of R∖σ' the function Γ is smooth with Γ' >= 1. The substitution v = Γ(E) on each component gives the Lemma. ∎

## 5. Finite sets

For finite Λ the spectrum of H_Λ is simple for almost all V: the discriminant of the polynomial det(H_Λ-E) in E is a polynomial in V, and it is not 0 for V_x = tc_x with different numbers c_x and large t. On the open set where the spectrum is simple, |ψ_n(x)| is continuous in V; so P_Λ(x,y) and Σ_n|ψ_n(x)||ψ_n(y)| are measurable.
THEOREM (a). For every finite Λ and all x, y ∈ Λ:  𝔼Σ_n|ψ_n(x)||ψ_n(y)| <= Cq^{|x-y|},  C = D_0(2V_*+4d|ε|).
Proof. x = y: Σ_nψ_n(x)² = 1 <= C. Let x ≠ y. If g_x(Γ(E)) ≠ 0, then |Γ(E)| <= V_*, and E is an eigenvalue of H(v) with v = Γ(E), so |E| <= K (almost surely |V_z| <= V_* for z ∈ Λ'). By Lemma 2, g_x <= D_0, Fubini and Lemma 1 for Λ'
   𝔼P_Λ(x,y) <= D_0∫_{-K}^{K}𝔼|R(E)|^{1/2}dE <= D_0∫_{-K}^{K}|ε|^{1/2}Σ_{w∈N_x}𝔼|G_{Λ'}(w,y;E)|^{1/2}dE <= D_0·2K·|ε|^{1/2}·2d·βq^{|x-y|-1} = 2KD_0q^{|x-y|} = Cq^{|x-y|}.
In the same way 𝔼P_Λ(y,x) <= Cq^{|x-y|}. Since |ψ_n(x)||ψ_n(y)| = (|ψ_n(x)|^{3/2}|ψ_n(y)|^{1/2})^{1/2}(|ψ_n(y)|^{3/2}|ψ_n(x)|^{1/2})^{1/2}, the Cauchy-Schwarz inequality, first for Σ_n, then for 𝔼, gives
   𝔼Σ_n|ψ_n(x)||ψ_n(y)| <= 𝔼(P_Λ(x,y)P_Λ(y,x))^{1/2} <= (𝔼P_Λ(x,y)·𝔼P_Λ(y,x))^{1/2} <= Cq^{|x-y|}. ∎
----- end of part 1 of 2 -----

FINAL REPORT, localization in Z^d at large disorder with explicit constants. Part 2 of 2 (sections 6-10; the verdict RECONSTRUCTED, with exactly the stated constants, is in part 1 and in section 10).

----- BLIND-LOC2.md, part 2 of 2 -----
## 6. The operator on ℓ²(Z^d)

6.1 Simplicity. CLAIM: almost surely all eigenvalues of H on ℓ²(Z^d) are simple. (For d >= 2 there is no Wronskian, so this needs a proof. The same proof works for finite Λ.)
Fix x and V' = (V_z)_{z≠x}, and let H(v) be H with V_x = v. Let 𝒮 be the set of all E such that H(v) has an eigenfunction ≠ 0 for E that vanishes at x. For a function with φ(x) = 0, H(v)φ does not depend on v; so 𝒮 does not depend on v, and it is countable (eigenvalues of one selfadjoint operator on a separable space).
For each E there is at most one v such that H(v) has an eigenfunction for E that does not vanish at x (the computation in the proof of Lemma 2). So, except for countably many v, no E ∈ 𝒮 has an eigenfunction with φ(x) ≠ 0. But an eigenvalue E of multiplicity >= 2 with an eigenfunction that does not vanish at x belongs to 𝒮. Hence:
 (6.1)  for fixed x, V' and all but countably many v: every eigenvalue of H(v) that has an eigenfunction with φ(x) ≠ 0 is simple.
Measurability: let P_E be the projection on the eigenspace of E, m_{xy}(E) := ||P_Eδ_x||²||P_Eδ_y||²-<δ_x,P_Eδ_y>² >= 0 and D_{xy} := Σ_Em_{xy}(E). By Wiener's theorem D_{xy} is the limit for T -> ∞ of T^{-1}∫_0^T(<δ_x,e^{-itH}δ_x>\overline{<δ_y,e^{-itH}δ_y>}-|<δ_x,e^{-itH}δ_y>|²)dt, so it is a measurable function of V. If dim P_E >= 2, then P_Eδ_x, P_Eδ_y are linearly independent for some x, y, i.e. m_{xy}(E) > 0. Conversely m_{xy}(E) > 0 implies dim P_E >= 2 and φ := P_Eδ_x has φ(x) = ||P_Eδ_x||² > 0. So by (6.1) for fixed V' D_{xy} = 0 for almost all v; by Fubini D_{xy} = 0 almost surely, for all (countably many) x, y. ∎

6.2 Correlator bound. ||H|| <= K. Let Λ_L := {|x| <= L}, H_L := H_{Λ_L} extended by 0 to ℓ²(Z^d). H_L -> H strongly (H_Lu = Hu for finitely supported u and large L; ||H_L|| <= K), hence f(H_L) -> f(H) strongly for polynomials, and for f ∈ C([-K,K]) by Weierstrass.
Let μ_{xy}(B) := <δ_x,1_B(H)δ_y> and Q(x,y) := |μ_{xy}|(R), the total variation. For f ∈ C([-K,K]), |f| <= 1, and x, y ∈ Λ_L: |<δ_x,f(H_L)δ_y>| = |Σ_nf(E_n)ψ_n(x)ψ_n(y)| <= Q_L(x,y) := Σ_n|ψ_n(x)||ψ_n(y)| (eigenfunctions of H_{Λ_L}). So |<δ_x,f(H)δ_y>| <= liminf_LQ_L(x,y).
The supremum over a countable dense set of such real f is Q(x,y) (Riesz); so Q is measurable, and by Fatou and Theorem (a)
 (6.2)  𝔼Q(x,y) <= liminf_L𝔼Q_L(x,y) <= Cq^{|x-y|}.
Moreover |<δ_x,f(H)δ_y>| <= Q(x,y) for all Borel functions |f| <= 1. Let ⟨y⟩ := 1+|y| and A := Σ_{x,y}⟨y⟩^{-d-1}q^{-|x-y|/2}Q(x,y). 𝔼A <= CΣ_y⟨y⟩^{-d-1}Σ_xq^{|x-y|/2} < ∞, so A < ∞ almost surely, and then
 (6.3)  Q(x,y) <= A⟨y⟩^{d+1}q^{|x-y|/2} for all x, y ∈ Z^d.

6.3 Pure point spectrum. Fix V with A < ∞. Let 𝒫 be the countable set of eigenvalues of H, P_c := 1_{R∖𝒫}(H). For all x, y the complex measure B -> <δ_x,1_B(H)P_cδ_y> has no atoms, so T^{-1}∫_0^T|<δ_x,e^{-itH}P_cδ_y>|²dt -> 0 (Wiener). Since e^{-itE}1_{R∖𝒫}(E) is a Borel function of modulus <= 1, |<δ_x,e^{-itH}P_cδ_y>| <= Q(x,y) for all t. So for every ℓ
   ||P_cδ_y||² = ||e^{-itH}P_cδ_y||² <= Σ_{|x|<=ℓ}|<δ_x,e^{-itH}P_cδ_y>|²+Σ_{|x|>ℓ}Q(x,y)².
Averaging over t ∈ [0,T] and T -> ∞ gives ||P_cδ_y||² <= Σ_{|x|>ℓ}Q(x,y)², which tends to 0 for ℓ -> ∞ by (6.3). So P_c = 0: almost surely H has pure point spectrum.

6.4 Eigenfunctions. Almost surely, by 6.1 and 6.3, H has an orthonormal basis of eigenfunctions φ_j (real, unique up to the sign) with different eigenvalues E_j. So μ_{xy} = Σ_jφ_j(x)φ_j(y)δ_{E_j}, Q(x,y) = Σ_j|φ_j(x)||φ_j(y)|, and (6.2) says
   𝔼Σ_j|φ_j(x)||φ_j(y)| <= Cq^{|x-y|}  for all x, y ∈ Z^d, with the same C, q.
If |φ_j| is maximal at y_j, then by (6.3) |φ_j(x)| <= A⟨y_j⟩^{d+1}|φ_j(y_j)|^{-1}q^{|x-y_j|/2} for all x. So almost surely all eigenfunctions decay exponentially. (Instead of q^{1/2} one gets every rate q^{1-η}, η > 0, with A depending on η.) ∎

## 7. Remarks (not needed for the statement)

(1) |x-y| may be replaced by the graph distance of x and y in Λ (it is not smaller): removing a site does not shorten paths. If x, y are in different components of Λ, the sum is 0 almost surely.
(2) Better constants. After the first step the site w ∈ N_x has lost its neighbour x, so only 2d-1 neighbours remain, and the same holds in all later steps. This gives 𝔼Σ_n|ψ_n(x)||ψ_n(y)| <= C·(2d/(2d-1))·q_1^{|x-y|} for x ≠ y with q_1 := (2d-1)(8D_0|ε|)^{1/2}, if q_1 < 1.
(3) Any exponent s ∈ (0,1) can be used instead of 1/2: (2.1) becomes ∫g_x|v-a|^{-s} <= (2D_0)^s/(1-s), q becomes q(s) := 2d(2D_0|ε|)^s/(1-s), P_Λ becomes Σ_n|ψ_n(x)|^{2-s}|ψ_n(y)|^s, and the bound is Cq(s)^{|x-y|} with the same C, whenever q(s) < 1. For s = 1/2 this is the statement;
 with 1-s = 1/log(1/(2D_0|ε|)) one gets q = 4de·D_0|ε|·log(1/(2D_0|ε|)) for small D_0|ε|, which is much smaller than const·(D_0|ε|)^{1/2}. So for d >= 2 a condition D_0|ε| <= c/(d·log d) with a small absolute constant c is enough, instead of 1/(32d²).

## 8. Hostile rereading

1. Every energy: Lemma 1 holds for every fixed real E, with a bound that does not depend on E. The null set of V depends on E; this is harmless, because Lemma 1 is only used under ∫dE (Fubini for functions >= 0; for fixed V' the functions Γ and R are defined for all E outside the finite set σ').
2. Every eigenfunction: Lemma 2 is an identity that contains, for almost every v, all eigenfunctions with ψ(x) ≠ 0; the others contribute 0. No eigenfunction and no energy is left out.
3. Uniformity in Λ: neither the number of sites nor the number of eigenvalues appears; the sum over n has become the integral dE over an interval of length 2K. At a boundary there are only fewer neighbours.
4. First moments of the resolvent are infinite; only the exponent 1/2 is used, and it appears by itself: |ψ(x)|^{3/2}|ψ(y)|^{1/2} = ψ(x)²|R|^{1/2}. The symmetrisation by Cauchy-Schwarz needs P_Λ(x,y) and P_Λ(y,x); Lemma 2 is applied once with the averaging over V_x, once over V_y.
5. Order of independence: Γ(E) and R(E) depend on V' only. In 𝔼P_Λ(x,y) first V_x is integrated (Lemma 2), then V' (Lemma 1 for Λ' = Λ∖{x}).
6. The power of q: one step from x to w costs |ε|^{1/2}·2d·β = q and is not lost: 𝔼|R(E)|^{1/2} <= q·q^{|x-y|-1}. So the exponent is |x-y| and not |x-y|-1, and the factor β of Lemma 1 is used up. This gives exactly C = 2KD_0.
7. Limits: L -> ∞ only by Fatou; T -> ∞ only in finite sums over |x| <= ℓ; no uniform integrability is needed. No ergodicity is used (not available for different laws).
8. Simplicity on Z^d is proved (6.1) and not assumed. It matters: for a multiple eigenvalue Σ_j|φ_j(x)||φ_j(y)| would depend on the choice of the basis and could be larger than Q(x,y).
9. d = 1, 2, ...: d enters only through the number 2d of neighbours, ||Δ|| <= 2d, and the convergence of lattice sums.

## 9. Numerical test (one core, less than 1 minute in total; not part of the proof)

(i) Lemma 2, irregular set of 10 sites in Z² (one of them isolated), V_x uniform on [-1,1], fixed V', x = (0,0): both sides computed separately for all y, ε = 0.3 and ε = 0.05. They agree up to 10^{-5}, e.g. ε = 0.3: 0.74251 / 0.74252, 0.75056 / 0.75056, 0.41263 / 0.41263; for the isolated site both are 0.
(ii) Lemma 1, 5×5 box, V_x uniform on [-1,1], D_0 = 1/2, ε = 0.9/64, so β = 2, q = 0.94868. Largest value of 𝔼|G(x,y;E)|^{1/2} for |x-y| = 0,1,2,3,4 (120000 samples, V_x integrated exactly):
   E = 0: 1.9995, 0.472, 0.142, 0.041, 0.013;     E = 0.7: 1.851, 0.404, 0.127, 0.036, 0.012;     bound βq^n: 2, 1.897, 1.800, 1.708, 1.620.
 (Plain Monte Carlo gave up to 2.04 at distance 0. This is noise: |G|^{1/2} has infinite variance. With V_x integrated exactly no single sample is above 2.000000. So (2.1) is sharp here.)
(iii) The statement: Λ = 12×12 box in Z² with random holes (120 sites), ε = 0.9/64, 1500 samples, largest value over all pairs with |x-y| = n of 𝔼Σ|ψ_n(x)||ψ_n(y)|:
   n = 1, 2, 3, 4, 6, 8;   V_x uniform on [-1,1]: 0.123, 0.026, 0.0051, 0.0014, 1.1·10^{-4}, 7.6·10^{-6};   bound Cq^n (C = 1.056): 1.00, 0.95, 0.90, 0.86, 0.77, 0.69;   bound of Remark (3) (q(s) = 0.652): 0.69, 0.45, 0.29, 0.19, 0.081, 0.035.
   Different laws, V_x uniform on [c_x-1,c_x+1] with c_x ∈ {-2,0,0.5,3} (C = 4.056): 0.102, 0.015, 0.0021, 5.3·10^{-4}, 8.5·10^{-7}, 6.2·10^{-10}.
 The bounds hold with a large margin. (The averages are heavy tailed; the very small values are only rough.)

## 10. Verdict

RECONSTRUCTED, completely and with exactly the stated constants: q = 2d(8D_0|ε|)^{1/2}, C = max(1,D_0(2V_*+4d|ε|)) = D_0(2V_*+4d|ε|), for every finite Λ ⊂ Z^d, all d >= 1, different laws, and for H on ℓ²(Z^d) with the same C and q; almost surely pure point spectrum, simple eigenvalues, exponentially decaying eigenfunctions.
No gap known. The method is the classical one of Aizenman and Molchanov, recalled from textbook knowledge and proved here completely; quoted are only standard facts of analysis (block inversion, Riesz, Fatou, Wiener's theorem). No repository, no web search, no git, no other agents.
Time (UTC, 22 December 2026): statement saved 19:02, proof written 19:03, numerical test and rereading until 19:06.
----- end of part 2 of 2 -----
