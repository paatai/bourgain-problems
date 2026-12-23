<!-- Blind reconstruction: P218, Theorem D (tori with a positive density of excited modes), second reconstruction.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-a3679af5-d8b3-57ce-9246-a4f911ad6895) that saw only the statement and one line of hint, not our proof; last part sent 18:06 UTC, 22 December 2026;
8 part(s), joined here without changes by the coordinator. No human has checked this text. -->

FINAL REPORT, blind proof of Theorem D, PART 1 of 8 (verdicts, statement, check for falsity). Parts 2-8 follow and contain the rest of BLIND.md in full.

VERDICTS
(i) RECONSTRUCTED, with |ε|^{1/4} in place of |ε|^{1/8} (so the stated form follows); C = 16d²(1+4D_0)D_0(V_*+1).
(ii) RECONSTRUCTED; ρ_j^0 = exp(-2(L+|j|)^β), C' = 2.
(iii)-(v) RECONSTRUCTED for every τ in T_V; C'' = 10.
The statement is TRUE as far as I can see. "Almost every V" is read as: for fixed (ε,β,p,λ).
What this rests on: a complete written proof, two hostile rereadings by me, and small numpy checks of signs and of formula (2.1). No second person has read it. No KAM theorem is quoted. Standard facts used without proof: Schur complement, Cauchy interlacing, Rellich (analytic eigenvalue branches), Schwarz lemma/Cauchy estimates, Kronecker's theorem. I did not open the repository, search the web or use git.
Deviation from the hint: ring ratio (1.01)^{1/β} instead of 2, thin empty gaps between rings, strips 0.02(L+|j|)^β.

==================== BLIND.md ====================
# BLIND.md — independent proof attempt of Theorem D
Started: Tue Dec 22 2026, 15:06 UTC.

## 0. The statement (word for word, as received)

SETTING. |x| = |x_1|+...+|x_d| on Z^d, d >= 1, B(0,R) = {x : |x| <= R}, (Δu)_x = Σ_{|y-x|=1} u_y. The potential V = (V_x), x in Z^d, is a family of independent real random variables; V_x has a density bounded by D_0, and |V_x| <= V_*. Let p in {1,2,...}, λ in R, and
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

HINT (one line): use the potentials V_i at the excited sites as parameters, one V_i at a time; open at stage m all good sites of the ring 2^{m-1}L < |x| < 2^m L at once; take analyticity strips of width about log(1/ρ_j) in the angle θ_j.

[Then the TASK and the time limits, as in your message.]

## 1. Could the statement be false? Result of the check, and the shape of the proof

I looked for the usual obstructions and found none that survives.
* Number of small divisor conditions in a box of radius R: with weights s_j ~ (L+|j|)^β the number of k with Σ s_j|k_j| <= M is at most e^{tM} for every fixed t>0 once L is large (Lemma 3.1), so thresholds e^{-ϑR^β} with ANY small ϑ are affordable, while the nonlinear terms are smaller than e^{-(3/2-)·2R^β}. There is a lot of room.
* The V_i-derivative of k·ω does not degenerate when k has large support, because Σ_j |χ_j(i)|² <= 1 (Bessel) for the linear eigenvectors χ_j.
* Bad sites / double resonances of H = εΔ+V stay "normal" directions; only the eigenvector of an excited site must be isolated.
* V_x is NOT assumed identically distributed, so no ergodic theorem is available for (i); a variance estimate replaces it.
* (v) needs true exponential decay with prefactor O(1) of the eigenvectors of excited sites; this is what "good site" means below.
Hence I prove the statement. The exponent I get in (i) is |ε|^{1/4} (better than 1/8).
"Almost every V" is understood for fixed (ε,β,p,λ), as the order of the quantifiers says.

Conventions. ε_0 always depends on d, D_0, V_* only. "L large" means L >= L_0 with L_0 depending on d, D_0, V_*, ε, β, p, λ, but never on V, m, τ. C is a constant with the same dependence as L_0 (never on m, V, τ, L), unless said otherwise. ⟨a,b⟩ = Σ a_x b_x is BILINEAR; a^T is the transpose; ||·|| is the l^2 norm or the operator norm. The number of x in Z^d with |x-j| = n is <= (2d)^n for n>=1.

[END OF PART 1; Section 2 is in part 2]

FINAL REPORT, PART 2 of 8 (BLIND.md, Section 2)

## 2. Linear theory (complete proofs)

Ω ⊂ Z^d is an arbitrary finite set (ball, annulus, ...), |x-y| is always the l^1 distance of Z^d, H_Ω = 1_Ω(εΔ+V)1_Ω, G_Ω(E) = (H_Ω-E)^{-1}. Put
 C_1 := 1+4D_0, b := 2d C_1 |ε|^{1/2}, C_2 := 2D_0(V_*+1), C_3 := 8d²C_1C_2.
C_2 >= 1 because a density bounded by D_0 on [-V_*,V_*] has 2D_0V_* >= 1. ε_0 is so small that for |ε|<=ε_0: 4d²C_1|ε|^{1/4} <= 1/2, C_3|ε|^{1/4} <= 1/2 and b <= (1000 d)^{-1} e^{-2}. Note |ε|^{1/2} <= b, so 2d|ε| <= 1/1000.

