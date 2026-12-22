<!-- Blind reconstruction for the growth of Sobolev norms on the circle (P151). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-d763958a-3000-5d26-84ae-9e32d2cbd1d0) that saw only
the statement and one line of hint, not our proof; last part sent 16:31 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

BLIND PROOF, PART 1 of 3 (finished 16:30 UTC, 22 Dec 2026; no repository, no web search for the statement, no git).

VERDICTS: (i) RECONSTRUCTED. (ii) RECONSTRUCTED. (iii) RECONSTRUCTED. The statement is TRUE; I have a complete proof for all σ > 3, and nothing is missing. Parts 1-3 together are the complete text of BLIND.md (Part 1: Sections 0-3, Part 2: Sections 4-5, Part 3: Sections 6-10).

=====================================================================
# BLIND.md

Started: Tuesday 22 December 2026, 16:02 UTC (clock of the machine).

## 0. Statement (word for word)

SETTING. T = R/2πZ is the circle, u = Σ_n u_n e^{inx}, and ||u||_{H^σ}^2 = Σ_n (1+n^2)^σ |u_n|^2. Let φ be a real-valued function, real analytic in a neighbourhood of 0 in R, with φ'(0) = 0 and φ''(0) ≠ 0. Consider
   (NLS)   i u_t + u_xx = φ(|u|^2) u,   x in T.
The main example is φ(y) = ±y^2, the quintic equation. A "solution on [0,T]" is a function in C([0,T]; ℓ^1), that is, Σ_n |u_n(t)| < ∞ and t -> (u_n(t)) is continuous in ℓ^1(Z), with small norm, so that φ(|u|^2) is defined, and Duhamel's formula holds. It is unique.

THEOREM. Let σ > 3.
(i) For all 0 < δ ≤ 1 ≤ K there are a trigonometric polynomial u_0 and a time T > 0 such that the solution u of (NLS) with u(0) = u_0 exists on [0,T], and
     ||u_0||_{H^σ} ≤ δ,   ||u(T)||_{H^σ} ≥ K.
(ii) For every A > 1 there are C, ε_0 > 0, which depend only on φ, σ, A, such that for every 0 < ε < ε_0 there are a trigonometric polynomial u_0 with ||u_0||_{H^σ} ≤ ε and a time 0 < T ≤ C ε^{-4} such that the solution exists on [0,T] and ||u(T)||_{H^σ} ≥ A ε.
(iii) In (i) and in (ii) one can choose u_0 odd, and one can also choose u_0 even.

HINT (one line): build a long chain of resonances of degree six, M_r + 2g_r = M_{r-1} + α_r + β_r and M_r^2 + 2g_r^2 = M_{r-1}^2 + α_r^2 + β_r^2 (r = 1,...,J), give the low modes α_r, β_r, g_r the same amplitude and the high modes M_0 < M_1 < ... < M_J only a very small amplitude; then the small amplitude moves along the chain like a free quantum particle on {0,...,J}.

Log: 16:02 statement saved; 16:12 plan complete (parametrisation (2.1), exact conservation laws, virial identity, Jensen); 16:13-16:30 computer checks (Section 9); 16:18-16:30 text written; afterwards hostile reading (Section 8) and corrections.

## 1. Could the statement be false?

Mass, momentum and energy are conserved, but for small data they control only the H^1 norm, so they do not forbid growth of the H^σ norm, σ > 1. Well-posedness gives no contradiction either: ||u(t)||_{H^σ} can change by a factor only after a time ≳ ε^{-4}, which agrees with (ii). The condition σ > 3 has a clear origin. Along a chain from M_0 to M_J = R M_0 the relations give Σ_r (α_r^2+β_r^2-2g_r^2) = M_J^2-M_0^2, so J chain links need low modes of size ≳ M_0 J^{-1/2}; if they have amplitude a, their H^σ norm is ≳ a J^{1/2} (M_0 J^{-1/2})^σ. The high mode with amplitude ηa, whose norm ηaM_0^σ must not be smaller than that, therefore has η ≳ J^{(1-σ)/2}. The transport along J links takes the time ~ J (in units a^{-4}), and the back reaction on the low modes will turn out to be negligible iff Jη << 1, that is, σ > 3. So nothing speaks against the statement, and I prove it.
RESULT: the statement is TRUE; complete proof of (i), (ii), (iii) in Sections 2-7 (σ > 3 is used only in choice 2 of (7.1)).

Idea in short. (1) One link of the chain has the rational parametrisation (2.1) with two free parameters f,g; a gain M_r/M_{r-1} = 1+2μ/J needs low modes of size ~ M_0J^{-1/2}. (2) For generic rational parameters the set Λ, and even Λ ∪ (-Λ), has no other resonances of degree six than the trivial ones and the J links (Lemma 1; proof by expansion in 1/M_0 over a function field). (3) On Λ the resonant system has exact conservation laws which bound the back reaction by 2η^2 per low mode, and the mean position X = Σ r|b_r|^2/η^2 of the high amplitude satisfies X'' = 72λ^2(|b_0|^2-|b_J|^2)/η^2+O(λ^2Jη^2) (virial identity, all hopping terms telescope). So X ≥ J/50 at the time T_* = J/(15e^2|λ|) if Jη ≤ 1/10. (4) Jensen's inequality turns this into growth of ΣM_r^{2σ}|b_r|^2 by the factor e^{2σμ/50}. (5) (NLS) is compared with the resonant system in ℓ^1 for amplitude a → 0, with Λ fixed; the constants do not depend on the frequencies, so Λ may be replaced by NΛ, N → ∞, which gives (i).

## 2. Notation, and the algebra of one link

λ := φ''(0)/2 ≠ 0 (real). ||·|| without index is the ℓ^1 norm of the sequence of Fourier coefficients; it is an algebra norm and is invariant under complex conjugation of the function. "Multiset" means with multiplicity.

(2.1) One link. Let m, f, g be numbers (or elements of a field) with m+f-g ≠ 0 and put
   κ = f^2/(m+f-g),  α = g+f,  β = g-f+κ,  M = m+κ.
Then  α+β-2g = κ = M-m  and, because f^2 = κ(m+f-g),
   α^2+β^2-2g^2 = 2f^2+2κ(g-f)+κ^2 = 2κ(m+f-g)+2κ(g-f)+κ^2 = 2κm+κ^2 = M^2-m^2.
So M+2g = m+α+β and M^2+2g^2 = m^2+α^2+β^2 hold identically.

(2.2) The chain over a function field. Let 𝓚 = Q(m,f_1,g_1,...,f_J,g_J) be the field of rational functions of 2J+1 independent variables, 𝓕 = Q(f_1,g_1,...,f_J,g_J). Define in 𝓚, for r = 1,...,J,
   M_0 = m,  κ_r = f_r^2/(M_{r-1}+f_r-g_r),  M_r = M_{r-1}+κ_r,  α_r = g_r+f_r,  β_r = g_r-f_r+κ_r.
