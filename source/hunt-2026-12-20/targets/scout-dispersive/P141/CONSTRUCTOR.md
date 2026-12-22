# P141: equations of NLS type, of the form suggested by Bourgain, whose infinite-dimensional invariant tori fill a set of positive Gibbs measure

scout-dispersive, 22 December 2026. Status: complete proof below, NOT yet audited. The answer to the printed question is YES, in the class of equations that Bourgain names.
Method: a KAM iteration of standard type (finitely many modes in each step, as in Pöschel 1990), run on the space of all triples (multiplier, action, angle), and a short measure argument (Lemma 7) that passes from "many parameters" to "positive Gibbs measure" without any regularity of the tori in the parameters.

## 0. Question and result

Question (J. Bourgain, On nonlinear Schrödinger equations, Publ. Math. IHES S88 (1998), 11-21, p. 20, printed page read): "One of the applications of the present work we believe is to produce new examples of NLS in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure, hence failing ergodicity properties. Roughly, such examples may be produced considering an equation
 i u_t + Au + V * [(∂H/∂ū)(u * V)] = 0 (3.9)
with A a typical multiplier as in (3.2) and where V^(n) ≠ 0 decays very rapidly." Formula (3.2) there: A = Fourier multiplier with A_n ~ |n|² for n → ∞.

Notation. T = R/2πZ, d ≥ 1, T^d has the normalized measure dx; n ∈ Z^d, |n| = max_i |n_i|, <n> = 1+|n|; u = Σ u_n e^{in·x}, v_n = V^(n). T^{Z^d} has the product topology and the Haar probability measure dθ.

Assumptions.
(A) A is the multiplier λ_n = a_n + w_n σ_n. Here a_n ≥ 1 and w_n are fixed numbers, C_a^{-1}<n>² ≤ a_n ≤ C_a<n>², C_a^{-1}<n>^{-m} ≤ w_n ≤ 1 for some m ≥ 0, and σ = (σ_n) are independent, uniformly distributed in [0,1]. P = law of σ. (Example: a_n = 1+n_1²+...+n_d² and w_n = <n>^{-100}, a small smoothing random perturbation of 1-Δ; or w_n = 1.)
(V) v_n is real and |v_n| ≤ C_V exp(-c_V (log(2+|n|))^γ) for some γ > 2, c_V > 0. (This contains every V with |v_n| ≤ C e^{-c|n|^κ}, κ > 0. "v_n ≠ 0 for all n" is allowed and never used.)
(H) H(z,z̄) = Σ_{3≤a+b≤p} h_{ab} z^a z̄^b is a real-valued polynomial, H ≥ -C_H (for example H = |z|⁴/2, ∂H/∂z̄ = |z|²z).

With F(w) := ∫_{T^d} H(w,w̄)dx and 𝓗(u) := Σ λ_n|u_n|² + F(V*u), equation (3.9) is the Hamiltonian system
 (0.1) u̇_n = i ∂𝓗/∂ū_n = iλ_n u_n + i𝒩_n(u), 𝒩_n(u) = v_n [(∂_{z̄}H)(V*u)]^(n).
(v_n real is what makes (3.9) Hamiltonian.)
Gibbs measure: g_σ := ⊗_n (λ_n/π)e^{-λ_n|u_n|²}d²u_n, μ_σ := Z^{-1}e^{-F(V*u)}g_σ; formally μ_σ = Z^{-1}e^{-𝓗(u)}∏d²u_n. Fix s < 1-d/2. Then g_σ(H^s(T^d)) = 1, V*u is smooth for u ∈ H^s, e^{-F} ≤ e^{C_H}, and μ_σ and g_σ have the same null sets.
Other temperatures: with u = β^{-1/2}ũ the measure e^{-β𝓗} becomes the measure above for H_β(z) = βH(β^{-1/2}z), and the equation becomes (0.1) with H_β. H_β satisfies (H).

Definition. An infinite-dimensional Kronecker torus of a flow S_t on H^s is a set U(T^{Z^d}), where U: T^{Z^d} → H^s is continuous and injective and S_tU(θ) = U(θ+tΩ) for all t, θ, with rationally independent Ω = (Ω_n)_{n∈Z^d} (Σk_nΩ_n ≠ 0 for every integer vector k ≠ 0 with finite support). Such a set is compact and homeomorphic to T^{Z^d}, every orbit in it is dense in it, and t → S_tU(θ) is almost periodic with values in H^s.

THEOREM 1. Assume (A), (V), (H).
(o) For every σ, (0.1) has a unique global flow S_t on H^s; it is continuous and preserves μ_σ.
(a) For P-almost every σ there is a compact S_t-invariant set 𝒯_σ ⊂ H^s with μ_σ(𝒯_σ) > 0 which is a disjoint union of infinite-dimensional Kronecker tori.
(b) Replace H by H_ε(z) = H(εz) (that is, V by εV); or, if H ≥ 0, by H_ε(z) = ε^{-2}H(εz) (that is, take the original equation at inverse temperature β = ε^{-2}). For every η > 0 there is ε_0 > 0 such that for all 0 < ε ≤ ε_0, with P-probability at least 1-η, there is a set 𝒯_σ as in (a) with μ_σ(𝒯_σ) ≥ 1-η.
(c) The ergodic components of μ_σ restricted to 𝒯_σ are the tori with their Haar measures; so (S_t,μ_σ) is not ergodic. Let d = 1 and H = h(|z|²). Then (S_t,μ_σ) is not even ergodic on the level sets of the two classical integrals mass M and momentum P: there are invariant Borel sets A ⊂ 𝒯_σ that do not agree μ_σ-a.e. with any set 𝒯_σ ∩ {(M,P) ∈ B}, B ⊂ R² Borel (so A is not of the form {(M,P) ∈ B} either).
(d) If u(0) ∈ 𝒯_σ then ½|u_n(0)|² ≤ |u_n(t)|² ≤ 2|u_n(0)|² for all n ∈ Z^d and all t ∈ R; in (b) even (1-η)|u_n(0)|² ≤ |u_n(t)|² ≤ (1+η)|u_n(0)|².

Comments. Part (a) has no smallness assumption. The data on the tori are rough: H^{1-d/2} has Gibbs measure 0, so almost all of 𝒯_σ lies outside H^{1-d/2} (infinite energy); only V^, not u^, decays rapidly. The second statement in (c) is the one with content for d = 1: conservation of mass alone makes the Gibbs measure non-ergodic in a trivial way, and the natural question is about the level sets of M and P (see the introduction of Oh-Quastel, arXiv:1012.3432). In (c), M(u) = Σ|u_n|² and P(u) = lim_R Σ_{|n|≤R} n(|u_n|²-1/λ_n); both exist μ_σ-a.e. (independent terms, Σn²/λ_n² < ∞), and P is the usual momentum minus a constant if a_n = a_{-n}.

Plan. Section 1: (o). Sections 2-4: coordinates, weights, parameters. Section 5: the iteration. Section 6: most (λ,y) survive. Sections 7-9: the limit map, the measure of its image, the dynamics. Section 10: proof of the theorem.

## 1. The flow and the invariance of μ_σ

