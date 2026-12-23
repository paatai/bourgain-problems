<!-- Blind reconstruction: P218, localization of all eigenfunctions for d = 1 and every hopping (Lemma 42, used for Theorem H).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3ce22679-9a0c-5636-a766-c2e001d05bff) that saw only the statement (no hint), not our proof; last part sent 18:40 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

FINAL REPORT, localization for d = 1 (blind). Part 1 of 2.

VERDICT
(a): RECONSTRUCTED (true), with explicit constants C = 3(2|ε|+V_*)D_0, μ = 1/(1024 D_0²(V_*+64|ε|)²).
(b): RECONSTRUCTED (true), with the same constants, for two intervals and for ℓ²(Z), including pure point spectrum and exponential decay of all eigenfunctions almost surely.
Complete proof (Kunz-Souillard method, proved from scratch, no localization theorem quoted). Different laws do no harm; an arbitrary bounded deterministic background changes only C, not μ (Remark 2). No gap known. The complete text of BLIND-LOC.md follows in 2 consecutive parts.

----- BLIND-LOC.md, part 1 of 2 -----
# BLIND-LOC: localization for d = 1, independent potentials that need not be identically distributed

Statement saved: Tue Dec 22 06:31:08 PM UTC 2026

## 0. The statement, word for word

SETTING. d = 1. V = (V_x), x in Z, independent real random variables; V_x has a density bounded by D_0, and |V_x| <= V_*. They need NOT be identically distributed. ε ≠ 0 is a real number of ANY size. For a finite interval Λ = [a,b] in Z let H_Λ = ε(u_{x-1} + u_{x+1}) + V_x u_x on l^2(Λ) with zero boundary conditions, and let ψ_n, n = 1,...,|Λ|, be its real normalized eigenfunctions (the spectrum is simple).

STATEMENT. (a) There are C, μ > 0, depending only on ε, D_0, V_*, such that for every finite interval Λ and all x, y in Λ
   E Σ_n |ψ_n(x)||ψ_n(y)| <= C e^{-μ|x-y|}.
(b) The same holds for the operator on a union of two disjoint intervals that are not neighbours (then every eigenfunction lives on one of the two intervals, almost surely), and for H on l^2(Z) with its eigenfunctions φ_j: E Σ_j |φ_j(x)||φ_j(y)| <= C e^{-μ|x-y|}; in particular H has almost surely pure point spectrum with exponentially decaying eigenfunctions.
Essential: uniform in Λ, ALL eigenfunctions (all energies), every ε ≠ 0, no identical distribution.

===========================================================================

## 1. Result, and could it be false?

The statement is true, with explicit constants:
 (1.1)   C = 3(2|ε|+V_*)D_0,    μ = 1/(1024 D_0²(V_*+64|ε|)²).
Method: the classical idea of Kunz and Souillard. For an eigenfunction u the numbers (V_x) are expressed by the energy E and the ratios of neighbouring values of u; the Jacobian is explicit, and the expectation becomes an iterated integral with |x-y| factors of an operator that is a contraction in L²(R) (two steps at a time).
Why non-identical laws do no harm: the contraction needs only one property of each single density g: |∫g(v)e^{-iξv}dv| <= 1-κ for |ξ| >= π/32, with κ depending on D_0, V_*, ε only (Lemma 2). Position and shape of the support are irrelevant: a translation of g (also by the energy) changes only the phase. The bound D_0 excludes nearly
deterministic V_x (for D_0 -> ∞ the rate must tend to 0, and (1.1) does). |V_x| <= V_* is essentially used twice: for the length of the energy interval, and for large |ξ| in Lemma 2 (a bounded density on many short, equally spaced intervals would have |∫g e^{-iξv}| close to 1).

## 2. Conventions

WLOG ε = 1. (Uψ)(x) = (-1)^xψ(x) changes the sign of ε and not |ψ(x)|; dividing H by |ε| does not change the eigenfunctions. The new potential V/|ε| has densities bounded by D := |ε|D_0 and supported in [-K,K], K := V_*/|ε|. So from now on H_Λ = (u_{x-1}+u_{x+1})+V_xu_x, g_x is the density of V_x, 0 <= g_x <= D, g_x = 0 outside [-K,K].
Note 2KD >= 1. The norm in L²(R) is ||·||. For g ∈ L²: ||g_x||² <= D∫g_x = D. Put ρ_Λ(x,y) := EΣ_n|ψ_n(x)||ψ_n(y)|. ρ_Λ(x,x) = 1, and ρ_Λ is symmetric. We have to bound ρ_Λ(x,y) for x < y in Λ = [a,b]; N := b-a+1 >= 2.