Put τ = 1/m and regard 𝓚 as a subfield of the field 𝓕((τ)) of Laurent series; O(τ^k) means an element of τ^k 𝓕[[τ]].
Let F_r = f_1^2+...+f_r^2, F_0 = 0. By induction on r (the denominator is m(1+O(τ)), in particular ≠ 0):
   κ_r = f_r^2 τ + O(τ^2),   M_r = m + F_r τ + O(τ^2),   M_r^2 = m^2 + 2F_r + O(τ).        (2.3)
Let 𝓛 = {±M_i (0≤i≤J), ±g_r, ±α_r, ±β_r (1≤r≤J)} ⊂ 𝓚. The elements ±M_i are called high, the others low. A low element is
   x = ℓ + O(τ),  ℓ = ϑ(g_r + e f_r),  ϑ = ±1,  e = 0 for ±g_r,  e = 1 for ±α_r,  e = -1 for ±β_r;
more precisely x = ℓ for ±g_r, ±α_r, and x = ℓ + ϑ f_r^2 τ + O(τ^2) for x = ϑβ_r. The 6J linear forms ℓ are different from each other and from 0, and F_0,...,F_J are different. Hence 𝓛 has exactly 8J+2 elements, and 0 is not among them.

## 3. Classification of the resonances of degree six

LEMMA 1. Let x_1,...,x_5 ∈ 𝓛 (repetitions allowed), x_6 := x_1+x_2+x_3-x_4-x_5 ∈ 𝓚, and suppose
   x_6^2 = x_1^2+x_2^2+x_3^2-x_4^2-x_5^2   in 𝓚.                                         (3.1)
Then one of the following holds.
(T) {x_1,x_2,x_3} = {x_4,x_5,x_6} as multisets.
(C) There are r ∈ {1,...,J} and ϑ ∈ {1,-1} such that the two multisets {x_1,x_2,x_3}, {x_4,x_5,x_6} are, in one of the two orders, {ϑM_r, ϑg_r, ϑg_r} and {ϑM_{r-1}, ϑα_r, ϑβ_r}.

Proof. Write 𝒜 = {x_1,x_2,x_3}, ℬ = {x_4,x_5}.

Step 0. Let 𝒜∩ℬ ≠ ∅, say x_1 = x_4. Then x_2+x_3 = x_5+x_6 and x_2^2+x_3^2 = x_5^2+x_6^2, so x_2x_3 = x_5x_6, so the polynomials (Z-x_2)(Z-x_3) and (Z-x_5)(Z-x_6) agree, {x_2,x_3} = {x_5,x_6}, and (T) holds. From now on let 𝒜∩ℬ = ∅; I show (C).

Step 1 (expansion in τ). Let s_1=s_2=s_3=1, s_4=s_5=-1. High elements are x_j = ζ_j M_{i_j} with ζ_j = ±1; low elements are written with ℓ_j = ϑ_j(g_{r_j}+e_j f_{r_j}). Put
   W = Σ_high s_jζ_j,  V = Σ_high s_j,  L = Σ_low s_jℓ_j,  Γ = Σ_high s_jζ_jF_{i_j} + Σ_{low, x_j=ϑ_jβ_{r_j}} s_jϑ_jf_{r_j}^2.
By (2.3), x_6 = Wm + L + Γτ + O(τ^2), so x_6^2 = W^2m^2+2WLm+L^2+2WΓ+O(τ), while the right side of (3.1) is Vm^2 + 2Σ_high s_jF_{i_j} + Σ_low s_jℓ_j^2 + O(τ). Hence
   W^2 = V,   WL = 0,   L^2+2WΓ = 2Σ_high s_jF_{i_j} + Σ_low s_jℓ_j^2.                     (3.2)
V ≤ 3 is a square, so V = W = 0 or V = 1, W = ±1. Hypothesis and conclusion are invariant under (x_j) -> (-x_j) (then W, ϑ_j, ζ_j change sign); this is called "the symmetry" below.
Remark (R): if a product of two linear forms ℓ-ℓ', ℓ-ℓ'' with ℓ,ℓ',ℓ'' from the list of low forms is a nonzero polynomial in f_1,...,f_J only, then neither factor contains any g_s (degrees in g_s add up), so ℓ,ℓ',ℓ'' have the same part ϑg_r.

Step 2 (V = 1). By the symmetry let W = 1. Then L = 0. 𝒜 has one more high element than ℬ, so 𝒜 and ℬ contain the same number k ∈ {0,1,2} of low elements.

k = 1: L = 0 says that the low element of 𝒜 and that of ℬ have the same ℓ, so they are equal; impossible since 𝒜∩ℬ = ∅.

k = 2: the only high element is x_1 = +M_i (W = 1). By (3.2), 2F_i + 2Σ_{β-type}s_jϑ_jf_{r_j}^2 = 2F_i+ℓ_2^2+ℓ_3^2-ℓ_4^2-ℓ_5^2. As ℓ_2+ℓ_3 = ℓ_4+ℓ_5, the difference of squares is 2(ℓ_4ℓ_5-ℓ_2ℓ_3) = 2(ℓ_2-ℓ_4)(ℓ_2-ℓ_5). So (ℓ_2-ℓ_4)(ℓ_2-ℓ_5) = Σ_{β-type}s_jϑ_jf_{r_j}^2. The left side is ≠ 0 because 𝒜∩ℬ = ∅. By (R) ℓ_2,ℓ_4,ℓ_5, hence also ℓ_3 = ℓ_4+ℓ_5-ℓ_2, have the same part ϑg_r: x_2,...,x_5 ∈ {ϑg_r,ϑα_r,ϑβ_r}, and e_2+e_3 = e_4+e_5 with all e_j ∈ {0,1,-1}. If this sum is ±2 or ±1, both pairs are {±1,±1} or {0,±1}, which contradicts 𝒜∩ℬ = ∅. So the sum is 0, and one pair is {1,-1}, the other {0,0}. Let ι = 1 if {x_2,x_3} = {ϑα_r,ϑβ_r}, x_4=x_5=ϑg_r, and ι = -1 in the opposite case. By (2.1), x_6 = M_i+ιϑκ_r and x_6^2 = M_i^2+ικ_r(2M_{r-1}+κ_r). Subtract the square of the first equation and divide by ικ_r ≠ 0: 2ϑM_i+ικ_r = 2M_{r-1}+κ_r. The coefficient of m gives ϑ = 1. If ι = 1, then M_i = M_{r-1}, x_6 = M_r. If ι = -1, then M_i = M_{r-1}+κ_r = M_r, x_6 = M_{r-1}. This is (C).