**Lemma 2.1 (fractional moments).** For all finite Ω, x,y in Ω, E in R: 𝔼|G_Ω(x,y;E)|^{1/2} <= C_1 b^{|x-y|}.
Proof. det(H_Ω-E) is a non-zero polynomial in V, so E is a.s. not an eigenvalue. By the Schur complement G_Ω(x,x) = (V_x - a)^{-1} with a independent of V_x, and ∫|v-a|^{-1/2} (density)(v)dv <= 1 + D_0∫_{|v-a|<1}|v-a|^{-1/2}dv = 1+4D_0 = C_1. For x≠y, G_Ω(x,y) = -ε G_Ω(x,x) Σ_{x'~x, x'∈Ω} G_{Ω\x}(x',y), and G_{Ω\x} is independent of V_x, hence 𝔼|G_Ω(x,y)|^{1/2} <= C_1|ε|^{1/2} Σ_{x'~x} 𝔼|G_{Ω\x}(x',y)|^{1/2}. Induction on |Ω|: if the bound holds for smaller sets, the right side is <= C_1|ε|^{1/2}·2d·C_1 b^{|x-y|-1} = C_1 b^{|x-y|} (b<=1). ∎

**Lemma 2.2 (averaging over one V_j).** Let j∈Ω, Ω_j = Ω\{j}, V fixed on Ω_j, u = indicator of the neighbours of j in Ω_j. For E∉σ(H_{Ω_j}) let ψ_E(j)=1, ψ_E|_{Ω_j} = -ε(H_{Ω_j}-E)^{-1}u and v(E) = E - ε⟨u,ψ_E⟩ = E+ε²⟨u,(H_{Ω_j}-E)^{-1}u⟩.
(a) If V_j = v(E) then H_Ωψ_E = Eψ_E. (b) v'(E) = ||ψ_E||² >= 1. (c) For all V_j outside a finite set, every orthonormal eigenbasis (φ_a,E_a) of H_Ω and every f>=0: Σ_a |φ_a(j)|² f(E_a) = Σ_{E: v(E)=V_j} f(E)/v'(E). Consequently
 (2.1) 𝔼_{V_j} Σ_a |φ_a(j)|² f(E_a) <= D_0 ∫_{|E|<=V_*+1} f(E)dE .
Proof. (a) is the eigenvalue equation on Ω_j and at j. (b) v' = 1+ε²||(H_{Ω_j}-E)^{-1}u||². (c) If E_a∉σ(H_{Ω_j}), an eigenvector φ has φ(j)≠0 (else φ|_{Ω_j} would be an eigenvector of H_{Ω_j}), so φ is a multiple of ψ_{E_a}, E_a is simple, v(E_a)=V_j and the normalized vector has |φ(j)|² = 1/||ψ||² = 1/v'. Conversely every solution of v(E)=V_j is an eigenvalue. If e∈σ(H_{Ω_j}) is an eigenvalue of H_Ω with an eigenvector with φ(j)=1, then (H_{Ω_j}-e)φ|_{Ω_j} = -εu, so u ⟂ ker(H_{Ω_j}-e) and V_j = e-ε⟨u,φ⟩ = e+ε²⟨u,(H_{Ω_j}-e)^{-1}_⟂u⟩ takes one value; there are finitely many e. For the integral use the change of variables V_j=v(E) on the finitely many intervals of R\σ(H_{Ω_j}): it gives ∫𝔭_j(v(E))f(E)dE, 𝔭_j the density of V_j, where 𝔭_j(v(E))≠0 only if |v(E)|<=V_*, and then E is an eigenvalue of an H_Ω with |V|<=V_*, so |E| <= V_*+2d|ε| <= V_*+1. ∎

**Lemma 2.3 (good sites).** Let 𝒜_n(j) be the event (it depends on V in B(j,n) only): there are E∈R, ψ on B=B(j,n) with H_Bψ=Eψ, ψ(j)=1, |ψ(x)| <= |ε|^{|x-j|/2} for x∈B. Then P(𝒜_n(j)) >= 1-C_3|ε|^{1/4} for all j,n.
Proof. In Lemma 2.2 with Ω=B let 𝔅 be the set of E∉σ(H_{Ω_j}) with |ψ_E(x)|>|ε|^{|x-j|/2} for some x≠j. For a.e. V_j the numbers 1/v'(E), v(E)=V_j, add up to Σ_a|φ_a(j)|²=1; if 𝒜_n(j) fails all of them have E∈𝔅. So 1(𝒜_n(j)^c) <= Σ_a|φ_a(j)|²1_𝔅(E_a), and by (2.1) and Fubini P(𝒜_n(j)^c) <= C_2 sup_E P(E∈𝔅). By Chebyshev and Lemma 2.1, for fixed E, P(E∈𝔅) <= Σ_{x≠j}|ε|^{-|x-j|/4}𝔼|ψ_E(x)|^{1/2} <= Σ_{x≠j}|ε|^{-|x-j|/4}|ε|^{1/2}·2d·C_1b^{|x-j|-1} = Σ_{x≠j}(2dC_1|ε|^{1/4})^{|x-j|} <= Σ_{n>=1}(4d²C_1|ε|^{1/4})^n <= 8d²C_1|ε|^{1/4}. ∎

**Lemma 2.4 (eigenfunction correlator).** H_Ω has a.s. simple spectrum; with normalized real eigenvectors φ_a let Q_Ω(x,y)=Σ_a|φ_a(x)||φ_a(y)|. Then 𝔼Q_Ω(x,y) <= C_2b^{|x-y|}.
Proof. The discriminant of the characteristic polynomial is a non-zero polynomial in V: simplicity. x=y is trivial (Q=1<=C_2). Let x≠y and Q'(x,y)=Σ_a|φ_a(x)|^{3/2}|φ_a(y)|^{1/2} = Σ_a|φ_a(x)|²|ψ_{E_a}(y)|^{1/2} with ψ_E built from the site x. By (2.1) and Lemma 2.1, 𝔼Q'(x,y) <= C_2 sup_E 𝔼|ψ_E(y)|^{1/2} <= C_2|ε|^{1/2}2dC_1b^{|x-y|-1} = C_2b^{|x-y|}. Since |φ_a(x)||φ_a(y)| = (|φ_a(x)|^{3/2}|φ_a(y)|^{1/2})^{1/2}(|φ_a(y)|^{3/2}|φ_a(x)|^{1/2})^{1/2}, Cauchy-Schwarz gives Q <= (Q'(x,y)Q'(y,x))^{1/2}, and once more for 𝔼. ∎

**Lemma 2.5 (isolation).** For s>0 the probability that for some j∈Ω Σ_{a: dist(E_a,σ(H_{Ω_j}))<s}|φ_a(j)|² >= 1/2 is <= 4D_0 s|Ω|².
Proof. By (2.1) and Chebyshev for one j: <= 2D_0·|{E: dist(E,σ(H_{Ω_j}))<s}| <= 4D_0s|Ω|. ∎

**Lemma 2.6 (eigenvectors of good sites; deterministic).** Let V^0∈[-V_*,V_*]^Ω, N=|Ω|, M>=1, 0<s,δ,h<1, 0<=η<1 with
 (a) H_Ω(V^0) has simple spectrum and Q_Ω(x,y) <= M b^{|x-y|} for V^0; (b) Σ_{a: dist(E_a,σ(H_{Ω_i}))<s}|φ_a(i)|² < 1/2 for V^0 and all i∈Ω; (c) 10^6N³M²s^{-1}(h+η+δ) <= 1.
Let 𝔖 ⊂ Ω be a set of sites j such that there are V'∈R^Ω with |V'-V^0|_∞<=h, E∈R, ψ∈R^Ω with ψ(j)=1, |ψ(x)|<=|ε|^{|x-j|/2}, ||(H_Ω(V')-E)ψ||<=η. Then for V∈C^Ω, |V-V^0|_∞<δ, there are E_j(V)∈C, χ_j(V)∈C^Ω, j∈𝔖, analytic in V, real for real V, with H_Ω(V)χ_j=E_jχ_j, ⟨χ_i,χ_j⟩=δ_{ij}, and
 (2.2) |χ_j(V)(x)| <= 2b^{|x-j|}+8MNη/s (x∈Ω), |χ_j(V)(j)-1| <= 1/200, |E_j(V)-V_j| <= |ε|/4 provided 8MNη/s<=1/(100d).
For real V: χ_j(V)(j)² >= 99/100.
Proof. Let K=H_Ω(V^0), g=(K-E)ψ=g_1+g_2, ||g_1||<=η, |g_2(x)|<=h|ψ(x)|<=hb^{|x-j|}. ||ψ||² <= 1+Σ_n(2d|ε|)^n <= 1.02, so ||g||<=η+2h=:η_0. The part of ψ in the spectral subspace |K-E|>=s/2 has norm <=2η_0/s. With P = spectral projection of K on I=(E-s/2,E+s/2): ||Pδ_j||² >= ⟨Pψ,δ_j⟩²/||Pψ||² >= (1-2η_0/s)²/1.02 > 1/2. If I contained two eigenvalues λ_a<=λ_{a+1} of K (counted with multiplicity), Cauchy interlacing would give e∈σ(H_{Ω_j})∩[λ_a,λ_{a+1}], every eigenvalue in I would have distance <s from e, contradicting (b). So I contains exactly one eigenvalue E_j^0, simple, with real unit eigenvector χ^0, χ^0(j)>0. ψ=αχ^0+ψ_⟂, ||ψ_⟂||<=2η_0/s; |E_j^0-E||α| = |⟨χ^0,g⟩| <= η_0, so |E_j^0-E|<=2η_0 and the other eigenvalues of K are at distance >= s/2-2η_0 >= s/3 from E_j^0. Pointwise
 |ψ_⟂(x)| = |Σ_{a≠j}φ_a(x)⟨φ_a,g⟩/(E_a-E)| <= (2/s)Σ_yQ(x,y)|g(y)| <= (2M/s)Σ_yb^{|x-y|}(hb^{|y-j|}+|g_1(y)|) <= (2MN/s)(hb^{|x-j|}+η).
So |χ^0(x)| <= |α|^{-1}(|ε|^{|x-j|/2}+(2MN/s)(hb^{|x-j|}+η)), where 1-10^{-9}<=α²=||ψ||²-||ψ_⟂||²<=1+4d|ε|; so 1-1/500<=χ^0(j)=(1-ψ_⟂(j))/α<=1 (4d|ε| is tiny because |ε|^{1/2}<=b).
Different j∈𝔖 give different E_j^0: χ^0_j(j)²>1/2 and χ_i^0(i)²>1/2, i≠j, exclude χ_i^0=±χ_j^0.
Complex V=V^0+W, |W|_∞<δ. On the circle |z-E_j^0|=s/8 the eigenvalues of K have distance >= s/8, so |(K-z)^{-1}(x,y)|<=(8M/s)b^{|x-y|}. Neumann series and Σ_yb^{|x-y|}b^{|y-y'|}<=Nb^{|x-y'|} give |((K+W-z)^{-1}-(K-z)^{-1})(x,y)| <= Σ_{n>=1}(8M/s)^{n+1}(Nδ)^nb^{|x-y|} <= 2(8M/s)²Nδb^{|x-y|}. Hence the Riesz projection 𝔓_j(V)=(2πi)^{-1}∮(z-H_Ω(V))^{-1}dz is analytic, has rank one, 𝔓_j(V)^T=𝔓_j(V), and |(𝔓_j(V)-χ^0χ^{0T})(x,y)| <= 16M²N(δ/s)b^{|x-y|}; the same computation with |W|_∞ in place of δ gives
 (2.3) ||𝔓_j(V)-𝔓_j(V^0)|| <= 16M²N²|V-V^0|_∞/s.
Put χ_j(V)=𝔓_j(V)χ^0/⟨χ^0,𝔓_j(V)χ^0⟩^{1/2}. A symmetric rank one idempotent is ww^T with ⟨w,w⟩=1, and 𝔓_jχ^0=w⟨w,χ^0⟩, ⟨χ^0,𝔓_jχ^0⟩=⟨w,χ^0⟩², so χ_j=±w, 𝔓_j=χ_jχ_j^T, ⟨χ_j,χ_j⟩=1. E_j(V)=tr(H_Ω(V)𝔓_j(V)). The circles of different j are disjoint, so 𝔓_i𝔓_j=0 and ⟨χ_i,χ_j⟩=0. Finally |(𝔓_j(V)-𝔓_j(V^0))χ^0(x)| <= 16M²N(δ/s)Σ_yb^{|x-y|}|χ^0(y)| <= 40M²N²(δ/s)(b^{|x-j|}+(2MN/s)η), and with (c) all errors are absorbed: (2.2). The last bound in (2.2) is the eigenvalue equation at j: |E_j-V_j||χ_j(j)| <= |ε|·2d·(2b+1/(100d)). ∎

[END OF PART 2; Section 3 is in part 3]

FINAL REPORT, PART 3 of 8 (BLIND.md, Section 3)

## 3. Scales, the set S, statements (i) and (ii)

Fixed numbers: ς = 10^{-2}, ϑ = 10^{-3}, ϑ_1 = 10^{-7} (so ϑς = 100ϑ_1). For m >= -1:
 l_m = (1+ς)^{(m+1)/β}L, A_m = 2l_m^β = 2(1+ς)^{m+1}L^β, r_m = ⌊l_m-L⌋, w_m = 8⌈l_m^{(1+β)/2}⌉.
So A_{m+1} = 1.01 A_m, w_{m-1}/A_m -> ∞ uniformly in m as L -> ∞ (β<1 is used here), and w_m/(l_m-l_{m-1}) -> 0.
For m>=0 (for m=0 drop the lower bounds on |x|):
 ring_m = {r_{m-1}+w_{m-1} < |x| <= r_m}, R_m = {r_{m-1}+w_{m-1}/4+1 < |x| <= r_m+w_m/8},
 Λ¹_m = B(0,r_m+w_m/8+1), Λ'_m = B(0,r_m+w_m/4), Λ_m = B(0,r_m+w_m/2), Ann_m = Λ_m∖Λ¹_m.
The R_m are pairwise disjoint, R_{m+1}∩Λ'_m = ∅, and R_m ⊂ Λ¹_m.
Actions: ρ_j^0 := exp(-2(L+|j|)^β). For j∈ring_m: e^{-A_m} <= ρ_j^0 <= e^{-A_{m-1}}. **This gives (ii) with C'=2.**
Strips: s_j := 2ς(L+|j|)^β, so e^{s_j} = (ρ_j^0)^{-ς}, and s_j>=1. t_m := 1/(8(m+1)²), ν_m := 1-Σ_{l<m}t_l ∈ (3/4,1].
Fourier cut-off: |k|_s := Σ_j s_j|k_j| for finitely supported k∈Z^{Z^d}; K_m := 160A_m/t_m; 𝒦_m := {k supported in B(0,r_m): |k|_s <= K_m}.
Small quantities: κ_m := e^{-ϑA_m} (small divisors), δ_m := κ_m e^{-10ϑ_1A_m} (radius of the V-polydisc), σ_m := e^{-ϑ_1A_m}; h_m (m>=0) := the largest power of 2 which is <= δ_{m-1}/8. The grids are nested: h_m/h_{m+1} is an integer, so every interval [nh_{m+1},(n+1)h_{m+1}) lies in one interval [n'h_m,(n'+1)h_m).
Sizes: γ_m := e^{-(3/2-7ς)A_m} = e^{-1.43A_m}, ι_m := e^{-(1+ς)A_m} = e^{-1.01A_m}, r'_m := e^{-(1/2-2ς)A_m} = e^{-0.48A_m}, φ_m := e^{2ϑA_m}γ_m = e^{-1.428A_m}.

**Lemma 3.1.** For L large and all m>=0: |Λ_m| <= e^{ϑ_1A_m/100}; Σ_k e^{-(t_m/8)|k|_s} <= e^{ϑ_1A_m/10} (sum over all finitely supported k∈Z^{Z^d}); #𝒦_m <= e^{ϑ_1A_m}; |k|_1 <= e^{ϑ_1A_m/10} for k∈𝒦_m.
Proof. The first claim is clear. For c>0 fixed and t=c/(m+1)²: Σ_ke^{-t|k|_s} = Π_j coth(ts_j/2), log coth(y/2)=log(1+2/(e^y-1)) <= 4e^{-y} for y>=1 and <= log(3/y) for y<=1. With y_j=ts_j=2ςc(L+|j|)^β/(m+1)² there are at most C(m+1)^{2d/β} sites with y_j<=1, each contributes at most C log(m+2)+C, and Σ_j4e^{-y_j} <= C(m+1)^{2d/β}. So Σ_j log coth(ts_j/2) <= C(m+1)^{2d/β+1}, which is <= (ϑ_1/10)·2(1.01)^{m+1}L^β for all m>=0 if L is large. This is the second claim (c=1/64). For the third take t=ϑ_1/(2560(m+1)²): #𝒦_m <= e^{tK_m}Σ_ke^{-t|k|_s}, tK_m = ϑ_1A_m/2. Last: |k|_1 <= |k|_s <= 1280(m+1)²A_m. ∎

**The set S.** For j∈ring_m put j∈𝒮_m iff there are V'∈R^{R_m} with V'_x and V_x in the same interval [nh_m,(n+1)h_m) for every x∈R_m, E∈R and ψ∈R^{R_m} with ψ(j)=1, |ψ(x)| <= |ε|^{|x-j|/2}, ||(H_{R_m}(V')-E)ψ|| <= e^{-10A_m}. S := ∪𝒮_m, S_m := ∪_{n<=m}𝒮_n, n(j) := the m with j∈𝒮_m.
By definition S_m depends on V|_{B(0,r_m+w_m/8)} only, and it does not change when each V_x moves inside its interval of the grid h_m. S depends on V and L, not on τ. (V' may leave [-V_*,V_*] by less than h_m; Lemma 2.6 only needs |V'-V^0|_∞<=h.)

**Proof of (i).** Let j∈ring_m, n_m := w_{m-1}/8 (w_{-1} for m=0). Then B(j,n_m) ⊂ R_m, and if 𝒜_{n_m}(j) (Lemma 2.3) occurs, its ψ extended by 0 satisfies ||(H_{R_m}(V)-E)ψ|| <= |R_m|2d|ε|^{1+n_m/2} <= e^{-10A_m} for L large. So 𝒜_{n_m}(j) ⊂ {j∈𝒮_m}. Fix L. Let X_R = Σ 1(𝒜_{n_m}(j)), the sum over j∈B(0,R)∩∪_m ring_m, j∈ring_m. The number of j∈B(0,R) outside all rings is O_L(R^{d-1+(1+β)/2}) = o(R^d) (geometric sum over m). By Lemma 2.3 𝔼X_R >= (1-C_3|ε|^{1/4})|B(0,R)|-o(R^d). For |j|<=R we have n_m<=C_LR^{(1+β)/2}, and the events of j,j' are independent if B(j,·)∩B(j',·)=∅; so Var X_R <= C_LR^{d}R^{d(1+β)/2}. For η>0 and R_l=(1+η)^l Chebyshev gives Σ_lP(X_{R_l}<𝔼X_{R_l}-ηR_l^d) <= Σ_lC R_l^{-d(1-β)/2}<∞. X_R and |B(0,R)| are monotone in R, so a.s. liminf_R |S∩B(0,R)|/|B(0,R)| >= (1-C_3|ε|^{1/4}-Cη)/(1+η)^d; let η->0 along a sequence. This holds a.s. for all L=2^n (large) simultaneously. ∎ **(i) holds with |ε|^{1/4}, hence with |ε|^{1/8}; C=C_3=8d²(1+4D_0)·2D_0(V_*+1).** In particular S has positive lower density, so it is infinite.

**The linear event (L_m)** (depends on V only):
 (L1) Σ_{a: dist(E_a,σ(H_{R_m∖i}))<σ_m}|φ_a(i)|² < 1/2 for all i∈R_m (E_a,φ_a: eigenpairs of H_{R_m});
 (L2) H_Ω has simple spectrum and Q_Ω(x,y) <= e^{ϑ_1A_m}b^{|x-y|} for all x,y∈Ω, for Ω=R_m and Ω=Ann_m.
By Lemmas 2.4, 2.5: P((L_m) fails) <= 4D_0σ_m|R_m|²+2|Λ_m|²C_2e^{-ϑ_1A_m} <= e^{-ϑ_1A_m/2}.

**Consequence.** Let V^0 (real, |V^0|<=V_*) satisfy (L_m). Lemma 2.6 applies with Ω=R_m, M=e^{ϑ_1A_m}, s=σ_m, h=h_m, η=e^{-10A_m}, δ=δ'_m:=e^{-4ϑ_1A_m}, 𝔖=𝒮_m(V^0); hypothesis (c) holds since h_m<=δ_{m-1}<=e^{-(ϑ/1.01)A_m}, and 8MNη/s<=e^{-9A_m}<=1/(100d). So for |V-V^0|_∞<δ'_m there are E_j(V), χ_j(V), j∈𝒮_m, analytic; we extend χ_j by 0 to Z^d. They depend on V|_{R_m} only and
 (3.1) |χ_j(x)| <= 2b^{|x-j|}+e^{-9A_m}, ||χ_j||<=1.1, |χ_j(j)-1|<=1/200, |E_j-V_j|<=|ε|/4, ⟨χ_i,χ_j⟩=δ_ij.
 (3.2) H_Vχ_j = E_jχ_j+ε𝔟_j, 𝔟_j(y) := 1(y∉R_m)Σ_{x∈R_m,|x-y|=1}χ_j(x), ||𝔟_j|| <= e^{-8A_m}.
(For (3.2): a site of ring_m has distance >= w_{m-1}/8-2 from the inner and outer boundary of R_m, and b^{w_{m-1}/9} <= e^{-10A_m}.) The sites in supp 𝔟_j lie in Λ¹_m and in no R_n.
Let T_m := Σ_{j∈𝒮_m}χ_jχ_j^T and Π_m := 1-Σ_{n<=m}T_n. All matrices are symmetric, block diagonal with respect to R_0,...,R_m, and Π_m=1 outside ∪_{n<=m}R_n. For real V they are orthogonal projections. By (2.3) (note T_n=Σ_{j∈𝒮_n}𝔓_j), if (L_0),...,(L_m) hold at V^0:
 (3.3) ||Π_m(V)-Π_m(V^0)|| <= e^{4ϑ_1A_m}|V-V^0|_∞ for |V-V^0|_∞<δ_{m-1}; hence ||Π_m(V)||<=1.01, and ||T_n(V)||<=1.01.

[END OF PART 3; Section 4 is in part 4]

FINAL REPORT, PART 4 of 8 (BLIND.md, Section 4)

## 4. Phase space, the map Θ_m, induction hypothesis

𝒫_m = (C/2πZ)^{S_m}×C^{S_m}×l²×l² ∋ (θ,I,z,ζ), l²=l²(Z^d;C); 𝒫_{-1}=l²×l². "Real points": θ,I real, ζ=z̄. Bracket
 {F,G} = Σ_j(∂_{θ_j}F∂_{I_j}G-∂_{I_j}F∂_{θ_j}G) - i(⟨∂_zF,∂_ζG⟩-⟨∂_ζF,∂_zG⟩); X_G: θ'=∂_IG, I'=-∂_θG, z'=-i∂_ζG, ζ'=i∂_zG, so d/dt F = {F,G} along X_G.
With ℍ(q,q̂) = ⟨q̂,Hq⟩+(λ/(p+1))Σ_x(q_xq̂_x)^{p+1}, equation (1) is the flow of X_ℍ on the real points q̂=q̄.
A function on 𝒫_m is called Π_m-invariant if F(θ,I,z,ζ)=F(θ,I,Π_mz,Π_mζ). (The variables (1-Π_m)z are dummies; they keep the space independent of V.) For invariant F: ∂_zF,∂_ζF∈Ran Π_m. Brackets of invariant functions are invariant.

Θ_m: 𝒫_m -> 𝒫_{m-1}: (θ,I)_{S_{m-1}} unchanged, z = Σ_{j∈𝒮_m}c_jχ_j+Π_mz', ζ = Σ_{j∈𝒮_m}ĉ_jχ_j+Π_mζ', c_j=(ρ_j+I_j)^{1/2}e^{-iθ_j}, ĉ_j=(ρ_j+I_j)^{1/2}e^{iθ_j}, ρ_j=τ_jρ_j^0.
For Π_{m-1}-invariant F,G: {F∘Θ_m,G∘Θ_m}={F,G}∘Θ_m. (For one j put a=⟨∂_zF,χ_j⟩, a'=⟨∂_ζF,χ_j⟩, g,g' for G, n=c_jĉ_j: ∂_θF=-ica+iĉa', ∂_IF=(ca+ĉa')/2n, so ∂_θF∂_IG-∂_IF∂_θG = -i(ag'-a'g); summing over j and adding the z'-part gives ⟨∂_zF,(T_m+Π_m)∂_ζG⟩=⟨∂_zF,Π_{m-1}∂_ζG⟩.) Since the z-component of Θ_m is in Ran Π_{m-1}, this means DΘ_m·X_{G∘Θ_m} = X_G∘Θ_m for invariant G.

Domains: D_m^{(i)} (i=0,1,2,3): |Im θ_j|<(ν_m-it_m/4)s_j, |I_j|<(1-i/8)ι_m (j∈S_m), ||z||,||ζ||<(1-i/8)r'_m; D_m=D_m^{(0)}.
𝔻_n = 𝔻_n(V^0) = {V∈C^{Z^d}: |V-V^0|_∞<δ_n}. For V∈𝔻_{m-1}(V^0) the index set is always S_m=S_m(V^0) (fixed; for real V in the same h_m-cell as V^0 it equals S_m(V)), and ρ_j=τ_jρ_j^0 does not depend on V.

**Induction hypothesis (IH_m).** τ∈[1,2]^{Z^d}, V^0 satisfies (L_0),...,(L_m) and (SD_0),...,(SD_{m-1}) (defined below). There are maps Φ_l: D_l^{(3)}->D_l^{(2)}, l<m, such that for V∈𝔻_{m-1} and Ψ_m := Θ_0Φ_0Θ_1Φ_1···Φ_{m-1}Θ_m on D_m
 ℍ∘Ψ_m = e_m+⟨ω^{(m)},I⟩+⟨ζ,A_mz⟩+P_m, A_m = Π_mH_VΠ_m+W_m,
(a) ω_j^{(m)}=E_j+Σ_{n(j)<=l<m}ω_j^{[l]}, W_m=Σ_{l<m}W^{[l]}; ω^{[l]},W^{[l]} are analytic on 𝔻_l, Σ_j|ω_j^{[l]}|<=γ_l/ι_l, ||W^{[l]}||<=3γ_l/r_l'², W^{[l]}=Π_lW^{[l]}Π_l, W^{[l]}_{xy}=0 unless x,y∈Λ¹_l.
(b) P_m is analytic on 𝔻_{m-1}×D_m, |P_m|<=γ_m, Π_m-invariant, and P_m = P_m^{in}(θ,I,1_{Λ¹_m}z,1_{Λ¹_m}ζ)+(λ/(p+1))Σ_{x∉Λ¹_m}(z_xζ_x)^{p+1}.
(c) P_m(θ-α,I,e^{iα}z,e^{-iα}ζ)=P_m for α∈R (all θ_j shifted by α).
(d) For real V∈𝔻_{m-1}: e_m,ω^{(m)} real, W_m Hermitian, P_m real at real points.
All these objects depend on finitely many V_x (|x|<=r_m+w_m/2), except for the explicit H_V in A_m.

A^Λ_m := 1_{Λ_m}A_m1_{Λ_m} = Π_mH_{Λ_m}Π_m+W_m acts on Ran Π_m∩l²(Λ_m) =: 𝒩_m(V) (Π_m and W_m commute with 1_{Λ_m}, 1_{Λ'_m}, 1_{Λ¹_m}).
**(SD_m)** (condition on V^0,τ): for all k∈𝒦_m∖{0} with supp k⊂S_m, all η_1,η_2∈{0,1,-1} and all E,E'∈σ(A^Λ_m|_{𝒩_m})∪σ(H_{Ann_m}):
 |k·ω^{(m)}+η_1E+η_2E'| >= κ_m.

**Start: (IH_0) holds.** Ψ_0=Θ_0. For j∈𝒮_m (here m=0), |I_j|<ι_m<=ρ_j^0/4, |Im θ_j|<s_j:
 (4.1) |c_j|,|ĉ_j| <= (3ρ_j^0)^{1/2}e^{s_j} <= 2(ρ_j^0)^{1/2-ς} <= 2e^{-0.49A_{m-1}}, ||Σ_jc_jχ_j|| <= 3|𝒮_m|e^{-0.49A_{m-1}} <= r'_m/10
because r'_m=e^{-0.4848A_{m-1}}. So on D_m the z- and ζ-components of Θ_m have norm <= 1.2r'_m.
By (3.2), ⟨χ_i,χ_j⟩=δ_ij, Π_mχ_j=0 and supp 𝔟_j∩R_m=∅:
 (4.2) ⟨ζ,Hz⟩∘Θ_0 = Σ_jE_j(ρ_j+I_j)+⟨ζ',Π_0HΠ_0z'⟩+Y_0, Y_m := εΣ_{j∈𝒮_m}(c_j⟨ζ',𝔟_j⟩+ĉ_j⟨z',𝔟_j⟩), |Y_m|<=e^{-7A_m} on D_m.
P_0=Y_0+nonlinearity∘Θ_0; |Σ_x(q_xq̂_x)^{p+1}|<=(||q||·||q̂||)^{p+1}<=(1.2r'_0)^{2p+2}<=(1.2)^{2p+2}e^{-1.92A_0}, so |P_0|<=γ_0=e^{-1.43A_0} for L large. (b),(c),(d) are clear (q_x=z_x outside R_0). ∎

[END OF PART 4; Section 5 is in part 5]

FINAL REPORT, PART 5 of 8 (BLIND.md, Section 5)

## 5. The homological equation in the box Λ_m

**Low order part.** For G analytic on D_m let G^{low} be the Taylor polynomial of degree 2 in t at t=0 of t -> G(θ,t²I,tz,tζ), taken at t=1, and G^{high}=G-G^{low}. If |G|<=g on D_m then |G^{low}|<=3g, |G^{high}|<=4g on D_m (Cauchy), and by the Schwarz lemma (zero of order 3 at t=0)
 (5.1) |G^{high}(θ,I,z,ζ)| <= 4gr³ if |I_j|<r²ι_m, ||z||,||ζ||<r r'_m, 0<r<1.
Write P_m^{low} = P^0(θ)+⟨P^I(θ),I⟩+⟨P^z(θ),z⟩+⟨P^ζ(θ),ζ⟩+½⟨z,P^{zz}(θ)z⟩+⟨ζ,P^{ζz}(θ)z⟩+½⟨ζ,P^{ζζ}(θ)ζ⟩, P^{zz},P^{ζζ} symmetric, P^•(θ)=Σ_kP^•_ke^{ik·θ}, k∈Z^{S_m}. Then, with e(k):=e^{-ν_m|k|_s},
 (5.2) |P^0_k|<=γ_me(k), Σ_j|P^I_{k,j}|<=(γ_m/ι_m)e(k), ||P^z_k||,||P^ζ_k||<=(γ_m/r'_m)e(k), ||P^{zz}_k||,||P^{ζζ}_k||<=12(γ_m/r'_m²)e(k), ||P^{ζz}_k||<=3(γ_m/r'_m²)e(k)
(for zz: z^TMw = q(z+w)-q(z)-q(w), q(z)=½z^TMz, on ||z||,||w||<r'_m/2; for ζz subtract the pure zz and ζζ parts). By (b) all vectors/matrices have support in Λ¹_m (the outer sum in (b) has degree 2p+2>=4), and are Π_m-invariant (P^z=Π_mP^z, P^{ζz}=Π_mP^{ζz}Π_m, ...). By (c): P^z_k≠0 only if Σk_j=1; P^ζ: -1; P^{zz}: 2; P^{ζζ}: -2; P^0,P^I,P^{ζz}: 0. So k=0 occurs only in P^0,P^I,P^{ζz}. Put ω^{[m]}:=P^I_0, W^{[m]}:=P^{ζz}_0; these satisfy (a) with l=m.

**Lemma 5.1.** Let (IH_m) and (SD_m) hold at (V^0,τ). There is F=F_m analytic on 𝔻_m×D_m, of low order type (F=F^{low}), Π_m-invariant, gauge invariant as in (c), real at real points for real V, depending on z,ζ only through 1_{Λ'_m}z, 1_{Λ'_m}ζ, with |F|<=φ_m on D_m and
 (5.3) {N_m,F}+P_m^{low} = P^0_0+⟨ω^{[m]},I⟩+⟨ζ,W^{[m]}z⟩+𝓔_m, |𝓔_m|<=e^{-13A_m} on D_m^{(1)}, N_m:=e_m+⟨ω^{(m)},I⟩+⟨ζ,A_mz⟩,
where 𝓔_m depends on z_x,ζ_x with |x|<=r_m+w_m/4+1 only.
Proof. *Step 1 (moving V).* Let V∈𝔻_m. Along the segment from V^0 to V, dE_j/dt=⟨χ_j,(V-V^0)χ_j⟩, so |E_j(V)-E_j(V^0)|<=1.3δ_m. A function analytic on 𝔻_l, bounded by B there, changes by <=2B|V-V^0|_∞/δ_l. So with (a), l<m: |ω_j^{(m)}(V)-ω_j^{(m)}(V^0)| <= 1.3δ_m+Σ_l2δ_mγ_l/(ι_lδ_l) <= 3δ_m, because γ_l/(ι_lδ_l)<=e^{-0.41A_l}; ||W_m(V)-W_m(V^0)||<=Σ_l6δ_mγ_l/(r'_l²δ_l)<=δ_m (γ_l/(r'_l²δ_l)<=e^{-0.46A_l}). With (3.3), ||H||<=V_*+1 and |k|_1<=e^{ϑ_1A_m/10}, for k∈𝒦_m:
 (5.4) |k·ω^{(m)}(V)-k·ω^{(m)}(V^0)|+||A^Λ_m(V)-A^Λ_m(V^0)||+(1+|k·ω^{(m)}|+||A_m^Λ||)||Π_m(V)-Π_m(V^0)||+|V-V^0|_∞ <= e^{5ϑ_1A_m}δ_m = e^{-5ϑ_1A_m}κ_m.
*Step 2 (inversion).* By the formula for the bracket, {F,N_m}=P_m^{low}-(k=0 terms) means for the Fourier coefficients (A=A_m, ω=ω^{(m)}):
 i(k·ω)F^0_k=P^0_k, i(k·ω)F^I_k=P^I_k (k≠0); i(k·ω-A^T)F^z_k=P^z_k; i(k·ω+A)F^ζ_k=P^ζ_k;
 i(k·ωF^{ζz}_k+AF^{ζz}_k-F^{ζz}_kA)=P^{ζz}_k (k≠0); i(k·ωF^{zz}_k-A^TF^{zz}_k-F^{zz}_kA)=P^{zz}_k; i(k·ωF^{ζζ}_k+AF^{ζζ}_k+F^{ζζ}_kA^T)=P^{ζζ}_k.
First solve them for k∈𝒦_m with A replaced by A^Λ=A^Λ_m, in l²(Λ_m) resp. in matrices on Λ_m with the Hilbert-Schmidt norm, inside the Π_m-invariant subspace. For that extend e.g. the fifth operator to 𝔏[X] = k·ωΠXΠ+A^ΛΠXΠ-ΠXΠA^Λ+(X-ΠXΠ), Π=Π_m, and the others similarly. At V=V^0 the matrix A^Λ is Hermitian, A^{ΛT} is Hermitian with the same spectrum, 𝔏 is self-adjoint with eigenvalues in {k·ω+η_1E+η_2E'}∪{1}, so by (SD_m) ||𝔏^{-1}||<=1/κ_m. By (5.4) the operator at V∈𝔻_m differs by <=Ce^{-5ϑ_1A_m}κ_m<=κ_m/2. So the inverse exists, is analytic on 𝔻_m, has norm <=2/κ_m and preserves the Π_m-invariant subspace. Call the solutions F_k^• (box solutions). The Hilbert-Schmidt norm of P^{••}_k is <=|Λ_m|^{1/2} times the operator norm.
*Step 3 (decay in Ann_m).* Claim: for |x|>=r_m+w_m/4 the entries F^z_k(x),F^ζ_k(x) and the x-th rows and columns of F^{ζz}_k,F^{zz}_k,F^{ζζ}_k have norm <=e^{-15A_m}||F_k^•||.
Take F=F^{ζz}_k and rows; the other cases are the same up to signs/transposition (a vector is a matrix with one column). For x∈Ann_m, Π_m and W_m are trivial (δ_x∈Ran Π_m, W_m has no entries there) and P_k has no row x. So f:=1_{Ann}F satisfies
 (k·ω+H_{Ann})f-fA^Λ = -εΓF, (ΓF)(x,·):=Σ_{y∈Λ¹_m,|y-x|=1}F(y,·).
Let d(x):=|x|-(r_m+w_m/8+2) >= 0 on Ann_m; ΓF lives on d(x)=0. For matrices X on Ann_m×Λ_m let |X|_*:=max_xb^{-d(x)}||X(x,·)||. Put 𝔗[X]=(k·ω+H_{Ann})XΠ-XΠA^Λ+X(1-Π). At V^0, with an orthonormal eigenbasis u_a (eigenvalues E_a) of A^Λ on Ran Π_m∩l²(Λ_m): 𝔗^{-1}[Y]=Y(1-Π)+Σ_a(k·ω-E_a+H_{Ann})^{-1}(Yu_a)u_a^*. By (SD_m) (pairs E∈σ(H_{Ann}), E'=E_a) and (L2) the kernel of (k·ω-E_a+H_{Ann})^{-1} is <=κ_m^{-1}Q_{Ann}(x,x')<=κ_m^{-1}e^{ϑ_1A_m}b^{|x-x'|}, and |(Yu_a)(x')|<=b^{d(x')}|Y|_*, |x-x'|+d(x')>=d(x). Hence |𝔗^{-1}[Y]|_*<=κ_m^{-1}e^{1.1ϑ_1A_m}|Y|_*. For V∈𝔻_m, 𝔗(V)-𝔗(V^0) has |·|_*-norm <=Ce^{-5ϑ_1A_m}κ_m by (5.4) (right multiplication by a matrix B has norm <=||B||; left multiplication by H_{Ann} has norm <=V_*+1+2d|ε|/b<=V_*+2). So |𝔗(V)^{-1}|<=2κ_m^{-1}e^{1.1ϑ_1A_m}, and since fΠ=f: |f|_*<=2κ_m^{-1}e^{1.1ϑ_1A_m}|ε|2d||F||. If |x|>=r_m+w_m/4 then d(x)>=w_m/9 and b^{w_m/9}<=e^{-16A_m}: the claim.
*Step 4 (truncation).* Let F be the function with coefficients F^0_k,F^I_k, 1_{Λ'}F^z_k, 1_{Λ'}F^ζ_k, 1_{Λ'}F^{••}_k1_{Λ'} (Λ'=Λ'_m), k∈𝒦_m (k≠0 for the first two and ζz). By (5.2) and Step 2 each term of F_ke^{ik·θ} is <=(2/κ_m)·12|Λ_m|^{1/2}γ_m on D_m and there are <=7e^{ϑ_1A_m} terms: |F|<=e^{2ϑA_m}γ_m=φ_m. With the true A_m (on Z^d) instead of A^Λ, and since 1_{Λ'} commutes with Π_m and W_m and P_k is supported in Λ¹_m⊂Λ', we get e.g.
 i(k·ω1_{Λ'}F^{ζz}_k1_{Λ'}+A_m1_{Λ'}F^{ζz}_k1_{Λ'}-1_{Λ'}F^{ζz}_k1_{Λ'}A_m)-P^{ζz}_k = iε([Δ,1_{Λ'}]F^{ζz}_k1_{Λ'}+1_{Λ'}F^{ζz}_k[Δ,1_{Λ'}]),
which only involves rows/columns of F_k with |x|>=r_m+w_m/4 and new indices with |x|<=r_m+w_m/4+1. (A_m1_{Λ'}g=A^Λ1_{Λ'}g for g∈l²(Λ_m), as the support of H1_{Λ'}g is in Λ_m; Π_m=1 near ∂Λ'.) By Step 3 the total contribution of these errors to 𝓔_m is <=e^{-14A_m}. The other part of 𝓔_m is Σ_{k∉𝒦_m}P_ke^{ik·θ}: on D_m^{(1)} it is <=40γ_mΣ_{|k|_s>K_m}e^{-(t_m/4)|k|_s}<=40γ_me^{-t_mK_m/8}Σ_ke^{-(t_m/8)|k|_s}<=e^{-14A_m} (t_mK_m/8=20A_m, Lemma 3.1).
*Step 5 (symmetries).* Π_m- and gauge invariance are visible on the coefficients. For real V put F^†(θ,I,z,ζ)=conj F(θ̄,Ī,ζ̄,z̄). Then {F,G}^†={F^†,G^†}, N_m^†=N_m, (P_m^{low})^†=P_m^{low}, 𝒦_m=-𝒦_m; the box solution is unique, so F^†=F. ∎

[END OF PART 5; Sections 6 and 7 are in part 6]

FINAL REPORT, PART 6 of 8 (BLIND.md, Sections 6 and 7)

## 6. The KAM step: (IH_m), (SD_m), (L_{m+1}) imply (IH_{m+1})

F=F_m, Φ^t=flow of X_F, Φ_m=Φ^1. V∈𝔻_m throughout.
**Derivatives of F on D_m^{(1)}** (Cauchy; F is affine in I):
 (6.1) |∂_{θ_j}F|<=φ_me^{ϑ_1A_m/10}, |∂_{I_j}F|<=2φ_m/ι_m=2e^{-0.418A_m}, ||∂_zF||,||∂_ζF||<=8φ_m/r'_m=8e^{-0.948A_m}.
These are smaller than ι_m/8=e^{-1.01A_m}/8, t_ms_j/4, r'_m/8=e^{-0.48A_m}/8 respectively (φ_m=e^{-1.428A_m}). So Φ^t, |t|<=1, maps D_m^{(3)} into D_m^{(2)} and D_m^{(2)} into D_m^{(1)}; along it θ_j,I_j,z,ζ move by at most the numbers in (6.1) (θ by |∂_IF|, I by |∂_θF|, z by ||∂_ζF||, ζ by ||∂_zF||), and z_x,ζ_x with x∉Λ'_m do not move at all.
**Brackets.** If |G|<=g on D_m^{(1)}, then on D_m^{(2)}
 (6.2) |{G,F}| <= |S_m|(32(m+1)²g·2φ_m/ι_m+(8g/ι_m)φ_me^{ϑ_1A_m/10})+2(8g/r'_m)(8φ_m/r'_m) <= g e^{-0.41A_m}.
**New Hamiltonian.** By Taylor's formula and (5.3), on D_m^{(3)}
 ℍ∘Ψ_m∘Φ_m = N_m+{N_m,F}+P_m+Q_m = N_m^++P_m^+, Q_m=∫_0^1{(1-t){N_m,F}+P_m,F}∘Φ^tdt,
 N_m^+=(e_m+P^0_0)+⟨ω^{(m)}+ω^{[m]},I⟩+⟨ζ,(A_m+W^{[m]})z⟩, P_m^+=P_m^{high}+𝓔_m+Q_m.
{N_m,F} is minus P_m^{low} plus its k=0 part (a θ-average, <=2γ_m) plus 𝓔_m, hence <=6γ_m on D_m^{(1)}; so |Q_m|<=8γ_me^{-0.41A_m} on D_m^{(3)}.
**Opening the ring m+1.** Now (L_{m+1}) at V^0 gives χ_j(V), j∈𝒮_{m+1}, V∈𝔻_m (δ_m<=δ'_{m+1}). By (4.1) for m+1, Θ_{m+1} maps D_{m+1} into D_m^{(3)}: ν_{m+1}=ν_m-t_m, ι_{m+1}<ι_m/2, and the z,ζ components are <=1.2r'_{m+1}<r'_m/2. Put W_{m+1}=W_m+W^{[m]}. It is supported in Λ¹_m, which is disjoint from R_{m+1}; so W_{m+1}χ_j=W_{m+1}^Tχ_j=0 and W_{m+1}=Π_{m+1}W_{m+1}Π_{m+1}. As in (4.2)
 ⟨ζ,(Π_mHΠ_m+W_{m+1})z⟩∘Θ_{m+1} = Σ_{j∈𝒮_{m+1}}E_j(ρ_j+I_j)+⟨ζ',(Π_{m+1}HΠ_{m+1}+W_{m+1})z'⟩+Y_{m+1}, |Y_{m+1}|<=e^{-7A_{m+1}}.
So ℍ∘Ψ_{m+1}=N_{m+1}+P_{m+1} with the claimed N_{m+1} (ω_j^{(m+1)}=E_j for the new j) and P_{m+1}=P_m^+∘Θ_{m+1}+Y_{m+1}.
**Size of P_{m+1}.** (5.1) with r=1.2r'_{m+1}/r'_m=1.2e^{-0.0048A_m}; ι_{m+1}/ι_m=e^{-0.0101A_m}<=r². So |P_m^{high}∘Θ_{m+1}|<=4γ_mr³<=7e^{-(1.43+0.0144)A_m}=7e^{-1.4444A_m}, while γ_{m+1}=e^{-1.43·1.01A_m}=e^{-1.4443A_m}. The quotient is 7e^{-0.0001A_m}<=1/4 for L large (all m). Moreover |𝓔_m|<=e^{-13A_m}, |Q_m|<=8e^{-1.84A_m}, |Y_{m+1}|<=e^{-7A_m}. Hence |P_{m+1}|<=γ_{m+1} on 𝔻_m×D_{m+1}.
**Structure.** In P_m the terms (z_xζ_x)^{p+1}, x∉Λ'_m, are not changed by Φ_m; all other terms of P_m^+ depend on z_x,ζ_x, |x|<=r_m+w_m/4+1, only. After Θ_{m+1} the sites of R_{m+1} mix among themselves and Y_{m+1} involves supp 𝔟_j⊂Λ¹_{m+1}; everything with |x|<=r_{m+1}+w_{m+1}/8+1 goes into P_{m+1}^{in}: this is (b). (c),(d) and Π_{m+1}-invariance are preserved because F has these symmetries and Θ_{m+1} respects them. (IH_{m+1}) is proved. ∎

## 7. Measure of the resonant set (V and τ together)

Let P be the law of V and dτ the product Lebesgue measure on [1,2]^{Z^d} (τ_j for ALL sites, so that τ is independent of V although S depends on V). Fix L large. 𝓛 := {V: (L_m) holds for all m>=0}; 𝒢_{-1} := 𝓛×[1,2]^{Z^d}; 𝒢_m := {(V,τ)∈𝒢_{m-1}: (SD_m) holds with V^0=V}. By Section 6, for (V,τ)∈𝒢_{m-1} (IH_m) holds with base point V^0=V, so the definition makes sense. (Measurability: S_m is constant on countably many cells; on a cell the objects of stage m are continuous in (V,τ) on 𝒢_{m-1}, and (SD_m) is a finite set of closed conditions.)

**Proposition 7.1.** (P⊗dτ)(𝒢_{m-1}∖𝒢_m) <= e^{-8·10^{-6}A_{m-1}} for all m>=0, L large.
Proof. Fix τ, k∈𝒦_m∖{0}, η_1,η_2, and two labels a,b in the list: eigenvalues of A^Λ_m|_{𝒩_m} in increasing order, then those of H_{Ann_m} in increasing order. Let f(V)=k·ω^{(m)}(V)+η_1E_a(V)+η_2E_b(V). Let i be the first site (in a fixed enumeration of Z^d) with |k_i|=max_j|k_j|. Fix V_x for x≠i and one interval J=[nh_m,(n+1)h_m). Let B_J be the set of V_i∈J∩[-V_*,V_*] with (V,τ)∈𝒢_{m-1}, supp k⊂S_m(V), |f(V)|<κ_m. **Claim: |B_J|<=4κ_m.**
*One function on all of J.* If B_J≠∅ choose V^0 with V_i^0∈B_J. As the grids are nested, S_m is constant for V_i∈J; so i∈S_m. All real V with V_i∈J (other coordinates unchanged) are in 𝔻_{m-1}(V^0) (h_m<=δ_{m-1}/8), so by (IH_m) with base point V^0 the function f is defined on all of J (and its closure; ||H||<=V_*+1 stays true there). If V^1 is another point of B_J, the objects built from the base point V^1 agree with those built from V^0 on J: χ_j(V) is the only real unit eigenvector of H_{R_{n(j)}}(V) with χ(j)>0, χ(j)²>1/2 (its eigenvalue E_j(V) is simple, and two orthogonal unit vectors cannot both have χ(j)²>1/2), and all other objects are given by formulas (Fourier coefficients, inverses, flows) which do not mention the base point. So B_J ⊂ {V_i∈J: |f|<κ_m} with this one f.
*Derivative of k·ω.* Let n=n(i), i.e. i∈𝒮_n⊂R_n. For real V: ∂_{V_i}E_j=χ_j(i)² if j∈𝒮_n, and =0 for j∈S_m∖𝒮_n (disjoint rings). By Cauchy's estimate on 𝔻_l, l<m (radius δ_l>=δ_{m-1}, V within δ_{m-1}/8 of V^0), Σ_{j}|∂_{V_i}ω_j^{[l]}| <= |S_l|·2γ_l/(ι_lδ_l) <= e^{-0.4A_l}. **Bessel's inequality Σ_{j∈𝒮_n}χ_j(i)² <= ||δ_i||² = 1** and χ_i(i)²>=0.99 give, with sgn=sign k_i,
 sgn·∂_{V_i}(k·ω^{(m)}) >= |k_i|χ_i(i)²-|k|_∞(1-χ_i(i)²)-|k|_∞Σ_le^{-0.4A_l} >= 0.97|k_i| >= 0.97.
*Derivative of the eigenvalues.* H_{Ann_m} does not contain V_i (|i|<=r_m). Consider Â(V_i)=A^Λ_m+10(V_*+1)(1-Π_m) on l²(Λ_m), a real-analytic family of Hermitian matrices on J, whose lowest |Λ_m|-|S_m| eigenvalues are those of A^Λ_m|_{𝒩_m} (|A_m^Λ|<=V_*+2). By Rellich the ordered eigenvalues are Lipschitz and piecewise analytic, with derivative ⟨φ̄,∂_{V_i}Âφ⟩ for some unit eigenvector φ=Π_mφ, except at finitely many points. Now ⟨φ̄,(∂Π_m)φ⟩=0 (as Π∂ΠΠ=0), and
 ⟨φ̄,∂(Π_mH_ΛΠ_m)φ⟩ = |φ(i)|²+2Re⟨conj((∂Π_m)φ),H_Λφ⟩, (∂Π_m)φ=-Σ_{j∈𝒮_n}χ_j⟨∂χ_j,φ⟩, ∂=∂_{V_i}.
φ⟂χ_i, so |φ(i)|=|⟨δ_i-χ_i,φ⟩|<=(2-2χ_i(i))^{1/2}<=0.1. ⟨χ_j,H_Λφ⟩=⟨H_Λχ_j,φ⟩=ε⟨𝔟_j,φ⟩=O(e^{-8A_n}), and ||∂_{V_i}χ_j||<=3e^{4ϑ_1A_n} by Cauchy in the polydisc of radius δ'_n. Finally ||∂_{V_i}W_m||<=Σ_l6γ_l/(r'_l²δ_l)<=Σ_l6e^{-0.46A_l}. So every eigenvalue in the list has |∂_{V_i}E|<=0.02 a.e.
Hence sgn·∂_{V_i}f>=0.97-0.04>=1/2 a.e. on J, f is Lipschitz, and |{V_i∈J:|f|<κ_m}|<=4κ_m: the claim.
*Sum.* There are <=C/δ_{m-1} intervals J, density <=D_0, <=e^{ϑ_1A_m} vectors k, 9 sign pairs, <=4|Λ_m|² pairs (a,b). By Fubini the measure of 𝒢_{m-1}∖𝒢_m is <=Ce^{1.1ϑ_1A_m}κ_m/δ_{m-1}, and κ_m/δ_{m-1}=exp(-(1.01ϑ-ϑ-10ϑ_1)A_{m-1})=exp(-9·10^{-6}A_{m-1}), 1.1ϑ_1A_m<=2·10^{-7}A_{m-1}. ∎

**Borel-Cantelli.** Σ_mP((L_m)^c)<=Ce^{-ϑ_1L^β} is summable over L=2^n, so for a.e. V we have V∈𝓛 for all large L. Let 𝓑_L=𝒢_{-1}∖∩_m𝒢_m; (P⊗dτ)(𝓑_L)<=Ce^{-10^{-6}L^β}, so P{V: ∫1_{𝓑_L}(V,τ)dτ>1/L}<=CLe^{-10^{-6}L^β}, summable over L=2^n. So for a.e. V and all large L=2^n the set of τ∈[1,2]^{Z^d} with (V,τ)∈∩_m𝒢_m has measure >=1-1/L. The construction uses only τ_j, j∈S (S=S(V,L) does not depend on τ), so this set is T_V×[1,2]^{Z^d∖S} with T_V⊂[1,2]^S of product measure >=1-1/L. **From now on V=V^0∈𝓛 (real) and τ∈T_V are fixed;** (IH_m) holds for all m.

[END OF PART 6; Section 8 is in part 7]

FINAL REPORT, PART 7 of 8 (BLIND.md, Section 8)

## 8. The limit and the proof of (iii), (iv), (v)

For θ∈T^S let x_m(θ)=(θ|_{S_m},0,0,0)∈D_m and U_m(θ)=q-component of Ψ_m(x_m(θ)). Ψ_m maps D_m into Θ_0(D_0), so ||U_m||<=1.2r'_0; real points go to real points, so the q̂-component is conj U_m(θ).
**8.1 Convergence.** U_{m+1}(θ)=Ψ_m(p), p=Φ_m(Θ_{m+1}(x_{m+1}(θ)))∈D_m. By (4.1), (6.1) p-x_m(θ) has θ-components <=2e^{-0.418A_m}, I-components <=e^{-1.427A_m}, z,ζ-components <=3|𝒮_{m+1}|e^{-0.49A_m}+8e^{-0.948A_m}<=e^{-0.489A_m}. So x_m(θ)+t(p-x_m(θ))∈D_m for complex |t|<=e^{0.008A_m}, and the Schwarz lemma gives ||U_{m+1}(θ)-U_m(θ)||<=2.4r'_0e^{-0.008A_m}. Hence U_m -> U uniformly on T^S; U is continuous for the product topology (each U_m depends continuously on finitely many θ_j), and sup_θ||U(θ)||<=1.2r'_0=1.2e^{-0.48A_0} -> 0 as L -> ∞. ω_j := lim_mω_j^{(m)} exists by (a), |ω_j-ω_j^{(m)}|<=Σ_{l>=m}γ_l/ι_l<=2e^{-0.42A_m} for j∈S_m.
**8.2 Equation.** From Section 4 and since Φ_l is symplectic, X_ℍ∘Ψ_m=DΨ_m·X_{ℍ∘Ψ_m} on D_m. At x_m(θ), θ real, X_{ℍ∘Ψ_m}=(ω^{(m)},0,0,0)+v, v=(∂_IP_m,-∂_θP_m,-i∂_ζP_m,i∂_zP_m), with components <=γ_m/ι_m=e^{-0.42A_m}, <=2γ_m, <=γ_m/r'_m. So x_m(θ)+tv∈D_m for |t|<=e^{0.4A_m} and ||DΨ_m(x_m(θ))v||<=1.2r'_0e^{-0.4A_m}. Therefore u_m(t):=U_m(θ+tω^{(m)}) (ω^{(m)}_j:=ω_j for j∉S_m) satisfies i du_m/dt = 𝔽(u_m)+O(e^{-0.4A_m}) in l², uniformly in t, where 𝔽(u)=Hu+λ|u|^{2p}u is locally Lipschitz on l². For every t, u_m(t)->U(θ+tω)=:u(t) (uniform convergence and continuity of U). Passing to the limit in the integral equation, u(t)=u(0)-i∫_0^t𝔽(u(s))ds; so u∈C^1(R;l²) solves (1), for EVERY θ∈T^S.
**8.3 Shape of U.** Let Λ'_{-1}=∅, 𝔯_n=Λ'_n∖Λ'_{n-1}; these sets partition Z^d and R_n⊂𝔯_n. Then for all θ∈T^S, n>=0
 (8.1) U(θ)|_{𝔯_n} = Σ_{j∈𝒮_n}(ρ_j+I_j)^{1/2}e^{-i(θ_j+α_j)}χ_j+Z_n, |α_j|<=e^{-0.41A_n}, |I_j|<=e^{-1.42A_n}, ||Z_n||<=e^{-0.94A_n}, ⟨χ_j,Z_n⟩=0,
with real α_j,I_j depending on θ. Proof for U_m, m>=n (then pass to a limit point as m -> ∞; everything is in a finite dimensional space). Follow the point x_m(θ) through Θ_m,Φ_{m-1},...,Θ_0. For l>n, Θ_l does not change (θ_j,I_j), j∈𝒮_n, nor Z:=(1-T_n)(z|_{𝔯_n}) (the χ_i, i∈𝒮_l, vanish on 𝔯_n, and Π_l=1-T_n there). Φ_l, n<=l<m, changes them by at most 2φ_l/ι_l, φ_le^{ϑ_1A_l/10}, 8φ_l/r'_l (6.1). At the start I=0, Z=0. Θ_n produces z|_{𝔯_n}=Σ_{j∈𝒮_n}c_jχ_j+Z. The maps Θ_l,Φ_l with l<n do not change z|_{𝔯_n}, because F_l depends only on z_x,ζ_x, x∈Λ'_l, and 𝔯_n∩Λ'_l=∅. Sum over l>=n. ∎
**8.4 Proof of (v).** Let j∈𝒮_n. ρ_j>=e^{-A_n}, so |I_j|<=ρ_je^{-0.42A_n} and ||Z_n||<=ρ_j^{1/2}e^{-0.44A_n}. For i∈𝒮_n, i≠j: (ρ_i/ρ_j)^{1/2}<=2^{1/2}exp((L+|j|)^β-(L+|i|)^β)<=2^{1/2}e^{|i-j|}, since t^β has derivative <=1 on [1,∞). With (3.1)
 |U(θ)_j| >= 0.99·0.995ρ_j^{1/2}-Σ_{i∈𝒮_n,i≠j}1.01ρ_i^{1/2}(2b^{|i-j|}+e^{-9A_n})-||Z_n|| >= ρ_j^{1/2}(0.985-3Σ_{l>=1}(2d e b)^l-2e^{-0.44A_n}) >= ρ_j^{1/2}/2,
because b<=(1000d)^{-1}e^{-2} (and Σ_{i∈𝒮_n}1.01ρ_i^{1/2}e^{-9A_n}<=ρ_j^{1/2}e^{-8A_n}). Upper bound: for x∈𝔯_n, ρ_i^{1/2}<=2^{1/2}e^{-|i|^β} and |x|^β<=|i|^β+|x-i|, so Σ_iρ_i^{1/2}2b^{|x-i|}<=4e^{-|x|^β}Σ_i(eb)^{|x-i|}<=5e^{-|x|^β}; and |x|<=r_n+w_n/4<=1.1l_n, so e^{-0.94A_n}=e^{-1.88l_n^β}<=e^{-|x|^β}. Together |U(θ)_x|<=C''e^{-|x|^β} with C''=10.
**8.5 Proof of (iii).** Let 0≠k∈Z^S be finitely supported. For all large m supp k⊂S_m and k∈𝒦_m (K_m->∞), so (SD_m) with η=0 gives |k·ω|>=κ_m-2|k|_1e^{-0.42A_m}=e^{-0.001A_m}-2|k|_1e^{-0.42A_m}>0 for m large. By (3.1), (a): |ω_j-V_j|<=|ε|/4+Σ_{l>=0}e^{-0.42A_l}<=|ε| for L large (depending on ε).
**8.6 Injectivity.** By (8.1) the continuous function g_j(θ)=⟨χ_j,U(θ)⟩ (χ_j is supported in R_n⊂𝔯_n) =(ρ_j+I_j)^{1/2}e^{-i(θ_j+α_j)} satisfies |g_j(θ)-ρ_j^{1/2}e^{-iθ_j}|<=ρ_j^{1/2}/10; so its Fourier coefficient ĝ_j:=∫_{T^S}g_j(θ)e^{iθ_j}dθ≠0. Suppose U(θ)=U(θ'). Solutions of (1) in l² are unique, so U(θ+tω)=U(θ'+tω) for all t. By (iii) and Kronecker's theorem {tω} is dense in T^S (basic open sets involve finitely many coordinates), so U(θ+φ)=U(θ'+φ) for all φ∈T^S, i.e. U(·+ψ)=U with ψ=θ'-θ. Comparing the coefficient of e^{-iθ_j} of g_j: e^{-iψ_j}ĝ_j=ĝ_j, so ψ_j=0 mod 2π for all j∈S. Thus θ=θ'.
**8.7 Proof of (iv).** T^S is compact, U continuous and injective, so U is a homeomorphism onto U(T^S). u(t)=U(θ+tω) is a continuous function on the compact group T^S along a one-parameter subgroup, hence a uniform limit of trigonometric polynomials: Bohr almost periodic. The orbit {θ+tω} is dense in T^S, so the closure of {u(t)} is U(T^S). With 8.2 this is (iv). **Theorem D is proved.** ∎

[END OF PART 7; Sections 9 and 10 are in part 8]

FINAL REPORT, PART 8 of 8 (BLIND.md, Sections 9 and 10). With this part you have the complete text.

## 9. Hostile rereading

**Which object depends on which part of V?**
 χ_j,E_j (j∈𝒮_n): V|_{R_n}. S∩ring_n: the h_n-cells of V|_{R_n}. F_m,Φ_m: V|_{Λ_m}, τ|_{S_m}. ω^{(m)},W_m: V|_{Λ_{m-1}∪R_m}. H_{Ann_m}: V|_{Ann_m}, no V_i with i∈S_m. No independence between rings is used in Section 7: Proposition 7.1 is a one-variable statement in V_i with ALL other V_x and τ frozen.
**S depends on V.** This is the reason for the grid h_m: when V_i runs through one interval J of the grid, S_m is constant, and one base point in J makes all stage-m functions analytic on a neighbourhood of J. The price is the factor C/δ_{m-1} (number of intervals), paid by κ_m/δ_{m-1}=e^{-9·10^{-6}A_{m-1}}. The order of choice is: ϑ_1 (counting, separation, volume) ≪ ϑς ≪ ϑ (divisors) ≪ ς (strips, ring ratio).
**τ.** S must not depend on τ and T_V must be a subset of [1,2]^S: solved by taking τ on all of Z^d independent of V; the construction reads only τ_j, j∈S.
**Many frequencies.** The number of k is controlled by the weights s_j (Lemma 3.1), not by the number of modes. For old modes the usable part t_ms_j of the strip shrinks like (m+1)^{-2}; there are only polynomially (in m) many j with t_ms_j<=1, against A_m≍(1.01)^m. A geometric loss 2^{-m} instead of t_m would NOT work with ring ratio (1.01)^{1/β}.
**Transversality with many frequencies.** Only Σ_jχ_j(i)²<=1 and χ_i(i)²>=0.99 are used; the sum over j∈S_m of the nonlinear corrections is <=Σ_l|S_l|e^{-0.41A_l}<=0.01, uniformly in m.
**Second Melnikov conditions at k=0** are not needed: these terms stay in the normal form as W^{[m]} (non-diagonal, Hermitian). For z,ζ,zz,ζζ the case k=0 is excluded by gauge invariance.
**Eigenvalues of A^Λ_m** may be (nearly) degenerate; only the ordered eigenvalues, their a.e. derivatives, and Hilbert-Schmidt inverses are used, no eigenvectors of A_m are followed. For complex V only a Neumann series around the Hermitian point V^0.
**Boundary of the box.** F is made exactly supported in Λ'_m. The error is the commutator [εΔ,1_{Λ'}] on tails of F at distance >=w_m/9 from supp P^{low}; tails are controlled by the extra conditions with σ(H_{Ann_m}) and (L2) for Ann_m, not by localization of A_m. w_m≫A_m needs β<1. There is no change of boxes: the Hamiltonian lives on l²(Z^d) from the start.
**New modes are untouched by old transformations**: R_{m+1}∩Λ'_m=∅, hence W_{m+1}χ_j=0 and the normal form splits exactly up to Y_{m+1}. This also gives (8.1), i.e. the lower bound in (v) for modes as small as e^{-A_n/2}.
**Induction constants.** γ_m, ι_m, r'_m are pure exponentials in A_m; every step needs finitely many inequalities of the type (polynomial in l_m)·e^{-cA_m}<=1 with c>=10^{-9} fixed; they hold for all m once L>=L_0. No constant is multiplied from step to step (|P_{m+1}|<=γ_{m+1} is re-established with factor <=1/2 to spare).
**Is |P_m|<=e^{-1.43A_m} plausible?** On D_m the cubic terms c_{old}z³ have size e^{-3·0.48A_m}=e^{-1.44A_m}, quartic ones e^{-1.92A_m}. Yes; and F~e^{-1.428A_m} is much smaller than ι_m=e^{-1.01A_m}, which is smaller than every open action ρ_j>=e^{-A_m}.
**ε_0** is used only for: Lemmas 2.1-2.6, (3.1), density, and the smallness of b in 8.4. β,p,λ enter only in "L large". C in (i) is C_3(d,D_0,V_*).
**Not identically distributed V_x**: Lemma 2.3 is uniform in j; (i) is proved with variances of finite range events.
**Reading of "almost every V"**: for fixed (ε,β,p,λ). (For all λ at once one would have to add λ to the parameters; not claimed.)
**Numerical sanity checks** (numpy, small random examples; not part of the proof). check.py: homological equation, relative error 3e-10; {F∘Θ,G∘Θ}={F,G}∘Θ, 2e-10; Lemma 2.2(c)/(2.1): 0.17697 against 0.17725 (V_j range cut at ±60); P(bad site) for d=1: 0.248, 0.066, 0.023 for ε=1e-2, 1e-3, 1e-4 (compatible with C|ε|^{1/4}; it looks like |ε|^{1/2}). kamstep.py: d=1, 9 sites, 2 excited modes, p=1, one full step Θ_0Φ_0 with the formulas of Sections 4-6: the residual of iω·∂_θU=𝔽(U) scales like ρ^{1.50} for U_0 and like ρ^{2.50} for U_1 with ω^{(1)} (expected 3/2 and 5/2), and stays at ρ^{1.50} if the frequency correction ω^{[0]} is left out; reality and the gauge selection rule hold to machine precision.
**Second pass** (18:00 UTC): only clashes of notation were removed (γ_m, Y_m, 𝔟_j, 𝓔_m, 𝔓_j), a few explanations were added, and one harmless slip was corrected in 8.4 (error term 2e^{-0.44A_n}; it read e^{-A_n}); no other change in the mathematics.
**Exponent check** (exponents.py, exact rational arithmetic): 39 inequalities between exponents used in (3.3), (4.1), (5.4), (6.1), (6.2), Lemmas 2.6, 5.1, Proposition 7.1, Sections 6 and 8 were tested; all hold strictly. The smallest margins are 9·10^{-8}A_m (constants in (3.3), (5.4), 2.6(c)), 8.9·10^{-7}A_{m-1} (union bound in 7.1) and 10^{-4}A_m (P^{high} against γ_{m+1}). So L_0 is astronomically large, which the theorem allows.

## 10. Verdict

(i) RECONSTRUCTED, with |ε|^{1/4} in place of |ε|^{1/8} (so the stated form follows), C=16d²(1+4D_0)D_0(V_*+1).
(ii) RECONSTRUCTED, ρ_j^0=exp(-2(L+|j|)^β), C'=2.
(iii)-(v) RECONSTRUCTED, for every τ∈T_V; C''=10.

==================== END OF BLIND.md ====================

Where I would look first if you compare this with the other proof (the steps that carry the weight; I found no gap in them):
1. Prop. 7.1, "One function on all of J": S is frozen on grid cells and the KAM objects do not depend on the base point V^0.
2. Lemma 5.1, Step 3: decay of the generator in the annulus, obtained from the extra conditions with σ(H_{Ann_m}).
3. "Size of P_{m+1}" in Section 6: the margin is only ς²A_m = 10^{-4}A_m, from 3(1/2-2ς)ς > (3/2-7ς)ς.
4. (8.1): old transformations do not touch new rings, which gives the lower bound in (v).
No commits, pushes or pull requests were made; all files are in /tmp/blind/ on my machine.
