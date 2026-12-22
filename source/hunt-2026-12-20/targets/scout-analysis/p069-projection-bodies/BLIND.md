<!-- Blind reconstruction for P069, first part. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-0120f71e-ed6f-5f4f-a532-ed20c74a1d17) that saw only
the statement, not our proof; final message of 09:52 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statement copied word for word on Tue Dec 22 09:36:30 AM UTC 2026 (output of `date -u`).

## 0. The statement (word for word)

THE STATEMENT

Notation. "Body" = compact convex subset of R^n with interior points; "symmetric" = symmetric about 0; |.| = volume. For a body K in R^n, n >= 2, let Pi K be the projection body: the symmetric body with support function h_{Pi K}(u) = |K | u^perp| (the (n-1)-dimensional volume of the orthogonal projection of K onto the hyperplane u^perp) for unit vectors u, that is, h_{Pi K}(u) = (1/2) int |<u,x>| dS_K(x), where S_K is the surface area measure of K. Pi^k is the k-fold iterate of Pi. Normed spaces are real and finite dimensional; B_X is the unit ball of X. Because Pi(TK) = |det T| T^{-t} Pi K for T in GL(n), the isometry class of the space with unit ball Pi(B_X) depends only on the isometry class of X. l_2^2 (+)_inf l_inf^{n-2} is the l_infinity-sum of the Euclidean plane and n-2 lines; for n = 3 its unit ball is the cylinder (disc) x [-1,1].

Theorem. Let n >= 3. There are n-dimensional normed spaces X_k, k an integer (positive, zero or negative), no two of them isometric, such that
(a) for every integer k the space X_{k+1} is isometric to the space whose unit ball is Pi(B_{X_k});
(b) X_k -> l_2^2 (+)_inf l_inf^{n-2} in the Banach-Mazur distance as k -> -infinity.
Consequently, for every k and every m >= 1 there is a body K with B_{X_k} = Pi^m(K), but for no i >= 1 is Pi^i(B_{X_k}) a linear image of B_{X_k}.

## 1. Answer

**The Theorem is TRUE as stated, for every n ≥ 3, together with both consequences.** A complete proof follows. No step rests on a numerical computation.

Plan.

- (A) n = 3, bodies of revolution: Pi becomes an explicit quadratic map F on a compact set W of measures on a quarter circle; the cylinder is a fixed point (Sections 3, 4).
- (B) There is a weakly continuous function q ≥ 0 on W that vanishes only at the cylinder and satisfies q(F(M)) ≥ (2q(M) − q(M)²)/√π. Since 2/√π = 1.128... > 1, the cylinder repels at a uniform rate (Section 5).
- (C) Compactness then gives a two-sided orbit that comes out of the cylinder (Sections 6, 7).
- (D) Multiplying by a cube gives all n ≥ 3 (Section 8).
- (E) Pi is injective on linear classes of symmetric bodies (Aleksandrov). A repetition X_i ≅ X_j would therefore propagate to −∞ and force X_0 to be the cylinder space, which it is not (Sections 9, 10).

## 2. Conventions and textbook facts

⟨·,·⟩ is the scalar product, e_1, ..., e_n the standard basis. A *1-homogeneous* function is a continuous g with g(tx) = t g(x) for t ≥ 0; restriction to the sphere identifies the 1-homogeneous functions on R^n with C(S^{n-1}). avg_φ means (1/2π)∫_0^{2π} ... dφ. δ_x is the unit mass at x. A measure is carried by a Borel set if the complement of the set has measure 0. For sets K, L in R^n write K ~ L if K = TL for some T in GL(n). Normed spaces X, Y are isometric (X ≅ Y) iff B_X ~ B_Y (surjective isometries are affine by Mazur–Ulam, so it does not matter whether "isometric" is meant linearly). d(X,Y) = inf ‖T‖ ‖T^{-1}‖ is the Banach–Mazur distance; X_k → X means d(X_k,X) → 1.

(2.0) If (1−ε)L ⊂ K ⊂ L, 0 ≤ ε < 1, then the spaces with unit balls K, L have distance ≤ 1/(1−ε). If d(X,Y) = 1 then X ≅ Y: take T_l: X → Y with ‖T_l‖ = 1, ‖T_l^{-1}‖ → 1; a limit point T satisfies ‖Tx‖ ≤ ‖x‖, and ‖x‖ ≤ ‖T_l^{-1}‖ ‖T_l x‖ gives ‖x‖ ≤ ‖Tx‖.

Textbook facts used (theorem numbers are quoted from memory):