k = 0: all five elements are high, x_j = ζ_jM_{i_j}. (3.2) with W = 1, L = 0 gives Σ_{ζ_j=-1}s_jF_{i_j} = 0, and 1 = W = Σs_j-2Σ_{ζ_j=-1}s_j gives Σ_{ζ_j=-1}s_j = 0. So 𝒜 and ℬ have equally many negative elements, with the same sum of the F_{i_j}. F_1,...,F_J are linearly independent and F_0 = 0, so the multisets of the indices of the negative elements of 𝒜 and of ℬ agree. As 𝒜∩ℬ = ∅, there are no negative elements. Put y_j = x_j-m (1≤j≤6). As Σ_{j≤5}s_j = 1, y_6 = Σs_jy_j and y_6^2 = Σs_jy_j^2. The coefficient of τ^2 is (Σs_jF_{i_j})^2 = Σs_jF_{i_j}^2, an identity between polynomials in the independent variables F_1,...,F_J. If an index i ≥ 1 occurred μ ∈ {1,2} times in ℬ, then it would not occur in 𝒜, and the coefficients of F_i^2 would give μ^2 = -μ; impossible. So x_4 = x_5 = M_0, the three indices of 𝒜 are ≥ 1, and (F_{i_1}+F_{i_2}+F_{i_3})^2 = F_{i_1}^2+F_{i_2}^2+F_{i_3}^2; at F_1=...=F_J=1 this reads 9 = 3. Impossible.

Step 3 (V = W = 0). 𝒜 and ℬ contain the same number h ∈ {0,1,2} of high elements, and (3.2) reads
   L^2 = 2Σ_high s_jF_{i_j} + Σ_low s_jℓ_j^2.                                              (3.3)

h = 2: let x_1,x_2,x_4,x_5 be high, x_3 low. Then L = ℓ_3 and F_{i_1}+F_{i_2} = F_{i_4}+F_{i_5}, so {i_1,i_2} = {i_4,i_5}; let i_1=i_4, i_2=i_5. As 𝒜∩ℬ = ∅, x_4 = -x_1 and x_5 = -x_2, and 0 = W = 2(ζ_1+ζ_2) gives ζ_2 = -ζ_1. If i_1 = i_2, then x_2 = -x_1 = x_4; impossible. So i_1 ≠ i_2. Now x_6 = 2(x_1+x_2)+x_3 and, by (3.1), x_6^2 = x_3^2, so 0 = (x_6-x_3)(x_6+x_3) = 4(x_1+x_2)(x_1+x_2+x_3). But x_1+x_2 = ±(M_{i_1}-M_{i_2}) ≠ 0 and x_1+x_2+x_3 = ℓ_3+O(τ) ≠ 0. Impossible.

h = 1: let x_1 = ζ_1M_i, x_4 = ζ_4M_j be high. W = 0 gives ζ_1 = ζ_4, and by the symmetry this is 1. 𝒜∩ℬ = ∅ gives i ≠ j. L = ℓ_2+ℓ_3-ℓ_5, and L^2-ℓ_2^2-ℓ_3^2+ℓ_5^2 = 2(ℓ_5-ℓ_2)(ℓ_5-ℓ_3), so (3.3) reads
   (ℓ_5-ℓ_2)(ℓ_5-ℓ_3) = F_i-F_j = ±Σ_{min(i,j)<s≤max(i,j)} f_s^2 ≠ 0.
