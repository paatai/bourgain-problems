<!-- Blind reconstruction: P218, Theorem F (almost-periodic solutions in which every eigenfunction is excited, p = 1).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e6e18e3b-36a7-5eb2-b7fd-0da37c859fd1) that saw only the statement, the facts (P2)-(P5) and its own earlier proof of Theorem E (no hint), not our proof; last part sent 18:50 UTC, 22 December 2026;
8 part(s), joined here without changes by the coordinator. No human has checked this text. -->

TASK 4 (THEOREM F): FINAL VERSION, finished 18:43 UTC. PART 1 OF 7.
Verdicts: (i) RECONSTRUCTED; (ii)-(iv) RECONSTRUCTED; (v) RECONSTRUCTED (C = 1). The statement is true with the scales and the law of the ρ_n^0 as written; choice A = least natural number with A^β >= 1000. Black boxes: (P5) with M = 300 everywhere, (P2)-(P4) only for the numbering of the eigenfunctions in (i). This replaces the interim state of 20:15 UTC. The complete text of /tmp/blind/BLIND-F.md follows in 7 parts.
=====================================================================
# BLIND-F.md

Task received: Tuesday 22 December 2026, 17:35 UTC. Statement saved: 17:42 UTC (before any work on it).

## 0. The statement, word for word

SETTING. As in Theorem E: Z^d, d >= 1, (Δu)_x = Σ_{|y-x|_1=1} u_y; V = (V_x) independent real random variables, V_x has a density bounded by D_0, |V_x| <= V_*; H = εΔ + V on l^2(Z^d); λ in R, λ ≠ 0, and the CUBIC equation
 (1)  i du_x/dt = ε(Δu)_x + V_x u_x + λ |u_x|^2 u_x ,  x in Z^d.
|x|_∞ = max|x_i|. T = R/2πZ; for an infinite set S, T^S is the infinite torus with the product topology.

FACTS that you may use as black boxes (they are not part of the task).
(P5) For every M >= 2 there are C, b, s, L_0 > 0 (depending on M, d, D_0, V_*, ε) such that for every cube of side >= L_0, every cubic annulus of thickness >= L_0 and every union of two such neighbouring annuli Λ in Z^d, every c in R^j with j <= M and |c| >= 1, and every η > 0: P( |c_1E_{i_1}+...+c_jE_{i_j}| <= η for some j different eigenvalues of H_Λ ) <= C|Λ|^b η^s.
(P2)-(P4) There is ε_0(d,D_0,V_*) > 0 such that for 0 < |ε| <= ε_0 and almost every V: H on l^2(Z^d) has pure point spectrum with simple eigenvalues e_j and real normalized eigenfunctions φ_j; with x_j = a point where |φ_j| is maximal: #{j : |x_j - x| <= r} <= C_V(1+|x|)^{2d+1}(1+r)^{2d+1}; |φ_j(y)| <= C_V(1+|x_j|)^{A_0}e^{-μ|y-x_j|} with μ > 0; |e_i - e_j| >= γ_V(1+max(|x_i|,|x_j|))^{-τ} for i ≠ j, with γ_V > 0.

THEOREM F. There is ε_0(d,D_0,V_*) > 0 such that for 0 < |ε| <= ε_0, λ ≠ 0, every β in (0,1) and almost every V the following holds for all sufficiently large L = 2^i. There are a natural number A = A(β), finite sets S^(1), S^(2), ... with disjoint union S, an orthonormal basis (ψ_n)_{n in S} of l^2(Z^d) and real numbers E_n such that, with R_m := A^m L, ℓ_m := R_m^{(1+β)/2}:
 (i) for n in S^(m), ψ_n is real, supported in {R_{m-2} < |x|_∞ <= R_m} (in {|x|_∞ <= R_m} for m <= 2), and ||(H-E_n)ψ_n|| <= exp(-ℓ_{m-1}). There is a numbering (φ_n)_{n in S} of ALL eigenfunctions of H in l^2(Z^d) (real, normalized, each one occurs exactly once) with ||ψ_n - φ_n|| <= exp(-ℓ_{m-1}/3) for n in S^(m).
 Let ρ_n^0 := exp(-R_m^β) for n in S^(m).
 (ii) There is a set T_V in [1,2]^S of product Lebesgue measure >= 1 - L^{-1/2} such that for every τ in T_V, with ρ_n := τ_n ρ_n^0 > 0 for ALL n in S, there are ω in R^S and a continuous injective map U : T^S -> l^2(Z^d) with
 (iii) k·ω ≠ 0 for every finitely supported k in Z^S\{0}; |ω_n - E_n| <= exp(-R_{m-1}^β/2) for n in S^(m);
 (iv) for every θ in T^S, u(t) = U(θ + tω) is a solution of (1) in C^1(R; l^2); it is Bohr almost periodic, and the closure of its orbit is U(T^S), homeomorphic to T^S;
 (v) for EVERY n in S the Fourier-Bohr coefficient c_n of <ψ_n,u(t)> at e^{-iω_n t}, c_n = lim_{T->∞} (1/T)∫_0^T <ψ_n,u(t)>e^{iω_n t}dt, satisfies |c_n - ρ_n^{1/2}e^{-iθ_n}| <= ρ_n^{1/2}/100, and the one of <φ_n,u(t)> satisfies the same with 1/50; |U(θ)_x| <= C exp(-|x|_∞^β/3) for all x, θ; sup_θ||U(θ)|| -> 0 as L -> ∞.
(In words: a torus of full dimension; one independent frequency and one positive action for EVERY eigenfunction of H, also for those near the boundaries of the rings.)
Other scales, other constants, another basis (ψ_n) or another law for the ρ_n^0 (stretched exponential or faster) are fine, if you say which; the essential claim is that ALL eigenfunctions are excited with rationally independent frequencies.

TASK (abridged only in this line): (1) save the statement word for word with the time; (2) first check whether it could be false; (3) prove it completely, or prove the strongest version possible and say exactly what is missing; (4) reread as a hostile referee: which quantities depend on which part of V and of τ; the modes near the boundary of two rings; the small divisor conditions and their measure; the boundary terms; constants that must not depend on the step or on the number of modes; the limit; the limit equation; that every eigenfunction of H is reached. Verdict separately for (i), (ii)-(iv) and (v). Interim state at about 20:15 UTC, finish by 23:15 UTC. Report to the coordinator only. No repository, no web search for the statement, no git, no other agents.

## A. Verdicts and overview

**Verdicts.** (i): RECONSTRUCTED. (ii)-(iv): RECONSTRUCTED. (v): RECONSTRUCTED (with C = 1). The statement is true, with the scales and the law ρ_n^0 = exp(-R_m^β) as written; choice of A: the least natural number with A^β >= 1000. Black boxes: (P5) for all parts; (P2)-(P4) only for the numbering of the eigenfunctions in (i). Sections 1-8 are a complete proof, which quotes from BLIND-E.md exactly what is listed in 1.2; section 9 is the hostile rereading. (Complete text first saved 18:32 UTC, reread and corrected until 18:45 UTC.)

**Could it be false?** The points where it could fail, and why it does not:
 1. Modes near the boundary of two rings are coupled with the strength ε, which is not small compared with their gaps. They cannot be excited at the stage of the inner ring. They are excited one stage LATER, after the interface has been diagonalized, and then all have the small amplitude of the outer ring.
 2. In the meantime the torus of the first m rings acts on the outer modes of the ring B_m, through terms of order 3, 4, ... in these modes with coefficients depending on the old angles. When these modes are excited with actions ρ_{(m+1)} << ρ_{(m)}, such terms are much larger than ρ_{(m+1)} times any small divisor of the new stage. So a Birkhoff normal form of high fixed order 𝔪 AROUND THE OLD TORUS is necessary (Lemma F6), with divisors k·ω+l·μ, |l|_1 <= 𝔪, and it must not destroy the twist. This works because (a) all angle dependent terms left at stage m are <= e^{-94X_m} on a domain whose size e^{-(5/8)X_m} is not shrunk by the KAM steps of the stage (X_m = R_m^β, ρ_{(m)} = e^{-X_m}); (b) ρ_{(m+1)} = ρ_{(m)}^b with a LARGE b = A^β, so all losses e^{CX_m} are negligible for the new modes. This is why large ratios A of the rings are taken.
 3. Neither V nor τ alone removes the resonances of k·ω (BLIND-E.md, section A). The identity G = 𝖯𝖯^T, 𝖯 = (ψ_n(x)^2)_{n,x}, again shows that k·ω moves with V or with τ (Lemma F9). Here it must hold for boundary modes too, although their actions first appear in the normal form of stage m as unexcited modes and become parameters at stage m+1: the rows of the twist matrix are transported from one stage to the next (Lemma F8).
 4. A pointwise lower bound for |<ψ_n,u(t)>| cannot be expected for all n: a boundary mode of B_m with action ρ_{(m+1)} is also driven by the torus of B_m, with other frequencies and with an amplitude of the order ρ_{(m)}^{3/2} >> ρ_{(m+1)}^{1/2}. The theorem claims only the Fourier-Bohr coefficient at ω_n, and this one is not changed by the driving terms.
 5. "All eigenfunctions": the approximate eigenfunctions ψ_n form an orthonormal basis; with (P2)-(P4) each one is close to exactly one φ_j, and completeness shows that no φ_j is missed (Lemma F4).

**Idea of the induction.** Stage m: the equation on the box Λ_m, with an almost invariant torus carrying ALL modes of Λ_m except the outer modes O_m (centres at distance <= ℓ_m/2 from the outside), and with a normal form for the modes of O_m. The modes closer than ℓ_m/4 to the outside are exactly untouched. Stage m -> m+1: (a) coupling with the ring B_{m+1}, diagonalization of the interface; now all modes of O_m and B_{m+1} are small new variables; (b) Birkhoff normal form in the new variables, around the old torus; (c) action-angle variables for all new modes except O_{m+1}; (d) finitely many KAM steps on a fixed domain, which make the terms of order <= 2 smaller than e^{-100X_{m+2}} (with one small divisor condition (SD_{m+1}) for this stage and for the Birkhoff step of the next one).

**Order of the proof.** F1-F4 (linear operator and (i)), section 3 (induction statement), F5 (coupling), F6 (Birkhoff), F7 (KAM), F8-F10 (twist, dichotomy, measure), section 7 (almost every V), section 8 (limit: (ii)-(v)).

**Order of the choices.** d,D_0,V_* -> ε_0; then ε, β, λ; absolute constants B = 100, 𝔪 = 300; A, b, i_* from β; the constants of (P5) for M = 𝔪; then C_6, C_8, C; then L >= L_* (deterministic), L >= L(V) (random). ψ_n, E_n, S^(m) depend on V, L, β, ε, not on τ, λ.
[END OF PART 1 OF 7]

TASK 4 (THEOREM F), BLIND-F.md, PART 2 OF 7 (sections 1, 2).
=====================================================================
## 1. Quotations and parameters

**1.1 Notation.** |x| = |x|_1, dist = distance for |.|_1. Λ_m := {|x|_∞ <= R_m} (m >= 1), Λ_0 := ∅, B_m := Λ_m \ Λ_{m-1}; R_m = A^mL for m >= 0. H_Λ = restriction of H to l^2(Λ), zero boundary condition; x~y means |x-y| = 1; a·b := Σa_xb_x (bilinear). 𝒩_m := {(m,i) : 1 <= i <= |B_m|}, 𝒩 := ∪𝒩_m, m(n) := m for n ∈ 𝒩_m. Prob = probability. 𝔓(p^0,ϰ) := {p complex vector : |p-p^0|_∞ < ϰ}. |B_m|, |Λ_m| <= (3R_m)^d.
The real normalized eigenfunctions of H_{B_m} are called χ_n, their eigenvalues Ê_n (n ∈ 𝒩_m; Ê_{(m,i)} = i-th eigenvalue). [In BLIND-E.md they are called ψ_n, E_n. Here ψ_n, E_n are the final objects of Theorem F, defined in 2.3.]