|w|_1 := Σ|w^(n)|. For w = V*u, |w|_1 ≤ C||u||_{H^s} because v_n decays faster than every power. G(w) := (∂_{z̄}H)(w,w̄) satisfies |G(w)|_1 ≤ C(1+|w|_1)^{p-1} and is locally Lipschitz in |·|_1. So 𝒩: H^s → H^s is locally Lipschitz, |𝒩_n(u)| ≤ C|v_n|(1+|V*u|_1)^{p-1}, and
 (1.1) u_n(t) = e^{iλ_nt}u_n(0) + i∫_0^t e^{iλ_n(t-t')}𝒩_n(u(t'))dt'
has a unique local solution in C(I;H^s), with life span bounded below in terms of ||u(0)||_{H^s}.
Energy identity. Let u be a solution in H^s on an interval. As λ_n|v_n| decays faster than every power, V*u is C¹ in time in the norm |·|_1. We have d|u_n|²/dt = -2Im(ū_n𝒩_n) and dF(V*u)/dt = 2Re Σ_n conj(u̇_n)𝒩_n = 2Σ_nλ_nIm(ū_n𝒩_n). So for every R
 (1.2) d/dt [Σ_{|n|≤R}λ_n|u_n|² + F(V*u)] = 2Σ_{|n|>R}λ_nIm(ū_n𝒩_n).