## 3. The change of variables

For an eigenfunction u of H_Λ without zeros put r_j := u_{j-1}/u_j (a < j <= x) and l_j := u_{j+1}/u_j (x <= j < b); r_a := 0, l_b := 0. The equation H_Λu = Eu says
 (3.1)  V_j = E-r_j-1/r_{j+1} (a <= j < x),    V_x = E-r_x-l_x,    V_j = E-l_j-1/l_{j-1} (x < j <= b).
Let Φ be the map (E,(r_j),(l_j)) -> (V_j)_{j∈Λ} defined by (3.1) on R×(R∖{0})^{N-1}, a set of dimension N.

LEMMA 1. (i) For Lebesgue-almost all V ∈ R^Λ no eigenfunction of H_Λ has a zero in Λ; for these V the set Φ^{-1}(V) has exactly N points, one for each eigenvalue.
(ii) det DΦ = ± (Σ_{j∈Λ}u_j²/u_x²) · Π_{a<j<=x} r_j^{-2} · Π_{x<=j<b} l_j^{-2}, where u is the function with these ratios. It is never 0.
Proof. (i) u_a = 0 or u_b = 0 implies u = 0. Let u_j = 0, a < j < b. Then u_{j-1} ≠ 0 ≠ u_{j+1} (else u = 0), so E is a common eigenvalue of H_{[a,j-1]} and H_{[j+1,b]}. For fixed (V_i)_{i>j} the second operator has finitely many eigenvalues E, and for each E the set {(V_i)_{i<j} : det(H_{[a,j-1]}-E) = 0} is a null set
(zeros of a polynomial with the leading term Π_{i<j}V_i). Fubini. If no eigenfunction has a zero, the preimages of V are the pairs (eigenvalue, ratios of its eigenfunction), because by (3.1) a point of Φ^{-1}(V) gives an eigenfunction, unique up to a factor.
(ii) For fixed E, V_a,...,V_{x-1} is a triangular function of r_{a+1},...,r_x with diagonal derivatives ∂V_j/∂r_{j+1} = r_{j+1}^{-2}; in the same way V_b,...,V_{x+1} of l_{b-1},...,l_x with ∂V_{j+1}/∂l_j = l_j^{-2}. By the block formula det DΦ is ± the product of these numbers times
S := dV_x/dE, taken while all V_j, j ≠ x, are fixed. Along this curve normalise u_x = 1. Differentiating (H_Λ-E)u = 0 gives S·δ_x-u+(H_Λ-E)\dot u = 0. The scalar product with u, together with (H_Λ-E)u = 0, gives S = Σ_ju_j². ∎

Φ is smooth with invertible derivative, so for measurable f >= 0: ∫f(ξ)|det DΦ(ξ)|dξ = ∫_{R^Λ}Σ_{ξ∈Φ^{-1}(V)}f(ξ)dV. Take f = Π_jg_j(V_j)·|u_xu_y|/Σu_j² (a function of ξ through (3.1)). As |u_y/u_x| = Π_{x<=j<y}|l_j|, the sum Σu_j² cancels, and we get the exact formula
 (3.2)  ρ_Λ(x,y) = ∫dE∫Π_{a<j<=x}dr_j r_j^{-2} ∫Π_{y<=j<b}dl_j l_j^{-2} ∫Π_{x<=j<y}dl_j |l_j|^{-1} Π_{j∈Λ}g_j(V_j),    V_j as in (3.1).
If the integrand is not 0, then all |V_j| <= K, and E is an eigenvalue of H_Λ, so |E| <= 2+K. We may restrict the E-integral to |E| <= 2+K.

## 4. The two kinds of steps