By (R) there are ϑ, r with x_2,x_3,x_5 ∈ {ϑg_r,ϑα_r,ϑβ_r}, and the left side is (e_5-e_2)(e_5-e_3)f_r^2. So |i-j| = 1, r = max(i,j), and (e_5-e_2)(e_5-e_3) = 1 if i = r, = -1 if i = r-1. Omit the index r at κ,α,β,g,f and write m' = M_{r-1}, M_r = m'+κ.
 (a) i = r-1, j = r. Then e_5 = 0, {e_2,e_3} = {1,-1}; x_6 = -κ+ϑ(α+β-g) = -κ+ϑ(g+κ), and x_6^2 = -(M_r^2-m'^2)+α^2+β^2-g^2 = g^2. ϑ = 1: x_6 = g; this is (C). ϑ = -1: (g+2κ)^2 = g^2, i.e. 4κ(g+κ) = 0; impossible, since g+κ = g+O(τ).
 (b) i = r, j = r-1. Then e_2 = e_3 = e_5±1, so (e_5;e_2,e_3) is (±1;0,0) or (0;±1,±1) (equal signs in the last two).
 (b1) x_2 = x_3 = ϑg, x_5 = ϑy with y ∈ {α,β}. Let y' be the other element of {α,β}. By (2.1) x_6^2 = M_r^2-m'^2+2g^2-y^2 = y'^2 and x_6 = κ+ϑ(2g-y). ϑ = 1: x_6 = y'; this is (C). ϑ = -1: x_6 = κ-2g+y = 2κ-y', so 4κ(κ-y') = 0; impossible, since y' = g±f+O(τ), κ = O(τ).
 (b2) x_5 = ϑg, x_2 = x_3 = ϑy, y ∈ {α,β}. Then x_6 = κ+ϑ(2y-g), and (3.1) reads (κ+ϑ(2y-g))^2 = κ(2m'+κ)+2y^2-g^2, i.e.
     (y-g)^2 = κ[m'-ϑ(2y-g)].
     y = α: the left side is f^2 = κ(m'+f-g), so f-g = -ϑ(g+2f): 3f = 0 (ϑ=1) or f+2g = 0 (ϑ=-1). Impossible.
     y = β: the left side is (κ-f)^2 = κ^2-2κf+κ(m'+f-g) = κ(m'+κ-f-g), so κ-f-g = -ϑ(g-2f+2κ); the terms of order τ^0 give -f-g = -ϑ(g-2f): 3f = 0 (ϑ=1) or f = 2g (ϑ=-1). Impossible.

h = 0: all five elements are low, L = Σs_jℓ_j and L^2 = Σs_jℓ_j^2. Let L_s be the sum of the s_jℓ_j with r_j = s. The right side contains no products of variables with different indices s ≠ s', so L_sL_{s'} = 0 for s ≠ s', and L_s ≠ 0 for at most one s. Let L_s = 0. Setting all variables with another index equal to 0 gives Σ_{r_j=s}s_jℓ_j^2 = 0. The coefficient of g_s^2 shows that 𝒜 and ℬ have the same number k ≤ 2 of elements with index s. k = 1 is impossible as in Step 2 (L_s = 0), and k = 2 is impossible as in Step 0 (equal sums and equal sums of squares give equal multisets). So k = 0. Hence all five elements have the same index r; omit it. The coefficients of g^2, gf, f^2 in L^2 = Σs_jℓ_j^2 are:
   (Σs_jϑ_j)^2 = Σs_j = 1;   (Σs_jϑ_j)(Σs_jϑ_je_j) = Σs_je_j;   (Σs_jϑ_je_j)^2 = Σs_je_j^2.
By the symmetry let Σs_jϑ_j = 1. Then 𝒜 and ℬ contain the same number k of elements with ϑ_j = -1, and the second equation is Σ_{ϑ_j=-1}s_je_j = 0.
 k = 1: the two elements with ϑ_j = -1 are equal; impossible.
 k = 2: say ϑ_1=ϑ_2=ϑ_4=ϑ_5=-1, ϑ_3=1. Then e_1+e_2 = e_4+e_5, so Σs_jϑ_je_j = e_3, and the third equation gives e_1^2+e_2^2 = e_4^2+e_5^2. So {e_1,e_2} = {e_4,e_5}; impossible.
 k = 0: E = e_1+e_2+e_3-e_4-e_5 satisfies E^2+e_4^2+e_5^2 = e_1^2+e_2^2+e_3^2 ≤ 3, where {e_1,e_2,e_3}, {e_4,e_5} ⊂ {-1,0,1} are disjoint. Up to a change of all signs {e_4,e_5} is {0,0} (then e_1,e_2,e_3 = ±1 and E^2 = 3), or {1,1} (then E ≤ -2 and E^2+2 ≥ 6), or {0,1} (then e_1=e_2=e_3=-1, E = -4), or {1,-1} (then e_1=e_2=e_3=0 and 0+2 = 0). All impossible. ∎

(END OF PART 1; Sections 4-5 follow in Part 2.)

BLIND PROOF, PART 2 of 3 (Sections 4-5 of BLIND.md; verdicts as in Part 1: (i), (ii), (iii) all RECONSTRUCTED).

## 4. The set of frequencies

PROPOSITION 2. Let μ > 0, J ∈ N with J ≥ 2μ, h := (2μ/J)^{1/2} ≤ 1, and N_0 > 0. There are integers M_0,...,M_J and α_r,β_r,g_r (1≤r≤J) such that, with Λ := {M_0,...,M_J} ∪ {α_r,β_r,g_r : 1≤r≤J} and Λ_± := Λ ∪ (-Λ):
(a) M_r+2g_r = M_{r-1}+α_r+β_r and M_r^2+2g_r^2 = M_{r-1}^2+α_r^2+β_r^2 for 1 ≤ r ≤ J.
(b) The 4J+1 listed elements of Λ are different and Λ ∩ (-Λ) = ∅ (so 0 ∉ Λ).
(c) If x_1,...,x_5 ∈ Λ_±, x_6 ∈ Z, x_1+x_2+x_3 = x_4+x_5+x_6 and x_1^2+x_2^2+x_3^2 = x_4^2+x_5^2+x_6^2, then (T) or (C) of Lemma 1 holds. In particular x_6 ∈ Λ_±; and if x_1,...,x_5 ∈ Λ, then x_6 ∈ Λ and ϑ = 1 in (C).
(d) M_0 ≥ N_0, M_0 < M_1 < ... < M_J ≤ 2e^{2μ}M_0, M_r ≥ M_0e^{μr/J}, and |α_r|,|β_r|,|g_r| ≤ 3he^{2μ}M_0.
If Λ has the properties (a),(b),(c), then so has NΛ for every integer N ≥ 1.

Proof. The formulas (2.2) define real-analytic functions of ξ = (m,f_1,g_1,...,f_J,g_J) near every real point where the denominators D_r = M_{r-1}+f_r-g_r are ≠ 0. Take the real point ξ* with m = 1 and, recursively, f_r = g_r = hM_{r-1}. There D_r = M_{r-1} > 0,
   κ_r = h^2M_{r-1},  M_r = (1+h^2)^r,  g_r = hM_{r-1},  α_r = 2hM_{r-1},  β_r = h^2M_{r-1}.
Since e^{x/2} < 1+x ≤ e^x for 0 < x ≤ 1 and h^2 = 2μ/J, at ξ* we have M_r > e^{μr/J}M_0 for r ≥ 1, M_J ≤ e^{2μ}M_0 and |α_r|,|β_r|,|g_r| ≤ 2he^{2μ}M_0. So in a small ball 𝒰 around ξ* all D_r, κ_r, M_0 are > 0 and all inequalities in (d), except M_0 ≥ N_0, hold.
Consider the following finitely many elements of 𝓚: all P = x_6^2-x_1^2-x_2^2-x_3^2+x_4^2+x_5^2 with x_1,...,x_5 ∈ 𝓛, x_6 = x_1+x_2+x_3-x_4-x_5, which are ≠ 0 in 𝓚, and all differences of two different elements of 𝓛. As functions on 𝒰 they are real analytic, and none of them vanishes on a nonempty open subset (otherwise its numerator would be the zero polynomial). So the zero set of each is closed in 𝒰 without interior points, the same is true for the union, and there is a rational point ξ ∈ 𝒰 ∩ Q^{2J+1} at which none of them vanishes. The values of M_r,α_r,β_r,g_r at ξ are rational. Multiply them by a common denominator, and then by a further integer such that M_0 ≥ N_0. All relations are homogeneous, so (a) and (d) hold; (b) holds since different elements of 𝓛 have different values at ξ. For (c): x_1,...,x_5 are, up to the common factor, the values at ξ of (unique) elements of 𝓛; by the choice of ξ the corresponding P is 0 in 𝓚, so Lemma 1 applies. If x_1,...,x_5 ∈ Λ, then in case (T) x_6 ∈ {x_1,x_2,x_3}, and in case (C) the six numbers lie all in ϑΛ, so ϑ = 1 by (b). For NΛ: if x_1,...,x_5 ∈ NΛ_±, then N divides x_6; divide by N. ∎

## 5. The resonant system on Λ

For R = (R_n) ∈ ℓ^1(Z) let
   𝒩_0(R)_n = λ Σ R_{n_1}R_{n_2}R_{n_3} \bar R_{m_1} \bar R_{m_2},  sum over (n_1,n_2,n_3,m_1,m_2) ∈ Z^5 with
   n_1+n_2+n_3 = m_1+m_2+n,  n_1^2+n_2^2+n_3^2 = m_1^2+m_2^2+n^2.                                          (5.1)
Let Λ have the properties (a),(b),(c), let η > 0, and consider i R' = 𝒩_0(R) with one of the following initial data:
 [ν=1]  R_{M_0}(0) = η, R_{M_r}(0) = 0 (1≤r≤J), R_{α_r}(0) = R_{β_r}(0) = R_{g_r}(0) = 1, and R_n(0) = 0 for n ∉ Λ;
 [ν=2]  the same values on Λ, R_{-n}(0) = ϖR_n(0) for n ∈ Λ, R_n(0) = 0 for n ∉ Λ_±, where ϖ = -1 (odd case) or ϖ = 1 (even case).
Let Λ_* = Λ if ν = 1 and Λ_* = Λ_± if ν = 2.

PROPOSITION 3. Let J ≥ 100 and J^2η^2 ≤ 1/100. The solution R exists for all t ≥ 0 in ℓ^1, R_n(t) = 0 for n ∉ Λ_*, ||R(t)|| ≤ 10J, in the case ν = 2 R_{-n} = ϖR_n, and with
   T_* := J/(15e^2|λ|),   X := η^{-2}Σ_{r=0}^J r|R_{M_r}(T_*)|^2   one has   Σ_{r=0}^J|R_{M_r}(T_*)|^2 = η^2  and  X ≥ J/50.

Proof. (5.a) Reduction to an ODE on Λ. By (c), 𝒩_0(R)_n = 0 for n ∉ Λ_* whenever R is supported in Λ_*. So the solution of the finite system on Λ_*, extended by 0, is the solution in ℓ^1 (𝒩_0 is locally Lipschitz in ℓ^1, so the solution is unique). In the case ν = 2 the system is invariant under R_n -> ϖR_{-n}, so R_{-n} = ϖR_n for all times. Let n ∈ Λ, I_k = |R_k|^2, S = Σ_{k∈Λ_*}I_k, S_2 = Σ_{k∈Λ_*}I_k^2. By (c) the nonzero terms in (5.1) are of type (T) or (C), not both, since M_r,g_r,M_{r-1},α_r,β_r are different.
 Type (T): {n_1,n_2,n_3} = {m_1,m_2,n}, the product is I_{m_1}I_{m_2}R_n, and for given m_1,m_2 the number of triples (n_1,n_2,n_3) is the number of different permutations of (m_1,m_2,n), that is 6-3·1[m_1=m_2]-3·1[m_1=n]-3·1[m_2=n]+4·1[m_1=m_2=n]. The sum over m_1,m_2 is (6S^2-3S_2-6SI_n+4I_n^2)R_n.
 Type (C): since n ∈ Λ and Λ∩(-Λ) = ∅, only ϑ = 1 occurs.
Write b_r = R_{M_r}, p_r = R_{α_r}, q_r = R_{β_r}, w_r = R_{g_r}, Y_r = p_rq_r\bar w_r^2, b_{-1} = b_{J+1} = 0, Y_0 = Y_{J+1} = 0, and ω(z) = λ(6S^2-3S_2-6S|z|^2+4|z|^4). Counting permutations ({M_r,g_r,g_r} has 3 and {M_{r-1},α_r,β_r} has 6 orders) gives
   i b_r' = ω(b_r)b_r + 6λ(Y_rb_{r-1} + \bar Y_{r+1}b_{r+1}),            0 ≤ r ≤ J,
   i p_r' = ω(p_r)p_r + 6λ b_r\bar b_{r-1}\bar q_rw_r^2,    i q_r' = ω(q_r)q_r + 6λ b_r\bar b_{r-1}\bar p_rw_r^2,       (5.2)
   i w_r' = ω(w_r)w_r + 12λ \bar b_rb_{r-1}p_rq_r\bar w_r,               1 ≤ r ≤ J.
 [b_r: from link r, 6 orders of (n_1,n_2,n_3) times 1 order of (m_1,m_2) = (g_r,g_r); from link r+1, 3 orders of {M_{r+1},g_{r+1},g_{r+1}} times 2 orders of {α_{r+1},β_{r+1}}. p_r: 3 times 2 orders of {M_{r-1},β_r}; w_r: 6 times 2 orders of {M_r,g_r}.]

(5.b) Conservation laws. Put z_r = b_r\bar b_{r-1}\bar Y_r (1≤r≤J), z_0 = z_{J+1} = 0. From (|z|^2)' = 2Im(\bar z·iz') and (5.2):
   (|p_r|^2)' = (|q_r|^2)' = 12λ Im z_r,  (|w_r|^2)' = -24λ Im z_r,  (|b_r|^2)' = 12λ(Im z_{r+1} - Im z_r).
Let B_r = Σ_{s=r}^J|b_s|^2. Then B_r' = -12λ Im z_r for 0 ≤ r ≤ J. So B_0 = η^2 for all t, 0 ≤ B_r ≤ η^2, and as B_r(0) = 0 for r ≥ 1,
   |p_r|^2 = |q_r|^2 = 1-B_r,   |w_r|^2 = 1+2B_r   (1≤r≤J)   for all t.                              (5.3)
So the back reaction changes the action of every single low mode by at most 2η^2, for all times. The solution is bounded, hence global. ||R|| ≤ ν(2J+J(1+2η^2)^{1/2}+(J+1)^{1/2}η) ≤ 10J. S = ν(3J+η^2) is constant, 3J ≤ S ≤ 7J. Moreover η ≤ 1/(10J) ≤ 10^{-3} and |Y_r| = (1-B_r)(1+2B_r) = 1+B_r(1-2B_r) ∈ [1,1+η^2]; below I use only the crude bounds η^2 ≤ 1/4, 1 ≤ |Y_r| ≤ 1+η^2 ≤ 5/4.

(5.c) The equation for z_r. Differentiate the product b_r·\bar b_{r-1}·\bar p_r·\bar q_r·w_r^2 (for a conjugated factor i\bar y' = -\overline{iy'}) and insert (5.2):
   i z_r' = Ω_rz_r + 6λ[ |Y_r|^2(|b_{r-1}|^2-|b_r|^2) + Z_r - Z_{r-1} ] + 6λ E_r,                       (5.4)
   Z_r = \bar Y_r\bar Y_{r+1}b_{r+1}\bar b_{r-1} (0≤r≤J),  Z_0 = Z_J = 0,
   E_r = |b_r|^2|b_{r-1}|^2|w_r|^2 [4|p_r|^2|q_r|^2 - (|p_r|^2+|q_r|^2)|w_r|^2],
   Ω_r = ω(b_r)-ω(b_{r-1})-ω(p_r)-ω(q_r)+2ω(w_r).