- **(T1)** For a polytope P, S_P = Σ_F |F| δ_{u_F} (sum over the facets F, u_F the outer unit normal, |F| the (n−1)-volume). If bodies K_j converge to a body K in the Hausdorff metric, then S_{K_j} → S_K weakly, i.e. ∫g dS_{K_j} → ∫g dS_K for every continuous g on S^{n-1}; also |K_j| → |K|. Every body is a Hausdorff limit of polytopes that are bodies. (Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed., Sections 1.8 and 4.2.)
- **(T2)** Aleksandrov's projection theorem: if K, L are symmetric bodies in R^n, n ≥ 2, and |K|u^⊥| = |L|u^⊥| for all unit vectors u (that is, Pi K = Pi L), then K = L. (Gardner, *Geometric Tomography*, Thm 3.3.6. It combines two facts: an even signed measure ρ on S^{n-1} with ∫|⟨u,x⟩| dρ(x) = 0 for all u is 0; bodies with the same surface area measure are translates of each other.)
- **(T3)** The nearest-point map onto a closed convex subset of a Euclidean space is 1-Lipschitz.
- **(T4)** Riesz representation theorem, and weak compactness and metrizability of {M ≥ 0 : M(Γ) ≤ c} for a compact metric space Γ. ("Weak" always means: tested with C(Γ).)

Consequences.

(2.1) *For T in GL(n), a body K and a 1-homogeneous g: ∫g dS_{TK} = |det T| ∫g(T^{-t}u) dS_K(u).* By (T1) it suffices to take a polytope K. If F is a facet with outer unit normal u and ⟨u,·⟩ = c on F, then TF is a facet of TK with outer unit normal T^{-t}u/|T^{-t}u|. For a point x off the plane of F the pyramid over F with apex x has height |c − ⟨u,x⟩|, its image has height |c − ⟨u,x⟩|/|T^{-t}u|, and the volumes differ by the factor |det T|. So |TF| = |det T| |T^{-t}u| |F|, which is the claim.

(2.2) *Put φ(T) = |det T| T^{-t}. Then Pi(TK) = φ(T) Pi K, φ(ST) = φ(S)φ(T), and φ maps GL(n) onto GL(n) for n ≥ 2.* The first formula is given in the statement (it is (2.1) with g = ½|⟨x,·⟩|). Onto: given A put c = |det A|^{1/(n−1)} and T = cA^{-t}; then φ(T) = c^n |det A|^{-1} c^{-1} A = A.

(2.3) *If K, L are symmetric bodies in R^n, n ≥ 2, and Pi K ~ Pi L, then K ~ L.* Let Pi K = A Pi L and φ(T) = A. Then Pi(TL) = φ(T) Pi L = Pi K, and TL is symmetric, so K = TL by (T2).

## 3. The surface area measure of a zonoid in R³

**Lemma 1.** Let μ be a finite even Borel measure on S² such that h_μ(u) := ½∫|⟨u,v⟩| dμ(v) > 0 for all u ≠ 0, and let Z_μ be the symmetric body with support function h_μ. Then for every 1-homogeneous f on R³

```
∫ f dS_{Z_μ} = ∫∫ f(v × w) dμ(v) dμ(w).
```

*Proof.* h_μ is convex, 1-homogeneous, even and positive off 0, so Z_μ exists and has 0 in its interior.

(i) *Finite support.* Let μ = Σ_i c_i(δ_{v_i} + δ_{−v_i}), c_i > 0, the unit vectors v_1, ..., v_N pairwise non-parallel. Put a_i = c_i v_i. Then h_μ(u) = Σ_i |⟨u,a_i⟩|, i.e. Z_μ = Σ_i [−a_i, a_i]. For a unit vector ν let I(ν) = {i : ⟨a_i,ν⟩ = 0}. The face of Z_μ with outer normal ν (the sum of the faces of the summands in the direction ν) is a translate of P_ν = Σ_{i∈I(ν)} [−a_i,a_i], and

```
area(P_ν) = 4 Σ |a_i × a_j|,  sum over i < j with i, j in I(ν).        (1)
```

(1) follows by induction on the number of segments: adding [−a,a] to a compact convex set P in a plane lengthens the intersection of P with every line parallel to a that meets P by 2|a|, and lines parallel to a that miss P also miss P + [−a,a]. So the area grows by 2|a| times the width of P in the direction η ⟂ a, |η| = 1. For P = Σ_i [−a_i,a_i] this width is 2Σ_i |⟨a_i,η⟩|, and |a| |⟨a_i,η⟩| = |a_i × a|.

For i < j both i, j lie in I(ν) iff ν = ±ν_ij, ν_ij = (a_i × a_j)/|a_i × a_j|. Hence by (T1) S_{Z_μ} = Σ_ν area(P_ν) δ_ν = 4 Σ_{i<j} |a_i × a_j| (δ_{ν_ij} + δ_{−ν_ij}), and

```
∫ f dS_{Z_μ} = 4 Σ_{i<j} [ f(a_i × a_j) + f(−a_i × a_j) ].
```

On the other side ∫∫ f(v×w) dμ dμ = Σ_{i,j} [2f(a_i × a_j) + 2f(−a_i × a_j)]. The terms with i = j vanish, (i,j) and (j,i) contribute equally, so this is the same number.