Fix E. For a density g let (K_gf)(s) := ∫g(E-l-s)f(l)dl, and (Uf)(l) := |l|^{-1}f(1/l). U is unitary on L²(R) (substitution s = 1/l), U² = 1. As K_gf(s) = (g*f)(E-s), ||K_gf|| <= ||f||.
Outer steps. If m is a probability measure on R, then l' -> l'^{-2}∫g(E-l-1/l')m(dl) is a probability density (substitution s = 1/l' and ∫g(E-l-s)ds = 1).
So integrating in (3.2) successively over r_{a+1},...,r_{x-1} (with g_a,...,g_{x-1}, starting from r_a = 0) gives a probability measure F(dr_x) (F = δ_0 if x = a); and over l_{b-1},...,l_{y+1} (with g_b,...,g_{y+1}, starting from l_b = 0) gives a probability measure G(dl_y) (G = δ_0 if y = b).
Inner steps. The next integration, with g_y and the weight |l_{y-1}|^{-1}, gives the function h_{y-1} := U[∫g_y(E-l-·)G(dl)] of l_{y-1}; ||h_{y-1}|| <= ||g_y|| <= D^{1/2} (Minkowski). The following ones give h_{j-1} := UK_{g_j}h_j, j = y-1,...,x+1. At the end
 (4.1)  inner integral in (3.2) = ∫h_x(l)[∫g_x(E-r-l)F(dr)]dl <= ||h_x||·||g_x|| <= D^{1/2}||h_x||,    h_x = UK_{g_{x+1}}UK_{g_{x+2}}...UK_{g_{y-1}}h_{y-1}   (y-x-1 factors UK).

## 5. The contraction

κ := (4D(K+64))^{-2}. As 2DK >= 1, κ <= 1/4. \hat f(ξ) = ∫f(v)e^{-iξv}dv.
LEMMA 2. Let g be a probability density, g <= D, g = 0 outside [-K,K]. Then |\hat g(ξ)| <= 1-κ for all |ξ| >= π/32.
Proof. g is real, so let ξ >= π/32, and let \hat g(ξ) = |\hat g(ξ)|e^{-iα}. Then 1-|\hat g(ξ)| = ∫g(v)(1-cos(ξv-α))dv. Let 0 < t <= π/2 and B := {v ∈ [-K,K] : dist(ξv-α,2πZ) < t}. B is contained in the union of at most (Kξ+t)/π+1 <= Kξ/π+2 intervals of length 2t/ξ (their centres have the distance 2π/ξ), so
|B| <= 2t(K/π+2/ξ) <= (2t/π)(K+64). With t := π/(4D(K+64)) (<= π/2) we get |B| <= 1/(2D), ∫_Bg <= 1/2. Outside B the integrand is >= g(v)(1-cos t). So 1-|\hat g(ξ)| >= ½(1-cos t) = sin²(t/2) >= (t/π)² = κ. ∎

LEMMA 3. Let g, g' be as in Lemma 2 and E ∈ R. Then ||K_gUK_{g'}f|| <= q||f|| for f ∈ L²(R), with q := (1-κ/16)^{1/2} < 1.
Proof. Let P be the orthogonal projection onto the functions with \hat f = 0 for |ξ| > π/32. The Fourier transform of K_gf(s) = (g*f)(E-s) at ξ is e^{-iξE}\hat g(-ξ)\hat f(-ξ). So by Plancherel and Lemma 2 ((1-κ)² <= 1-κ)
 (5.1)  ||K_gf||² <= ||f||²-κ||(1-P)f||²,     ||(1-P)K_gf|| <= ||(1-P)f||.
If h = Ph, then |h(x)| <= (2π)^{-1}∫_{|ξ|<=π/32}|\hat h| <= (2π)^{-1}(π/16)^{1/2}(2π)^{1/2}||h|| = 32^{-1/2}||h||, hence
 (5.2)  (∫_{-1}^{1}|Ph|²dx)^{1/2} <= ¼||h||  for all h ∈ L².