A priori bound. Fix T and u(0); let u be a solution on [0,T'], T' ≤ T, Y := sup_{[0,T']}|V*u|_1. Below C depends only on T, ||u(0)||_{H^s} and the equation, and δ_R denotes numbers depending on the same data that decay faster than every power of R. From (1.1), |u_n(t)| ≤ |u_n(0)|+CT|v_n|(1+Y)^{p-1}. So the right side of (1.2) is at most δ_R(1+Y)^{2p-2}, and since F ≥ -C_H,
 Σ_{|n|≤R}λ_n|u_n(t)|² ≤ C<R>^{2+2|s|} + δ_R(1+Y)^{2p-2}.
By Cauchy-Schwarz for |n| ≤ R (Σ|v_n|²/λ_n < ∞) and the bound for |u_n(t)| for |n| > R: Y ≤ C_1<R>^{1+|s|} + δ'_R(1+Y)^{p-1}. Put D_R := C_1<R>^{1+|s|}+1 and fix R so large that δ'_R(1+2D_R)^{p-1} < 1 and |V*u(0)|_1 ≤ D_R. Y is a continuous function of T', and Y = 2D_R would give 2D_R < D_R. So Y < 2D_R. Hence ||u(t)||_{H^s} stays bounded on [0,T'] by a constant depending on the data only, and the solution exists on [0,T]. Negative times are treated in the same way. By Gronwall (t,u(0)) → u(t) is continuous.
Truncation. For finite 𝒜 ⊂ Z^d let S^𝒜_t be the flow for v_n1_{n∈𝒜} instead of v_n: a finite system for the modes in 𝒜 with Hamiltonian Σ_{𝒜}λ_n|u_n|²+F(Π_𝒜V*u), and free rotation of the other modes. The bounds above are uniform in 𝒜, and by Gronwall S^𝒜_tu → S_tu in H^s, uniformly for |t| ≤ T, when 𝒜 runs through the cubes |n| ≤ M, M → ∞. S^𝒜_t preserves e^{-F(Π_𝒜V*u)}g_σ (Liouville's theorem and conservation of energy in the modes 𝒜; rotations in the other modes). For bounded continuous φ: H^s → R let M → ∞ in ∫φ(S^𝒜_tu)e^{-F(Π_𝒜V*u)}dg_σ = ∫φe^{-F(Π_𝒜V*u)}dg_σ; the integrands are bounded by ||φ||_∞e^{C_H} and converge pointwise. So S_t preserves μ_σ. This proves (o).

## 2. Normalized actions, domains, sizes

Let λ = (λ_n) with λ_n ∈ [a_n,a_n+w_n]; we write g_λ, μ_λ for the measures above. X := (0,∞)^{Z^d} × T^{Z^d} (product topology),
 E_λ: X → C^{Z^d}, E_λ(y,θ)_n := (y_n/λ_n)^{1/2}e^{iθ_n}; 𝔪 := ⊗_n(e^{-y_n}dy_n ⊗ dθ_n/2π), m^∞ := ⊗_n e^{-y_n}dy_n.
E_λ is a homeomorphism of X onto (C∖0)^{Z^d}, and
 (2.1) (E_λ)_*𝔪 = g_λ.
The reference measure 𝔪 does not depend on λ. (Borel sets of H^s are the traces of Borel sets of C^{Z^d}.)
In these coordinates u̇_n = i∂K/∂ū_n becomes θ̇_n = λ_n∂K/∂y_n, ẏ_n = -λ_n∂K/∂θ_n (from İ_n = -∂K/∂θ_n, θ̇_n = ∂K/∂I_n for I_n = |u_n|²). Put {f,g} := Σ_nλ_n(∂_{θ_n}f ∂_{y_n}g - ∂_{y_n}f ∂_{θ_n}g). Along the flow Φ^t_g of g we have d/dt f∘Φ^t_g = {f,g}∘Φ^t_g. For fixed λ these flows are canonical (they preserve {·,·}; so if Φ is such a map and z(t) solves the system with Hamiltonian K∘Φ, then Φ(z(t)) solves the system with Hamiltonian K), and they preserve the Lebesgue measure ∏dy_ndθ_n since their vector fields have divergence 0. In the new coordinates 𝓗 = Σy_n + F.

Weights: s_n := 1+½c_V(log(2+|n|))^γ. For k ∈ Z^{Z^d} with finite support, |k|_s := Σs_n|k_n| ≥ |k|_1 := Σ|k_n|.
Intervals: for each n an interval Y_n = [c_n,C_n] with 0 < c_n ≤ 1, c_n < C_n, is chosen in Section 4. 𝐁 := ∏_n[a_n,a_n+w_n] × ∏_nY_n. For finite 𝒜 ⊂ Z^d, 𝐁_𝒜 is the projection of 𝐁 to the coordinates (λ_n,y_n)_{n∈𝒜}.
Norm: |(λ,y,θ)|_* := sup_n max(|λ_n|, |y_n|/c_n, |θ_n|), and in the same way for (λ,y) and for finitely many modes.
Domains: for a compact O ⊂ R^𝒜×R^𝒜 let 𝒰_r(O) := {(λ,y) ∈ C^𝒜×C^𝒜: |(λ,y)-z'|_* < r for some z' ∈ O} and
 𝒟(O,r,ς) := {(λ,y,θ): (λ,y) ∈ 𝒰_r(O), θ ∈ (C/2πZ)^𝒜, |Im θ_n| < ςs_n for n ∈ 𝒜}.
Such sets need not be connected; this plays no role. "Real" for a function or map means: real for real arguments.

Sizes. On 𝒟(𝐁_𝒜,½,1): λ_n lies in a disc of radius ½ around a real number ≥ 1 and y_n in a disc of radius c_n/2 around a real number in [c_n,C_n]. So |arg λ_n|, |arg y_n| < π/6, |λ_n| ≥ ½, |λ_n| ≤ a_n+2, |y_n| ≤ (3/2)C_n. Hence (y_n/λ_n)^{1/2} is holomorphic with modulus ≤ (3C_n)^{1/2}, and u_n := (y_n/λ_n)^{1/2}e^{iθ_n}, ū_n := (y_n/λ_n)^{1/2}e^{-iθ_n} satisfy
 (2.2) |v_nu_n|, |v_nū_n| ≤ b_n := 2C_n^{1/2}e^{s_n}|v_n|.
F_𝒜(λ,y,θ) := F(Σ_{n∈𝒜}v_nu_ne^{in·x}) = Σ_{a,b}h_{ab}Σ ∏_{i≤a}(v_{n_i}u_{n_i})∏_{j≤b}(v_{m_j}ū_{m_j}) (inner sum: n_i,m_j ∈ 𝒜, Σn_i = Σm_j) is a holomorphic real function on 𝒟(𝐁_𝒜,½,1), and for 𝒜 ⊂ 𝒜'
 (2.3) |F_𝒜| ≤ Σ_{a,b}|h_{ab}|(Σ_𝒜b_n)^{a+b}, |F_{𝒜'}-F_𝒜| ≤ Σ_{a,b}|h_{ab}|(a+b)(Σ_{𝒜'}b_n)^{a+b-1}Σ_{𝒜'∖𝒜}b_n.

## 3. Two counting estimates

For 0 < σ ≤ 1 put S(σ) := Σ_k e^{-σ|k|_s} (sum over all k ∈ Z^{Z^d} of finite support) = ∏_n coth(σs_n/2).

Lemma 2. There is C_S ≥ 1, depending only on d, c_V, γ, with
 (3.1) log S(σ) ≤ exp(C_Sσ^{-1/(γ-1)}) for 0 < σ ≤ 1,
 (3.2) log #{k: |k|_s ≤ K} ≤ (2C_S)^{γ-1}K(log K)^{-(γ-1)} + K^{1/2} if log K ≥ 2C_S.
Proof. log coth(x/2) = 2 artanh(e^{-x}) ≤ 2e^{-x}/(1-e^{-x}). For x = σs_n ≥ σ we have 1-e^{-x} ≥ σ/2, so log S(σ) ≤ (4/σ)Σ_ne^{-σs_n}. With t = log(2+|n|) and b = σc_V/2: (d+2)t-bt^γ ≤ Cb^{-1/(γ-1)} for all t ≥ 0, so e^{-σs_n} ≤ exp(C'σ^{-1/(γ-1)})(2+|n|)^{-d-2}. Sum over n; the factor 4/σ and the constants are absorbed since σ^{-1/(γ-1)} ≥ 1.
For (3.2): #{|k|_s ≤ K} ≤ e^{ϑK}S(ϑ) for every 0 < ϑ ≤ 1. Take ϑ = (2C_S/log K)^{γ-1}; then C_Sϑ^{-1/(γ-1)} = ½log K. QED

## 4. Parameters

Fix 0 < η < 1. "Constant" and C, C_1, ... mean numbers that depend only on η, d and the constants in (A), (V), (H). There is one large parameter L_0 ≥ e, so large that R_0 ≥ 1 below. Put q := 5/4 and, for ν = 0,1,2,...,
 L_ν := q^νL_0, ε_ν := e^{-L_ν};
 R_ν := exp((10L_ν/c_V)^{1/γ})-2, 𝒜_ν := {n: |n| ≤ R_ν}, N_ν := #𝒜_ν, Λ_ν := max_{𝒜_ν}(a_n+2), w^{(ν)} := min_{𝒜_ν}w_n, c^{(ν)} := min_{𝒜_ν}c_n;
 a := γ/2 (so 1 < a < γ-1), σ_ν := σ_*(ν+1)^{-a} with 3Σ_νσ_ν = ½; ς_ν := 1-3Σ_{j<ν}σ_j ∈ (½,1];
 K_ν := 2L_ν/σ_ν, 𝒦_ν := {k ∈ Z^{𝒜_ν}: 0 < |k|_s ≤ K_ν};
 α_ν := η2^{-ν-3}w^{(ν)}/(1+#𝒦_ν);
 r_0 := ½, ρ_ν := min(r_ν/4, α_ν/(4K_ν)), r_{ν+1} := ρ_ν/4.
Intervals. η_n := η<n>^{-d-1}/S_d with S_d := 4Σ_n<n>^{-d-1}; so η_n ≤ ¼ and Ση_n ≤ η/4.
 Case (b): Y_n := [η_n, log(1/η_n)] for all n.
 Case (a): Y_n := [η_n, log(1/η_n)] for |n| > R_0, and Y_n := [δ,2δ] for |n| ≤ R_0, where δ = δ(L_0) is given in (4.2).
In both cases C_n ≤ C*_n := log(1/η_n) once δ ≤ ½. Constants (independent of L_0 and δ): B_* := 1+2Σ_n(C*_n)^{1/2}e^{s_n}|v_n|, C_F := 1+Σ_{a,b}|h_{ab}|(a+b)B_*^{a+b-1}, C_7 := 1+3Σ_ne^{s_n}|v_n|. They are finite since e^{s_n}|v_n| ≤ eC_Vexp(-½c_V(log(2+|n|))^γ). For |n| > R_ν this exponent ½c_V(log(2+|n|))^γ is at least 5L_ν, so
 (4.1) Σ_{|n|>R_ν}b_n ≤ C_6e^{-5L_ν/2}, C_6 := 2eC_VΣ_n(C*_n)^{1/2}exp(-¼c_V(log(2+|n|))^γ).
Smallness of F_ν := F_{𝒜_ν} on 𝒟(𝐁_{𝒜_ν},½,1), from (2.3):
 (4.2) |F_0| ≤ ε_0. In case (a) put δ := (ε_0/(C_FC_7³))^{2/3} ≤ ½. For |n| ≤ R_0, b_n = 2(2δ)^{1/2}e^{s_n}|v_n|, so β := Σ_{𝒜_0}b_n is at most C_7δ^{1/2} and at most B_*, and |F_0| ≤ Σ|h_{ab}|β³B_*^{a+b-3} ≤ C_FC_7³δ^{3/2} = ε_0. In case (b) the coefficients of H_ε are at most ε|h_{ab}| (as a+b ≥ 3), so |F_0| ≤ εC_FB_* ≤ ε_0 if ε ≤ ε(L_0) := e^{-L_0}/(C_FB_*).
 (4.3) |F_{ν+1}-F_ν| ≤ C_FC_6e^{-5L_ν/2} in both cases.
Derived small numbers:
 M_ν := 2ε_νS(σ_ν)/α_ν, κ_ν := 2Λ_νM_ν/(ρ_νσ_νc^{(ν)}), ℓ_ν := 16Λ_νε_ν/(r_ν²c^{(ν)}), τ_ν := 8κ_ν/(ρ_νσ_{ν+1}), Q_ν := 17N_νΛ_νS(σ_ν/2)²/(α_νρ_νσ_νc^{(ν)}).

Lemma 3. There is a constant L_* such that for every L_0 ≥ L_*, in both cases:
 (P1) ε_ν²Q_ν ≤ ½ε_{ν+1} and C_FC_6e^{-5L_ν/2} ≤ ½ε_{ν+1} for all ν;
 (P2) Σ_νN_νℓ_ν ≤ ½;
 (P3) Σ_ντ_ν ≤ log 2 and Σ_νN_νκ_ν ≤ η/8;
 (P4) α_ν^{-1}Σ_{μ≥ν}ℓ_μ → 0 as ν → ∞.
Proof. Call a quantity X_ν ≥ 0 (which may depend on L_0) negligible if sup{X_ν/L_ν: ν ≥ 0, L_0 ≥ L} → 0 as L → ∞. If X_ν ≤ ψ(L_ν) for a function ψ(L) = o(L) (L → ∞) that is locally bounded and does not depend on ν and L_0, then X_ν is negligible. Finite sums of negligible quantities are negligible. Note that ν+1 ≤ 1+log L_ν/log q ≤ C log L_ν. The following are negligible.
 - log N_ν ≤ d log(2R_ν+4), log Λ_ν, log(1/w^{(ν)}): they are at most C+C L_ν^{1/γ}.
 - log(1/σ_ν), log(1/σ_{ν+1}), log K_ν: at most C+C log L_ν.
 - log S(σ_ν/2) ≤ exp(C(ν+1)^{a/(γ-1)}) ≤ exp(C'(log L_ν)^{a/(γ-1)}) by (3.1), and a/(γ-1) < 1.
 - log(1+#𝒦_ν): we have 2L_ν ≤ K_ν ≤ C L_ν(log L_ν)^a, and K(log K)^{-(γ-1)} is increasing for large K; so by (3.2) it is at most 1+C L_ν(log L_ν)^{a-(γ-1)}+C(L_ν(log L_ν)^a)^{1/2}, and a-(γ-1) = 1-γ/2 < 0.
 - log(1/α_ν), by the previous items and (ν+3)log 2 ≤ C log L_ν.
 - log(1/ρ_ν): we have ρ_ν ≥ 16^{-ν}α_ν/(4K_ν). For ν = 0 this holds since α_0/(4K_0) ≤ 1/8; and ρ_{ν+1} = min(ρ_ν/16, α_{ν+1}/(4K_{ν+1})), where α_ν/K_ν is decreasing in ν. Then also log(1/r_ν) is negligible.
Moreover log(1/c^{(ν)}) ≤ (2/3)L_0+X_ν with X_ν negligible (in case (a), log(1/δ) = (2/3)(L_0+log(C_FC_7³)), and log(1/η_n) ≤ C+(d+1)log<R_ν> for n ∈ 𝒜_ν; in case (b) the term (2/3)L_0 is absent).
Q_ν contains one factor 1/c^{(ν)}. So log(2ε_ν²Q_ν) ≤ -2L_ν+(2/3)L_ν+negligible ≤ -(5/4)L_ν = log ε_{ν+1} for large L_0, because 4/3 > 5/4. The second part of (P1) is clear. In the same way N_νℓ_ν, N_νκ_ν and τ_ν contain one factor ε_ν and one factor 1/c^{(ν)}, so each of them is at most exp(-L_ν/3+negligible) ≤ e^{-L_ν/4} for large L_0. The sums over ν tend to 0 as L_0 → ∞. (P4): log(1/α_ν) ≤ L_ν/8 and Σ_{μ≥ν}ℓ_μ ≤ Σ_{μ≥ν}e^{-L_μ/4}. QED
From now on L_0 ≥ L_*, and in case (b) ε ≤ ε(L_0). Note κ_ν = τ_νρ_νσ_{ν+1}/8 < ½.

## 5. The iteration

π_ν denotes the restriction of a point to the modes in 𝒜_ν. [P] is the mean value of P over θ. If a map acts only on the modes of 𝒜_ν we use the same letter for its extension by the identity to more modes.

Proposition 4. There are compact sets O_ν ⊂ 𝐁_ν := 𝐁_{𝒜_ν} with O_0 = 𝐁_0, π_νO_{ν+1} ⊂ O_ν, and with 𝒟_ν := 𝒟(O_ν,r_ν,ς_ν) holomorphic real maps Ψ_ν: 𝒟_ν → 𝒟(𝐁_ν,½,1) of the form (λ,y,θ) → (λ,Ψ^λ_ν(y,θ)) with Ψ_0 = id, such that on 𝒟_ν
 (5.1) H_ν := (Σ_{𝒜_ν}y_n+F_ν)∘Ψ_ν = h_ν+P_ν, h_ν = Σ_{𝒜_ν}y_n+Σ_{μ<ν}[P_μ]∘π_μ, |P_ν| ≤ ε_ν.
Moreover Ψ_{ν+1} = Ψ_ν∘Φ_ν, where Φ_ν acts on the modes of 𝒜_ν and has the properties in Step 3 below.
For ν = 0 this is (4.2) with P_0 = F_0. Suppose that everything is constructed up to ν.

Step 1 (frequencies). For μ ≤ ν and n ∈ 𝒜_μ let f_{μ,n} := λ_n∂_{y_n}[P_μ]; f_{μ,n} := 0 for n ∉ 𝒜_μ. By Cauchy's estimate |f_{μ,n}| ≤ 2Λ_με_μ/(r_μc^{(μ)}) on 𝒰_{r_μ/2}(O_μ). Consequently
 (5.2) |f_{μ,n}| ≤ ℓ_μ on 𝒰_{r_μ/2}(O_μ), and |f_{μ,n}(z)-f_{μ,n}(z')| ≤ ℓ_μ|z-z'|_* for ALL z,z' ∈ 𝒰_{r_μ/4}(O_μ).
(If |z-z'|_* < r_μ/4, the ball of radius r_μ/4 around z lies in 𝒰_{r_μ/2}(O_μ), and Schwarz's lemma on the complex line through z and z' gives the factor 2·sup|f_{μ,n}|·4/r_μ ≤ ℓ_μ. If |z-z'|_* ≥ r_μ/4, use |f(z)-f(z')| ≤ 2 sup|f|.)
The frequencies of h_ν are ω_{ν,n} := λ_n∂_{y_n}h_ν = λ_n+Σ_{μ<ν}f_{μ,n}∘π_μ, n ∈ 𝒜_ν. They are defined on 𝒰_{r_ν}(O_ν), since r_ν ≤ r_μ/16 for μ < ν. By (5.2), (P2): |ω_{ν,n}(z)-ω_{ν,n}(z')| ≤ (3/2)|z-z'|_* there.

Step 2 (small divisors). Define
 (5.3) O_{ν+1} := {z ∈ 𝐁_{ν+1}: π_νz ∈ O_ν and |k·ω_ν(π_νz)| ≥ α_ν for all k ∈ 𝒦_ν}.
It is compact. If z ∈ 𝒰_{ρ_ν}(π_νO_{ν+1}) and z' ∈ π_νO_{ν+1} with |z-z'|_* < ρ_ν, then |k·ω_ν(z)-k·ω_ν(z')| ≤ |k|_1(3/2)ρ_ν ≤ (3/2)K_νρ_ν ≤ (3/8)α_ν for k ∈ 𝒦_ν. So
 (5.4) |k·ω_ν| ≥ α_ν/2 on 𝒰_{ρ_ν}(π_νO_{ν+1}) for all k ∈ 𝒦_ν.

Step 3 (the map Φ_ν). Let W := 𝒟(π_νO_{ν+1},ρ_ν,ς_ν-σ_ν), 𝒟¹_ν := 𝒟(π_νO_{ν+1},ρ_ν/2,ς_ν-2σ_ν), 𝒟²_ν := 𝒟(π_νO_{ν+1},ρ_ν/4,ς_ν-3σ_ν), all in 𝒟_ν. Write P_ν = Σ_kP_{ν,k}(λ,y)e^{ik·θ}; shifting the contour, |P_{ν,k}| ≤ ε_νe^{-ς_ν|k|_s}. Put
 P^K := Σ_{k∈𝒦_ν}P_{ν,k}e^{ik·θ}, χ := Σ_{k∈𝒦_ν}P_{ν,k}(ik·ω_ν)^{-1}e^{ik·θ}.
χ is real and {h_ν,χ} = -Σ_nω_{ν,n}∂_{θ_n}χ = -P^K. On W: |χ| ≤ (2ε_ν/α_ν)Σ_ke^{-σ_ν|k|_s} ≤ M_ν and |P^K| ≤ ε_νS(σ_ν).
Vector field of χ (with λ̇ = 0). On 𝒟¹_ν, Cauchy's estimate (distance to the boundary of W: ρ_νc_n/2 in y_n, σ_νs_n ≥ σ_ν in θ_n) gives |λ_n∂_{θ_n}χ|/c_n ≤ Λ_νM_ν/(σ_νc^{(ν)}) = ½κ_νρ_ν and |λ_n∂_{y_n}χ| ≤ 2Λ_νM_ν/(ρ_νc^{(ν)}) = κ_νσ_ν. Since κ_ν < ½, the flow Φ^t of χ maps 𝒟²_ν into 𝒟¹_ν for |t| ≤ 1. Let Φ_ν := Φ^1. On 𝒟²_ν:
 (5.5) |y_n∘Φ_ν-y_n| ≤ ½κ_νρ_νc_n, |θ_n∘Φ_ν-θ_n| ≤ κ_νσ_ν; in particular |Φ_ν-id|_* ≤ κ_ν and Σ_{𝒜_ν}|y_n∘Φ_ν-y_n| ≤ N_νκ_ν;
 (5.6) Φ_ν: 𝒟²_ν → 𝒟¹_ν is holomorphic, injective, real, leaves λ fixed, and for each real λ it is canonical in (y,θ) and preserves ∏_{𝒜_ν}dy_ndθ_n.
(Injective: go back along the flow in 𝒟¹_ν.)

Step 4 (new Hamiltonian). By Taylor's formula and {h_ν,χ} = -P^K, on 𝒟²_ν
 H_ν∘Φ_ν = h_ν+[P_ν]+R+∫_0^1{P_ν-(1-t)P^K,χ}∘Φ^tdt, R := Σ_{|k|_s>K_ν}P_{ν,k}e^{ik·θ}.
On W, |R| ≤ ε_νe^{-σ_νK_ν/2}S(σ_ν/2) = ε_ν²S(σ_ν/2). For |g| ≤ G on W, Cauchy's estimates give |{g,χ}| ≤ 4N_νΛ_νGM_ν/(ρ_νσ_νc^{(ν)}) on 𝒟¹_ν. With G = 2ε_νS(σ_ν) the last two terms are together at most
 ε_ν²S(σ_ν/2)+16N_νΛ_νε_ν²S(σ_ν)²/(α_νρ_νσ_νc^{(ν)}) ≤ ε_ν²Q_ν ≤ ½ε_{ν+1} (by (P1)).

Step 5 (new modes). Let 𝒟_{ν+1} = 𝒟(O_{ν+1},r_{ν+1},ς_{ν+1}); its restriction to the modes of 𝒜_ν lies in 𝒟²_ν because r_{ν+1} = ρ_ν/4 and ς_{ν+1} = ς_ν-3σ_ν. Put Ψ_{ν+1} := Ψ_ν∘Φ_ν on 𝒟_{ν+1} (identity on the modes in 𝒜_{ν+1}∖𝒜_ν). It maps into 𝒟(𝐁_{ν+1},½,1): the restriction of Φ_ν(x) to 𝒜_ν lies in 𝒟¹_ν ⊂ 𝒟_ν, so Ψ_ν sends it to 𝒟(𝐁_ν,½,1); and the unchanged coordinates of the new modes are within r_{ν+1} < ½ of 𝐁_{ν+1} with |Im θ_n| < s_n. (𝐁_{ν+1} is a product and |·|_* a supremum.) Then
 (Σ_{𝒜_{ν+1}}y_n+F_{ν+1})∘Ψ_{ν+1} = H_ν∘Φ_ν+Σ_{𝒜_{ν+1}∖𝒜_ν}y_n+(F_{ν+1}-F_ν)∘Ψ_{ν+1} = h_{ν+1}+P_{ν+1},
where P_{ν+1} is the sum of the last two terms in Step 4 and of (F_{ν+1}-F_ν)∘Ψ_{ν+1}; by (4.3), (P1), |P_{ν+1}| ≤ ε_{ν+1}. This proves Proposition 4. QED

## 6. Most pairs (λ,y) survive

Let m_n be the normalized restriction of e^{-y}dy to Y_n and ℚ := ⊗_n(Unif[a_n,a_n+w_n] ⊗ m_n), a probability measure on 𝐁. Let O_∞ := {z ∈ 𝐁: π_νz ∈ O_ν for all ν}; it is compact.

Lemma 5. ℚ(O_∞) ≥ 1-η.
Proof. 𝐁∖O_∞ is the union over ν of Zone_ν := {z ∈ 𝐁: π_νz ∈ O_ν, |k·ω_ν(π_νz)| < α_ν for some k ∈ 𝒦_ν}. Fix k ∈ 𝒦_ν and let i ∈ 𝒜_ν be an index with |k_i| = max_n|k_n| ≥ 1. Fix y and all λ_j, j ≠ i. For two points z,z' of this line with π_νz,π_νz' ∈ O_ν we have by (5.2) (π_μz,π_μz' ∈ O_μ) and (P2)
 |k·ω_ν(z)-k·ω_ν(z')-k_i(λ_i-λ'_i)| ≤ Σ_{μ<ν}Σ_{n∈𝒜_μ}|k_n|ℓ_μ|λ_i-λ'_i| ≤ |k_i||λ_i-λ'_i|Σ_μN_μℓ_μ ≤ ½|k_i||λ_i-λ'_i|.
So |k·ω_ν(z)-k·ω_ν(z')| ≥ ½|λ_i-λ'_i|, and the set of λ_i with π_νz ∈ O_ν, |k·ω_ν| < α_ν has diameter at most 4α_ν, hence probability at most 4α_ν/w^{(ν)}. By Fubini ℚ(Zone_ν) ≤ 4#𝒦_να_ν/w^{(ν)} ≤ η2^{-ν-1}. QED
(The sets O_ν need not be connected, and the functions f_{μ,n} are not extended: (5.2) holds for all pairs of points.)

For λ ∈ ∏[a_n,a_n+w_n] let Ξ^λ := {y: (λ,y) ∈ O_∞}, a compact subset of ∏Y_n.

## 7. The limit map

Points of O_∞×T^{Z^d} are written x = (λ,y,θ). By (5.3), π_νx ∈ 𝒟²_ν and π_νx ∈ 𝒟_ν for all ν.

Lipschitz estimate. Let ν ≥ 1. On 𝒟_ν the map Φ_{ν-1}-id is holomorphic with |Φ_{ν-1}-id|_* ≤ κ_{ν-1}, and the |·|_*-ball of radius min(r_ν/2,σ_ν) around any point of 𝒟¹_ν lies in 𝒟_ν (as ρ_ν/2 ≤ r_ν/8 and s_n ≥ 1). So on 𝒟¹_ν the derivative of Φ_{ν-1}-id has |·|_*-operator norm at most κ_{ν-1}/min(ρ_{ν-1}/8,σ_ν) ≤ τ_{ν-1}. Hence Φ_{ν-1} maps a C¹ curve in 𝒟¹_ν of |·|_*-length l to a curve of length ≤ (1+τ_{ν-1})l, and this curve lies in 𝒟¹_{ν-1} (after restriction to 𝒜_{ν-1}) by (5.6). Repeating this and using (P3), for j ≤ ν:
 (7.1) if the segment between x and x' lies in 𝒟¹_ν (restricted to 𝒜_ν; the other modes are arbitrary), then |Φ_j∘...∘Φ_{ν-1}(x)-Φ_j∘...∘Φ_{ν-1}(x')|_* ≤ 2|x-x'|_*. For j = 0 the map is Ψ_ν.

Lemma 6. (i) On O_∞×T^{Z^d} the maps Ψ_ν converge to a continuous map Ψ(λ,y,θ) = (λ,Ψ^λ(y,θ)), and |Ψ-Ψ_ν|_* ≤ e_ν := 2Σ_{j≥ν}κ_j; e_0 ≤ η/4. (ii) For each λ, Ψ^λ is injective on Ξ^λ×T^{Z^d}. (iii) The y_n-component of Ψ^λ(y,θ) differs from y_n by at most e_0c_n ≤ (η/4)y_n.
Proof. (i) For x ∈ O_∞×T^{Z^d}, Ψ_{ν+1}(x)-Ψ_ν(x) = Ψ_ν(Φ_ν(x))-Ψ_ν(x), and by (5.5) the segment from x to Φ_ν(x) lies in 𝒟¹_ν; so (7.1) gives |Ψ_{ν+1}(x)-Ψ_ν(x)|_* ≤ 2κ_ν. Each Ψ_ν is continuous in the product topology (it acts on finitely many modes), and the convergence is uniform. e_0 ≤ 2η/8 by (P3). (iii) follows, since c_n ≤ y_n.
(ii) For ν ≤ μ let x_{ν,μ} := Φ_ν∘...∘Φ_{μ-1}(x). By (7.1), |x_{ν,μ+1}-x_{ν,μ}|_* ≤ 2κ_μ. So x_ν := lim_μx_{ν,μ} exists and |x_ν-x|_* ≤ e_ν. For μ > ν, π_νx_{ν,μ} is a real point of 𝒟¹_ν, so π_νx_ν is in the closure of 𝒟¹_ν, which lies in 𝒟_ν. Since Ψ_μ(x) = Ψ_ν(x_{ν,μ}) and Ψ_ν is continuous on 𝒟_ν, Ψ(x) = Ψ_ν(x_ν) for every ν. Ψ_ν is injective on 𝒟_ν (extended by the identity), as a composition of the injective maps Φ_{ν-1},...,Φ_0 (5.6). If Ψ(x) = Ψ(x') with the same λ, then x_ν = x'_ν for all ν, and ν → ∞ gives x = x'. QED

## 8. The measure of the union of the tori

Lemma 7. For every λ and every compact K ⊂ Ξ^λ:  𝔪(Ψ^λ(K×T^{Z^d})) ≥ e^{-η/8}m^∞(K).
Proof. 𝐊 := K×T^{Z^d} is a compact subset of X. For j < ν the restriction to 𝒜_j of the compact set Φ^λ_{j+1}∘...∘Φ^λ_{ν-1}(𝐊) lies in the real part of 𝒟²_j. (It lies in 𝒟¹_{j+1} ⊂ 𝒟_{j+1} after restriction to 𝒜_{j+1}; for j = ν-1 use (λ,y) ∈ O_∞.) For a compact set E ⊂ X whose restriction to 𝒜_j lies in the real part of 𝒟²_j, (5.6) (Φ^λ_j is injective and preserves ∏_{𝒜_j}dy_ndθ_n), (5.5) and Fubini give
 𝔪(Φ^λ_j(E)) = ∫_E exp(-Σ_{𝒜_j}(y_n∘Φ^λ_j-y_n))d𝔪 ≥ e^{-N_jκ_j}𝔪(E).
So 𝔪(Ψ^λ_ν(𝐊)) ≥ exp(-Σ_jN_jκ_j)𝔪(𝐊) ≥ e^{-η/8}m^∞(K) for every ν, by (P3).
Let U ⊂ X be open, U ⊃ Ψ^λ(𝐊). Then Ψ^λ_ν(𝐊) ⊂ U for all large ν: otherwise there are ν_i → ∞ and x_i ∈ 𝐊 with Ψ^λ_{ν_i}(x_i) ∉ U; we may assume x_i → x ∈ 𝐊 (𝐊 is compact and metrizable), and by uniform convergence and continuity Ψ^λ_{ν_i}(x_i) → Ψ^λ(x) ∈ X∖U, a contradiction. So 𝔪(U) ≥ e^{-η/8}m^∞(K). The finite Borel measure 𝔪 on the metrizable space X is outer regular; take the infimum over U. QED
(In infinite dimensions "most actions y have a torus" does not by itself give "the tori fill a set of positive measure"; compare Remark 2.16 in arXiv:2412.02648 (numbering of the HTML version): in their setting "in principle the set might not even be measurable". Lemma 7 needs only that the approximating maps preserve the measure almost exactly and converge uniformly.)

## 9. The dynamics on the image

For (λ,y) ∈ O_∞ let Ω_n = Ω_n(λ,y) := lim_νω_{ν,n}(π_ν(λ,y)) = λ_n+Σ_μf_{μ,n}(π_μ(λ,y)). The series converges by (5.2), (P2), and sup_n|Ω_n-ω_{ν,n}| ≤ Σ_{μ≥ν}ℓ_μ for n ∈ 𝒜_ν.

Lemma 8. For (λ,y) ∈ O_∞, U_y(θ) := E_λΨ^λ(y,θ) is a continuous injective map T^{Z^d} → H^s, S_tU_y(θ) = U_y(θ+tΩ) for all t and θ, and Ω is rationally independent. The map E_λΨ^λ: Ξ^λ×T^{Z^d} → H^s is continuous and injective.
Proof. Continuity and injectivity. The y_n-component of Ψ^λ(y,θ) lies in (0,2C_n] by Lemma 6(iii). So the coordinates of E_λΨ^λ(y,θ) are continuous and bounded by (2C_n/λ_n)^{1/2}, and Σ<n>^{2s}C_n/λ_n < ∞ since C_n ≤ C log(2+|n|) and 2s-2 < -d. By dominated convergence E_λΨ^λ is continuous into H^s. It is injective by Lemma 6(ii).
Independence. Let k ≠ 0 have finite support. For large ν, k ∈ 𝒦_ν, so |k·ω_ν(π_ν(λ,y))| ≥ α_ν by (5.3), while |k·(Ω-ω_ν)| ≤ |k|_1Σ_{μ≥ν}ℓ_μ < α_ν for large ν by (P4). So k·Ω ≠ 0.
Dynamics. Fix T > 0 and θ. Let z_ν(t) = (y^ν(t),θ^ν(t)) be the solution in the modes of 𝒜_ν of the system with Hamiltonian H_ν(λ,·) and z_ν(0) = π_ν(y,θ). As long as |y^ν(t)-y|_* < ρ_ν/4 (restricted to 𝒜_ν), Cauchy's estimates for P_ν in 𝒟_ν give |ẏ^ν_n|/c_n ≤ Λ_νε_ν/(½ς_νs_nc_n) ≤ 4Λ_νε_ν/c^{(ν)} and |θ̇^ν_n-ω_{ν,n}(λ,y^ν(t))| ≤ 2Λ_νε_ν/(r_νc^{(ν)}) ≤ ℓ_ν. Since Λ_νε_ν/(ρ_νc^{(ν)}) ≤ κ_ν → 0, for large ν the solution exists for |t| ≤ T, and |y^ν(t)-y|_* = o(1)ρ_ν. By the Lipschitz bound for ω_ν, |θ^ν_n(t)-θ_n-tω_{ν,n}(λ,y)| ≤ T((3/2)·4TΛ_νε_ν/c^{(ν)}+ℓ_ν) → 0. So |z_ν(t)-π_ν(y,θ+tΩ)|_* → 0 as ν → ∞, uniformly for |t| ≤ T; and for large ν the segments between these points lie in 𝒟¹_ν. Let u^ν_n(t), n ∈ 𝒜_ν, be the coordinates of E_λΨ^λ_ν(z_ν(t)), and let u^ν_n(t) := e^{iλ_nt}(y_n/λ_n)^{1/2}e^{iθ_n} for n ∉ 𝒜_ν. By (5.1), and since Ψ^λ_ν is canonical, u^ν solves the truncated equation of Section 1 with 𝒜 = 𝒜_ν. By (7.1) and Lemma 6(i), u^ν_n(t) → u_n(t) := U_y(θ+tΩ)_n for every n, uniformly for |t| ≤ T. All the points Ψ_ν(z_ν(t)) lie in 𝒟(𝐁_ν,½,1), so |u^ν_n(t)|² ≤ (3/2)C_n/λ_n and |v_nu^ν_n(t)| ≤ b_n with Σb_n < ∞; by dominated convergence Π_{𝒜_ν}V*u^ν(t) → V*u(t) in |·|_1 for each t, boundedly. So we may pass to the limit in (1.1) for each n: u satisfies (1.1). Since θ → U_y(θ) is continuous into H^s, u ∈ C(R;H^s), and by uniqueness u(t) = S_tu(0). QED

## 10. Proof of Theorem 1

Let 𝒯_λ := E_λΨ^λ(Ξ^λ×T^{Z^d}), a compact subset of H^s by Lemma 8. It is the disjoint union of the sets 𝒯_y := U_y(T^{Z^d}), y ∈ Ξ^λ, which are infinite-dimensional Kronecker tori. By (2.1) and Lemma 7
 (10.1) g_λ(E_λΨ^λ(K×T^{Z^d})) ≥ e^{-η/8}m^∞(K) for every compact K ⊂ Ξ^λ.
The law of λ under P is the λ-marginal of ℚ. By Lemma 5, Fubini and Markov's inequality, with P-probability at least 1-η^{1/2} we have (⊗m_n)(Ξ^λ) ≥ 1-η^{1/2}, and then
 (10.2) m^∞(Ξ^λ) ≥ p_Y(1-η^{1/2}), p_Y := m^∞(∏Y_n) = ∏_n∫_{Y_n}e^{-y}dy.
For Y_n = [η_n,log(1/η_n)] the integral is at least 1-2η_n.
(a) Case (a): p_Y > 0, being a product of finitely many positive numbers and of factors ≥ 1-2η_n with Ση_n < ∞. So with P-probability ≥ 1-η^{1/2} we get g_λ(𝒯_λ) > 0, hence μ_λ(𝒯_λ) > 0. Use this for η = 4^{-j}, j = 1,2,... (each j with its own L_0, R_0, δ). For almost every σ at least one j works, and we take 𝒯_σ to be the set for the first such j.
(b) Case (b) with a small η' in place of η: p_Y ≥ 1-η'/2, so with P-probability ≥ 1-η'^{1/2}, g_λ(𝒯_λ) ≥ e^{-η'/8}(1-η'/2)(1-η'^{1/2}) ≥ 1-3η'^{1/2}. The constants C_H, B_*, C_F, ... can be taken the same for all H_ε, ε ≤ 1 (H_ε ≥ -C_H, resp. H_ε ≥ 0, and the coefficients are at most ε|h_{ab}|). On 𝒯_λ we have |v_nu_n| ≤ b_n and so |F(V*u)| ≤ εC_FB_* ≤ 1. Therefore μ_λ(H^s∖𝒯_λ) ≤ e^{C_H}g_λ(H^s∖𝒯_λ)/(e^{-1}g_λ(𝒯_λ)) ≤ e^{C_H+1}·3η'^{1/2}/(1-3η'^{1/2}), which is ≤ η if η' is small; also η'^{1/2} ≤ η. Then fix L_0 = L_*(η') and ε_0 := ε(L_0).
(d) By Lemma 6(iii), λ_n|u_n(t)|² lies in [(1-η/4)y_n,(1+η/4)y_n] for all t if u(0) ∈ 𝒯_y. The quotient of two such numbers lies in [1-η,1+η] and in [½,2].
(c) First part. p := (first component of (E_λΨ^λ)^{-1}): 𝒯_λ → Ξ^λ is continuous (the inverse of a continuous injective map on a compact set is continuous), and p∘S_t = p. Let μ' be the normalized restriction of μ_λ to 𝒯_λ and μ' = ∫μ'_yd(p_*μ')(y) its disintegration along p; μ'_y lives on 𝒯_y. S_t preserves μ' and p, so by uniqueness of the disintegration, for almost every y, μ'_y is preserved by S_t for all rational t, hence for all t. Transported to T^{Z^d} by U_y^{-1} it is invariant under θ → θ+tΩ; its Fourier coefficients satisfy m^(k)(1-e^{itk·Ω}) = 0 for all t, so m^(k) = 0 for k ≠ 0, and it is the Haar measure, which is ergodic for this flow. This is the ergodic decomposition of μ'. Since m^∞ has no atoms, there are two disjoint compact sets K_1,K_2 ⊂ Ξ^λ with m^∞(K_i) > 0; by (10.1) the disjoint invariant sets E_λΨ^λ(K_i×T^{Z^d}) both have positive measure. So (S_t,μ_λ) is not ergodic.
Second part. Let d = 1 and H = h(|z|²).
 Step 1: mass and momentum in the coordinates y. F_ν is invariant under θ → θ+α(1)_n+β(n)_n for all α,β ∈ R (gauge and translation invariance of F). By induction all P_ν and χ_ν are invariant: if P_ν is, then P_{ν,k} = 0 unless Σk_n = Σnk_n = 0; so χ_ν is invariant, Φ_ν commutes with these rotations, and H_{ν+1}, h_{ν+1}, P_{ν+1} are invariant. Along the flow of χ_ν, d/dtΣ_{𝒜_ν}y_n/λ_n = -Σ∂_{θ_n}χ_ν = 0 and d/dtΣ_{𝒜_ν}ny_n/λ_n = -Σn∂_{θ_n}χ_ν = 0. So for every j and every R ≥ R_{j-1}, the sums Σ_{|n|≤R}y_n/λ_n and Σ_{|n|≤R}ny_n/λ_n are unchanged by Ψ_j. Since |Ψ-Ψ_j|_* ≤ e_j and Σ_n<n>c_n/λ_n < ∞ (c_n ≤ η_n ≤ C<n>^{-2} for |n| > R_0), letting R → ∞ and then j → ∞ we get for u = E_λΨ^λ(y,θ):
 (10.3) M(u) = M°(y) := Σ_ny_n/λ_n, and P(u) = P°(y) := lim_RΣ_{|n|≤R}n(y_n-1)/λ_n, where one limit exists if and only if the other does.
 P° exists for m^∞-a.e. y. (M and P are integrals of S_t: for u ∈ H^s, d/dtΣ_{|n|≤R}|u_n|² = -2Σ_{|n|≤R}Im(ū_n𝒩_n) → -2Im∫w̄G(w)dx = 0 for w = V*u, and d/dtΣ_{|n|≤R}n|u_n|² → -2Im∫conj(-iw_x)G(w)dx = -∫∂_xH(w,w̄)dx = 0, with fast convergence.)
 Step 2. Suppose that every invariant Borel set A ⊂ 𝒯_λ agrees μ_λ-a.e. with a set 𝒯_λ ∩ {(M,P) ∈ B}. Apply this to A = p^{-1}(C), C ⊂ Ξ^λ Borel: p is measurable with respect to the completed σ-algebra generated by (M,P) on 𝒯_λ, so there is a Borel map G: R² → Ξ^λ with p = G(M,P) μ_λ-a.e., hence g_λ-a.e., on 𝒯_λ. By (10.1) and inner regularity, m^∞ restricted to Ξ^λ is absolutely continuous with respect to the image of g_λ|𝒯_λ under p. With (10.3): there is a Borel set 𝒴 ⊂ Ξ^λ with m^∞(Ξ^λ∖𝒴) = 0 and y = G(M°(y),P°(y)) for y ∈ 𝒴. Let e be the vector with e_0 = λ_0, e_1 = -2λ_1, e_2 = λ_2 and e_n = 0 otherwise. Then M°(y+te) = M°(y)+t(1-2+1) = M°(y) and P°(y+te) = P°(y)+t(0-2+2) = P°(y). So each line {y+te: t ∈ R} contains at most one point of 𝒴. The restriction of m^∞ to the coordinates (y_0,y_1,y_2) has a density, so by Fubini m^∞(𝒴) = 0. This contradicts m^∞(Ξ^λ) > 0. QED

## 11. Sources; what was known; what is new

Read at the cited place:
- J. Bourgain, Publ. Math. IHES S88 (1998), pp. 19-20 (printed pages). He writes "we believe"; no proof and no later paper with a proof was found. In the preprint of his paper on infinite-dimensional tori (GAFA 6 (1996), 201-230; preprint IHES/M/95/80) and in the survey preprint IHES/M/95/13 there is no statement on the Gibbs measure of tori.
- J. Pöschel, Small divisors with spatial structure in infinite dimensional hamiltonian systems, Comm. Math. Phys. 127 (1990), 351-393 (refereed): Theorems A and B (analytic infinite-dimensional tori for Hamiltonians <ω,I>+P with spatial structure; the bad frequencies ω have small measure for certain product measures on the parameter space), and the example of arbitrary couplings with weight 1+Σlog^γ(1+|i|), γ > 2. The scheme of Sections 3-6 is of this type, and the condition γ > 2 is the same. The paper has no statement on an invariant measure of the flow. For a lattice of oscillators it announces tori localized like exp(-log^γ|i|) "filling a set of positive measure" (details in a separate note that was not found); localized data have Gibbs measure 0.
- J. Fröhlich, T. Spencer, C. E. Wayne, J. Stat. Phys. 42 (1986), 247-275 (refereed; only the abstract read): tori of finite total energy.
- L. Biasco, L. Corsi, G. Gentile, M. Procesi, arXiv:2412.02648 (preprint), Theorem 2.3: almost periodic solutions for a set of asymptotically full measure of data in a ball of a Gevrey space with a product measure. Gevrey data have Gibbs measure 0. Their Remark 2.16 names the problem that Lemma 7 solves here.
- L. Corsi, G. Gentile, M. Procesi, Regul. Chaotic Dyn. 29 (2024), 677-715, arXiv:2404.09025 (refereed), Definition 2.5, Theorem 2.6; R. Bottini, L. Corsi, arXiv:2612.20670 (preprint, December 2026), Theorem 2.21; D. Dolgopyat, B. Fayad, J. Paradela, arXiv:2605.15928 (preprint), Theorem 1: lattice systems; the measure is a product measure on frequencies or on unperturbed actions that decay (finite energy), or no measure statement is claimed. The word Gibbs does not occur in these papers.
- D. Bambusi, A. Maiocchi, L. Turri, Nonlinearity 32 (2019), 3661-3694, arXiv:1805.10072 (refereed), Theorem 1.1: for NLS on T and Gibbs-typical data at low temperature the actions are almost constant for times of order β^{2+1/10}. In Theorem 1(b),(d) the time is infinite, for a different equation.
- T. Oh, J. Quastel, arXiv:1012.3432, introduction: ergodicity of the Gibbs measure has to be asked on the level sets of mass and momentum.
Web searches on 22 December 2026 (tori and Gibbs measure, failure of ergodicity, lattices with decaying coupling, preprints of 2024-2026) found no construction of tori with positive Gibbs measure for a non-integrable equation of this type.

New, as far as I know: Theorem 1; in particular the first realization of Bourgain's suggestion (3.9). The iteration is standard. The points that make it work for the Gibbs measure are: the actions y_n = λ_n|u_n|², whose law does not depend on the multiplier, so that Fubini's theorem can be used on (λ,y); intervals Y_n of almost full probability although c_n → 0; and Lemma 7.

## 12. What this does and does not settle

Settled: the question as printed, for equations (3.9) with a typical (random) multiplier A_n = a_n+w_nσ_n ~ |n|² and with every rapidly decreasing V^ as in (V), including V^(n) ≠ 0 for all n, in every dimension, for every polynomial H as in (H); the Gibbs measure of the tori is positive always and close to 1 for weak coupling or low temperature.
Not settled: (1) a fixed non-random A, for example A = -Δ, or random but even multipliers λ_n = λ_{-n}; then there are exact resonances k·λ = 0 and one needs information on F. (2) The local equation (V = Dirac mass), also with random multiplier or potential; here all high modes are coupled strongly and nothing is claimed. (3) V^ that decays more slowly than in (V). (4) Whether the tori can have full measure; nothing is said about the complement of 𝒯_σ. (5) No useful constants: L_0 is astronomically large, so the positive number in (a) is extremely small.
Remark (not needed above). Of the growth of a_n only polynomial bounds are used in (o), (a), (b), (d): the same proof works for C^{-1}<n>^{κ} ≤ a_n ≤ C<n>^{κ'}, 0 < κ ≤ κ', with s < (κ-d)/2, for example for A_n ~ |n|^κ.

## 13. Checks

- code/step_check.py (output step_check.out): for the modes 0,1,-1 and the cubic nonlinearity, the vector field in the coordinates (y,θ) agrees with the one in u to 2e-16; H∘Φ-(Σy+g[F]) = O(g²) for one step; det DΦ = 1; mass and momentum are preserved by Φ exactly. This checks the signs in Sections 2, 5 and 10.
- code/params_final.py (output params_final.out): the quantities that are called negligible in Lemma 3, divided by L_ν, evaluated in logarithms for growing L_0 (up to log L_0 = 10^{12}) and a range of ν up to 400 log L_0; the maximum over ν tends to 0. In the four examples (P1)-(P3) hold from log L_0 between 10² and 10⁵ on. (code/params.py is an earlier test for a simpler choice of parameters with |v_n| ≤ e^{-c|n|^κ}.)
Neither computation is used in the proof.