(ii) *General μ.* For N ≥ 1 let (E_l) be a finite Borel partition of S² into sets of diameter < 1/N, x_l ∈ E_l, μ_N = Σ_l μ(E_l)·½(δ_{x_l} + δ_{−x_l}). As μ is even, ∫g dμ = ∫½(g(x)+g(−x)) dμ(x) for continuous g, so ∫g dμ_N → ∫g dμ. The functions h_{μ_N} have Lipschitz constant ≤ μ(S²)/2 and converge pointwise, hence uniformly on S², to h_μ. So h_{μ_N} > 0 off 0 for large N and Z_{μ_N} → Z_μ in the Hausdorff metric. By (T1) ∫f dS_{Z_{μ_N}} → ∫f dS_{Z_μ}. Since f(v×w) is continuous on S²×S² and μ_N⊗μ_N → μ⊗μ weakly, the double integrals converge too. Part (i) applies to μ_N (join parallel atoms). ∎

## 4. Bodies of revolution: Pi as a map F on a compact set W

Let Γ = {(r,z) : r, z ≥ 0, r² + z² = 1}. C(Γ) is identified with the 1-homogeneous functions g(r,z) on the quadrant r, z ≥ 0. For a continuous f on R³ let

```
(Af)(r,z) = average of f(r cos θ, r sin θ, εz) over θ in [0,2π) and ε = ±1.
```

For a finite Borel measure M on Γ let μ_M be the measure on S² with ∫f dμ_M = ∫_Γ Af dM. It is even (θ → θ+π, ε → −ε) and invariant under rotations about the e_3-axis. Put

```
h_M(u) := ½∫|⟨u,v⟩| dμ_M(v) = ∫_Γ g_u dM,      g_u := A(½|⟨u,·⟩|).
```

If ∫r dM > 0 and ∫z dM > 0, then h_M(u) > 0 for u ≠ 0: otherwise ⟨u,v⟩ = 0 for μ_M-almost all v, so 0 = ∫⟨u,v⟩² dμ_M(v) = ½(u_1²+u_2²)∫r² dM + u_3² ∫z² dM, where both integrals are positive. In this case let **Z_M** be the symmetric body with support function h_M (so Z_M = Z_{μ_M} in Lemma 1).

**(4.1) Scaling.** Let ∫r dM > 0, ∫z dM > 0. For λ, κ > 0 let M^{λ,κ} be the measure on Γ with ∫g dM^{λ,κ} = ∫g(λr, κz) dM(r,z) for all 1-homogeneous g (Riesz). With D = diag(λ,λ,κ) we have g_u(λr,κz) = g_{Du}(r,z), so h_{M^{λ,κ}}(u) = h_M(Du), that is, Z_{M^{λ,κ}} = D Z_M ~ Z_M.

**(4.2) The set W.** W := {M ≥ 0 on Γ : ∫r dM = ∫z dM = 1}. On Γ we have r + z ≥ 1, so M(Γ) ≤ 2 for M in W. W is convex, weakly closed (r and z are continuous on Γ), hence compact and metrizable.

**(4.3) The raw map.** For M in W let F0(M) be the measure on Γ with

```
∫ g dF0(M) = ∫_Γ ∫_Γ avg_φ g( |r z' − r' z e^{iφ}| , r r' |sin φ| ) dM(r,z) dM(r',z')
```

for 1-homogeneous g. *Claim: S_{Z_M} = μ_{F0(M)}, and therefore Pi Z_M = Z_{F0(M)}.*

*Proof.* Let f be 1-homogeneous on R³. By Lemma 1, ∫f dS_{Z_M} = ∫∫ f(v×w) dμ_M dμ_M is the integral over dM(r,z) dM(r',z') of the average of f(v×w) over θ, θ', ε, ε', where v = (r cos θ, r sin θ, εz), w = (r' cos θ', r' sin θ', ε'z'). Compute, with the horizontal plane identified with C:

```
(v×w)_1 + i (v×w)_2 = −i ( ε' r z' e^{iθ} − ε r' z e^{iθ'} ),     (v×w)_3 = r r' sin(θ' − θ).
```

