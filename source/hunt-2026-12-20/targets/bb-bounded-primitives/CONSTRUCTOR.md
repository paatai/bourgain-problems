# P210: bounded primitives in the critical Sobolev spaces (Bourgain-Brezis, JEMS 2007, Open Problem 2)

> **Note of the coordinator, 22 December 2026, after the hostile audit (`AUDIT.md`: all theorems VALID).** The mathematics below is
> unchanged. Eight points on novelty and credit are corrected in Section 8 of `AUDIT.md`. The two main ones: on R^n the case
> of non-integer s also follows from Theorem 1.1 of arXiv:2608.07845, applied in dimension n+1 and restricted to a hyperplane; and the
> decoupling of the scales in Besov spaces is already in Arsénio's preprints. The audited version had SHA-256 a6491101...77c88d1.

Status of this file: CLAIM. Written 22 December 2026 by literature worker X2 (AI). Not audited, not reconstructed, not
checked by a human.

**Summary of the claim.**
- **Part I (Sections 4-5), Theorem A.** Open Problem 2 has a positive answer, with a norm bound, for every non-integer s,
  every form degree 1 ≤ l ≤ n−1, on R^n, on T^n and on the cube. The space is the Gagliardo space W^{s,p} = B^s_{p,p}.
  Part I is self-contained. It uses no preprint.
- **Part II (Section 6), Theorem B.** The same for the Bessel potential spaces H^{s,p}, 0 < s < n, hence for W^{s,p} with
  integer s. This is known from unrefereed preprints of 2026 (Section 8); a complete proof is written out here so that
  nothing has to be taken from them.
- If both parts are right, nothing of Open Problem 2 is left. The part that was open on our sheet is 2 < p ≤ n − l. In it,
  non-integer s is new here as far as I know; integer s is in arXiv:2608.07845v1.

Contents: 1 the question; 2 the theorems and the coverage table; 3 notation; 4 the key lemma; 5 proof of Theorem A;
6 proof of Theorem B; 7 other domains, homogeneous spaces, identification of the spaces; 8 what each part rests on;
9 what this does and does not settle; 10 points for the auditor; 11 numerical checks; 12 credit; 13 sources read.

## 1. The question

### 1.1 The source

J. Bourgain, H. Brezis, "New estimates for elliptic equations and Hodge type systems", J. Eur. Math. Soc. 9 (2007),
277-315. Page 297, Remark 11, quoted from the journal pdf ([...] stands for the analogue of their Theorem 1 for W^{s,p}):

> "Remark 11. Instead of the limiting Sobolev space W^{1,n}, one can consider similar questions in the fractional Sobolev
> space W^{s,p} with sp = n, p > 1. [...] Turning to differential forms, this shows that if X ∈ W^{s,p}(Λ^1), there exists
> some Y ∈ L^∞(Λ^1) such that dX = dY. Here we do not claim that this Y is in W^{s,p}. In fact we leave it as
> Open Problem 2. Let 0 < s < n, s ≠ 1, p = n/s and 1 ≤ ℓ ≤ n − 1. Is it true that given X ∈ W^{s,p}(Λ^ℓ), there is
> Y ∈ (W^{s,p} ∩ L^∞)(Λ^ℓ) such that dX = dY? The question can be asked in particular when s is an integer, for example
> s = 2, and p = n/2."

(The sheet gives p. 291; the journal page is 297.)

### 1.2 The sheet

`problems/p210-bb-jems-open-problem-bounded-primitives-critical/problem.tex` (6 December 2026):

> "Question. Is it true that given X ∈ W^{s,p}(Λ^ℓ), there is Y ∈ (W^{s,p} ∩ L^∞)(Λ^ℓ) such that dX = dY?"
> "Literature verdict recorded on 5 December 2026: PARTIALLY SOLVED (part claimed)."
> "What remains. 2 < p <= d - l, i.e. 0 < s < d/2 with form degree l <= d - 3. Example: s = 2, p = n/2 with l small and
> n >= 6."

### 1.3 How the question is read here

