# P069, second part — spaces whose ball is a linear image of a body of revolution: question 1 answered in this class, question 2 described through the iteration [C3]

Status of this file (AI-generated, not peer reviewed): audited by an AI referee, VALID WITH MINOR FIXES (`AUDIT-2.md`, text only);
RECONSTRUCTED from the statement alone by another AI agent (`BLIND-2-revolution.md`). The fixes were put in on 22 December 2026; they are
marked [C1]–[C7] in the text and listed at the end ("Corrections after the audit"). No proof was changed.
Written 22 December 2026 (about 08:44–08:51 UTC). Verdict proposed: PARTIAL-CLAIM. In one natural infinite-dimensional class of
spaces, in every dimension n ≥ 3, question 1 is answered; for question 2 the spaces of type (iii) in Theorem 3 are described only
through the iteration, and none of them is known explicitly [C3]. The general questions stay open.
This file is self-contained. It does not use `CONSTRUCTOR.md` (first part). Its Theorem 3 contains Theorem 1 of the first part, in a
stronger form and with another proof.

## 0. The questions

J. Bourgain, J. Lindenstrauss, *Projection bodies*, LNM 1317 (1988), Section 1, Remark (v) (text as recorded in the
problem sheet; Z(K) is the projection body, written ΠK below):

> "This method of proof breaks down if we pass to general convex bodies. This leads to some interesting open questions in
> the isometric theory of Banach spaces (which we did not study). For which Banach space X is the space isometric to Y
> where B_Y = Z(B_X)? For which Banach space X is B_X = Z(Z(⋯(Z(K_k)))) [k-fold] for some body K_k and every
> k = 1, 2, …?"

I call them question 1 and question 2. Known before (as far as I could find, see NOTE.md): Weil (1971) answers both for
polytopes. For the equation Π²K = cK and bodies that are not polytopes there are local statements near the ball (Ivaki;
Saroglou–Zvavitch; Ortega-Moreno–Schuster), and for R³ the results of problem N108 of the public repository `paatai/nazarov-problems`
(9–10 December 2026), which already treats bodies of revolution [C1]. The first version of this file overlooked N108 and said that only local statements were
known; that was wrong. Section 0.1 says what N108 contains and what is new here. The paper arXiv:2302.11973 says: "The global classification of fixed
points of Π_i² has only been settled in the polytopal case by Weil [66] and in the 1-homogeneous case by Schneider [53]."

