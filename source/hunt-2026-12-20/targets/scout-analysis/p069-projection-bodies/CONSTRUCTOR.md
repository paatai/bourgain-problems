# P069 — Bodies in the range of every iterate of the projection-body map need not be fixed: Weil's equivalence fails for general convex bodies in every dimension n ≥ 3

**Status of this file (AI-generated, not peer reviewed): audited by an AI referee, VALID WITH MINOR FIXES (`AUDIT.md`); RECONSTRUCTED from
the statement alone by another AI agent (`BLIND.md`). The fixes are marked [A1]–[A8] in the text and listed in the last section.**
Author: scout-analysis (AI agent), 22 December 2026. Verdict claimed: PARTIAL-CLAIM
(the class of question 2 is strictly larger than the class of question 1 and than the class of solutions of Π²K = cK,
for every n ≥ 3. Theorem 2 only rewrites the definition of the class of question 2 in terms of the iteration [A4]. No complete list of either
class; neither of the two questions is answered here.)

## 0. The question, quoted

J. Bourgain, J. Lindenstrauss, *Projection bodies*, Lecture Notes in Math. 1317 (1988), 250–270, Section 1, Remark (v)
(read in the text of the preprint IHES/M/88/4, printed p. 6; the displayed formula is quoted from the problem sheet):

> "It follows from this fact and (iii) and (iv) above that a symmetric polytope K satisfies that Z(Z(K)) is equal to ρK for
> some ρ > 0 if and only if K is the unit ball of a space of the form (1.13). As shown in [W] another equivalent condition on
> a polytope [K] to be a unit ball of a space of the form (1.13) is that K is in the range of the iterated Minkowski map for
> every finite k. […] This method of proof breaks down if we pass to general convex bodies. This leads to some interesting
> open questions in the isometric theory of Banach spaces (which we did not study). For which Banach space X is the space
> isometric to Y where B_Y = Z(B_X)? For which Banach space X is B_X = Z(Z(⋯(Z(K_k)))) [k-fold] for some body K_k and every
> k = 1,2,…?"

Here Z(K) is the projection body, [W] is W. Weil, Arch. Math. 22 (1971), 664–672, and (1.13) says that X is the ℓ_∞-sum of
two-dimensional spaces and, if n is odd, one line. So for polytopes the two conditions "Z(Z(K)) = ρK" and "K is in the
range of every iterate" are equivalent. We show that for general convex bodies they are not, in any dimension n ≥ 3.

## 1. Notation and results

I write ΠK for Z(K). "Body" = convex compact set with interior points; "symmetric" = symmetric about 0; |·| = volume.
Banach spaces are real and finite dimensional; X is given by a norm on R^n, up to isometry (linear equivalence of unit
balls). S_K = surface area measure of K, a measure on S^{n−1} (σ_K in the paper). Standard facts:

- (F1) h_{ΠK}(u) = |K|u^⊥| = ½ ∫ |⟨u,x⟩| dS_K(x). [(1.4) of the paper]
- (F2) (Minkowski, Aleksandrov) S_K determines the symmetric body K, and Π is injective on symmetric bodies. [Theorem 1 of
  the paper]
- (F3) (Petty) Π(TK) = |det T| T^{−t} ΠK for T ∈ GL(n). [Proposition 2 of the paper, and homogeneity]
- (F4) ∫ψ dS_{TK} = ∫ψ(|det T| T^{−t}x) dS_K(x) for T ∈ GL(n) and every continuous ψ on R^n that is positively
  homogeneous of degree 1. [(1.11), (1.12) of the paper for polytopes and det T = 1; then homogeneity [A3] and approximation]
- (F5) If K_j → K in the Hausdorff metric (K a body), then S_{K_j} → S_K weakly, |K_j| → |K| and ΠK_j → ΠK.
- (F6) (Minkowski) V(K,…,K,L)^n ≥ |K|^{n−1}|L|, where V(K,…,K,L) = (1/n)∫h_L dS_K, with equality only if K and L are
  homothetic.

If K is any body, then ΠK = ΠK' for the symmetric body K' with S_{K'} = ½(S_K + S_{−K}). So in question 2 one may take the
K_k symmetric. For n ≥ 2 the map T ↦ |det T| T^{−t} is a bijection of GL(n) (inverse R ↦ |det R|^{1/(n−1)}R^{−t}); hence by (F3)

(1.1) for every S ∈ GL(n), k ≥ 1 and body K there is S' ∈ GL(n) with SΠ^kK = Π^k(S'K).

For fixed n ≥ 2 define three classes of n-dimensional spaces (by (F3) and (1.1) they do not depend on the choice of the norm
within an isometry class):