Bourgain and Brezis do not define W^{s,p} for non-integer s, and they do not repeat the domain in Open Problem 2 (their
Theorem 5 is on T^n, Theorem 5' on R^n and on the cube (0,1)^n). I cover all readings:
- integer s: W^{s,p} is the usual Sobolev space, which equals H^{s,p} = F^s_{p,2} for 1 < p < ∞ (Theorem B);
- non-integer s: W^{s,p} is the Gagliardo-Slobodeskii space, which equals B^s_{p,p} (Theorem A with q = p). This is
  Brezis's own convention: H. Brezis, P. Mironescu, Ann. I. H. Poincaré AN 35 (2018), 1355-1376, Section 2 and
  Proposition 5.3: "1. If s > 0 is not an integer and 1 ≤ p ≤ ∞, then W^{s,p}(R^N) = F^s_{p,p}(R^N). 2. If s ≥ 0 is an
  integer and 1 < p < ∞, then W^{s,p}(R^N) = F^s_{p,2}(R^N)." (F^s_{p,p} = B^s_{p,p}.) A proof is in Section 7.3;
- should somebody read W^{s,p} as the Bessel potential space for non-integer s as well, Theorem B covers that too;
- domains: T^n, R^n (inhomogeneous and homogeneous norms), bounded Lipschitz domains such as (0,1)^n.

## 2. The theorems

Throughout n ≥ 2, 1 ≤ l ≤ n−1, 1 < p < ∞, s = n/p ∈ (0,n), r = p/(p−1). So **n/r = n − s**.
Λ = Λ^l R^n with its Euclidean norm. G is R^n or T^n = R^n/Z^n. Real forms; for complex forms treat real and imaginary part.

> **Theorem A (Besov scale).** Let 1 < q ≤ p. There is C = C(n,l,p,q) such that every X ∈ B^s_{p,q}(G;Λ) has
> Y ∈ B^s_{p,q}(G;Λ) ∩ L^∞(G;Λ) with dY = dX and ‖Y‖_{L^∞} + ‖Y‖_{B^s_{p,q}} ≤ C ‖X‖_{B^s_{p,q}}.

(For q = 1 it is trivial, since B^s_{p,1} ⊂ L^∞. Nothing is claimed for q > p.)

> **Theorem B (Bessel potential scale).** There is C = C(n,l,p) such that every X ∈ H^{s,p}(G;Λ) has
> Y ∈ H^{s,p}(G;Λ) ∩ L^∞(G;Λ) with dY = dX and ‖Y‖_{L^∞} + ‖Y‖_{H^{s,p}} ≤ C ‖X‖_{H^{s,p}}.

> **Corollary (Open Problem 2).** Let 0 < s < n, p = n/s, 1 ≤ l ≤ n−1, and let Ω be R^n, T^n or a bounded Lipschitz
> domain. Every X ∈ W^{s,p}(Ω;Λ) has Y ∈ (W^{s,p} ∩ L^∞)(Ω;Λ) with dY = dX and
> ‖Y‖_{L^∞} + ‖Y‖_{W^{s,p}} ≤ C ‖X‖_{W^{s,p}}.
> Proof: Theorem A with q = p if s is not an integer, Theorem B if s is an integer; Section 7.1 for domains.

**Coverage.** κ is the largest integer < min(p,n); l ≥ n−κ is the same as l > n−p, so the complement is p ≤ n−l.

| case | proved here by | proof uses | also in the literature |
|---|---|---|---|
| s ∉ Z, p > 2, l ≤ n−p | Theorem A | Part I only | **nothing found: this is the new case** |
| s ∉ Z, p > 2, l > n−p | Theorem A | Part I only | Bousquet-Russ-Wang-Yung 2019, Thm 1.2 (refereed) |
| s ∉ Z, p < 2 | Theorem A | Part I only | Arsénio 2609.33876v2, Thm 1.1 (preprint) |
| p = 2 (s = n/2, integer or not) | Theorem A or B (B^s_{2,2} = H^s) | Part I suffices | Arsénio 2608.04237v1, "Hilbertian Bourgain-Brezis estimates" (preprint) |
| s ∈ Z, p > 2, l ≤ n−p | Theorem B | Part II with r < 2 | Dai et al. 2608.07845v1, Thm 1.1 (preprint) |
| s ∈ Z, p > 2, l > n−p | Theorem B | Part II with r < 2 | Bourgain-Brezis 2007 (s = 1); Bousquet et al. 2019 |
| s ∈ Z, p < 2 | Theorem B | Part II with r > 2 | Arsénio 2609.33876v2, Thm 1.2; Dai et al., Thm 1.1 (preprints) |

The first and the fifth line are exactly the sheet's "What remains". Note on the first line: for s ∉ Z and p > 2 the
Bessel potential space is strictly smaller than the Gagliardo space, H^{s,p} = F^s_{p,2} ⊊ F^s_{p,p} = W^{s,p}. So Theorem B and
Theorem 1.1 of Dai et al., which concern H^{s,p}, do not answer the question for all X ∈ W^{s,p}. Theorem A does.

## 3. Notation and standard facts

**Forms.** d = Σ_i e_i∧ ∂_i, d* = −Σ_i ι_{e_i} ∂_i, dd* + d*d = −Δ. For a scalar function f and a constant a ∈ Λ

  (3.1) dd*(f a) = −Σ_{i,j} (∂_i∂_j f) e_i∧ι_{e_j}a,  (3.2) Σ_i e_i∧ι_{e_i}a = l a.

**Convolution.** For an operator-valued kernel K and a vector measure ω, (K∗ω)(x) = ∫K(x−z)dω(z). d and d* commute with
convolution by scalar functions. A kernel on R^n acts on T^n through its periodization; this does not increase the L¹ norm.
If K has support in a ball of radius < 1/2, the periodization is just a copy of K.

**Test forms** are C_c^∞ forms on R^n, C^∞ forms on T^n.

**Littlewood-Paley.** χ ∈ C_c^∞(R^n∖{0}) real, radial, supported in {1/2 ≤ |ξ| ≤ 2}, Σ_{k∈Z} χ(2^{−k}ξ) = 1 for ξ ≠ 0;
χ_k = χ(2^{−k}·) for k ≥ 1, χ_0 = 1 − Σ_{k≥1}χ_k; Δ_k = χ_k(D); χ̃_k = χ_{k−1}+χ_k+χ_{k+1} (χ_{−1} = 0), Δ̃_k = χ̃_k(D), so
Δ̃_kΔ_k = Δ_k. ‖f‖_{B^σ_{p,q}} = (Σ_{k≥0} 2^{kσq}‖Δ_kf‖_p^q)^{1/q}. ‖f‖_{H^{σ,p}} = ‖⟨D⟩^σ f‖_p, ⟨ξ⟩ = (1+|ξ|²)^{1/2}.
On T^n the frequencies are ξ ∈ 2πZ^n. All operators map real forms to real forms.

C denotes constants that depend only on n, l, p, q and on the fixed auxiliary functions.

## 4. The key lemma

**Lemma 1.** Let r > 1, let E, F be finite-dimensional normed spaces, and let H: R^n → L(E,F) be a bounded Borel function
that vanishes outside the closed unit ball and satisfies ∫|H(x−h) − H(x)|dx ≤ C_H|h| for all h. Let Ψ: F → R be positively
homogeneous of degree r and Lipschitz on the unit ball. Assume

  (4.1) ∫_{R^n} Ψ(H(x)v) dx = 0 for every v ∈ E.

Put H_j(x) = 2^{jn/r}H(2^jx). Then for every finite E-valued Borel measure ω on G

  (4.2) Σ_j |∫_G Ψ(H_j∗ω) dx| ≤ C ‖ω‖^r,

where j runs over Z if G = R^n and over j ≥ 3 if G = T^n, ‖ω‖ is the total variation, and C depends on n, r, H, Ψ only.

*Proof.* Let μ = |ω|, M = μ(G). B(x,ρ) is the closed ball. On T^n with j ≥ 3 every ball used below has radius ≤ 1/4, so it is
an isometric copy of a Euclidean ball and all differences are Euclidean.

*Step 0.* By homogeneity, for u, w ∈ F and m = max(|u|,|w|) > 0, Ψ(u) − Ψ(w) = m^r(Ψ(u/m) − Ψ(w/m)). Hence

  (4.3) |Ψ(u) − Ψ(w)| ≤ L|u−w| max(|u|,|w|)^{r−1}, |Ψ(u)| ≤ L|u|^r.

*Step 1 (one scale, transfer to the sources).* Fix j, δ = 2^{−j}, U = H_j∗ω and
- b(x) = μ(B(x,δ)), a(y) = μ(B(y,2δ)), V(y) = ω(B(y,2δ)), T(y) = ∫_{B(y,2δ)} min(1, |z−y|/δ) dμ(z).

Then |U(x)| ≤ Cδ^{−n/r}b(x); in particular U = 0 where b = 0. Also ∫|Ψ(U)|dx ≤ Cδ^{−n}∫b^r dx ≤ Cδ^{−n}M^{r−1}∫b dx =
CM^r < ∞. Write 1 = b(x)^{−1}∫1_{|x−y|≤δ}dμ(y) where b(x) > 0 and use Fubini:

  (4.4) ∫_G Ψ(U)dx = ∫ dμ(y) ∫_{B(y,δ)} Ψ(U(x)) b(x)^{−1} dx.

It is enough to integrate over y ∈ supp μ and |x−y| < δ. Then b(x) > 0, because B(x,δ) is a neighbourhood of y, and
b(x) ≤ a(y), because B(x,δ) ⊂ B(y,2δ).

*Step 2 (comparison with a point mass).* Fix such y, write a, V, T for a(y), V(y), T(y), and let U_0(x) = H_j(x−y)V. By
(4.1) and scaling ∫_{B(y,δ)}Ψ(U_0)dx = ∫_{R^n}Ψ(H(x)V)dx = 0. Therefore

  ∫_{B(y,δ)} Ψ(U)/b dx = a^{−1}∫_{B(y,δ)} (Ψ(U) − Ψ(U_0)) dx + ∫_{B(y,δ)} Ψ(U)(1/b − 1/a) dx.

First term. For x ∈ B(y,δ) only z ∈ B(y,2δ) contribute to U(x), so U(x) − U_0(x) = ∫_{B(y,2δ)}(H_j(x−z) − H_j(x−y))dω(z), and
|U|, |U_0| ≤ Cδ^{−n/r}a. By scaling ∫|H_j(x−z) − H_j(x−y)|dx ≤ Cδ^{n−n/r}min(1,|z−y|/δ). With (4.3) the first term is at most
  a^{−1}·C(δ^{−n/r}a)^{r−1}·δ^{n−n/r}T = C a^{r−2}T   (the powers of δ: −n + n/r + n − n/r = 0).

Second term. |Ψ(U)| ≤ Cδ^{−n}b^r and 0 ≤ 1/b − 1/a = (a−b)/(ab), so the integrand is at most Cδ^{−n}b^{r−1}(a−b)/a ≤
Cδ^{−n}a^{r−2}(a−b(x)). Moreover
  ∫_{B(y,δ)}(a − b(x))dx = ∫_{B(y,2δ)} |B(y,δ)∖B(z,δ)| dμ(z) ≤ Cδ^n T.
So the second term is also at most Ca^{r−2}T. Writing a_j, T_j for the quantities at scale δ = 2^{−j},

  (4.5) |∫_GΨ(H_j∗ω)dx| ≤ C ∫ a_j(y)^{r−2} T_j(y) dμ(y).

*Step 3 (sum over the scales).* Claim: for y ∈ supp μ,

  (4.6) Σ_j a_j(y)^{r−2}T_j(y) ≤ C_r M^{r−1}.

a_k = μ(B(y,2^{1−k})) > 0 is nonincreasing in k. On B(y,2^{1−k})∖B(y,2^{−k}), which has measure a_k − a_{k+1}, we have
|z−y|2^j ≤ 2^{1+j−k}; the point z = y contributes 0. So T_j ≤ Σ_{k≥j}2^{1+j−k}(a_k − a_{k+1}). Let g(t) = t^{r−2} if r < 2 and
g(t) = M^{r−2} if r ≥ 2. For k ≥ j we have a_j^{r−2} ≤ g(a_k): if r < 2 because a_j ≥ a_k, if r ≥ 2 because a_j ≤ M. Hence

  Σ_j a_j^{r−2}T_j ≤ Σ_k g(a_k)(a_k − a_{k+1}) Σ_{j≤k}2^{1+j−k} ≤ 4 Σ_k g(a_k)(a_k − a_{k+1}) ≤ 4∫_0^M g(t)dt,

because g is nonincreasing. The last integral is M^{r−1}/(r−1) or M^{r−1}. Integrate (4.6) in dμ(y) and use (4.5). ∎

*Remark.* No upper bound on r is needed. In Theorem 1.1 of Arsénio's preprint r ≥ 2.

## 5. Part I: proof of Theorem A

### 5.1 The profile

Let ψ ∈ C_c^∞(R^n) be real and radial with support in the open unit ball and ∫ψ = 1. For a ∈ Λ put
- φ = −Δψ, Θ(x)a = dd*(ψa)(x), H(x)a = (φ(x)a, Θ(x)a) ∈ F = Λ⊕Λ;
- 𝒜(a) = ‖φ‖_r^{−r}∫|Θ(x)a|^r dx, Ψ(u,w) = 𝒜(u) − |w|^r.

*Hypotheses of Lemma 1.* 𝒜^{1/r} is a seminorm on Λ, so Ψ is r-homogeneous and Lipschitz on the unit ball. H is smooth with
compact support in the unit ball. And ∫Ψ(H(x)a)dx = 𝒜(a)‖φ‖_r^r − ∫|Θ(x)a|^rdx = 0, which is (4.1).

*Coercivity.* The mean of ∂_i∂_jψ over the sphere |x| = ρ is δ_{ij}Δψ/n. So by (3.1), (3.2) the mean of Θ(x)a over |x| = ρ is
(l/n)φ(ρ)a. By Jensen's inequality on each sphere ∫|Θ(x)a|^rdx ≥ (l/n)^r‖φ‖_r^r|a|^r, that is

  (5.1) 𝒜(a) ≥ c_0|a|^r, c_0 = (l/n)^r > 0.

This is the only place where the degree enters; l ≥ 1 is needed.

*Notation.* φ_j = 2^{jn}φ(2^j·), and ψ_j, Θ_j in the same way. Since n/r = n − s, H_j∗g = 2^{−js}(φ_j∗g, Θ_j∗g). Put

  x_j = 2^{−js}‖φ_j∗g‖_r, y_j = 2^{−js}‖Θ_j∗g‖_r, e_j = |∫_GΨ(H_j∗g)dx|.

For g ∈ L¹ all these numbers are finite, and by (5.1)

  (5.2) c_0 x_j^r ≤ y_j^r + e_j; by Lemma 1 (with ω = g dx) Σ_{j≥3}e_j ≤ C‖g‖_1^r.

### 5.2 The dual estimate

**Proposition 2.** Let 1 < q ≤ p. If g ∈ L¹(G;Λ), h ∈ B^{−s}_{r,q'}(G;Λ) and d*(g+h) = 0 in the sense of distributions, then
g ∈ B^{−s}_{r,q'} and ‖g‖_{B^{−s}_{r,q'}} ≤ C(‖g‖_1 + ‖h‖_{B^{−s}_{r,q'}}).

*Proof.* *(a) The exact part does not see g+h.* 2^{2j}Θ_j∗f = dd*(ψ_j∗f) for every form f. So Θ_j∗(g+h) =
2^{−2j}d(ψ_j∗d*(g+h)) = 0, and y_j = 2^{−js}‖Θ_j∗h‖_r.

*(b)* (Σ_{j≥3}y_j^{q'})^{1/q'} ≤ C‖h‖_{B^{−s}_{r,q'}}. We have Θ_j∗h = Σ_{k≥0}(Θ_j∗χ̃_k^∨)∗Δ_kh. Fix an integer N with 2N > s.
- k ≤ j: Θ_j∗χ̃_k^∨ = 2^{−2j}dd*(ψ_j∗χ̃_k^∨), so ‖Θ_j∗χ̃_k^∨‖_1 ≤ C2^{−2j}‖∇²χ̃_k^∨‖_1 ≤ C2^{−2(j−k)}.
- k > j (so k ≥ 4 and χ̃_k is supported in |ξ| ≥ 2^{k−2}): Θ_j∗χ̃_k^∨ = ((−Δ)^NΘ_j)∗(|ξ|^{−2N}χ̃_k)^∨, so
  ‖Θ_j∗χ̃_k^∨‖_1 ≤ C2^{2Nj}2^{−2Nk}.

Hence y_j ≤ CΣ_{k≤j}2^{−(2+s)(j−k)}2^{−ks}‖Δ_kh‖_r + CΣ_{k>j}2^{−(2N−s)(k−j)}2^{−ks}‖Δ_kh‖_r, and Young's inequality for
sequences gives (b).

*(c)* ‖g‖_{B^{−s}_{r,q'}} ≤ C(‖g‖_1 + (Σ_{j≥3}x_j^{q'})^{1/q'}). φ̂(ξ) = |ξ|²ψ̂(ξ) and ψ̂(0) = 1, so there is an integer m ≥ 0 with
φ̂(ξ) ≠ 0 for 0 < |ξ| ≤ 2^{1−m}. Then θ̂(ξ) = χ(ξ)/φ̂(2^{−m}ξ) is in C_c^∞(R^n∖{0}), and for k ≥ 1
χ_k(ξ) = θ̂(2^{−k}ξ)φ̂(2^{−k−m}ξ). So ‖Δ_kg‖_r ≤ ‖θ‖_1‖φ_{k+m}∗g‖_r and 2^{−ks}‖Δ_kg‖_r ≤ C x_{k+m} for k ≥ 3. For k = 0, 1, 2
Young's inequality gives ‖Δ_kg‖_r ≤ ‖χ_k^∨‖_r‖g‖_1 ≤ C‖g‖_1.

*(d) Conclusion.* **q' ≥ r because q ≤ p.** By (5.2), the triangle inequality in ℓ^{q'/r} and ℓ¹ ⊂ ℓ^{q'/r},

  c_0(Σx_j^{q'})^{r/q'} = c_0‖(x_j^r)‖_{ℓ^{q'/r}} ≤ ‖(y_j^r)‖_{ℓ^{q'/r}} + ‖(e_j)‖_{ℓ¹} ≤ (Σy_j^{q'})^{r/q'} + C‖g‖_1^r  (j ≥ 3).

Insert (b), then (c). ∎

There is no a priori assumption on g: (5.2) holds term by term with finite terms.

### 5.3 Duality

**Lemma 3.** Let (𝓑,𝓧) be (B^{−s}_{r,q'}, B^s_{p,q}) with 1 < q < ∞, or (H^{−s,r}, H^{s,p}). Suppose that

  (5.3) ‖g‖_𝓑 ≤ C_1(‖g‖_1 + ‖h‖_𝓑) for all g ∈ L¹(G;Λ), h ∈ 𝓑(G;Λ) with d*(g+h) = 0.

Then every X ∈ 𝓧(G;Λ) has Y ∈ 𝓧 ∩ L^∞ with dY = dX and ‖Y‖_∞ + ‖Y‖_𝓧 ≤ C‖X‖_𝓧.

*Proof.* Two standard facts. (D1) |∫X·ζ| ≤ C‖X‖_𝓧‖ζ‖_𝓑 for X ∈ 𝓧 (⊂ L^p) and test forms ζ. (D2) For every bounded linear
functional L on 𝓑(G;Λ) there is Y ∈ 𝓧 with L(ζ) = ∫Y·ζ for all test forms and ‖Y‖_𝓧 ≤ C‖L‖. For H^{±s} both follow from
the isometries ⟨D⟩^{±s} and L^p-L^r duality. For Besov spaces: (D1) ∫X·ζ = Σ_k∫Δ_kX·Δ̃_kζ and Hölder. (D2) ζ ↦ (Δ_kζ)_k embeds
𝓑 isometrically into the weighted space ℓ^{q'}(2^{−ks};L^r); extend L by Hahn-Banach; as 1 < q', r < ∞ the extension is given
by some (f_k) ∈ ℓ^q(2^{ks};L^p). Put Y = Σ_kΔ_kf_k. Then ‖Δ_mY‖_p ≤ CΣ_{|k−m|≤1}‖f_k‖_p, so ‖Y‖_{B^s_{p,q}} ≤ C‖L‖.

Let 𝒵 = {d*η : η a test (l+1)-form}, and let W be the linear space of all (g,h) ∈ L¹(G;Λ)×𝓑(G;Λ) such that g+h ∈ 𝒵. For
(g,h) ∈ W put L(g,h) = ∫X·(g+h). Since d*d* = 0 we have d*(g+h) = 0. By (D1) and (5.3)
  |L(g,h)| ≤ C‖X‖_𝓧‖g+h‖_𝓑 ≤ C‖X‖_𝓧(‖g‖_1 + ‖h‖_𝓑).
Extend L to L¹×𝓑 by Hahn-Banach. By (D2) there are Y_1 ∈ L^∞(G;Λ) and Y_2 ∈ 𝓧 with norms ≤ C‖X‖_𝓧 such that
L(g,h) = ∫Y_1·g + ∫Y_2·h for test forms g, h with g+h ∈ 𝒵.
- For a test form ζ the pair (ζ,−ζ) is in W and L = 0. So ∫Y_1·ζ = ∫Y_2·ζ, hence Y_1 = Y_2 =: Y almost everywhere.
- For a test (l+1)-form η the pair (d*η,0) is in W. So ∫(Y−X)·d*η = 0 for all η, that is d(Y−X) = 0. ∎

Proposition 2 is (5.3) for 𝓑 = B^{−s}_{r,q'}, 1 < q ≤ p. **This proves Theorem A.** ∎

*Remark (why p > 2 causes no trouble here).* In the Besov norm the scales are decoupled: only Σ_j|∫Ψ(H_j∗g)| is needed, and
Lemma 1 gives it for every r > 1. In the Bessel norm all scales are added before the L^r norm is taken, and their
interaction has to be controlled. That is the extra work in Part II.

## 6. Part II: proof of Theorem B

### 6.1 The kernel

Let γ = s+2−n and, for x ≠ 0, k(x) = −|x|^γ/(γs) if γ ≠ 0, k(x) = −log|x|/s if γ = 0 (then s = n−2 > 0). With θ = x/|x|

  ∂_i∂_jk = −(1/s)|x|^{s−n}(δ_{ij} − (n−s)θ_iθ_j), so −Δk = |x|^{s−n}.

These formulas hold in the sense of distributions on R^n, without a term at the origin, because |∇k| ≤ C|x|^{s+1−n} and s > 0.
Let η ∈ C_c^∞(R^n) be radial with support in |x| < 1/8 and η = 1 for |x| ≤ 1/16. Put m = ηk and

  K(x)a = (−Δm(x)a, dd*(ma)(x)) ∈ F = Λ⊕Λ.

K is in L¹, smooth for x ≠ 0, supported in |x| ≤ 1/8, and by (3.1), (3.2), for 0 < |x| ≤ 1/16

  (6.1) K(x)a = |x|^{s−n}(a, Q(θ)a), Q(θ)a = (1/s)(l a − (n−s)θ∧ι_θa).

The mean of θ∧ι_θ over the sphere is (l/n)Id, so the mean of Q is (1/s)(l − (n−s)l/n)Id = (l/n)Id. Put (⨍ is the mean
over S^{n−1})

  𝒜(a) = ⨍|Q(θ)a|^rdσ(θ) ≥ (l/n)^r|a|^r = c_0|a|^r, Ψ(u,w) = 𝒜(u) − |w|^r.

Since (s−n)r = −n, for every annulus A = {ρ_1 < |x| ≤ ρ_2} with ρ_2 ≤ 1/16

  (6.2) ∫_AΨ(K(x)a)dx = ∫_{ρ_1}^{ρ_2}ρ^{−1}dρ ∫_{S^{n−1}}(𝒜(a) − |Q(θ)a|^r)dσ(θ) = 0.

### 6.2 The nonlinear estimate

**Lemma 4.** |∫_GΨ(K∗g)dx| ≤ C‖g‖_1^r for all g ∈ L¹ ∩ L^∞(G;Λ).

*Proof.* Let μ = |g|dx and M = ‖g‖_1. K∗g ∈ L¹ ∩ L^∞, so the integral converges.

*Decomposition.* E_i = {2^{−i−1} < |x| ≤ 2^{−i}}, K_i = K1_{E_i} for i ≥ 4, K_0 = K1_{|x|>1/16} (bounded, supported in |x| ≤ 1/8),
u_i = K_i∗g for i = 0 and i ≥ 4. As Σ_{i>N}‖K_i‖_1 → 0, the sums u_0+u_4+...+u_N tend to K∗g in L^r, and by (4.3) and
Hölder's inequality ∫Ψ(u_0+u_4+...+u_N) → ∫Ψ(K∗g). So it is enough to bound the left side uniformly in N.

*One annulus.* K_i(x) = 2^{in/r}H(2^ix) with H(x)a = 1_{1/2<|x|≤1}|x|^{s−n}(a,Q(θ)a), because 2^{i(n−s)} = 2^{in/r}. H is bounded,
vanishes outside the unit ball, satisfies ∫|H(x−h)−H(x)|dx ≤ C|h| (a smooth function times the indicator of an annulus),
and (4.1) is (6.2). Lemma 1 gives

  (6.3) Σ_{i≥4}|∫_GΨ(u_i)dx| ≤ CM^r.

*Adding the scales.* Let D(a,b) = min(a,b)max(a,b)^{r−1} for a, b ≥ 0. D is nondecreasing in each variable and homogeneous of
degree r, and by (4.3)

  (6.4) |Ψ(u+w) − Ψ(u) − Ψ(w)| ≤ C D(|u|,|w|).

(If |w| ≤ |u|: |Ψ(u+w) − Ψ(u)| ≤ L|w|(2|u|)^{r−1} and |Ψ(w)| ≤ L|w|^r ≤ L|w||u|^{r−1}.) With R_i = Σ_{i<k≤N}u_k apply (6.4) to
u_0+R_3 and to R_{i−1} = u_i+R_i for i = 4,...,N:

  |∫Ψ(u_0+u_4+...+u_N)| ≤ ∫|Ψ(u_0)| + Σ_i|∫Ψ(u_i)| + C∫D(|u_0|,|R_3|)dx + CΣ_{i=4}^N∫D(|u_i|,|R_i|)dx.

*Majorants.* On E_i, |x|^{s−n} = |x|^{−n/r} ≤ C2^{in/r}. So |u_i| ≤ CM_i with M_i = 2^{in/r}b_i, b_i(x) = μ(x−E_i), and |R_i| ≤ CW_i
with W_i = Σ_{k>i}M_k = J_i∗μ, where J_i = Σ_{k>i}2^{kn/r}1_{E_k}, hence

  (6.5) 0 ≤ J_i(x) ≤ |x|^{−n/r}1_{|x| ≤ 2^{−i−1}}.

*Claim:*  (6.6) Σ_{i≥4}∫_GD(M_i,W_i)dx ≤ CM^r.

Fix i, v = 2^{−in}, Z = v^{1/r}W_i. Then D(M_i,W_i) = v^{−1}D(b_i,Z), and it vanishes where b_i = 0. For y ∈ supp μ let
P = B(y,2^{1−i}), a = μ(P), T = ∫_P min(1,2^i|z−y|)dμ(z). These are a_i(y), T_i(y) of Lemma 1 with δ = 2^{−i}. As in (4.4), by Tonelli,

  (6.7) ∫_GD(M_i,W_i)dx = ∫dμ(y)∫_{y+E_i} v^{−1}D(b_i(x),Z(x)) b_i(x)^{−1}dx  (points with b_i(x) = 0 are left out).

For x ∈ y+E_i we have x−E_i ⊂ P, so b := b_i(x) ≤ a. Three estimates:

- (6.8) ∫_{y+E_i}(a − b_i(x))dx ≤ CvT. The left side is ∫_P|(y+E_i)∖(z+E_i)|dμ(z).
- (6.9) ∫_{y+E_i}Z dx ≤ CvT. If x ∈ y+E_i and J_i(x−z) ≠ 0, then |x−z| ≤ R := 2^{−i−1} < |x−y| ≤ 2^{−i}. So z ∈ P, and
  |x−z| ≥ |x−y|−|z−y| > R−|z−y|. So x−z lies in the shell {(R−|z−y|)_+ ≤ |w| ≤ R}, and as n − n/r = s,
  ∫J_i(x−z)dx over such x is at most C∫_{(R−|z−y|)_+}^Rρ^{s−1}dρ ≤ CR^s min(1,|z−y|/R). Integrate in dμ(z) and use v^{1/r}2^{−is} = v.
- (6.10) if r > 2: ∫_{y+E_i}Z^{r−1}dx ≤ Cva^{r−2}T. By Minkowski's inequality in L^{r−1}(y+E_i),
  ‖Z‖_{r−1} ≤ v^{1/r}∫_P‖J_i(·−z)‖_{L^{r−1}(y+E_i)}dμ(z). As n(r−1)/r = s, the same shell gives
  ‖J_i(·−z)‖_{r−1}^{r−1} ≤ C∫_{(R−|z−y|)_+}^Rρ^{n−1−s}dρ ≤ CR^{n−s}min(1,|z−y|/R), and R^{n−s} ≤ Cv^{1/r}. So the left side of (6.10) is
  at most Cv^{(r−1)/r}v^{1/r}(∫_P min(1,2^i|z−y|)^{1/(r−1)}dμ)^{r−1} ≤ Cv a^{r−2}T, the last step by Hölder's inequality on (P,μ).

(Both shell integrals: for σ > 0 and 0 ≤ t ≤ 1, 1−(1−t)^σ ≤ max(1,σ)t.)

*Case r ≤ 2.* D(b,Z)/b ≤ min(Z^{r−1}, b^{r−2}Z). If b ≥ a/2 this is ≤ 2a^{r−2}Z. If b < a/2 then a ≤ 2(a−b) and
Z^{r−1} ≤ (a+Z)^{r−1} ≤ a^{r−2}(a+Z) ≤ a^{r−2}(2(a−b)+Z). By (6.8), (6.9) the inner integral in (6.7) is ≤ Ca^{r−2}T.
*Case r > 2.* D(b,Z)/b ≤ b^{r−2}Z + Z^{r−1} ≤ a^{r−2}Z + Z^{r−1}. By (6.9), (6.10) the inner integral is again ≤ Ca^{r−2}T.
So ∫D(M_i,W_i)dx ≤ C∫a_i^{r−2}T_idμ in both cases, and (4.6) gives (6.6).

*The coarse part.* ‖u_0‖_1 + ‖u_0‖_∞ ≤ CM, so ∫|Ψ(u_0)| ≤ CM^r. W_3 = J_3∗μ, and by (6.5) J_3 ∈ L¹ ∩ L^{max(1,r−1)}, because n/r < n
and n(r−1)/r < n. Since D(a,b) ≤ a^{r−1}b + ab^{r−1},
∫D(|u_0|,W_3) ≤ ‖u_0‖_∞^{r−1}‖W_3‖_1 + ∫|u_0|W_3^{r−1}. The last integral is ≤ ‖u_0‖_∞‖W_3‖_{r−1}^{r−1} if r ≥ 2 and
≤ ‖u_0‖_{1/(2−r)}‖W_3‖_1^{r−1} if r < 2 (Hölder with exponents 1/(2−r), 1/(r−1)). All terms are ≤ CM^r. ∎

### 6.3 Two multiplier facts

Standard facts used: a symbol λ with |∂^αλ(ξ)| ≤ C_α|ξ|^{−|α|} is an L^r multiplier on R^n, 1 < r < ∞ (Mikhlin-Hörmander); the
restriction of a continuous L^r multiplier to 2πZ^n is an L^r multiplier on T^n (de Leeuw).

**(M1)** ‖dd*(m∗h)‖_r ≤ C‖h‖_{H^{−s,r}}. The functions κ = ∂_i∂_jm have compact support, are smooth for x ≠ 0 and are
|x|^{s−n} times a smooth function of θ near 0. So κ = κ_0 + Σ_{i≥5}2^{i(n−s)}κ_*(2^ix) with κ_0 ∈ C_c^∞(R^n) and
κ_* ∈ C_c^∞(R^n∖{0}). The Fourier transform of the i-th term is 2^{−is}κ̂_*(2^{−i}ξ); summing,
|∂^ακ̂(ξ)| ≤ C_α|ξ|^{−s−|α|} for |ξ| ≥ 1, and κ̂ is smooth everywhere. So ⟨ξ⟩^sκ̂(ξ) is a multiplier as above.

**(M2)** ‖g‖_{H^{−s,r}} ≤ C(‖(−Δm)∗g‖_r + ‖g‖_1) for g ∈ L¹ ∩ L^∞. −Δm = |x|^{s−n} − b(x), where b ∈ C^∞(R^n) equals |x|^{s−n} for
|x| ≥ 1/8. The Fourier transform of |x|^{s−n} is c|ξ|^{−s} with c > 0. The Fourier transform of b is smooth for ξ ≠ 0 and, with
all derivatives, O(|ξ|^{−N}) for |ξ| ≥ 1 and all N, because Δ^N(x^αb) is integrable for large N. So there is R_0 ≥ 1 with
|(−Δm)^(ξ)| ≥ (c/2)|ξ|^{−s} for |ξ| ≥ R_0. Take χ_* ∈ C_c^∞ with χ_* = 1 on |ξ| ≤ R_0. Then
⟨ξ⟩^{−s}(1−χ_*(ξ)) = λ(ξ)(−Δm)^(ξ) with a multiplier λ as above, and ⟨D⟩^{−s}χ_*(D) maps L¹ to L^r.

### 6.4 The dual estimate and the end of the proof

**Proposition 5.** If g ∈ L¹(G;Λ), h ∈ H^{−s,r}(G;Λ) and d*(g+h) = 0, then ‖g‖_{H^{−s,r}} ≤ C(‖g‖_1 + ‖h‖_{H^{−s,r}}).

*Proof.* First let g ∈ L¹ ∩ L^∞. K∗g = ((−Δm)∗g, dd*(m∗g)), so by 𝒜(a) ≥ c_0|a|^r and Lemma 4
  c_0‖(−Δm)∗g‖_r^r ≤ ∫𝒜((−Δm)∗g)dx = ‖dd*(m∗g)‖_r^r + ∫Ψ(K∗g)dx ≤ ‖dd*(m∗g)‖_r^r + C‖g‖_1^r.
Now dd*(m∗(g+h)) = d(m∗d*(g+h)) = 0, so ‖dd*(m∗g)‖_r = ‖dd*(m∗h)‖_r ≤ C‖h‖_{H^{−s,r}} by (M1). Conclude with (M2).
For general g ∈ L¹ let ρ_ε be a standard mollifier, g_ε = ρ_ε∗g, h_ε = ρ_ε∗h. Then d*(g_ε+h_ε) = 0, the norms do not increase,
g_ε ∈ L¹ ∩ L^∞, so (g_ε) is bounded in the reflexive space H^{−s,r}. A weak limit point must be g. ∎

Proposition 5 is (5.3) for 𝓑 = H^{−s,r}. **Lemma 3 proves Theorem B.** ∎

## 7. Other domains, homogeneous spaces, identification of the spaces

**7.1 Bounded Lipschitz domains Ω, in particular (0,1)^n.** There is a bounded linear extension operator W^{s,p}(Ω) → W^{s,p}(R^n)
(Brezis-Mironescu 2018, Proposition 2.3, after Stein). Extend the coefficients of X, apply Theorem A or B on R^n, restrict Y.
Zero boundary values (as in Bourgain-Brezis, Theorem 5'') are not treated.

**7.2 Homogeneous norms on R^n.** Let ‖·‖_* be the norm of Ḃ^s_{p,q}(R^n), 1 < q ≤ p, or ‖X‖_* = ‖|D|^sX‖_p. *For every
X ∈ C_c^∞(R^n;Λ) there is Y ∈ L^∞ with dY = dX and ‖Y‖_∞ + ‖Y‖_* ≤ C‖X‖_*; the same holds in the completion of C_c^∞.*
Proof: for λ = 2^m let X^λ(x) = X(λx). As s = n/p, ‖X^λ‖_* = ‖X‖_*, while ‖X^λ‖_p = λ^{−n/p}‖X‖_p ≤ ‖X‖_* for large m. The
inhomogeneous norm is at most C(‖·‖_p + ‖·‖_*), and ‖·‖_* ≤ C·(inhomogeneous norm), as s > 0. So Theorem A or B applied to X^λ
gives Y^λ with ‖Y^λ‖_∞ + ‖Y^λ‖_* ≤ C‖X‖_*, and Y(x) = Y^λ(x/λ) has the same norms. For the completion let X_ν → X with
X_ν ∈ C_c^∞; dX_ν converges in the sense of distributions (for a test function ζ, ∂_iζ has finite norm in the dual space:
‖Δ̇_k∂_iζ‖_r ≤ C2^k2^{ks}‖ζ‖_1 for k ≤ 0). The Y_ν have a weak-∗ limit Y in L^∞ along a subsequence; Δ̇_kY_ν → Δ̇_kY pointwise, and
Fatou's lemma bounds ‖Y‖_* (for |D|^s use the equivalent square function norm). ∎

**7.3 W^{s,p} = B^s_{p,p} for s ∉ Z, W^{s,p} = H^{s,p} for s ∈ Z (1 < p < ∞), on R^n and T^n.** The first is Proposition 5.3 of
Brezis-Mironescu for R^n; here is a proof for both. Let first 0 < σ < 1 and I(f)^p = ∫_{|h|≤1/2}‖f(·+h)−f‖_p^p|h|^{−n−σp}dh; larger h
contribute at most C‖f‖_p^p to the Gagliardo integral.
(≤) For 2^{−i−1} < |h| ≤ 2^{−i}: 2^{iσ}‖f(·+h)−f‖_p ≤ CΣ_k2^{(i−k)σ}min(1,2^{k−i})·2^{kσ}‖Δ_kf‖_p. The kernel is summable since 0 < σ < 1, so
Young's inequality gives I(f) ≤ C‖f‖_{B^σ_{p,p}}.
(≥) For k ≥ 1, ∫χ_k^∨ = 0, so ‖Δ_kf‖_p^p ≤ C∫2^{kn}(1+2^k|h|)^{−N}‖f(·−h)−f‖_p^pdh; multiply by 2^{kσp}, sum over k, and use
Σ_{k≥1}2^{k(n+σp)}(1+2^k|h|)^{−N} ≤ C|h|^{−n−σp}.
For s = i+σ with an integer i ≥ 1, W^{s,p} = {f ∈ W^{i,p}: ∂^αf ∈ W^{σ,p}, |α| = i}, and ‖Δ_kf‖_p is comparable to
2^{−ki}Σ_{|α|=i}‖Δ_k∂^αf‖_p for k ≥ 1, since |ξ|^{2i} = Σ_{|α|=i}c_αξ^{2α}. For integer s the multipliers ξ^α⟨ξ⟩^{−s}, |α| ≤ s, and
⟨ξ⟩^s = Σ_{|α|≤s}c_αξ^α(ξ^α⟨ξ⟩^{−s}) give the claim.

## 8. What each part rests on

**(i) The Besov theorem on its own.** Theorem A uses Lemma 1, the identity for the spherical mean of dd*(ψa),
Littlewood-Paley theory for Besov spaces (Young's inequality only, no Mikhlin theorem) and Hahn-Banach. No preprint, and no
result about Bourgain-Brezis type problems, is used. On its own it settles Open Problem 2
- for every non-integer s, for all p ∈ (1,∞) and all 1 ≤ l ≤ n−1;
- for p = 2 (s = n/2), also when n is even and s is an integer, because B^s_{2,2} = H^s.

For integer s and p > 2 it gives less than what is asked: W^{s,p} = F^s_{p,2} ⊂ B^s_{p,p}, so it gives Y bounded and in
B^s_{p,p}, not in W^{s,p}. For integer s and p < 2 it gives nothing for general X ∈ W^{s,p} (F^s_{p,2} is not in B^s_{p,q}, q ≤ p).

**(ii) Integer s.** Three independent supports; one is enough.

| | p ≥ 2 (r ≤ 2) | p < 2 (r > 2) |
|---|---|---|
| this file | Theorem B; in Lemma 4 the "case r ≤ 2" | Theorem B; in Lemma 4 the "case r > 2" with (6.10) |
| Dai-Deng-Shi-Wu-Yang, arXiv:2608.07845v1 (8 Aug 2026) | Theorem 1.1, homogeneous spaces Ẇ^{n/p,p} = Ḟ^{n/p}_{p,2} on R^n | the same Theorem 1.1 |
| Arsénio, arXiv:2609.33876v2 (27 Nov 2026) | only p = 2 | Theorem 1.2 with q = 2 (Ḟ^{n/p}_{p,q}, 1 < p ≤ q ≤ 2), on R^n |

- Theorem 1.1 of Dai et al. rests on their Theorem 4.1 (operator-input Maz'ya Φ-inequality) and on (5.9), (6.7), (7.4).
  Our audit `lit-checks/P161.md` checked these for r ≤ 2, that is p ≥ 2, and found no gap (Section 14 there). For p < 2
  nobody in this project has audited them.
- Theorem 1.2 of Arsénio rests on his Proposition 1.3 (nonlinear cancellation). Not audited by this project.
- Both work on R^n. For T^n and for the cube only the present file gives a proof (or an additional transfer argument).
- **In the proofs of this file no statement of a preprint is used.** What was taken over are ideas; see Section 12.

If the auditor accepts Part I but not Part II, the answer to Open Problem 2 is: settled by this project for non-integer s;
for integer s settled on R^n by the two unrefereed preprints above.

## 9. What this does and does not settle

*Settled if this file is right:* Open Problem 2 as printed, for all 0 < s < n, all 1 ≤ l ≤ n−1, with a norm bound.
- Ours: s ∉ Z, 2 < p ≤ n − l (so 1 < s < n/2, l ≤ n−3). For example n = 4, l = 1, s = 3/2, p = 8/3.
- From the refereed literature, reproved here: s = 1 (Bourgain-Brezis 2007, Theorem 5); all s with l > n − p
  (Bousquet, Russ, Wang, Yung, J. Funct. Anal. 276 (2019), 1430-1478, Theorem 1.2: Ḟ^{s}_{p,q} on R^n, 1 < p, q < ∞).
- From preprints, reproved here: s ∉ Z with p ≤ 2; integer s with p ≤ n − l.
- Open cases of Open Problem 2 that remain: none.

*Not settled, not claimed:* the spaces B^s_{p,q} with q > p; the spaces F^s_{p,q} with q different from 2 and p (known for l > n−p by
Bousquet et al.); the approximation property behind the construction of Bourgain and Brezis (approximating a function by a bounded
one in all but one derivative); an explicit, continuous or linear choice of Y (the proof uses Hahn-Banach); zero boundary
values; constants.

## 10. Points for the auditor

1. Lemma 1: the Fubini step (4.4) with the division by b(x); the size of both error terms; the sum (4.6), for r < 2 and r ≥ 2.
2. Proposition 2(d): q ≤ p enters as q' ≥ r. Check that this is the right direction for q = p.
3. Section 5.1: (4.1) holds with exactly the constant in 𝒜, and (5.1) needs only l ≥ 1.
4. Proposition 2(b),(c) on T^n: j ≥ 3 only, low frequencies by Young's inequality.
5. Lemma 3: the pairs (ζ,−ζ) and (d*η,0); that Y is in both spaces at once.
6. The identification W^{s,p} = B^s_{p,p} for non-integer s (Section 7.3 and the convention in Section 1.3).
7. Lemma 4: estimates (6.8)-(6.10) and the two cases.
8. Is the answer consistent with known counterexamples? For l = 0 the statement is false (Y−X would be constant), and (5.1) fails.
   For p = ∞ or p = 1 nothing is claimed.
9. Novelty of the case s ∉ Z, 2 < p ≤ n − l. Searches made on 22 December 2026: a local index of the arXiv metadata
   (titles and abstracts, mathematics, up to December 2026) for "Bourgain-Brezis", "Hodge systems", "divergence equation" with Besov or
   fractional; the reference lists of Arsénio's two preprints; the works citing the 2007 paper since 2023 (82 works).

## 11. Numerical checks (sanity only)

Scripts in `scripts/`. n = 2, l = 1.
- `t1.py`, Lemma 1 for the smooth kernel with ψ = (6/π)(1−|x|²)^5: Σ_j|∫Ψ(H_j∗ω)| for N point masses at distance 2^{−1},...,2^{−N}
  from 0, with aligned or random directions and equal or geometric weights, total mass 1. r = 1.2: for N = 5, 10, 20, 40, 80 all
  sums are between 2.6 and 9.3, without growth. If 𝒜 is replaced by 1.05𝒜 (cancellation destroyed) the sum grows linearly:
  9.0, 10.1, 14.0, 23.8, 45.1. r = 1.5 behaves in the same way (2.8 to 18.8, against 14, 16, 24, 40, 76).
- `t2.py`, the homogeneous kernel (Lemma 4) by Monte Carlo, r = 1.25, 1.5, 3, 5, up to 40 point masses: |∫Ψ| stays bounded (at most
  6.2, 2.6, 0.11, 0.004), while ∫𝒜(u) with the same cut-off is much larger (up to 135, 31, 0.6; for r = 5 both are below 0.05).
- `t3.py`, (3.1), (3.2), (6.1), the mean of Q and the lower bound for 𝒜 for (n,l) = (2,1), (4,1), (4,2), (5,2), (6,3).

## 12. Credit

- **Problem:** Bourgain and Brezis 2007. The scheme "dual estimate plus Hahn-Banach" is theirs (C. R. Acad. Sci. Paris
  334 (2002), 973-976, for d = 2; J. Amer. Math. Soc. 16 (2003), Section 4) and Maz'ya's (p = 2, l = 1).
- **Profile** 𝒜(u) − |w|^r built from the projected kernel, and coercivity from the spherical mean (l/n)Id: Dai, Deng, Shi, Wu,
  Yang, arXiv:2608.07845v1 (unrefereed; the authors state that the derivations "are assisted by the TARS system via exploratory
  reasoning"). The trace-free operator P − (l/n)Id was used before in this problem by D. Arsénio, arXiv:2608.04237v1
  (4 August 2026). In arXiv:2609.33876v2 Arsénio documents similarities between 2608.07845 and his preprint; about the
  possibility that an AI system drew on his work he writes: "I do not state it as fact or allege deliberate misconduct by any
  author." The catalog should cite both and take no position.
- **Summation over the sources** (division by b(x), a^{r−2}T, sum over the scales) and the estimate of the interaction of the scales:
  Z. Long, W. Zou, arXiv:2611.41381v1, Lemmas 2.1, 2.2, Proposition 3.1, Corollary 6.5 (unrefereed; the authors used ChatGPT for
  translation, references, checking and simplifying), in the form rewritten in Section 6 of our `lit-checks/P161.md` (r ≤ 2).
  Background: D. Stolyarov's work on Maz'ya's Φ-inequalities.
- **Known ranges:** Bousquet-Mironescu-Russ 2013; Bousquet-Russ-Wang-Yung 2019; Arsénio 2608.04237, 2609.33876. Interpolation
  approach for the divergence equation: E. Curcă, arXiv:2604.23158v1 (Corollary for B^{d/q}_{q,q} is conditional there).
- **New here, as far as I know:** the observation that in the Besov scale the scales decouple, so that Lemma 1 (single-scale kernels,
  every r > 1) suffices and p > 2 is allowed; Theorem A for p > 2, l ≤ n−p; the case r > 2 of (6.6) in this form; the versions on
  T^n and the cube. Found by a helper of X2 and worked out by X2 (AI), 22 December 2026.

## 13. Sources read (at the places cited)

Bourgain-Brezis 2007, journal pdf, pp. 278-297. Bousquet-Russ-Wang-Yung, arXiv:1709.01762v3, Theorems 1.1, 1.2, Sections 1, 8.
Brezis-Mironescu 2018, journal pdf from Brezis's page, Section 2, Propositions 2.3 and 5.3. Dai et al., arXiv:2608.07845v1, TeX
source. Arsénio, arXiv:2608.04237v1 and 2609.33876v2, TeX sources. Long-Zou, arXiv:2611.41381v1, TeX source. Curcă,
arXiv:2604.23158v1, TeX source. The local copies are in `lit-checks/refs/P161/` and `lit/refs/X2/`. Not fetched (textbook facts):
Mikhlin-Hörmander multiplier theorem, de Leeuw's transference theorem, Fourier transform of |x|^{s−n}, Stein's extension operator.
