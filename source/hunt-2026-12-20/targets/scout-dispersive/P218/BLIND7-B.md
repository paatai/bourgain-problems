<!-- Blind reconstruction for P218, Theorem D (tori with a positive density of excited modes). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e6e18e3b-36a7-5eb2-b7fd-0da37c859fd1) that saw only
the statement (no hint; the agent had proved Theorem A blind before, see BLIND6-B.md), not our proof; last part sent 16:06 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

THEOREM D: finished. Verdicts: (i) RECONSTRUCTED, with the better exponent 1/2: liminf >= 1-C|ε|^{1/2}. (ii) RECONSTRUCTED. (iii)-(v) RECONSTRUCTED. The statement is true; I found no gap in the hostile reread. Rules kept: no repository, no web, no git. Quoted from BLIND.md: Lemma 1, Lemma 2, formula (2.1), the formalism of section 4 (listed exactly in section 1). The complete text of BLIND-D.md follows in 7 parts (this is part 1/7); part 7 repeats the verdicts.

===== BLIND-D.md, PART 1/7 (header, sections 0, A, 1) =====

# BLIND-D.md

Task received Tuesday 22 December 2026, 15:33 UTC; statement saved 15:44 UTC (`date -u`). Final version: same day, 16:05 UTC.

## 0. The statement (word for word)

SETTING. As before: |x| = |x_1|+...+|x_d| on Z^d, d >= 1, B(0,R) = {x : |x| <= R}, (Δu)_x = Σ_{|y-x|=1} u_y; V = (V_x) independent real random variables, V_x has a density bounded by D_0, |V_x| <= V_*; p in {1,2,...}, λ in R, and
 (1)  i du_x/dt = ε(Δu)_x + V_x u_x + λ |u_x|^{2p} u_x ,  x in Z^d.
T = R/2πZ. For an infinite set S in Z^d, T^S is the infinite torus with the product topology.