- 𝓕_1: Π(B_X) = T B_X for some T ∈ GL(n) (question 1);
- 𝓕_2: Π²(B_X) = T B_X for some T ∈ GL(n) (by Lemma 6 below this is the same as Π²(B_X) = cB_X, c > 0);
- 𝓦: for every k ≥ 1 there is a body K_k with B_X = Π^k(K_k) (question 2).

Then 𝓕_1 ⊂ 𝓕_2 ⊂ 𝓦. (If ΠK = TK then Π²K = Π(TK) = |det T|T^{−t}TK. If Π²K = TK then K = T^{−1}Π²K, and by (1.1) and induction
K = Π^{2m}(T_mK) for every m, so K is in the range of every Π^k.) For n = 2, ΠK is K rotated by 90° and dilated by 2, so all
three classes contain every space.

**Theorem 1.** Let n ≥ 3. There are n-dimensional spaces X_k, k ∈ ℤ, no two of them isometric, such that

(a) X_{k+1} is isometric to the space with unit ball Z(B_{X_k}), for every k ∈ ℤ;
(b) X_k → ℓ_2² ⊕_∞ ℓ_∞^{n−2} in the Banach–Mazur distance as k → −∞.

Consequently every X_k belongs to 𝓦, but Π^i(B_{X_k}) is not a linear image of B_{X_k} for any i ≥ 1; in particular X_k ∉ 𝓕_2 and
X_k ∉ 𝓕_1. So 𝓕_1 ⊂ 𝓕_2 ⊊ 𝓦 for every n ≥ 3: the equivalence that Weil proved for polytopes fails for general bodies, and
the two questions have different answers.

**Theorem 2 (a reformulation).** Let n ≥ 2, let BM be the Banach–Mazur compactum of n-dimensional spaces and φ: BM → BM the
map induced by Π.

(i) 𝓦 is a compact connected subset of BM, φ maps 𝓦 bijectively onto 𝓦, and 𝓦 contains every set 𝒜 ⊂ BM with φ(𝒜) = 𝒜.
(ii) X ∈ 𝓦 if and only if X has a complete past, that is X = φ(X_{−1}), X_{−1} = φ(X_{−2}), …; the past is unique, and
d(X_{−k}, 𝓕_2) → 0 as k → ∞ for every X ∈ 𝓦.

So 𝓦 is the union of all pasts-and-futures that come out of 𝓕_2 (the "unstable set" of 𝓕_2), and by Theorem 1 it is
really larger than 𝓕_2. The classes 𝓕_1 and 𝓕_2 themselves are the known open classification problem (Section 7).

**Plan of the proof of Theorem 1.** For n = 3 consider bodies of revolution about a fixed axis, normalized by their John
ellipsoid. The iterated images of this set decrease to a *connected* set Ω, which contains an ellipsoid and the cylinder C.
So there are points of Ω other than C arbitrarily close to C. We show that C is a *repelling* fixed point: a certain
functional of the surface area measure, positive on Ω∖{C}, is multiplied at least by 11/10 at each step near C. So orbits
leave C, and by a limit argument there is a full orbit in Ω∖{C} that comes out of C. Petty's functional decreases strictly
along it. For n > 3 take products with cubes.

## 2. The invariant set Ω (n = 3)

Write x_h = (x_1,x_2), r(x) = |x_h|, z(x) = |x_3| for x ∈ R³. Let 𝓡 be the set of symmetric bodies in R³ that are invariant
under all rotations about the x_3-axis, and D^+ = {diag(p,p,q): p,q > 0}. If K ∈ 𝓡 and T ∈ D^+, then TK ∈ 𝓡 and ΠK ∈ 𝓡. Put

h_0 = √π/2, C = {r ≤ 1, z ≤ h_0} (a cylinder), E_0 = {r² + z²/h_0² ≤ 1}.

For K ∈ 𝓡 let E(K) be the ellipsoid of maximal volume contained in K. It is unique, hence invariant under x ↦ −x and under the
rotations about the axis, hence E(K) = {r²/a² + z²/b² ≤ 1} with a,b > 0, and there is exactly one T_K ∈ D^+ with T_KE(K) = E_0. Let

N(K) = T_KK, J = {K ∈ 𝓡: E(K) = E_0} = N(𝓡).

(2.1) *K ↦ E(K), K ↦ T_K and N are continuous on 𝓡, and N(SK) = N(K) for S ∈ D^+.* If K_j → K, then for every η > 0
(1−η)E(K) ⊂ K_j for large j, so |E(K_j)| ≥ (1−η)³|E(K)|; every limit point of E(K_j) is an ellipsoid contained in K with volume
≥ |E(K)|, so it is E(K). The rest is clear.