**1.2 Quoted from BLIND-E.md** (there R_m = 2^mL; the value of R_{m+1}/R_m is not used in the proofs of the quoted statements).
 [Q1] = (1.1): there is ε_0(d,D_0,V_*) > 0 such that for |ε| <= ε_0 and all finite Λ: 𝔼Q_Λ(x,y) <= C_2e^{-5|x-y|}, where Q_Λ(x,y) = Σ_a|v_a(x)||v_a(y)|, (v_a) = orthonormal real eigenvectors of H_Λ.
 [Q2] = (1.2): if f is analytic and |f| <= F on {|p-p^0|_∞ < R}, then |f(p)-f(p^0)| <= 2F|p-p^0|_∞/R (no dependence on the number of variables).
 [Q3] = 2.2 (centres). Let V satisfy (𝓛1) below. There are centres x_n ∈ B_m (n ∈ 𝒩_m), defined by a threshold rule, Borel functions of V|_{B_m}, with
  (1.1) |χ_n(x)| <= R_m^Ce^{-5|x-x_n|};
  and there are a number t(V) ∈ {1,...,w_m}, w_m := |B_m|^2+1, and υ_m >= R_m^{-C} such that: if V, V' satisfy (𝓛1), t(V) = t(V') and ||χ_n(V)(x)|-|χ_n(V')(x)|| < υ_m for all n,x, then V and V' have the same centre data 𝔡_m := (x_n)_{n∈𝒩_m}.
 [Q4] = Lemma E2. Let C_8 be large, V^0 ∈ R^{B_m} satisfy (𝓛1), (𝓛2) below, with centres x_n. For V ∈ C^{B_m}, |V-V^0|_∞ < R_m^{-C_8}, there are analytic Ê_n(V), χ_n(V) with H_{B_m}(V)χ_n = Ê_nχ_n, χ_n·χ_{n'} = δ_{nn'}; for real V, Ê_n is the i-th eigenvalue, χ_n is real and normalized (unique up to the sign); ∂_{V_x}Ê_n = χ_n(x)^2; |χ_n(V)(x)| <= R_m^Ce^{-2|x-x_n|}; the matrix 𝒲_m with the columns χ_n satisfies 𝒲_m^T𝒲_m = 1, ||𝒲_m|| <= 2, ||𝒲_m(V)-𝒲_m(V^0)|| <= R_m^C|V-V^0|_∞.
 [Q5] = (3.2) (counting). Let q = (d+1)/β. For weights X_m = const·R_m^β, u ∈ (0,1], K >= 1 and k ∈ Z^𝒩 finitely supported: Σ_kexp(-uΣ_nX_{m(n)}|k_n|) <= exp(Cu^{-q}), #{k : Σ_nX_{m(n)}|k_n| <= K} <= exp(2CK^{q/(q+1)}).
 [Q6] = section 4 of BLIND.md, as quoted in BLIND-E.md: (1) is u' = -i∂_ū𝓗, 𝓗(u,ū) = (Hu)·ū+(λ/2)Σ_x(u_xū_x)^2; bracket {G,F} = G_θ·F_I-G_I·F_θ-iG_z·F_z̄+iG_z̄·F_z; the canonical maps (α) z = Sζ, z̄ = Sζ̄ with S^TS = 1; (β) q = (ρ+I)^{1/2}e^{-iθ}, q̄ = (ρ+I)^{1/2}e^{iθ}; (γ) time-one maps of Hamiltonian flows; "real", "gauge equivariant".
ε_0 := the smaller one of the numbers ε_0 in [Q1] and in (P2)-(P4). From now on 0 < |ε| <= ε_0.

**1.3 Constants.** A := the least natural number with A^β >= 1000, b := A^β. As (A-1)^β < 1000 and A <= 2(A-1): 1000 <= b <= 2000. B := 100, 𝔪 := 300; i_* := the least integer with (3/2)^{i_*}(B-1) >= (3/2)Bb (so i_* <= 20). "C" denotes constants >= 1 depending on d,D_0,V_*,ε,β,λ and on the constants of (P5) for M = 𝔪, never on m, L, V, τ; L >= L_* with L_* depending on the same quantities.

**1.4 Parameters** (deterministic), m >= 0: X_m := R_m^β, so X_{m+1} = bX_m;
 ρ_{(m)} := e^{-X_m};  h_m := BX_{m+1};  g_m := R_m^{-C_6};  γ_m := e^{-3X_m};  ϰ_m := e^{-4X_m};  r_m := e^{-(5/8)X_m};  s_m := e^{-10X_m};
 δ_m := 1/(40(4i_*+1)m^2) (m >= 1);  K_m := 32𝔪BX_{m+1}/δ_{m+1};
 σ_0 := 1/8, σ_{m,i} := σ_{m-1}-δ_m-4iδ_m (0 <= i <= i_*), σ_m := σ_{m,i_*}. As Σ_m(4i_*+1)δ_m < 1/16, all these numbers are in [1/16,1/8].
(1.2) *Sub-exponential factors.* If L >= L_*, then for all m >= 0 each of the following numbers is <= e^{X_m/1000}: every polynomial factor R_{m+2}^C occurring below, |λ|, 1/|λ|, numerical constants (also those depending on 𝔪,B,i_*), 1/δ_{m+2}, K_{m+1}, and for m >= 1 the number of k ∈ Z^{𝒩_1∪...∪𝒩_m} with Σ_nX_{m(n)}|k_n| <= K_m, and Θ_m := Σ_{k∈Z^{𝒩_1∪...∪𝒩_m}}exp(-(δ_{m+1}/(8𝔪))Σ_nX_{m(n)}|k_n|). "By (1.2)" means: a product of at most ten such numbers is <= 𝔢_m := e^{X_m/100}. [X_m = b^mL^β, whereas log R_{m+2} = log L+(m+2)log A, log Θ_m <= C(m+1)^{2q}, and the logarithm of the number of k is <= C((m+1)^2X_{m+1})^{q/(q+1)}, by [Q5].]
(1.3) Because β < (1+β)/2 < 1: R_{m+2}^Ce^{-ℓ_m/8} <= e^{-4BX_{m+2}} (so h_{m+1}+1 <= ℓ_m/16), 2(𝔪+i_*+2)h_m <= ℓ_m/16 for m >= 0, and 8ℓ_m <= R_m for m >= 1.

## 2. The linear operator

**2.1 The condition (𝓛_m)**, m >= 1, on V restricted to B_{m-1}∪B_m (to B_1 for m = 1):
 (𝓛1) Q_{B_m}(x,y) <= R_m^{2d+4}e^{-5|x-y|} for all x,y ∈ B_m;
 (𝓛2) |Σ_ic_iE_i| >= g_m for all c ∈ Z^{|B_m|}\{0} with Σ|c_i| <= 𝔪, where E_1,E_2,... are the eigenvalues of H_{B_m};
 (𝓛3) (only for m >= 2) the same for the eigenvalues of H_{B_{m-1}∪B_m}.

**Lemma F1.** If C_6 is large, then Prob((𝓛_m) fails) <= R_m^{-3} for all m >= 1 (L >= L_*).
Proof. (𝓛1): Chebyshev and [Q1] give <= |B_m|^2C_2R_m^{-2d-4} <= CR_m^{-4}. (𝓛2), (𝓛3): B_m is a cube (m = 1) or a cubic annulus of thickness >= R_m/2 >= L_0, B_{m-1}∪B_m is the cube Λ_2 or a union of two neighbouring annuli. The non-zero components of c form one of at most C vectors in Z^j, j <= 𝔪, of length >= 1; for each of them (P5) with M = 𝔪, η = g_m gives <= CR_m^Cg_m^s, with exponents not depending on C_6. [For almost every V all eigenvalues of these matrices are simple, because the discriminant is a polynomial in V which does not vanish identically; so the word "different" in (P5) is no restriction.] ∎

**2.2 Zones.** Let V satisfy (𝓛_m) for the m which occur. For n ∈ 𝒩_m: d_n^+ := dist(x_n,Z^d\Λ_m), d_n^- := dist(x_n,Λ_{m-1}) (:= ∞ for m = 1). For m >= 1
 O_m := {n ∈ 𝒩_m : d_n^+ <= ℓ_m/2} (outer modes),  𝒫_m := {n ∈ 𝒩_m : ℓ_m/4 < d_n^+ <= ℓ_m/2},
 𝒥_m := {n ∈ 𝒩_m : d_n^+ <= ℓ_m/4} ∪ {n ∈ 𝒩_{m+1} : d_n^- <= ℓ_m/4} (interface modes);  O_0 := 𝒫_0 := 𝒥_0 := ∅.
 S^(m) := O_{m-1} ∪ (𝒩_m\O_m), m >= 1.
So O_m = 𝒫_m ∪ (𝒥_m∩𝒩_m); the sets S^(m) are finite, disjoint, and their union is S := 𝒩; S^(<=m) := S^(1)∪...∪S^(m) = (𝒩_1∪...∪𝒩_m)\O_m; 𝒥_{m-1} ⊂ S^(m) by (1.3), and the 𝒥_m are disjoint. Let j(n) be the number j with n ∈ S^(j); m(n) <= j(n) <= m(n)+1.

**Lemma F2 (interfaces;** this is Lemma E3 with other thresholds). Let m >= 1, V^0 ∈ R^{B_m∪B_{m+1}} satisfy (𝓛_m), (𝓛_{m+1}). For V ∈ C^{B_m∪B_{m+1}}, |V-V^0|_∞ < R_{m+1}^{-C_8}, let 𝒲 := 𝒲_m⊕𝒲_{m+1}, M' := 𝒲^TH_{B_m∪B_{m+1}}(V)𝒲, M_𝒥 := the 𝒥_m×𝒥_m-block of M'.
 (a) M' = diag(Ê_n)+εϖ, ϖ_{nn'} = Σ_{x∈B_m,y∈B_{m+1},x~y}χ_n(x)χ_{n'}(y) for n ∈ 𝒩_m, n' ∈ 𝒩_{m+1} (symmetric, 0 inside one ring). Unless n,n' ∈ 𝒥_m, |ϖ_{nn'}| <= R_{m+1}^Ce^{-ℓ_m/2}, and at V = V^0 even <= R_{m+1}^Ce^{-(5/4)ℓ_m}.
 (b) There are analytic μ_c^𝒥(V) (c ∈ 𝒥_m) and a matrix Ω_m(V) on C^{𝒥_m} with Ω_m^TΩ_m = 1, ||Ω_m|| <= 2, Ω_m^TM_𝒥Ω_m = diag(μ_c^𝒥), |μ_c^𝒥(V)-μ_c^𝒥(V^0)| <= R_{m+1}^C|V-V^0|_∞. For real V the μ_c^𝒥 are the eigenvalues of M_𝒥, numbered increasingly in a fixed order of 𝒥_m, and Ω_m is real orthogonal, unique up to the signs of its columns.
 (c) For real V, |V-V^0|_∞ < R_{m+1}^{-C_8}/2, and x ∈ B_m∪B_{m+1}: |∂_{V_x}μ_c^𝒥-(𝒲Ω_me_c)(x)^2| <= R_{m+1}^Ce^{-ℓ_m/2} (e_c = unit vector).
 (d) Put E^♮_n := μ_n^𝒥 for n ∈ 𝒥_m, E^♮_n := Ê_n for the other n ∈ 𝒩_m∪𝒩_{m+1}. At V^0: |l·E^♮| >= (3/4)g_{m+1} for all 0 ≠ l ∈ Z^{𝒩_m∪𝒩_{m+1}} with |l|_1 <= 𝔪.
