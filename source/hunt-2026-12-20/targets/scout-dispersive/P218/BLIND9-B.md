<!-- Blind reconstruction: P218, Theorem E (almost-periodic solutions, excited modes of density one, p = 1).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e6e18e3b-36a7-5eb2-b7fd-0da37c859fd1) that saw only the statement (no hint), not our proof; last part sent 17:26 UTC, 22 December 2026;
5 part(s), joined here without changes by the coordinator. No human has checked this text. -->

THEOREM E, FINAL RESULT (this replaces the interim state of 18:45 UTC). Verdicts: (i) RECONSTRUCTED; (ii)-(iv) RECONSTRUCTED; (v) RECONSTRUCTED (with 0.9ρ_n^{1/2} instead of ρ_n^{1/2}/2, C'' = 1, c' = c/3). The statement is true; I have a complete proof with c = 1/300, the only black box is (P5). No hint was needed. The full text of /tmp/blind/BLIND-E.md follows in 5 parts. PART 1 OF 5:

# BLIND-E.md

Task received: Tuesday 22 December 2026, 16:36 UTC. Statement saved: 16:40 UTC (before any work on it); compared afterwards by a script with the received message: identical. Final version: same day, 17:20 UTC.

## 0. The statement, word for word

SETTING. Z^d, d >= 1, (Δu)_x = Σ_{|y-x|_1=1} u_y; V = (V_x) independent real random variables, V_x has a density bounded by D_0, |V_x| <= V_*; H = εΔ + V on l^2(Z^d); λ in R, λ ≠ 0, and the CUBIC equation

 (1)  i du_x/dt = ε(Δu)_x + V_x u_x + λ |u_x|^2 u_x ,  x in Z^d.

|x| = |x|_1, |x|_∞ = max|x_i|, dist = distance with respect to |.|_1. T = R/2πZ; for an infinite set S, T^S is the infinite torus with the product topology.

RINGS. Let β in (0,1) and L = 2^i. R_m = 2^m L, Λ_m = {|x|_∞ <= R_m}, Λ_0 = empty, B_m = Λ_m \ Λ_{m-1} (m >= 1); this is a partition of Z^d. ℓ_m = R_m^{(1+β)/2}. H_{B_m} is the restriction of H to l^2(B_m) (zero boundary condition). 𝒩_m = {(m,i) : 1 <= i <= |B_m|}, 𝒩 = union of the 𝒩_m; for n = (m,i) let E_n be the i-th eigenvalue of H_{B_m} (increasing order) and ψ_n a real normalized eigenfunction, extended by 0. So (ψ_n) is an orthonormal basis of l^2(Z^d).

FACT (P5), which you may use as a black box (it is not part of the task). For every M >= 2 there are C, b, s > 0 (depending on M, d, D_0, V_*, ε) such that for every cube or cubic annulus Λ in Z^d (in particular Λ = B_m and Λ = B_{m-1} ∪ B_m), every c in R^j with j <= M and |c| >= 1, and every η > 0: P( |c_1E_{i_1}+...+c_jE_{i_j}| <= η for some j different eigenvalues of H_Λ ) <= C|Λ|^b η^s.

THEOREM E. There is ε_0 = ε_0(d,D_0,V_*) > 0 such that for 0 < |ε| <= ε_0, λ ≠ 0, every β in (0,1) and almost every V the following holds for all sufficiently large L = 2^i. There are sites x_n (n in 𝒩) with |ψ_n(x)| <= R_m^C e^{-4|x-x_n|} for n in 𝒩_m. Let S be the set of all n in 𝒩_m, m >= 1, with dist(x_n, Z^d \ B_m) > ℓ_m, and ρ_n^0 := exp(-cR_m^β) for n in S ∩ 𝒩_m, where c > 0 is an absolute constant (for example 1/300; another choice is fine, say which).

 (i) S has density one: #{n in S : |x_n|_∞ <= R} / #{x : |x|_∞ <= R} = 1 + O(R^{-(1-β)/2}) for R -> ∞.

 (ii) There is a set T_V in [1,2]^S of product Lebesgue measure >= 1 - L^{-1/2} such that for every τ in T_V, with ρ_n := τ_n ρ_n^0, there are ω in R^S and a continuous injective map U : T^S -> l^2(Z^d) with

 (iii) k·ω ≠ 0 for every finitely supported k in Z^S\{0}; |ω_n - E_n| <= (ρ_n^0)^{1/2};

 (iv) for every θ in T^S, u(t) = U(θ + tω) is a solution of (1) in C^1(R; l^2); it is Bohr almost periodic, and the closure of its orbit is U(T^S), homeomorphic to T^S;

 (v) |<ψ_n,u(t)>| >= ρ_n^{1/2}/2 for all t in R and all n in S; |U(θ)_x| <= C'' exp(-c'|x|_∞^β) for all x, θ, with an absolute constant c' > 0; sup_θ ||U(θ)|| -> 0 as L -> ∞.

(In words: for the cubic equation all eigenmodes, except those centred in thin shells of total density zero, are excited at the same time. There are no "bad sites".)

TASK (abridged only in this line; the four points are as received): (1) save the statement with the time; (2) first check whether it could be false; (3) prove it completely, or the strongest version possible, saying exactly what is missing; (4) reread as a hostile referee: which quantities depend on which part of V and of τ; the small divisor conditions and their measure when all modes of a ring are excited (k·E need not move when a single V_x moves); the shell modes at the boundary of two rings; the boundary terms; constants that must not depend on the step or on the number of modes; the limit; the limit equation. Verdict separately for (i), (ii)-(iv) and (v). Finish by 21:30 UTC, interim state at about 18:45 UTC. Report to the coordinator only.

## A. Verdicts and overview

**Verdicts.** (i): RECONSTRUCTED. (ii)-(iv): RECONSTRUCTED. (v): RECONSTRUCTED (with |<ψ_n,u(t)>| >= 0.9ρ_n^{1/2}, c' = c/3, C'' = 1). The statement is true. Constant used: c = 1/300 (the proof works for every fixed c ∈ (0,1]). Sections 1-10 are a complete proof, the only black box is (P5); section 11 is the hostile rereading.

**Could it be false?** The points where it could fail, and why it does not:
 1. Neither V nor τ alone removes the resonances. V alone: ∂_{V_x}(k·E) = Σ_nk_nψ_n(x)^2 can vanish for all x (two sites in exact resonance, k = (1,-1)). τ alone: the twist matrix of the cubic equation is A = 2G-diag(G), G_{nn'} = Σ_xψ_n(x)^2ψ_{n'}(x)^2, and it is singular for some V (two sites with mixing angle ϑ, sin^2(2ϑ) = 2/3: A(1,-1)^T = 0). But both cannot happen for the same k: with 𝖯 = (ψ_n(x)^2)_{n,x} we have G = 𝖯𝖯^T, so A k = 2𝖯(𝖯^Tk)-diag(G)k. If the V-derivative 𝖯^Tk is (almost) zero, then Ak = -diag(G)k ≠ 0. This identity is the heart of the proof (Lemma E7), it is special for the cubic equation, and it needs no "good sites". It is also valid when one or two unexcited modes are added to k.
 2. The τ-slope of k·ω is only of size |λ|ρ, so the small divisors γ must be much smaller than ρ, whereas the first-order terms of the perturbation are of size ρ. So these terms cannot be treated with γ. But each monomial in them contains boundedly many modes, all of ONE ring; here (P5) gives divisors >= R^{-C}, and a Birkhoff normal form of a high but fixed order 𝔪 = 𝔪(β) in each ring (Lemma E4) makes the perturbation smaller than any prescribed power of ρ before the other rings are touched.
 3. The actions are prescribed: ρ_{(m+1)} = ρ_{(m)}^{2^β}. So the gain which is necessary at each scale is fixed, for β close to 1 it is almost quadratic. 12 KAM steps per ring do it; γ is the same for all 12.
 4. Shell modes: at the interface of B_m and B_{m+1} the coupling is ε, not small. The unexcited modes near the interface are diagonalized again (Lemma E3), and since no excited mode is closer than ℓ_m >> R_m^β the errors exp(-ℓ_m) are smaller than all quantities exp(-CR_m^β).
 5. The number of frequencies in Λ_m is of order R_m^d: as in BLIND-D the strips |Im θ_n| < σcR_m^β give k the weight |k|_w = Σ_ncR_{m(n)}^β|k_n|, and #{k : |k|_w <= CR_m^βm^2} = exp(o(R_m^β)).
 6. S and the numbering depend on V: with the centres x_n chosen by a threshold rule, the number of possible sets S along a short V_x-interval is polynomial in R_m (2.3).

**Idea of the induction.** Stage m: the equation on the box Λ_m, with an almost invariant torus with the frequencies of S_1∪...∪S_m, and with diagonal normal form for ALL unexcited modes. Stage m -> m+1: (a) Birkhoff normal form in the ring B_{m+1} alone; (b) coupling of Λ_m and B_{m+1}, rotation of the interface modes; (c) 12 KAM steps. All transformations of ring m and stage m leave the modes near ∂Λ_m exactly unchanged (layers of width h_m ~ R_m^β << ℓ_m), so the next coupling is seen by the interface modes only, up to exp(-ℓ_m).

**Order of the proof.** E1 (probability of the linear conditions), E2, E3 (analytic dependence on V, interfaces), E4 (normal form in one ring), E5 (adding a ring), E6 (KAM steps), E7, E8 (resonances and their measure), section 8 (almost every V), 9 (limit: (ii)-(v)), 10 (density: (i)).

**Order of the choices.** d,D_0,V_* -> C_1, C_2, ε_0; then ε, β, λ, c = 1/300; then b = 2^β, a, 𝔪, M (numbers depending on β only); then the constants of (P5) for this M; then C_6, C_8, C_7, C_9; then L >= L_*. Everything else is given by formulas. S and x_n depend on V and L, not on τ, λ.

## 1. Quotations and conventions

Quoted from BLIND.md: 
 - section 1: x~y, H_A, the bilinear pairing a·b = Σa_xb_x, norms, M^T, 𝔼, P.
 - Lemmas 1 and 2, with the decay rate 5 instead of 2. The proofs are unchanged: in Lemma 1 the rate κ enters only through the condition 2dC_1|ε|^{1/2} <= e^{-κ} (induction step: |ε|^{1/2}C_1·2d·C_1e^{-κ(|x-y|-1)} <= C_1e^{-κ|x-y|}), and Lemma 2 takes its rate from Lemma 1, with the same C_2. So: if 2dC_1|ε|^{1/2} <= e^{-5}, then for all finite A ⊂ Z^d
 (1.1) 𝔼Q_A(x,y) <= C_2e^{-5|x-y|},  Q_A(x,y) = Σ_a|ψ_a(x)||ψ_a(y)| (ψ_a = orthonormal real eigenvectors of H_A), and |f(H_A)(x,y)| <= sup_{spec H_A}|f|·Q_A(x,y).
 - section 4: vector field of G: θ' = G_I, I' = -G_θ, z' = -iG_{z̄}, z̄' = iG_z; {G,F} = G_θ·F_I-G_I·F_θ-iG_z·F_{z̄}+iG_{z̄}·F_z; "real", "gauge invariant", "canonical"; the canonical maps (α) z = Sζ, z̄ = Sζ̄ with S^TS = SS^T = 1 (S may be complex), (β) q = (ρ+I)^{1/2}e^{-iθ}, q̄ = (ρ+I)^{1/2}e^{iθ}, (γ) Hamiltonian flows; equation (1) is u' = -i∂_{ū}𝓗, 𝓗(u,ū) = (Hu)·ū+(λ/2)Σ_x(u_xū_x)^2.
Quoted from BLIND-D.md: 
 - (1.1) there: (1.2) if f is analytic on {|p-p^0|_∞ < R} with values in a Banach space, |f| <= F, then |f(p)-f(p^0)| <= 2F|p-p^0|_∞/R. The number of variables does not appear.
The arguments of BLIND-D.md, sections 6 and 9, are written again for the present domains.

**ε_0** := the largest number <= 1 with 2dC_1ε_0^{1/2} <= e^{-5}. It depends on d, D_0, V_* only. From now on 0 < |ε| <= ε_0.

**Constants.** c = 1/300, b := 2^β ∈ (1,2), a := 3b/(b-1) (so a > 6), 𝔪 := ⌈15a⌉, M := 2𝔪+2. "C" = constants >= 1 depending on d, D_0, V_*, ε, β, λ, c and on the constants of (P5) for this M; they never depend on m, L, V, τ or on the number of modes; C may change from line to line; C_6,...,C_9 are fixed. A factor R_m^C is called polynomial. L is a power of 2, L >= L_*, where L_* depends on the same quantities as C.
p = (V,τ) denotes a parameter, |p|_∞ = max of all |V_x|, |τ_n|; for p^0 real, 𝔓(p^0,ϰ) := {p complex : |p-p^0|_∞ < ϰ}. For n = (m,i) ∈ 𝒩_m we write m(n) = m. |B_m| <= (3R_m)^d, |Λ_m| <= (3R_m)^d.

[END OF PART 1 OF 5]

BLIND-E.md, PART 2 OF 5:

## 2. The linear operator: rings, centres, interfaces

**2.1 The condition (𝓛_m)** on V restricted to B_{m-1} ∪ B_m (to B_1 for m = 1). Let g_m := R_m^{-C_6}.
 (𝓛1) Q_{B_m}(x,y) <= R_m^{2d+4}e^{-5|x-y|} for all x,y ∈ B_m;
 (𝓛2) |Σ_{n∈𝒩_m}c_nE_n| >= g_m for all c ∈ Z^{𝒩_m}\{0} with Σ|c_n| <= M;
 (𝓛3) (only for m >= 2) any two eigenvalues of H_{B_{m-1}∪B_m} have a distance >= g_m.

**Lemma E1.** If C_6 is large and L >= L_*, then P((𝓛_m) fails) <= R_m^{-3} for all m >= 1.
Proof. (𝓛1): by (1.1) and Chebyshev the probability of failure is <= |B_m|^2C_2R_m^{-2d-4} <= CR_m^{-4}. (𝓛2): the non-zero entries of c form a vector of Z^j, j <= M, of length >= 1; there are at most M(2M+1)^M such vectors, and for each one (P5) with η = g_m gives a probability <= CR_m^Cg_m^s, with exponents not depending on C_6. (𝓛3): (P5) with (1,-1) and Λ = B_{m-1}∪B_m, a cube (m = 2) or a cubic annulus. Now choose C_6 large. ∎

**2.2 Centres.** Let V satisfy (𝓛_m). Put w_m := |B_m|^2+1, υ_m := |B_m|^{-1/2}/(16w_m), and thresholds ϑ_t := |B_m|^{-1/2}(1/2+t/(4w_m)), t = 1,...,w_m. Their spacing is 4υ_m, so each of the |B_m|^2 numbers |ψ_n(x)| (n ∈ 𝒩_m, x ∈ B_m) has distance <= υ_m to at most one ϑ_t. Let t(V) be the smallest t such that no |ψ_n(x)| has distance <= υ_m to ϑ_t, and let x_n = x_n(V) be the first site x ∈ B_m (in a fixed order of Z^d) with |ψ_n(x)| >= ϑ_{t(V)}. It exists because max_x|ψ_n(x)| >= |B_m|^{-1/2} >= ϑ_t. Since |ψ_n(x)||ψ_n(x_n)| <= Q_{B_m}(x,x_n) and |ψ_n(x_n)| >= |B_m|^{-1/2}/2, (𝓛1) gives
 (2.1) |ψ_n(x)| <= R_m^Ce^{-5|x-x_n|} (n ∈ 𝒩_m, C = 3d+5).
This is the bound claimed in the theorem. We write 𝔡_m = 𝔡_m(V) := (x_n)_{n∈𝒩_m} for the centre data; they are a Borel function of V|_{B_m}.
 (2.2) If V, V' satisfy (𝓛_m), t(V) = t(V') and ||ψ_n(V)(x)|-|ψ_n(V')(x)|| < υ_m for all n, x, then 𝔡_m(V) = 𝔡_m(V'). [For each (n,x) both numbers are on the same side of ϑ_t.]

**Lemma E2 (analytic continuation in V).** Let C_8 be large. Let V^0 ∈ R^{B_m} satisfy (𝓛_m), with centres x_n. For V ∈ C^{B_m}, |V-V^0|_∞ < R_m^{-C_8}, there are analytic E_n(V) ∈ C, ψ_n(V) ∈ C^{B_m} (n ∈ 𝒩_m) with
 (i) H_{B_m}(V)ψ_n = E_nψ_n, ψ_n·ψ_{n'} = δ_{nn'}; for real V, E_n(V) is the i-th eigenvalue (n = (m,i)) and ψ_n(V) is real and normalized;
 (ii) ∂_{V_x}E_n = ψ_n(x)^2, |E_n(V)-E_n(V^0)| <= 2|V-V^0|_∞;
 (iii) |ψ_n(V)(x)| <= R_m^Ce^{-2|x-x_n|}; the matrix 𝒲_m(V) with the columns ψ_n satisfies 𝒲_m^T𝒲_m = 𝒲_m𝒲_m^T = 1, ||𝒲_m|| <= 2, ||𝒲_m(V)-𝒲_m(V^0)|| <= R_m^C|V-V^0|_∞, ||∂_{V_x}𝒲_m|| <= R_m^C (the last one for |V-V^0|_∞ < R_m^{-C_8}/2).
Proof. By (𝓛2) (with E_n-E_{n'}) the eigenvalues of H^0 := H_{B_m}(V^0) have distances >= g_m. On the circle |E-E_n(V^0)| = g_m/4 we have ||(E-H^0)^{-1}|| <= 4/g_m and, by (1.1) and (𝓛1), |(E-H^0)^{-1}(x,y)| <= (4/g_m)R_m^{2d+4}e^{-5|x-y|}. So in the operator norm and in the submultiplicative norm |||K||| := sup_xΣ_ye^{2|x-y|}|K(x,y)| the resolvent is <= R_m^C there; diag(V-V^0) has both norms <= R_m^{-C_8}; if C_8 is large, the Neumann series gives the same bounds (with 2R_m^C) for (E-H_{B_m}(V))^{-1}. The Riesz projection P_n(V) is analytic, of rank one, P_n^T = P_n, ||P_n(V)-P_n(V^0)|| <= R_m^C|V-V^0|_∞, |||P_n(V)||| <= R_m^C, P_nP_{n'} = 0 for n ≠ n'. Put χ := ψ_n(V^0)·P_n(V)ψ_n(V^0) (|χ-1| <= 1/10) and ψ_n(V) := χ^{-1/2}P_n(V)ψ_n(V^0), E_n := ψ_n·H_{B_m}(V)ψ_n. As P_n^T = P_n = P_n^2, ψ_n·ψ_n = 1, and (i) follows (the discs around different E_n(V^0) are disjoint and ordered). Differentiation of E_n = ψ_n·Hψ_n and ψ_n·∂ψ_n = 0 give ∂_{V_x}E_n = ψ_n(x)^2, hence |E_n(V)-E_n(V^0)| <= sup||ψ_n||^2|V-V^0|_∞. (iii): |ψ_n(V)(x)| <= 2Σ_y|P_n(V)(x,y)|R_m^Ce^{-5|y-x_n|} <= R_m^C|||P_n(V)|||e^{-2|x-x_n|}; ||𝒲_m(V)-𝒲_m(V^0)|| <= Σ_n||ψ_n(V)-ψ_n(V^0)|| <= R_m^C|V-V^0|_∞ <= 1; Cauchy's estimate for the derivative. ∎

For real V the only freedom in ψ_n(V) is the sign.

**2.3 Regions in the ring B_m.** For n ∈ 𝒩_m let d_n^+ := dist(x_n,Z^d\Λ_m), d_n^- := dist(x_n,Λ_{m-1}) (:= ∞ for m = 1); so dist(x_n,Z^d\B_m) = min(d_n^+,d_n^-). Put
 S_m := {n ∈ 𝒩_m : min(d_n^+,d_n^-) > ℓ_m} (excited),  O_m^+ := {d_n^+ <= ℓ_m/2}, O_m^- := {d_n^- <= ℓ_m/2} (outer and inner shell modes, disjoint because R_m/2 > 2ℓ_m),  𝒟_m := 𝒩_m \ (S_m∪O_m^+∪O_m^-) (unexcited modes which do not touch an interface).
So S = ∪S_m. All these sets are functions of the centre data 𝔡_m.

**Lemma E3 (interfaces).** Let m >= 1, let V^0 ∈ R^{B_m∪B_{m+1}} satisfy (𝓛_m) and (𝓛_{m+1}), and 𝒥_m := O_m^+ ∪ O_{m+1}^-. For |V-V^0|_∞ < R_{m+1}^{-C_8} let 𝒲 := 𝒲_m⊕𝒲_{m+1}, M' := 𝒲^TH_{B_m∪B_{m+1}}(V)𝒲 (a symmetric matrix with index set 𝒩_m∪𝒩_{m+1}) and M_𝒥 := the 𝒥_m×𝒥_m-block of M'.
 (i) M' = diag(E_n)+εϖ, where ϖ_{nn'} = Σ_{x∈B_m,y∈B_{m+1},x~y}ψ_n(x)ψ_{n'}(y) for n ∈ 𝒩_m, n' ∈ 𝒩_{m+1} (symmetric, 0 inside one ring), and |ϖ_{nn'}| <= R_{m+1}^Ce^{-ℓ_m} unless both n,n' ∈ 𝒥_m.
 (ii) The eigenvalues of M_𝒥(V^0) and the numbers E_n(V^0), n ∈ (𝒩_m∪𝒩_{m+1})\𝒥_m, taken together, have mutual distances >= g_{m+1}/2.
 (iii) There are analytic μ_a^𝒥(V) (a ∈ 𝒥_m) and a matrix Ω_m(V) on C^{𝒥_m}, Ω_m^TΩ_m = 1, ||Ω_m|| <= 2, Ω_m^TM_𝒥Ω_m = diag(μ_a^𝒥), |μ_a^𝒥(V)-μ_a^𝒥(V^0)| <= 1. For real V Ω_m is real orthogonal, unique up to the signs of its columns, if the μ_a^𝒥 are numbered increasingly in a fixed order of 𝒥_m.
 (iv) Put φ^a := 𝒲(Ω_me_a) ∈ C^{B_m∪B_{m+1}} (e_a = unit vector). For real V and x ∈ B_m∪B_{m+1}: |∂_{V_x}μ_a^𝒥-φ^a(x)^2| <= R_{m+1}^Ce^{-ℓ_m} (for |V-V^0|_∞ < R_{m+1}^{-C_8}/2).
Proof. (i) If x ∈ B_m has a neighbour in B_{m+1}, then |x-x_n| >= d_n^+-1; so by Lemma E2(iii) |ψ_n(x)| <= R_m^Ce^{-2d_n^+} <= R_m^Ce^{-ℓ_m} for n ∈ 𝒩_m\O_m^+. If y ∈ B_{m+1} has a neighbour in B_m, then |y-x_n| >= d_n^--1, so |ψ_n(y)| <= R_{m+1}^Ce^{-ℓ_{m+1}} for n ∈ 𝒩_{m+1}\O_{m+1}^-. (ii) By (i) M'(V^0) differs from M_𝒥⊕diag(E_n)_{n∉𝒥_m} by a matrix of norm <= R_{m+1}^Ce^{-ℓ_m}, M'(V^0) has the eigenvalues of H_{B_m∪B_{m+1}}(V^0), and (𝓛3) for m+1 and Weyl's inequality give the claim. (iii) As in Lemma E2: ||M_𝒥(V)-M_𝒥(V^0)|| <= R_{m+1}^{C}|V-V^0|_∞, simple eigenvalues with gaps >= g_{m+1}/2, Riesz projections, C_8 large. (iv) Let v = Ω_me_a, extended by 0; it is real, v·v = 1, and ∂_{V_x}μ_a^𝒥 = v·(∂_{V_x}M')v. With Σ := 𝒲^T∂_{V_x}𝒲, which is antisymmetric, ∂_{V_x}M' = 𝒲^T|x><x|𝒲+M'Σ-ΣM', so ∂_{V_x}μ_a^𝒥 = (𝒲v)(x)^2+2(Σv)·(M'v). Here M'v = μ_a^𝒥v+w with w supported outside 𝒥_m, ||w|| <= R_{m+1}^Ce^{-ℓ_m} by (i); (Σv)·v = 0; and ||Σ|| <= R_{m+1}^C. ∎

For a ∈ 𝒟_m put φ^a := ψ_a.

## 3. Parameters (deterministic; none depends on V or τ)

X_m := cR_m^β, so X_{m+1} = bX_m. For k ∈ Z^{𝒩_1∪...∪𝒩_m}: |k|_w := Σ_nX_{m(n)}|k_n|. For m >= 1:
 ρ_{(m)} := e^{-X_m} (= ρ_n^0 for n ∈ S_m);  h_m := 6aX_{m+1} (truncation length of the eigenfunctions, layer width);
 γ_m := e^{-aX_m} (small divisors);  ϰ_0 := R_1^{-C_8}/2, ϰ_m := e^{-(a+1/4)X_m} (radii in parameter space);
 δ_m := 1/(1000m^2),  K_m := 4X_{m+1}/δ_m;  σ_{1,0} := 1/8, σ_{m,i} := σ_{m,0}-3iδ_m (0 <= i <= 12), σ_{m+1,0} := σ_{m,12}; since Σ_m36δ_m < 1/16, always 1/16 <= σ_{m,i} <= 1/8;
 η_m := e^{-(15/16)X_{m+1}};  r_{m,i} := η_m^ie^{-4aX_m};  μ_{m,i} := e^{-2aX_m-(7/8)iX_{m+1}}  (0 <= i <= 12).
Since a(1-1/b) = 3:
 (3.1) aX_{m+1} = aX_m+3X_{m+1},  aX_m = 3X_{m+1}/(b-1) > 3X_{m+1};  μ_{m,0}r_{m,0}^2 = e^{-10aX_m};
   r_{m+1,0} = e^{-(3/4)X_{m+1}}r_{m,12};  μ_{m,12}r_{m,12}^2 = e^{-3X_{m+1}}μ_{m+1,0}r_{m+1,0}^2.
[r_{m+1,0} = e^{-4aX_m-12X_{m+1}}, r_{m,12} = e^{-4aX_m-(45/4)X_{m+1}}; μ_{m+1,0}r_{m+1,0}^2 = e^{-10aX_m-30X_{m+1}}, μ_{m,12}r_{m,12}^2 = e^{-10aX_m-(21/2+45/2)X_{m+1}}.]

**(3.2) Counting.** Let q := (d+1)/β. For u ∈ (0,1] and K >= 1, k running over the finitely supported vectors in Z^𝒩:
 Σ_ke^{-u|k|_w} = Π_{n∈𝒩}coth(uX_{m(n)}/2) <= exp(Cu^{-q}),  #{k : |k|_w <= K} <= exp(2CK^{q/(q+1)}).
Proof. y^qlog coth(y/2) is bounded on (0,∞), so the logarithm of the product is <= Cu^{-q}Σ_m|B_m|X_m^{-q} <= Cu^{-q}Σ_mR_m^dR_m^{-d-1}. The number is <= e^{uK}exp(Cu^{-q}); take u = K^{-1/(q+1)}. ∎

**(3.3) Sub-exponential factors.** If L >= L_*, then for all m >= 1 each of the following numbers is <= e^{X_m/1000}: every polynomial factor R_{m+1}^C which occurs below; |λ|, 1/|λ|, numerical constants; 1/δ_m, K_m, Θ_m := Σ_ke^{-δ_m|k|_w}, #{k : |k|_w <= K_m}. "By (3.3)" means: a product of at most ten such numbers is <= e^{X_m/100}. [X_m >= c(2L)^β2^{β(m-1)}, while log R_{m+1} = log L+(m+1)log 2, log Θ_m <= C(1000m^2)^q, and the logarithm of the last number is <= C(4000m^2X_{m+1})^{q/(q+1)}.] Moreover, because (1+β)/2 > β and β < 1:
 (3.4) R_{m+1}^Ce^{-ℓ_m} <= e^{-20aX_{m+1}},  2(𝔪+14)h_m <= ℓ_m/2,  8ℓ_m <= R_m,  ϰ_m <= min(ϰ_{m-1}/2, R_{m+1}^{-C_8}/2),  X_1 >= 16.

## 4. Birkhoff normal form in one ring

**4.1 The truncated nonlinearity.** Let V^0, V be as in Lemma E2. For n ∈ 𝒩_m let ψ̃_n(x) := ψ_n(x) if |x-x_n| <= h_m, and := 0 otherwise; by Lemma E2(iii) |ψ_n(x)-ψ̃_n(x)| <= R_m^Ce^{-2h_m}. For q,q̄ ∈ C^{𝒩_m} let ũ_x := Σ_nq_nψ̃_n(x), ũ̄_x := Σ_nq̄_nψ̃_n(x) (x ∈ B_m). Let
 B_m^∂ := {x ∈ B_m : dist(x,Z^d\B_m) <= ℓ_m-h_m},  Q_m^{in} := (λ/2)Σ_{x∈B_m\B_m^∂}(ũ_xũ̄_x)^2,  Q_m^∂ := (λ/2)Σ_{x∈B_m^∂}(ũ_xũ̄_x)^2,
 𝒞_j := {n ∈ 𝒩_m : min(d_n^+,d_n^-) > ℓ_m-2jh_m}, j = 0,1,2,...  (𝒞_0 = S_m).
Since dist is 1-Lipschitz:
 (4.1) if x ∈ B_m^∂ and |x-x_n| <= h_m, then n ∉ S_m; if x ∈ B_m\B_m^∂ and |x-x_n| <= h_m, then n ∈ 𝒞_1; if |x-x_n|, |x-x_{n'}| <= h_m and n ∈ 𝒞_j, then n' ∈ 𝒞_{j+1}.
So Q_m^∂ is a homogeneous polynomial of degree 4 in the variables of UNEXCITED modes only.

Δ(s) := {|q_n| < s, |q̄_n| < s for all n ∈ 𝒩_m}, J_n := q_nq̄_n.

**Lemma E4.** Let C_7 be large, ς_m := R_m^{-C_7}, V^0 as in Lemma E2, |V-V^0|_∞ < R_m^{-C_8}. There is a canonical analytic (also in V) map Φ_m^B: Δ(ς_m) -> Δ(2ς_m), real for real V, commuting with the gauge action, which neither changes nor involves the variables q_n,q̄_n with n ∉ 𝒞_𝔪, such that
 (4.2) (Σ_nE_nJ_n+Q_m^{in}+Q_m^∂)∘Φ_m^B = Σ_nE_nJ_n+Z_m(J)+Q_m^∂+W_m, where
 (i) Z_m = Σ_{i=2}^{𝔪+1}Z_{m,i}, Z_{m,i} is a homogeneous polynomial of degree i in (J_n)_{n∈𝒞_{𝔪+1}}, |Z_{m,i}| <= 1 if all |J_n| < ς_m^2, and Z_{m,2} = (λ/2)Σ_{n,n'}(2-δ_{nn'})G'_{nn'}J_nJ_{n'} with G'_{nn'} := Σ_{x∈B_m\B_m^∂}ψ̃_n(x)^2ψ̃_{n'}(x)^2;
 (ii) W_m depends only on q_n,q̄_n, n ∈ 𝒞_{𝔪+1}; |W_m| <= 1 on Δ(ς_m); its Taylor series at 0 has only terms of degree >= 2𝔪+4;
 (iii) |q_n∘Φ_m^B-q_n|, |q̄_n∘Φ_m^B-q̄_n| <= R_m^Cs^3 on Δ(s), s <= ς_m/2.
Proof. Write N_0 = ΣE_nJ_n; {N_0,q^αq̄^{α'}} = i(Σ_n(α_n-α'_n)E_n)q^αq̄^{α'}. Let ς^{(j)} := (2-(j-1)/𝔪)ς_m, j = 1,...,𝔪+1. Claim (j): there is a canonical map Φ^{(j)}: Δ(ς^{(j)}) -> Δ(2ς_m) with (N_0+Q_m^{in}+Q_m^∂)∘Φ^{(j)} = N_0+Σ_{i=2}^jZ_{m,i}(J)+Q_m^∂+W^{(j)}, where Z_{m,i} and W^{(j)} involve only modes in 𝒞_j, W^{(j)} has only terms of degree >= 2j+2, and |Z_{m,i}|, |W^{(j)}| <= R_m^Cς_m^4 on Δ(ς^{(j)}), with a constant C that depends on j but not on C_7.
 j = 1: Φ^{(1)} = id, W^{(1)} = Q_m^{in}, by (4.1). 
 j -> j+1 (1 <= j <= 𝔪): let g = Σg_{αα'}q^αq̄^{α'} be the part of degree 2j+2 of W^{(j)}; by gauge invariance |α| = |α'| = j+1; by Cauchy |g_{αα'}| <= (ς^{(j)})^{-2j-2}sup|W^{(j)}|. There are at most R_m^C monomials. Put G := Σ_{α≠α'}i g_{αα'}(Σ_n(α_n-α'_n)E_n)^{-1}q^αq̄^{α'}, so that {N_0,G}+g = [g] := Σ_αg_{αα}J^α. As Σ_n|α_n-α'_n| <= 2j+2 <= M, (𝓛2) and Lemma E2(ii) show that the denominators are >= g_m/2 in modulus. So on Δ(ς^{(j)}) |G|, |[g]| <= R_m^Csup|W^{(j)}| <= R_m^Cς_m^4, and after a loss of ς_m/(4𝔪) in the domain the derivatives of G are <= R_m^Cς_m^3 < ς_m/(4𝔪) (C_7 large). Hence the flow Φ_j^s of G, 0 <= s <= 1, maps Δ(ς^{(j+1)}) into Δ(ς^{(j)}-ς_m/(2𝔪)), and with Φ^{(j+1)} := Φ^{(j)}∘Φ_j^1, Z_{m,j+1} := [g],
  W^{(j+1)} = ∫_0^1(1-s){{N_0,G},G}∘Φ_j^sds+∫_0^1{Σ_{i<=j}Z_{m,i}+Q_m^∂+W^{(j)},G}∘Φ_j^sds+(W^{(j)}-g).
 A bracket with G raises the degree by 2j >= 2, N_0 has degree 2, Z_{m,i} and Q_m^∂ have degree >= 4, W^{(j)} degree >= 2j+2, all degrees are even: so W^{(j+1)} has only degrees >= 2j+4. By Cauchy |{A,G}| <= R_m^Cς_m^{-2}sup|A|sup|G|, so |W^{(j+1)}| <= R_m^Cς_m^4 with a new C. Locality: G involves modes of 𝒞_j only; Q_m^∂∘Φ_j^s-Q_m^∂ contains only sites x having some n ∈ 𝒞_j with |x-x_n| <= h_m, so only modes of 𝒞_{j+1} by (4.1). This proves claim (j+1).
 Take Φ_m^B := Φ^{(𝔪+1)}, W_m := W^{(𝔪+1)}, and C_7 so large that R_m^Cς_m^4 <= 1. [If |J_n| < ς_m^2, choose q_n = q̄_n = J_n^{1/2}.] Z_{m,2} is the part of Q_m^{in} with {n_1,n_3} = {n_2,n_4} in q_{n_1}q̄_{n_2}q_{n_3}q̄_{n_4}: coefficient 2G'_{nn'} for each ordered pair n ≠ n', and G'_{nn} for n = n'. (iii) On Δ(s) the derivatives of G are <= R_m^Cς_m^{4-2j-2}s^{2j+1} <= R_m^Cs^3. ∎

**4.2 Frequencies.** For n ∈ S_m let ρ_n = τ_nρ_{(m)}, and ρ_a := 0 for a ∈ 𝒩_m\S_m; τ is in the complex ϰ_0-neighbourhood of [1,2]^{𝒩_m}. Put ζ_n := ∂_{J_n}Z_m at J = ρ, n ∈ 𝒩_m, and G_{nn'} := Σ_{x}ψ_n(x)^2ψ_{n'}(x)^2. Then ζ_n = 0 for n ∉ 𝒞_{𝔪+1}, in particular for n ∈ O_m^±, and for V in the half polydisc |V-V^0|_∞ < R_m^{-C_8}/2, n ∈ 𝒩_m, n' ∈ S_m, x ∈ B_m:
 (4.3) |ζ_n|, |∂_{V_x}ζ_n| <= R_m^Cρ_{(m)},  |∂_{τ_{n'}}ζ_n-λρ_{(m)}(2-δ_{nn'})G_{nn'}| <= R_m^Cρ_{(m)}^2.
Proof. ∂_{J_n}Z_{m,i} is homogeneous of degree i-1 and bounded by R_m^C on |J| < ς_m^2/2; so at ρ it is <= R_m^Cρ_{(m)}^{i-1}, and its derivative in J_{n'} is <= R_m^Cρ_{(m)}^{i-2}; ∂_{τ_{n'}} = ρ_{(m)}∂_{J_{n'}}. For i = 2 use the formula in Lemma E4(i) and G'_{nn'} = Σ_xψ̃_n(x)^2ψ̃_{n'}(x)^2 (n' ∈ S_m, by (4.1)), so |G_{nn'}-G'_{nn'}| <= R_m^Ce^{-2h_m} <= ρ_{(m)}^2. The V-derivative: Cauchy. ∎

**4.3 Action-angle variables.** Let q_n = (ρ_n+I_n)^{1/2}e^{-iθ_n}, q̄_n = (ρ_n+I_n)^{1/2}e^{iθ_n} for n ∈ S_m, z_a := q_a, z̄_a := q̄_a for a ∈ 𝒩_m\S_m. If |Im θ_n| < X_m/8, |I_n| < r_{m,0}^2 (n ∈ S_m) and |z_a|,|z̄_a| < 3r_{m,0}, then
 (4.4) |q_n|,|q̄_n| <= (2.1e^{-X_m})^{1/2}e^{X_m/8} <= 2e^{-(3/8)X_m} < ς_m/2 for all n ∈ 𝒩_m, and
 (4.5) (Σ_nE_nJ_n+Q_m^{in}+Q_m^∂)∘Φ_m^B = const+Σ_{n∈S_m}(E_n+ζ_n)I_n+Σ_{a∈𝒩_m\S_m}(E_a+ζ_a)z_az̄_a+P_m^B,  |P_m^B| <= (1/5)μ_{m,0}r_{m,0}^2,
 where P_m^B-Q_m^∂ involves only modes of 𝒞_{𝔪+1}.
Proof. P_m^B = [Z_m(J)-Z_m(ρ)-Σ_nζ_n(J_n-ρ_n)]+Q_m^∂+W_m. As |J_n-ρ_n| < 9r_{m,0}^2 and the second derivatives of Z_m are <= R_m^C for |J| < ς_m^2/2, the first bracket is <= R_m^Cr_{m,0}^4; also |Q_m^∂| <= R_m^Cr_{m,0}^4, since Q_m^∂ has only unexcited modes; and R_m^Cr_{m,0}^2 = R_m^Ce^{-8aX_m} << μ_{m,0} = e^{-2aX_m}. By Schwarz' lemma (order of vanishing 2𝔪+4) and 2𝔪+4 >= 30a+4: |W_m| <= (2e^{-(3/8)X_m}/ς_m)^{2𝔪+4} <= R_m^Ce^{-(45/4)aX_m} <= e^{-11aX_m} << e^{-10aX_m} = μ_{m,0}r_{m,0}^2. ∎

[END OF PART 2 OF 5]

BLIND-E.md, PART 3 OF 5:

## 5. The induction

**5.1 Hamiltonians and modes.** For u,ū ∈ C^{Λ_m} (independent variables) and x ∈ B_m let ũ_x := Σ_{n∈𝒩_m}(ψ_n·u)ψ̃_n(x), ũ̄_x := Σ_{n∈𝒩_m}(ψ_n·ū)ψ̃_n(x), and
 𝓗_m := (H_{Λ_{m-1}}u)·ū+(λ/2)Σ_{x∈Λ_{m-1}}(u_xū_x)^2+(H_{B_m}u)·ū+εΣ_{x∈Λ_{m-1},y∈B_m,x~y}(u_xũ̄_y+ũ_yū_x)+(λ/2)Σ_{x∈B_m}(ũ_xũ̄_x)^2.
This is the Hamiltonian of (1) in the box Λ_m, but in the last two terms the field on B_m is computed with the truncated eigenfunctions ψ̃_n (for m = 1, where Λ_0 = ∅: 𝓗_1 = (H_{B_1}u)·ū+(λ/2)Σ_{x∈B_1}(ũ_xũ̄_x)^2). Hence, with 𝓗_0 := Err_0 := 0,
 (5.1) 𝓗_{m+1}(u,ū) = 𝓗_m+(H_{B_{m+1}}u)·ū+Q_{m+1}^{in}+Q_{m+1}^∂+εΣ_{x∈B_m,y∈B_{m+1},x~y}(u_xũ̄_y+ũ_yū_x)+Err_m,
  Err_m := εΣ_{x∈Λ_{m-1},y∈B_m,x~y}(u_x(ū_y-ũ̄_y)+(u_y-ũ_y)ū_x)+(λ/2)Σ_{x∈B_m}[(u_xū_x)^2-(ũ_xũ̄_x)^2].
Unexcited modes ("normal modes") of stage m: 𝒵_m := 𝒟_1∪...∪𝒟_m∪𝒥_1∪...∪𝒥_{m-1}∪O_m^+ (O_1^- = ∅); excited modes: S_{<=m} := S_1∪...∪S_m. Together these are |Λ_m| indices. Domains: for (θ,I,z,z̄), θ,I ∈ C^{S_{<=m}}, z,z̄ ∈ C^{𝒵_m},
 D_m(σ,r) := {|Im θ_n| < σX_{m(n)}, |I_n| < r^2 (n ∈ S_{<=m}), ||z|| < r, ||z̄|| < r}.
 𝒵_{m,i} := 𝒵_m \ {a ∈ 𝒩_m : d_a^+ <= ℓ_m-2(𝔪+1+i)h_m}, 0 <= i <= 12. By (3.4) 𝒵_{m,i}∩O_m^+ = ∅.
 Q_m^{∂+} := the part of Q_m^∂ with dist(x,Z^d\Λ_m) <= ℓ_m-h_m. It involves only the variables z_a, a ∈ 𝒩_m, d_a^+ <= ℓ_m.

**5.2 Good parameters.** p = (V,τ), τ ∈ [1,2]^𝒩, p|_m := (V|_{Λ_m}, (τ_n)_{m(n)<=m}).
 𝒢'_1 := {p|_1 : (𝓛_1)};  𝒢_m := {p|_m ∈ 𝒢'_m : (SD_m) holds at p|_m};  𝒢'_{m+1} := {p|_{m+1} : p|_m ∈ 𝒢_m, (𝓛_{m+1})}.
 (SD_m) (for the frequencies ω^{(m,0)}, μ^{(m,0)} of 𝒮(m,0) below, constructed with the base point p|_m and taken at p|_m): |k·ω^{(m,0)}+l·μ^{(m,0)}| >= γ_m for all k ∈ Z^{S_{<=m}} and l ∈ Z^{𝒵_m\O_m^+} with |k|_w <= K_m, Σ|l_a| <= 2, and either k ≠ 0, or k = 0 and l = e_a-e_b, a ≠ b.

**Inductive statement 𝒮(m,i)**, m >= 1, 0 <= i <= 12. Let p^0 ∈ 𝒢'_m if i = 0, p^0 ∈ 𝒢_m if i >= 1. Index sets and centres are those of p^0. Let 𝔓 := 𝔓(p^0,ϰ_{m-1}) if i = 0, 𝔓 := 𝔓(p^0,ϰ_m) if i >= 1. There is a map Ψ_{m,i}: D_m(σ_{m,i},r_{m,i})×𝔓 -> C^{Λ_m}×C^{Λ_m}, analytic, canonical for each p, commuting with the gauge action, mapping real points to real points for real p, such that
 (B1) 𝓗_m∘Ψ_{m,i} = const(p)+Σ_{n∈S_{<=m}}ω_n^{(m,i)}I_n+Σ_{a∈𝒵_m}μ_a^{(m,i)}z_az̄_a+P_{m,i};  ||u||,||ū|| <= Σ_{j<=m}e^{-X_j/3} (<= e^{-X_1/4}) for (u,ū) in the range of Ψ_{m,i};
 (B2) |P_{m,i}| <= μ_{m,i}r_{m,i}^2, and P_{m,i} = P_{m,i}^{in}+Q_m^{∂+}, where P_{m,i}^{in} depends only on θ,I and z_a,z̄_a with a ∈ 𝒵_{m,i};
 (B3) for a ∈ O_m^+ the ψ_a-component of the B_m-part of Ψ_{m,i} is z_a (z̄_a for ū), all other ψ_n-components (n ∈ 𝒩_m) are <= 1 in modulus; μ_a^{(m,i)} = E_a for a ∈ O_m^+;
 (B4) the frequencies are
   ω_n^{(m,i)} = E_n+ζ_n+Σ^*ν_n^{(j',i')} (n ∈ S_{<=m});  μ_a^{(m,i)} = E_a+ζ_a+Σ^*ν_a^{(j',i')} (a ∈ 𝒟_1∪...∪𝒟_m∪O_m^+);  μ_a^{(m,i)} = μ_a^𝒥+Σ^*ν_a^{(j',i')} (a ∈ 𝒥_1∪...∪𝒥_{m-1}),
   Σ^* over the pairs (j',i'), 0 <= i' <= 11, which come before (m,i) in the lexicographic order and for which n ∈ S_{<=j'}, resp. a ∈ 𝒵_{j'}. Here ν^{(j',i')} is analytic on 𝔓(p^0,ϰ_{j'}), depends only on p|_{j'}, is real for real p, and Σ_n|ν_n^{(j',i')}| <= μ_{j',i'}, |ν_a^{(j',i')}| <= μ_{j',i'};
 (B5) if two base points p^0, p^1 have the same centre data 𝔡_1,...,𝔡_m, then at every real p which belongs to both polydiscs the frequencies constructed from p^0 and from p^1 coincide.

**5.3 The new ring.** Let m >= 0 and p^0 ∈ 𝒢'_{m+1}; for m >= 1 suppose 𝒮(m,12). On 𝔓(p^0,ϰ_m), ϰ_m <= R_{m+1}^{-C_8}/2, Lemmas E2, E3, E4 apply to the ring B_{m+1} and to the interface 𝒥_m. Define T_{m+1}(θ,I,z,z̄) := (y',u'',ū'') as follows:
  - y' = (θ',I',z',z̄'): θ',I' = the components of θ,I in S_{<=m}; z'_a := z_a for a ∈ 𝒵_m\O_m^+; 
  - ((z'_a)_{a∈O_m^+},(w_a)_{a∈O_{m+1}^-}) := Ω_m(z_b)_{b∈𝒥_m}, and the same matrix Ω_m for z̄;
  - q ∈ C^{𝒩_{m+1}}: q_n = (ρ_n+I_n)^{1/2}e^{-iθ_n} for n ∈ S_{m+1}, q_a = z_a for a ∈ 𝒟_{m+1}∪O_{m+1}^+, q_a = w_a for a ∈ O_{m+1}^-; q̄ similarly (with e^{iθ_n}); q^♯ := Φ_{m+1}^B(q,q̄); u'' := 𝒲_{m+1}q^♯, ū'' := 𝒲_{m+1}q̄^♯ on B_{m+1}.
 Ψ_{m+1,0} := (Ψ_{m,12}×id)∘T_{m+1};  for m = 0 there is no y', and Ψ_{1,0} := T_1.

**Lemma E5.** 𝒮(m+1,0) holds.
Proof. Domain: σ_{m+1,0} = σ_{m,12}, r_{m+1,0} < r_{m,12}, ||z'|| <= 2||z|| < 2r_{m+1,0} < r_{m,12} by (3.1), so y' ∈ D_m(σ_{m,12},r_{m,12}); and |q_a| <= 2r_{m+1,0} for the unexcited modes of the ring, so 4.3 can be used. The map is canonical and commutes with the gauge action (examples (α),(β),(γ)). By (4.4), Lemma E4(iii) all |q_n^♯| <= 3e^{-(3/8)X_{m+1}}, so ||u''||,||ū''|| <= 2|𝒩_{m+1}|^{1/2}3e^{-(3/8)X_{m+1}} <= e^{-X_{m+1}/3}: this gives the bound in (B1).
 Insert Ψ_{m+1,0} in (5.1). The five parts are:
 (a) 𝓗_m∘Ψ_{m,12}(y') = const+ω^{(m,12)}·I'+Σ_{a∈𝒵_m}μ_a^{(m,12)}z'_az̄'_a+P_{m,12}(y').
 (b) (H_{B_{m+1}}u'')·ū''+Q_{m+1}^{in}+Q_{m+1}^∂ = (ΣE_nJ_n+Q_{m+1}^{in}+Q_{m+1}^∂)∘Φ_{m+1}^B(q), which is (4.5).
 (c) The hopping. Let x ∈ B_m, y ∈ B_{m+1}, x~y. By (B3) for (m,12) and the proof of Lemma E3(i), |u_x-Σ_{a∈O_m^+}z'_aψ_a(x)| <= R_m^Ce^{-ℓ_m}. And ũ_y = Σq_n^♯ψ̃_n(y) contains only n with |y-x_n| <= h_{m+1}, so d_n^- <= h_{m+1}+1 <= ℓ_{m+1}/2, n ∈ O_{m+1}^-, and q_n^♯ = w_n for these n (Lemma E4). So ũ_y = Σ_{b∈O_{m+1}^-}w_bψ̃_b(y), and with |ψ_b-ψ̃_b| <= R_{m+1}^Ce^{-2h_{m+1}}
   εΣ_{x~y}(u_xũ̄_y+ũ_yū_x) = εΣ_{a∈O_m^+,b∈O_{m+1}^-}ϖ_{ab}(z'_aw̄_b+w_bz̄'_a)+Hop_m,  |Hop_m| <= R_{m+1}^C(e^{-ℓ_m}+e^{-2h_{m+1}}) <= e^{-11aX_{m+1}}.
  Since μ_a^{(m,12)} = E_a for a ∈ O_m^+ and ζ_b = 0 for b ∈ O_{m+1}^-, the terms of (a), (b), (c) which are quadratic in v := ((z'_a)_{a∈O_m^+},(w_b)_{b∈O_{m+1}^-}) add up to (M_𝒥v)·v̄ = Σ_{a∈𝒥_m}μ_a^𝒥z_az̄_a, by v = Ω_mz, v̄ = Ω_mz̄ and Lemma E3.
 (d) |Err_m| <= R_m^Ce^{-2h_m} = R_m^Ce^{-12aX_{m+1}} <= e^{-11aX_{m+1}}, because all |ψ_n·u|, |u_x|, |ψ_n·ū|, |ū_x| are <= 1.
 So P_{m+1,0} = P_{m,12}(y')+P_{m+1}^B+Hop_m+Err_m. By (3.1), (4.5) and μ_{m+1,0}r_{m+1,0}^2 = e^{-10aX_{m+1}} it is <= (e^{-3X_{m+1}}+1/5+2e^{-aX_{m+1}})μ_{m+1,0}r_{m+1,0}^2 <= μ_{m+1,0}r_{m+1,0}^2.
 Locality: P_{m,12}(y') and Err_m involve θ',I',z' only, i.e. θ,I and z_a, a ∈ (𝒵_m\O_m^+)∪𝒥_m; Hop_m involves moreover w_b, b ∈ O_{m+1}^-; P_{m+1}^B-Q_{m+1}^∂ the modes of 𝒞_{𝔪+1} of the ring B_{m+1}; Q_{m+1}^∂-Q_{m+1}^{∂+} modes with d_a^- <= ℓ_{m+1}. All these are in S_{<=m+1}∪𝒵_{m+1,0}. This is (B2). (B3): neither the KAM steps nor Φ_{m+1}^B are involved in the modes of O_{m+1}^+, and ζ_a = 0 there. (B4) is (4.5) together with the formula in (c).
 (B5): let p be real. By Lemmas E2, E3 the numbers E_n(V) are the ordered eigenvalues, and ψ_n(V), Ω_m(V) are determined by V and by the centre data up to signs. If ψ_n is replaced by s_nψ_n, s_n = ±1, then the polynomials Q^{in}, Q^∂, G (section 4) are transformed by q_n -> s_nq_n, so Z_m(J) and ζ_n do not change. The same change of signs (θ_n -> θ_n+π for n ∈ S if s_n = -1; z_a -> s_az_a) transforms P_{m,i} and the generating functions of the KAM steps, because F is given by the explicit formula (6.3); the coefficients of I_n and z_az̄_a do not change. ∎

## 6. The KAM step (m,i) -> (m,i+1), 0 <= i <= 11

Let p^0 ∈ 𝒢_m and 𝒮(m,i) (for i = 0 restricted to 𝔓(p^0,ϰ_m) ⊂ 𝔓(p^0,ϰ_{m-1})). Write μ,r,σ,P,ω,μ_a for μ_{m,i}, r_{m,i}, σ_{m,i}, P_{m,i}, ω^{(m,i)}, μ_a^{(m,i)}, and δ,η,γ,K,Θ for δ_m,...,Θ_m; μ^+ := μ_{m,i+1} = e^{-(7/8)X_{m+1}}μ, r^+ := r_{m,i+1} = ηr, σ^+ := σ_{m,i+1} = σ-3δ. |·|_{σ,r} = sup over D_m(σ,r)×𝔓(p^0,ϰ_m).

**6.1 The small divisors on the whole polydisc, for all 12 steps.** For p ∈ 𝔓(p^0,ϰ_m), all (k,l) of (SD_m) and 0 <= i <= 11:
 (6.1) |k·ω^{(m,i)}(p)+l·μ^{(m,i)}(p)| >= γ_m/2.
Proof. First ω^{(m,0)}, μ^{(m,0)}: every term in (B4) changes between p^0 and p by at most R_m^Cϰ_m: E_n by 2ϰ_m (Lemma E2(ii)); ζ_n (bounded by 1, analytic for |V-V^0|_∞ < R_j^{-C_8}/2 and in the ϰ_0-neighbourhood of [1,2] in τ) and μ_a^𝒥 (Lemma E3(iii)) by (1.2), with radii >= R_m^{-C}; and the ν^{(j',i')}, j' < m, by (1.2) together by Σ2μ_{j',i'}ϰ_m/ϰ_{j'} <= 48Σ_{j'}e^{-(a-1/4)X_{j'}}ϰ_m <= ϰ_m. Since Σ|k_n| <= |k|_w/X_1 <= K_m, k·ω+l·μ changes by <= (K_m+2)R_m^Cϰ_m <= e^{X_m/100}e^{-X_m/4}γ_m <= γ_m/8. Secondly, the ν^{(m,i')}, i' < i, contribute at most (K_m+2)Σ_{i'}μ_{m,i'} <= (K_m+2)2e^{-2aX_m} <= γ_m/8. ∎
(No factor "number of modes" in this argument: (1.2) does not contain the number of variables, and Σ_n|ν_n| <= μ.)

**6.2 Low order part.** ζ -> P(θ,ζ^2I,ζz,ζz̄) = Σ_jζ^jP^{(j)} is analytic for |ζ| < 1, so |P^{(j)}|_{σ,r} <= μr^2. P^{low} := P^{(0)}+P^{(1)}+P^{(2)}, P^{high} := P-P^{low}, and by homogeneity
 (6.2) |P^{high}|_{σ,2ηr} <= Σ_{j>=3}(2η)^jμr^2 <= 16η^3μr^2.
P^{low} = a+α·I+f·z+f'·z̄+(Yz)·z+(Xz)·z̄+(Y'z̄)·z̄ with coefficients depending on θ and p, Y,Y' symmetric. Q_m^{∂+} is of degree 4 in z,z̄; so by (B2) f,f',X,Y,Y' live on 𝒵_{m,i}. By Cauchy (in all I_n together, in z, in z̄): |a| <= μr^2, Σ_n|α_n| <= μ, ||f||,||f'|| <= μr, ||X||,||Y||,||Y'|| <= μ for |Im θ_n| < σX_{m(n)}; the k-th Fourier coefficients obey the same bounds times e^{-σ|k|_w}. Gauge invariance: a_k,α_k,X_k ≠ 0 only if Σk_n = 0, f_k only if Σk_n = 1, f'_k: -1, Y_k: 2, Y'_k: -2. Let R := Σ_{|k|_w<=K}(P^{low})_ke^{ik·θ} and
 [R] := a_0+α_0·I+Σ_{a∈𝒵_{m,i}}X_0(a,a)z_az̄_a;  ν_n^{(m,i)} := (α_0)_n, ν_a^{(m,i)} := X_0(a,a) (:= 0 for a ∉ 𝒵_{m,i}).
So Σ_n|ν_n| <= μ, |ν_a| <= ||X_0|| <= μ: this is (B4) for the new pair (m,i). In particular ν_a = 0 for a ∈ O_m^+.

**6.3 Homological equation.** N := ω·I+Σμ_az_az̄_a. For a monomial w = e^{ik·θ}I^jz^αz̄^{α'} we have {N,w} = -i(k·ω+l·μ)w, l := α'-α. So
 (6.3) F := Σ' R_{k,j,α,α'}/(i(k·ω+l·μ))·e^{ik·θ}I^jz^αz̄^{α'} solves {N,F}+R = [R],
where Σ' runs over the monomials of R which are not in [R]: these have k ≠ 0, or k = 0 and l = e_b-e_a, a ≠ b (for k = 0 gauge invariance excludes f, f', Y, Y'). All divisors are >= γ/2 by (6.1). F is analytic in p, real for real p, gauge invariant, and depends only on θ,I,z_a,z̄_a, a ∈ 𝒵_{m,i}. The Hilbert-Schmidt norm of X_k is <= |𝒵_m|^{1/2}μe^{-σ|k|_w}, and it is multiplied by at most 2/γ (same for Y_k,Y'_k). Because N is diagonal, F has no tails outside 𝒵_{m,i} (nothing like 6.5 of BLIND-D is needed). Summation over k (seven terms, Σ_ke^{-δ|k|_w} = Θ):
 (6.4) |F|_{σ-δ,r} <= Γ_1μr^2,  Σ_n|F_{I_n}| <= Γ_1μ on D_m(σ-δ,r),  Γ_1 := 14γ^{-1}|𝒵_m|^{1/2}Θ.
By (3.3) and (3.1): Γ_1μ <= e^{X_m/100}e^{aX_m-2aX_m-(7/8)iX_{m+1}} <= e^{X_m/100-3X_{m+1}}, so 2Γ_1μ <= δη^2 (as η^2 = e^{-(15/8)X_{m+1}}).

**6.4 The flow.** On D_m(σ-2δ,r/2), by (6.4) and Cauchy (the strip in θ_n is reduced by δX_{m(n)} >= δ): |F_{θ_n}| <= Γ_1μr^2/δ, Σ_n|F_{I_n}| <= Γ_1μ, ||F_z||,||F_{z̄}|| <= 2Γ_1μr. So an orbit of F which starts in D_m(σ-3δ,ηr) changes in time <= 1 every θ_n by at most Γ_1μ <= δ, every I_n by at most Γ_1μr^2/δ <= η^2r^2, and z, z̄ by at most 2Γ_1μr <= ηr, as long as it is in D_m(σ-2δ,2ηr) ⊂ D_m(σ-2δ,r/2). Therefore the flow Φ^s, 0 <= s <= 1, maps D_m(σ^+,r^+) into D_m(σ-2δ,2r^+), and
 (6.5) |θ∘Φ^s-θ|_∞ <= η^2, |I∘Φ^s-I|_∞ <= η^2r^2, ||z∘Φ^s-z||, ||z̄∘Φ^s-z̄|| <= ηr.
Φ_{m,i} := Φ^1, Ψ_{m,i+1} := Ψ_{m,i}∘Φ_{m,i}. Φ^s neither changes nor involves z_a,z̄_a for a ∉ 𝒵_{m,i}, in particular for a ∈ O_m^+. This gives (B1) (the range does not increase) and (B3).

**6.5 The new perturbation.** N∘Φ = N+∫_0^1{N,F}∘Φ^sds and {N,F} = [R]-R give (N+P)∘Φ = N+[R]+P^+,
 P^+ = ∫_0^1([R]∘Φ^s-[R])ds+∫_0^1(R∘Φ-R∘Φ^s)ds+(P-R)∘Φ.
Let Γ_2 := 7|𝒵_m|^{1/2}Θ. Then |R|_{σ-δ,r} <= Γ_2μr^2, Σ_n|R_{I_n}| <= Γ_2μ, the same for [R]. By Cauchy on D_m(σ-2δ,r/2) (sup over n for the θ_n-derivatives, sum over n for the I_n-derivatives) |{R,F}| <= 2(Γ_2μr^2/δ)Γ_1μ+2(2Γ_2μr)(2Γ_1μr) <= 10δ^{-1}Γ_1Γ_2μ^2r^2, the same for [R]. And on D_m(σ-2δ,2r^+): |P^{low}-R| <= 7μr^2Σ_{|k|_w>K}e^{-2δ|k|_w} <= 7Θe^{-δK}μr^2. With (6.2):
 |P^+| <= (20δ^{-1}Γ_1Γ_2μ+7Θe^{-δK}+16η^3)μr^2.
We compare with μ^+(r^+)^2 = e^{-(7/8)X_{m+1}}η^2μr^2 = e^{-(11/4)X_{m+1}}μr^2. By (3.3) the three terms, divided by e^{-(11/4)X_{m+1}}μr^2, are at most
 e^{X_m/50-3X_{m+1}+(11/4)X_{m+1}},  e^{X_m/100-4X_{m+1}+(11/4)X_{m+1}},  16e^{-(45/16)X_{m+1}+(44/16)X_{m+1}} = 16e^{-X_{m+1}/16}.
Each is <= 1/3 for L >= L_*. So |P^+| <= μ^+(r^+)^2 on D_m(σ^+,r^+).
Locality (B2): P^+ = P∘Φ+(terms with N, F, R), and N∘Φ-N depends only on θ,I,z_a with a ∈ 𝒵_{m,i}. Q_m^{∂+}∘Φ-Q_m^{∂+} contains only those sites x for which |x-x_a| <= h_m for some a ∈ 𝒵_{m,i}∩𝒩_m; all other b with |x-x_b| <= h_m satisfy d_b^+ >= d_a^+-2h_m > ℓ_m-2(𝔪+1+i+1)h_m, i.e. b ∈ 𝒵_{m,i+1}. So P^+ = P_{m,i+1}^{in}+Q_m^{∂+} with P_{m,i+1}^{in} as in (B2). (B5): (6.3) shows that at a real p everything is determined by p, the centre data and the signs, and the signs do not influence α_0 and X_0(a,a). Hence:

**Lemma E6.** If p^0 ∈ 𝒢_m and 𝒮(m,0) holds, then 𝒮(m,i) holds for 0 <= i <= 12. ∎

With Lemma E5: 𝒮(m,i) holds for all m >= 1, 0 <= i <= 12, whenever p|_m ∈ 𝒢_m for all m.

[END OF PART 3 OF 5]

BLIND-E.md, PART 4 OF 5:

## 7. Resonances: the dichotomy, and the measure

Let m >= 1, p = (V,τ) real, p ∈ 𝒢'_m, all objects constructed with the base point p; f_{k,l} := k·ω^{(m,0)}+l·μ^{(m,0)} for (k,l) as in (SD_m); it is analytic on 𝔓(p,ϰ_{m-1}). Let κ := |k|_∞ = max|k_n| and κ_* := max(κ,1).

**7.1 Derivatives of the parts of f_{k,l} at p.** Let e be one of the coordinates V_x, x ∈ B_j, or τ_n, n ∈ S_j (j <= m); we call j the ring of e.
 (7.1) KAM corrections: ν^{(j',i')} depends on e only if j' >= j, so by Cauchy, Σ_n|∂_eν_n^{(j',i')}| <= μ_{j',i'}/ϰ_{j'}, |∂_eν_a^{(j',i')}| <= μ_{j',i'}/ϰ_{j'}, and their total contribution to ∂_ef_{k,l} is at most
   (κ+2)Σ_{j<=j'<m}Σ_{i'}μ_{j',i'}/ϰ_{j'} <= 3κ_*Σ_{j'>=j}2e^{-(a-1/4)X_{j'}} <= κ_*e^{-5X_j}  (a > 6; it is 0 for j = m).
 (7.2) e = V_x, x ∈ B_j: ∂_{V_x}E_n = ψ_n(x)^2 for n ∈ 𝒩_j, and = 0 for the other n; ∂_{V_x}μ_a^𝒥 = φ^a(x)^2+O(e^{-20aX_j}) for a ∈ 𝒥_{j-1}∪𝒥_j (Lemma E3(iv), (3.4)), = 0 for the other interfaces; Σ_{n∈𝒩_j}|∂_{V_x}ζ_n| <= R_j^Cρ_{(j)} by (4.3).
 (7.3) e = τ_{n'}, n' ∈ S_j: E_n and μ_a^𝒥 do not depend on τ; for n ∈ 𝒩_j: ∂_{τ_{n'}}ζ_n = λρ_{(j)}(2-δ_{nn'})G_{nn'}+O(R_j^Cρ_{(j)}^2), and 0 for the other n.

**Lemma E7 (dichotomy).** For L >= L_*, all m, p, k, l as above: if |f_{k,l}(p)| < γ_m, then at p
 |∂_{V_x}f_{k,l}| >= s_V := κ_*(3R_m)^{-d}/16 for some x ∈ Λ_m,  or  |∂_{τ_n}f_{k,l}| >= s_j := κ_*|λ|ρ_{(j)}(3R_j)^{-d}/2 for some j <= m, n ∈ S_j.
Proof. *Case k ≠ 0.* Choose n* with |k_{n*}| = κ, n* ∈ S_j, and put for x ∈ B_j
   y_x := Σ_{n∈S_j}k_nψ_n(x)^2+Σ_al_aφ^a(x)^2.
 By (7.1), (7.2): |∂_{V_x}f_{k,l}-y_x| <= κR_j^Cρ_{(j)} for x ∈ B_j [the modes n ∉ 𝒩_j, a ∉ 𝒟_j∪𝒥_{j-1}∪𝒥_j contribute only through (7.1)].
 By (7.1), (7.3): ∂_{τ_{n*}}f_{k,l} = λρ_{(j)}[Σ_{n∈S_j}(2-δ_{nn*})G_{nn*}k_n+Σ_{a∈𝒟_j}2G_{an*}l_a]+O(κR_j^Cρ_{(j)}^2).
 Now 2Σ_{n∈S_j}G_{nn*}k_n+2Σ_{a∈𝒟_j}G_{an*}l_a = 2Σ_{x∈B_j}ψ_{n*}(x)^2(y_x-Σ_{a∈𝒥_{j-1}∪𝒥_j}l_aφ^a(x)^2), and the interface modes do not see n*: on B_j φ^a is a combination, with coefficients of modulus <= 1, of ψ_b with b ∈ O_j^±, dist(x_b,Z^d\B_j) <= ℓ_j/2, whereas dist(x_{n*},Z^d\B_j) > ℓ_j; so |x_b-x_{n*}| >= ℓ_j/2 and by (2.1) Σ_xψ_{n*}(x)^2φ^a(x)^2 <= R_j^Ce^{-5ℓ_j} <= ρ_{(j)}. Hence
 (7.4) ∂_{τ_{n*}}f_{k,l} = λρ_{(j)}[2Σ_{x∈B_j}ψ_{n*}(x)^2y_x-k_{n*}G_{n*n*}]+O(κR_j^Cρ_{(j)}^2),  G_{n*n*} = Σ_xψ_{n*}(x)^4 >= |B_j|^{-1} >= (3R_j)^{-d}.
 If |y_x| >= κ(3R_j)^{-d}/8 for some x ∈ B_j, then |∂_{V_x}f_{k,l}| >= κ(3R_j)^{-d}/16 >= s_V. If not, then, as Σ_xψ_{n*}(x)^2 = 1, the bracket in (7.4) is >= κ(3R_j)^{-d}(1-1/4) in modulus, and |∂_{τ_{n*}}f_{k,l}| >= s_j.
 *Case k = 0*, l = e_a-e_b, a ≠ b in 𝒵_m\O_m^+ = 𝒟_1∪...∪𝒟_m∪𝒥_1∪...∪𝒥_{m-1}. Let M_a := E_a (a in some 𝒟_i), M_a := μ_a^𝒥 (a in some 𝒥_i).
 (α) a,b ∈ 𝒟_i∪𝒥_i∪𝒟_{i+1} for some i < m (put m' := i+1), or a,b ∈ 𝒟_1 and m = 1 (put m' := 1). Then |M_a-M_b| >= g_{m'}/2 by Lemma E3(ii), resp. by (𝓛2). With j := max(m'-1,1) the corrections ζ_a, ζ_b and Σ^*ν_a, Σ^*ν_b in (B4) are together <= R_{m'}^Cρ_{(j)}+4e^{-2aX_j} <= g_{m'}/4. So |f_{k,l}| >= g_{m'}/4 >= g_m/4 > γ_m by (3.3): this case does not occur.
 (β) Otherwise a ∈ 𝒟_i∪𝒥_i, b ∈ 𝒟_{i'}∪𝒥_{i'}, and either the supports of φ^a, φ^b (contained in unions of one or two rings) are disjoint, or {a,b} is of the type a ∈ 𝒥_i, b ∈ 𝒥_{i+1} (up to exchange). Let x be a point where φ^a(x)^2 is maximal, x ∈ B_j; φ^a(x)^2 >= (3R_m)^{-d}, moreover >= (3R_{j+1})^{-d}, because the support of φ^a is contained in Λ_{j+1}. In the disjoint case φ^b(x) = 0. In the other case φ^b(x) = 0 if x ∈ B_i; and if x ∈ B_{i+1}, then φ^a is there a combination of modes b' ∈ O_{i+1}^-, and φ^a(x)^2 >= (3R_{i+1})^{-d} forces |x-x_{b'}| <= Clog R_{i+1} for one of them by (2.1), so dist(x,Λ_i) <= ℓ_{i+1}; whereas φ^b is there a combination of modes b'' ∈ O_{i+1}^+, |x-x_{b''}| >= R_{i+1}/2-2ℓ_{i+1} >= ℓ_{i+1}, so φ^b(x)^2 <= R_{i+1}^Ce^{-ℓ_{i+1}}. With (7.1), (7.2): |∂_{V_x}f_{k,l}| >= φ^a(x)^2-φ^b(x)^2-R_j^Cρ_{(j)}-3e^{-5X_j} >= φ^a(x)^2/2 >= (3R_m)^{-d}/2 >= s_V. ∎

**Lemma E8 (measure).** Let ℬ_m := {p|_m : p|_m ∈ 𝒢'_m, (SD_m) fails}. If V is random as in the theorem and τ is independent of V with the uniform distribution on [1,2]^𝒩, then P(ℬ_m) <= e^{-X_m} (L >= L_*).
Proof. By Lemma E7 ℬ_m is the union of the sets ℬ_{k,l,e} := {p ∈ ℬ_m : |f_{k,l}(p)| < γ_m, |∂_ef_{k,l}(p)| >= s_e}, where e runs over the coordinates V_x (x ∈ Λ_m, s_e = s_V) and τ_n (n ∈ 𝒩_j, j <= m; the condition includes n ∈ S_j(V); s_e = s_j). Number of triples: <= #{k : |k|_w <= K_m} for the vectors k ∈ Z^{𝒩_1∪...∪𝒩_m}, times (2|Λ_m|+1)^2 for l, times 2|Λ_m|.
 Fix (k,l,e) and all coordinates of p except e; let j be the ring of e. The remaining coordinate runs over an interval of length <= 2V_*+1. Divide it into intervals T of length <= ϰ'_m := ϰ_{m-1}R_m^{-C_9}.
 (1) Few centre data. If e = τ_n, the centre data are constant on T. If e = V_x, x ∈ B_j, only 𝔡_j can vary. If p, p' ∈ T∩𝒢'_m have the same threshold number t(V|_{B_j}), then their centre data are equal by (2.2), because |ψ_n(V)(x)| and |ψ_n(V')(x)| differ by <= R_j^Cϰ'_m < υ_j by Lemma E2(iii), if C_9 is large. So T∩ℬ_{k,l,e} is the union of at most w_j = |B_j|^2+1 subsets Y with constant centre data. Fix one such Y ≠ ∅ and p^0 ∈ Y.
 (2) By (B5) f_{k,l}, constructed at the base point p ∈ Y, is equal to the value at p of f := f_{k,l} constructed at p^0; the same for ∂_ef_{k,l}(p) [the e-line near p is in both polydiscs and the statement (B5) holds at all its real points]. f is analytic on 𝔓(p^0,ϰ_{m-1}) ⊃ T.
 (3) On T |∂_e^2f| is bounded as follows. e = V_x: the terms E_n, ζ_n, μ_a^𝒥 give <= κ_*R_m^C by Cauchy (they are analytic in V in polydiscs of radius >= R_m^{-C}); e = τ_n, n ∈ S_j: the ζ_n give <= κ_*R_j^Cρ_{(j)}^2, because Z_{m,2} is quadratic and ∂_J^3Z = O(R^C). In both cases the ν^{(j',i')}, j <= j' < m, give <= (κ+2)Σ8μ_{j',i'}/ϰ_{j'}^2 <= κ_*Σ_{j<=j'<m}50e^{X_{j'}/2} <= κ_*e^{X_{m-1}} (0 if j = m). Since ϰ_{m-1}e^{X_{m-1}} <= e^{-5X_{m-1}} (m >= 2), multiplication by |T| <= ϰ'_m gives a variation of ∂_ef on T
   <= κ_*(R_m^{C-C_9}+e^{-5X_{m-1}}R_m^{-C_9}) <= s_V/2 for e = V_x,  <= κ_*(R_j^Cρ_{(j)}^2+1_{j<m}e^{-5X_{m-1}}) <= s_j/2 for e = τ_n.
  So |∂_ef| >= s_e/2 on T, with constant sign, and |{t ∈ T : |f| < γ_m}| <= 4γ_m/s_e.
 (4) Thus the e-section of ℬ_{k,l,e} has Lebesgue measure <= (1+(2V_*+1)/ϰ'_m)w_m4γ_m/s_e, and s_e >= |λ|ρ_{(m)}(3R_m)^{-d}/16·min(1,1/|λ|). V_x has a density <= D_0 and is independent of the other coordinates; so by Fubini, summation over the triples and (3.3)
   P(ℬ_m) <= e^{X_m/100}γ_m/(ϰ_{m-1}ρ_{(m)}).
  For m >= 2 the exponent is X_m/100-aX_m+(a+1/4)X_{m-1}+X_m, and aX_m-aX_{m-1} = 3X_m by (3.1); so it is <= (1/100-3+1/4+1)X_m < -X_m. For m = 1: ϰ_0^{-1} = 2R_1^{C_8}, exponent <= (2/100-a+1)X_1 < -X_1. ∎

(Measurability: 𝔡_1,...,𝔡_m take finitely many values; on the set where they are fixed all objects are obtained from p by Borel operations: spectral projections of finite matrices, algebraic operations, solutions of ODEs with finitely many variables, Fourier integrals, inequalities.)

## 8. Probability

Fix L = 2^i >= L_*. Let (V,τ) be as in Lemma E8. By Lemmas E1 and E8
 (8.1) P((𝓛_m) fails for some m, or p|_m ∈ ℬ_m for some m) <= Σ_{m>=1}(R_m^{-3}+e^{-X_m}) <= L^{-2}.
If p = (V,τ) is not in this event, then p|_m ∈ 𝒢_m for all m, by induction: p|_1 ∈ 𝒢'_1; p|_m ∈ 𝒢'_m and p|_m ∉ ℬ_m give p|_m ∈ 𝒢_m; (𝓛_{m+1}) gives p|_{m+1} ∈ 𝒢'_{m+1}. We call such p GOOD (for L). Whether p is good depends on τ only through (τ_n)_{n∈S}, S = S(V), because τ_n with n ∉ S occurs nowhere.

**Almost every V.** By Markov's inequality P{V : Leb{τ ∈ [1,2]^𝒩 : (V,τ) not good} > L^{-1/2}} <= L^{-3/2}; this is summable over L = 2^i. By Borel-Cantelli, for almost every V there is L(V) such that for all L = 2^i >= L(V) the set {τ : (V,τ) good} has product measure >= 1-L^{-1/2}. In particular (𝓛_m) holds for all m for these V, L. Put
   T_V := {(τ_n)_{n∈S} : (V,τ) good} ⊂ [1,2]^S, product measure >= 1-L^{-1/2}.
From now on V, L and τ ∈ T_V are fixed, i.e. p is good; everything is taken at the base point p and at the parameter p. The signs of ψ_n and of the columns of Ω_m are chosen once and for all.

## 9. The limit for a good p

Write Ψ_m := Ψ_{m,12}, D_m := D_m(σ_{m,12},r_{m,12}), ω^{(m)} := ω^{(m,12)}. For θ ∈ T^S let 0_m(θ) := ((θ_n)_{n∈S_{<=m}},0,0,0) ∈ D_m, and U_m(θ) := the u-component of Ψ_m(0_m(θ)), extended by 0 to Z^d. Let Ξ_m: D_{m+1} -> D_m be the y'-component of T_{m+1}∘Φ_{m+1,0}∘Φ_{m+1,1}∘...∘Φ_{m+1,11}. By construction
 (9.1) Ψ_{m+1}(y)|_{Λ_m} = Ψ_m(Ξ_m(y)) for y ∈ D_{m+1}.
On real points all Ω_m, 𝒲_m are orthogonal matrices (p is real).

**9.1 Convergence.** Let y ∈ D_{m+1} have I = 0, z = z̄ = 0. By (6.5), applied to the 12 maps, starting with Φ_{m+1,11}, the point Φ_{m+1,0}∘...∘Φ_{m+1,11}(y) differs from y by at most 12η_{m+1}^2 in each θ_n, 2η_{m+1}^2r_{m+1,0}^2 in each I_n and 2η_{m+1}r_{m+1,0} in z, z̄. As ||Ω_m|| <= 2 and r_{m+1,0} <= r_{m,12}/4,
 (9.2) y' := Ξ_m(y) satisfies |θ'_n-θ_n| <= 12η_{m+1}^2,  |I'_n| <= 3η_{m+1}^2r_{m,12}^2,  ||z'||,||z̄'|| <= 2η_{m+1}r_{m,12}.
So for real θ the points 0_m(θ)+ζ(y'-0_m(θ)), y' = Ξ_m(0_{m+1}(θ)), lie in D_m for |ζ| < 1/(4η_{m+1}) (the strips have width >= X_1/16 >= 1). If G is analytic on D_m with values in a Banach space and |G| <= M, then by Schwarz' lemma
 (9.3) |G(Ξ_m(0_{m+1}(θ)))-G(0_m(θ))| <= 8η_{m+1}M.
With G = Ψ_m, (B1) and (9.1): ||(U_{m+1}-U_m)(θ)||_{l^2(Λ_m)} <= 8η_{m+1}. On B_{m+1}: U_{m+1} is 𝒲_{m+1}q^♯ and as in the proof of Lemma E5 its norm is <= e^{-X_{m+1}/3}. So U_m -> U uniformly on T^S, each U_m is a continuous function of finitely many θ_n; hence U: T^S -> l^2(Z^d) is continuous for the product topology, and by (B1)
 (9.4) sup_θ||U(θ)|| <= e^{-X_1/4} = exp(-(c/4)(2L)^β) -> 0 (L -> ∞).
Inner coordinates: for M > m let y_{m,M}(θ) := Ξ_m∘Ξ_{m+1}∘...∘Ξ_{M-1}(0_M(θ)) ∈ D_m. (9.3) at the level M, applied to the bounded analytic functions I, z, z̄, θ-(θ-component) of Ξ_m∘...∘Ξ_{M-1} (the last one is <= Σ_{j>=m}12η_{j+1}^2 <= 1 by (6.5), on all of D_M), and |θ'_n-θ_n| <= 12η_{M+1}^2 show |y_{m,M+1}(θ)-y_{m,M}(θ)|_∞ <= 9η_{M+1}. So y_{m,M}(θ) -> y_m(θ) =: (θ^{[m]},I^{[m]},z^{[m]},conj z^{[m]}) for M -> ∞, y_m(θ) = Ξ_m(y_{m+1}(θ)), and
 (9.5) U(θ)|_{Λ_m} = Ψ_m(y_m(θ)) for all m;  |θ_n^{[m]}-θ_n| <= 13η_{m+1}^2 (n ∈ S_{<=m});  y_m(θ) is a real point of D_m.
[y_{m,M}(θ), M > m, lies in the image of Ξ_m; ||z|| < 2r_{m+1,0} and |I_n| <= 4r_{m+1,0}^2 there, well inside D_m; so the limit is in D_m.]

**9.2 Injectivity.** On real points every map is injective: Φ_{m,i} and Φ_m^B are (compositions of) time-one maps of flows; in T_{m+1} the matrices Ω_m, 𝒲_{m+1} are invertible, and q_n with |q_n|^2 = ρ_n+I_n > 0 determines I_n and θ_n mod 2π. So Ψ_m is injective on the real points of D_m. If U(θ) = U(θ'), then by (9.5) y_m(θ) = y_m(θ') for every m, so dist(θ_n-θ'_n,2πZ) <= 26η_{m+1}^2 for all m >= m(n), i.e. θ = θ'. T^S is compact, so U is a homeomorphism onto U(T^S).

**9.3 Frequencies: (iii).** By (B4) the limits ω_n := lim_mω_n^{(m)} = E_n+ζ_n+Σ_{j'>=m(n)}Σ_{i'<=11}ν_n^{(j',i')} exist. With (4.3), for n ∈ S_j: |ω_n-E_n| <= R_j^Cρ_{(j)}+4e^{-2aX_j} <= ρ_{(j)}^{1/2} = (ρ_n^0)^{1/2}. Let 0 ≠ k ∈ Z^S be finitely supported. Choose m with supp k ⊂ S_{<=m}, |k|_w <= K_m. By (SD_m) with l = 0: |k·ω^{(m,0)}| >= γ_m, and |k·(ω-ω^{(m,0)})| <= K_mΣ_{j'>=m}Σ_{i'}μ_{j',i'} <= 4K_me^{-2aX_m} < γ_m. So k·ω ≠ 0.

**9.4 The equation.** Let ξ be the vector field of P_{m,12} at 0_m(θ), θ real. By (B2) and Cauchy: Σ_n|∂_{I_n}P_{m,12}| <= μ_{m,12}, |∂_{θ_n}P_{m,12}| <= μ_{m,12}r_{m,12}^2, ||∂_zP_{m,12}||, ||∂_{z̄}P_{m,12}|| <= μ_{m,12}r_{m,12}. So 0_m(θ)+ζξ ∈ D_m for |ζ| < 1/μ_{m,12}, and by Cauchy ||DΨ_m(0_m(θ))ξ|| <= μ_{m,12}. The vector field of 𝓗_m∘Ψ_m at 0_m(θ) is (ω^{(m)},0,0,0)+ξ, because z = z̄ = 0. As Ψ_m is canonical, on Λ_m
   ω^{(m)}·∂_θU_m = -i∂_{ū}𝓗_m(U_m,conj U_m)+O(μ_{m,12}).
 Compare with the full equation: 𝓗_m = (H_{Λ_m}u)·ū+(λ/2)Σ_{x∈Λ_m}(u_xū_x)^2-Err_m, and Err_m is a polynomial in the components of 𝒲_m^Tu|_{B_m}, u|_{Λ_{m-1}} and conjugates with coefficients of total size <= R_m^Ce^{-2h_m}; so its derivatives at (U_m,conj U_m) are <= e^{-X_m}. And HU_m-H_{Λ_m}U_m is supported outside Λ_m, with norm <= 2d||U_m|_{B_m}|| <= 2de^{-X_m/3}. Therefore, in l^2(Z^d), uniformly in θ,
 (9.6) ω^{(m)}·∂_θU_m = -i(HU_m+λ|U_m|^2U_m)+O(ϵ_m),  ϵ_m := μ_{m,12}+e^{-X_m}+2de^{-X_m/3} -> 0.
 Put ω_n^{(m)} := ω_n for n ∈ S\S_{<=m} and u_m(t) := U_m(θ+tω^{(m)}). Then u_m(t) = u_m(0)-i∫_0^t(Hu_m+λ|u_m|^2u_m)ds+O(ϵ_m|t|). For m -> ∞: ω_n^{(m)} -> ω_n for each n, so θ+tω^{(m)} -> θ+tω in T^S uniformly for |t| <= T_0; U is uniformly continuous and ||U_m-U||_∞ -> 0; hence u_m(t) -> u(t) := U(θ+tω) in l^2, uniformly for |t| <= T_0. u -> Hu+λ|u|^2u is Lipschitz on bounded sets of l^2(Z^d). So u(t) = u(0)-i∫_0^t(Hu+λ|u|^2u)ds with a continuous integrand: u ∈ C^1(R;l^2) and u solves (1).

**9.5 (iv).** t -> θ+tω is a translated continuous homomorphism from R into the compact group T^S and U is continuous, so u is Bohr almost periodic. By (iii) and Weyl's criterion (the characters of T^S are e^{ik·θ} with finitely supported k) the orbit {θ+tω} is dense in T^S; so the closure of {u(t)} is U(T^S), homeomorphic to T^S by 9.2.

**9.6 (v).** Let n ∈ S_j. By (9.5) with m = j, U(θ)|_{B_j} = 𝒲_jΦ_j^B(q), where q ∈ C^{𝒩_j} is built as in 5.3 from the real point y^♭ := Φ_{j,0}∘...∘Φ_{j,11}(y_j(θ)) ∈ D_j(σ_{j,0},r_{j,0}): |q_{n'}|^2 = ρ_{n'}+I_{n'}^♭, |I_{n'}^♭| < r_{j,0}^2 = e^{-8aX_j}, for n' ∈ S_j, and |q_a| < 2r_{j,0} for the other a ∈ 𝒩_j. So all |q_{n'}| <= s := (2.1ρ_{(j)})^{1/2}, and by Lemma E4(iii) |<ψ_n,U(θ)>-q_n| <= R_j^Cs^3 <= ρ_{(j)}^{5/4}. Hence for all θ
   |<ψ_n,U(θ)>| >= (ρ_n-e^{-8aX_j})^{1/2}-ρ_{(j)}^{5/4} >= 0.9ρ_n^{1/2}.
 This is the first claim of (v), with 0.9 instead of 1/2. For x ∈ B_j: |U(θ)_x| <= ||U(θ)|_{B_j}|| <= |𝒩_j|^{1/2}·2s <= R_j^Ce^{-X_j/2} <= e^{-X_j/3} = exp(-(c/3)R_j^β) <= exp(-(c/3)|x|_∞^β), because |x|_∞ <= R_j. So C'' = 1, c' = c/3 = 1/900. The last claim of (v) is (9.4). ∎

[END OF PART 4 OF 5]

BLIND-E.md, PART 5 OF 5 (last part; verdicts again at the end):

## 10. The density of S: (i)

Let V satisfy (𝓛_m) for all m. Fix m, put r_* := C'log R_m with C' so large that by (2.1) Σ_{x:|x-x_n|>r_*}ψ_n(x)^2 <= (3R_m)^{-d} for n ∈ 𝒩_m. Let A ⊂ B_m, A^* := {x ∈ B_m : dist(x,A) <= r_*}. Since (ψ_n)_{n∈𝒩_m} is an orthonormal basis of l^2(B_m),
 #{n ∈ 𝒩_m : x_n ∈ A} <= Σ_{n:x_n∈A}(Σ_{x∈A^*}ψ_n(x)^2+(3R_m)^{-d}) <= Σ_{x∈A^*}Σ_nψ_n(x)^2+1 = |A^*|+1.
 The same for B_m\A gives #{n ∈ 𝒩_m : x_n ∈ A} >= |B_m|-|(B_m\A)^*|-1. So
 (10.1) |#{n ∈ 𝒩_m : x_n ∈ A}-|A|| <= #{x ∈ B_m : dist(x,A) <= r_* and dist(x,B_m\A) <= r_*}+1.
 Let R_{m-1} < R <= R_m, m >= 2, B_R := {|x|_∞ <= R}. For the rings j < m all centres of 𝒩_j are in B_j, |𝒩_j| = |B_j|. (10.1) with A = B_R∩B_m: #{n ∈ 𝒩 : |x_n|_∞ <= R} = |B_R|+O(R_m^{d-1}log R_m).
 Not in S are those n ∈ 𝒩_j with dist(x_n,Z^d\B_j) <= ℓ_j, and then x_n ∈ A_j := {x ∈ B_j : |x|_∞ >= R_j+1-ℓ_j or |x|_∞ <= R_{j-1}+ℓ_j} [the |·|_1-distance of x to Z^d\Λ_j is R_j+1-|x|_∞, and the one to Λ_{j-1} is >= |x|_∞-R_{j-1}]. By (10.1) their number is <= |A_j|+O(R_j^{d-1}log R_j) <= CR_j^{d-1}ℓ_j = CR_j^{d-1+(1+β)/2}. The sum over j <= m is <= CR_m^{d-1+(1+β)/2}, a geometric series. As |B_R| >= R^d and R_m < 2R,
   #{n ∈ S : |x_n|_∞ <= R}/|B_R| = 1+O(R^{-1+(1+β)/2}+R^{-1}log R) = 1+O(R^{-(1-β)/2}). ∎
This holds for every L >= L_* for which all (𝓛_m) are true, so for a.e. V and all L >= L(V); the constant in O(·) is deterministic. Together with sections 8 and 9 Theorem E is proved. ∎

## 11. Rereading as a hostile referee

**11.1 Which quantity depends on which part of V and of τ.**
 - Deterministic: R_m, ℓ_m, h_m, X_m, ρ_{(m)}, g_m, ς_m, γ_m, ϰ_m, δ_m, K_m, σ_{m,i}, r_{m,i}, μ_{m,i}.
 - V on B_m only: E_n, ψ_n, x_n, ψ̃_n (n ∈ 𝒩_m), the sets S_m, O_m^±, 𝒟_m, 𝒞_j, the map Φ_m^B, Z_m, W_m. V on B_{m-1}∪B_m: (𝓛_m). V on B_m∪B_{m+1}: 𝒥_m, Ω_m, μ_a^𝒥. None of these depends on τ. ζ_n (n ∈ 𝒩_m): V on B_m and τ_{n'}, n' ∈ S_m.
 - P_{m,i}, F, ν^{(m,i)}, Φ_{m,i}, Ψ_{m,i}, (SD_m), 𝒢_m: V on Λ_m, τ on S_{<=m}. 𝒢'_{m+1} = 𝒢_m and (𝓛_{m+1}): no circularity, since (SD_m) is decided before V on B_{m+1} is looked at.
 - S and x_n depend on V, L, β; not on τ, λ, and not on the small divisors.
 - S depends on V discontinuously. Therefore: index sets belong to a base point p^0; all functions are analytic on full complex polydiscs around p^0, also at points p whose own sets S(V) are different. Lemma E8 compares only base points with equal centre data (B5), and by the threshold rule at most |B_j|^2+1 different centre data occur on a V_x-interval of length ϰ'_m. A maximum rule ("x_n = first maximum point") would not have this property: two nearly equal local maxima could exchange their order very often along the interval; the thresholds are the reason why only polynomially many classes occur.
 - The small divisors involve V and τ jointly. For a given V the exceptional τ-set is not described; "a.e. V, most τ" comes from Fubini (section 8).

**11.2 Small divisors when all modes of a ring are excited.**
 - k·E need not move with any V_x: if two sites x,y are in exact resonance and (almost) isolated from the others, ψ_{1,2} = (δ_x±δ_y)/2^{1/2}, then ψ_1(z)^2 = ψ_2(z)^2 for all z, and k = (1,-1) has 𝖯^Tk = 0. And the τ-derivative can vanish too (A singular, sin^2(2ϑ) = 2/3). Lemma E7 shows that both cannot happen for the same k. What is used: G = 𝖯𝖯^T, i.e. the nonlinearity is a sum over sites of the square of |u_x|^2, the factor 2 for n ≠ n' against 1 for n = n', and G_{nn} >= |B_j|^{-1}. The dichotomy is quantitative with polynomial constants, no hypothesis on V is needed for it.
 - n* must be a maximal component over ALL rings, not in one ring: the KAM corrections of the frequencies of all other rings also react to the parameters of the ring j of n*, but they are multiplied by |k_n| <= κ and are <= e^{-5X_j} in total, much smaller than the τ-slope κρ_{(j)} = κe^{-X_j}.
 - The unexcited modes in l: those of the ring j enter y_x and the τ-derivative in the same way (factor 2, a ≠ n*); the interface modes enter y_x only, but they are at distance >= ℓ_j/2 from n*, so (7.4) remains true.
 - Price: the slope is only ρ_{(m)}·R_m^{-C}, so P(ℬ_m) <= e^{X_m/100}γ_m/(ϰ_{m-1}ρ_{(m)}); this is why γ_m = ρ_{(m)}^a with a > 1+a/b, and why the terms of size ρ_{(m)}, ρ_{(m)}^2, ... have to be removed first with divisors R_m^{-C} (Lemma E4). The Birkhoff step uses (P5) only in one ring, for combinations with Σ|c_n| <= M = M(β).
 - One small divisor condition (SD_m) for all 12 steps: the frequencies change in these steps by at most 2μ_{m,0} = 2e^{-2aX_m}, and K_me^{-2aX_m} << γ_m.
 - Number of k: exp(o(X_m)) by (3.2), although there are ~R_m^d frequencies; this is due to the strips of width ~X_{m(n)}, which are paid for in (4.4) (3/8 instead of 1/2).
 - k = 0: differences μ_a-μ_b of unexcited modes. In neighbouring rings (P5) for B_i∪B_{i+1}; for modes without common ring, or in 𝒥_i and 𝒥_{i+1}, by moving V_x at a maximum of φ^a. A condition for sums μ_a+μ_b with k = 0 is not needed (gauge invariance).

**11.3 Shell modes.** Near ∂Λ_m the operator H_{B_m} is not a good approximation of H; O_m^+ and O_{m+1}^- are coupled by ε, which is not small compared to their gaps. They are not excited, and they are kept exactly untouched (not only approximately) by Φ_m^B and by the 12 KAM steps of the stage m: each step enlarges the set of involved modes by a layer of width 2h_m, and (𝔪+14)·2h_m <= ℓ_m/2. So at the transition the quadratic form of the interface is exactly M_𝒥 up to R_{m+1}^Ce^{-ℓ_m}, it is diagonalized by Ω_m, and the new numbers μ_a^𝒥 have gaps >= g_{m+1}/2 among themselves and to the neighbours (this uses (𝓛3), i.e. (P5) for B_m∪B_{m+1}). From then on they are treated like the other unexcited modes. For d = 1 the rings (m >= 2) have two components; nothing changes.

**11.4 Boundary terms.** (i) Tails of ψ_n in the hopping: e^{-ℓ_m}, and e^{-2h_{m+1}} for ψ_b-ψ̃_b (Lemma E5(c)). (ii) Tails of ψ_n in the nonlinearity, and in the hopping at the inner boundary of B_m: Err_m <= R_m^Ce^{-2h_m} = R_m^Ce^{-12aX_{m+1}}, added at the NEXT stage, whose target is μ_{m+1,0}r_{m+1,0}^2 = e^{-10aX_{m+1}}; this fixes h_m. At stage m itself the truncated ψ̃_n give the exact locality. (iii) Birkhoff remainder W_m: order 2𝔪+4, e^{-11aX_m}. (iv) |k|_w > K_m and degree >= 3 in a KAM step: 6.5. (v) Nothing of the nonlinearity is thrown away for ever: 𝓗_m is (1) on Λ_m minus Err_m, and Err_m comes back at stage m+1; so the limit solves (1) itself.

**11.5 Constants which must not depend on the step or on the number of modes.**
 - (1.2) does not see the number of variables; Σ_n|ν_n| <= μ (all I_n together); in {R,F} and in the flow the pairing is (sup_n|G_{θ_n}|)(Σ_n|F_{I_n}|). The number of modes enters only through |𝒵_m|^{1/2} (Hilbert-Schmidt norm), i.e. polynomially.
 - No product of norms over m occurs: ||Ω_m||, ||𝒲_m|| <= 2 are used once per stage, each map sends its domain into the domain of the preceding map, and the range of all Ψ_{m,i} is bounded by Σ_je^{-X_j/3}.
 - 𝔪, a, M depend on β only (𝔪 -> ∞ for β -> 0; for β -> 1 a -> 6). C depends on (P5) for this M, on ε, λ, β; L_* is deterministic. In each application of (3.3) at most eight factors occur.
 - Exponents that must be positive (all checked with exact fractions for five values of b): (4.5): (3/8)(2𝔪+4)-11a > 0 and 6a; Lemma E5: 3X_{m+1}, a, 2a; 6.5: 1/4, 5/4, 1/16; radii: r_{m+1,0}/r_{m,12} = e^{-(3/4)X_{m+1}}; (6.1): 1/4 and a; (7.1): a-1/4 > 5; Lemma E8: a-1-(a+1/4)/b-1/100 = 2-1/(4b)-1/100 > 1. The relation a(1-1/b) = 3 makes them consistent; b = 2^β < 2 is used in aX_m > 3X_{m+1}.
 - ε_0 depends on d,D_0,V_* only; it is used only for (1.1). β, λ, ε influence only L_* and C.

**11.6 The limit.** U_{m+1}-U_m is estimated by moving the argument of Ψ_m by the fraction 4η_{m+1} of its domain and by the sup norm of Ψ_m; no derivative bounds. The convergence is uniform on T^S and U_m depends on finitely many θ_n: continuity in the product topology. Injectivity uses the inner coordinates y_m(θ) and not the size of the amplitudes (which tend to 0). In (v) the lower bound is relative to ρ_n^{1/2}, uniformly in n: within one ring all ρ^0 are equal, Φ_j^B changes q_n by O(R_j^Cρ_{(j)}^{3/2}), and the later stages change I_n, z by at most r_{j,0}^2, r_{j,0} << ρ_{(j)}.
 ω_n^{(m)} -> ω_n for each n, with |ω_n-ω_n^{(m)}| <= 4e^{-2aX_{m+1}}; k·ω ≠ 0 follows from (SD_m) for one m = m(k).

**11.7 The limit equation.** (9.6) contains three errors: P_{m,12} (its vector field at 0_m(θ), measured with the domain), Err_m, and the missing hopping over ∂Λ_m; the last one is not small in m by locality of modes but because U_m is <= e^{-X_m/3} on B_m. The integrated equation passes to the limit in l^2, locally uniformly in t; u ∈ C^1 because the right side is a continuous function of t.

**11.8 Quantifiers.** L_* deterministic, L(V) random; the null set depends on (ε,λ,β). (𝓛_m) for all m has probability >= 1-L^{-3}, so (i) and the bound on ψ_n do not need τ. T_V is defined through τ|_S and measured in [1,2]^S; the auxiliary τ_n, n ∉ S, do not occur in any formula. (P5) is used in Lemma E1 only (for B_m and B_{m-1}∪B_m; for m = 2 the latter is the cube Λ_2).

**11.9 Compared with the statement.** Stronger: rate 5 instead of 4 for ψ_n; 0.9 instead of 1/2 in (v); C'' = 1, c' = c/3; every fixed c ∈ (0,1] is possible (c enters only in L_*). λ of either sign. What the proof does not give: the shell modes excited; β = 1 (then ℓ_m >> h_m is impossible with thin shells); a statement for every τ; other nonlinearities |u|^{2p}u (there the matrix of the leading twist is different, Lemma E7 would have to be replaced).

**11.10 Numerical checks (python, double precision; they test formulas, not the theorem).**
 (a) Frequency shifts of a cubic chain with 8 sites (ε = 0.3, all 8 modes excited, ρ ~ 10^{-4}): measured shifts and A·ρ, A = 2G-diag(G), agree with relative errors <= 1e-3.
 (b) Dichotomy for 20000 random orthogonal matrices (size 2-6) and integer k: max of the two ratios of Lemma E7 was always >= 1.29 (it has to be >= 1). The two degenerate cases of 11.2 were reproduced.
 (c) Lemma E3, d = 1, R_m = 60, ε = 0.08: coupling outside 𝒥 <= 3.3e-9 (inside 0.08); |∂_{V_x}μ_a^𝒥-φ^a(x)^2| <= 2e-9 for 672 pairs (finite differences).
 (d) (10.1), d = 1, 4001 sites: |#{n : |x_n| <= r}-(2r+1)| <= 1 for all tested r.
 (e) All relations between the exponents in section 3, 4.3, 6.5 and Lemma E8 with exact fractions, b = 1.001, 1.1, 1.5, 1.9, 1.999.

[END OF PART 5 OF 5 - END OF BLIND-E.md]

FINAL VERDICTS: (i) RECONSTRUCTED. (ii)-(iv) RECONSTRUCTED. (v) RECONSTRUCTED (stronger: 0.9ρ_n^{1/2} instead of ρ_n^{1/2}/2; C'' = 1; c' = c/3 = 1/900 with c = 1/300). Nothing is missing except the proof of (P5) itself, which was given as a black box. I worked without the repository, without web search and without git. If you find a point that you do not accept, tell me the number of the formula and I will answer it.