[The five factors contribute: b_r: ω(b_r)z_r+6λ(|Y_r|^2|b_{r-1}|^2+Z_r);  \bar b_{r-1}: -ω(b_{r-1})z_r-6λ(|Y_r|^2|b_r|^2+Z_{r-1});  \bar p_r: -ω(p_r)z_r-6λ|b_r|^2|b_{r-1}|^2|q_r|^2|w_r|^4;  \bar q_r: -ω(q_r)z_r-6λ|b_r|^2|b_{r-1}|^2|p_r|^2|w_r|^4;  w_r^2: 2ω(w_r)z_r+24λ|b_r|^2|b_{r-1}|^2|p_r|^2|q_r|^2|w_r|^2.]
In Ω_r the common term 6S^2-3S_2 cancels (1-1-1-1+2 = 0), and by (5.3)
   Ω_r = λ[ -6S(|b_r|^2-|b_{r-1}|^2+6B_r) + 4(|b_r|^4-|b_{r-1}|^4+12B_r+6B_r^2) ],
   |Ω_r| ≤ |λ|(42Sη^2+48η^2+28η^4) ≤ |λ|η^2(42S+55) ≤ 43|λ|Sη^2 ≤ 301|λ|Jη^2.                        (5.5)
(Here S ≥ 3J ≥ 300 was used.) This is the only place where the phases of the low modes enter: Ω_r is the detuning of link r caused by the back reaction.