Proof. (a) If x ∈ B_m has a neighbour in B_{m+1}, then |x-x_n| >= d_n^+-1 >= ℓ_m/4-1 for n ∈ 𝒩_m\𝒥_m; use the rate 2 of [Q4], or the rate 5 of (1.1) at V^0; the same for y ∈ B_{m+1}, n' ∈ 𝒩_{m+1}\𝒥_m. (d) M'(V^0) has the eigenvalues of H_{B_m∪B_{m+1}}(V^0) and differs from M_𝒥⊕diag(Ê_n)_{n∉𝒥_m} by a matrix of norm <= R_{m+1}^Ce^{-(5/4)ℓ_m}. By Weyl's inequality there is a bijection from 𝒩_m∪𝒩_{m+1} to the set of eigenvalues of H_{B_m∪B_{m+1}}(V^0) which moves each E^♮_n by at most this amount; now (𝓛3) for m+1. (b) By (d) with l = e_c-e_{c'} the gaps of M_𝒥(V^0) are >= (3/4)g_{m+1}; ||M_𝒥(V)-M_𝒥(V^0)|| <= R_{m+1}^C|V-V^0|_∞; Riesz projections as in Lemma E2, C_8 large. (c) v := Ω_me_c, extended by 0. With the antisymmetric matrix Σ := 𝒲^T∂_{V_x}𝒲 we have ∂_{V_x}M' = 𝒲^T|x><x|𝒲+M'Σ-ΣM', so ∂_{V_x}μ_c^𝒥 = v·(∂_{V_x}M')v = (𝒲v)(x)^2+2(Σv)·(M'v). Here M'v = μ_c^𝒥v+w, ||w|| <= R_{m+1}^Ce^{-ℓ_m/2} by (a), (Σv)·v = 0, ||Σ|| <= R_{m+1}^C. ∎

**2.3 The basis.** For n ∈ 𝒥_m (m >= 1): ψ_n := 𝒲Ω_me_n = Σ_{b∈𝒥_m}(Ω_m)_{bn}χ_b, E_n := μ_n^𝒥. For all other n ∈ S = 𝒩: ψ_n := χ_n, E_n := Ê_n. (ψ_n)_{n∈S} is an orthonormal basis of l^2(Z^d), because the matrices 𝒲_m, Ω_m are orthogonal and the 𝒥_m are disjoint. By (1.1), for n ∈ 𝒥_m
 (2.1) |ψ_n(x)| <= R_{m+1}^Cexp(-5(t(x)-ℓ_m/4)),  t(x) := dist(x,Z^d\Λ_m) for x ∈ B_m, := dist(x,Λ_m) for x ∈ B_{m+1}, and ψ_n = 0 elsewhere.

**Lemma F3.** Let V satisfy (𝓛_m) for all m. For n ∈ S^(m), ψ_n is real, supported in B_{m-1}∪B_m (B_0 := ∅), and ||(H-E_n)ψ_n|| <= exp(-ℓ_{m-1}).
Proof. If n ∈ 𝒩_m\(O_m∪𝒥_{m-1}), then ψ_n = χ_n, and (H-E_n)χ_n consists of the bonds leaving B_m; x_n has distance > ℓ_m/2 from the outside and > ℓ_{m-1}/4 from Λ_{m-1}; so the norm is <= R_m^Ce^{-(5/4)ℓ_{m-1}} by (1.1) (for m = 1 there is no inner boundary: <= R_1^Ce^{-(5/2)ℓ_1}). The same for n ∈ 𝒫_{m-1} in the ring B_{m-1}, where d_n^+ > ℓ_{m-1}/4, d_n^- >= R_{m-1}/4. If n ∈ 𝒥_{m-1}, then (H_{B_{m-1}∪B_m}-E_n)ψ_n = 𝒲(M'-E_n)Ω_{m-1}e_n has norm <= R_m^Ce^{-(5/4)ℓ_{m-1}} by Lemma F2(a), and the bonds leaving B_{m-1}∪B_m are at distance >= R_{m-1}/4 from the interface, so (2.1) applies. Finally R_m^Ce^{-ℓ_{m-1}/4} <= 1 by (1.3). ∎
As B_{m-1}∪B_m = {R_{m-2} < |x|_∞ <= R_m} for m >= 3 and ⊂ Λ_m for m <= 2, this is the first half of (i).

**2.4 Lemma F4 (all eigenfunctions of H).** Let V be such that (P2)-(P4) hold. There is L_1(V) such that, if L >= L_1(V) and (𝓛_m) holds for all m >= 1, there is a numbering (φ_n)_{n∈S} of all eigenfunctions of H (real, normalized, each one occurring exactly once) with ||ψ_n-φ_n|| <= exp(-ℓ_{m-1}/3) for n ∈ S^(m).
Proof. Write τ_V, μ_V for the numbers τ, μ in (P2)-(P4), φ_j for the eigenfunctions there. Let n ∈ S^(m), a_j := φ_j·ψ_n; Σ_ja_j^2 = 1. 
 *Far j:* |x_j| >= R_m^2. For y ∈ Λ_m we have |y-x_j| >= |x_j|-dR_m >= |x_j|/2+R_m^2/4 (L >= 4d), so a_j^2 <= Σ_{y∈Λ_m}φ_j(y)^2 <= (3R_m)^dC_V^2(1+|x_j|)^{2A_0}e^{-μ_V|x_j|-μ_VR_m^2/2}; by the counting bound in (P2) (with x = 0) Σ_j(1+|x_j|)^{2A_0}e^{-μ_V|x_j|} < ∞; so Σ_{far}a_j^2 <= C'_VR_m^Ce^{-μ_VR_m^2/2}. 
 *Near j:* |x_j| < R_m^2. Two near eigenvalues have a distance >= 2G_m := γ_V(1+R_m^2)^{-τ_V}; so |e_j-E_n| < G_m for at most one near j. As Σ_j(e_j-E_n)^2a_j^2 = ||(H-E_n)ψ_n||^2 <= e^{-2ℓ_{m-1}}, the other near j have Σa_j^2 <= G_m^{-2}e^{-2ℓ_{m-1}}. 
 For L >= L_1(V) both sums together are <= (1/2)e^{-ℓ_{m-1}} for all m >= 1 (ℓ_{m-1} is a positive power of R_m up to a factor depending on A, and ℓ_{m-1} <= R_m). So there is exactly one j =: j(n) with a_j^2 >= 1-(1/2)e^{-ℓ_{m-1}}. Choose the sign of φ_{j(n)} such that a_{j(n)} > 0. Then ||ψ_n-φ_{j(n)}||^2 = 2(1-a_{j(n)}) <= 2(1-a_{j(n)}^2) <= e^{-ℓ_{m-1}}, so ||ψ_n-φ_{j(n)}|| <= e^{-ℓ_{m-1}/2}. 
 *Injective:* if j(n) = j(n') =: j, n ≠ n', then ψ_n and ψ_{n'} are both close to ±φ_j, but ψ_n·ψ_{n'} = 0: impossible. [So the choice of the signs is consistent.] 
 *Surjective:* suppose φ_j is not of the form φ_{j(n)}, n ∈ S. Then φ_j·φ_{j(n)} = 0 for all n, and by completeness of (ψ_n) 1 = ||φ_j||^2 = Σ_{n∈S}(φ_j·ψ_n)^2 = Σ_{n∈S}(φ_j·(ψ_n-φ_{j(n)}))^2 <= Σ_m|S^(m)|e^{-ℓ_{m-1}} < 1 for L >= L_1(V): impossible. Put φ_n := φ_{j(n)}. ∎
[END OF PART 2 OF 7]

TASK 4 (THEOREM F), BLIND-F.md, PART 3 OF 7 (section 3, and 4.1).
=====================================================================
## 3. The induction statement

**3.1 Hamiltonians.** For n ∈ 𝒩_m let χ̃_n(x) := χ_n(x) if |x-x_n| <= h_m, := 0 otherwise; |χ_n(x)-χ̃_n(x)| <= R_m^Ce^{-2h_m}. For u,ū ∈ C^{Λ_m} (independent variables) and x ∈ B_m let ũ_x := Σ_{n∈𝒩_m}(χ_n·u)χ̃_n(x), ũ̄_x := Σ_{n∈𝒩_m}(χ_n·ū)χ̃_n(x). Let 𝓗_0 := 0 and
 𝓗_m := (H_{Λ_{m-1}}u)·ū+(λ/2)Σ_{x∈Λ_{m-1}}(u_xū_x)^2+(H_{B_m}u)·ū+εΣ_{x∈Λ_{m-1},y∈B_m,x~y}(u_xũ̄_y+ũ_yū_x)+Q_m,  Q_m := (λ/2)Σ_{x∈B_m}(ũ_xũ̄_x)^2.
This is the Hamiltonian of (1) in the box Λ_m, except that in the last two terms the field on B_m is computed with the truncated χ̃_n. Hence
 (3.1) 𝓗_{m+1} = 𝓗_m+(H_{B_{m+1}}u)·ū+Q_{m+1}+εΣ_{x∈B_m,y∈B_{m+1},x~y}(u_xũ̄_y+ũ_yū_x)+Err_m,
  Err_m := εΣ_{x∈Λ_{m-1},y∈B_m,x~y}(u_x(ū_y-ũ̄_y)+(u_y-ũ_y)ū_x)+(λ/2)Σ_{x∈B_m}[(u_xū_x)^2-(ũ_xũ̄_x)^2],  Err_0 := 0.

**3.2 Layers at the outer boundary of B_m.** B_m^∂ := {x ∈ B_m : dist(x,Z^d\Λ_m) <= (3/8)ℓ_m-h_m}; Q_m = Q_m^{in}+Q_m^∂, where Q_m^{in} has the sites x ∈ B_m\B_m^∂ and Q_m^∂ the sites x ∈ B_m^∂.
 𝒵_m^i := {a ∈ O_m : d_a^+ > (3/8)ℓ_m-2ih_m}, i = 0,1,2,...  By (1.3) 𝒵_m^i ⊂ {a ∈ O_m : d_a^+ > (5/16)ℓ_m} ⊂ 𝒫_m for i <= 𝔪+i_*+2.
 (3.2) As dist is 1-Lipschitz: (a) x ∈ B_m^∂, χ̃_n(x) ≠ 0 imply n ∈ O_m; (b) x ∈ B_m\B_m^∂, χ̃_n(x) ≠ 0 imply n ∉ O_m\𝒵_m^1; (c) χ̃_n(x) ≠ 0 ≠ χ̃_{n'}(x), n ∉ O_m\𝒵_m^i imply n' ∉ O_m\𝒵_m^{i+1}.
So Q_m^∂ is a homogeneous polynomial of degree 4 in the components χ_a·u, χ_a·ū with a ∈ O_m only.

**3.3 Variables, domains, order.** Stage m has the variables θ,I ∈ C^{S^(<=m)} (excited modes) and z,z̄ ∈ C^{O_m} (normal modes); J_a := z_az̄_a. Domains:
 D_m(σ,r) := {|Im θ_n| < σX_{j(n)}, |I_n| < r^2 (n ∈ S^(<=m)); |z_a|, |z̄_a| < r (a ∈ O_m)}.
All functions of θ are 2π-periodic in each θ_n, for maps this refers to (θ-component)-θ and to the other components. For k ∈ Z^{S^(<=m)}: |k|_w := Σ_nX_{j(n)}|k_n| >= Σ_nX_{m(n)}|k_n| >= Σ_n|k_n|. An analytic f on such a domain has Fourier coefficients (in θ) with |f_k| <= e^{-σ|k|_w}sup|f|.
*Order:* I_n has order 2, z_a and z̄_a have order 1, θ_n has order 0: f(θ,ζ^2I,ζz,ζz̄) = Σ_iζ^if^{(i)}; f^{<=2} := f^{(0)}+f^{(1)}+f^{(2)}, f^{>=3} := f-f^{<=2}; "order >= i" means f^{(i')} = 0 for i' < i. On D_m(σ,r): |f^{(i)}| <= sup|f|. If f, g have order >= i, >= i', then {f,g} has order >= i+i'-2.
 (3.3) (Schwarz) If f has order >= i and |f| <= F on D_m(σ,r), then |f| <= t^iF on D_m(σ,tr), 0 < t < 1.
The same language is used in section 4 with other variables q,q̄ (of order 1) instead of z,z̄.

**3.4 Good parameters.** p = (V,τ), τ ∈ [1,2]^S; p|_m := (V|_{Λ_m},(τ_n)_{m(n)<=m}). ρ_n := τ_nρ_{(j(n))}, ρ^{(m)} := (ρ_n)_{n∈S^(m)}. 𝒢_0 := set of all p; for m >= 1
 𝒢'_m := {p ∈ 𝒢_{m-1} : (𝓛_m) holds},  𝒢_m := {p ∈ 𝒢'_m : (SD_m) holds}  (conditions on p|_m);
 (SD_m) |k·ω^{(m,0)}+l·μ^{(m,0)}| >= γ_m for all k ∈ Z^{S^(<=m)}\{0} with |k|_w <= K_m and all l ∈ Z^{𝒫_m} with |l|_1 <= 𝔪; here ω^{(m,0)}, μ^{(m,0)} are the frequencies of 𝒮(m,0) below, constructed with the base point p and taken at p.

**3.5 The statement 𝒮(m,i)**, m >= 1, 0 <= i <= i_*. Let p^0 ∈ 𝒢'_m if i = 0, p^0 ∈ 𝒢_m if i >= 1. Index sets and centres are those of p^0. 𝔓 := 𝔓(p^0,ϰ_{m-1}) if i = 0, := 𝔓(p^0,ϰ_m) if i >= 1. r_{m,i} := (2-i/i_*)r_m. There is a map Ψ_{m,i}: D_m(σ_{m,i},r_{m,i})×𝔓 -> C^{Λ_m}×C^{Λ_m}, (y,p) -> (u,ū), analytic, canonical for each p, gauge equivariant, mapping real points to real points for real p, such that
 (S1) 𝓗_m∘Ψ_{m,i} = const(p)+Σ_{n∈S^(<=m)}ω_n^{(m,i)}I_n+Σ_{a∈O_m}μ_a^{(m,i)}J_a+𝒯_m(I,J)+Q_m^∂(z,z̄)+P_{m,i}(θ,I,z,z̄);
 (S2) 𝒯_m is a polynomial in (I,J), not depending on i, of order >= 4; |𝒯_m|, |Q_m^∂| <= 𝔢_mr_m^4 on D_m(1/8,2r_m); |P_{m,i}^{<=2}| <= ϵ_{m,i} := max(exp(-(3/2)^i(B-1)X_m), exp(-(3/2)BX_{m+1})), |P_{m,i}^{>=3}| <= e^{-(B-6)X_m};
 (S3) apart from θ,I, the functions 𝒯_m, P_{m,i} depend only on z_a,z̄_a with a ∈ 𝒵_m^{𝔪+i}. For a ∈ O_m put δ_a := χ_a·u-z_a, δ̄_a := χ_a·ū-z̄_a (functions of (y,p)). Then δ_a = δ̄_a = 0 for a ∉ 𝒵_m^{𝔪+i}, and |δ_a|, |δ̄_a| <= 10^{-3}r_m for all a ∈ O_m;
 (S4) in the range of Ψ_{m,i}: ||u|_{B_j}||, ||ū|_{B_j}|| <= e^{-X_j/3} for 1 <= j <= m;
 (S5) for n ∈ S^(<=m) and a ∈ O_m
  ω_n^{(m,i)} = E_n+Σ_{m(n)<=j<=m}ξ_n^{(j)}+Σ_{(j,i')<(m,i),j>=m(n)}ν_n^{(j,i')},  μ_a^{(m,i)} = Ê_a+ξ_a^{(m)}+Σ_{i'<i}ν_a^{(m,i')}
  (0 <= i' < i_*, lexicographic order), with vectors ξ^{(j)}, ν^{(j,i')} ∈ C^{S^(<=j)∪O_j} which depend only on p|_j and are real for real p; ξ^{(j)} is analytic on 𝔓(p^0,ϰ_{j-1}), ν^{(j,i')} on 𝔓(p^0,ϰ_j);
  |ξ_n^{(j)}| <= ρ_{(j)}^{3/4},  |ν_n^{(j,i')}| <= e^{-95X_j},  ξ_a^{(j)} = ν_a^{(j,i')} = 0 for a ∈ O_j\𝒫_j;
 (S6) if p^0 and p^1 are both admissible as base points and have the same centre data 𝔡_1,...,𝔡_m, then at every real p which belongs to both polydiscs the frequencies ω^{(m,i)}, μ^{(m,i)} constructed from p^0 and from p^1 coincide.
Notation for i = i_*: 𝒮(m), Ψ_m, P_m, ω^{(m)}, μ^{(m)}, D_m := D_m(σ_m,r_m). By the choice of i_*, ϵ_{m,i_*} = exp(-(3/2)BX_{m+1}). 𝒮(0) is the empty statement (no variables, 𝓗_0 = 𝒯_0 = P_0 = 0).
*Remarks.* In (S5), E_n for n ∈ 𝒥_j∩𝒩_j is μ_n^𝒥, and the shifts ξ_n^{(j)}, ν_n^{(j,i')} vanish: the coupling of these modes with B_{j+1} is put in at stage j+1. All shifts of stage j are functions on 𝔓(p^0,ϰ_{j-1}) resp. 𝔓(p^0,ϰ_j).

## 4. From stage m to stage m+1: coupling, Birkhoff normal form around the torus, new angles

Let m >= 0, p^0 ∈ 𝒢'_{m+1}, and let 𝒮(m) hold with the base point p^0. Everything is considered on 𝔓(p^0,ϰ_m).

**4.1 Coupling.** 𝒬_{m+1} := O_m∪𝒩_{m+1} = S^(m+1)∪O_{m+1}. Variables: θ,I ∈ C^{S^(<=m)}, q,q̄ ∈ C^{𝒬_{m+1}}, J_c := q_cq̄_c, on Δ(σ,s) := {|Im θ_n| < σX_{j(n)}, |I_n| < s^2, |q_c|, |q̄_c| < s}. All modes of O_m and of the new ring are now small variables of the same kind.
Let Ω̂ be the matrix on C^{𝒬_{m+1}} which is Ω_m on C^{𝒥_m} and the identity on the other coordinates; v := Ω̂q, v̄ := Ω̂q̄. T_{m+1}(θ,I,q,q̄) := (u,ū) with
 (u,ū)|_{Λ_m} := Ψ_m(θ,I,(v_a)_{a∈O_m},(v̄_a)_{a∈O_m}),  u|_{B_{m+1}} := Σ_{n∈𝒩_{m+1}}v_nχ_n,  ū|_{B_{m+1}} := Σ_{n∈𝒩_{m+1}}v̄_nχ_n.
On Δ(σ_m,2s_m) we have |v_c| <= R_{m+1}^Cs_m < r_m, so T_{m+1} is defined there; it is canonical ([Q6](α)). Let ψ̃_c(x) := Σ_bΩ̂_{bc}χ̃_b(x), so Σ_bv_bχ̃_b(x) = Σ_cq_cψ̃_c(x) (for x ∈ B_m the sum is over b ∈ O_m), and
 𝒱_{m+1} := (λ/2)Σ_x(Σ_cq_cψ̃_c(x))^2(Σ_cq̄_cψ̃_c(x))^2, the sum over x ∈ 𝒟_{m+1} := B_m^∂∪(B_{m+1}\B_{m+1}^∂).

**Lemma F5.** On Δ(σ_m,2s_m)×𝔓(p^0,ϰ_m)
 (4.1) 𝓗_{m+1}∘T_{m+1} = const+N_0+𝒯_m(I,J)+𝒱_{m+1}+Q_{m+1}^∂+P_m+ℛ^0,  N_0 := ω^{(m)}·I+Σ_{c∈𝒬_{m+1}}μ_c^♮J_c,
 with μ_c^♮ := μ_c^{(m)} for c ∈ 𝒫_m, := μ_c^𝒥 for c ∈ 𝒥_m, := Ê_c for c ∈ 𝒩_{m+1}\𝒥_m; 𝒯_m and P_m are the functions of 𝒮(m), with q_a,q̄_a in the place of z_a,z̄_a (a ∈ 𝒵_m^{𝔪+i_*}); |ℛ^0| <= e^{-(3/2)BX_{m+1}}, and ℛ^0 does not depend on the variables q_a,q̄_a, a ∈ O_{m+1}. Moreover
 (4.2) |l·μ^♮| >= g_{m+1}/2 for all 0 ≠ l ∈ Z^{𝒬_{m+1}} with |l|_1 <= 𝔪.
Proof. Insert T_{m+1} in (3.1). 
 1. 𝓗_m gives (S1) with z = (v_a)_{a∈O_m}. For a ∈ 𝒫_m, v_a = q_a. For a ∈ O_m\𝒫_m = 𝒥_m∩𝒩_m, μ_a^{(m)} = Ê_a by (S5). 
 2. (H_{B_{m+1}}u)·ū = Σ_{n∈𝒩_{m+1}}Ê_nv_nv̄_n, and Q_m^∂(v,v̄)+Q_{m+1}^{in} = 𝒱_{m+1}; in Q_{m+1}^∂ only a ∈ O_{m+1} occur, and v_a = q_a for them. 
 3. Hopping. Let x ∈ B_m, y ∈ B_{m+1}, x~y. u_x = Σ_{n∈𝒩_m}(χ_n·u)χ_n(x), all |χ_n·u| <= 1 by (S4), χ_a·u = v_a for a ∈ 𝒥_m∩𝒩_m by (S3), and the other n ∈ 𝒩_m have d_n^+ > ℓ_m/4; so u_x = Σ_{a∈𝒥_m∩𝒩_m}v_aχ_a(x)+O(R_m^Ce^{-ℓ_m/2}). In ũ_y only n ∈ 𝒩_{m+1} with |y-x_n| <= h_{m+1} occur, so d_n^- <= h_{m+1}+1 <= ℓ_m/4, n ∈ 𝒥_m. Therefore the hopping term is εΣϖ_{ab}(v_av̄_b+v_bv̄_a), a ∈ 𝒥_m∩𝒩_m, b ∈ 𝒥_m∩𝒩_{m+1}, up to R_{m+1}^C(e^{-ℓ_m/2}+e^{-2h_{m+1}}). The quadratic terms with indices in 𝒥_m add up to (M_𝒥v)·v̄ = Σ_{c∈𝒥_m}μ_c^𝒥J_c (Lemma F2). 
 4. |Err_m| <= R_m^Ce^{-2h_m} = R_m^Ce^{-2BX_{m+1}}, because all |u_x|, |ū_x|, |χ_n·u|, |χ_n·ū| are <= 1. With (1.2), (1.3) this gives (4.1). 
 (4.2): at p^0 use Lemma F2(d) (for m = 0: (𝓛2) of (𝓛_1)) and |μ_c^♮-Ê_c| <= 2ρ_{(m)}^{3/4} for c ∈ 𝒫_m (S5); from p^0 to p, μ_c^♮ changes by at most R_{m+1}^Cϰ_m+4ρ_{(m)}^{3/4}. All these numbers are << g_{m+1}/𝔪. ∎
(For m = 0: 𝒬_1 = 𝒩_1, Ω̂ = 1, ℛ^0 = 𝒯_0 = P_0 = 0.)
[END OF PART 3 OF 7]

TASK 4 (THEOREM F), BLIND-F.md, PART 4 OF 7 (4.2, 4.3: Birkhoff normal form around the old torus, new angles).
=====================================================================
**4.2 The normal form.** Put 𝒬^i := 𝒬_{m+1}\(O_{m+1}\𝒵_{m+1}^i).
**Lemma F6.** There is a map Φ^B = Φ^B_{m+1}: Δ(σ_{m+1,0},s_m)×𝔓(p^0,ϰ_m) -> Δ(σ_m,2s_m), analytic, canonical, gauge equivariant, real for real p, which neither changes nor involves q_a,q̄_a for a ∈ O_{m+1}\𝒵_{m+1}^𝔪, such that
 (4.3) 𝓗_{m+1}∘T_{m+1}∘Φ^B = const+N_0+Z_{m+1}(I,J)+Q_{m+1}^∂+W_{m+1}+ℛ_{m+1}, where
 (a) Z_{m+1} is a polynomial in (I,J) which contains only orders between 4 and 𝔪, |Z_{m+1}| <= e^{-38X_m} for |I_n|, |J_c| < s_m^2; W_{m+1} has order >= 𝔪+1, |W_{m+1}| <= e^{-38X_m}; |ℛ_{m+1}| <= 3e^{-(3/2)BX_{m+1}}; these functions depend only on θ,I and modes c ∈ 𝒬^𝔪;
 (b) Z_{m+1}^{(4)} = 𝒯_m^{(4)}+[𝒱_{m+1}]+Z^{err}, where [𝒱_{m+1}] = (λ/2)Σ_{c,c'}(2-δ_{cc'})J_cJ_{c'}Σ_{x∈𝒟_{m+1}}ψ̃_c(x)^2ψ̃_{c'}(x)^2, and Z^{err} is a quadratic form in (I,J), all second derivatives of which are <= e^{-90X_m};
 (c) if ς <= s_m/8 and y = (θ,I,q,q̄) ∈ Δ(σ_{m+1,0},ς), then y^♯ = Φ^B(y) satisfies
 (4.4) |q^♯-q|_∞, |q̄^♯-q̄|_∞ <= ς^2,  |I^♯-I|_∞ <= ς^3,  |θ^♯-θ|_∞ <= e^{-80X_m}ς+e^{6X_m}ς^2.
Proof. *Step 0: where are the angles?* Let dep(c) := d_c^+ for c ∈ 𝒫_m, dep(c) := ℓ_m/4 for the other c ∈ 𝒬_{m+1}. For i >= 3 let 𝓐_i be the space of the functions homogeneous of order i all of whose monomials e^{ik·θ}I^νq^αq̄^{α'} are of type (I) or (II); supp := {c : α_c+α'_c ≠ 0}:
 (I) dep(c) > (5/16)ℓ_m-2(i-2)h_m for all c ∈ supp;
 (II) k = 0, ν = 0, |dep(c)-dep(c')| <= 2(i-2)h_m for all c,c' ∈ supp.
 (4.5) {𝓐_i,𝓐_{i'}} ⊂ 𝓐_{i+i'-2}.
 Indeed, two monomials have a non-zero bracket only if they have a common pair of conjugate variables. (I),(I): clear. (II),(II): there is a common c, and the oscillations of dep add up. (I),(II): the second one contains no θ,I, so there is a common c; dep(c) > (5/16)ℓ_m-2(i-2)h_m, so dep > (5/16)ℓ_m-2(i-2)h_m-2(i'-2)h_m on the support of the second one: type (I).
 For i <= 𝔪 a monomial of type (I) contains only modes of 𝒫_m, by (1.3). So: *in all terms of order <= 𝔪 of class 𝓐_i which depend on the old angles, only modes of 𝒫_m occur.*
 The parts of order i >= 3 of 𝒯_m and P_m are of type (I) by (S3) and 3.2. 𝒱_{m+1} and Q_{m+1}^∂ are of type (II), in 𝓐_4: for a site x ∈ B_{m+1} only c with dep(c) = ℓ_m/4 occur. For x ∈ B_m^∂ let t = dist(x,Z^d\Λ_m): if c ∈ 𝒫_m and ψ̃_c(x) = χ̃_c(x) ≠ 0, then |dep(c)-t| <= h_m; if c ∈ 𝒥_m and ψ̃_c(x) ≠ 0, then χ̃_b(x) ≠ 0 for some b ∈ 𝒥_m∩𝒩_m, so t <= ℓ_m/4+h_m, and all c' ∈ 𝒫_m occurring at x have ℓ_m/4 < dep(c') <= ℓ_m/4+2h_m. So the oscillation is <= 2h_m.
 *Step 1: the scheme.* For 2 <= j <= 𝔪: σ^{(j)} := σ_m-(j-2)δ_{m+1}/𝔪, s^{(j)} := (2-(j-2)/𝔪)s_m, Δ^{(j)} := Δ(σ^{(j)},s^{(j)}). Claim (j): there is Φ^{(j)}: Δ^{(j)} -> Δ^{(2)}, with the properties of Φ^B, such that
  𝓗_{m+1}∘T_{m+1}∘Φ^{(j)} = const+N_0+Z^{(j)}(I,J)+Q_{m+1}^∂+W^{(j)}+ℛ^{(j)};
 Z^{(j)} has only orders 4,...,j, W^{(j)} has order >= j+1, the parts of order i of Z^{(j)}, W^{(j)} are in 𝓐_i; Z^{(j)}, W^{(j)}, ℛ^{(j)} depend only on modes of 𝒬^{j-1}; |Z^{(j)}|, |W^{(j)}| <= 3^{j-2}e^{-39X_m}; |ℛ^{(j)}| <= 2e^{-(3/2)BX_{m+1}}+(j-2)e^{-3BX_{m+1}}.
 *j = 2:* Φ^{(2)} := id, Z^{(2)} := 0, W^{(2)} := 𝒯_m+𝒱_{m+1}+P_m^{>=3}, ℛ^{(2)} := P_m^{<=2}+ℛ^0. By (3.3), (S2): |𝒯_m| <= (2s_m/r_m)^4𝔢_mr_m^4, |P_m^{>=3}| <= (2s_m/r_m)^3e^{-(B-6)X_m}, |𝒱_{m+1}| <= R_{m+1}^Cs_m^4; as s_m^4 = e^{-40X_m}, the sum is <= e^{-39X_m}.
 *j -> j+1 (2 <= j < 𝔪):* let g^{all} := the part of order j+1 of W^{(j)}, g := its part with |k|_w <= K_m, [g] := the part of g with k = 0, α = α' (a function of (I,J)). For a monomial, {N_0,e^{ik·θ}I^νq^αq̄^{α'}} = -i(k·ω^{(m)}+l·μ^♮)e^{ik·θ}I^νq^αq̄^{α'}, l := α'-α, |l|_1 <= j+1 <= 𝔪. So
  G := Σg_{k,ν,α,α'}(i(k·ω^{(m)}+l·μ^♮))^{-1}e^{ik·θ}I^νq^αq̄^{α'} (sum over the monomials of g-[g]) solves {N_0,G}+g = [g].
 *Divisors:* if k ≠ 0, the monomial is of type (I), so l ∈ Z^{𝒫_m}, μ^♮ = μ^{(m)} there, and the divisor is >= γ_m/2 by (5.1) below (a part of the induction for stage m). If k = 0, then l ≠ 0, and it is >= g_{m+1}/2 by (4.2).
 *Estimates:* divide the passage from Δ^{(j)} to Δ^{(j+1)} into four equal parts (δ_{m+1}/(4𝔪) in σ, s_m/(4𝔪) in s). By Cauchy's estimates and (1.2) (polynomially many variables and monomials; Σ_k <= Θ_m), at the cost of one part each,
 (4.6) |G| <= 𝔢_mγ_m^{-1}sup|g|,  |{A,A'}| <= 𝔢_ms_m^{-2}sup|A|sup|A'|,  |g^{all}-g| <= Θ_me^{-(δ_{m+1}/(8𝔪))K_m}R_{m+1}^Csup|W^{(j)}| <= e^{-3BX_{m+1}}.
 So |G| <= e^{-35.9X_m}, and a bracket with G costs a factor <= e^{-15X_m}. The flow Φ_j^s of G (0 <= s <= 1) displaces I_n by <= 𝔢_m|G|, θ_n by <= 𝔢_ms_m^{-2}|G|, q_c by <= 𝔢_ms_m^{-1}|G|, much less than one part; so it maps Δ^{(j+1)} into the domain of the estimates. Put Φ^{(j+1)} := Φ^{(j)}∘Φ_j^1, Z^{(j+1)} := Z^{(j)}+[g], ℛ^{(j+1)} := (g^{all}-g)+ℛ^{(j)}∘Φ_j^1,
  W^{(j+1)} := W^{(j)}-g^{all}+∫_0^1(1-s){[g]-g,G}∘Φ_j^sds+∫_0^1{Z^{(j)}+Q_{m+1}^∂+W^{(j)},G}∘Φ_j^sds.
 This is the identity A∘Φ_j^1 = A+∫{A,G}∘Φ_j^sds, N_0∘Φ_j^1 = N_0+{N_0,G}+∫(1-s){{N_0,G},G}∘Φ_j^sds. The brackets have orders >= 2j, >= j+3, >= 2j, all >= j+2; each further bracket with G raises the order by j-1 >= 1, so the part of order i of A∘Φ_j^s is a finite sum of iterated brackets, and it is in 𝓐_i by (4.5). Sizes: |W^{(j+1)}| <= 2sup|W^{(j)}|+e^{-14X_m}(...) <= 3^{j-1}e^{-39X_m}, |Z^{(j+1)}| <= |Z^{(j)}|+|W^{(j)}|. Outer layer: G depends on modes of 𝒬^{j-1} only; Q_{m+1}^∂∘Φ_j^s-Q_{m+1}^∂ contains only sites x with χ̃_a(x) ≠ 0 for some a ∈ 𝒵_{m+1}^{j-1}, so only modes of 𝒬^j by (3.2)(c). This is claim (j+1).
 Φ^B := Φ^{(𝔪)}, Z_{m+1} := Z^{(𝔪)}, W_{m+1} := W^{(𝔪)}, ℛ_{m+1} := ℛ^{(𝔪)}: (a) holds.
 *(b)* The part of order 3 of W^{(2)} is P_m^{(3)}; by gauge invariance it has no term with k = 0; so [g] = 0 for j = 2, and |G| <= 𝔢_mγ_m^{-1}|P_m^{(3)}| for j = 2. [.] of the part of order 4 of W^{(3)} is Z_{m+1}^{(4)}; this part is 𝒯_m^{(4)}+𝒱_{m+1}+P_m^{(4)}+(1/2){-g,G}+{P_m^{(3)},G}. By (3.3), (S2) |P_m^{(4)}| <= (2s_m/r_m)^4e^{-94X_m} <= s_m^4e^{-91X_m}/3, and the brackets are <= 2𝔢_ms_m^{-2}𝔢_mγ_m^{-1}|P_m^{(3)}|^2 <= e^{24X_m}(8s_m^3r_m^{-3}e^{-94X_m})^2 <= s_m^4e^{-100X_m}. So |Z^{err}| <= s_m^4e^{-91X_m} for |I_n|,|J_c| < s_m^2; Cauchy. In 𝒱_{m+1} the monomial q_{c1}q_{c2}q̄_{c3}q̄_{c4} is resonant iff {c1,c2} = {c3,c4}: two possibilities if c1 ≠ c2, one if c1 = c2.
 *(c)* G =: G_j is homogeneous of order j+1, so its derivatives in q̄_c, θ_n, I_n have orders j, j+1, j-1. On Δ(.,2ς), with 4ς/s_m <= 1/2: |∂_{q̄}G_j| <= (4ς/s_m)^2𝔢_ms_m^{-1}|G_j| <= e^{-5X_m}ς^2, |∂_θG_j| <= (4ς/s_m)^3𝔢_m|G_j| <= e^{-5X_m}ς^3, and for j >= 3 |∂_IG_j| <= (4ς/s_m)^2𝔢_ms_m^{-2}|G_j| <= e^{5X_m}ς^2. For j = 2: |G_2| <= 𝔢_mγ_m^{-1}(2s_m/r_m)^3e^{-94X_m} <= s_m^3e^{-89X_m}, |∂_IG_2| <= (4ς/s_m)𝔢_ms_m^{-2}|G_2| <= e^{-88X_m}ς. An orbit which starts in Δ(σ_{m+1,0},ς) stays in Δ(.,2ς) during the 𝔪-2 flows, and the displacements add up to (4.4). ∎

**4.3 Angles for the new modes.** ς_{m+1} := 2e^{-(3/8)X_{m+1}} (<= s_m/8 because b >= 1000). For (θ,I,z,z̄) ∈ D_{m+1}(σ_{m+1,0},2r_{m+1}) let Γ_{m+1}(θ,I,z,z̄) := ((θ_n,I_n)_{n∈S^(<=m)},q,q̄),
 q_n := (ρ_n+I_n)^{1/2}e^{-iθ_n}, q̄_n := (ρ_n+I_n)^{1/2}e^{iθ_n} (n ∈ S^(m+1)),  q_a := z_a, q̄_a := z̄_a (a ∈ O_{m+1}).
As |ρ_n+I_n| <= 2.1e^{-X_{m+1}}+4e^{-(5/4)X_{m+1}}, |e^{±iθ_n}| <= e^{X_{m+1}/8} and 2r_{m+1} <= ς_{m+1}, Γ_{m+1} maps into Δ(σ_{m+1,0},ς_{m+1}). Put Ψ_{m+1,0} := T_{m+1}∘Φ^B_{m+1}∘Γ_{m+1}.
By (a) and Cauchy, for |I_n|, |J_c| < s_m^2/2 the single partial derivatives of Z_{m+1} satisfy
 (4.7) |∂^2Z_{m+1}| <= e^{3X_m},  |∂^3Z_{m+1}| <= e^{23X_m}.
Write ∂_n := ∂_{I_n} for n ∈ S^(<=m), ∂_n := ∂_{J_n} for n ∈ 𝒬_{m+1}, and (0,ρ^{(m+1)},0) for the point I = 0, J_c = ρ_c (c ∈ S^(m+1)), J_a = 0 (a ∈ O_{m+1}). Define
 (4.8) ξ_n^{(m+1)} := ∂_nZ_{m+1}(0,ρ^{(m+1)},0), n ∈ S^(<=m+1)∪O_{m+1};
 (4.9) 𝒯_{m+1}(I,J) := Z_{m+1}((I_n)_{n∈S^(<=m)},(ρ_n+I_n)_{n∈S^(m+1)},(J_a)_{a∈O_{m+1}}) minus its Taylor polynomial of degree 1 at (I,J) = 0;
 P_{m+1,0} := (W_{m+1}+ℛ_{m+1})∘Γ_{m+1}.
**Conclusion: 𝒮(m+1,0) holds**, with ω_n^{(m+1,0)} := ω_n^{(m)}+ξ_n^{(m+1)} (n ∈ S^(<=m)), := μ_n^♮+ξ_n^{(m+1)} (n ∈ S^(m+1)), μ_a^{(m+1,0)} := Ê_a+ξ_a^{(m+1)} (a ∈ O_{m+1}).
 (S1) is (4.3) composed with Γ_{m+1}. (S2): by (4.7) |𝒯_{m+1}| <= R_{m+1}^Ce^{3X_m}(4r_{m+1}^2)^2 <= 𝔢_{m+1}r_{m+1}^4 (3X_m <= X_{m+1}/300); |Q_{m+1}^∂| <= R_{m+1}^Cr_{m+1}^4. By (3.3) |W_{m+1}∘Γ_{m+1}| <= (ς_{m+1}/s_m)^{𝔪+1} <= e^{-(B+5)X_{m+1}}, because 301·(3/8-10/b) > 109; so |P_{m+1,0}| <= e^{-(B+4)X_{m+1}}. (S3): Z,W,ℛ depend on modes of 𝒬^𝔪 only; for a ∈ O_{m+1} χ_a·u = v_a^♯ = q_a^♯, so δ_a = q_a^♯-q_a is 0 for a ∉ 𝒵_{m+1}^𝔪, and by (4.4) |δ_a| <= ς_{m+1}^2 = 4e^{-(3/4)X_{m+1}} <= 10^{-4}r_{m+1}. (S4): on Λ_m the values are values of Ψ_m; on B_{m+1} ||u|| <= R_{m+1}^Cς_{m+1} <= e^{-X_{m+1}/3}. (S5): Z_{m+1} has no terms of degree 1, so |ξ_n^{(m+1)}| <= R_{m+1}^Ce^{3X_m}2.1e^{-X_{m+1}} <= ρ_{(m+1)}^{3/4}; ξ_a^{(m+1)} = 0 for a ∈ O_{m+1}\𝒫_{m+1} because Z_{m+1} does not depend on J_a; and μ_n^♮ = Ê_n+ξ_n^{(m)}+Σ_{i'}ν_n^{(m,i')}, E_n = Ê_n for n ∈ 𝒫_m; μ_n^♮ = E_n for the other n ∈ S^(m+1). (S6): at real p the Ê_n, μ_c^𝒥 are ordered eigenvalues, and χ_n, Ω_m are determined by V and the index sets up to signs; all later objects (G_j, flows, Fourier coefficients) are given by explicit formulas. A change of signs of χ_n or of the columns of Ω_m amounts to q_c -> ±q_c (θ_n -> θ_n+π, z_a -> ±z_a), under which Z_{m+1}(I,J) and the frequencies are invariant. ∎
[END OF PART 4 OF 7]

TASK 4 (THEOREM F), BLIND-F.md, PART 5 OF 7 (sections 5, 6, 7: KAM steps, twist, dichotomy, measure, almost every V).
=====================================================================
## 5. The KAM steps (m,i) -> (m,i+1), 0 <= i < i_*, on a fixed domain

Let m >= 1, p^0 ∈ 𝒢_m, and let 𝒮(m,i) hold with the base point p^0 (for i = 0 restricted to 𝔓(p^0,ϰ_m) ⊂ 𝔓(p^0,ϰ_{m-1})).

**5.1 Small divisors.** For p ∈ 𝔓(p^0,ϰ_m), all (k,l) of (SD_m) and every i <= i_* for which 𝒮(m,i) is established,
 (5.1) |k·ω^{(m,i)}(p)+l·μ^{(m,i)}(p)| >= γ_m/2;
 (5.2) |μ_a^{(m,i)}(p)-μ_b^{(m,i)}(p)| >= g_m/2 for a ≠ b in 𝒫_m.
Proof. By (S5) the functions ω_n^{(m,0)}-E_n and μ_a^{(m,0)}-Ê_a are analytic on 𝔓(p^0,ϰ_{m-1}) and bounded by 1; by [Q2] they change by at most 2ϰ_m/ϰ_{m-1} = 2e^{4X_{m-1}-4X_m} between p^0 and p; E_n and Ê_a change by at most R_m^Cϰ_m. As Σ|k_n|+|l|_1 <= K_m+𝔪, k·ω^{(m,0)}+l·μ^{(m,0)} changes by at most (K_m+𝔪)(R_m^C+2e^{4X_{m-1}})e^{-4X_m} <= e^{-3.9X_m} <= γ_m/8 (recall X_{m-1} = X_m/b). The shifts ν^{(m,i')}, i' < i, contribute at most (K_m+𝔪)i_*e^{-95X_m} <= γ_m/8. (5.2): |Ê_a-Ê_b| >= g_m at p^0 by (𝓛2), and all changes and shifts are <= R_m^Cϰ_m+4ρ_{(m)}^{3/4} << g_m. ∎

**5.2 The homological equation.** Write H := 𝓗_m∘Ψ_{m,i}-const = N+𝒯_m+Q_m^∂+P with N := ω^{(m,i)}·I+Σμ_a^{(m,i)}J_a, P := P_{m,i}, ϵ := ϵ_{m,i}. The terms of order >= 3 are not small compared with the necessary accuracy. Therefore F = F_0+F_1+F_2 (F_j of order j) is determined such that
 (5.3) {N,F}+T_Kg = [g],  g := P^{<=2}+({𝒯_m+P^{>=3},F})^{<=2},
where T_K = part with |k|_w <= K_m, [g] := the terms of g with k = 0 of the form const, I_n, J_a. A bracket of terms of orders i', j has order i'+j-2, 𝒯_m begins with order 4, Q_m^∂ is of order 4 and does not depend on I. So g has the parts
 g^{(0)} = P^{(0)},  g^{(1)} = P^{(1)}+{P^{(3)},F_0},  g^{(2)} = P^{(2)}+{P^{(3)},F_1}+{𝒯_m^{(4)}+P^{(4)},F_0},
i.e. (5.3) is a triangular system ({Q_m^∂,F} has only orders >= 3), solved by F_j := Σ(i(k·ω^{(m,i)}+l·μ^{(m,i)}))^{-1}g^{(j)}_{k,ν,α,α'}e^{ik·θ}I^νz^αz̄^{α'}, l := α'-α, the sum over the monomials of T_Kg^{(j)} which are not in [g]. These have k ≠ 0, |l|_1 <= 2, or k = 0 and are of the form z_az̄_b, a ≠ b (for k = 0 gauge invariance excludes z_a, z̄_a, z_az_b, z̄_az̄_b); and they contain only modes of 𝒵_m^{𝔪+i} ⊂ 𝒫_m. So all divisors are >= γ_m/2 by (5.1), (5.2). F is analytic in p, real for real p, gauge invariant.

**5.3 Estimates.** Divide the passage from D_m(σ_{m,i},r_{m,i}) to D_m(σ_{m,i+1},r_{m,i+1}) into eight equal parts: δ_m/2 in σ and r_m/(8i_*) in r. By Cauchy and (1.2) (polynomially many variables and monomials of order <= 2; δ_m/2 >= δ_{m+1}/(8𝔪)), at the cost of one part each:
 (5.4) |F_j| <= 𝔢_mγ_m^{-1}sup|g^{(j)}|,  |{A,A'}| <= 𝔢_mr_m^{-2}sup|A|sup|A'|,  |g-T_Kg| <= e^{-3BX_{m+1}}sup|g|.
Here 𝔢_mγ_m^{-1} = e^{3.01X_m}, 𝔢_mr_m^{-2} = e^{1.26X_m}, |𝒯_m|, |Q_m^∂| <= e^{-2.49X_m}, |P^{>=3}| <= e^{-94X_m}, and |P^{(i')}| <= sup|P^{<=2}| <= ϵ for i' <= 2. Hence
 |F_0| <= e^{3.01X_m}ϵ;  |g^{(1)}| <= ϵ+e^{(1.26-93.9+3.01)X_m}ϵ <= 2ϵ,  |F_1| <= 2e^{3.01X_m}ϵ;
 |g^{(2)}| <= 2ϵ+e^{(1.26-2.48+3.01)X_m}ϵ <= e^{1.8X_m}ϵ,  |F_2| <= e^{4.9X_m}ϵ;  so |g| <= e^{1.9X_m}ϵ, |F| <= e^{5X_m}ϵ.
The flow Φ^s of F, 0 <= s <= 1, displaces θ_n by <= 𝔢_mr_m^{-2}|F|, I_n by <= 𝔢_m|F|, z_a, z̄_a by <= 𝔢_mr_m^{-1}|F|:
 (5.5) |θ∘Φ^s-θ|_∞, |I∘Φ^s-I|_∞, |z∘Φ^s-z|_∞, |z̄∘Φ^s-z̄|_∞ <= e^{6.3X_m}ϵ <= e^{-92X_m},
which is less than one part (r_m^2/(8i_*) >= e^{-1.3X_m}). So Φ_{m,i} := Φ^1 maps D_m(σ_{m,i+1},r_{m,i+1}) into D_m(σ_{m,i},r_{m,i}). Put Ψ_{m,i+1} := Ψ_{m,i}∘Φ_{m,i}.

**5.4 The new Hamiltonian.** H∘Φ^1 = H+{H,F}+∫_0^1(1-s){{H,F},F}∘Φ^sds, and by (5.3) P^{<=2}+{N,F}+({𝒯_m+P^{>=3},F})^{<=2} = g+{N,F} = [g]+(g-T_Kg). So H∘Φ^1 = (N+[g])+𝒯_m+Q_m^∂+P^+,
 P^+ := P^{>=3}+({𝒯_m+P^{>=3},F})^{>=3}+{Q_m^∂,F}+(g-T_Kg)+{P^{<=2},F}+∫_0^1(1-s){{H,F},F}∘Φ^sds.
 *Order <= 2.* Only the last three terms contribute. |{P^{<=2},F}| <= e^{6.3X_m}ϵ^2. |{H,F}| <= |[g]-T_Kg|+e^{1.26X_m}(3e^{-2.49X_m}+ϵ)e^{5X_m}ϵ <= e^{3.9X_m}ϵ, so |{{H,F},F}| <= e^{(1.26+3.9+5)X_m}ϵ^2. Therefore |(P^+)^{<=2}| <= e^{11X_m}ϵ^2+e^{-3BX_{m+1}}. As ϵ <= e^{-99X_m}, e^{11X_m}ϵ^2 <= e^{-X_m}ϵ^{3/2}, and ϵ_{m,i}^{3/2} <= ϵ_{m,i+1}: so |(P^+)^{<=2}| <= ϵ_{m,i+1}.
 *Order >= 3.* |(P^+)^{>=3}-P^{>=3}| <= 8e^{1.26X_m}(e^{-2.49X_m}+e^{-94X_m})e^{5X_m}ϵ+4e^{11X_m}ϵ^2 <= e^{4X_m}ϵ <= e^{-95X_m}; starting from |P_{m,0}^{>=3}| <= 4e^{-(B+4)X_m} we stay below e^{-94X_m} = e^{-(B-6)X_m} for all i <= i_*.
 *Frequencies.* [g] = const+Σν_n^{(m,i)}I_n+Σν_a^{(m,i)}J_a; this defines ν^{(m,i)}, |ν_n^{(m,i)}| <= r_m^{-2}|g^{(2)}| <= e^{3.1X_m}ϵ <= e^{-95X_m}, and ν_a^{(m,i)} = 0 for a ∉ 𝒵_m^{𝔪+i}.
 *Locality.* F and Φ^s neither change nor involve z_a, z̄_a for a ∉ 𝒵_m^{𝔪+i}; Q_m^∂∘Φ^s-Q_m^∂ contains only sites x with χ̃_a(x) ≠ 0 for some a ∈ 𝒵_m^{𝔪+i}, so only modes of 𝒵_m^{𝔪+i+1} by (3.2)(c). The new δ_a is δ_a∘Φ^1+(z_a∘Φ^1-z_a); it is 0 for a ∉ 𝒵_m^{𝔪+i}, and bounded by 10^{-4}r_m+i_*e^{-92X_m} <= 10^{-3}r_m in all steps. (S4) is inherited, since Ψ_{m,i+1} takes values of Ψ_{m,i}. (S6): as in 4.3.
This proves

**Lemma F7.** If p^0 ∈ 𝒢_m and 𝒮(m,0) holds, then 𝒮(m,i) holds for 0 <= i <= i_*, and (5.1), (5.2) hold for these i. ∎

Together with section 4: *if p ∈ 𝒢_m for all m, then 𝒮(m,i) holds for all m >= 1, 0 <= i <= i_*, with the base point p.* (𝒮(0) is trivial; 𝒮(m-1) and p ∈ 𝒢'_m give 𝒮(m,0); p ∈ 𝒢_m gives 𝒮(m).)

## 6. The twist, the dichotomy, and the measure

**6.1 Transport of the twist from stage to stage.** For c,n ∈ S let G_{cn} := Σ_{x∈Z^d}ψ_c(x)^2ψ_n(x)^2. In (6.1), n ∈ 𝒫_j, so ψ_n = χ_n.

**Lemma F8.** Let j >= 1, p^0 ∈ 𝒢'_j, everything at p = p^0; j_* := max(j-2,0). For every c ∈ S^(j)
 (6.1) Σ_{n∈S^(<=j)∪𝒫_j}|∂_{J_c}∂_nZ_j(0,ρ^{(j)},0)-λ(2-δ_{cn})G_{cn}| <= e^{-X_{j_*}},
and ∂_{J_c}∂_nZ_j = 0 for n ∈ O_j\𝒫_j.
Proof. The last statement holds because Z_j depends only on modes of 𝒬^𝔪 (Lemma F6(a)). For c ∈ S^(j)∪𝒫_j (⊂ 𝒬_j) and n ∈ S^(<=j)∪𝒫_j let G^j_{cn} := Σ_{x∈Λ_j\B_j^∂}ψ_c(x)^2ψ_n(x)^2 and
 err_j(c) := Σ_{n∈S^(<=j)∪𝒫_j}|∂_{J_c}∂_nZ_j(0,ρ^{(j)},0)-λ(2-δ_{cn})G^j_{cn}|.
*Claim:* err_j(c) <= e^{-2X_{j-1}} for c ∉ 𝒫_{j-1}, and err_j(c) <= 2e^{-2X_{j-2}} for c ∈ 𝒫_{j-1} (then j >= 2).
 Tails. "≈" means: up to errors <= R_j^C(e^{-ℓ_{j-1}/2}+e^{-2h_{j-1}}) (for j = 1: <= R_1^Ce^{-2h_1}); by (1.2), (1.3) their sum over all n is <= e^{-3X_{j-1}}. By (1.1), (2.1):
 (t1) ψ̃_c ≈ ψ_c for c ∈ 𝒬_j. 
 (t2) On B_{j-1}\B_{j-1}^∂ (distance to the outside > (3/8)ℓ_{j-1}-h_{j-1}) ψ_n ≈ 0 for n ∈ 𝒥_{j-1}, since ψ_n is there a combination of χ_b with d_b^+ <= ℓ_{j-1}/4. 
 (t3) On B_{j-1}^∂ ψ_n ≈ 0 for n ∈ S^(<=j-1), since such n have d_n^+ > ℓ_{j-1}/2, or are modes of 𝒥_{j-2}, localized near Λ_{j-2}, or have no support in B_{j-1}. 
 (t4) So ψ_c(x)^2ψ_n(x)^2 ≈ 0 for all x, if c ∈ 𝒥_{j-1} and n ∈ S^(<=j-1).
 By (4.7) (with j instead of m+1) and since Z_j has only even orders >= 4, ∂_{J_c}∂_nZ_j(0,ρ^{(j)},0) = ∂_{J_c}∂_nZ_j^{(4)}+O(R_j^Ce^{23X_{j-1}-X_j}), and by Lemma F6(b)
 (6.2) ∂_{J_c}∂_nZ_j^{(4)} = ∂_{J_c}∂_n𝒯_{j-1}^{(4)}+1_{n∈𝒬_j}λ(2-δ_{cn})Σ_{x∈𝒟_j}ψ̃_c(x)^2ψ̃_n(x)^2+O(e^{-90X_{j-1}}),  𝒟_j = B_{j-1}^∂∪(B_j\B_j^∂).
 *1. c ∈ 𝒬_j\𝒫_{j-1}*, i.e. c ∈ 𝒥_{j-1}∪𝒩_j. Then 𝒯_{j-1} does not contain J_c. If n ∈ 𝒬_j, the sum in (6.2) is ≈ G^j_{cn}: the missing sites are in Λ_{j-1}\B_{j-1}^∂, where ψ_c = 0 (c ∈ 𝒩_j\𝒥_{j-1}) or ≈ 0 (t2). If n ∈ S^(<=j-1), then G^j_{cn} ≈ 0 (t4). So err_j(c) <= e^{-2X_{j-1}}. 
 *2. c ∈ 𝒫_{j-1}, j >= 2.* ψ_c = χ_c lives on B_{j-1}. By (4.9), for n ∈ S^(<=j-1)∪𝒫_{j-1}, ∂_{J_c}∂_n𝒯_{j-1}^{(4)} = ∂_{J_c}∂_nZ_{j-1}(0,ρ^{(j-1)},0), [for n ∈ S^(j-1), ∂_{I_n} of 𝒯_{j-1} is ∂_{J_n} of Z_{j-1}]. As c ∈ 𝒫_{j-1} ⊂ 𝒩_{j-1} is not in 𝒫_{j-2}, part 1 for j-1 says that this is λ(2-δ_{cn})G^{j-1}_{cn}, up to errors with the sum err_{j-1}(c) <= e^{-2X_{j-2}} over n. For the other n ∈ S^(<=j)∪𝒫_j, 𝒯_{j-1} does not contain the variable of n. Now compare with G^j_{cn} = Σ_{x∈B_{j-1}}ψ_c(x)^2ψ_n(x)^2:
  n ∈ 𝒫_{j-1}: G^{j-1}_{cn} (sites B_{j-1}\B_{j-1}^∂) and the sum in (6.2) (sites B_{j-1}^∂) add up to ≈ G^j_{cn};
  n ∈ S^(<=j-1): no contribution of the sum in (6.2), and G^{j-1}_{cn} ≈ G^j_{cn} by (t3);
  n ∈ 𝒥_{j-1}: no contribution of 𝒯_{j-1}, and the sum in (6.2) is ≈ G^j_{cn} by (t2);
  n ∈ 𝒩_j\𝒥_{j-1}: everything is 0.
 So err_j(c) <= 2e^{-2X_{j-2}}. The claim is proved. Finally, for c ∈ S^(j) G_{cn} and G^j_{cn} differ by the sites x ∈ B_j^∂, where ψ_c(x)^2 <= R_j^Ce^{-ℓ_j} by (t3) for j+1. This gives (6.1). ∎

**6.2 The dichotomy.** Let m >= 1, p = (V,τ) ∈ 𝒢'_m real, all objects constructed with the base point p. For k ∈ Z^{S^(<=m)}\{0}, l ∈ Z^{𝒫_m}, |l|_1 <= 𝔪, put f_{k,l} := k·ω^{(m,0)}+l·μ^{(m,0)}, an analytic function on 𝔓(p,ϰ_{m-1}), and κ := max_n|k_n| >= 1.

**Lemma F9.** At p: |∂_{V_x}f_{k,l}| >= 𝔰_V := κ(3R_m)^{-d}/16 for some x ∈ Λ_m, or |∂_{τ_n}f_{k,l}| >= 𝔰_j := κ|λ|ρ_{(j)}(3R_j)^{-d}/2 for some j <= m and some n ∈ S^(j).
Proof. Let k̂ := (k,l) ∈ Z^{S^(<=m)∪𝒫_m}, so |k̂_n| <= 𝔪κ, and by (S5)
 (6.3) f_{k,l} = Σ_nk̂_n[E_n+Σ_{m(n)<=j'<=m}ξ_n^{(j')}+Σ_{m(n)<=j'<m}Σ_{i'}ν_n^{(j',i')}].
 Choose n* ∈ S^(<=m) with |k_{n*}| = κ, let j := j(n*) (so supp ψ_{n*} ⊂ B_{j-1}∪B_j), and y_x := Σ_nk̂_nψ_n(x)^2.
 *Derivative in V_x, x ∈ supp ψ_{n*}.* Let x ∈ B_i, i ∈ {j-1,j}, i >= 1. By [Q4] and Lemma F2(c), Σ_n|∂_{V_x}E_n-ψ_n(x)^2| <= R_{i+1}^C(e^{-ℓ_i/2}+1_{i>=2}e^{-ℓ_{i-1}/2}) <= e^{-X_i} (only n ∈ 𝒥_{i-1}∪𝒥_i contribute). ξ^{(j')} and ν^{(j',i')} depend on V_x only if j' >= i; by Cauchy on 𝔓(p,ϰ_{j'-1}), 𝔓(p,ϰ_{j'}): Σ_n|∂_{V_x}ξ_n^{(j')}| <= R_{j'}^Cρ_{(j')}^{3/4}e^{4X_{j'-1}} <= e^{-(7/10)X_{j'}}, Σ_n|∂_{V_x}ν_n^{(j',i')}| <= R_{j'}^Ce^{-95X_{j'}+4X_{j'}}. Hence
 (6.4) |∂_{V_x}f_{k,l}-y_x| <= 𝔪κ·3e^{-X_i/2} <= κ(3R_j)^{-d}/16, by (1.2), since i >= max(j-1,1).
 *Derivative in τ_{n*}.* E_n does not depend on τ; ξ^{(j')}, ν^{(j',i')} with j' < j do not depend on τ_{n*}. Z_j does not depend on (τ_c)_{c∈S^(j)}, and ρ_c = τ_cρ_{(j)}; so by (4.8) ∂_{τ_{n*}}ξ_n^{(j)} = ρ_{(j)}∂_{J_{n*}}∂_nZ_j(0,ρ^{(j)},0). For j' > j, by Cauchy, Σ_n|∂_{τ_{n*}}ξ_n^{(j')}| <= R_{j'}^Ce^{-(3/4)bX_{j'-1}+4X_{j'-1}} <= ρ_{(j)}e^{-600X_{j'-1}}; for j' >= j, Σ_n|∂_{τ_{n*}}ν_n^{(j',i')}| <= R_{j'}^Ce^{-91X_{j'}} <= ρ_{(j)}e^{-80X_{j'}}. With Lemma F8 for c = n* (p ∈ 𝒢'_m ⊂ 𝒢'_j)
  ∂_{τ_{n*}}f_{k,l} = λρ_{(j)}Σ_{n∈S^(<=j)∪𝒫_j}(2-δ_{nn*})G_{nn*}k̂_n+O(𝔪κρ_{(j)}(e^{-X_{j_*}}+e^{-X_j})).
 [n ∈ O_j\𝒫_j: no contribution. For j < m the modes n ∈ 𝒫_j are excited, k̂_n = k_n; for j = m, k̂_n = l_n: both cases are treated in the same way.] For all other n with k̂_n ≠ 0 G_{nn*} is negligible: for n ∈ 𝒥_j by (t4) for j+1; the remaining ones are in rings B_{j'}, j' > j, and not in 𝒥_j, so supp ψ_n∩supp ψ_{n*} = ∅. So the sum may be extended over all n, and with 2Σ_nG_{nn*}k̂_n = 2Σ_xψ_{n*}(x)^2y_x
 (6.5) ∂_{τ_{n*}}f_{k,l} = λρ_{(j)}[2Σ_xψ_{n*}(x)^2y_x-k_{n*}G_{n*n*}]+O(κρ_{(j)}e^{-X_{j_*}/2}).
 Here G_{n*n*} = Σ_xψ_{n*}(x)^4 >= |supp ψ_{n*}|^{-1} >= (3R_j)^{-d}. If |y_x| >= κ(3R_j)^{-d}/8 for some x ∈ supp ψ_{n*}, then |∂_{V_x}f_{k,l}| >= κ(3R_j)^{-d}/16 >= 𝔰_V by (6.4). If not, the bracket in (6.5) is >= κ(3R_j)^{-d}(1-1/4) in modulus because Σ_xψ_{n*}(x)^2 = 1, the error is negligible (R_j^C <= R_{j_*+2}^C <= e^{X_{j_*}/1000}), and |∂_{τ_{n*}}f_{k,l}| >= 𝔰_j. ∎

**6.3 Lemma F10 (measure).** Let V be random as in the theorem, τ independent of V and uniformly distributed on [1,2]^S; ℬ_m := {p ∈ 𝒢'_m : (SD_m) fails}. Then Prob(ℬ_m) <= e^{-X_m} for all m >= 1 (L >= L_*).
Proof. By Lemma F9 ℬ_m is the union of the sets ℬ_{k,l,e} := {p ∈ 𝒢'_m : |f_{k,l}(p)| < γ_m, |∂_ef_{k,l}(p)| >= 𝔰_e}; k ∈ Z^{𝒩_1∪...∪𝒩_m}, Σ_nX_{m(n)}|k_n| <= K_m, l ∈ Z^{𝒩_m}, |l|_1 <= 𝔪 (the conditions supp k ⊂ S^(<=m), supp l ⊂ 𝒫_m, |k|_w <= K_m are part of the definition of the set), e = V_x with x ∈ Λ_m, 𝔰_e = 𝔰_V, or e = τ_n with m(n) <= m, n ∈ S^(<=m), 𝔰_e = 𝔰_{j(n)}. The number of triples is a product of three numbers from (1.2).
 Fix (k,l,e) and all coordinates of p except e. The coordinate e runs over an interval of length <= 2V_*+1; divide it into intervals T of length <= ϰ'_m := e^{-5X_{m-1}}.
 (1) *Few centre data.* If e = τ_n, the centre data are constant on T. If e = V_x, x ∈ B_i, only 𝔡_i can vary; |χ_n(V)(x')| changes on T∩𝒢'_m by at most R_i^Cϰ'_m < υ_i ([Q4]); so by [Q3] T∩ℬ_{k,l,e} is the union of at most w_i = |B_i|^2+1 sets Y with constant centre data. Fix Y ≠ ∅, p^0 ∈ Y. 
 (2) By (S6), for p ∈ Y the numbers f_{k,l}(p), ∂_ef_{k,l}(p), defined with the base point p, are the values at p of f := f_{k,l} constructed with the base point p^0, an analytic function on 𝔓(p^0,ϰ_{m-1}) ⊃ T. 
 (3) *∂_ef is almost constant on T.* By Cauchy in the e-discs of radius ϰ_{j'-1}/2 resp. ϰ_{j'}/2: 
  e = V_x, x ∈ B_i: |∂_e^2E_n| <= R_m^C, |∂_e^2ξ_n^{(j')}| <= 8ρ_{(j')}^{3/4}e^{8X_{j'-1}} <= 1, |∂_e^2ν_n^{(j',i')}| <= 8e^{-95X_{j'}+8X_{j'}} <= 1; so ∂_ef varies on T by at most 𝔪κR_m^Cϰ'_m <= 𝔰_V/2. 
  e = τ_n, n ∈ S^(j): |∂_e^2ξ_{n'}^{(j)}| = ρ_{(j)}^2|∂_{J_n}^2∂_{n'}Z_j| <= ρ_{(j)}^2e^{23X_{j-1}}, |∂_e^2ξ_{n'}^{(j')}| <= 8ρ_{(j')}^{3/4}e^{8X_{j'-1}} <= ρ_{(j)}e^{-600X_{j'-1}} for j' > j, |∂_e^2ν_{n'}^{(j',i')}| <= 8e^{-87X_{j'}} for j' >= j; the sum over n' of all this is <= ρ_{(j)}e^{-X_j/2}, so ∂_ef varies on T by at most 𝔪κρ_{(j)}e^{-X_j/2} <= 𝔰_j/2. 
  So |∂_ef| >= 𝔰_e/2 on T with constant sign, and |{t ∈ T : |f| < γ_m}| <= 4γ_m/𝔰_e. 
 (4) Hence the e-section of ℬ_{k,l,e} has Lebesgue measure <= ((2V_*+1)/ϰ'_m+1)w_m4γ_m/𝔰_e, and 𝔰_e >= min(1,|λ|)ρ_{(m)}(3R_m)^{-d}/16. V_x has a density <= D_0 and is independent of the other coordinates. By Fubini, the sum over the triples, and (1.2):
  Prob(ℬ_m) <= 𝔢_me^{5X_{m-1}}γ_m/ρ_{(m)} = e^{(1/100+5/b-3+1)X_m} <= e^{-X_m}. ∎
(Measurability as in BLIND-E.md, section 7: on the sets where the finitely many centre data are fixed, all objects are Borel functions of p.)

## 7. Almost every V

Fix L = 2^{i} >= L_*. By Lemmas F1, F10
 (7.1) Prob((𝓛_m) fails for some m, or p ∈ ℬ_m for some m) <= Σ_{m>=1}(R_m^{-3}+e^{-X_m}) <= L^{-2}.
If p = (V,τ) is not in this event, then p ∈ 𝒢_m for all m, by induction: p ∈ 𝒢_{m-1} and (𝓛_m) give p ∈ 𝒢'_m, and p ∉ ℬ_m gives p ∈ 𝒢_m. Such p are called GOOD (for L). By Markov's inequality Prob{V : Leb{τ ∈ [1,2]^S : (V,τ) not good} > L^{-1/2}} <= L^{-3/2}, which is summable over L = 2^i. By Borel-Cantelli: for almost every V there is L(V) such that for all L = 2^i >= L(V) the set
 T_V := {τ ∈ [1,2]^S : (V,τ) is good}
has product measure >= 1-L^{-1/2}; in particular (𝓛_m) holds for all m >= 1 (this does not involve τ). We take L(V) >= max(L_*,L_1(V)) with L_1(V) from Lemma F4, for V with (P2)-(P4). So (i) holds by Lemmas F3, F4. From now on V, L >= L(V), τ ∈ T_V are fixed; p = (V,τ) is good, it is the base point and the parameter; the signs of χ_n and of the columns of Ω_m are fixed.
[END OF PART 5 OF 7]

TASK 4 (THEOREM F), BLIND-F.md, PART 6 OF 7 (section 8: the limit, proof of (ii)-(v)).
=====================================================================
## 8. The limit for a good p: proof of (ii)-(v)

For θ ∈ T^S let 0_m(θ) := ((θ_n)_{n∈S^(<=m)},0,0,0) ∈ D_m and U_m(θ) := the u-component of Ψ_m(0_m(θ)), extended by 0 to Z^d. "Real point" of D_m: θ, I real, z̄ = conj z. For y ∈ D_{m+1} let
 (θ^♯,I^♯,q^♯,q̄^♯) := Φ^B_{m+1}∘Γ_{m+1}∘Φ_{m+1,0}∘Φ_{m+1,1}∘...∘Φ_{m+1,i_*-1}(y),  v^♯ := Ω̂q^♯, v̄^♯ := Ω̂q̄^♯,  Ξ_m(y) := (θ^♯,I^♯,(v_a^♯)_{a∈O_m},(v̄_a^♯)_{a∈O_m}).
Ξ_m: D_{m+1} -> D_m (m >= 1) is analytic, maps real points to real points, and by construction
 (8.1) Ψ_{m+1}(y)|_{Λ_m} = Ψ_m(Ξ_m(y)),  u|_{B_{m+1}} = Σ_{n∈𝒩_{m+1}}v_n^♯χ_n for (u,ū) = Ψ_{m+1}(y).
On all of D_{m+1}: |θ_n^♯-θ_n| <= e^{-14X_m} for n ∈ S^(<=m), by (5.5) and the displacements in the proof of Lemma F6 (𝔢_ms_m^{-2}|G| <= e^{-15.8X_m} per step).

**8.1 Convergence.** Put η_m := e^{-X_m/3}.
 (8.2) If y = (θ,I,z,z̄) ∈ D_{m+1} is real and |I_n|, |z_a| <= e^{-2X_{m+1}}, then y' = Ξ_m(y) satisfies |θ'_n-θ_n| <= η_{m+1}, |I'_n| <= η_{m+1}r_m^2, |z'_a| <= η_{m+1}r_m.
 Proof. By (5.5) the i_* KAM maps displace each coordinate by at most i_*e^{-92X_{m+1}}. So the components of Γ_{m+1}(...) satisfy |q_n| <= (2ρ_{(m+1)}+2e^{-2X_{m+1}})^{1/2} for n ∈ S^(m+1), |q_a| <= 2e^{-2X_{m+1}} for a ∈ O_{m+1}, |I_n| <= 2e^{-2X_{m+1}} for n ∈ S^(<=m): the point is in Δ(.,ς) with ς := 2ρ_{(m+1)}^{1/2}. By (4.4) |θ'_n-θ_n| <= i_*e^{-92X_{m+1}}+e^{-80X_m}ς+e^{6X_m}ς^2, |I'_n| <= 2e^{-2X_{m+1}}+ς^3, |z'_a| <= R_{m+1}^C(ς+ς^2); recall X_{m+1} >= 1000X_m. ∎
 (8.3) If G is analytic and |G| <= F on D_m, and y' ∈ D_m satisfies the three inequalities of (8.2), then |G(y')-G(0_m(θ))| <= 2η_{m+1}F, for real θ. [Use [Q2] in the variables θ_n, I_n/r_m^2, z_a/r_m, z̄_a/r_m; the strips have half-width >= X_1/16 >= 1.]
 *U.* (8.3) with G = u_x∘Ψ_m, |G| <= 1 by (S4), y' = Ξ_m(0_{m+1}(θ)), and (8.1): |U_{m+1}(θ)_x-U_m(θ)_x| <= 2η_{m+1} for x ∈ Λ_m; and ||U_{m+1}(θ)|_{B_{m+1}}|| <= η_{m+1} by (S4). So ||U_{m+1}(θ)-U_m(θ)|| <= R_{m+1}^Cη_{m+1}: U_m -> U uniformly on T^S. U_m is a continuous function of finitely many θ_n; so U: T^S -> l^2(Z^d) is continuous for the product topology. By (S4) ||U(θ)|_{B_j}|| <= e^{-X_j/3} for all j >= 1, hence
 (8.4) |U(θ)_x| <= e^{-R_j^β/3} <= exp(-|x|_∞^β/3) for x ∈ B_j,  sup_θ||U(θ)|| <= Σ_{j>=1}e^{-R_j^β/3} -> 0 (L -> ∞).
 *Inner coordinates.* For M >= m let y_{m,M}(θ) := Ξ_m∘Ξ_{m+1}∘...∘Ξ_{M-1}(0_M(θ)). The functions I_n, z_a, z̄_a and (θ_n-component)-θ_n of the map Ξ_m∘...∘Ξ_{M-1} are analytic and bounded by 1 on D_M. (8.3) at the level M and (8.2) give |y_{m,M+1}(θ)-y_{m,M}(θ)|_∞ <= 3η_{M+1} for M >= m. So y_{m,M}(θ) -> y_m(θ) for M -> ∞, uniformly, |y_m(θ)-0_m(θ)|_∞ <= 4η_{m+1}; since 4η_{m+1} <= e^{-2X_m}, y_m(θ) is a real point well inside D_m, y_m(θ) = Ξ_m(y_{m+1}(θ)), and by (8.1)
 (8.5) U(θ)|_{Λ_m} = (u-component of Ψ_m)(y_m(θ)) for all m >= 1.

**8.2 Injectivity.** On real points all maps are injective modulo 2π in the angles: the Φ_{m,i}, Φ_m^B are compositions of time-one maps of flows; Γ_m, because |q_n|^2 = ρ_n+I_n > 0 determines I_n and θ_n mod 2π; T_{m+1}, because Ψ_m is injective by induction, Ω̂ is invertible and the χ_n, n ∈ 𝒩_{m+1}, are a basis. If U(θ) = U(θ'), then (as ū = conj u at real points) y_m(θ) = y_m(θ') mod 2π for all m, so dist(θ_n-θ'_n,2πZ) <= 8η_{m+1} for all m >= j(n), i.e. θ = θ'. T^S is compact, so U is a homeomorphism onto U(T^S). This is (ii).

**8.3 Frequencies (iii).** By (S5) the limits ω_n := lim_mω_n^{(m)} = E_n+Σ_{j>=max(1,m(n))}(ξ_n^{(j)}+Σ_{i'}ν_n^{(j,i')}) exist, all functions taken at p. If n ∈ S^(m), then m(n) >= m-1, so |ω_n-E_n| <= Σ_{j>=max(1,m-1)}(ρ_{(j)}^{3/4}+i_*e^{-95X_j}) <= e^{-X_{m-1}/2} = exp(-R_{m-1}^β/2).
 Let 0 ≠ k ∈ Z^S be finitely supported. Choose m with supp k ⊂ S^(<=m) and |k|_w <= K_m. By (SD_m) with l = 0, |k·ω^{(m,0)}| >= γ_m, whereas |k·(ω-ω^{(m,0)})| <= K_m(Σ_{j>=m}i_*e^{-95X_j}+Σ_{j>m}ρ_{(j)}^{3/4}) <= K_m(e^{-94X_m}+2e^{-(3/4)X_{m+1}}) < e^{-3X_m} = γ_m. So k·ω ≠ 0.

**8.4 The equation (iv).** Let θ be real. In (S1) the functions 𝒯_m, Q_m^∂, P_m^{>=3} have order >= 3 and J_a is quadratic in (z,z̄); so their vector fields vanish at 0_m(θ). The vector field of 𝓗_m∘Ψ_m at 0_m(θ) is therefore (ω^{(m)},0,0,0)+ζ_0, where ζ_0 is the vector field of P_m^{<=2} at 0_m(θ). By Cauchy the components of ζ_0 are <= r_m^{-2}ϵ (θ_n), <= 16ϵ (I_n), <= r_m^{-1}ϵ (z_a,z̄_a), ϵ := ϵ_{m,i_*} = e^{-(3/2)BX_{m+1}}; so 0_m(θ)+tζ_0 ∈ D_m for complex |t| < e^{100X_{m+1}}, and Cauchy's estimate for t -> Ψ_m(0_m(θ)+tζ_0), with (S4), gives ||DΨ_m(0_m(θ))ζ_0|| <= e^{-100X_{m+1}}. Ψ_m is canonical (both sides have the dimension 2|Λ_m|), so on Λ_m
   ω^{(m)}·∂_θU_m = -i∂_ū𝓗_m(U_m,conj U_m)+O(e^{-100X_{m+1}}).
 By 3.1 𝓗_m = (H_{Λ_m}u)·ū+(λ/2)Σ_{x∈Λ_m}(u_xū_x)^2-Err_m, and Err_m is a polynomial in the components of u, ū with coefficients of total size <= R_m^Ce^{-2h_m}, so |∂_ūErr_m| <= e^{-X_m} at (U_m,conj U_m). HU_m-H_{Λ_m}U_m is supported outside Λ_m and has norm <= 2d|ε|e^{-X_m/3} by (S4). So in l^2(Z^d), uniformly in θ,
 (8.6) ω^{(m)}·∂_θU_m = -i(HU_m+λ|U_m|^2U_m)+O(ϵ'_m),  ϵ'_m := e^{-X_m/4} -> 0.
 Put ω_n^{(m)} := ω_n for n ∉ S^(<=m) and u_m(t) := U_m(θ+tω^{(m)}). Then u_m(t) = u_m(0)-i∫_0^t(Hu_m+λ|u_m|^2u_m)ds+O(ϵ'_m|t|). For m -> ∞ we have ω_n^{(m)} -> ω_n for each n, so θ+tω^{(m)} -> θ+tω in T^S uniformly for |t| <= T_0; U is uniformly continuous on the compact space T^S and U_m -> U uniformly; so u_m(t) -> u(t) := U(θ+tω) in l^2, uniformly for |t| <= T_0. As u -> Hu+λ|u|^2u is Lipschitz continuous on bounded sets of l^2(Z^d), u(t) = u(0)-i∫_0^t(Hu+λ|u|^2u)ds with a continuous integrand: u ∈ C^1(R;l^2), and u solves (1).
 t -> θ+tω is a translate of a continuous homomorphism of R into the compact group T^S, U is continuous; so u is Bohr almost periodic. By (iii) and Weyl's criterion (the characters of T^S are e^{ik·θ}, k finitely supported) the orbit θ+tω is dense in T^S. So the closure of {u(t) : t ∈ R} is U(T^S), homeomorphic to T^S. This is (iv).

**8.5 The Fourier-Bohr coefficients (v).** Let n ∈ S^(j). By (iii) and Weyl's theorem on uniform distribution, applied to the continuous function φ -> <ψ_n,U(φ)>e^{iφ_n} on T^S (dφ = normalized Haar measure),
 (8.7) c_n = e^{-iθ_n}ĉ_n,  ĉ_n := ∫_{T^S}<ψ_n,U(φ)>e^{iφ_n}dφ.
 We have to show |ĉ_n-ρ_n^{1/2}| <= ρ_n^{1/2}/100. As supp ψ_n ⊂ Λ_j, (8.5) can be used with m = j. Let y^♭ := Φ_{j,0}∘...∘Φ_{j,i_*-1}(y_j(φ)), so |y^♭-0_j(φ)|_∞ <= 4η_{j+1}+i_*e^{-92X_j} <= e^{-90X_j}; q^♭ := the q-part of Γ_j(y^♭), and θ^♯,I^♯,q^♯,v^♯ as at the beginning of this section (m+1 = j; there is no θ^♯,I^♯ for j = 1).
 *(a) <ψ_n,U> in terms of q^♯.* If n ∈ 𝒩_j\(O_j∪𝒥_{j-1}): ψ_n = χ_n, <ψ_n,U(φ)> = v_n^♯ = q_n^♯. If n ∈ 𝒥_{j-1}: for b ∈ 𝒥_{j-1} χ_b·U(φ) = v_b^♯, for b ∈ 𝒩_j by (8.1), for b ∈ 𝒩_{j-1} by (S3), because b ∉ 𝒵_{j-1}^{𝔪+i_*}; so <ψ_n,U(φ)> = Σ_b(Ω_{j-1})_{bn}v_b^♯ = (Ω_{j-1}^TΩ_{j-1}q^♯)_n = q_n^♯. If n ∈ 𝒫_{j-1}: ψ_n = χ_n, v_n^♯ = q_n^♯, and by (S3) at stage j-1
  <ψ_n,U(φ)> = q_n^♯+δ_n(y_{j-1}(φ)),  y_{j-1}(φ) = Ξ_{j-1}(y_j(φ)) = (θ^♯,I^♯,(v_a^♯)_{O_{j-1}},(v̄_a^♯)_{O_{j-1}}).
 *(b) The main term.* q_n^♭ = (ρ_n+I_n^♭)^{1/2}e^{-iθ_n^♭}, and (4.4) with ς = 2ρ_{(j)}^{1/2} gives |q^♯-q^♭|_∞ <= 4ρ_{(j)}; so |q_n^♯-ρ_n^{1/2}e^{-iφ_n}| <= 4ρ_{(j)}+ρ_n^{1/2}(e^{-90X_j}/ρ_n+e^{-90X_j}) <= 10^{-3}ρ_n^{1/2} for all φ. [So for n ∉ ∪_m𝒫_m, in particular for all interface modes, even |<ψ_n,u(t)>-ρ_n^{1/2}e^{-i(θ_n+ω_nt)}| <= 10^{-3}ρ_n^{1/2} for all t.]
 *(c) The term δ_n, n ∈ 𝒫_{j-1}* (so j >= 2). Let q_c^0 := ρ_c^{1/2}e^{-iφ_c}, q̄_c^0 := ρ_c^{1/2}e^{iφ_c} (c ∈ S^(j)), v^0 := Ω̂q^0, v̄^0 := Ω̂q̄^0, y^0(φ) := ((φ_c)_{c∈S^(<=j-1)},0,(v_a^0)_{a∈O_{j-1}},(v̄_a^0)_{a∈O_{j-1}}) [O_{j-1}∪𝒥_{j-1} ⊂ S^(j)]. By (4.4)
  |θ_c^♯-φ_c| <= e^{-90X_j}+2e^{-80X_{j-1}}ρ_{(j)}^{1/2}+4e^{6X_{j-1}}ρ_{(j)},  |I_c^♯| <= e^{-90X_j}+8ρ_{(j)}^{3/2},  |v_a^♯-v_a^0| <= R_j^C(4ρ_{(j)}+e^{-89X_j}).
  As ρ_{(j)}^{1/2} <= e^{-500X_{j-1}}, the point y_{j-1}(φ) differs from y^0(φ), in the variables θ, I/r_{j-1}^2, z/r_{j-1}, z̄/r_{j-1}, by at most e^{-70X_{j-1}}ρ_{(j)}^{1/2}. |δ_n| <= 10^{-3}r_{j-1} on D_{j-1}, so by [Q2] |δ_n(y_{j-1}(φ))-δ_n(y^0(φ))| <= 10^{-4}ρ_n^{1/2}.
  In y^0(φ) the angle φ_n occurs only in z_n = ρ_n^{1/2}e^{-iφ_n}, z̄_n = ρ_n^{1/2}e^{iφ_n}, because Ω̂ is the identity on 𝒫_{j-1}. With all other angles fixed, δ_n = Σ_{α,α'}g_{αα'}z_n^αz̄_n^{α'} with |g_{αα'}| <= 10^{-3}r_{j-1}^{1-α-α'}. The integral over φ_n against e^{iφ_n} keeps the terms α = α'+1: it is <= Σ_{α'>=0}10^{-3}r_{j-1}(ρ_n^{1/2}/r_{j-1})^{2α'+1} <= 2·10^{-3}ρ_n^{1/2}.
 Together |ĉ_n-ρ_n^{1/2}| <= (10^{-3}+10^{-4}+2·10^{-3})ρ_n^{1/2} < ρ_n^{1/2}/100.
 *(d) φ_n instead of ψ_n.* The eigenfunction φ_n of H satisfies ||φ_n-ψ_n|| <= e^{-ℓ_{j-1}/3} (Lemma F4), ||U|| <= 1, so its coefficient differs from c_n by at most e^{-ℓ_{j-1}/3} <= ρ_n^{1/2}/100, by (1.3). This gives 1/50.
 The other two claims of (v) are (8.4), with C = 1. Theorem F is proved. ∎
[END OF PART 6 OF 7]

TASK 4 (THEOREM F), BLIND-F.md, PART 7 OF 7 (section 9: hostile rereading, numerical checks). This is the last part.
=====================================================================
## 9. Rereading as a hostile referee

**9.1 Which quantity depends on which part of V and of τ.**
 - Deterministic: R_m, ℓ_m, h_m, X_m, ρ_{(m)}, g_m, γ_m, ϰ_m, r_m, s_m, ς_m, δ_m, K_m, σ_{m,i}, r_{m,i}, ϵ_{m,i}, A, b, 𝔪, i_*.
 - V on B_m: χ_n, Ê_n, x_n (n ∈ 𝒩_m), O_m, 𝒫_m, 𝒵_m^i. V on B_m∪B_{m+1}: 𝒥_m, Ω_m, μ_c^𝒥. V on B_{m-1}∪B_m: (𝓛_m), S^(m) and ψ_n, E_n for n ∈ S^(m), except that E_n, n ∈ 𝒩_m\(O_m∪𝒥_{m-1}), needs only B_m. None of these depends on τ, λ. The index set S = 𝒩 does not depend on V; the partition into the S^(m) does.
 - Z_m, G_j, Φ_m^B: V on Λ_m, τ_c with c ∈ S^(<=m-1) ONLY. This is essential in Lemma F9: Z_j does not depend on (τ_c)_{c∈S^(j)}, so ∂_{τ_c}ξ_n^{(j)} is exactly ρ_{(j)}∂_{J_c}∂_nZ_j. The new actions ρ^{(m)} enter only through Γ_m.
 - ξ^{(m)}, 𝒯_m, P_{m,i}, ν^{(m,i)}, Φ_{m,i}, Ψ_{m,i}, (SD_m), 𝒢_m: V on Λ_m, τ_c with c ∈ S^(<=m) (in particular with m(c) <= m). 𝒢'_{m+1} = 𝒢_m and (𝓛_{m+1}). No circularity: (SD_m) is decided before V on B_{m+1} is looked at, although it is used also in the Birkhoff step of stage m+1.
 - The index sets jump with V. So they belong to a base point; all functions are analytic on full complex polydiscs around it, also at points where the true index sets are different; Lemma F10 compares only base points with equal centre data, and by the threshold rule [Q3] at most |B_i|^2+1 different centre data occur on an interval T.

**9.2 Modes near the boundary of two rings.** Three kinds of modes of B_m near ∂Λ_m: (a) 𝒥_m∩𝒩_m (distance <= ℓ_m/4): exactly untouched during the whole stage m (δ_a = 0, μ_a^{(m,i)} = Ê_a), because each of the 𝔪 Birkhoff steps and i_* KAM steps enlarges the set of involved modes by a layer of width 2h_m and 2(𝔪+i_*+2)h_m <= ℓ_m/16. So at the coupling the quadratic form of the interface is exactly M_𝒥, up to e^{-ℓ_m/2}. (b) 𝒫_m (between ℓ_m/4 and ℓ_m/2): not excited at stage m, but touched by the torus. They are coupled with B_{m+1} only by R^Ce^{-ℓ_m/2}; they keep the functions χ_n, receive the shifts ξ^{(m)}, ν^{(m,i)}, and enter (SD_m) through l. (c) The rest is excited. At stage m+1 (a), (b) and the modes of B_{m+1} are treated alike.
 Could a Birkhoff monomial contain old angles and a mode of 𝒥_m or of the new ring? Then a divisor k·ω+l·μ with l outside 𝒫_m would occur, for which (SD_m) says nothing. By the classes 𝓐_i this happens only at orders > 𝔪, which are not treated. This is the reason for Step 0 in Lemma F6; an estimate "the coefficient is small" would not be enough, a small coefficient divided by an uncontrolled divisor could be large.
 Why not rotate all of O_m? This would mix the deep modes with each other, and the rows of the twist matrix computed at stage m could not be used as they stand. With the two thresholds ℓ_m/4, ℓ_m/2 a mode is either rotated or touched, never both.

**9.3 Small divisors and measure.**
 - Divisors used: (i) Birkhoff, k = 0: l·μ^♮, |l|_1 <= 300, from (P5) with M = 300 for B_m∪B_{m+1}. Here (𝓛3) with ALL combinations is needed, not only with differences. (ii) Birkhoff, k ≠ 0: (SD_m) with |l|_1 <= 300. (iii) KAM: (SD_m) with |l|_1 <= 2, and μ_a-μ_b.
 - One condition (SD_m), posed at i = 0, serves for all i_* KAM steps of stage m and for the Birkhoff steps of stage m+1: the later shifts are <= i_*e^{-95X_m}, multiplied by K_m still << γ_m = e^{-3X_m}.
 - Why Prob(ℬ_m) is small: the slope is at least ρ_{(m)}R_m^{-C} = e^{-X_m}R_m^{-C}, γ_m = e^{-3X_m}, the number of intervals is e^{5X_{m-1}} = e^{(5/b)X_m}, the number of (k,l) is exp(o(X_m)) by [Q5]. The strips of width ~X_{j(n)} make this counting possible, although there are ~R_m^d angles.
 - Lemma F9 is not restricted to f_{k,l} small, and |l| may be larger than |k|: l enters y_x and the τ-derivative in the same way (factor 2, n ≠ n*). What is used: the nonlinearity is a sum over sites of |u_x|^4, factor 2 for n ≠ n' against 1 for n = n'.
 - For a boundary mode c ∈ 𝒫_{j-1} the parameter τ_c appears for the first time at stage j; the twist entries ∂_{J_c}∂_n with the modes n ∈ S^(<=j-1)∪𝒫_{j-1} were created at stage j-1, when c was unexcited, and are carried by 𝒯_{j-1}^{(4)} into Z_j^{(4)} (Lemma F6(b): a Birkhoff step around the torus changes the quadratic part of the normal form only by e^{-90X_{j-1}}). They miss the sites of B_{j-1}^∂, whose part of the nonlinearity was kept as Q_{j-1}^∂ and is added at stage j. The sum is λ(2-δ_{cn})G_{cn} with all sites. The transport is over ONE stage only; errors do not accumulate: part 2 of the proof of Lemma F8 uses part 1 for j-1, not part 2.

**9.4 Boundary terms.** Err_m (tails |x-x_n| > h_m of the χ_n in the nonlinearity and in the inner hopping) is <= R_m^Ce^{-2BX_{m+1}}; it is not thrown away but added at stage m+1, where the accuracy (3/2)BX_{m+1} is needed; this fixes h_m. Tails in the hopping between B_m and B_{m+1}: e^{-ℓ_m/2}, e^{-2h_{m+1}}. |k|_w > K_m: e^{-3BX_{m+1}}. Order > 𝔪 in the Birkhoff step: (ς_{m+1}/s_m)^{301} <= e^{-105X_{m+1}}. All are below ϵ_{m+1,0} = e^{-99X_{m+1}} resp. ϵ_{m,i_*} = e^{-150X_{m+1}}. The nonlinearity is never cut off for ever: 𝓗_m+Err_m is the Hamiltonian of (1) on Λ_m, so the limit solves (1) itself.

**9.5 Constants which must not depend on the step or on the number of modes.** The number of modes of Λ_m enters only as R_{m+1}^C <= e^{X_{m-1}/1000}, never as an exponent; [Q2] does not see it. The numbers of steps per stage are 𝔪-2 and i_* <= 20. No product over the stages occurs: every map sends its domain into the domain of the preceding one, ||Ω_m||, ||𝒲_m|| <= 2 is used once per stage, the range of all Ψ_{m,i} is in a fixed bounded set (S4). The analyticity losses sum up to < 1/16. 𝔪, B are absolute, A depends on β only, C also on (P5) for M = 300; L_* is deterministic. ε_0 is used only in [Q1] and in (P2)-(P4) and does not depend on A, 𝔪, β, λ.
 Where is b >= 1000 used? In (ς_{m+1}/s_m)^{301}, i.e. 301(3/8-10/b) > 109; in |𝒯_{m+1}| <= 𝔢_{m+1}r_{m+1}^4, i.e. 3/b < 1/100; in (5.1), i.e. 4/b << 1; in Lemma F8, i.e. 23/b < 1. It is not used in the linear part.

**9.6 The limit.** U_{m+1}-U_m is estimated by moving the argument of Ψ_m by the fraction η_{m+1} of its domain (r_m is not shrunk to 0 during the stage: r_m = e^{-(5/8)X_m} is fixed, η_{m+1} = e^{-(b/3)X_m}), with the sup norm of Ψ_m; no derivative bounds and no smallness of Ψ_{m+1}-Ψ_m are needed. Convergence is uniform on T^S, each U_m depends on finitely many angles: continuity in the product topology. Injectivity uses y_m(θ), not the size of the amplitudes, which tend to 0. The equation is derived for U_m with an error in l^2(Z^d), then in integrated form; no convergence of ∂_θU_m is used.

**9.7 Every eigenfunction is reached.** The ψ_n are obtained from the complete system (χ_n) by orthogonal rotations of finite disjoint blocks, so they are complete; every n ∈ 𝒩 belongs to exactly one S^(j) and has ρ_n > 0 and its own angle; Lemma F4 gives the bijection onto the eigenfunctions of H. The errors ||ψ_n-φ_{j(n)}||^2 are summable over ALL n with a sum < 1; this is what excludes a missed eigenfunction. (P4) is used to exclude that ψ_n is close to a combination of two eigenfunctions.

**9.8 (v) for the boundary modes.** The most delicate point. <ψ_n,U> = q_n^♯+δ_n for n ∈ 𝒫_{j-1}, and δ_n is NOT small compared with ρ_n^{1/2} = O(e^{-X_j/2}): it contains the response to the old torus, of size up to 10^{-3}r_{j-1}. Only its Fourier coefficient at e^{-iφ_n} is small. For this one needs that the old angles are moved by the new modes only by o(ρ_n^{1/2}/r_{j-1}): the displacement linear in ς in (4.4) has the factor e^{-80X_{j-1}}, because it comes only from the order 3 part of P_{j-1}, and there is no other linear term. Without the factor (c) in 8.5 would fail.

**9.9 Quantifiers, comparison with the statement.** For fixed ε, λ, β: a null set of V; for the other V a number L(V) such that all L = 2^i >= L(V) are allowed; then A, S^(m), ψ_n, E_n (depending on V, L, β, ε), then T_V, then ω, U (depending on τ too). The scales R_m = A^mL, ℓ_m = R_m^{(1+β)/2} and the law ρ_n^0 = exp(-R_m^β) are those of the statement. Proved in addition: C = 1 in (v), and for all n outside the sets 𝒫_m the approximation of <ψ_n,u(t)> by ρ_n^{1/2}e^{-i(θ_n+ω_nt)} for all t (8.5(b)). Not given and not claimed: every τ; β = 1; a lower bound of |<ψ_n,u(t)>| for all t for the modes of the sets 𝒫_m (one cannot expect it, see 9.10(3)); a description of the exceptional τ for given V. Not used: (P2)-(P4) outside Lemma F4.

**9.10 Numerical checks** (small python/C programs; they are not part of the proof).
 (1) All relations between exponents in sections 4-8 were checked with exact fractions for b = 1000, 1234, 1500, 2000 (1078 inequalities, all true).
 (2) Linear part, d = 1, ε = 0.05, R_1,R_2,R_3 = 40, 160, 640: the 72 interface modes have ||(H-Ê_n)χ_n|| up to 5·10^{-2} before the rotation and <= 1.9·10^{-5} after it; the map n -> j(n) onto the 1281 eigenvectors is a bijection; 1-a_{j(n)}^2 <= 1.1·10^{-8}.
 (3) Six sites, five modes with actions ~10^{-2}, one mode c with ρ_c = 10^{-9}: a quasi-periodic solution with c_c = ρ_c^{1/2}e^{-iθ_c} (relative error 10^{-6}) exists, although sup_t|<ψ_c,u(t)>| = 7.4·10^{-4} is 23 times larger than ρ_c^{1/2} = 3.2·10^{-5}. This is the situation of 9.8.
 (4) Six sites, one driven mode with ρ_c = 10^{-12}: the measured matrix ∂ω_n/∂ρ_{n'} agrees with λ(2-δ_{nn'})G_{nn'} for all 36 entries, up to 3·10^{-3} (the actions of the other modes were 3·10^{-4}).
[END OF PART 7 OF 7]

TASK 4 (THEOREM F): delivery complete, 18:50 UTC. All 7 parts of BLIND-F.md have been sent, each shorter than 15000 characters. I compared the text as sent with the file by script: all 7 parts are identical up to white space.

**Verdicts**
- (i): RECONSTRUCTED
- (ii)-(iv): RECONSTRUCTED
- (v): RECONSTRUCTED, with C = 1

No counterexample was found. The statement is proved with the scales and the law ρ_n^0 = exp(-R_m^β) as written. A is the least natural number with A^β >= 1000.

**What the proof rests on**
- (P5) with M = 300 is used throughout. (P2)-(P4) are used only for the numbering of the eigenfunctions in (i).
- Statements quoted from my earlier texts are listed as [Q1]-[Q6] in 1.2 (part 2). For all of them I use that the ratio R_{m+1}/R_m does not matter in their proofs (it was 2 in Theorem E and is A here). Please check this first if you verify the text independently.

**Where to look hardest**
1. Lemma F6 (part 4): Birkhoff normal form of order 300 around the old torus. Step 0 shows that old angles never meet an interface mode or a mode of the new ring.
2. Lemma F8 (part 5): the twist of a boundary mode is carried over one stage.
3. 8.5(c) (part 6): the Fourier-Bohr coefficient of the boundary modes. It needs the factor e^{-80X_m} in (4.4).

**Not claimed**
- the result for every τ
- β = 1
- a lower bound for |<ψ_n,u(t)>| at all times for the boundary modes of the sets 𝒫_m

The proof has been reread only by me. The numerical checks in 9.10 test the exponents and small models, not the theorem itself.