**Definitions.** n ≥ 3 and m := n − 1 ≥ 2. A convex body is a compact convex set with interior points. A *body of revolution*
is a convex body that is invariant under all rotations about some line (the axis). A *cylinder* is a right circular cylinder,
that is, a translate of g{(y,z) ∈ R^m × R : |y| ≤ ρ, |z| ≤ h}, g orthogonal. P(K) := |ΠK| / |K|^{n−1} (Petty's product); it is
invariant under affine maps.

**Theorem 1 (question 1).** Let n ≥ 3 and let K ⊂ R^n be a body of revolution. The following are equivalent.
 (a) Π²K = cK for some c > 0.
 (b) Π^i K = A K for some i ≥ 1 and some A ∈ GL(n).
 (c) K is an ellipsoid with centre 0 or a cylinder with centre 0.
Moreover [C2], Π²K is homothetic to K (that is, Π²K = cK + v for some c > 0, v ∈ R^n) if and only if K is an ellipsoid or a cylinder, with
arbitrary centre. (This is the form of the question in W. Weil's Problem 1.44 of the AIM list. Proof: if Π²K = cK + v, then K' := K + v/c satisfies
Π²K' = Π²K = cK', and K' is a body of revolution, so (c) holds for K'. Conversely, if K − w is as in (c), then Π²K = Π²(K − w) = c(K − w) = cK − cw.)

**Theorem 2 (iterates).** Let n ≥ 3 and let K ⊂ R^n be a body of revolution that is not a cylinder. Then Π^k K → B_2^n in the
Banach–Mazur distance as k → ∞. (If K is a cylinder, every Π^k K is a cylinder.)

**Theorem 3 (question 2).** Let n ≥ 3, and let X be an n-dimensional normed space whose unit ball is a linear image of a body of
revolution. Then X has the property of question 2 if and only if one of the following holds:
 (i) X = ℓ_2^n; (ii) X = ℓ_2^{n−1} ⊕_∞ R;
 (iii) there is a sequence (X_j)_{j∈Z} of such spaces with X_0 = X, such that X_{j+1} is isometric to the space with unit
 ball Z(B_{X_j}) for every j ∈ Z, and X_j → ℓ_2^{n−1} ⊕_∞ R as j → −∞, X_j → ℓ_2^n as j → +∞ (Banach–Mazur distance).
In case (iii) the sequence is unique up to isometry and the X_j are pairwise not isometric. For every number v with
P(B_2^n) < v < P(B_2^{n−1} × [−1,1]) there is a space of type (iii) with P(B_X) = v; so there are uncountably many of them up to
isometry.

In words: among these spaces the answer to question 1 is "exactly ℓ_2^n and ℓ_2^{n−1} ⊕_∞ R", and the answer to question 2 is
"these two, and the spaces on the complete orbits that lead from the second one to the first one".

**How much Theorem 3 says [C4].** No space of type (iii) is known explicitly. Π is injective on origin-symmetric bodies, up to linear maps
(Aleksandrov's theorem, see (6.1)); therefore "k-fold projection body for every k" means the same as "has a complete backward orbit" for every space,
and this part of (iii) is close to a restatement of the question. The content of Theorem 3 is that the orbit comes from
ℓ_2^{n−1} ⊕_∞ R and goes to ℓ_2^n, and that there are such orbits (uncountably many spaces).

### 0.1 Remark on credit, and what is new [C1]

*Petty's inequality.* For K = the ball, Proposition 3 below is Petty's inequality for bodies of revolution. This is a theorem of
F. Mielke-Sulz (arXiv:2609.13517, September 2026), whose proof also ends with Hölder's inequality; it was found independently, with AI
systems, by F. Dorrek (named there; https://felixdorrek.com/writing/petty-conjecture, August 2026).

*N108.* "Fixed points of the projection body operator in R³: finitely many atoms, bodies of revolution and a scalar equation", problem N108
of the public repository `paatai/nazarov-problems`; AI-generated, checked by AI audits and blind reconstructions, not refereed. First write-up:
9 December 2026 (`targets/projection-body-fixed-points/constructor_A.md`, commit feaf5aa7); version 4 of the paper: 10 December 2026
(`paper/projection-body-fixed-points/main.tex`, commit 16c1e99a). I have read the introduction (all statements), the paragraphs "Dynamics" and "Open problems", and
Theorem G2 of the later note `constructor_G.md` (commit 0de484ee). I have not checked its proofs. It does not treat question 2. It contains:

| N108 | Here |
|---|---|
| Proposition (all dimensions): ΠK = TK with T linear implies Π²K = cK with c = vol(ΠK)/vol(K) | Theorem 1, (b) ⇒ (a), for i = 1 |
| Theorem C (R³): a body of revolution with Π²K = cK is strictly convex or a cylinder (up to diag(α,α,β)) | Proposition 5 for n = 3; so Proposition 5 is new only for n ≥ 4 |
| Theorem F (R³): a zonoid of revolution with ΠZ = TZ and absolutely continuous generating measure is an ellipsoid if the density (in the variable v_3², after normalization) is a polynomial, or has a monotone running mean, or if the body is close to the ball (L^p bound, p > 2) | special cases of Corollary 4(i) |
| Lemma S, *open there* (R³): a strictly convex zonoid of revolution with ΠZ = diag(a,a,b)Z is an ellipsoid; the same question for Π²Z = cZ | follows from Corollary 4(i) (all n ≥ 3, for Π²Z = cZ, no assumption on the density) |
| Proposition D (R³): the cylinder is unstable to first order under strictly convex perturbations | Lemma 6 is a nonlinear version, uniform in a neighbourhood, for all n ≥ 3 |
| "Dynamics" (R³, conditional on Lemma S for Π²): every orbit of the normalized map converges to the ball or to the cylinder | first half of the proof of Theorem 2; here unconditional, for all n ≥ 3, and the cylinder is excluded as a limit |
| Conjecture: the solutions are the linear images of products of segments, origin-symmetric planar bodies and balls | Theorem 1 confirms it for bodies of revolution |
| Theorem A (R³, no symmetry): if ΠK = TK and the generating measure of K has finitely many atoms, then K is strictly convex or a linear image of a prism C × [−1,1] | not contained in this file; it is progress on question 1 beyond rotational symmetry |
| Theorem G2 (note, marked there as not audited; all dimensions ≥ 3): L ⊂ K, Π²K = cK, Π²L = cL with the same c ⇒ L = K | not used here; with the inscribed cylinder it also gives Proposition 5 for all n ≥ 3 (see the second proof in Section 4) |

*New here, as far as I can tell:* (1) the solutions without a flat top are ellipsoids (Proposition 3 and Corollary 4(i)), for every n ≥ 3; for n = 3 this is
the case that N108 left open; (2) Theorem 1 for n ≥ 4, and with Π^iK = AK for all i; (3) Theorem 2, unconditionally; (4) Theorem 3. The key point of (1) is that the argument for Petty's inequality works at an *arbitrary*
solution of Π²K = cK without a facet orthogonal to the axis, because |ΠK|^{1/(n−1)} is a convex function of the slope of the profile. So critical points are
minimizers. Solutions with such a facet are excluded by a different argument (Section 4).

## 1. Preparations

### 1.1 Standard facts

(S1) h_{ΠK}(x) = ½ ∫ |x·ν| dS_K(ν), S_K = surface area measure. ΠK is origin-symmetric, Π(K+v) = ΠK, Π(λK) = λ^{n−1} ΠK, and
Π(AK) = |det A| A^{−T} ΠK for A ∈ GL(n). Hence Π²(AK) = |det A|^{n−2} A Π²K.
(S2) Π is continuous in the Hausdorff metric.
(S3) (Aleksandrov) If K, K' are origin-symmetric and ΠK = ΠK', then K = K'.
(S4) (Schneider) P(ΠK) ≤ P(K), with equality if and only if Π²K is homothetic to K. Proof: by Fubini,
n|ΠK| = ∫h_{ΠK} dS_{ΠK} = ∫h_{Π²K} dS_K ≥ n|K|^{(n−1)/n} |Π²K|^{1/n}, by Minkowski's first inequality, with equality only for
homothetic bodies; take n-th powers and divide.
(S5) If h_L is differentiable at u ≠ 0, then L has exactly one boundary point with outer normal u, namely ∇h_L(u).

### 1.2 The profile

Write x = (y,z), y ∈ R^m, z ∈ R. D = open unit ball of R^m, κ_m = |D|, ω_y = y/|y|. σ = surface measure on S^{m−1} (total mass mκ_m).
e is a fixed unit vector of R^m.

Let 𝒮 be the set of origin-symmetric bodies of revolution K with axis Re_n whose projection to R^m is the closed ball D̄. Then
K = {(y,z): |y| ≤ 1, |z| ≤ f(|y|)}, where f: [0,1] → [0,∞) is concave, nonincreasing and continuous. (Rotations about the axis act on
the horizontal sections, which are therefore balls; symmetry in 0 then gives symmetry in z.) Put

 p := −f' ≥ 0 (left derivative on (0,1), nondecreasing), b := f(1) ≥ 0, F := {y ∈ D : p(|y|) = 0}.

Up to a null set F is the ball of radius r_0 ∈ [0,1], and |F| = κ_m r_0^m. If r_0 > 0, then K has a facet orthogonal to e_n, and
r_0 is its radius; I say that K has a *flat top*. K is a cylinder if and only if r_0 = 1. Since ∫_0^1 p dr = f(0) − b < ∞, p(|y|) is
integrable on D. I write (p,b) for the data of K. Then

(1.1) |K| = 2∫_D f(|y|)dy = 2κ_m b + (2/m) ∫_D p(|y|) |y| dy,

because ∫_D ∫_{|y|}^1 p(s) ds dy = ∫_0^1 p(s) κ_m s^m ds = (1/m)∫_D p(|y|)|y|dy. The outer normal at (y, f(|y|)) is proportional to
(p(|y|)ω_y, 1), with area element (1+p²)^{1/2}dy; the lateral part |y| = 1, |z| < b has normal (ω,0) and area element 2b dσ(ω). So

(1.2) h_{ΠK}(η,ζ) = ∫_D |p(|y|) ω_y·η + ζ| dy + b ∫_{S^{m−1}} |ω·η| dσ(ω)

(the upper and the lower half give the same, by y → −y). Therefore

(1.3) ΠK = { ( ∫_D φ(y) p(|y|) ω_y dy + b∫ψ(ω) ω dσ, ∫_D φ dy ) : φ ∈ L^∞(D), ψ ∈ L^∞(S^{m−1}), |φ| ≤ 1, |ψ| ≤ 1 },

since the right side is convex and compact (weak* compactness) and has the support function (1.2). ΠK is an origin-symmetric body of
revolution. For |t| ≤ κ_m its section at height t is a closed ball of radius

(1.4) R_K(t) = max{ ∫_D φ X dy : |φ| ≤ 1, ∫_D φ dy = t } + bγ, X(y) := p(|y|) ω_y·e, γ := ∫_{S^{m−1}}|ω·e| dσ(ω),

and

(1.5) |ΠK| = κ_m ∫_{−κ_m}^{κ_m} R_K(t)^m dt.

**This is the key formula:** for fixed t, R_K(t) is a supremum of *linear* functions of (p,b).

### 1.3 Rearrangement, maximizers

Let U be a random variable with the law of |ω·e|, ω uniform on S^{m−1}, and U' an independent copy; E = expectation. As m ≥ 2, the law of U has
a density that is positive on (0,1) (it is const·(1−x²)^{(m−3)/2}); in particular U has no atoms. γ = mκ_m E U. Under dy/κ_m, |y| and ω_y are
independent, so |X| has the law of p(|y|)U with U independent of y. Hence the law of |X| (under dy) has no atoms in (0,∞), and
|{X = 0}| = |F|. X is symmetric: X(−y) = −X(y).

For s > 0 let t(s) := |{y ∈ D : |X(y)| < s}|. This function is continuous and nondecreasing, t(0+) = |F|, t(∞) = κ_m. For t ∈ (|F|, κ_m) let
τ(t) := min{s > 0 : t(s) = t} ∈ (0,∞), and τ(t) := 0 for 0 < t ≤ |F|. For every s > 0

(1.6) (0,t(s)) ⊂ {t ∈ (0,κ_m) : τ(t) < s} ⊂ (0,t(s)], so ∫_0^{κ_m} g(τ(t)) dt = ∫_D g(|X(y)|) dy for all Borel g ≥ 0.

(If |F| < t < t(s), then t(τ(t)) = t < t(s), so τ(t) < s. If τ(t) < s and t > |F|, then t = t(τ(t)) ≤ t(s).)

Define φ^t for |t| < κ_m: for t ∈ (|F|,κ_m) φ^t := sign(X + τ(t)); for t ∈ (−κ_m, −|F|) φ^t := sign(X − τ(|t|)); for |t| ≤ |F| φ^t := sign X on
D∖F and φ^t := t/|F| on F (if |F| > 0). By the symmetry of X, ∫φ^t = t in all cases; for t > |F|:
|{X > −τ}| − |{X < −τ}| = |{−τ < X ≤ τ}| = t(τ(t)) = t.

**Lemma 1.** (i) R_K(t) = ∫_D φ^t X dy + bγ for |t| < κ_m.
(ii) R_K is even, concave and continuous on [−κ_m,κ_m], positive on the open interval, constant (= R_0 := R_K(0) = max R_K) on [−|F|,|F|], and
R_K(κ_m) = bγ. For almost every t ∈ (0,κ_m), R_K'(t) = −τ(t).
(iii) For s > 0 the point (R_K(t(s))e, t(s)) is a boundary point of ΠK with outer normal (e,s).
[C6] (Two conventions for normals: here (e,s), so s is minus the slope dR/dt of the section radius as a function of the height; in Lemma 2 the normal is
(sω,1), so there s is the slope of the profile, height as a function of the radius.)

*Proof.* Let 0 ≤ t < κ_m, τ = τ(t) (τ(0) := 0). If |φ| ≤ 1 and ∫φ = t', then ∫φX = ∫φ(X+τ) − τt' ≤ ∫|X+τ| − τt'. For φ = φ^t, t' = t there is equality.
This gives (i) for t ≥ 0, and R_K(t') ≤ R_K(t) − τ(t)(t'−t) for all t', so −τ(t) is a supergradient of R_K at t; the last statement of (ii)
follows. For t < 0 use φ → −φ(−·), which also shows that R_K is even. Concavity and continuity: ΠK is a convex body (and R_K(κ_m) is the radius
of its top section; there only φ = 1 is allowed, and ∫X = 0). R_0 > 0 since ΠK has interior points, so R_K > 0 on the open interval by
concavity. (iii) The same computation with s instead of τ(t) and φ = sign(X+s), ∫φ = t(s), gives R_K(t') + st' ≤ R_K(t(s)) + s t(s) for all t'. ∎

### 1.4 The second projection body

**Lemma 2.** Let K ∈ 𝒮, R = R_K. For s > 0 and ω ∈ S^{m−1}, h_{Π²K} is differentiable at (sω,1). The boundary point of Π²K with outer normal
(sω,1) has distance

(1.7) ρ(s) = ½∫_{−κ_m}^{κ_m} R(t)^{m−1} ∫_{S^{m−1}} ω·e' sign(sω·e' − R'(t)) dσ(e') dt = mκ_m E[ U ∫_0^{κ_m} R(t)^{m−1} 1{τ(t) < sU} dt ]

from the axis, in the direction ω. The function ρ is continuous and nondecreasing on (0,∞). The base radius of Π²K (the radius of its
projection to R^m) is ρ(∞) = γ∫_0^{κ_m}R^{m−1}dt, and its flat top has radius ρ(0+) = γ|F|R_0^{m−1} (no flat top if |F| = 0). If p₂ denotes the slope
function of Π²K (minus the derivative of its profile function f₂; the index 2 stands for Π² [C6]), defined on (0,ρ(∞)), then ρ(p₂(r)) = r for almost every r with p₂(r) > 0, and

(1.8) |{y ∈ R^m : |y| < ρ(∞), p₂(|y|) < s}| = κ_m ρ(s)^m for all s > 0.

*Proof.* Let L = ΠK. The lateral boundary of L is {(R(t)e',t) : e' ∈ S^{m−1}, |t| < κ_m}, with outer normal proportional to (e',−R'(t)) and area
element R(t)^{m−1}(1+R'(t)²)^{1/2} dσ(e')dt. The rest of ∂L, up to a null set, are two discs with normals ±e_n. So for every Borel function g,
positively homogeneous of degree 1 and bounded on the sphere,

(1.9) ∫ g dS_L = ∫_{−κ_m}^{κ_m}∫_{S^{m−1}} g(e',−R'(t)) R(t)^{m−1} dσ(e')dt + κ_m (bγ)^m [g(e_n) + g(−e_n)].

Let x = (sω,1), s > 0. The set {ν : ν·x = 0} is S_L-null: for fixed t the set {e' : sω·e' = R'(t)} is σ-null since m ≥ 2, and e_n·x = 1.
So h_{ΠL}(x) = ½∫|x·ν|dS_L is differentiable at x with gradient ½∫ν sign(x·ν)dS_L(ν). The poles do not contribute to the horizontal part.
By rotation symmetry the horizontal part is a multiple of ω, and its component along ω is the first expression in (1.7). By Lemma 1 R'(±t) = ∓τ(t) for
a.e. t ∈ (0,κ_m), and ω·e'[sign(sω·e'+τ) + sign(sω·e'−τ)] = 2|ω·e'| 1{s|ω·e'| > τ} for σ-a.e. e'. This gives the second expression.
Continuity in s: for fixed t with τ(t) > 0 the event τ(t) = sU has probability 0. ρ(∞) is the limit of (1.7); the base radius is
h_{ΠL}(ω,0) = ½∫|ω·e'|R^{m−1}dσdt = γ∫_0^{κ_m}R^{m−1}dt, the same number. The radius of the flat top is the derivative of h_{ΠL} at e_n in the direction (ω,0)
(the directional derivative of a support function is the support function of the face), that is
½∫_{ν·e_n = 0}|ν·(ω,0)|dS_L + ½∫_{ν·e_n ≠ 0} sign(ν·e_n) ν·(ω,0)dS_L = γ|F|R_0^{m−1} + 0,
since R'(t) = 0 exactly for |t| < |F| (up to null sets) and ∫ω·e'dσ(e') = 0. By dominated convergence this is also ρ(0+) in (1.7).
Finally, for a.e. r the profile of Π²K is differentiable at r, and then (rω, f₂(r)) has the outer normal (p₂(r)ω,1); if p₂(r) > 0,
uniqueness of the boundary point with this normal gives ρ(p₂(r)) = r. Since the boundary point with normal (sω,1) has radius ρ(s), concavity gives
p₂ ≤ s on (0,ρ(s)) and p₂ ≥ s on (ρ(s),ρ(∞)), and {p₂ = s} is null, since an interval on which p₂ = s would give more than one boundary point with
this normal. This is (1.8). ∎

## 2. Solutions in normal form

Let K be a body of revolution with Π²K = cK. Then K = c^{−1}Π(ΠK) is origin-symmetric; its centroid 0 lies on the axis. After a rotation the
axis is Re_n, and after a linear map diag(α,…,α,1) we have K ∈ 𝒮; by (S1) the equation is preserved (with another c). Linear maps
diag(α,…,α,β) map centred ellipsoids of revolution and centred cylinders to such bodies. So for (a) ⇒ (c) it is enough to consider K ∈ 𝒮. Sections 3 and 4
show:

 r_0 = 0 ⇒ K is an ellipsoid; 0 < r_0 < 1 is impossible; r_0 = 1 means that K is a cylinder.

(c) ⇒ (b), (a): Π of a centred ellipsoid is a centred ellipsoid. For the cylinder with base radius ρ and half-height h, (1.2) (scaled) gives
h_{ΠK}(η,ζ) = κ_mρ^m|ζ| + γρ^{m−1}h|η|, so ΠK is the cylinder with base radius γρ^{m−1}h and half-height κ_mρ^m. So (b) holds with i = 1.
(b) ⇒ (a): P(K) ≥ P(ΠK) ≥ … ≥ P(Π^iK) = P(AK) = P(K), so P(ΠK) = P(K), and (S4) gives Π²K = cK + v; K = A^{−1}Π^iK is origin-symmetric, so v = 0.
In particular (c) ⇒ (a).

## 3. Solutions without a flat top are ellipsoids

**Proposition 3.** Let K ∈ 𝒮, Π²K = cK, r_0(K) = 0. Then for every M ∈ 𝒮

(3.1) ∫_{−κ_m}^{κ_m} R_M(t) R_K(t)^{m−1} dt ≥ (c/κ_m)|M|, with equality for M = K.

Consequently P(K) ≤ P(M) for all M ∈ 𝒮, and if P(M) = P(K), then R_M = λR_K with a constant λ > 0.

*Proof.* Let (p,b) be the data of K and (q,b') those of M; R := R_K. For a.e. y ∈ D the profile of K is differentiable at |y| and p(|y|) > 0; the boundary
point (y,f(|y|)) of K has the outer normal (p(|y|)ω_y,1). As Π²K = cK, Lemma 2 gives c|y| = ρ(p(|y|)), that is

 c|y| = ½∫_{−κ_m}^{κ_m} R(t)^{m−1} ∫_{S^{m−1}} ω_y·e' sign(p(|y|)ω_y·e' − R'(t)) dσ(e') dt for a.e. y ∈ D.

Multiply by q(|y|) and integrate over D (everything is absolutely integrable). In polar coordinates y = rω the integrand depends on (ω,e') only through
ω·e'; so we may fix e' = e and multiply by σ(S^{m−1}) = mκ_m:

 c∫_D q(|y|)|y|dy = ½mκ_m ∫_{−κ_m}^{κ_m} R(t)^{m−1} [ ∫_D q(|y|) ω_y·e sign(X(y) − R'(t)) dy ] dt.

By Lemma 1, R'(t) = −τ(t) for a.e. t > 0 and R'(t) = τ(|t|) for a.e. t < 0. Since |F| = 0, sign(X − R'(t)) = φ^t a.e. on D for a.e. t. So

(3.2) ∫_{−κ_m}^{κ_m} R^{m−1} [ ∫_D φ^t(y) q(|y|) ω_y·e dy ] dt = (2c/(mκ_m)) ∫_D q(|y|)|y| dy.

The base radius of Π²K = cK is c, so by Lemma 2

(3.3) γ∫_{−κ_m}^{κ_m}R^{m−1}dt = 2c.

Now φ^t is admissible in (1.4) for M: R_M(t) ≥ ∫_Dφ^t q(|y|)ω_y·e dy + b'γ. Multiply by R^{m−1} ≥ 0, integrate and use (3.2), (3.3), (1.1):

 ∫R_M R^{m−1} dt ≥ (2c/(mκ_m))∫_D q(|y|)|y|dy + 2cb' = (c/κ_m)|M|.

For M = K there is equality by Lemma 1(i); with (1.5) this says |ΠK| = c|K|. By Hölder's inequality and (1.5)

 (c/κ_m)|M| ≤ (∫R_M^m)^{1/m}(∫R_K^m)^{(m−1)/m} = κ_m^{−1}|ΠM|^{1/m}|ΠK|^{(m−1)/m}.

Insert c = |ΠK|/|K| and take the m-th power: P(K) = |ΠK|/|K|^m ≤ |ΠM|/|M|^m = P(M). If P(M) = P(K), there is equality in Hölder's inequality, so
R_M^m = λ^m R_K^m a.e., and R_M = λR_K by continuity. ∎

**Remark [C5]: the hypothesis r_0(K) = 0 cannot be dropped.** For K = the cylinder D̄ × [−1,1] inequality (3.1) is false. Here R_K = γ is constant and c = κ_mγ^m. Let M be the double
cone {|z| ≤ 1 − |y|}: q = 1, b' = 0, |M| = 2κ_m/(m+1). For Y := ω_y·e (the function X of M) one has ∫_{−κ_m}^{κ_m}φ^t(y)dt = 2 sign(Y(y)) |{|Y| < |Y(y)|}|, so by Lemma 1(i)
∫R_M dt = 2∫_D |Y(y)| |{|Y| < |Y(y)|}| dy = κ_m² E max(U,U'). So the quotient of the left side and the right side of (3.1) is (m+1)E max(U,U')/(2mE U). For n = 3 it is
3/π (E U = 2/π, E max(U,U') = 8/π²), for n = 4 it is 8/9 (U is uniform on (0,1)). Both are < 1. (Values found in the audit; the short derivation is mine.)
So Section 4 is needed.

**Corollary 4.** (i) If K ∈ 𝒮, Π²K = cK and r_0(K) = 0, then K is an ellipsoid.
(ii) P(B_2^n) ≤ P(M) for all M ∈ 𝒮, and P(B_2^n) < P(C) for the cylinder C := D̄ × [−1,1].

*Proof.* The ball B := B_2^n ∈ 𝒮 has no flat top, ΠB = κ_mB, and Π²B is a multiple of B. So Proposition 3 applies to B: this gives P(B) ≤ P(M) for all M ∈ 𝒮. Let K be as in
(i). Proposition 3 for K gives P(K) ≤ P(B), and for B it gives P(B) ≤ P(K). So P(K) = P(B) and R_K = λR_B, R_B(t) = (κ_m² − t²)^{1/2}. Hence ΠK is an
ellipsoid, and so is K = c^{−1}Π(ΠK). If P(C) = P(B), then R_C = λR_B; but R_C is constant (p = 0 for C). ∎

## 4. A solution with a flat top is a cylinder

**Proposition 5.** Let K ∈ 𝒮 and Π²K = cK. Then r_0(K) ∉ (0,1).

*Proof.* Suppose 0 < r_0 < 1. Then 0 < |F| = κ_mr_0^m < κ_m. Write R = R_K, D' := D∖F; p > 0 on D'.

*Step 1: the constant.* The flat top of cK has radius cr_0. By Lemma 2, cr_0 = γ|F|R_0^{m−1}. As γ = mκ_mE U,

(4.1) c = mκ_m² E[U] r_0^{m−1} R_0^{m−1}.

*Step 2: the equation near the flat top.* As in Section 3, c|y| = ρ(p(|y|)) for a.e. y ∈ D'. Subtract cr_0 = ρ(0+), which is the part of (1.7) with τ(t) = 0, i.e. t ≤ |F|:

(4.2) c(|y| − r_0) = Δ(p(|y|)) for a.e. y ∈ D', Δ(s) := mκ_m E[ U∫_{|F|}^{κ_m} R(t)^{m−1} 1{τ(t) < sU} dt ].

For s > 0 let N(s) := |{y ∈ D' : p(|y|) < s}|. By (4.2) |y| is determined by p(|y|) for a.e. y ∈ D'; so {y ∈ D' : p(|y|) = s} is null for every s > 0, and N is
continuous. N is nondecreasing and N(0+) = 0.

*Step 3: lower bound for Δ.* By (1.6), for s > 0

 |{t ∈ (|F|,κ_m) : τ(t) < s}| = t(s) − |F| = |{y ∈ D' : |X(y)| < s}| = E N(s/U').

If τ(t) < su with 0 < u ≤ 1, then t ≤ t(su) ≤ t(s), so R(t) ≥ R(t(s)). Therefore, with U, U' independent,

(4.3) Δ(s) ≥ mκ_m R(t(s))^{m−1} E[ U N(sU/U') ] ≥ mκ_m R(t(s))^{m−1} · ½E[max(U,U')] · N(s).

For the last step: N is nondecreasing and nonnegative, so E[U N(sU/U')] ≥ N(s) E[U 1{U ≥ U'}], and by symmetry E[U 1{U ≥ U'}] = ½E max(U,U').

*Step 4: lower bound for N.* Let y ∈ D' be a point where (4.2) holds, and s = p(|y|). As p is nondecreasing, {y' : r_0 < |y'| < |y|} ⊂ {y' ∈ D' : p(|y'|) ≤ s} up to a null set.
So, by (4.2), (4.3) and (4.1),

 N(s) ≥ κ_m(|y|^m − r_0^m) ≥ mκ_m r_0^{m−1}(|y| − r_0) = mκ_m r_0^{m−1} Δ(s)/c ≥ q(s) N(s),

 q(s) := m · ( E max(U,U') / (2 E U) ) · ( R(t(s))/R_0 )^{m−1}.

*Step 5: conclusion.* Since U is not constant, E max(U,U') > E U. As m ≥ 2, m E max(U,U')/(2E U) > 1. As s → 0, t(s) → |F| < κ_m and R(t(s)) → R(|F|) = R_0. So there is s_0 > 0 with
q(s) > 1 for 0 < s < s_0. By Step 4, N(p(|y|)) = 0 for a.e. y ∈ D' with p(|y|) < s_0. But {y ∈ D' : N(p(|y|)) = 0} is a null set: with s_1 := sup{s > 0 : N(s) = 0} (s_1 := 0 if there is no such s;
s_1 < ∞ since |D'| > 0) it is contained in {y ∈ D' : p(|y|) ≤ s_1}, which has measure N(s_1) = 0 by the continuity of N (and is empty if s_1 = 0). Hence p(|y|) ≥ s_0 for a.e. y ∈ D'.
Now let |y| → r_0 in (4.2) along such y: 0 ≥ Δ(s_0). As R > 0 on (|F|,κ_m), this forces |{t ∈ (|F|,κ_m) : τ(t) < s_0u}| = 0 for almost every value u of U, that is
|{y ∈ D' : p(|y|)|ω_y·e| < s_0u}| = 0. This is false for every u > 0, since |D'| > 0, p < ∞ and |ω_y·e| is arbitrarily small with positive probability. ∎

**Second proof of Proposition 5 [C7]** (from the audit, `AUDIT-2.md`, item 14; N108 uses comparisons of this kind in R³). Let K ∈ 𝒮, Π²K = cK and r_0 := r_0(K) > 0. Compare the flat tops and the
half-heights of cK and Π²K. By Lemma 2 cr_0 = γ|F|R_0^{m−1} with |F| = κ_mr_0^m. The half-height of Π²K is |ΠK | e_n^⊥| = κ_mR_0^m, so cf(0) = κ_mR_0^m. Division gives

 R_0 = γ r_0^{m−1} f(0).

Here R_0 = h_{ΠK}(e,0) is the volume of the projection of K to the hyperplane (e,0)^⊥. The cylinder Z_0 := {|y| ≤ r_0, |z| ≤ f(0)} is contained in K, and its projection to this hyperplane has the volume
κ_{m−1}r_0^{m−1}·2f(0) = γr_0^{m−1}f(0), because γ = ∫_{S^{m−1}}|ω·e|dσ = 2κ_{m−1}. So the two projections, one contained in the other, have the same volume, and they coincide. Since m ≥ 2, the
projection of K contains a point (y,0) with |y| = 1, y ⊥ e, and that of Z_0 only points with |y| ≤ r_0. So r_0 = 1. ∎

Corollary 4(i) and Proposition 5 prove (a) ⇒ (c), and with Section 2 this proves **Theorem 1**. ∎

(Where n ≥ 3 is used: for m = 1 we have U = 1, E max(U,U') = E U and m/2 = ½. Indeed in the plane every origin-symmetric body satisfies Π²K = 4K.)

## 5. The iterates (Theorem 2)

### 5.1 The normalized map

𝒥 := {K ∈ 𝒮 : h_K(e_n) = 1}, i.e. f(0) = 1. With the Hausdorff metric 𝒥 is compact: all its bodies lie between the double cone conv(D̄×{0} ∪ {±e_n}) and the cylinder C = D̄ × [−1,1]. For an
origin-symmetric body of revolution L with axis Re_n let 𝒩(L) ∈ 𝒥 be its image under the map diag(α,…,α,β), α, β > 0, that makes base radius and half-height equal to 1. 𝒩 is continuous. Put
Φ(K) := 𝒩(ΠK), Φ: 𝒥 → 𝒥. By (S1), Φ(𝒩(L)) = 𝒩(ΠL), so 𝒩(Π^kL) = Φ^k(𝒩(L)). Φ and P are continuous on 𝒥 and P(Φ(K)) ≤ P(K), with equality if and only if Π²K = cK, i.e. (Theorem 1)
if and only if K = B or K = C. (B := B_2^n and C are the only ellipsoid and the only cylinder in 𝒥.) Both are fixed points of Φ.

(5.1) If K ∈ 𝒥 and Φ(K) = C, then K = C. *Proof.* R_K is constant, so ∫|X| + bγ = R_K(0) = R_K(κ_m) = bγ by Lemma 1, hence p = 0 a.e.

(5.2) Φ is injective on 𝒥. *Proof.* If Φ(K) = Φ(K'), then ΠK' = A ΠK with A = diag(α,…,α,β), and AΠK = Π(A'K) with a suitable A' of the same form, by (S1). By (S3) K' = A'K, and A' = 1 because both are in 𝒥.

(5.3) If K ∈ 𝒥 and K ≠ C, then the slope function p̂ of Φ²(K) satisfies |{y ∈ D : p̂(|y|) ∈ J}| > 0 for every nonempty open interval J ⊂ (0,∞). *Proof.* By (1.8) this measure is, after scaling, the
measure d(ρ^m) of an interval, so we must show that ρ is strictly increasing. By (1.7) and (1.6) the measure dρ on (0,∞) is the image of the measure mκ_mU R(t)^{m−1}dt dP on {τ(t) > 0} under τ(t)/U; it has the same
null sets as the law of p(|y|)U'/U under dy⊗P, restricted to {p > 0}. As |{p > 0}| > 0 and U'/U has a positive density on (0,∞), this law charges every open interval. ∎

### 5.2 The cylinder repels

**Lemma 6.** There are λ > 1, a neighbourhood 𝒰 of C in 𝒥 and a continuous ψ ≥ 0 with compact support in (0,∞), positive on a nonempty open interval, such that
I(K) := ∫_D ψ(p_K(|y|))dy satisfies I(Φ²(K)) ≥ λ I(K) for all K ∈ 𝒰.

*Proof.* *Step 1.* Let K ∈ 𝒥 with data (p,b), R = R_K, and let ρ be as in Lemma 2. The base radius of Π²K is ρ(∞), its half-height is H = |ΠK | e_n^⊥| = κ_mR_0^m. With θ := ρ(∞)/H the slope function of
Φ²(K) is p̂(r) = θp₂(ρ(∞)r). Let supp ψ ⊂ [a,a'], 0 < a < a' < ∞, ψ(0) := 0. By (1.8)

 I(Φ²(K)) = κ_m ρ(∞)^{−m} ∫_{(0,∞)} ψ(θs) d(ρ(s)^m) ≥ mκ_m ρ(∞)^{−m} ρ(a/θ)^{m−1} ∫_{(0,∞)} ψ(θs) dρ(s),

because d(ρ^m) = mρ^{m−1}dρ for the continuous nondecreasing function ρ and ψ(θs) = 0 for s < a/θ. By (1.7) ∫ψ(θs)dρ(s) = mκ_mE[U∫_0^{κ_m}R(t)^{m−1}ψ(θτ(t)/U)dt]. If the integrand is not 0, then τ(t) ≤ a'U/θ ≤ a'/θ, so
t ≤ t(a'/θ) and R(t) ≥ R(t(a'/θ)). With (1.6) and ρ(∞) = mκ_mE[U]∫_0^{κ_m}R^{m−1} ≤ mκ_m²E[U]R_0^{m−1} we get

(5.4) I(Φ²(K)) ≥ (m/E U) · (ρ(a/θ)/ρ(∞))^{m−1} · (R(t(a'/θ))/R_0)^{m−1} · ∫_D E[ U ψ(θ p(|y|) U'/U) ] dy.

*Step 2: limits as K → C in 𝒥.* (α) θ → 1; (β) ρ(s)/ρ(∞) → 1 for every fixed s > 0; (γ) R(t(s))/R_0 → 1 for every fixed s > 0. Proof: Π²K → Π²C = cC, and C has base radius and half-height 1. This gives (α), and
ρ(∞) → c. The boundary point of Π²K with normal (sω,1) converges to a point of cC with this normal, and the only such point is c(ω,1); so ρ(s) → c. Similarly ΠK → ΠC = {|y| ≤ γ, |z| ≤ κ_m}; by Lemma 1(iii) the point
(R(t(s))e,t(s)) has normal (e,s), so it converges to the only point (γe,κ_m) of ΠC with this normal, and R_0 = h_{ΠK}(e,0) → γ. As ρ and s ↦ t(s) are monotone and R is nonincreasing on [0,κ_m], for ½ ≤ θ ≤ 2 we may replace a/θ by a/2
and a'/θ by 2a' in the lower bound (5.4). So the two factors with exponent m−1 in (5.4) tend to 1 as K → C, for every fixed ψ.

*Step 3: the test function.* Let Λ_0 := m(E√U)²/E U. Since 0 ≤ U ≤ 1, E√U ≥ E U ≥ E U² = 1/m, and the second inequality is strict; hence Λ_0 ≥ mE U > 1. Let Q be the probability measure with density √(UU')/(E√U)² and ξ := log(U'/U). Under Q the law of ξ
is symmetric (exchange U and U'), v := E_Qξ² < ∞, and q_0 := Q(−3 ≤ ξ ≤ −2) > 0.

*Claim.* For every δ ∈ (0,1) there are η ∈ (0,1) and M < ∞ such that χ(x) := (M² − x²)_+ satisfies E_Qχ(x+h+ξ) ≥ (1−δ)χ(x) for all x ∈ R, |h| ≤ η.
Proof. Let η := δq_0/8, a_1 := (v + 2Mη + η²)/δ ≤ (v+1)/δ + Mq_0/4. We may assume |x| < M, and by symmetry x ≥ 0. If χ(x) ≥ a_1, then E_Qχ(x+h+ξ) ≥ M² − E_Q(x+h+ξ)² = M² − (x+h)² − v ≥ χ(x) − 2Mη − η² − v ≥ (1−δ)χ(x). If χ(x) < a_1 and M is
large, then a_1 < 3M²/4 and M ≥ 8, so x > M/2 ≥ 4; on {−3 ≤ ξ ≤ −2} we have 0 ≤ x−4 ≤ x+h+ξ ≤ x−1, so χ(x+h+ξ) ≥ M² − (x−1)² ≥ 2x − 1 ≥ M − 1, and E_Qχ(x+h+ξ) ≥ q_0(M−1) ≥ a_1 > χ(x) if M is large enough. ∎(Claim)

Choose δ > 0 with (1−δ)^4 Λ_0 > 1, then η and M by the Claim, and put ψ(s) := √s · χ(log s) for s > 0. It is continuous with support [e^{−M},e^{M}] and positive inside. For p > 0 and |log θ| ≤ η

 E[U ψ(θpU'/U)] = √(θp) E[√(UU') χ(log p + log θ + ξ)] = √(θp) (E√U)² E_Q χ(log p + log θ + ξ) ≥ √θ (1−δ)(E√U)² ψ(p);

for p = 0 both sides are 0. Insert this in (5.4). For K close enough to C we have |log θ| ≤ η, √θ ≥ 1−δ and each of the two factors with exponent m−1 is ≥ 1−δ. So I(Φ²(K)) ≥ (1−δ)^4Λ_0 I(K). ∎

### 5.3 Proof of Theorem 2

Let K be a body of revolution that is not a cylinder. ΠK is an origin-symmetric body of revolution.

*ΠK is not a cylinder.* If K is origin-symmetric, this is (5.1). In general let K^s be the origin-symmetric body with S_{K^s} = ½(S_K + S_{−K}) (Minkowski's theorem). By uniqueness K^s is a body of revolution, and ΠK^s = ΠK. If ΠK is a cylinder, so is K^s, by
(5.1); so S_K ≤ 2S_{K^s} is concentrated on the two poles and the equator, it is invariant under rotations, and ∫νdS_K = 0 shows that the poles have equal mass. So S_K is the surface area measure of a cylinder, and K is a translate of it, a contradiction.

Let K_0 := 𝒩(ΠK) ∈ 𝒥, K_j := Φ^j(K_0). By (5.1) K_j ≠ C for all j. P(K_j) is nonincreasing, with limit P_∞. If K' is a limit point of (K_j), then P(K') = P_∞ = P(Φ(K')), so K' ∈ {B,C} by 5.1. As P(B) < P(C) (Corollary 4), all limit points are equal, and
by compactness K_j → B or K_j → C. Suppose K_j → C. Then K_j ∈ 𝒰 for j ≥ j_0 (𝒰, ψ, λ from Lemma 6), so I(K_{j_0+2i}) ≥ λ^i I(K_{j_0}) for all i. We may take j_0 ≥ 2; then I(K_{j_0}) > 0 by (5.3). But I ≤ κ_m max ψ, a contradiction. So K_j → B. ∎

## 6. Question 2 (Theorem 3)

(6.1) If L, L' are origin-symmetric convex bodies and ΠL' is a linear image of ΠL, then L' is a linear image of L. *Proof.* By (S1) every linear image AΠL is of the form Π(A'L), A' ∈ GL(n) (take
A' = s A^{−T} with s^{n−1} = |det A|; then |det A'| A'^{−T} = s^{n−1}|det A|^{−1} A = A). By (S3) L' = A'L. By induction every linear image of Π^kL is of the form Π^k(A'L). ∎

Let B_X be a linear image of a body of revolution. B_X is origin-symmetric, so (as in Section 2) it is a linear image of some K ∈ 𝒥. By (6.1) X has the property of question 2 if and only if K has it (K = Π^k(K_k) for every k ≥ 1).

*The property means K ∈ Ω := ∩_{k≥1}Φ^k(𝒥).* If K = Π^k(K_k), we may take K_k origin-symmetric (replace K_k by K_k^s as in 5.3; ΠK_k^s = ΠK_k). For a rotation g about Re_n, Π(gL) = gΠL. So by (S3) and the rotation symmetry of K, successively Π^{k−1}K_k, …, ΠK_k, K_k are invariant under rotations
about Re_n. So K = 𝒩(K) = Φ^k(𝒩(K_k)). Conversely, if K = Φ^k(M), M ∈ 𝒥, then K is a linear image of Π^kM, so K = Π^k(A'M) by (6.1).

*Question 2 implies (i), (ii) or (iii).* Let K ∈ Ω. By (5.2) for every k ≥ 0 there is exactly one K_{−k} ∈ 𝒥 with Φ^k(K_{−k}) = K, and Φ(K_{−k−1}) = K_{−k}. With K_k := Φ^k(K), k ≥ 0, we get a sequence (K_j)_{j∈Z} in 𝒥 with K_0 = K and Φ(K_j) = K_{j+1}. If K = B or K = C, we are in case (i) or (ii).
Let K ∉ {B,C}. Then K_j ∉ {B,C} for all j (for j < 0 because B and C are fixed points, for j > 0 by (5.2)). By 5.1 P(K_j) is strictly decreasing in j. By Theorem 2, K_j → B as j → +∞. As j → −∞, P(K_j) increases to a finite limit, since P is bounded on the compact set 𝒥. Every limit point K' for
j → −∞ satisfies P(Φ(K')) = P(K'), so K' ∈ {B,C}, and P(K') ≥ P(K) > P(Φ(K)) ≥ P(B). So K' = C, and by compactness K_j → C as j → −∞. The spaces X_j with unit balls K_j (and X_0 := X) are as in (iii).

*Conversely* let (X_j) be as in (iii). For every k ≥ 1, B_X is a linear image of Π^k(B_{X_{−k}}), so B_X = Π^k(A B_{X_{−k}}) with some A ∈ GL(n) by (6.1). So X has the property of question 2. For (i) and (ii) it holds since Π maps centred ellipsoids to centred ellipsoids and
centred cylinders to centred cylinders, and by (6.1).

*Uniqueness, and pairwise not isometric.* By (6.1) X_j determines X_{j−1} up to isometry, and it determines X_{j+1} trivially. If X_i and X_j were isometric for some i < j, then P(B_{X_i}) = P(B_{X_{i+1}}) = … = P(B_{X_j}) because P(B_{X_k}) is nonincreasing in k. So by (S4) and Theorem 1 (applied to a body of revolution that is
a linear image of B_{X_i}) X_i would be one of the spaces (i), (ii). Then all X_k would be isometric to X_i, and the two limits in (iii) could not be different.

*Existence.* 𝒥 is connected (join two profiles f_0, f_1 by (1−λ)f_0 + λf_1). So the sets Φ^k(𝒥) form a decreasing sequence of compact connected sets, and Ω is compact and connected. B, C ∈ Ω and P is continuous, so P(Ω) ⊃ [P(B),P(C)]. For P(B) < v < P(C) a body K ∈ Ω with P(K) = v is not in {B,C}, so its space is of
type (iii). P is a linear invariant, so different v give non-isometric spaces. ∎

## 7. What this does and does not settle

*Settled (if the proof is correct).*
- Question 1 for all spaces of dimension n ≥ 3 whose unit ball is a linear image of a body of revolution: exactly ℓ_2^n and ℓ_2^{n−1} ⊕_∞ R. The same answer holds for "X isometric to the space with ball Z^i(B_X) for some i ≥ 1".
- The equation Π²K = cK (also: Π²K homothetic to K [C2]) for bodies of revolution (all n ≥ 3), without regularity assumptions and without closeness to the ball. For n = 3 this proves Lemma S of N108, which was open there, also in the form for Π²; Theorem C of N108 had reduced the case n = 3 to it [C1]. The classification of its solutions in general is an open problem (according to the problem sheet, Problem 1.44 of W. Weil in the AIM list); Milman–Shabelman–Yehudayoff, arXiv:2408.08171, call it "very interesting" at the end of their paper.
- Convergence of Π^kK to the ball for all bodies of revolution except cylinders. (Saroglou and Zvavitch, arXiv:1511.03381, proved this near the ball and wrote that it seems plausible for all K with absolutely continuous surface area measure.)
- Question 2 for the same class of spaces, but only in terms of the dynamics: the two spaces above and the complete orbits that connect them. There are uncountably many such spaces in every dimension n ≥ 3, so the equivalence that Weil proved for polytopes fails for general convex bodies. This is not a description that one can check for a given body [C3], [C4].

*Not settled.*
- Both questions for spaces without rotational symmetry. All solutions of Π²K = cK that I know are ℓ_∞-sums of Euclidean spaces, planar spaces and lines; nothing here shows that there are no others.
- The reason why the method stops: for a general base the horizontal sections of ΠK are not homothetic, and Minkowski's inequality for them goes in the wrong direction (`AUDIT-2.md`, Section 2.3).
- An explicit formula for one space of type (iii), or a description that does not use the dynamics.
- I do not claim novelty of Petty's inequality for bodies of revolution (Mielke-Sulz, arXiv:2609.13517), nor of Proposition 5 for n = 3 (N108, Theorem C) [C1].

*Numerical illustration (not used in the proof).* `check_revolution.py`, output `check_revolution.out`: for n = 3, 4, 5 the formulas (1.5), (1.7) are tested on the ball and on random bodies, (3.1) is tested for K = B on random M, and three orbits are followed; also the orbit that starts very close to the cylinder ends at the ball.

## Corrections after the audit (22 December 2026, 10:37 UTC)

Source: `AUDIT-2.md`, Section 6 (VALID WITH MINOR FIXES). Only the text was changed; the statements of Theorems 2 and 3 and all proofs are unchanged, Theorem 1 has one more sentence.

| Mark | Item of the audit | What was changed |
|---|---|---|
| [C1] | F1 | N108 is cited; the wrong sentence "only local statements near the ball were known" is corrected (Section 0); new Section 0.1 with a comparison and with the list of what is new; Section 7. The same sentence in `NOTE.md` is corrected. |
| [C2] | F2 | Theorem 1: the form "Π²K homothetic to K". |
| [C3] | F3 | Title, status lines and Section 7: question 1 is answered in this class; question 2 is only described through the iteration. |
| [C4] | F4 | Paragraph "How much Theorem 3 says" directly after Theorem 3. |
| [C5] | F5 | Remark after Proposition 3: (3.1) is false for the cylinder. |
| [C6] | F6 | The two conventions for normals; the slope function and the profile of Π²K are now called p₂ and f₂ (before: p'' and f''). |
| [C7] | F7 | Second, shorter proof of Proposition 5 (found by the auditor). The first proof stays. |