(5.d) Virial identity. Let X(t) = η^{-2}Σ_r r|b_r|^2 = η^{-2}Σ_{r=1}^JB_r. Then X' = -12λη^{-2}Σ_{r=1}^J Im z_r, and since Im z' = -Re(iz'), X'' = 12λη^{-2}Σ_{r=1}^J Re(iz_r'). Insert (5.4). The Z-terms telescope to Z_J-Z_0 = 0, and Σ_{r=1}^J(|b_{r-1}|^2-|b_r|^2) = |b_0|^2-|b_J|^2. With Σ_{r=1}^J|b_r||b_{r-1}| ≤ η^2, Σ|z_r| ≤ (5/4)η^2, 0 ≤ |Y_r|^2-1 ≤ (9/4)η^2, |E_r| ≤ 6|b_r|^2|b_{r-1}|^2 and Σ_r|b_r|^2|b_{r-1}|^2 ≤ η^4 we get
   X'' = 72λ^2 (|b_0|^2-|b_J|^2)/η^2 + ρ(t),
   |ρ| ≤ 12·301·(5/4)λ^2Jη^2 + 72·(9/4)·2λ^2η^2 + 72·6λ^2η^2 ≤ 5000 λ^2Jη^2.                              (5.6)
(For E_r: |w_r|^2 ≤ 3/2 and the bracket lies in [-3,4].)

(5.e) Lower bound for X(T_*). First, |(|b_0|^2)'| = 12|λ||Im z_1| ≤ 15|λ||b_0||b_1| ≤ 7.5|λ|η^2, so |b_0(t)|^2/η^2 ≥ 1-8|λ|t, and with t_1 = 1/(8|λ|)
   72λ^2∫_0^t|b_0|^2/η^2 ds ≥ 72λ^2·1/(16|λ|) = 4.5|λ|   for t ≥ t_1.
Second, ω is real, so (5.2) gives |b_r(t)| ≤ |b_r(0)|+7.5|λ|∫_0^t(|b_{r-1}|+|b_{r+1}|)ds. As |b_r| ≤ η for all r and b_r(0) = 0 for r ≥ 1, induction on k gives |b_r(t)| ≤ η(15|λ|t)^k/k! for 0 ≤ k ≤ r ≤ J (step: |b_r(t)| ≤ 7.5|λ|·2η∫_0^t(15|λ|s)^{k-1}/(k-1)! ds, because r-1, r+1 ≥ k-1). For r = k = J and t ≤ T_* = J/(15e^2|λ|), with J! ≥ (J/e)^J: |b_J(t)| ≤ η(15e|λ|t/J)^J ≤ ηe^{-J}. So 72λ^2∫_0^{T_*}|b_J|^2/η^2 ≤ 72λ^2T_*e^{-2J} ≤ |λ|Je^{-2J} ≤ 0.1|λ|. Third, ∫_0^{T_*}|ρ| ≤ 5000|λ|J^2η^2/(15e^2) ≤ 46|λ|J^2η^2 ≤ 0.5|λ|. Since X(0) = X'(0) = 0 (z_r(0) = 0 for all r, because b_r(0) = 0 for r ≥ 1), X' ≥ 3|λ| on [t_1,T_*] and X' ≥ -0.6|λ| on [0,t_1]. (T_* ≥ t_1 since J ≥ 100.) So
   X(T_*) ≥ 3|λ|(T_*-t_1) - 0.6|λ|t_1 ≥ J/(5e^2) - 1/2 ≥ 0.027J - 1/2 ≥ J/50     (J ≥ 100). ∎

(END OF PART 2; Sections 6-10 follow in Part 3.)

BLIND PROOF, PART 3 of 3 (Sections 6-10 of BLIND.md). VERDICTS: (i) RECONSTRUCTED, (ii) RECONSTRUCTED, (iii) RECONSTRUCTED; the statement is true for all σ > 3 and nothing is missing.

## 6. From the resonant system to (NLS)

Let φ(y) = φ(0)+λy^2+Σ_{k≥3}φ_ky^k for |y| < ϱ. Fix 0 < r_1 ≤ 1 with r_1^2 < ϱ and put C_φ = Σ_{k≥3}|φ_k|r_1^{2k-6} < ∞. For ||u|| ≤ r_1 the function φ(|u|^2) is defined, and || Σ_{k≥3}φ_k|u|^{2k}u || ≤ C_φ||u||^7. Put u_n(t) = e^{-i(n^2+φ(0))t}v_n(t). Then (NLS) becomes
   i v_n' = 𝒩(t,v)_n + 𝓡(t,v)_n,   𝒩(t,v)_n = λ Σ_{n_1+n_2+n_3-m_1-m_2=n} e^{iΩt} v_{n_1}v_{n_2}v_{n_3}\bar v_{m_1}\bar v_{m_2},     (6.1)
   Ω = n^2-n_1^2-n_2^2-n_3^2+m_1^2+m_2^2 ∈ Z,   ||𝒩(t,v)|| ≤ |λ| ||v||^5,   ||𝓡(t,v)|| ≤ C_φ||v||^7   (||v|| ≤ r_1).
(φ(0) disappears by gauge invariance.) The right side of (6.1) is continuous in t for fixed v ∈ ℓ^1 (dominated convergence) and Lipschitz in v on {||v|| ≤ r_1}, uniformly in t. So a function u ∈ C([0,T];ℓ^1), ||u|| ≤ r_1, solves Duhamel's formula for (NLS) iff v ∈ C^1([0,T];ℓ^1) solves (6.1); by Picard's theorem solutions with ||v(0)|| < r_1 exist locally, are unique, and can be continued as long as ||v|| stays below some r' < r_1.
Let 𝒩 = 𝒩_0+𝒩_1, where 𝒩_0 contains the terms with Ω = 0; this is (5.1). In 𝒩_1 we have |Ω| ≥ 1.

PROPOSITION 4. Let J ≥ 100, J^2η^2 ≤ 1/100. There are a_1 > 0 and C_1, which depend only on φ and J, such that for every Λ with (a),(b),(c) of Proposition 2 (same J), R as in Section 5, and 0 < a ≤ a_1, the solution of (NLS) with u_n(0) = aR_n(0) (n ∈ Z) exists on [0,T_*a^{-4}], and
   Σ_n |v_n(t)-aR_n(a^4t)| ≤ C_1a^3   for 0 ≤ t ≤ T_*a^{-4}.
In particular a_1 and C_1 do not depend on the size of the frequencies in Λ.