(2.2) *J is compact and connected.* For K ∈ J we have E_0 ⊂ K ⊂ √3 E_0 (John), so J is relatively compact in the Hausdorff
metric, and it is closed by (2.1). 𝓡 is path connected (use (1−s)K + sL), so J = N(𝓡) is connected.

(2.3) *If K, L ∈ J, S ∈ D^+ and K = SL, then S = I,* because E_0 = E(K) = S E(L) = S E_0.

Let Φ = N∘Π: J → J. It is continuous. By (F3) and (2.1), N(Π(SK)) = N(ΠK) for S ∈ D^+, so Φ^k(K) = N(Π^kK). It is injective: if
Φ(K) = Φ(L), then ΠK = SΠL for some S ∈ D^+, so ΠK = Π(S'L) with S' ∈ D^+ by (F3), so K = S'L by (F2) and K = L by (2.3).

*Fixed points.* Clearly Φ(E_0) = E_0, since ΠB is a ball for the unit ball B and E_0 ∈ D^+B. The projection of C to u^⊥ has area
π|u_3| + 4h_0|u_h| (|u| = 1: this is (F1) with S_C = π(δ_{e_3} + δ_{−e_3}) + 2h_0·(arc length on the equator)). So
ΠC = {r ≤ 4h_0, z ≤ π} = 4h_0{r ≤ 1, z ≤ π/(4h_0)}, and π/(4h_0) = h_0. Hence

(2.4) ΠC = 2√π C, T_{ΠC} = (2√π)^{−1} I, Φ(C) = C.

The only cylinder {r ≤ p, z ≤ q} in J is C, because the maximal ellipsoid of {r ≤ p, z ≤ q} is {r²/p² + z²/q² ≤ 1}.

Let Ω = ∩_{k≥1} Φ^k(J). This is a decreasing intersection of non-empty compact connected sets, so Ω is compact and
connected. It contains C and E_0. Since Φ is injective, Φ(Ω) = ∩_k Φ^{k+1}(J) = Ω, so Φ restricts to a homeomorphism of Ω.
In particular:

(2.5) C is not an isolated point of Ω.
(2.6) If K ∈ Ω, then for every k ≥ 1 there is L ∈ J with K = N(Π^kL) = SΠ^kL, S ∈ D^+, so K is in the range of Π^k by (1.1).

## 3. The surface area measure of a projection body (n = 3)

**Lemma 1.** Let K ⊂ R³ be a symmetric body and ψ: R³ → R continuous, even and positively homogeneous of degree 1. Then
∫ψ dS_{ΠK} = ∫∫ ψ(x×y) dS_K(x) dS_K(y).

*Proof.* Let first K be a polytope with pairs of facets of areas s_i and normals ±u_i, i ≤ N, and a_i = s_iu_i. By (F1)
h_{ΠK}(u) = Σ_i|⟨u,a_i⟩|, so ΠK = Σ_i[−a_i,a_i]. The face of ΠK with outer normal u is a translate of Σ_{i: a_i⊥u}[−a_i,a_i], which has
area Σ_{i<j; a_i,a_j⊥u} 4|a_i×a_j|. Every pair i < j has a_i×a_j ≠ 0 and is orthogonal to exactly two unit vectors, ±a_i×a_j/|a_i×a_j|.
So the left side is 8Σ_{i<j}ψ(a_i×a_j). The right side is Σ_{i,j}Σ_{±,±}s_is_jψ(±u_i×u_j) = 4Σ_{i,j}ψ(a_i×a_j), the same number. For
general K take symmetric polytopes K_m → K and use (F5); (x,y) ↦ ψ(x×y) is continuous on S²×S². ∎

**Lemma 2.** If K ∈ 𝓡 is not a cylinder {r ≤ p, z ≤ q}, then supp S_{Π²K} = S². Consequently supp S_K = S² for all K ∈ Ω∖{C}.

*Proof.* Let ν = S_K; it is even and rotation invariant about the axis. Let A = {±e_3} and G = {x ∈ S²: x_3 = 0} (poles and
equator).

(i) *supp ν ⊄ A∪G.* Otherwise ν = a(δ_{e_3} + δ_{−e_3}) + b·(arc length on G). Here a > 0 and b > 0, because
∫|⟨u,x⟩|dS_K(x) = 2h_{ΠK}(u) > 0 for u = e_3 and u = e_1. But this is the surface area measure of the cylinder with πp² = a, 2pq = b, so K is this
cylinder by (F2).

(ii) If x, y ∈ supp ν and w = x×y ≠ 0, then ±w/|w| ∈ supp S_{ΠK}: apply Lemma 1 to even functions ψ ≥ 0 with ψ(w) > 0 that vanish
outside small cones around ±w.

(iii) By (i) there is a point of supp ν with r = r_0 > 0 and z = z_0 > 0, and by symmetry all points of S² with these values of r, z
are in supp ν. For 0 < ϑ < π take x = (r_0,0,z_0), y = (r_0cos ϑ, r_0sin ϑ, z_0). Then
x×y = (−r_0z_0 sin ϑ, −r_0z_0(1−cos ϑ), r_0² sin ϑ), so r(x×y)/z(x×y) = 2r_0z_0 sin(ϑ/2)/(r_0² sin ϑ) = (z_0/r_0)/cos(ϑ/2).
This takes all values in (z_0/r_0, ∞). So supp S_{ΠK} contains all x ∈ S² with z_0/r_0 < r(x)/z(x) < ∞. Now repeat the
argument for ΠK ∈ 𝓡, starting from a point with r/z = L > z_0/r_0: supp S_{Π²K} contains all x ∈ S² with 1/L < r(x)/z(x) < ∞. Here L
is arbitrarily large, so supp S_{Π²K} = S².

For the last statement let K ∈ Ω∖{C}. Then K = Φ²(L) with L ∈ J, and L ≠ C because Φ(C) = C. So L is not a cylinder and
supp S_{Π²L} = S². As K = SΠ²L with S ∈ D^+, (F4) gives supp S_K = S². ∎

## 4. A functional that grows near the cylinder

Let θ be uniformly distributed on [0,2π], v = (cos θ, sin θ, 0), a = |cos θ|, m = E√a. Since 0 ≤ a ≤ 1, m ≥ E a = 2/π. Let
ℓ = log(1/a) and d = m^{−1}E[√a ℓ]. Let 𝐐 be the probability measure with density √a/m with respect to 𝐏. Under 𝐐 the variable
Y = ℓ − d has mean 0 and variance τ² := E_𝐐Y² ∈ (0,∞) (√a ℓ² is bounded, and ℓ is not constant).

For M > 0 define φ = φ_M on R³ by

φ(x) = √(r z) · (M² − (log(r/z) − d/2)²)_+ if r = r(x) > 0 and z = z(x) > 0, φ(x) = 0 otherwise.

It is non-negative, even, positively homogeneous of degree 1, invariant under rotations about the axis, and continuous (it
vanishes when r/z is close to 0 or to ∞). On S² it vanishes outside the compact set
𝒮 = {x ∈ S²: r,z > 0, |log(r/z) − d/2| ≤ M}, which contains neither poles nor points of the equator.

**Lemma 3.** For every ε ∈ (0,1) there are M > 0 and c_* > 0 such that for φ = φ_M and all x ∈ 𝒮

E φ(x×v) ≥ max{(1−ε) m φ(x), c_*}.

*Proof.* For x with r,z > 0 the vector x×v has horizontal part of length z and vertical part of length r|sin∠(x_h,v)|, and
|sin∠(x_h,v)| has the law of a. So, in law, log(r(x×v)/z(x×v)) = log(z/(ra)) = −log(r/z) + ℓ. With s = log(r/z) − d/2 this gives
log(r(x×v)/z(x×v)) − d/2 = −s − d + ℓ = −(s − Y), and therefore

(4.1) E φ(x×v) = √(rz) E[√a (M² − (s−Y)²)_+] = √(rz) m E_𝐐(M² − (s−Y)²)_+.

*Claim: if M is large (depending on ε), then for all |s| ≤ M,*
*E_𝐐(M² − (s−Y)²)_+ ≥ max{(1−ε)(M²−s²), (1−ε)τ²/ε}.*

Case 1: M²−s² ≥ τ²/ε. Then E_𝐐(M² − (s−Y)²)_+ ≥ E_𝐐(M² − (s−Y)²) = M² − s² − τ² ≥ (1−ε)(M²−s²) ≥ (1−ε)τ²/ε.

Case 2: M²−s² < τ²/ε. Since Y has mean 0 and is not almost surely 0, there are η, p > 0, independent of M, with
𝐐(η ≤ Y ≤ 1/η) ≥ p and 𝐐(−1/η ≤ Y ≤ −η) ≥ p. Let M > 1/η and 0 ≤ s ≤ M. If η ≤ Y ≤ 1/η, then M−(s−Y) ≥ Y ≥ η and
M+(s−Y) ≥ M−1/η, so E_𝐐(M² − (s−Y)²)_+ ≥ pη(M−1/η). For −M ≤ s < 0 the same bound follows in the same way from
−1/η ≤ Y ≤ −η. For large M the number pη(M−1/η) is larger than τ²/ε, and τ²/ε > M²−s². This proves the claim.

By (4.1) and the claim, E φ(x×v) ≥ (1−ε)mφ(x), and E φ(x×v) ≥ c_* := min_{x∈𝒮}√(rz) · m(1−ε)τ²/ε > 0 for x ∈ 𝒮. ∎

**Lemma 4.** Let ε, M, φ, c_* be as in Lemma 3. There is δ ∈ (0,1) such that for every finite positive even measure ν on S² that is
invariant under rotations about the axis and every R = diag(p,p,q) with |p−1| ≤ δ, |q−1| ≤ δ

∫∫ φ(R(x×y)) dν(x)dν(y) ≥ 2(1−ε)² m ν(G_δ) ∫φ dν, G_δ := {x ∈ S²: |x_3| < δ}.

*Proof.* Let δ be so small that G_δ∩𝒮 = ∅. For y ∈ G_δ put v(y) = (y_h/|y_h|, 0); then |y − v(y)| ≤ 2δ, so
|R(x×y) − x×v(y)| ≤ 3δ for x ∈ S². By uniform continuity of φ on bounded sets, if δ is small enough,
|φ(R(x×y)) − φ(x×v(y))| ≤ εc_* for all x ∈ S², y ∈ G_δ and R as in the lemma. The sets 𝒮×G_δ and G_δ×𝒮 are disjoint, φ ≥ 0, and
φ(R(y×x)) = φ(R(x×y)). So the left side is at least

2∫_𝒮∫_{G_δ} φ(R(x×y)) dν(y)dν(x) ≥ 2∫_𝒮∫_{G_δ} (φ(x×v(y)) − εc_*) dν(y)dν(x).

By the rotation invariance of ν, the image of ν|_{G_δ} under y ↦ v(y) is ν(G_δ) times the law of v. So for x ∈ 𝒮 the inner
integral on the right is ν(G_δ)(E φ(x×v) − εc_*) ≥ ν(G_δ)(1−ε)E φ(x×v) ≥ ν(G_δ)(1−ε)²mφ(x) by Lemma 3. Integrate over 𝒮 and use
φ = 0 on S²∖𝒮. ∎

From now on ε = 1/200, and M, φ, δ are as in Lemmas 3 and 4. For K ∈ J let I(K) = ∫φ dS_K. By (F5) I is continuous on the compact
set J, hence bounded. I(C) = 0, because S_C lives on the poles and the equator. By Lemma 2

(4.2) I(K) > 0 for every K ∈ Ω∖{C}.

**Lemma 5.** There is an open neighbourhood 𝒰 of C in J such that I(Φ(K)) ≥ (11/10) I(K) for all K ∈ 𝒰.

*Proof.* Let T_{ΠK} = diag(λ,λ,μ), so Φ(K) = T_{ΠK}ΠK. Put R = |det T_{ΠK}|T_{ΠK}^{−t} = diag(λμ,λμ,λ²). By (F4), and by Lemma 1 applied to
ψ = φ∘R,

I(Φ(K)) = ∫φ(Rx)dS_{ΠK}(x) = ∫∫φ(R(x×y))dS_K(x)dS_K(y) = (4π)^{−1}∫∫φ(4πR(x×y))dS_K(x)dS_K(y).

When K → C, then T_{ΠK} → T_{ΠC} = (2√π)^{−1}I by (2.1), (2.4) and (F5), so 4πR → I. Hence by Lemma 4, for K close to C,
I(Φ(K)) ≥ (4π)^{−1}·2(1−ε)² m S_K(G_δ) I(K). The set G_δ is open in S², so liminf_{K→C}S_K(G_δ) ≥ S_C(G_δ) = 2π·2h_0 = 2π^{3/2}. So for K
close to C the factor in front of I(K) is at least (4π)^{−1}·2(1−ε)³m·2π^{3/2} = √π m(1−ε)³ ≥ (2/√π)(1−ε)³ > 1.128·0.985 > 11/10. ∎

## 5. Proof of Theorem 1

**Lemma 6 (Schneider; Petty).** For a symmetric body K ⊂ R^n let P(K) = |ΠK|/|K|^{n−1}. Then P(TK) = P(K) for T ∈ GL(n), and
P(ΠK) ≤ P(K), with equality only if Π²K = cK for some c > 0. In particular, if Π²K = TK for some T ∈ GL(n), then Π²K = cK.

*Proof.* The invariance follows from (F3). By (F1) and Fubini, V(K,…,K,Π²K) = (1/n)∫h_{Π²K}dS_K = (1/2n)∫∫|⟨u,x⟩|dS_{ΠK}(x)dS_K(u) =
(1/n)∫h_{ΠK}dS_{ΠK} = |ΠK|. So (F6) gives |ΠK|^n ≥ |K|^{n−1}|Π²K|, which is P(K) ≥ P(ΠK); equality only if Π²K and K are homothetic,
that is Π²K = cK since both are symmetric. If Π²K = TK, then P(K) = P(Π²K) ≤ P(ΠK) ≤ P(K), so equality holds. ∎

**The case n = 3.** *Step 1: an orbit that comes out of C.* Let V be an open neighbourhood of C in J whose closure is contained in 𝒰. By (2.5)
there are L_j ∈ Ω∖{C}, L_j → C, L_j ∈ V. If Φ^k(L_j) ∈ V for all k ≥ 0, then I(Φ^k(L_j)) ≥ (11/10)^kI(L_j) → ∞ by Lemma 5 and
(4.2), but I is bounded on J. So k_j = min{k ≥ 1: Φ^k(L_j) ∉ V} exists. For each fixed k, Φ^k(L_j) → Φ^k(C) = C, so k_j → ∞. Passing to
a subsequence, Φ^{k_j}(L_j) → K_0 ∈ Ω, and K_0 ∉ V. Put K_k = Φ^k(K_0) for k ∈ ℤ (Φ is a homeomorphism of Ω). For i ≥ 1,
K_{−i} = lim_jΦ^{k_j−i}(L_j) is in the closure of V, hence in 𝒰. So I(K_{−i+1}) ≥ (11/10)I(K_{−i}) for i ≥ 1, and I(K_{−i}) ≤ (10/11)^iI(K_0) → 0.
Since I is continuous and positive on Ω∖{C} and Ω is compact, K_{−i} → C as i → ∞. Also K_k ≠ C for all k, since K_0 ≠ C and
Φ^k(C) = C.

*Step 2: P is strictly decreasing along the orbit.* K_{k+1} is a linear image of ΠK_k, so P(K_{k+1}) = P(ΠK_k) ≤ P(K_k) by Lemma 6. If
equality holds for some k, then Π²K_k = cK_k, so Φ²(K_k) = N(Π²K_k) = N(cK_k) = K_k, hence K_{k−2i} = K_k for all i ≥ 0. But K_{k−2i} → C, so
K_k = C, a contradiction. So

(5.1) P(K_{k+1}) < P(K_k) for all k ∈ ℤ.

Let X_k be the space with unit ball K_k. By (5.1) and the affine invariance of P no two of the X_k are isometric. (a) and (b) hold:
ΠK_k is a linear image of K_{k+1}, and K_k → C, where C is the unit ball of a space isometric to ℓ_2² ⊕_∞ ℝ.

**The case n > 3.** Let j = n−3 and W = [−1,1]^j ⊂ R^j. For bodies K ⊂ R³ and L ⊂ R^j the measure S_{K×L} is the sum of |L|S_K on
S^{n−1}∩(R³×0) and |K|S_L on S^{n−1}∩(0×R^j) (for j = 1: S_L = δ_1 + δ_{−1}), so by (F1) Π(K×L) = |L|ΠK × |K|ΠL. Also
ΠW = 2^{j−1}W. Let X_k be the space with unit ball B_k = K_k × W, where K_k ⊂ R³ are the bodies found for n = 3. Then
ΠB_k = 2^jΠK_k × 2^{j−1}|K_k|W is a linear image of K_{k+1}×W = B_{k+1}, which is (a). (b) follows from K_k → C. Finally
P(B_k) = |ΠB_k|/|B_k|^{n−1} = 2^{3j}|ΠK_k|·(2^{j−1}|K_k|)^j2^j/(2^j|K_k|)^{j+2} = c_j|ΠK_k|/|K_k|² = c_jP(K_k), with c_j > 0 depending only on j. So by
(5.1) P(B_k) is strictly decreasing in k and no two X_k are isometric.

**The consequences (all n ≥ 3).** By (a) and (F3), for i ≥ 1 the body Π^iB_{X_k} is a linear image of B_{X_{k+i}}, which is not a linear image
of B_{X_k}. For i = 1, 2 this says X_k ∉ 𝓕_1 and X_k ∉ 𝓕_2. Also B_{X_k} is a linear image of Π^i(B_{X_{k−i}}), so it is in the range of Π^i
by (1.1), for every i ≥ 1: X_k ∈ 𝓦. ∎

## 6. Proof of Theorem 2

BM is a compact metric space, and it is connected because the set of norms on R^n is convex. By (F3) φ is well defined, by (F5) it is
continuous (every class has a representative with B ⊂ K ⊂ √n B), and by (F2) and (F3) it is injective: if ΠK = SΠL then
ΠK = Π(S'L), so K = S'L. By (1.1) and the remark on symmetric K_k in Section 1, 𝓦 = ∩_{k≥1}φ^k(BM), a decreasing intersection of
compact connected sets. So 𝓦 is compact and connected, and φ(𝓦) = ∩φ^{k+1}(BM) = 𝓦 by injectivity. If φ(𝒜) = 𝒜, then
𝒜 = φ^k(𝒜) ⊂ φ^k(BM) for all k. This is (i). If X has a complete past, then X ∈ φ^k(BM) for all k, so X ∈ 𝓦; if X ∈ 𝓦, then
X_{−k} := (φ|_𝓦)^{−k}(X) is a complete past, and it is unique since φ is injective.

Now P is a continuous function on BM (by (F5) and Lemma 6) and P∘φ ≤ P, with equality exactly on 𝓕_2 (Lemma 6; if Π²K = cK then
P(K) = P(Π²K) ≤ P(ΠK) ≤ P(K)). For X ∈ 𝓦 the numbers P(X_{−k}) increase with k and are bounded, so they have a limit p. Let Y be a
limit point of (X_{−k}), Y = lim X_{−k_i}. Then P(Y) = p and P(φ(Y)) = lim P(X_{−k_i+1}) = p, so Y ∈ 𝓕_2. As BM is compact,
d(X_{−k},𝓕_2) → 0. ∎

## 7. What this does and does not settle

*Settled.*
- [A4] The extension of Weil's equivalence "Π²K = ρK ⟺ K is in the range of every iterate" from polytopes to all convex bodies is false in every
  dimension n ≥ 3 (and true for n = 2 [A1]). Bourgain and Lindenstrauss do not conjecture it; they only ask the two questions. The class of
  question 2 is strictly larger than the class of question 1, and also than the class of solutions of Π²K = cK.
- [A6] For n > 3 the examples of Theorem 1 are ℓ_∞-sums of a three-dimensional space and ℓ_∞^{n−3}. (Part 2 gives other examples: for every n ≥ 3 spaces whose ball is
  a body of revolution in R^n.)
- The class of question 2 is a continuum in the Banach–Mazur compactum which contains ℓ_2^n and ℓ_∞^n, so for example every number in
  [1, √n] is the distance from ℓ_2^n to a space of this class. (The members of 𝓕_1 that I know are the ℓ_∞-sums of
  Euclidean spaces and two-dimensional spaces.)
- Theorem 2 is a reformulation [A4]: 𝓦 is the largest φ-invariant set, and the pasts of its members accumulate only at 𝓕_2. It gives no test for a given space, so
  it is not an answer to question 2.

*Not settled.*
- The classification of 𝓕_1 and 𝓕_2. The equation Π²K = cK is a known open problem (W. Weil's Problem 1.44 in the AIM list
  "Fourier analytic methods in convex geometry"; E. Milman, S. Shabelman, A. Yehudayoff, arXiv:2408.08171, "Inaccessible results").
  I do not know whether 𝓕_1 = 𝓕_2.
- No explicit member of 𝓦∖𝓕_2 is given; the existence proof is by connectedness and compactness.
- No intrinsic description of the members of 𝓦 (for example by smoothness or by their surface area measures).
- For bodies of revolution in R³: it is not proved in this file that the orbit of Theorem 1 converges to the ellipsoid as k → +∞, nor that the
  ellipsoids and the cylinders are the only solutions of Π²K = cK in this class. [A8] Both are proved, for bodies of revolution in R^n and every n ≥ 3, in the second part,
  `CONSTRUCTOR-2-revolution.md` (audited, reconstructed).

## 8. Relation to the literature

- W. Weil's theorem is used only for the comparison (it is quoted in the paper of Bourgain and Lindenstrauss); it is not used in the proofs.
- Lemma 1 (the surface area measure of a zonoid in terms of its generating measure) is standard; a proof is included. Lemma 6 is
  R. Schneider's inequality, as quoted in C. Saroglou, A. Zvavitch, J. Funct. Anal. 272 (2017), 613–630, arXiv:1511.03381, (1); a
  proof is included.
- Saroglou–Zvavitch, Theorem 1.1: if the curvature function of K is close to 1 in L^∞ after a linear map, then Π^mK tends to the
  ball. So the ball attracts; here the cylinder repels. M. Ivaki, arXiv:1610.03796: near the ball in C² only ellipsoids solve
  Π²K = cK. F. Mielke-Sulz, arXiv:2609.13517 (September 2026, unrefereed, written with AI support by its own note): among bodies of
  revolution P is minimal only for ellipsoids. None of these papers considers the range of the iterates.
- [A7] N108 of the public repository `paatai/nazarov-problems`, "Fixed points of the projection body operator in R³: finitely many atoms, bodies of revolution and a scalar
  equation" (AI-generated, checked by AI audits, not refereed; first write-up 9 December 2026, version 4 of the paper 10 December 2026; introduction and statements read by me). It
  contains, before this file: the product formula Π(K×L) = |L|ΠK × |K|ΠL that is used in Section 5 for n > 3 (Proposition "product formula"; called elementary there); ΠK = TK ⇒ Π²K = cK (here Lemma 6 and Section 1); and
  a first-order version of the instability of the cylinder in R³ (Proposition D: an explicit positive operator L with ‖L^k‖ ≥ (4/π)^k; for n = 3 our Lemma 5 is a nonlinear version of this, uniform
  in a neighbourhood). It also proves: if ΠK = TK in R³ and the generating measure of K has finitely many atoms, then K is strictly convex or a linear image of a prism C × [−1,1] (Theorem A).
  It does not consider the range of the iterates (question 2) or two-sided orbits.
- [A5] C. Saroglou, arXiv:1409.4347 (Adv. Appl. Math. 67 (2015)): for zonoids K in R³, Π²K ⊂ 8|K|K, with equality in the constant only for cylinders over symmetric planar bodies (Theorem 1.2 there),
  and, quoted from his paper in Mathematika 57 (2011), P(K) ≤ 8. So the cylinder C, with P(C) = 8, maximizes P on the range of Π. This fits its role as the
  source of the orbits.
- [A5] The minimum of P (Petty's conjecture), all 2026 preprints, not refereed: S. Chen, Y. Feng, Y. Li, D. Xi, L. Xu, n = 3, doi 10.5281/zenodo.21828434 (abstract and introduction read); OpenAI, n ≥ 4, 24 September 2026,
  github.com/openai/math (AI-generated; introduction read); for bodies of revolution also F. Dorrek, https://felixdorrek.com/writing/petty-conjecture (August 2026, with AI systems; the page leaves the publication to
  Mielke-Sulz). They determine the minimizers of P, not the solutions of Π²K = cK, and say nothing about ranges of iterates.
- [A5] O. Ortega-Moreno, F. Schuster, arXiv:2104.11552, and O. Ortega-Moreno, arXiv:2112.03729: near the unit ball, balls are the only solutions of Φ²K = αK for regular even Minkowski valuations Φ that commute with rigid
  motions. Local results.
- [A5] Other operators, not to be confused with Π: the *polar* projection body (Y. Zhang, arXiv:2611.17926, abstract read; S. Chen, hexagonmath.org 2611.00401, listed in `AUDIT.md`), and intersection operators (Y. Lin, Z. Tang,
  arXiv:2611.23812, abstract read).
- The remark that question 1 is contained in the classification of Π²K = cK (by Schneider's inequality) is in the sweep X2 of this
  hunt (entry P069) and is not claimed here.

## 9. Numerical illustration (not part of the proof)

`check_cylinder.py` iterates the map for bodies of revolution on a grid in log(r/z), starting from the cylinder with a tiny mass
added in the middle (`check_cylinder.out`). [A2] In this run the functional ∫√(rz)dS_K grows by the factor 1.352 per step at first
(√π·m = Γ(3/4)/Γ(5/4) = 1.35196), and after about 60 steps the body is close to an ellipsoid. This is not a general fact: for the functional without the cut-off in φ_M there are bodies
arbitrarily close to C for which it decreases in one step (a cylinder with two very flat cones on its faces; numerical, `AUDIT.md`, Section 4, item 7). The proof uses φ_M with a fixed M and is not affected.
The run suggests that the orbits of Theorem 1 join the cylinder to the ball; for bodies of revolution this is proved in part 2 [A8].

## Corrections after the audit (22 December 2026)

None of them touches a step of the proofs. The numbers 1–6 are those of `AUDIT.md`, Section 6; 7 and 8 come from `AUDIT-2.md`, Section 8, and from part 2. A first round
(09:31 UTC) corrected items 1 and 2 (constant) and the heading of Theorem 2; the other items were put into the text at 10:38 UTC, with marks.

| Mark | What was changed |
|---|---|
| [A1] | Section 7: "true for n ≤ 2" is replaced by "true for n = 2". |
| [A2] | Section 9: 1.35209 is replaced by 1.35196. The sentence on the growth of ∫√(rz)dS_K refers only to the run shown there; without the cut-off it is false in general. |
| [A3] | Section 1, (F4): "homogeneity" is added, as in (F3). |
| [A4] | Theorem 2 is called a reformulation, not an answer to question 2 (heading, status lines, Section 7). The refuted statement is called "the extension of Weil's equivalence". |
| [A5] | Section 8: the missing literature is added. |
| [A6] | Section 7: for n > 3 the examples are ℓ_∞-sums of a three-dimensional space and ℓ_∞^{n−3}. |
| [A7] | Section 8: credit to N108 (product formula; first-order instability of the cylinder; Theorem A). |
| [A8] | Sections 7 and 9: pointer to part 2, which proves the two statements on bodies of revolution that were left open here. |

Scope: neither of the two questions is answered. Theorem 1 separates the two classes. It is an existence proof without an explicit example.