Put θ' = θ + ψ and fix ψ, ε, ε'. Then v×w is the rotation by θ of a vector with horizontal length |r z' − εε' r' z e^{iψ}| and height r r' sin ψ; averaging over θ averages f over that horizontal circle. Replacing ψ by −ψ keeps the length and changes the sign of the height. So the average over θ and ψ is avg_ψ (Af)(|r z' − εε' r' z e^{iψ}|, r r'|sin ψ|). If εε' = −1, substitute ψ = φ + π; if εε' = 1, put ψ = φ. In all four cases the result is avg_φ (Af)(|r z' − r' z e^{iφ}|, r r'|sin φ|). Hence ∫f dS_{Z_M} = ∫_Γ Af dF0(M) = ∫f dμ_{F0(M)}. Finally h_{Pi Z_M}(u) = ½∫|⟨u,x⟩| dS_{Z_M}(x) = ½∫|⟨u,x⟩| dμ_{F0(M)}(x) = h_{F0(M)}(u). (F0(M) has positive r- and z-integrals by (4.4).) ∎

**(4.4) Two integrals.** Let α' = ∫z dF0(M), β' = ∫r dF0(M), M in W. Then

```
α' = (2/π) (∫ r dM)² = 2/π,        1 ≤ β' ≤ 2,
```

because avg_φ |sin φ| = 2/π, and r z' = |avg_φ (r z' − r' z e^{iφ})| ≤ avg_φ |r z' − r' z e^{iφ}| ≤ r z' + r' z.

**(4.5) The normalised map.** F(M) := F0(M)^{1/β', π/2}. Then F(M) is in W, and by (4.1), (4.3)

```
Z_{F(M)} = diag(1/β', 1/β', π/2) Pi Z_M,   in particular   Z_{F(M)} ~ Pi Z_M.        (2)
```

*F: W → W is continuous.* Let M_l → M in W. For fixed g the inner average in (4.3) is a continuous function on Γ×Γ and M_l⊗M_l → M⊗M weakly (finite sums Σ a_i(x)b_i(y) are uniformly dense in C(Γ×Γ), the masses are ≤ 4). So F0(M_l) → F0(M) weakly and β'_l → β'. The masses of F0(M_l) are ≤ ∫(r+z) dF0(M_l) ≤ 2 + 2/π, and g(r/β'_l, πz/2) → g(r/β', πz/2) uniformly on Γ. So F(M_l) → F(M).

**(4.6) The cylinder.** Let M_cyl = δ_{(1,0)} + δ_{(0,1)}, an element of W. Since g_u(1,0) = ½ avg_θ |u_1 cos θ + u_2 sin θ| = |u_h|/π with u_h = (u_1,u_2), and g_u(0,1) = |u_3|/2, we get h_cyl(u) := h_{M_cyl}(u) = |u_h|/π + |u_3|/2, i.e.

```
Z_cyl := Z_{M_cyl} = {x : (x_1² + x_2²)^{1/2} ≤ 1/π, |x_3| ≤ 1/2}.
```

From (4.3): F0(M_cyl) = 2δ_{(1,0)} + (2/π)δ_{(0,1)} [the pair (1,0),(1,0) gives the vector (0,|sin φ|), the pair (1,0),(0,1), counted twice, gives (1,0), the pair (0,1),(0,1) gives 0]. So F(M_cyl) = M_cyl.

## 5. The key inequality

For M in W put

```
q(M) := ∫_Γ min(r, z/√π) dM(r,z).
```

q is weakly continuous on W, 0 ≤ q(M) ≤ ∫r dM = 1, and q(M) = 0 iff M = M_cyl (min(r,z/√π) > 0 on Γ except at (1,0), (0,1); a measure in W carried by these two points is M_cyl).

**Lemma 2.** For a, b in [0,1]:  avg_φ min(|sin φ|, |a − b e^{iφ}|) ≥ (2/π)(1 − (1−a)(1−b)).

*Proof.* Write a = cos A, b = cos B, A, B in [0,π/2], s = (A+B)/2 in [0,π/2], t = (A−B)/2. By φ → −φ the average equals (1/π)∫_0^π min(sin φ, D(φ)) dφ, where D(φ) = |a − b e^{iφ}| = (a² + b² − 2ab cos φ)^{1/2}.

(i) sin²φ − D(φ)² = (1−a²)(1−b²) − (cos φ − ab)² = (sin A sin B)² − (cos φ − cos A cos B)². So for φ in [0,π]: D(φ) < sin φ iff cos(A+B) < cos φ < cos(A−B) iff φ lies in J := (|A−B|, A+B), an interval contained in [0,π].

(ii) *For 0 ≤ φ ≤ A+B: D(φ) ≥ 2 cos s sin(φ/2).* Indeed D² = (a+b)² sin²(φ/2) + (a−b)² cos²(φ/2), a+b = 2 cos s cos t, a−b = −2 sin s sin t, so

```
D² − 4 cos²s sin²(φ/2) = 4 sin²t [ sin²s cos²(φ/2) − cos²s sin²(φ/2) ]
                       = 4 sin²t sin(s+φ/2) sin(s−φ/2) ≥ 0,    as 0 ≤ φ/2 ≤ s ≤ π/2.
```

(iii) Hence

```
∫_0^π min(sin φ, D) dφ = ∫_0^π sin φ dφ − ∫_J sin φ dφ + ∫_J D dφ
                       ≥ 2 − [cos(A−B) − cos(A+B)] + 4 cos s [cos t − cos s]
                       = 2 − 2 sin A sin B + 8 cos s sin(A/2) sin(B/2).
```

With x = sin(A/2) sin(B/2), y = cos(A/2) cos(B/2) we have sin A sin B = 4xy and cos s = y − x, so the last line is 2 − 8xy + 8(y−x)x = 2 − 8x² = 2 − 2(1−cos A)(1−cos B) = 2 − 2(1−a)(1−b). Divide by π. ∎

**Proposition 3.** For every M in W:  q(F(M)) ≥ (2q(M) − q(M)²)/√π.

*Proof.* By definition of F, by (4.3) with g = min(r/β', (π/2)z/√π) = min(r/β', (√π/2) z), and by β' ≤ 2,

```
q(F(M)) = ∫∫ avg_φ min( |r z' − r' z e^{iφ}|/β' , (√π/2) r r'|sin φ| ) dM dM
        ≥ ½ ∫∫ avg_φ min( |r z' − r' z e^{iφ}| , √π r r'|sin φ| ) dM dM.
```

Let r, r' > 0 and τ = z/(√π r), τ' = z'/(√π r'), σ = min(1,τ), σ' = min(1,τ'). Then |r z' − r' z e^{iφ}| = √π r r' |τ' − τ e^{iφ}|. The nearest-point map of C onto the closed unit disc sends τ' to σ' and τe^{iφ} to σe^{iφ}, so |τ' − τe^{iφ}| ≥ |σ' − σe^{iφ}| by (T3). By Lemma 2 the inner average is at least √π r r' (2/π)(1 − (1−σ)(1−σ')). Dropping the nonnegative contribution of {r r' = 0}:

```
q(F(M)) ≥ (1/√π) ∫∫_{r,r'>0} r r' [1 − (1−σ)(1−σ')] dM dM
        = (1/√π) [ (∫_{r>0} r dM)² − (∫_{r>0} r(1−σ) dM)² ] = (1/√π) [ 1 − (1−q(M))² ],
```

because ∫_{r>0} r dM = 1 and rσ = min(r, z/√π), so ∫_{r>0} rσ dM = q(M). ∎

**(5.1)** If q(M) ≤ 1/10 then q(F(M)) ≥ (2/√π)(1 − 1/20) q(M) ≥ 1.07 q(M), since (1.9)²/π = 3.61/π > 1.149 > 1.1449 = 1.07².

## 6. A two-sided orbit of F that comes out of M_cyl

**Proposition 4.** There are M_k in W, k in Z, with F(M_k) = M_{k+1} for all k in Z, q(M_0) ≥ 1/10, and q(M_k) ≤ 1.07^k for all k ≤ 0.

*Proof.* Let M^♯ be the element of W with ∫g dM^♯ = g(1,1), and M^(j) = (1−1/j)M_cyl + (1/j)M^♯ in W, j ≥ 1. Then M^(j) → M_cyl and q(M^(j)) = 1/(j√π) > 0.

*Exit times.* There is N ≥ 0 with q(F^N(M^(j))) > 1/10: otherwise q(F^N(M^(j))) ≥ 1.07^N q(M^(j)) for all N by (5.1), which contradicts q ≤ 1. Let N_j be the smallest such N. *N_j → ∞:* for fixed N, continuity and F(M_cyl) = M_cyl give F^i(M^(j)) → M_cyl for 0 ≤ i ≤ N, so q(F^i(M^(j))) → 0 for these i, and N_j > N for large j.

*Limit.* For −N_j ≤ k ≤ 0 put M^(j)_k = F^{N_j+k}(M^(j)). By compactness of W and a diagonal argument there is a subsequence along which M^(j)_k → M_k in W for every k ≤ 0. By continuity F(M_k) = M_{k+1} for k < 0. By minimality of N_j, q(M^(j)_k) ≤ 1/10 for −N_j ≤ k < 0, so q(M_k) ≤ 1/10 for k < 0; and q(M_0) = lim q(M^(j)_0) ≥ 1/10. For k > 0 put M_k = F^k(M_0). Then F(M_k) = M_{k+1} for all integers k. For k < 0, (5.1) gives q(M_{k+1}) ≥ 1.07 q(M_k), hence 1 ≥ q(M_0) ≥ 1.07^{|k|} q(M_k). ∎

(It matters that q is weakly continuous. The masses of M at the single points (1,0) and (0,1) are not weakly continuous, and an exit criterion that uses them could give a trivial limit orbit.)

## 7. Distance to the cylinder

**Lemma 5.** If M is in W and ρ := π^{3/2} q(M) < 1, then (1−ρ) Z_cyl ⊂ Z_M ⊂ Z_cyl.

*Proof.* Let |u| = 1. g_u(r,z) is the average of |x+y| over θ and the sign ±, where x = ½r(u_1 cos θ + u_2 sin θ) and y = ±½zu_3. From |x| + |y| − 2min(|x|,|y|) ≤ |x+y| ≤ |x|+|y| and avg min(|x|,|y|) ≤ min(avg|x|, avg|y|), with avg|x| = r|u_h|/π, avg|y| = z|u_3|/2:

```
0 ≤ r|u_h|/π + z|u_3|/2 − g_u(r,z) ≤ min(2r|u_h|/π, z|u_3|) ≤ min(r,z) ≤ √π min(r, z/√π).
```

Integrate with respect to M: 0 ≤ h_cyl(u) − h_M(u) ≤ √π q(M). Since h_cyl(u) ≥ (|u_h|+|u_3|)/π ≥ 1/π, this is ≤ π^{3/2} q(M) h_cyl(u). So (1−ρ)h_cyl ≤ h_M ≤ h_cyl. ∎

## 8. The spaces X_k; proof of (a) and (b) for all n ≥ 3

Q_m := [−1,1]^m, D := the unit disc in R², C_n := D × Q_{n−2}, E_n := l_2^2 ⊕_∞ l_∞^{n−2}, so C_n is the unit ball of E_n.

**Lemma 6.** Let K be a body in R^a, a ≥ 2, and m ≥ 1. For continuous g on S^{a+m−1}

```
∫ g dS_{K×Q_m} = 2^m ∫ g(u,0) dS_K(u) + 2^{m−1} |K| Σ_{i=1}^m [ g(0,e_i) + g(0,−e_i) ],
```

and Pi(K×Q_m) = (2^m Pi K) × (2^{m−1}|K| Q_m) ~ (Pi K) × Q_m.

*Proof.* If K is a polytope, the facets of K×Q_m are F×Q_m (F a facet of K, normal (u_F,0), volume 2^m|F|) and K×G (G a facet of Q_m, normal (0,±e_i), volume 2^{m−1}|K|), and (T1) gives the formula. For general K take polytopes K_j → K; then K_j×Q_m → K×Q_m and both sides converge by (T1). With g = ½|⟨(x,y),·⟩| we get h_{Pi(K×Q_m)}(x,y) = 2^m h_{Pi K}(x) + 2^{m−1}|K| Σ|y_i|, the support function of the product. ∎

**Definition.** Let (M_k) be the orbit of Proposition 4 and let X_k be the n-dimensional space with unit ball

```
B_k := Z_{M_k} × [−1,1]^{n−3}      (B_k := Z_{M_k} for n = 3).
```

(So for n > 3 the space X_k is the l_∞-sum of the 3-dimensional X_k and n−3 lines.)

**Proof of (a).** Note that K ~ K' implies K×Q_m ~ K'×Q_m. By Lemma 6 and (2), for every integer k,

Pi(B_k) ~ (Pi Z_{M_k}) × Q_{n−3} ~ Z_{F(M_k)} × Q_{n−3} = Z_{M_{k+1}} × Q_{n−3} = B_{k+1}.

**Proof of (b).** Let ρ_k = π^{3/2} q(M_k) ≤ π^{3/2}·1.07^k for k ≤ 0 (Proposition 4), so ρ_k → 0 as k → −∞. By Lemma 5, (1−ρ_k)(Z_cyl×Q_{n−3}) ⊂ B_k ⊂ Z_cyl×Q_{n−3} as soon as ρ_k < 1, and Z_cyl×Q_{n−3} ~ D×[−1,1]×Q_{n−3} = C_n. By (2.0), d(X_k, E_n) ≤ 1/(1−ρ_k) → 1. (The convergence is even exponentially fast.) ∎

## 9. X_0 is not isometric to E_n

**Lemma 7.** Let n ≥ 3, M in W, and Z_M × Q_{n−3} ~ C_n. Then M = M_cyl.

*Proof.* By Lemma 6 (a = 2, K = D, m = n−2), S_{C_n} = 2^{n−2}·(arc length on the circle S¹×{0}) + 2^{n−3}π Σ_{i=3}^n (δ_{e_i} + δ_{−e_i}). It has exactly 2(n−2) atoms, and its atomless part is nonzero and carried by the plane R²×{0}. By (2.1), S_{TC_n} is the image of the measure |det T| |T^{-t}u| dS_{C_n}(u) under the homeomorphism u → T^{-t}u/|T^{-t}u| of S^{n−1}. So for every T in GL(n), S_{TC_n} has exactly 2(n−2) atoms, and its atomless part is nonzero and carried by a 2-dimensional linear subspace.

Let Z_M×Q_{n−3} = TC_n and let λ be the atomless part of S := S_{Z_M}. By Lemma 6 (a = 3, m = n−3; nothing to do for n = 3) the atoms of S_{Z_M×Q_{n−3}} are the points (u,0), u an atom of S, and the 2(n−3) points ±e_4, ..., ±e_n; the atomless part is 2^{n−3}λ on S²×{0}. Hence S has exactly 2(n−2) − 2(n−3) = 2 atoms, λ ≠ 0, and λ is carried by a linear subspace V of R³ with dim V ≤ 2.

S = μ_{F0(M)} is invariant under all rotations R_θ about the e_3-axis. So its set of atoms is invariant. A point off the axis has an infinite orbit, so the two atoms are ±e_3. Also λ is invariant, so it is carried by V ∩ R_{2π/3}V ∩ R_{4π/3}V. Let v = (v_1,v_2,v_3) be a point of this set with (v_1,v_2) ≠ 0. Then v, R_{−2π/3}v, R_{−4π/3}v are in V, and so is their sum 3v_3e_3. If v_3 ≠ 0, then e_3 is in V and so are the horizontal vectors v − v_3e_3 and R_{−2π/3}v − v_3e_3, which are linearly independent (they are nonzero and differ by a rotation by 120°); then V = R³, a contradiction. So v_3 = 0. As λ({±e_3}) = 0, λ is carried by the equator {v_3 = 0}.

So μ_{F0(M)} is carried by {±e_3} ∪ {v_3 = 0}, i.e. F0(M) is carried by {(0,1), (1,0)}. Then q(F(M)) = ∫min(r/β', (√π/2)z) dF0(M) = 0, and Proposition 3 gives q(M)(2 − q(M)) ≤ 0. Since 0 ≤ q(M) ≤ 1, q(M) = 0, so M = M_cyl. ∎

As q(M_0) ≥ 1/10 > 0 = q(M_cyl), **X_0 is not isometric to E_n.**

## 10. No two of the X_k are isometric

Suppose X_i ≅ X_j with i < j, and put p = j − i ≥ 1. By (a), Pi(B_{i−1}) ~ B_i ~ B_j ~ Pi(B_{j−1}). All B_k are symmetric bodies in R^n, so (2.3) gives B_{i−1} ~ B_{j−1}. By induction B_{i−l} ~ B_{j−l} for all l ≥ 0, that is, B_s ~ B_{s+p} for all s ≤ i. Hence for every s ≤ i

B_s ~ B_{s−p} ~ B_{s−2p} ~ ... ,  so  d(X_s, E_n) = d(X_{s−lp}, E_n) → 1 (l → ∞) by (b).

So d(X_s,E_n) = 1 and X_s ≅ E_n by (2.0), for every s ≤ i. If i ≥ 0, take s = 0: X_0 ≅ E_n. If i < 0, then B_i ~ C_n; since Pi D = 2D, Lemma 6 gives Pi(C_n) ~ C_n, so by (a) B_{i+1} ~ Pi(B_i) ~ Pi(C_n) ~ C_n, and so on up to B_0 ~ C_n, so again X_0 ≅ E_n. This contradicts Section 9. ∎

With (a) and (b) the Theorem is proved for every n ≥ 3.

## 11. The two consequences

*Every B_{X_k} is an m-th projection body.* By (2.2) and induction Pi^m(TK) = φ^m(T) Pi^m(K), where φ^m is the m-fold iterate of the map φ, and φ^m is onto GL(n). By (a) and (2.2), B_k = A Pi^m(B_{k−m}) for some A in GL(n) (induction on m: if B_k = A_1 Pi(B_{k−1}) and B_{k−1} = A' Pi^{m−1}(B_{k−m}), then B_k = A_1 φ(A') Pi^m(B_{k−m})). Choose T with φ^m(T) = A and put K = T B_{k−m}. Then Pi^m(K) = A Pi^m(B_{k−m}) = B_k = B_{X_k}.

*Pi^i(B_{X_k}) is not a linear image of B_{X_k} for i ≥ 1.* By (a) and (2.2), Pi^i(B_k) ~ B_{k+i}. If this were ~ B_k, then X_{k+i} ≅ X_k with k+i ≠ k, against Section 10. ∎

## 12. Second reading as a hostile referee: what I checked

1. *Constants in Lemma 1.* Test Z = [−1,1]³, μ = Σ_i(δ_{e_i}+δ_{−e_i}): the right side gives 4g(e_i)+4g(−e_i) for each i, and the facets have area 4. Correct.
2. *(4.4) by geometry.* For M in W the body Z_M has equatorial radius h_M(e_1) = 1/π and half-height h_M(e_3) = 1/2. So 2|Z_M|e_3^⊥| = 2π/π² = 2/π = α'. The projection along e_1 lies in a rectangle of area 2/π and contains a rhombus of area 1/π, and β' = π|Z_M|e_1^⊥|, so 1 ≤ β' ≤ 2. Both agree with (4.4).
3. *Lemma 2.* Equality for a = b and for a = 1 or b = 1 (J empty or t = 0), as it should be: for a = 1 the distance from 1 to the line Re^{iφ} is |sin φ|, so the average is avg|sin φ| = 2/π. In (ii) the sign needs φ/2 ≤ s, which holds on all of J. The case a = b = 0 (A = B = π/2, J = (0,π)) gives 0 ≥ 0.
4. *Proposition 3, directions and constants.* Only β' ≤ 2 (so 1/β' ≥ 1/2), the 1-Lipschitz map (does not increase the distance) and dropping nonnegative terms are used. Points with r = 0 contribute 0 to q(M), and ∫_{r>0} r dM = 1 is unaffected by them. Independent test of all constants: for 0 < d ≤ 1/√π let M be (1−d) times the vector (1,0) plus d times the vector (1,1/d). Then q(M) = d. For every pair containing (1,1/d) the second term of the minimum is the smaller one, because 1/(dβ') ≥ √π/2 and 2|sin(φ/2)|/(dβ') ≥ √π|sin(φ/2)| ≥ (√π/2)|sin φ|; the pair (1,0),(1,0) gives 0. So q(F(M)) = (√π/2)(2/π)(2d(1−d) + d²) = (2d − d²)/√π exactly: Proposition 3 holds with equality there, so it is sharp and no constant is off.
5. *Nontriviality of the limit orbit.* This is the dangerous point of any compactness argument. q is an integral of a function continuous on all of Γ, so q(M_0) = lim q(M^(j)_0) ≥ 1/10 and q(M_k) ≤ 1/10 for k < 0 survive the limit. No atom masses are used.
6. *All negative k at once.* The diagonal sequence is one subsequence for all k ≤ 0, and M_{k+1} = F(M_k) holds exactly in the limit because F is continuous on W (also at measures without atoms, and at M_cyl).
7. *Backward step in Section 10.* It uses Pi(B_{k−1}) ~ B_k for all k ≤ j, so it really needs the two-sided orbit, and it needs symmetry of the B_k for (T2). It covers positive k too, where q need not be monotone.
8. *n > 3.* A linear map between Z_M×Q_{n−3} and C_n might mix the factors. Lemma 7 does not assume that it respects them; it only counts atoms and looks at the carrier of the atomless part.
9. *(T2), hypotheses.* K and TL are symmetric bodies with interior points in R^n, n ≥ 3. Satisfied. (T1): all limit bodies have interior points. Satisfied.
10. *What is used from outside:* (T1)–(T4), Mazur–Ulam (only for the wording "isometric"), nothing else. No numerical input except 3.61/π > 1.1449.
11. *What is not claimed:* nothing about k → +∞.