Proof. r(t) := aR(a^4t) solves i r' = 𝒩_0(r) (𝒩_0 is homogeneous of degree 5), r(0) = v(0), ||r|| ≤ Γ_0a with Γ_0 := 10J (Prop. 3). Let 2Γ_0a_1 < r_1 (≤ 1). Let t_0 ≤ T_*a^{-4} be such that v exists on [0,t_0] and ||v|| ≤ 2Γ_0a there. For t ≤ t_0 and d = v-r,
   d(t) = -i∫_0^t(𝒩_0(v)-𝒩_0(r))ds - i∫_0^t𝒩_1(s,v(s))ds - i∫_0^t𝓡(s,v(s))ds.
 * ||𝒩_0(v)-𝒩_0(r)|| ≤ 5|λ|(2Γ_0a)^4||d||.
 * ||∫_0^t𝓡|| ≤ T_*a^{-4}C_φ(2Γ_0a)^7 = c_1a^3.
 * With Φ(s) = v_{n_1}v_{n_2}v_{n_3}\bar v_{m_1}\bar v_{m_2}, integration by parts gives ∫_0^te^{iΩs}Φ ds = [e^{iΩs}Φ/(iΩ)]_0^t - ∫_0^te^{iΩs}Φ'/(iΩ) ds. Since |Ω| ≥ 1, the sum over all (n_1,n_2,n_3,m_1,m_2) with Ω ≠ 0 of the absolute values of the right sides is at most 2(2Γ_0a)^5 + t·5(2Γ_0a)^4 sup||v'||, and ||v'|| ≤ (|λ|+C_φ)(2Γ_0a)^5. (v ∈ C^1([0,t_0];ℓ^1), so all sums converge absolutely.) With t ≤ T_*a^{-4}: ||∫_0^t𝒩_1|| ≤ |λ|[2(2Γ_0a)^5+5(|λ|+C_φ)T_*a^{-4}(2Γ_0a)^9] ≤ c_2a^5.
So ||d(t)|| ≤ (c_1+c_2)a^3+80|λ|Γ_0^4a^4∫_0^t||d||ds, and Gronwall gives ||d(t)|| ≤ C_1a^3 on [0,t_0] with C_1 = (c_1+c_2)exp(80|λ|Γ_0^4T_*). All constants depend only on φ and J. If moreover C_1a_1^2 ≤ Γ_0/2, then ||v|| ≤ (3/2)Γ_0a on [0,t_0]; so the set of admissible t_0 is open and closed in [0,T_*a^{-4}], and t_0 = T_*a^{-4} is admissible. ∎

## 7. End of the proof

(7.1) Choice of the parameters. Let σ > 3 and A > 1 be given. In this order choose:
 1. μ := (50/σ) log(2^{(σ+3)/2}A) > 0, so that (1/2)e^{σμ/50} = 2^{(σ+1)/2}A.
 2. J ≥ max(100,2μ) so large that η defined by η^2 := 3(20μe^{4μ})^σ J^{1-σ} satisfies J^2η^2 = 3(20μe^{4μ})^σJ^{3-σ} ≤ 1/100. THIS IS WHERE σ > 3 IS USED.
 3. Λ from Proposition 2 with these μ, J, and with N_0 so large that h^2e^{4μ}N_0^2 ≥ 1 (h^2 = 2μ/J).
 4. ν ∈ {1,2} (and ϖ = ±1 if ν = 2); R and T_* as in Section 5.
 5. a_0 := min(a_1,a_2), with a_1 from Proposition 4 and a_2 from (7.5) below.
Λ is chosen once and for all as a function of σ and A. Then T_*, a_0 and Λ depend only on φ, σ, A (and on ν, ϖ; take the worst of the three cases).
Let N ≥ 1 be an integer and 0 < a ≤ a_0. By the last sentence of Prop. 2 the set NΛ has the properties (a),(b),(c), so Prop. 3 and 4 apply to it, with the same constants. Let u be the solution of (NLS) belonging to NΛ and a, that is
   u_0 = a[ Σ_{r=1}^J (e^{iNα_rx}+e^{iNβ_rx}+e^{iNg_rx}) + ηe^{iNM_0x} ]                         (ν = 1),
   u_0(x) = [this sum](x) + ϖ[this sum](-x)                                                      (ν = 2);
it exists on [0,T], T := T_*a^{-4}. For ν = 2 u_0 is odd (ϖ = -1) or even (ϖ = 1), and so is u(t), by uniqueness.

(7.2) The norm of u_0. For the low modes n ∈ {α_r,β_r,g_r}, by (d) and choice 3, 1+N^2n^2 ≤ N^2(1+n^2) ≤ N^2(1+9h^2e^{4μ}M_0^2) ≤ 10N^2h^2e^{4μ}M_0^2 = (20μe^{4μ}/J)N^2M_0^2. And 1+N^2M_0^2 ≤ 2N^2M_0^2. So
   ||u_0||_{H^σ}^2 ≤ νa^2(NM_0)^{2σ}[3J(20μe^{4μ}/J)^σ + 2^ση^2] = νa^2(NM_0)^{2σ}η^2(1+2^σ) ≤ 2^{σ+1}νa^2(NM_0)^{2σ}η^2.          (7.3)
So the low modes and the high mode have contributions of comparable size; that is the choice of η.

(7.4) The norm of u(T). |u_n(T)| = |v_n(T)|; only the modes ±NM_r are used. By Prop. 4 at t = T, the triangle inequality in a weighted ℓ^2, and M_r ≤ M_J ≤ 2e^{2μ}M_0,
   ||u(T)||_{H^σ} ≥ ν^{1/2}N^σ[ a(Σ_rM_r^{2σ}|R_{M_r}(T_*)|^2)^{1/2} - (2e^{2μ}M_0)^σC_1a^3 ].
[Here R_{M_r} denotes the value of the resonant solution at the mode NM_r of NΛ.] By (d), Jensen's inequality for the convex function x -> e^{2σμx/J} and the probabilities |R_{M_r}(T_*)|^2/η^2, and Prop. 3,
   Σ_rM_r^{2σ}|R_{M_r}(T_*)|^2 ≥ M_0^{2σ}η^2 Σ_r e^{2σμr/J}|R_{M_r}(T_*)|^2/η^2 ≥ M_0^{2σ}η^2e^{2σμX/J} ≥ M_0^{2σ}η^2e^{2σμ/50}.
Let a_2 > 0 be defined by
   (2e^{2μ})^σC_1a_2^2 = (1/2)ηe^{σμ/50}.                                                        (7.5)
Then for 0 < a ≤ a_0, by choice 1 and (7.3),
   ||u(T)||_{H^σ} ≥ (1/2)ν^{1/2}a(NM_0)^σηe^{σμ/50} = 2^{(σ+1)/2}A·ν^{1/2}a(NM_0)^ση ≥ A||u_0||_{H^σ}.                 (7.6)
This holds for all 0 < a ≤ a_0 and all integers N ≥ 1, with a_0 independent of N, and T = T_*a^{-4}.
Let D_N := ||u_0||_{H^σ}/a; it does not depend on a, and D_N ≥ η(NM_0)^σ -> ∞ as N -> ∞.