Suppose that ||f|| = 1 and ||K_gUK_{g'}f||² > 1-κ/16. Let h := K_{g'}f, k := Uh. By (5.1) 1-κ/16 < ||K_gk||² <= ||k||²-κ||(1-P)k||² <= 1-κ||(1-P)k||², so ||(1-P)k|| < ¼. Also 1-κ/16 < ||k||² = ||h||² <= 1-κ||(1-P)f||², so ||(1-P)h|| <= ||(1-P)f|| < ¼.
With (5.2): (∫_{-1}^1|h|²)^{1/2} < ½ and (∫_{-1}^1|k|²)^{1/2} < ½. But ∫_{-1}^1|k(l)|²dl = ∫_{-1}^1l^{-2}|h(1/l)|²dl = ∫_{|s|>1}|h(s)|²ds. So ||h||² < ¼+¼ = ½, a contradiction to ||h||² > 1-κ/16 >= 63/64. ∎
Remark 1. In words: K_g loses norm unless f is nearly constant on the scale 1. h and Uh cannot both be nearly constant on that scale, because then h would have little mass in [-1,1] and little mass outside.
Remark 2. ||K_gUK_{g'}|| does not depend on E, nor on translations of g and g': with R_Ef(s) := f(E-s) and C_gf := g*f one has K_gUK_{g'} = R_EC_gUC_{\check g'}R_E, \check g'(v) := g'(-v), and a translation of g (of g') can be moved to the far left (right). So in κ one may replace K by half the length of the
 supports: if every g_x lives on some interval of length w, (1.1) holds with the same C and μ = 1/(1024D_0²(w/2+64|ε|)²). An arbitrary bounded deterministic background added to V changes only C, not μ.

## 6. Proof of (a)

Let n := y-x >= 1. In (4.1) group the factors in pairs: ||UK_gUK_{g'}|| <= q, ||UK_g|| <= 1. So ||h_x|| <= q^{⌊(n-1)/2⌋}D^{1/2}, the inner integral in (3.2) is <= Dq^{⌊(n-1)/2⌋} for every E, and
 (6.1)  ρ_Λ(x,y) <= 2(2+K)D q^{⌊(n-1)/2⌋}.
⌊(n-1)/2⌋ >= n/2-1, q^{-1} <= (64/63)^{1/2} < 3/2, and q^{1/2} = (1-κ/16)^{1/4} <= e^{-κ/64}. So ρ_Λ(x,y) <= 3(2+K)De^{-(κ/64)|x-y|}. This also holds for x = y, since ρ_Λ(x,x) = 1 <= 2KD. In the original units (2+K)D = (2|ε|+V_*)D_0 and
κ/64 = 1/(1024D²(K+64)²) = 1/(1024D_0²(V_*+64|ε|)²). This is (1.1). Λ and the individual laws do not appear in the constants. ∎

----- end of part 1 of 2 -----

FINAL REPORT, localization for d = 1 (blind). Part 2 of 2 (proof of (b), hostile rereading, numerical test, verdict).

----- BLIND-LOC.md, part 2 of 2 -----
## 7. Proof of (b)

7.1 Two intervals. Let Λ = Λ_1 ∪ Λ_2, not neighbours. Then H_Λ = H_{Λ_1}⊕H_{Λ_2}, and the two parts depend on independent families of V_x. For fixed (V_x)_{x∈Λ_2} the operator H_{Λ_2} has finitely many eigenvalues E, and det(H_{Λ_1}-E) ≠ 0 for almost all (V_x)_{x∈Λ_1} (as in Lemma 1(i)). So almost surely the two spectra are disjoint,
H_Λ has simple spectrum, and every eigenfunction is an eigenfunction of one part, extended by 0. Hence Σ_n|ψ_n(x)||ψ_n(y)| is the sum for Λ_i if x, y ∈ Λ_i, and 0 if x, y are in different intervals. (a) gives the claim with the same C, μ. (The same for any number of intervals.)

7.2 The line: correlator bound. Let R := 2|ε|+V_* >= ||H||, H_L := H_{[-L,L]} extended by 0 to ℓ²(Z). H_L -> H strongly (H_Lu = Hu for finitely supported u and large L, ||H_L|| <= R), so p(H_L) -> p(H) strongly for polynomials p, and f(H_L) -> f(H) strongly for f ∈ C([-R,R]) (Weierstrass).
Let μ_{xy} be the real spectral measure μ_{xy}(B) = <δ_x,1_B(H)δ_y>, and Q(x,y) := |μ_{xy}|([-R,R]) its total variation. For f ∈ C([-R,R]), |f| <= 1, and |x|,|y| <= L we have |<δ_x,f(H_L)δ_y>| = |Σ_nf(E_n)ψ_n(x)ψ_n(y)| <= Q_L(x,y) := Σ_n|ψ_n(x)||ψ_n(y)| (eigenfunctions of H_{[-L,L]}). So |<δ_x,f(H)δ_y>| <= liminf_LQ_L(x,y).
The supremum over f (a countable dense set of f is enough, so Q is measurable) is Q(x,y) by the Riesz theorem. Fatou's lemma and (a) give
 (7.1)  E Q(x,y) <= liminf_L E Q_L(x,y) <= Ce^{-μ|x-y|}.
Moreover |<δ_x,f(H)δ_y>| <= Q(x,y) for every Borel function f with |f| <= 1. Put A := Σ_{x,y∈Z}⟨y⟩^{-2}e^{μ|x-y|/2}Q(x,y), ⟨y⟩ := 1+|y|. By (7.1) E A <= CΣ_y⟨y⟩^{-2}Σ_xe^{-μ|x-y|/2} < ∞. So A < ∞ almost surely. Fix such a V:
 (7.2)  Q(x,y) <= A⟨y⟩²e^{-μ|x-y|/2} for all x, y.

7.3 Pure point spectrum. Let 𝒫 be the (countable) set of eigenvalues of H and P_c := 1_{R∖𝒫}(H). Fix y. For each x the complex measure B -> <δ_x,1_B(H)P_cδ_y> has no atoms, so by Wiener's theorem T^{-1}∫_0^T|<δ_x,e^{-itH}P_cδ_y>|²dt -> 0. On the other hand e^{-itλ}1_{R∖𝒫}(λ) is a Borel function of modulus <= 1, so |<δ_x,e^{-itH}P_cδ_y>| <= Q(x,y) for all t. For every ℓ
   ||P_cδ_y||² = ||e^{-itH}P_cδ_y||² <= Σ_{|x|<=ℓ}|<δ_x,e^{-itH}P_cδ_y>|² + Σ_{|x|>ℓ}Q(x,y)².
Average over t ∈ [0,T], let T -> ∞: ||P_cδ_y||² <= Σ_{|x|>ℓ}Q(x,y)², and this tends to 0 for ℓ -> ∞ by (7.2). So P_cδ_y = 0 for all y, P_c = 0: H has pure point spectrum.

7.4 Eigenfunctions. The eigenvalues of H are simple (if u, u' ∈ ℓ² solve Hu = Eu, Hu' = Eu', the Wronskian u_xu'_{x+1}-u_{x+1}u'_x is constant and tends to 0). So μ_{xy} = Σ_jφ_j(x)φ_j(y)δ_{E_j} and Q(x,y) = Σ_j|φ_j(x)||φ_j(y)|. (7.1) is the assertion E Σ_j|φ_j(x)||φ_j(y)| <= Ce^{-μ|x-y|}, with the constants (1.1).
Let y_j be a site at which |φ_j| is maximal. By (7.2), for all x: |φ_j(x)| <= A⟨y_j⟩²|φ_j(y_j)|^{-1}e^{-μ|x-y_j|/2}. So almost surely all eigenfunctions decay exponentially. ∎

7.5 Remark (only a polynomial factor in the centre). |φ_j(x)|² <= |φ_j(x)||φ_j(y_j)| <= A⟨y_j⟩²e^{-μ|x-y_j|/2}. So for m = C'(1+log⟨y_j⟩), C' = C'(A,μ), at least half of Σ_xφ_j(x)² = 1 lies in {|x-y_j| <= m}, and therefore |φ_j(y_j)|² >= 1/(2(2m+1)).
With 7.4: |φ_j(x)| <= A'⟨y_j⟩²(1+log⟨y_j⟩)^{1/2}e^{-μ|x-y_j|/2} for all x and j, with one random constant A' < ∞.

## 8. Hostile rereading

1. All energies and all eigenfunctions: (3.2) is an exact identity that contains every eigenvalue once (Lemma 1); E runs through the complete interval |E| <= 2+K, and the contraction is uniform in E. No energy is excluded, no Wegner or multi-scale estimate is used.
2. Zeros of eigenfunctions: only a null set of potentials (Lemma 1(i)); there the ratios are undefined, but it does not contribute.
3. Uniformity in the laws: Lemma 2 is explicit in D and K for each single density; no compactness argument, no regularity of g, no lower bound of g, no common support is used.
4. Uniformity in Λ: the steps outside [x,y] have norm 1 in L¹ and cost nothing. The passage L¹ -> L² costs one factor D^{1/2} at y and one at x. Nothing else depends on Λ.
5. One step alone does not suffice: ||K_g|| = 1 (functions that are nearly constant on long intervals). The gain comes from two steps with U between them (Lemma 3); hence the exponent ⌊(n-1)/2⌋, which is 0 for n = 1, 2, and (1.1) is correct there, too.
6. The integrals: all integrands are >= 0 (Tonelli). h_j ∈ L² need not be integrable (h(l) ~ c/|l| at infinity is possible), but it is always integrated against L² functions (g_j ∈ L²).
7. In (b) no ergodicity is used (it is not available for different laws): only strong convergence, Riesz, Fatou, Wiener's theorem. The spectrum of H as a set may be random; this does not matter.
8. "Not neighbours" is needed in the first part of (b): for neighbouring intervals the operator on the union does not split; then the union is one interval and (a) applies.
9. Order of magnitude of (1.1): μ ~ c/(D_0ε)² for large |ε|. D_0^{-2} is comparable with the smallest possible variance of V_x, and variance/ε² is the known size of the Lyapunov exponent for weak disorder. So the dependence on ε and D_0 is of the right form; only the number 1/1024·64^{-2} is bad.

## 9. Numerical test (one core, about 4 minutes in total; not part of the proof)

(i) Formula (3.2), ε = 1, Λ = {0,...,4}, five different smooth densities on [-1.6,-0.4], [1,3], [-0.2,0.8], [-2.8,-1.2], [-0.2,2.2]. Iterated integrals against Monte Carlo (400000 samples, standard error 0.0001):
   (x,y) = (0,1): 0.60126 / 0.60124;   (0,4): 0.23389 / 0.23389;   (1,3): 0.33079 / 0.33078;   (2,3): 0.60665 / 0.60659;   (1,4): 0.35289 / 0.35292.
 (A first run with only 24 quadrature nodes per integration was off by up to 2 percent; with 96 and 192 nodes the values are stable up to 0.0001 and agree with Monte Carlo.) Lemma 1(ii) against finite differences at 200 random points: relative error 10^{-9}.
(ii) ||K_gUK_{g'}|| for uniform densities on intervals of length 1, 2, 4, 8 (power iteration): 0.991, 0.963, 0.873, 0.699; the same four digits for three different choices of E and of the positions of the intervals, as in Remark 2. The proved q is much closer to 1, but correct.
(iii) max_xρ_Λ(x,x+n), V_x uniform on [c_x,c_x+w_x], c_x ∈ {-3,0,1.5,2} in an irregular deterministic order, w_x ∈ {1,2}:
   ε = 1, 240 sites, 300 samples: n = 10: 0.27, n = 20: 0.10, n = 40: 1·10^{-4}, n = 80: 1·10^{-7}, n = 120: 2·10^{-13};
   ε = 3, 900 sites, 60 samples: n = 100: 0.15, 200: 0.072, 300: 0.032, 400: 0.020, 600: 0.0089, 800: 0.0034 (rate about 0.005). Exponential decay in both cases, slower for large ε, as expected. (The averages are heavy tailed, so the very small values are only rough.)

## 10. Verdict

(a): RECONSTRUCTED, with C = 3(2|ε|+V_*)D_0 and μ = 1/(1024D_0²(V_*+64|ε|)²), for every ε ≠ 0, every finite interval, independent V_x with arbitrary different laws.
(b): RECONSTRUCTED, with the same constants, for two intervals and for ℓ²(Z), including pure point spectrum and exponential decay of all eigenfunctions almost surely.
No gap known. The method is the classical one of Kunz and Souillard (1980), recalled from textbook knowledge and proved here completely; quoted are only standard facts of analysis (area formula, Plancherel, Riesz, Fatou, Wiener's theorem on Fourier transforms of measures). No repository, no web search, no git, no other agents.
Time (UTC, 22 December 2026): statement saved 18:31, proof written 18:32, numerical test and rereading until 18:39.

----- end of part 2 of 2 (end of BLIND-LOC.md) -----