## 13. Numerical sanity checks (not used in the proof; at most 2 cores, scripts in /tmp/blind)

- Lemma 2 on a 201×201 grid (a ≥ b, by symmetry) and 20000 random pairs: minimum of (left − right) = −2·10^{−16} (rounding, on the diagonal a = b, where equality holds).
- Lemma 1 against convex hulls of random zonotopes with 4, 9, 25 generators and 5 test functions: agreement to about 10 digits. Projection areas agree with ½∫|⟨u,x⟩| dS to 14 digits. The profile formula (4.3) against the pair formula with the circles replaced by K-gons, K = 48, 200, 800, 3200: convergence to F0(M) (for example ∫z: 0.63581, 0.63657, 0.636617, 0.6366196 against 2/π = 0.6366198).
- Proposition 3 on 6000 random atomic M (slopes z/r over many orders of magnitude): the minimum of q(F(M))·√π/(2q−q²) was 1 + 1.4·10^{−7}, with relative quadrature error 7·10^{−7}; in the equality family of Section 12, item 4, the ratio was 1 up to the quadrature error.
- Lemma 6 for n = 4 and the formula for Pi(TK) by projection volumes: agreement to about 14 digits. Lemma 5 on 400 random M: no violation.
- Long orbits of a discretised F started at (1−η)M_cyl + ηM^♯, η = 10^{−1}, 10^{−2}, 10^{−3}, 10^{−4}, 10^{−6}, 10^{−8}, 10^{−10}: exit times 3, 12, 20, 28, 44, 60, 75; q(F(M))/[(2q−q²)/√π] was always ≥ 1.049; at the exit q was between 0.10 and 0.12 with a non-cylindrical profile, while the atoms at (1,0) and (0,1) tend to fade out as η → 0 (this is why q, and not an atom mass, has to be used).
- Along the orbit with η = 10^{−6} the isometry invariant |Pi K|/|K|² decreased strictly at every step up to 19 steps after the exit, from 8 (cylinder) towards 3π²/4 = 7.402 (ball), in agreement with "no two isometric".

## 14. Verdict

**RECONSTRUCTED** (the Theorem is true as stated for every n ≥ 3, including both consequences; complete proof above).

Finished on Tue Dec 22 09:49:22 AM UTC 2026 (output of `date -u`). The repository was not opened, no git command was run, no web search was made, no sub-agent was used, nothing was committed, pushed or posted.