(7.7) Proof of (ii). Take N = 1, ε_0 := a_0D_1, and for 0 < ε < ε_0 take a := ε/D_1 < a_0. Then ||u_0||_{H^σ} = ε, T = T_*D_1^4ε^{-4} = Cε^{-4} with C := T_*D_1^4, and ||u(T)||_{H^σ} ≥ Aε. C and ε_0 depend only on φ, σ, A.

(7.8) Proof of (i). Given 0 < δ ≤ 1 ≤ K let A := max(2,K/δ). Fix the parameters for this A, choose N so large that a := δ/D_N ≤ a_0. Then ||u_0||_{H^σ} = δ and ||u(T)||_{H^σ} ≥ Aδ ≥ K.

(7.9) Proof of (iii). Take ν = 2 with ϖ = -1 (odd) or ϖ = 1 (even) in (7.7) and (7.8). ∎

## 8. Hostile reading

1. Closedness under all resonances of degree six. Property (c) is proved for ALL 5-tuples from Λ_± with repetitions, also for those with two to five high modes and for those which mix Λ and -Λ. There are near misses: for example M_r+2α_r-M_{r-1}-g_r =: x_6 satisfies x_6^2-(M_r^2+2α_r^2-M_{r-1}^2-g_r^2) = 6f^3/(m'+f-g), which tends to 0 for m → ∞; so a leading-order argument alone would not be enough, and Lemma 1 (case (b2)) uses the exact formula. In the integer set the defect Ω of a near miss is a nonzero integer, so |Ω| ≥ 1; and Λ is fixed before a → 0.
2. Phases of the low modes. Each low mode rotates (in the time a^4t) with the large speed ~ J^2, but all low modes start with the same amplitude, a link contains two of them on each side, and the common part 6S^2-3S_2 of ω cancels in Ω_r. What remains is the detuning (5.5), of size Jη^2. I do not need that the phases of Y_r stay close to 0 summed over the chain: a Duhamel comparison with the free particle would cost J·(Jη^2)·J = J^3η^2, i.e. σ > 4. In the virial identity the detuning enters only through 12λη^{-2}ΣRe(Ω_rz_r) = O(λ^2Jη^2), and its time integral over T_* ~ J/|λ| is O(|λ|J^2η^2). This gives σ > 3.
3. Back reaction. (5.3) is exact and holds for all times: a low mode changes its action by at most 2η^2. No smallness is lost by summation over time.
4. (NLS) versus resonant system. All estimates are in ℓ^1, where the multilinear terms have norm ≤ |λ|·Π||·|| independently of the frequencies; the only property of the frequencies that is used is |Ω| ≥ 1. a_1, C_1 depend only on φ and J. So N may be chosen after a_0; this is needed in (i).
5. Order of the choices: (σ,A) → μ → J → η → Λ → (R,T_*) → a_0 → [(ii): N = 1, a = ε/D_1; (i): N large, a = δ/D_N]. There is no circle: η is a function of μ,J,σ; T_* of J,λ; the constants C_1,a_1 of φ,J; a_2 of these and η,σ,μ; D_N of Λ,η,σ,ν,N.
6. H^σ norm of the low modes. There are 3J of them (times ν), each of size ≤ 3he^{2μ}M_0 ~ J^{-1/2}M_0; their total contribution to ||u_0||^2 is ≤ νa^2(NM_0)^{2σ}η^2, by the definition of η. At time T only the high modes are used (lower bound), so growth of anything else can only help.
7. Jensen. The probabilities |b_r(T_*)|^2/η^2 have sum exactly 1 by mass conservation of the high modes (B_0 = η^2).
8. Smallness and existence. ||u(t)|| ≤ 2Γ_0a < r_1 on [0,T], so φ(|u|^2) is defined. φ(0) ≠ 0 is allowed (gauge). Only λ real, ≠ 0 is used; its sign is irrelevant.
9. In (ii) ||u_0||_{H^σ} = ε exactly and T = Cε^{-4} exactly; in (i) ||u_0||_{H^σ} = δ, T = T_*(D_N/δ)^4 < ∞.
10. σ ≤ 3 is not treated: there J^2η^2 = 3(20μe^{4μ})^σJ^{3-σ} is not small, and this argument stops (I do not claim that the theorem fails there).

## 9. Computer checks (not part of the proof)

* Lemma 1: exact enumeration of all 5-tuples from 𝓛 at random rational parameters: J = 2,3,4 and J = 5 (42 elements, 3 seeds): only trivial solutions and exactly the expected chain solutions; also for a rational point near ξ* (J = 4, μ = 1.5), where (d) was checked too. (With very small parameters, one accidental solution was seen for J = 5; it disappears for other parameters, as it must.) The exact factorizations of the near misses in Step 3 were confirmed with a computer algebra system.
* (5.2): compared with brute-force summation of (5.1) for J = 2, ν = 1 and ν = 2 (odd): relative error 1e-14. (5.4), (5.5): random test, error 1e-12.
* Prop. 3 at the threshold J = 100, Jη = 0.1: X(T_*) = 8.2 ≥ 2 = J/50, X'(T_*) = 10.19 against 72λ^2∫|b_0|^2/η^2 = 10.15, for λ = ±1.
* Direct simulation of i u_t+u_xx = |u|^4u with a = 0.12, η = 0.1: (M_0,M_1,M_2; g_1,α_1,β_1; g_2,α_2,β_2) = (1,3,23; -11,-15,-5; -12,-22,18), ν = 1: at a^4t = 0.367 the mode 23 has |u_{23}|^2/(ηa)^2 = 0.957 (resonant system: 0.981); |p_r|^2, |q_r|^2, |w_r|^2 follow (5.3) (0.990, 0.990, 1.020). Odd case (M_0,M_1; g,α,β) = (12,21; 14,17,20): at a^4t = 0.2475 |u_{21}|^2/(ηa)^2 = 0.987 (resonant system: 0.990).

## 10. Verdict

(i)   RECONSTRUCTED (complete proof, for all σ > 3).
(ii)  RECONSTRUCTED (complete proof, for all σ > 3, T = Cε^{-4}).
(iii) RECONSTRUCTED (odd and even data, in (i) and in (ii)).
The statement is true. Nothing is missing. No use was made of the repository, of the web, or of git. The hint (the chain of resonances, equal low amplitudes, tiny high amplitudes) was used; the choice of the parametrisation (2.1), the genericity argument (Lemma 1, Prop. 2), the exact conservation laws (5.3), the virial identity (5.6) and Jensen's inequality are my own way to carry it out.

(END OF BLIND.md. Remark outside the file: pip was used once to install sympy/scipy for the checks in Section 9; nothing was looked up. I have about 4 hours of the budget left; if you want a specific step expanded or a comparison with the other proof, send me the question.)