THEOREM D. There is ε_0 = ε_0(d,D_0,V_*) > 0 such that for 0 < |ε| <= ε_0, every β in (0,1), every p >= 1, every λ in R and almost every V the following holds for all sufficiently large L = 2^n. There are a set S in Z^d and numbers ρ_j^0 > 0, j in S (depending on V and L), with
 (i) liminf_{R->∞} |S ∩ B(0,R)| / |B(0,R)| >= 1 - C|ε|^{1/8}, where C depends only on d, D_0, V_*;
 (ii) exp(-C'(L+|j|)^β) <= ρ_j^0 <= exp(-2|j|^β) for j in S, where C' does not depend on j and L;
and a set T_V in [1,2]^S of product Lebesgue measure >= 1 - 1/L such that for every τ in T_V, with ρ_j := τ_j ρ_j^0, there are ω in R^S and a continuous injective map U : T^S -> l^2(Z^d) such that
 (iii) k·ω ≠ 0 for every finitely supported k in Z^S\{0}; |ω_j - V_j| <= |ε| for j in S;
 (iv) for every θ in T^S the function u(t) = U(θ + tω) is a solution of (1) in C^1(R; l^2); it is Bohr almost periodic, and the closure of its orbit is U(T^S), which is homeomorphic to T^S;
 (v) |u_j(t)| >= ρ_j^{1/2}/2 for all t in R and all j in S; |U(θ)_x| <= C'' e^{-|x|^β} for all x and θ; sup_θ ||U(θ)|| -> 0 as L -> ∞.
(In words: all modes of a set of sites whose density tends to 1 as ε -> 0 are excited at the same time, with stretched exponentially small actions. If you get (i) with another positive power of |ε|, that is fine; say so.)

## A. Verdicts and overview

**Verdicts.** (i): RECONSTRUCTED, with the better bound >= 1-C|ε|^{1/2} (it implies the bound with |ε|^{1/8}, because |ε| <= 1). (ii): RECONSTRUCTED (C' = 700, and ρ_j^0 <= exp(-4|j|^β)). (iii)-(v): RECONSTRUCTED (with |u_j(t)| >= 0.9ρ_j^{1/2}, C'' = 1, sup||U|| <= exp(-100L^β)). The statement is true. Sections 1-10 are a complete proof, section 11 is the hostile rereading.

**Could it be false?** The points where it could fail, and why it does not:
 1. The number of frequencies in the box of radius L_n is comparable to L_n^d, so the number of k with |k| <= K_n is at least exp(cL_n^βlog L_n), while the small divisors have to be γ_n = exp(-2L_n^β). Reason why this is harmless: the mode j has an amplitude ρ_j^{1/2} which contains the factor exp(-2|j|^β), so the perturbation is analytic in θ_j in a strip of width ~ |j|^β, and k costs the weight |k|_w = Σ|j|^β|k_j|. The number of k with |k|_w <= K_n ~ (log L_n)^2L_n^β is only exp(O(K_n^{(d+1)/(d+1+β)})) = exp(o(L_n^β)); see (3.1).
 2. S has positive density and depends on V: a union bound over all possible sets S∩B(0,L_n) (about 2^{L_n^d} sets) is impossible. It is not needed: in the measure estimate only one V_i is varied, and S∩B(0,L_n) then takes only exp(O((log L_n)^{2d})) values, because "good" is defined by V in a box of radius (log L_n)^2.
 3. Neighbouring excited modes overlap. They are rotated jointly (Lemma D2); sites with a resonant neighbour are left out, this costs the density C|ε|^{1/2}.
 4. The generating functions have tails of length ~ log(1/perturbation) ~ L_n^β. For β < 1 this is o(L_n), so the corridors between the annuli, in which no mode is excited, have density 0. This is where β < 1 is used.

**Idea.** The scheme of BLIND.md, with one KAM step per scale, L_n = (6/5)^{n/β}L, and with the new modes of step n+1 being ALL good sites of the annulus between L_n and L_{n+1} (minus the corridors). New compared to BLIND.md: the joint rotation (Lemma D2), the strips |Im θ_j| < σ|j|^β together with actions which are smaller than the square of the domain radius by the factor e^{-4L_{n+1}^β}, the count (3.1), and the one-variable argument for the dependence of S on V (Lemma D4).
All sites of S satisfy |j| > L. The scales L_n are not the numbers 2^n of the statement; only L = L_0 is a power of 2.

**Order of the choices.** d,D_0,V_* -> C, C_1, C_2, C_3, C_8, C_9, a, ε_0; then ε, β, λ, p; then L >= L_*(d,D_0,V_*,ε,β,λ); everything else is given by formulas (section 3). S depends on V (and L, β, ε), not on τ, λ, p. ρ_j^0 depends on j, L, β, d only.

## 1. What is quoted from BLIND.md, and conventions

Quoted (nothing else):
 - The notation of section 1: |x|, Λ(j,s), N(j), x~y, H = εΔ+V, H_A, the bilinear pairing a·b, <a,b>, norms, M^T, 𝔼, P; "C" = constants depending on d,D_0,V_* only.
 - Lemma 1: if 2dC_1|ε|^{1/2} <= e^{-2}, then 𝔼|G_A(x,y;E)|^{1/2} <= C_1e^{-2|x-y|} for all finite A, x,y ∈ A, E ∈ R.
 - Lemma 2: under the same assumption 𝔼Q_A(x,y) <= C_2e^{-2|x-y|} for all finite A, where Q_A(x,y) = Σ_a|ψ_a(x)||ψ_a(y)| (ψ_a = orthonormal real eigenvectors of H_A); and |f(H_A)(x,y)| <= sup_{spec H_A}|f|·Q_A(x,y).
 - (2.1): for a finite set A ∋ j, K = A\{j}: w(E) = ε(E-H_K)^{-1}1_{N(j)∩K}, v(E) = E-ε1_{N(j)}·w(E), v'(E) = 1+||w(E)||^2 (E ∈ R \ spec H_K); if v(E) = V_j then (1,w(E)) is an eigenvector of H_A with eigenvalue E.
 - Section 4: the vector field of G, the bracket {G,F}, "real", "gauge invariant", "canonical", the Hamiltonian 𝓗(u,ū) = (Hu)·ū+P_0, P_0 = (λ/(p+1))Σ(u_xū_x)^{p+1}, and the examples (α),(β),(γ) of canonical maps.
The arguments of sections 5-9 of BLIND.md are written again here with the new domains and parameters.

Further conventions: B(0,R) = {|x| <= R}, |B(0,R)| <= (2R+1)^d. For t ∈ C^G: |t|_∞ = max|t_j|.
 (1.1) Schwarz: if f is analytic on {|t-t^0|_∞ < R} (values in a Banach space) and |f| <= M there, then |f(t)-f(t^0)| <= 2M|t-t^0|_∞/R. (One-variable Schwarz lemma for ζ -> f(t^0+ζ(t-t^0)/|t-t^0|_∞)-f(t^0).) The number of variables does not appear.
For k ∈ Z^J, J ⊂ Z^d\{0} finite: |k|_w := Σ_{j∈J}|j|^β|k_j|. Note |k|_w >= Σ|k_j| =: |k|.
C_8 = Σ_{z∈Z^d}e^{-|z|/2}, C_9 = Σ_{z∈Z^d}e^{-|z|} (>= 2^d), a_1 := 10^{-4}, a := a_1/(2C_9). Then 2da <= 1.

===== END OF PART 1/7 =====

===== BLIND-D.md, PART 2/7 (section 2) =====

## 2. The linear operator: many modes at the same time

**Good sites.** Let s >= 1 and K = Λ(j,s)\{j}, w, v as in (2.1) with A = Λ(j,s). The site j is s-GOOD if there is E_0 ∈ R\spec H_K with
 v(E_0) = V_j and |w(E_0)_x| <= ae^{-|x-j|} for all x ∈ K.
This is a condition on V in Λ(j,s). [Different from BLIND.md: no gap condition here; it is (L1) below.]

**Lemma D1.** Let 2dC_1|ε|^{1/2} <= e^{-2}. For all j and s >= 1: P(j is not s-good) <= C_3|ε|^{1/2}, C_3 = C_3(d,D_0,V_*). If j is s-good, E_0 is unique; we call it E_j^{loc}; |E_j^{loc}-V_j| <= |ε|.

Proof. Fix E ∈ R. By Lemma 1, 𝔼|w(E)_x|^{1/2} <= |ε|^{1/2}Σ_{y∈N(j)}𝔼|G_K(x,y;E)|^{1/2} <= |ε|^{1/2}2dC_1e^{2}e^{-2|x-j|}, so by Chebyshev P(|w(E)_x| > ae^{-|x-j|} for some x ∈ K) <= Σ_xa^{-1/2}e^{|x-j|/2}|ε|^{1/2}2dC_1e^2e^{-2|x-j|} <= C|ε|^{1/2}. Let 𝒜 = {E ∈ [-V_*-1,V_*+1]\spec H_K : |w(E)_x| <= ae^{-|x-j|} for all x ∈ K}; it depends on V_K only, and by Fubini 𝔼|[-V_*-1,V_*+1]\𝒜| <= C|ε|^{1/2}. On 𝒜: |v(E)-E| <= |ε|2da <= |ε|, and v is injective: if E ≠ E', v(E) = v(E') = t then (1,w(E)), (1,w(E')) are eigenvectors of H_{Λ(j,s)} (with V_j = t) for different eigenvalues, so 1+w(E)·w(E') = 0, but |w(E)·w(E')| <= a^2C_9 < 1. (The same argument gives the uniqueness of E_0.) Since v' >= 1, |v(𝒜)| >= |𝒜|, and v(𝒜) ⊂ [-V_*-1-|ε|,V_*+1+|ε|]; hence |[-V_*,V_*]\v(𝒜)| <= 2|ε|+|[-V_*-1,V_*+1]\𝒜|. V_j is independent of V_K with density <= D_0: P(V_j ∉ v(𝒜)) <= D_0(2|ε|+C|ε|^{1/2}). ∎

**Choice of ε_0:** ε_0 <= 1, 2dC_1ε_0^{1/2} <= e^{-2}, C(d)C_3ε_0^{1/2} <= 1/2 with the constant C(d) >= 1 of 10.2. It depends on d,D_0,V_* only. From now on 0 < |ε| <= ε_0.

**Lemma D2.** Let 𝒟 ⊂ Z^d be finite, G ⊂ 𝒟, s >= 1, 0 < b < 1 <= g, V a real potential on 𝒟, t^0 := V|_G. Assume
 (L0) for j ∈ G: Λ(j,s+1) ⊂ 𝒟 and j is s-good;
 (L1) dist(E_j^{loc}, spec H_{𝒟\{j}}) >= 4b for j ∈ G;
 (L2) Q_𝒟(x,y) <= ge^{-|x-y|} for x,y ∈ 𝒟;
 (L3) |𝒟|d(2s+1)^de^{-s} <= ab^2.
Let H_𝒟(t) be H_𝒟 with V_j replaced by t_j, j ∈ G, and b° := a_1b/(20C_8g|𝒟|). On {t ∈ C^G : |t-t^0|_∞ < b°} there are analytic functions 𝔢_j(t) ∈ C, ψ_j(t) ∈ C^𝒟 (j ∈ G) and Ω(t) (matrix on C^𝒟) such that
 (i) H_𝒟(t)ψ_j = 𝔢_jψ_j, ψ_j·ψ_l = δ_{jl}; they are real for real t, and they do not depend on the choice of the base point t^0 (if t lies in two such neighbourhoods);
 (ii) Ω^TΩ = ΩΩ^T = 1, Ωδ_j = ψ_j for j ∈ G, Ω^TH_𝒟(t)Ω = diag(𝔢_j)_{j∈G} ⊕ H''(t), H'' symmetric on C^{𝒟\G}; ||Ω-1|| <= 1/1000;
 (iii) |ψ_j(t)(x)| <= 3C_8g^2e^{-|x-j|/2}, ||ψ_j(t)|| <= 1.01, ∂_{t_i}𝔢_j = ψ_j(i)^2 (i ∈ G);
 (iv) for real t: ψ_j(j)^2 >= 0.999 and Σ_{l∈G\{j}}|ψ_l(j)| <= 1/1000; moreover |𝔢_j(t^0)-V_j| <= |ε|/100.

Proof. Step 1 (t = t^0). Let j ∈ G, K = 𝒟\{j}, E_0 = E_j^{loc}, and let w^0 ∈ R^K be the vector w(E_0) of the small box, extended by 0. Then (E_0-H_K)w^0 = ε1_{N(j)}-εζ, where ζ(y) = Σ_{x~y,|x-j|=s}w^0_x for |y-j| = s+1 and ζ = 0 elsewhere; ||ζ|| <= 2d(2s+1)^dae^{-s} <= (2s+1)^de^{-s}. For w_K(E) := ε(E-H_K)^{-1}1_{N(j)} and v_K(E) := E-ε1_{N(j)}·w_K(E) we get by (L1)
 ||w_K(E_0)-w^0|| = |ε| ||(E_0-H_K)^{-1}ζ|| <= ϵ_1 := (2s+1)^de^{-s}/(4b),  |v_K(E_0)-V_j| = |ε1_{N(j)}·(w_K(E_0)-w^0)| <= (2d)^{1/2}ϵ_1 <= b.
On (E_0-4b,E_0+4b) v_K is analytic with v_K' >= 1. So there is exactly one 𝔢_j^0 in this interval with v_K(𝔢_j^0) = V_j, and |𝔢_j^0-E_0| <= (2d)^{1/2}ϵ_1 <= b, dist(𝔢_j^0,spec H_K) >= 3b. Put w_j := w_K(𝔢_j^0). By the resolvent identity ||w_j-w_K(E_0)|| <= (2d)^{1/2}ϵ_1/(3b), so ||w_j-w^0|| <= 2dϵ_1/b =: ϵ_2, and |𝒟|ϵ_2 <= a by (L3). Hence |w_j(x)| <= ae^{-|x-j|}+ϵ_2 for x ∈ K, and
 (2.2) Σ_x|w_j(x)| <= aC_9+a <= a_1 (j ∈ G),  Σ_{l∈G\{x}}|w_l(x)| <= a_1 (x ∈ 𝒟),  ||w_j|| <= a_1.
ψ_j^0 := c_j(1,w_j), c_j = (1+||w_j||^2)^{-1/2} ∈ [1-a_1^2,1], is a normalized eigenvector of H_𝒟(t^0) with eigenvalue 𝔢_j^0, and |𝔢_j^0-V_j| = |ε1_{N(j)}·w_j| <= |ε|a_1. The eigenvalues of H_𝒟 and of its compression H_K interlace, and dist(𝔢_j^0,spec H_K) >= 3b; so 𝔢_j^0 is a simple eigenvalue of H_𝒟(t^0) and all other eigenvalues of H_𝒟(t^0) have distance >= 3b from it. For j ≠ l in G: 𝔢_j^0 ≠ 𝔢_l^0, because ψ_j^0(j) >= 1-a_1^2 > a_1 >= |ψ_l^0(j)|. With A^0 := (ψ_j^0(x))_{x∈𝒟,j∈G} and the inclusion ι: C^G -> C^𝒟, (2.2) and Schur's test give ||A^0-ι|| <= a_1+a_1^2 <= 2a_1.

Step 2 (complex t). Let |t-t^0|_∞ < b°. For |E-𝔢_j^0| = b: ||(E-H_𝒟(t^0))^{-1}|| <= 1/b, hence ||(E-H_𝒟(t))^{-1}|| <= 2/b. Let P_j(t) = (2πi)^{-1}∮_{|E-𝔢_j^0|=b}(E-H_𝒟(t))^{-1}dE. It is analytic, a projection of rank one (continuity of the trace), commutes with H_𝒟(t), P_j^T = P_j because H_𝒟(t)^T = H_𝒟(t), P_jP_l = 0 for j ≠ l (disjoint discs), and ||P_j(t)-P_j(t^0)|| <= 2b°/b <= ϵ_3 := a_1/(10|𝒟|). Put χ_j := ψ_j^0·P_jψ_j^0 = (P_jψ_j^0)·(P_jψ_j^0), |χ_j-1| <= ϵ_3, and ψ_j(t) := χ_j^{-1/2}P_j(t)ψ_j^0, 𝔢_j(t) := ψ_j·H_𝒟(t)ψ_j. Then ψ_j·ψ_l = δ_{jl}, H_𝒟ψ_j = 𝔢_jψ_j, P_j = ψ_jψ_j^T, ||ψ_j(t)-ψ_j^0|| <= 3ϵ_3; everything is real for real t.
Independence of t^0: ||P_j(t)-δ_jδ_j^T|| <= ϵ_3+2||ψ_j^0-δ_j|| < 1/10. Two different spectral projections P,P' of rank one of H_𝒟(t) satisfy PP' = 0, and they cannot both be at distance < 1/10 from the projection e = δ_jδ_j^T, since ||e|| = ||e^2-PP'|| <= ||e-P||+||P|| ||e-P'|| < 1. So P_j(t) is determined by t, and ψ_j by P_j and Re ψ_j(j) > 0.
Differentiating 𝔢_j = ψ_j·H_𝒟ψ_j: ∂_{t_i}𝔢_j = ψ_j(i)^2+𝔢_j∂_{t_i}(ψ_j·ψ_j) = ψ_j(i)^2.
A(t) := (ψ_j(t)(x))_{x,j}: A^TA = 1_G and ||A(t)-ι|| <= 2a_1+|G|^{1/2}3ϵ_3 <= 3a_1. Let ι_c: C^{𝒟\G} -> C^𝒟 be the inclusion, A_2 := ι_c^TA = ι_c^T(A-ι), ||A_2|| <= 3a_1, N := 1-A_2A_2^T (on C^{𝒟\G}), N^{-1/2} = binomial series (symmetric), and
 Ω := Aι^T+(1-AA^T)ι_cN^{-1/2}ι_c^T.
With B := (1-AA^T)ι_cN^{-1/2}: A^TA = 1; A^TB = (A^T-A^TAA^T)ι_cN^{-1/2} = 0; B^TB = N^{-1/2}ι_c^T(1-AA^T)ι_cN^{-1/2} = N^{-1/2}NN^{-1/2} = 1. So Ω^TΩ = 1, hence ΩΩ^T = 1, Ωδ_j = ψ_j. For x ∉ G: (Ω^TH_𝒟Ω)(x,j) = (Ωδ_x)·H_𝒟ψ_j = 𝔢_j(Ωδ_x)·(Ωδ_j) = 0. And ||B-ι_c|| <= ||AA_2^TN^{-1/2}||+||N^{-1/2}-1|| <= 4a_1, so ||Ω-1|| <= 7a_1 <= 1/1000.

Step 3 (decay). Let |||M||| := sup_xΣ_ye^{|x-y|/2}|M(x,y)| (submultiplicative). On the circle |(E-H_𝒟(t^0))^{-1}(x,y)| <= Q_𝒟(x,y)/b <= (g/b)e^{-|x-y|}, so |||(E-H_𝒟(t^0))^{-1}||| <= C_8g/b; as |||diag(t-t^0)||| < b° <= b/(20C_8g), |||(E-H_𝒟(t))^{-1}||| <= 2C_8g/b and |||P_j(t)||| <= 2C_8g. Since |ψ_j^0(y)| <= Q_𝒟(y,j)/ψ_j^0(j) <= 1.01ge^{-|y-j|}, |ψ_j(t)(x)| <= 1.01Σ_y|P_j(t)(x,y)|1.01ge^{-|y-j|} <= 1.03g|||P_j(t)|||e^{-|x-j|/2} <= 3C_8g^2e^{-|x-j|/2}.
(iv) For real t: ψ_j(j) >= c_j-3ϵ_3 >= 1-2a_1, so ψ_j(j)^2 >= 1-4a_1; Σ_{l≠j}|ψ_l(j)| <= Σ_l|w_l(j)|+3ϵ_3|G| <= 2a_1. ∎

**Lemma D3.** Let 𝒟 be finite, s >= 1, 0 < b < 1 <= g. Then P((L1) fails for some s-good j ∈ 𝒟 with Λ(j,s+1) ⊂ 𝒟) <= 16D_0b|𝒟|^2, and P((L2) fails) <= C_2|𝒟|^2/g.

Proof. Fix j and V on 𝒟\{j}. Let 𝒜' = {E ∈ R\spec H_{Λ(j,s)\{j}} : |w(E)_x| <= ae^{-|x-j|} for all x}, Y = {E : dist(E,spec H_{𝒟\{j}}) < 4b}, |Y| <= 8b|𝒟|. If j is good and (L1) fails for j, then V_j ∈ v(𝒜'∩Y). v is C^1 with v' = 1+||w||^2 <= 2 on 𝒜'. So this set has measure <= 16b|𝒟|, and V_j is independent of V on 𝒟\{j}. Sum over j. The second claim: P(Q_𝒟(x,y) > ge^{-|x-y|}) <= C_2e^{-|x-y|}/g by Lemma 2; sum over x,y. ∎

===== END OF PART 2/7 =====

===== BLIND-D.md, PART 3/7 (sections 3, 4, 5) =====

## 3. Parameters (deterministic; none depends on V or τ)

Given: d,D_0,V_*,ε (0<|ε|<=ε_0), β ∈ (0,1), λ, p and L >= L_*(d,D_0,V_*,ε,β,λ). For n >= 0:

 L_n = (6/5)^{n/β}L, so L_n^β = (6/5)^nL^β;  l_n = [L_n] (integer part);  μ_n = exp(-100L_n^β), so μ_{n+1} = μ_n^{6/5};  η_n = μ_n^{1/3};
 g_n = L_n^{2d+20};  b_n = L_n^{-2d-20};  b_n° = L_n^{-5d-50};  s'_n = ⌈(log L_n)^2⌉;  h_n = ⌈5log(1/μ_n)⌉;
and for n >= 1:
 δ_n = 1/(6n(n+1));  σ_1 = 2, σ_{n+1} = σ_n-3δ_n (so 3/2 <= σ_n <= 2);  K_n = δ_n^{-1}log(1/μ_n);  s_n = ⌈2log(1/μ_n)⌉;
 γ_n = μ_n^{1/50} (small divisors);  ϰ_n = μ_{n-1}^{11/500} (radii in parameter space).
So ϰ_{n+1} = γ_nμ_n^{1/500} and γ_n/ϰ_n = μ_{n-1}^{(6/5)/50-11/500} = μ_{n-1}^{1/500} = μ_n^{1/600}.

Regions: s_0 := 0, l_n^+ = l_n+s_n; Λ_n = B(0,l_n), Λ_n^+ = B(0,l_n^+), A_n = Λ_n^+\Λ_n (n >= 1), and for n >= 1
 𝒟_n = {x : l_{n-1}^+ +2 <= |x| <= l_n-1},  𝒟_n° = {x : l_{n-1}^+ +2+h_n <= |x| <= l_n-1-h_n}.
For x ∈ 𝒟_n: L_{n-1} < |x| < L_n, so (5/6)L_n^β < |x|^β < L_n^β. If x ∈ 𝒟_n, y ∉ 𝒟_n, x~y, then |y| ∈ {l_{n-1}^+ +1, l_n}, and |x-j| >= h_n for all j ∈ 𝒟_n°.

Domains and actions: r_0 = r_0^+ = μ_0 = exp(-100L^β); for n >= 1
 ρ_{(n)} = (r_{n-1}^+)^2e^{-4L_n^β}/(100(3L_n)^d),  r_n = ρ_{(n)}^{1/2}/5,  r_n^+ = η_nr_n.
For j ∈ 𝒟_n put ρ_j^0 := ρ_{(n)}, and for τ ∈ [1,2]^{Z^d}: ρ_j = τ_jρ_j^0.

**The set S.** S^{(n)}(V) := {j ∈ 𝒟_n° : j is s'_n-good for V}, S_n(V) := S^{(1)}∪...∪S^{(n)}, S(V) := ∪_nS^{(n)}(V). For j ∈ 𝒟_m let m(j) := m.

**(3.1) Counting.** Let q = (d+1)/β. There is C_β = C(d,β) >= 1 such that for every finite J ⊂ Z^d\{0}, u ∈ (0,1], K >= 1:
 Σ_{k∈Z^J}e^{-u|k|_w} = Π_{j∈J}coth(u|j|^β/2) <= exp(C_βu^{-q}),  #{k ∈ Z^J : |k|_w <= K} <= exp(2C_βK^{(d+1)/(d+1+β)}).
Proof. Σ_{m∈Z}e^{-y|m|} = coth(y/2), and y^q·log coth(y/2) is bounded on (0,∞) (it tends to 0 for y -> 0 and y -> ∞); so the logarithm of the product is <= CΣ_{j≠0}(u|j|^β)^{-q} = Cu^{-q}Σ_{j≠0}|j|^{-(d+1)}. The second number is <= e^{uK}exp(C_βu^{-q}) for every u; take u = K^{-β/(d+1+β)}. ∎

**(3.2) Sub-exponential factors.** β' := β(d+1+β/2)/(d+1+β), so β(d+1)/(d+1+β) < β' < β; Z_n := exp(L_n^{β'}). If L >= L_*, then for all n each of the following numbers is <= Z_n: 10^9/|ε|, all constants C and C_β below, (3L_{n+1})^{20d}, n, 1/δ_n, K_n, g_n, 1/b_n, 1/b_n°, 2^{(2s'_n+1)^d}, Θ_n := sup_JΣ_{k∈Z^J}e^{-δ_n|k|_w}, #{k ∈ Z^J : |k|_w <= K_n}.
[n <= 6log L_n because (6/5)^n <= L_n^β; so 1/δ_n and log Θ_n <= C_βδ_n^{-q} are bounded by powers of log L_n, K_n <= C(log L_n)^2L_n^β, and by (3.1) the last number is <= exp(C(log L_n)^2L_n^{β(d+1)/(d+1+β)}).]
 (3.3) Z_n^{20} <= μ_n^{-1/10000} for all n >= 0, because 20L_n^{β'} <= L_n^β/100 for L >= L_*.
"By (3.3)" means: a product of at most 20 numbers of the list is beaten by the power μ_n^{1/10000}. L_* is also so large that: 2l_n^+ +1 <= 3L_n (so |Λ_n^+| <= (3L_n)^d and l_n^+ <= 2L_n); s'_n+2 <= h_n; ϰ_{n+1} <= ϰ_n/2; ϰ_n <= b_n°; b_n° is smaller than the radius b° of Lemma D2 for 𝒟 = 𝒟_n, s = s'_n, b = b_n, g = g_n [b° >= cL_n^{-5d-40}]; (L3) holds for these data [e^{-(log L_n)^2} is smaller than any power of 1/L_n]; Σ_nμ_n <= |ε|/2; Σ_{n>=1}nμ_n/ϰ_n <= 10^{-4}; |λ|μ_0^2 <= (1/2)μ_1e^{-4L_1^β}/(2500(3L_1)^d) [possible: the right side is μ_0^{156/125}/(5000(3L_1)^d)]. All these are conditions of the form "true for all n if L is large". p does not appear.

**(3.4) Size of the actions = statement (ii).** We have r_{n+1} = r_n^+e^{-2L_{n+1}^β}/(50(3L_{n+1})^{d/2}) and r_n^+ = r_ne^{-(100/3)L_n^β} (n >= 1). So for L >= L_*: log(1/r_{n+1}) <= log(1/r_n)+((100/3)(5/6)+3)L_{n+1}^β <= log(1/r_n)+31L_{n+1}^β, and with Σ_{m<=n+1}L_m^β <= 6L_{n+1}^β, log(1/r_0) = 100L_0^β <= 84L_{n+1}^β: log(1/r_{n+1}) <= 270L_{n+1}^β. For j ∈ 𝒟_{n+1}: ρ_j^0 = 25r_{n+1}^2 >= exp(-540L_{n+1}^β) >= exp(-648|j|^β), and ρ_j^0 <= e^{-4L_{n+1}^β} <= e^{-4|j|^β}. This is (ii) with C' = 700 for every S ⊂ ∪𝒟_n.

## 4. Formalism and the inductive statement

For a finite J ⊂ Z^d\{0} use variables (θ,I,z,z̄) ∈ (C/2πZ)^J × C^J × l^2(Z^d\J) × l^2(Z^d\J) and the domains
 D(σ,r) = { |Im θ_j| < σ|j|^β, |I_j| < r^2 (all j ∈ J), ||z|| < r, ||z̄|| < r }.
(The widths of the strips grow with |j|: this is the main change.) |G|_{σ,r} = sup over D(σ,r) and over the parameters in question. If G is analytic on D(σ,r), the Fourier coefficients satisfy |G_k| <= |G|_{σ,r}e^{-σ|k|_w}.

**Inductive statement 𝒮(n), n >= 1.** Fixed: τ ∈ [1,2]^{Z^d}; a finite (deterministic) set 𝐣 ⊂ 𝒟_1°∪...∪𝒟_n°; V' = (V_x)_{x∉𝐣}. Put 𝐣^{(m)} = 𝐣∩𝒟_m, 𝐣_m = 𝐣∩Λ_m. Variables: t = (t_j)_{j∈𝐣} = (V_j)_{j∈𝐣}; H(t) = εΔ+(t,V'); t|_m = (t_j)_{j∈𝐣_m}. There is a set 𝒢_n = 𝒢_n(𝐣) ⊂ [-V_*,V_*]^𝐣 (depending on V',τ; it may be empty) such that with 𝒪_n = {t ∈ C^𝐣 : |t-t^0|_∞ < ϰ_n for some t^0 ∈ 𝒢_n}:
 (A1) For t^0 ∈ 𝒢_n the potential V = (t^0,V') satisfies S_n(V) = 𝐣, and (L1), (L2) hold for 𝒟 = 𝒟_m, G = 𝐣^{(m)}, s = s'_m, b = b_m, g = g_m, m = 1..n. Moreover t^0|_m ∈ 𝒢_m(𝐣_m) for m < n. So Lemma D2 gives 𝔢_j, ψ_j (j ∈ 𝐣^{(m)}) and a matrix Ω_m, analytic functions of (t_j)_{j∈𝐣^{(m)}} on 𝒪_n and even on the b_m°-neighbourhood of 𝒢_n. Ω_m is extended by 1 outside 𝒟_m; Ŝ_n := Ω_1···Ω_n (commuting, disjoint supports; ||Ŝ_n-1|| <= 1/1000).
 (A2) There are ν^{(m)}: 𝒪_m(𝐣_m) -> C^{𝐣_m} and matrices W^{(m)} on 𝒪_m(𝐣_m), 1 <= m < n, analytic functions of t|_m, real resp. Hermitian for real t, Σ_j|ν_j^{(m)}| <= μ_m, ||W^{(m)}|| <= μ_m, W^{(m)}(x,y) = 0 unless x,y ∈ Λ_m\𝐣_m, and we put
   ω_j^{(n)}(t) = 𝔢_j(t)+Σ_{m=m(j)}^{n-1}ν_j^{(m)}(t|_m)  (j ∈ 𝐣),
   H_n(t) = 1_{Z^d\𝐣}Ŝ_n^TH(t)Ŝ_n1_{Z^d\𝐣}+Σ_{m=1}^{n-1}W^{(m)}(t|_m).
   Consequently H_n(x,y) = H(x,y) unless both x,y ∈ Λ_n.
 (A3) P_n is analytic on D(σ_n,r_n)×𝒪_n (J = 𝐣), real, gauge invariant, |P_n|_{σ_n,r_n} <= μ_nr_n^2, and
   P_n = P_n^{in}(θ,I,(z_x,z̄_x)_{x∈Λ_n\𝐣})+(λ/(p+1))Σ_{x∉Λ_n}(z_xz̄_x)^{p+1}.
 (A4) Ψ_n: D(σ_n,r_n)×𝒪_n -> {||u||<r_0, ||ū||<r_0} is analytic, canonical for each t, maps real points to real points for real t, and 𝓗∘Ψ_n = const(t)+ω^{(n)}(t)·I+(H_n(t)z)·z̄+P_n.

## 5. Exciting all good sites of an annulus

Let n >= 0. For n >= 1 suppose that after the KAM step (section 6) we have on D(σ_{n+1},r_n^+), for t in the ϰ_{n+1}-neighbourhood of a set 𝒢_n^+ ⊂ 𝒢_n(𝐣), the Hamiltonian ω^+·I+(H_n^+z)·z̄+P_n^+, ω^+ = ω^{(n)}+ν^{(n)}, H_n^+ = H_n+W^{(n)} with ν^{(n)}, W^{(n)} as in (A2), P_n^+ real and gauge invariant and
 (5.1) |P_n^+| <= (1/2)μ_{n+1}r_{n+1}^2,  P_n^+ = P_n^{+,in}(θ,I,(z_x,z̄_x)_{|x|<=l_n^+ +1})+(λ/(p+1))Σ_{|x|>l_n^+ +1}(z_xz̄_x)^{p+1},
and that 𝒢_n^+ depends only on V_x, x ∈ Λ_n^+. For n = 0 (𝐣 = ∅, H_0^+ = H, P_0^+ = P_0, no θ,I) this is true: |P_0| <= |λ|r_0^{2p+2} <= |λ|μ_0^2r_0^2 <= (1/2)μ_1r_1^2 by the last condition on L_*, since r_1^2 = r_0^2e^{-4L_1^β}/(2500(3L_1)^d).

Let G ⊂ 𝒟_{n+1}° (possibly empty) and define
 (5.2) 𝒢_{n+1}(𝐣∪G) := {(t,t'') : t ∈ 𝒢_n^+(𝐣), t'' ∈ [-V_*,V_*]^G, and for the potential which is t'' on G and V' elsewhere: S^{(n+1)} = G, and (L1), (L2) hold for 𝒟_{n+1}, G, s'_{n+1}, b_{n+1}, g_{n+1}}   (𝒢_1(G): the same without t).
The new conditions involve only V_x, x ∈ 𝒟_{n+1}. Let Ω = Ω_{n+1}(t'') be the matrix of Lemma D2 for 𝒟_{n+1}, G; it is defined for |t''-t''^0|_∞ < ϰ_{n+1}, because ϰ_{n+1} <= b_{n+1}°. Define T_{n+1}: (θ,θ'',I,I'',z',z̄') -> (θ,I,z,z̄) by
 z = Ω(Σ_{j∈G}q_jδ_j+z'), z̄ = Ω(Σ_{j∈G}q̄_jδ_j+z̄'), q_j = (ρ_j+I_j)^{1/2}e^{-iθ_j}, q̄_j = (ρ_j+I_j)^{1/2}e^{iθ_j}, z',z̄' ∈ l^2(Z^d\(𝐣∪G)).
It is canonical (examples (α), (β)) and commutes with the gauge action. On D(σ_{n+1},r_{n+1}): |I_j| < r_{n+1}^2 = ρ_{(n+1)}/25 < ρ_j, and since |j| < L_{n+1} and σ_{n+1} <= 2, |q_j|^2,|q̄_j|^2 <= (2+1/25)ρ_{(n+1)}e^{4L_{n+1}^β} = 2.04(r_n^+)^2/(100(3L_{n+1})^d). There are at most (3L_{n+1})^d indices j ∈ G, so
 (5.3) (Σ_{j∈G}|q_j|^2)^{1/2} <= 0.15r_n^+ (same for q̄),  ||z||,||z̄|| <= 1.001(0.15+0.02)r_n^+ < r_n^+.
So T_{n+1} maps D(σ_{n+1},r_{n+1}) (for 𝐣∪G) into D(σ_{n+1},r_n^+) (for 𝐣).

The quadratic part: Ω^TH_n^+Ω is diag(𝔢_j)⊕H'' on l^2(𝒟_{n+1}), because H_n^+ = H there (W^{(m)}, Ŝ_n, m <= n, live on Λ_n). Its entries between j ∈ G and y ∉ 𝒟_{n+1} are εψ_j^∂(y), ψ_j^∂(y) = Σ_{x∈𝒟_{n+1},x~y}ψ_j(x), non-zero only for |y| ∈ {l_n^+ +1,l_{n+1}}, and then |x-j| >= h_{n+1}. By Lemma D2(iii) and e^{-h_{n+1}/2} <= μ_{n+1}^{5/2}, (3.3):
 (5.4) ||ψ_j^∂|| <= (3L_{n+1})^{d}·2d·3C_8g_{n+1}^2μ_{n+1}^{5/2} <= μ_{n+1}^2.
Hence 𝓗∘Ψ_n∘Φ_n∘T_{n+1} = const+ω^+·I+Σ_{j∈G}𝔢_jI_j+(H_{n+1}z')·z̄'+P_{n+1}, H_{n+1} as in (A2), and
 P_{n+1} = P_n^+∘T_{n+1}+εΣ_{j∈G}Σ_yψ_j^∂(y)(q_jz̄'_y+q̄_jz'_y).
The second term is <= 2(Σ_j|q_j|)max_j||ψ_j^∂||r_{n+1} <= 2(3L_{n+1})^{d/2}0.15r_n^+μ_{n+1}^2r_{n+1}; as r_n^+ = 50(3L_{n+1})^{d/2}e^{2L_{n+1}^β}r_{n+1} and e^{2L_{n+1}^β} = μ_{n+1}^{-1/50}, it is <= 15(3L_{n+1})^dμ_{n+1}^{2-1/50}r_{n+1}^2 <= (1/2)μ_{n+1}r_{n+1}^2. With (5.1): |P_{n+1}| <= μ_{n+1}r_{n+1}^2 on D(σ_{n+1},r_{n+1}). Locality with Λ_{n+1} is clear. With Ψ_{n+1} := Ψ_n∘Φ_n∘T_{n+1} (Ψ_1 = T_1) we get 𝒮(1) from n = 0, and 𝒮(n+1). ∎

===== END OF PART 3/7 =====

===== BLIND-D.md, PART 4/7 (section 6) =====

## 6. The KAM step (n >= 1)

𝒮(n) is given. We drop the index n: μ,r,σ,δ,η,γ,g,K,Θ,Λ,Λ^+,A mean μ_n,r_n,...; ω = ω^{(n)}, N = ω·I+(H_nz)·z̄, P = P_n, l = l_n, l^+ = l_n^+. B := Λ^+\𝐣 (finite), H^+(t) := 1_BH_n(t)1_B. Recall H_n(x,y) = H(x,y) if x or y is outside Λ, and |j| <= l-1-h_n for j ∈ 𝐣.

**6.1 Conditions.**
 (FM_n) Q_A(x,y) <= ge^{-|x-y|} for x,y ∈ A (a condition on V_x, x ∈ A_n; it does not involve t).
 (SD_n) at t^0 ∈ 𝒢_n: for all k ∈ Z^𝐣 with 0 < |k|_w <= K, all E ∈ spec H^+(t^0) ∪ spec H_A, all E' ∈ spec H^+(t^0):
   |k·ω| >= γ, |k·ω-E| >= γ, |k·ω+E-E'| >= γ, |k·ω-E-E'| >= γ  (ω = ω^{(n)}(t^0)).
 𝒢_n^+ := {t^0 ∈ 𝒢_n : (SD_n) holds at t^0} if (FM_n) holds, := ∅ otherwise. It depends only on V_x, x ∈ Λ_n^+ (and τ).
From now on t^0 ∈ 𝒢_n^+, |t-t^0|_∞ < ϰ_{n+1} (<= ϰ_m/2 <= b_m°/2 for m <= n).

**6.2 Variation with t.** By Lemma D2(iii), Σ_i|∂_{t_i}𝔢_j| = ||ψ_j||^2 <= 1.03, so |𝔢_j(t)-𝔢_j(t^0)| <= 1.03ϰ_{n+1}. By (1.1) and (A2): Σ_j|ν_j^{(m)}(t)-ν_j^{(m)}(t^0)| <= 2μ_mϰ_{n+1}/ϰ_m, ||W^{(m)}(t)-W^{(m)}(t^0)|| <= 2μ_mϰ_{n+1}/ϰ_m (m < n), and ||Ŝ_n(t)-Ŝ_n(t^0)|| = max_m||Ω_m(t)-Ω_m(t^0)|| <= 2.1ϰ_{n+1}/b_n°. So |ω(t)-ω(t^0)|_∞ <= 2ϰ_{n+1}, ||H_n(t)-H_n(t^0)|| <= Cϰ_{n+1}/b_n°, and by (3.3), ϰ_{n+1} = γμ^{1/500}:
 (6.1) K|ω(t)-ω(t^0)|_∞+2||H_n(t)-H_n(t^0)|| <= Z_n^3ϰ_{n+1} <= γ/(4C_8g).
(The number of modes does not enter, except through Z_n.)

**6.3 Low order part.** For y = (θ,I,z,z̄) ∈ D(σ,r), ζ -> P(θ,ζ^2I,ζz,ζz̄) = Σ_mζ^mP^{(m)}(y) is analytic in |ζ| < 1, so |P^{(m)}|_{σ,r} <= μr^2. P^{low} := P^{(0)}+P^{(1)}+P^{(2)}, P^{high} := P-P^{low}; by homogeneity
 (6.2) |P^{high}|_{σ,2ηr} <= Σ_{m>=3}(2η)^mμr^2 <= 16η^3μr^2.
P^{low} = a+α·I+f·z+f'·z̄+(Yz)·z+(Xz)·z̄+(Y'z̄)·z̄, coefficients depending on θ (and t), Y,Y' symmetric. As 2p+2 >= 4, by (A3) f,f',X,Y,Y' live on Λ\𝐣. Cauchy's estimate in all I_j together, resp. in z, z̄, gives for |Im θ_j| < σ|j|^β
 (6.3) |a| <= μr^2, Σ_{j∈𝐣}|α_j| <= μ, ||f||,||f'|| <= μr, ||X||,||Y||,||Y'|| <= μ;
the k-th Fourier coefficients obey the same bounds times e^{-σ|k|_w}. Gauge invariance: a_k,α_k,X_k ≠ 0 only if Σk_j = 0; f_k only if Σk_j = 1; f'_k: -1; Y_k: 2; Y'_k: -2. Let R := Σ_{|k|_w<=K}(P^{low})_ke^{ik·θ}. Its part with k = 0 is
 [R] = a_0+α_0·I+(X_0z)·z̄;  ν^{(n)} := α_0, W^{(n)} := X_0.
These are analytic on all of 𝒪_n, Σ_j|ν_j^{(n)}| <= μ, ||W^{(n)}|| <= μ, real / Hermitian for real t: this is (A2) for m = n.

**6.4 Homological equation.** {N,F} = -ω·F_θ-i(H_n^Tz̄)·F_{z̄}+i(H_nz)·F_z. Let F = Σ_{0<|k|_w<=K}e^{ik·θ}(a_k^F+α_k^F·I+f_k^F·z+f'^F_k·z̄+(Y_k^Fz)·z+(X_k^Fz)·z̄+(Y'^F_kz̄)·z̄), z-coefficients supported in B, solve
 i(k·ω)a_k^F = a_k,  i(k·ω)α_k^F = α_k,  i(k·ω-H^{+T})f_k^F = f_k,  i(k·ω+H^+)f'^F_k = f'_k,
 i(k·ω X^F+H^+X^F-X^FH^+) = X_k,  i(k·ω Y^F-H^{+T}Y^F-Y^FH^+) = Y_k,  i(k·ω Y'^F+H^+Y'^F+Y'^FH^{+T}) = Y'_k.
For x ∈ B: (H_nz)_x = (H^+z_B)_x+εΣ_{y∉Λ^+,y~x}z_y, similarly for H_n^Tz̄. Hence
 (6.4) {N,F}+R = [R]+E^∂,  E^∂ = iεΣ_{|x|=l^+,|y|=l^+ +1,x~y}(z_yF_{z_x}-z̄_yF_{z̄_x}).
At t^0 H^+ is Hermitian, H^{+T} = conj H^+ has the same spectrum, and the seven linear operators (on C, C^𝐣, l^2(B), and B×B-matrices with the Hilbert-Schmidt norm) are i times self-adjoint operators whose eigenvalues are, up to sign and k -> -k, the numbers in (SD_n). So their inverses are bounded by 1/γ at t^0, and by (6.1) (and |k| <= |k|_w <= K) by 2/γ at t. The solutions are unique, analytic in t, and F is real and gauge invariant. X_k, Y_k, Y'_k are supported on Λ×Λ, so their Hilbert-Schmidt norms are <= |Λ|^{1/2}μe^{-σ|k|_w}. Summing over k with Σ_ke^{-δ|k|_w} <= Θ:
 (6.5) |F|_{σ-δ,r} <= Γ_1μr^2,  Σ_j|F_{I_j}| <= Γ_1μ on D(σ-δ,r),  Γ_1 := 14γ^{-1}|Λ|^{1/2}Θ <= μ^{-1/45}.

**6.5 Tails of F.** Let ϑ := 8dC_8gγ^{-1}μ. For |x| = l^+: |f_k^F(x)| <= ϑ||f_k^F||, |f'^F_k(x)| <= ϑ||f'^F_k||, and the row x and the column x of X_k^F, Y_k^F, Y'^F_k have l^2-norm <= ϑ·(Hilbert-Schmidt norm of the matrix).
Proof for the rows of X = X_k^F. For x ∈ A the row x of X_k is 0 and H_n(x,·) = H(x,·). So X_A := X|_{A×B} satisfies ℬ(t)X_A = -G, ℬ(t)Y := k·ω(t)Y+H_AY-YH^+(t), G(x,·) := ε1[|x|=l+1]Σ_{x'∈Λ,x'~x}X(x',·). On A×B-matrices use |||Y||| := sup_{x∈A}e^{(|x|-l)/2}||Y(x,·)||.
 - At t^0: let H_Aψ_a = E_aψ_a (ψ_a real), H^+φ_c = E'_cφ_c be orthonormal eigenbases and Z = ℬ(t^0)^{-1}Y. Then (Zφ_c)(x) = Σ_{x'∈A}𝒦_c(x,x')(Yφ_c)(x'), 𝒦_c(x,x') = Σ_aψ_a(x)ψ_a(x')/(k·ω+E_a-E'_c), |𝒦_c(x,x')| <= γ^{-1}Q_A(x,x') for all c by (SD_n). As ||Z(x,·)|| is the l^2-norm of c -> (Zφ_c)(x), Minkowski's inequality gives ||Z(x,·)|| <= Σ_{x'}γ^{-1}Q_A(x,x')||Y(x',·)||, so by (FM_n) |||ℬ(t^0)^{-1}||| <= γ^{-1}g sup_xΣ_{x'}e^{-|x-x'|}e^{(|x|-|x'|)/2} <= C_8gγ^{-1}.
 - At t: H_A does not depend on t; ℬ(t)-ℬ(t^0) is multiplication of the rows by a scalar plus right multiplication by a matrix, so its |||·|||-norm is <= γ/(4C_8g) by (6.1), and |||ℬ(t)^{-1}||| <= 2C_8gγ^{-1}.
 - |||G||| <= e^{1/2}2d||X||_2; for |x| = l^+ = l+s_n the weight is e^{s_n/2} >= 1/μ. So ||X(x,·)|| <= μ·2C_8gγ^{-1}·2de^{1/2}||X||_2 <= ϑ||X||_2.
Columns, Y^F and Y'^F: the same (H_A is real symmetric; the denominators are ±(k·ω±E_a±E'_c), all in (SD_n) for k or -k). For f^F: (k·ω-H_A)f^F|_A = ε1[|x|=l+1]Σ_{x'∈Λ,x'~x}f^F(x') and |(k·ω(t)-H_A)^{-1}(x,x')| <= (2/γ)Q_A(x,x'); the same for f'^F. ∎
Consequently |F_{z_x}|,|F_{z̄_x}| <= ϑΓ_1μr on D(σ-δ,r) for |x| = l^+, and
 (6.6) |E^∂|_{σ-δ,r} <= 4d|Λ^+|ϑΓ_1μr^2 <= μ^{2-1/20}r^2  (because 1/50+1/45 < 1/20).

**6.6 The flow.** On D(σ-2δ,r/2), by (6.5) and Cauchy (the strip in θ_j is reduced by δ|j|^β >= δ): |F_{θ_j}| <= Γ_1μr^2/δ, Σ_j|F_{I_j}| <= Γ_1μ, ||F_z||,||F_{z̄}|| <= 2Γ_1μr. Since 2Γ_1μ <= δη^2 (η = μ^{1/3}), an orbit of F which starts in D(σ-3δ,ηr) changes in time <= 1 every θ_j by at most Γ_1μ <= δ, every I_j by at most Γ_1μr^2/δ <= η^2r^2, z and z̄ by at most 2Γ_1μr <= ηr, as long as it stays in D(σ-2δ,2ηr) ⊂ D(σ-2δ,r/2). So the flow Φ^s, 0 <= s <= 1, maps D(σ-3δ,ηr) into D(σ-2δ,2ηr), and
 (6.7) |θ∘Φ^s-θ|_∞ <= Γ_1μ <= η^2.
Φ_n := Φ := Φ^1. F depends only on θ,I,z_B,z̄_B; so Φ^s does not change z_x,z̄_x for x ∉ Λ^+ and does not depend on them.

**6.7 The new perturbation.** N∘Φ = N+∫_0^1{N,F}∘Φ^sds and (6.4) give (N+P)∘Φ = N+[R]+P^+,
 P^+ = ∫_0^1([R]∘Φ^s-[R])ds+∫_0^1(R∘Φ-R∘Φ^s)ds+∫_0^1E^∂∘Φ^sds+(P-R)∘Φ.
Estimate on D(σ-3δ,ηr) = D(σ_{n+1},r_n^+). With Γ_2 := 7Θ: |R|_{σ-δ,r} <= Γ_2μr^2, Σ_j|R_{I_j}| <= Γ_2μ, the same for [R]. By Cauchy on D(σ-2δ,r/2) (sup over j for the θ_j-derivatives, sum over j for the I_j-derivatives)
 |{R,F}| <= (Γ_2μr^2/δ)Γ_1μ+Γ_2μ(Γ_1μr^2/δ)+2(2Γ_2μr)(2Γ_1μr) <= 10δ^{-1}Γ_1Γ_2μ^2r^2;
so the first two integrals together are <= 20δ^{-1}Γ_1Γ_2μ^2r^2 <= μ^{2-1/40}r^2; the third is <= μ^{2-1/20}r^2. On D(σ-2δ,2ηr): |P^{low}-R| <= 7μr^2Σ_{|k|_w>K}e^{-2δ|k|_w} <= 7Θe^{-δK}μr^2 = Γ_2μ^2r^2, |P^{high}| <= 16η^3μr^2 = 16μ^2r^2. Altogether
 |P^+| <= 4μ^{2-1/20}r^2 = 4μ_n^{2-1/20-2/3}(r_n^+)^2 = 4μ_n^{77/60}(r_n^+)^2.
On the other hand μ_{n+1}r_{n+1}^2 = μ_{n+1}e^{-4L_{n+1}^β}(r_n^+)^2/(2500(3L_{n+1})^d) = μ_n^{(6/5)(26/25)}(r_n^+)^2/(2500(3L_{n+1})^d), (6/5)(26/25) = 156/125, and 77/60-156/125 = 53/1500 > 0. So by (3.3) |P^+| <= (1/2)μ_{n+1}r_{n+1}^2. P^+ is real, gauge invariant and has the locality required in (5.1). So (5.1) holds with P_n^+ = P^+ (the constant a_0 is dropped), and section 5 gives 𝒮(n+1). ∎

(If 𝐣 = ∅ then F = 0 and the step is trivial.)

===== END OF PART 4/7 =====

===== BLIND-D.md, PART 5/7 (sections 7, 8) =====

## 7. Measure of the resonant parameters; S depends on V

**Lemma D4.** Let n >= 1, τ fixed, i ∈ 𝒟_1°∪...∪𝒟_n°, and fix V'' = (V_x)_{x≠i}. Let Y be the set of all t_i ∈ [-V_*,V_*] such that for V = (t_i,V'') and 𝐣 := S_n(V): i ∈ 𝐣, V|_𝐣 ∈ 𝒢_n(𝐣), and (SD_n) fails at V|_𝐣 for some k ∈ Z^𝐣 with |k_i| = max_l|k_l|. Then |Y| <= Z_n^6γ_n/ϰ_n.

Proof. (1) How many sets 𝐣 occur? Let i ∈ 𝒟_m. "j is s'_{m'}-good" (j ∈ 𝒟_{m'}°) depends on V in Λ(j,s'_{m'}) ⊂ 𝒟_{m'}. So when t_i varies, S_n(V) can change only at sites j ∈ Λ(i,s'_m), and S_n(V) takes at most 2^{(2s'_m+1)^d} <= Z_n values 𝐣. It is enough to estimate the part Y_𝐣 of Y with S_n(V) = 𝐣 for one fixed 𝐣 ∋ i.
(2) Choose a maximal subset of Y_𝐣 with mutual distances > ϰ_n/2; it has at most 1+4V_*/ϰ_n elements, and the intervals T = [t_i^0-ϰ_n/2,t_i^0+ϰ_n/2] around its points cover Y_𝐣. Fix T. The point t^0 = (t_i^0,V'')|_𝐣 is in 𝒢_n(𝐣); for t_i ∈ T (the other t_l fixed) t is real and |t-t^0|_∞ <= ϰ_n/2. So the functions ω^{(n)}(t), H^+(t) belonging to this fixed 𝐣 are defined and real analytic on T, no matter whether S_n(V) = 𝐣 holds there, and Lemma D2 (for real t) and Cauchy's estimate hold on T:
   Σ_l|∂_{t_i}ν_l^{(m')}| <= 2μ_{m'}/ϰ_{m'}, ||∂_{t_i}W^{(m')}|| <= 2μ_{m'}/ϰ_{m'}, ||∂_{t_i}Ω_m|| <= 3/b_m°; the first two are 0 for m' < m = m(i), because ν^{(m')}, W^{(m')} depend on t|_{m'} only; and Σ_{m'}2μ_{m'}/ϰ_{m'} <= 1/1000. (If t itself is in 𝒢_n(𝐣), the functions constructed with t as base point are the same: Lemma D2(i), and all other steps of the construction have unique solutions at t.)
(7.1) Claim: |∂_{t_i}(k·ω^{(n)})| >= 0.98|k_i|. By Lemma D2(iii) ∂_{t_i}𝔢_l = ψ_l(i)^2 for l ∈ 𝐣^{(m)}, and = 0 for the other l ∈ 𝐣. The ψ_l, l ∈ 𝐣^{(m)}, are orthonormal, so Σ_{l∈𝐣^{(m)}}ψ_l(i)^2 <= 1 (Bessel), and ψ_i(i)^2 >= 0.999. As |k_l| <= |k_i|:
   |∂_{t_i}(k·ω^{(n)})| >= |k_i|(ψ_i(i)^2-Σ_{l≠i}ψ_l(i)^2-Σ_{m'}Σ_l|∂_{t_i}ν_l^{(m')}|) >= |k_i|(0.999-0.001-0.001).
(7.2) Claim: the eigenvalues of H^+(t), as real analytic functions E(t_i) on T (Rellich, with normalized analytic eigenvectors φ ∈ l^2(B)), satisfy |E'| <= 1/100. Write M' = Ŝ_n^TH(t)Ŝ_n, W = Σ_{m'<n}W^{(m')}, Σ_i := Ω_m^T∂_{t_i}Ω_m. For real t Ω_m is orthogonal, so Σ_i is real antisymmetric, supported on 𝒟_m×𝒟_m, ||Σ_i|| <= 4/b_m°, and ∂_{t_i}M' = Ŝ_n^T|i><i|Ŝ_n+M'Σ_i-Σ_iM'. As φ is supported in B:
   E' = <φ,∂_{t_i}(M'+W)φ> = |(Ω_mφ)(i)|^2+2Re<Σ_iφ,M'φ>+<φ,(∂_{t_i}W)φ>.
 First term: φ = 0 on 𝐣, so it is <= Σ_{x∈𝒟_m\𝐣}Ω_m(i,x)^2 = 1-Σ_{l∈𝐣^{(m)}}ψ_l(i)^2 <= 1-ψ_i(i)^2 <= 1/1000. Third term: <= 1/1000. Second term: Σ_iφ is supported in 𝒟_m; on B: M'φ = Eφ-Wφ, and for j ∈ 𝐣^{(m)}: |(M'φ)(j)| = |Σ_yεψ_j^∂(y)φ(y)| <= ||ψ_j^∂|| <= μ_m^2 by (5.4), because M' has no entries between j and 𝒟_m\{j}. Since φ = 0 on 𝐣 and Σ_i is real antisymmetric, Re<Σ_iφ,Eφ> = 0. W^{(m')} vanishes on 𝒟_m for m' < m. So the second term is <= 2||Σ_i||(Σ_{m'>=m}μ_{m'}+|𝐣^{(m)}|^{1/2}μ_m^2) <= (8/b_m°)·3μ_m <= 1/1000. This proves (7.2).
(3) H_A does not depend on t. So for every k with |k_i| = max_l|k_l| >= 1 each of the functions in (SD_n) has on T a derivative of modulus >= 0.98-0.02 >= 0.9 and of constant sign; it is < γ_n in modulus on a set of length <= 3γ_n. There are at most #{k : |k|_w <= K_n}·7|Λ_n^+|^2 <= Z_n^2 functions. Altogether |Y| <= Z_n·(1+4V_*/ϰ_n)·Z_n^2·3γ_n <= Z_n^6γ_n/ϰ_n. ∎

## 8. Probability

Fix τ ∈ [1,2]^{Z^d} and L >= L_*. Events:
 𝒬_n: (L2) fails for 𝒟_n, g_n, or (L1) fails for 𝒟_n, s'_n, b_n and some s'_n-good j ∈ 𝒟_n°;
 ℱ_n: (FM_n) fails;
 ℬ_n: V|_𝐣 ∈ 𝒢_n(𝐣) for 𝐣 = S_n(V), (FM_n) holds, but (SD_n) fails at V|_𝐣.
P(𝒬_n) <= 16D_0b_n|𝒟_n|^2+C_2|𝒟_n|^2/g_n <= CL_n^{-20} by Lemma D3; P(ℱ_n) <= C_2|A_n|^2/g_n <= CL_n^{-20} by Lemma 2.
P(ℬ_n): if (SD_n) fails for k ≠ 0, choose i with |k_i| = max_l|k_l|. So ℬ_n ⊂ ∪_iℬ_{n,i}, i ∈ 𝒟_1°∪...∪𝒟_n°, where V ∈ ℬ_{n,i} means V_i ∈ Y of Lemma D4. V_i has density <= D_0 and is independent of V''; by Fubini P(ℬ_{n,i}) <= D_0Z_n^6γ_n/ϰ_n, and P(ℬ_n) <= (3L_n)^dD_0Z_n^6γ_n/ϰ_n <= Z_n^8μ_n^{1/600} <= μ_n^{1/1000}.
The sum over n >= 1 of all these probabilities is <= L^{-10} for L >= L_*.
If V lies in none of these events, then by induction V|_{S_n(V)} ∈ 𝒢_n(S_n(V)) for all n: for n = 1 by (5.2); if it holds for n, then V ∉ ℱ_n∪ℬ_n gives V|_{S_n(V)} ∈ 𝒢_n^+, and V ∉ 𝒬_{n+1} and (5.2) with G = S^{(n+1)}(V) give the statement for n+1. We call such (τ,V) GOOD (for L). So
 (8.1) for every fixed τ ∈ [1,2]^{Z^d} and L >= L_*: P{V : (τ,V) not good for L} <= L^{-10}.
For good (τ,V) 𝒮(n) holds for all n with 𝐣 = S_n(V), t = V|_𝐣 ∈ 𝒢_n^+. Whether (τ,V) is good depends on τ only through (τ_j)_{j∈S(V)}. The set of good (τ,V) is Borel: S_n(V) takes finitely many values, and for each value the objects of the construction are obtained by successive Borel operations (spectra, resolvents and contour integrals of finite matrices, integrals over angles, solutions of ODEs in finitely many variables, inequalities; P_n^{in} is an analytic function of finitely many variables, given by countably many coefficients).

===== END OF PART 5/7 =====

===== BLIND-D.md, PART 6/7 (sections 9, 10) =====

## 9. The limit for a good (τ,V)

Write S = S(V), S_n = S_n(V) = S∩Λ_n; everything is evaluated at t = V|_{S_n}. Let ω_j := lim_nω_j^{(n)} = 𝔢_j+Σ_{m>=m(j)}ν_j^{(m)}, j ∈ S. For θ ∈ T^S let 0_n(θ) := ((θ_j)_{j∈S_n},0,0,0) ∈ D_n := D(σ_n,r_n), U_n(θ) := Ψ_n(0_n(θ)) (u-component).

**9.1 Convergence.** Ψ_{m+1} = Ψ_m∘Φ_m∘T_{m+1}. The point T_{m+1}(0_{m+1}(θ)) is in D(σ_{m+1},r_m^+), it has the angles θ_j, j ∈ S_m, and I = 0. So by 6.6, y' = (θ',I',z',z̄') := Φ_m(T_{m+1}(0_{m+1}(θ))) satisfies |θ'_j-θ_j| <= η_m^2, |I'_j| <= 4η_m^2r_m^2 (all j ∈ S_m), ||z'|| <= 2η_mr_m. The curve ζ -> 0_m(θ)+ζ(y'-0_m(θ)) stays in D_m for |ζ| < 1/(4η_m) (in θ_j: η_m^2/(4η_m) < σ_m|j|^β). So for analytic G on D_m with values in a Banach space, |G| <= M, Cauchy's estimate gives
 (9.1) |G(y')-G(0_m(θ))| <= M/(1/(4η_m)-1) <= 8η_mM.
With G = Ψ_m, M = r_0: ||U_{m+1}(θ)-U_m(θ)|| <= 8r_0η_m. So U_n -> U uniformly on T^S; each U_n is a continuous function of finitely many θ_j, so U: T^S -> l^2(Z^d) is continuous for the product topology, sup||U|| <= r_0 = exp(-100L^β).
For fixed n and m > n let Ξ_{n,m} = Φ_n∘T_{n+1}∘Φ_{n+1}∘...∘Φ_{m-1}∘T_m: D_m -> D_n and y_{n,m}(θ) = Ξ_{n,m}(0_m(θ)). (9.1), applied to the components I, z, z̄ of Ξ_{n,m} and to (θ_j-component)-θ_j (each bounded by Σ_{l>=n}η_l^2 <= 1), shows that y_{n,m}(θ) converges for m -> ∞ to some y_n(θ) = (θ^{[n]},I^{[n]},z^{[n]},conj z^{[n]}), and
 (9.2) |θ_j^{[n]}-θ_j| <= Σ_{l>=n}η_l^2 <= 2η_n^2, |I_j^{[n]}| <= 4η_n^2r_n^2 (j ∈ S_n), ||z^{[n]}|| <= 2η_nr_n;  U(θ) = Ψ_n(y_n(θ)) for all n.

**9.2 Injectivity.** On real points T_{n+1} is injective ((q,z') = Ω_{n+1}^Tz, and |q_j|^2 = ρ_j+I_j > 0 determines I_j and θ_j mod 2π) and Φ_n is the time-one map of a flow. So Ψ_n is injective on real points of D_n. If U(θ) = U(θ'), then y_n(θ) = y_n(θ') for all n, and by (9.2) dist(θ_j-θ'_j,2πZ) <= 4η_n^2 for all n >= m(j); so θ = θ'. A continuous injective map of the compact space T^S is a homeomorphism onto its image.

**9.3 Frequencies: (iii).** Let 0 ≠ k ∈ Z^S be finitely supported. Take n so large that supp k ⊂ S_n, |k|_w <= K_n. (SD_n) gives |k·ω^{(n)}| >= γ_n, and |k·(ω-ω^{(n)})| <= K_nΣ_{m>=n}μ_m <= 2K_nμ_n < γ_n/2. So k·ω ≠ 0. And |ω_j-V_j| <= |𝔢_j-V_j|+Σ_mμ_m <= |ε|/100+|ε|/2 <= |ε| by Lemma D2(iv).

**9.4 The equation.** Let ξ be the vector field of P_n at 0_n(θ). Cauchy: Σ_j|∂_{I_j}P_n| <= μ_n (all I_j together), |∂_{θ_j}P_n| <= μ_nr_n^2 (strip of width σ_n|j|^β >= 1), ||∂_zP_n||,||∂_{z̄}P_n|| <= μ_nr_n at 0_n(θ). So 0_n(θ)+ζξ ∈ D_n for |ζ| < 1/μ_n, and ||DΨ_n(0_n(θ))ξ|| <= μ_nr_0. The vector field of 𝓗∘Ψ_n at 0_n(θ) is (ω^{(n)},0,0,0)+ξ (N contributes only ω^{(n)}, because z = 0). As Ψ_n is canonical,
 ω^{(n)}·∂_θU_n(θ) = -i(HU_n+λ|U_n|^{2p}U_n)(θ)+O(μ_nr_0) in l^2, uniformly in θ.
Put u_n(t) := U_n(θ+tω^{(n)}) (with ω_j^{(n)} := ω_j for j ∈ S\S_n). Then u_n(t) = u_n(0)-i∫_0^t(Hu_n+λ|u_n|^{2p}u_n)ds+O(μ_nr_0|t|). For n -> ∞: ω_j^{(n)} -> ω_j for each j, so θ+tω^{(n)} -> θ+tω in T^S uniformly for |t| <= T_0; U is uniformly continuous on T^S and ||U_n-U||_∞ -> 0; so u_n(t) -> u(t) := U(θ+tω) in l^2 uniformly for |t| <= T_0. u -> Hu+λ|u|^{2p}u is Lipschitz on bounded sets of l^2. So u(t) = u(0)-i∫_0^t(Hu+λ|u|^{2p}u)ds, the integrand is continuous, u ∈ C^1(R;l^2), and u solves (1).

**9.5 (iv).** t -> θ+tω is a translated continuous homomorphism R -> T^S and U is continuous on the compact group T^S: u is Bohr almost periodic. By 9.3 and Weyl's criterion (the characters of T^S are e^{ik·θ}, k finitely supported; Stone-Weierstrass) {θ+tω : t ∈ R} is dense in T^S. So the closure of the orbit is U(T^S), homeomorphic to T^S by 9.2.

**9.6 (v).** Lower bound. Let j ∈ S^{(n)}. The maps T_m, Φ_m with m < n do not change the coordinate at j (they act on Λ_{n-1}^+). As U(θ) = Ψ_n(y_n(θ)), Ψ_n = T_1∘Φ_1∘...∘Φ_{n-1}∘T_n, U(θ)_j is the coordinate at j of Ω_n(Σ_{l∈S^{(n)}}q_lδ_l+z^{[n]}), q_l = (ρ_l+I_l^{[n]})^{1/2}exp(-iθ_l^{[n]}); i.e.
 U(θ)_j = ψ_j(j)q_j+Σ_{l∈S^{(n)}\{j}}ψ_l(j)q_l+(Ω_nz^{[n]})_j.
All ρ_l, l ∈ S^{(n)}, are in [ρ_{(n)},2ρ_{(n)}], ρ_{(n)} = 25r_n^2 <= ρ_j. By (9.2) |q_j| >= 0.99ρ_j^{1/2}, |q_l| <= 1.5ρ_j^{1/2}, |(Ω_nz^{[n]})_j| <= 1.001·2η_nr_n <= 0.001ρ_j^{1/2}. By Lemma D2(iv): |U(θ)_j| >= ρ_j^{1/2}(0.999·0.99-1.5/1000-0.001) >= 0.9ρ_j^{1/2} for all θ. Hence |u_j(t)| >= 0.9ρ_j^{1/2} for all t.
Decay. The maps T_m, Φ_m, m <= n, do not change coordinates at x with |x| > l_n^+. So for |x| > l_n^+ (n >= 0) U(θ)_x is the x-coordinate of T_{n+1}(y_{n+1}(θ)) ∈ D(σ_{n+1},r_n^+), and |U(θ)_x| <= r_n^+. For n >= 1 and l_n^+ < |x| <= l_{n+1}^+: |x|^β <= (2L_{n+1})^β <= 2.4L_n^β and r_n^+ <= η_n = exp(-(100/3)L_n^β), so |U(θ)_x| <= e^{-|x|^β}. For |x| <= l_1^+: |x|^β <= 2.4L^β and |U(θ)_x| <= r_0 = exp(-100L^β) <= e^{-|x|^β}. So C'' = 1. Finally sup||U|| <= exp(-100L^β) -> 0 for L -> ∞.

## 10. End of the proof of Theorem D

**10.1 Almost every V.** Let L = 2^n >= L_*. By (8.1) and Fubini, (Leb⊗P){(τ,V) not good for L} <= L^{-10}, so the probability that Leb{τ ∈ [1,2]^{Z^d} : (τ,V) not good for L} > 1/L is <= L^{-9}. Σ_{L=2^n}L^{-9} < ∞; by Borel-Cantelli, for a.e. V there is L(V) such that for all L = 2^n >= L(V) this measure is <= 1/L. For such V and L let S = S(V) (it depends on L), ρ_j^0 as in section 3 and T_V := {(τ_j)_{j∈S} : (τ,V) good for L} ⊂ [1,2]^S. Since goodness depends on τ|_S only, T_V has product measure >= 1-1/L. For τ ∈ T_V section 9 gives ω and U with (iii), (iv), (v), and (3.4) is (ii).

**10.2 The density of S: (i).** Fix L >= L_*. Let X_x := 1 if x ∈ 𝒟_m° for some m and x is not s'_m-good, X_x := 0 otherwise. Let L_{n-1} <= R < L_n, n >= 2. The sites of B(0,R)\S are: sites in B(0,L+2); sites in corridors, i.e. with |x| ∈ [l_{m-1},l_{m-1}^+ +2+h_m] or |x| ∈ [l_m-1-h_m,l_m] for some m <= n; and sites with X_x = 1. The corridors for m have at most C_β'L_m^β radii, each sphere {|x| = r} has <= C(r+1)^{d-1} points; so all corridors together have <= Σ_{m<=n}C'L_m^{β+d-1} <= C''L_n^{β+d-1} = O(R^{d-1+β}) = o(|B(0,R)|) sites (β < 1; the constants may depend on β, ε, L).
By Lemma D1 𝔼X_x <= C_3|ε|^{1/2}. X_x and X_y are independent if |x-y| > 2max(s'), because the V_x are independent; so for R = 2^k: Var(Σ_{|x|<=R}X_x) <= |B(0,R)|(4s'+1)^d <= C(k+1)^{2d}|B(0,R)| with s' the largest radius that occurs. Chebyshev: P(Σ_{|x|<=2^k}(X_x-𝔼X_x) > |B(0,2^k)|/k) <= Ck^2(k+1)^{2d}/|B(0,2^k)|, which is summable. So a.s. limsup_kΣ_{|x|<=2^k}X_x/|B(0,2^k)| <= C_3|ε|^{1/2}. For 2^{k-1} <= R <= 2^k we use Σ_{|x|<=R}X_x <= Σ_{|x|<=2^k}X_x and |B(0,2^k)| <= C(d)|B(0,R)|. Altogether, for a.e. V and all L = 2^n >= L_*:
 liminf_{R->∞}|S∩B(0,R)|/|B(0,R)| >= 1-C|ε|^{1/2}, C = C(d)C_3 depends on d,D_0,V_* only.
This is (i) with the exponent 1/2 instead of 1/8. By the choice of ε_0 the right side is >= 1/2, so S is infinite. ∎

===== END OF PART 6/7 =====

===== BLIND-D.md, PART 7/7 (section 11), then the verdicts =====

## 11. Rereading as a hostile referee

**11.1 Which quantity depends on which part of V (and of τ).**
 - L_n, μ_n, r_n, ρ_{(n)}, γ_n, ϰ_n, b_n, g_n, K_n, all regions: deterministic. ρ_j^0 depends on V only because it is needed for j ∈ S only.
 - "j ∈ 𝒟_n° is s'_n-good", so S^{(n)}: V on the box Λ(j,s'_n) ⊂ 𝒟_n. S does not depend on τ, λ, p, nor on the small divisors; the same S serves all τ ∈ T_V.
 - (L1), (L2) for 𝒟_n and 𝔢_j, ψ_j, Ω_n (joint rotation): V on 𝒟_n. (FM_n): V on A_n. The regions 𝒟_n and A_n are pairwise disjoint.
 - P_n^{in}, ν^{(n)}, W^{(n)}: V on Λ_n, τ_j for j ∈ 𝐣. F_n, Φ_n: V on Λ_n^+. 𝒢_n(𝐣): V on Λ_n off 𝐣; 𝒢_n^+(𝐣): V on Λ_n^+ off 𝐣. So (5.2) is not circular: 𝒢_n^+(𝐣) is fixed before V on 𝒟_{n+1} is looked at.
 - The dependence of S on V. In 𝒮(n) 𝐣 is a deterministic set, and 𝒢_n(𝐣) contains the requirement S_n(V) = 𝐣. Everything in 𝒮(n) is analytic on full (complex) polydiscs around points of 𝒢_n(𝐣), also at points where S_n(V) ≠ 𝐣; at such points it has no meaning for the theorem, but it is what Cauchy's estimate and Lemma D4 need. No sum over all sets 𝐣 is taken in section 8: ℬ_{n,i} is estimated for fixed V'' by moving V_i alone, and then S_n(V) has only 2^{O((log L_n)^{2d})} values. This is the reason for the local definition of "good" with the radius s'_n = ⌈(log L_n)^2⌉; the non-local gap condition (L1) is a condition for the event, not a part of the definition of S. With s'_n of order L_n^β the factor could be as large as exp(cL_n^{dβ}), and γ_n/ϰ_n = exp(-L_n^β/6) does not beat this in general; with s'_n = C log L_n, C large, the proof would also work; (log L_n)^2 is convenient.
 - Two polydiscs of 𝒪_n may overlap. All objects at t are uniquely determined by t: 𝔢_j, ψ_j, Ω_m by Lemma D2(i), F by the invertibility of the linear operators in 6.4; so P_n, ν^{(n)}, W^{(n)} are single-valued on 𝒪_n.

**11.2 Small divisors with about L_n^d frequencies in the box of radius L_n.**
 - Number of conditions: #{k ∈ Z^𝐣 : |k|_w <= K_n} <= exp(CK_n^{(d+1)/(d+1+β)}), K_n = 600n(n+1)L_n^β, although |𝐣| is of order L_n^d. The reason is the weight: a k with |k|_w <= K_n has at most K_n/L^β non-zero entries, but the essential point is that Σ_j(u|j|^β)^{-q} converges. With the unweighted |k| the number of k would be >= exp(cL_n^βlog L_n), more than 1/γ_n = exp(2L_n^β).
 - Where the wide strips are paid for: q_j is as large as (2ρ_j)^{1/2}e^{2|j|^β}, so ρ_{(n+1)} contains e^{-4L_{n+1}^β} = μ_{n+1}^{1/25}; this makes the target μ_{n+1}r_{n+1}^2 smaller, 156/125 instead of 6/5 in the exponent, and the KAM step gives 77/60 > 156/125.
 - Measure for one k: only one V_i moves, with |k_i| = max|k_l|. The other frequencies of the same annulus react to V_i as well (∂𝔢_l/∂V_i = ψ_l(i)^2 ≠ 0): here Bessel's inequality Σ_lψ_l(i)^2 <= 1 and ψ_i(i)^2 >= 0.999 give (7.1) without any factor "number of modes". The eigenvalues E, E' of H^+ have derivative <= 1/100 in V_i, although the matrix H^+ has a derivative of size L_n^{C}: (7.2).
 - Loss by covering: 1/ϰ_n, with γ_n/ϰ_n = μ_n^{1/600}. Sum over i: (3L_n)^d. Sum over n: finite, <= L^{-10}, because P(𝒬_n), P(ℱ_n) <= CL_n^{-20} and L_n grows geometrically.
 - k = 0: no condition is needed, [R] = a_0+α_0·I+(X_0z)·z̄ is put into the normal form (gauge invariance kills f_0, Y_0). So near-degeneracies between unexcited modes do not matter. Near-degeneracies between two excited modes, or between an excited and an unexcited mode, are in (SD_n) (k = ±e_j, ±(e_j-e_l)).

**11.3 Boundary terms.** (i) E^∂ in (6.4): cut of F at |x| = l_n^+; small by (FM_n) and s_n >= 2log(1/μ_n). (ii) ψ_j^∂ in (5.4): the excited vectors are eigenvectors of H_{𝒟_{n+1}} only; small by Lemma D2(iii) and h_{n+1} >= 5log(1/μ_{n+1}). This is why sites closer than h_{n+1} to the boundary of 𝒟_{n+1} are not excited. (iii) ζ in Lemma D2, step 1: difference between the small box and 𝒟; small by (L3). (iv) Fourier modes |k|_w > K_n and degree >= 3: 6.7. The corridors {l_n-1-h_n < |x| < l_n^+ +2+h_{n+1}} have width O(L_n^β), so density 0 for β < 1. For β = 1 this proof would lose a fixed fraction of all sites; β = 1 is not claimed. The operator H_n is never truncated and the nonlinearity outside Λ_n is kept exactly, so the limit solves the full equation (1).

**11.4 Constants which must not depend on the step or on the number of modes.**
 - ||Ŝ_n-1|| = max_m||Ω_m-1|| <= 1/1000: disjoint supports; inside one annulus all modes are rotated by ONE matrix, with Schur's test and Σ_l|w_l(x)| <= a_1; the number of modes does not appear.
 - (1.1) instead of Σ_i|∂_{t_i}|: no factor |𝐣| in 6.2. For the eigenvalues: Σ_i|∂_{t_i}𝔢_j| = ||ψ_j||^2.
 - The sums over the modes in {R,F} and in the flow are of the type (sup_j|G_{θ_j}|)·(Σ_j|F_{I_j}|), and Σ_j|α_j| <= μ from Cauchy's estimate in all I_j together.
 - (Σ_{j∈G}|q_j|^2)^{1/2} <= 0.15r_n^+: here the number of modes appears; it is compensated by the factor (3L_{n+1})^{-d} in ρ_{(n+1)}, which is harmless for (ii).
 - No product of norms of the maps T_m, Φ_m occurs: each one maps its domain into the domain of the previous one, and Ψ_n is always bounded by r_0.
 - In each use of (3.3) at most 8 factors Z_n occur (maximum in section 8). Exponents that must be positive: ψ^∂ 1/2; (6.1) 1/500; (6.5) 1/450; (6.6) 7/900; 6.6 14/45; 6.7 1/360 and 53/1500; section 8 1/1500; n = 0: 2-156/125. All are > 1/10000.
 - ε_0 depends on d,D_0,V_* only: Lemmas 1, 2, D1 and (i) are the only places where ε is required to be small. The smallness of μ_n, etc., comes from L.

**11.5 The limit.** (9.1): U_{n+1}-U_n is small because the argument of Ψ_n moves by the fraction 2η_n of the size of its domain and Ψ_n is bounded by r_0; no derivative bounds for Ψ_n are used. Continuity in the product topology: U_n depends on θ_j, j ∈ S_n, only, and the convergence is uniform. Injectivity comes from (9.2), i.e. from the inner coordinates y_n(θ), and holds although the amplitudes ρ_j^{1/2} tend to 0. In (v) the lower bound is relative to ρ_j^{1/2} for every j, uniformly: the correction from the unexcited part is <= 2.1η_nr_n, r_n = ρ_{(n)}^{1/2}/5, and all modes of one annulus have the same ρ^0, so a big neighbour cannot hide a small one.

**11.6 The limit equation.** At (θ,0,0,0) the transformed vector field is (ω^{(n)},0,0,0)+ξ, ||DΨ_nξ|| <= μ_nr_0. The integrated equation passes to the limit; derivatives of U in θ are not needed. C^1(R;l^2) follows since the right side is a continuous l^2-valued function of t.

**11.7 Quantifiers.** (8.1) is for fixed τ; a.e. V with most τ by Fubini and Borel-Cantelli over L = 2^n. L_* is deterministic, L(V) is random. The null set depends on (ε,β,λ,p), which the statement allows. (i) holds for every L = 2^n >= L_*, for a.e. V.

**11.8 What is weaker or stronger than the statement.** Stronger: 1-C|ε|^{1/2}, the constant 0.9 in (v), C'' = 1, C' = 700 (absolute), S independent of λ, p, τ. The exponent 1/2 comes from the 1/2-moment in Lemma 1. Not claimed: sites with |j| <= L in S; β = 1; a rate for the liminf.

**11.9 Numerical checks (python, double precision, d = 1, V uniform on [-1,1]).** They test the algebra only, not the theorem. They were done with a = 0.05, much larger than the a of section 1; so ||Ω-1|| is about 0.02 there and not <= 1/1000.
 (i) Lemma D2, 20 samples without selection, 70 sites, ε = 0.004, all good sites among the middle 30 excited (15 to 26 modes), complex t at distance gap/30: the errors in Ω^TΩ = 1 and in the block form of Ω^TH_𝒟Ω are <= 2.3e-16/gap (worst case 1.1e-10 at a gap of 1.4e-6), ||Ω-1|| is between 0.017 and 0.027, ψ_j(j)^2 >= 0.9994.
 (ii) The derivative formulas, by finite differences, on one sample only, chosen as the one with the largest gap among 100 (small gaps spoil finite differences by rounding), for every sixth mode i: |∂𝔢_l/∂t_i-ψ_l(i)^2| <= 3e-12, and |E'| <= 0.95(1-ψ_i(i)^2) for the eigenvalues of H''.
 (iii) Fraction of non-good sites divided by |ε|^{1/2} (s = 5, 6000 sites): 6.7, 6.3, 3.6, 1.8 for ε = 0.02, 0.005, 0.00125, 0.0003125.
 (iv) All exponents of 11.4 with exact fractions. The signs in 6.4 were checked for BLIND.md.

===== END OF BLIND-D.md =====

FINAL VERDICTS FOR THEOREM D
 (i): RECONSTRUCTED, with another power, better than asked: liminf |S∩B(0,R)|/|B(0,R)| >= 1-C|ε|^{1/2}, C = C(d,D_0,V_*).
 (ii): RECONSTRUCTED: exp(-700(L+|j|)^β) <= ρ_j^0 <= exp(-4|j|^β).
 (iii)-(v): RECONSTRUCTED for all β in (0,1), p >= 1, λ in R; with |u_j(t)| >= 0.9ρ_j^{1/2}, C'' = 1, sup||U|| <= exp(-100L^β).
Nothing is missing that I know of. The places where a second reader should look first, because they are new compared to BLIND.md: Lemma D2 (joint rotation of all good modes of an annulus), Lemma D4 part (1)-(2) (S depends on V, but only 2^{O((log L_n)^{2d})} sets occur when one V_i moves), (3.1) (weighted count of k), and the balance 77/60 > 156/125 at the end of 6.7. The proof depends on Lemmas 1 and 2 of BLIND.md. No hint was needed. Rules kept: no repository, no web search, no git.
