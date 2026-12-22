# P128 — the classes U and S_3: partial results (a new necessary condition for null sets in U; the answer for some families of sets)

Status of this file: corrected text, 22 December 2026, after the audit (AUDIT.md, 12:04 UTC: VALID WITH MINOR FIXES) and the blind reconstruction (BLIND.md, 12:08 UTC:
Theorems 1, 2(a), 2(b), 2(c), 3, 4(a), 4(b) RECONSTRUCTED). The version that was audited is CONSTRUCTOR.md (10:00 UTC, sha256 d29c02de…a27c); it is unchanged. Differences are marked
[D1]–[D13] in the text and listed in Section 10. No proof was changed. Written, audited and reconstructed by AI systems; no human has checked it.
Verdict: PARTIAL-CLAIM (the question asks for "the structure" of two classes of sets; it has no final yes/no form, and these results are not a characterization [D2]).
The file is self-contained: no theorem of the literature on U or S_3 is used in the proofs.

## 0. The question

A. Aleksandrov, J. Bourgain, M. Giesecke, V. Havin, Yu. Vymenets, *Uniqueness and free interpolation for logarithmic potentials and the Cauchy
problem for the Laplace equation in R²*, GAFA 5 (1995), 529–571 (page images read), Section 0.6, p. 533:

> "The structure of sets of classes U and S_3 remains rather unclear. There is a large gap between the known necessary condition for E ∉ U
> (m(E) = 0) and the sufficient one given by the above corollary (E' is finite). At the same time theorem 3 shows that theorem 2 and its
> corollary are sharp (in a sense)."

and p. 561: "E ∈ U ⇒ E'_b is infinite. (1) All we know in the opposite direction is m(E) > 0 ⇒ E ∈ U. (2) The gap between the necessary condition (1)
and the sufficient condition (2) is immense."

**Definitions.** D = open unit disc, T = ∂D = R/2πZ (points of T are given by their angles). H¹ = all real u ∈ C¹(D ∪ T) with Δu = 0 in D; D_n, D_τ =
normal and tangential derivative on T. Let E ⊂ T be closed and not empty.
* E ∈ U (uniqueness set): u ∈ H¹, u|E = 0, D_n u|E = 0 imply u = 0.
* E ∈ S_3: the map u ↦ D_n u|E sends {u ∈ H¹ : u|E = 0} *onto* C(E).
* E' = limit points of E, E'' = (E')'. 𝓛(E) = the complementary arcs of E. A point of E' that is an end point of some ℓ ∈ 𝓛(E) is a *unilateral*
  limit point; the other points of E' are *bilateral*; E'_b is their set.

|x − y| ≤ π is the distance on T, |A| the length of A ⊂ T. "Null" means |E| = 0. (Sets with |E| > 0 are in U and not in S_3.)

**The new quantity.** For a closed null set E and x ∈ E put

  M_E(x) = ∫_T dist(θ, E) / sin²((x − θ)/2) dθ ∈ (0, ∞],  E_* = {x ∈ E : M_E(x) < ∞}.

This is a Marcinkiewicz integral. It is infinite at isolated points and at unilateral limit points (near such x one has dist(θ,E) = |θ − x| on one side),
so E_* ⊂ E'_b. It is also infinite at every point x where E has positive porosity: if there are arcs J_n free of E in {|θ − x| < r_n}, r_n → 0, |J_n| ≥ γr_n, then
∫_{J_n} dist(θ,E) sin^{−2}((x − θ)/2) dθ ≥ (|J_n|²/4)(4/r_n²) ≥ γ², and one can choose the J_n disjoint (unless x is an end point of an arc free of E). In the notation of Vymenets (Zap. Nauchn. Sem. POMI 222 (1995), 78–123)
E_* = {x : F_x^E ∈ L¹(T)}, see Remark 2.4; he calls this property "especially interesting" (end of his §5), because all non-trivial sets of U known to him have
infinitely many such points.

### Results

**Theorem 1.** Let E be a closed null set. If E_* is finite, then E ∈ S_3, and therefore E ∉ U.
In other words: *a null set in U has infinitely many points x with M_E(x) < ∞.*

This contains the known sufficient conditions of this kind (ABGHV 4.7: E'_b finite; Vymenets, Theorem 2: E countable with finitely many points of zero
porosity) and does not need countability. [D3] It does not contain Carleson's theorem, by which Beurling–Carleson sets (null sets with Σ_{ℓ∈𝓛(E)} |ℓ| log(1/|ℓ|) < ∞) are not in U (Carleson 1952; quoted
from Vymenets, pp. 119–120). There are now two necessary conditions for a null set in U: E_* is infinite, and Σ|ℓ| log(1/|ℓ|) = ∞. Neither implies the other: the set in 5.6 is a Beurling–Carleson set with infinite E_*, and the
set at the end of Section 7 has E_* = ∅ and is not a Beurling–Carleson set.

**Theorem 2.** Let E be a closed null set such that E'' is finite and every a ∈ E'' is a unilateral limit point of E.
(a) If Σ_{b ∈ E_*} dist(b, E'')^{1/2} < ∞, then E ∉ U.
(b) If E'' = {a} and E_* is lacunary at a [D1] (that is, E_* is finite, or E_* = {b_1, b_2, …} with distinct b_k and limsup_k |b_{k+1} − a| / |b_k − a| < 1), then E ∈ S_3.
(c) Both conditions are sharp, in the following sense [D2]. Let 0 < c < 2π and let b_k ∈ (0, c) decrease strictly to 0.
  If Σ b_k^{1/2} = ∞, there is a countable closed E ⊂ [0, c] with E' = {0} ∪ {b_k}, E'' = {0}, E_* = {b_k} and E ∈ U.
  If sup_k b_{k+1}/b_k = 1, there is a countable closed E ⊂ [0, c] with the same E', E'', E_* and E ∉ S_3.

So for a sequence b_k ↓ 0 in (0,c): *all* closed sets E ⊂ [0,c] with E' = {0} ∪ {b_k} are outside U if and only if Σ b_k^{1/2} < ∞, and *all* of them are in S_3 if and only
if limsup b_{k+1}/b_k < 1 (which is the same as sup b_{k+1}/b_k < 1, because the b_k decrease strictly). These are the Blaschke condition and Carleson's interpolation condition in the complement of an arc with end point 0. If 0 may be approached
from both sides, there is no such condition: this is Bourgain's theorem (ABGHV, Theorem 3; see 5.4).
[D2] So "sharp" means best possible for the family of all E with the given limit points. The theorem does not decide each single set: if Σ b_k^{1/2} = ∞, some of the sets E with E' = {0} ∪ {b_k} are in U and others are in S_3
(choose the points of E so sparse near the b_k that M_E(b_k) = ∞ for all k; then Theorem 1 applies).

**Corollary (a correction to the literature, and the converse of a theorem of Vymenets).** Vymenets, p. 101, (3.1)–(3.4), considers the sets
  E_1 = {1} ∪ {e^{iβ_n} : n ≥ 1} ∪ {e^{iγ^n_k} : n ≥ 1, k ∈ Z}, π > β_1 > β_2 > …, β_{n+1} ≤ β_n/2,
where (γ^n_k)_{k∈Z} lies between β_{n+1} and β_n and accumulates exactly at these two points. For *every* choice of the γ^n_k one has E_1 ∈ S_3, hence E_1 ∉ U: this is Theorem 2(b), because
E_1 lies in the upper half circle, so that 1 is a unilateral limit point, and (E_1)_* ⊂ {β_n} is lacunary. Three consequences:
* [D6] As printed, the Proposition on p. 101 of that paper and the explicit example on p. 102 (β_n = π/2^n, "the following set is a uniqueness set for the class H_1") are not correct. See 5.5 for the place of the gap and for what
  remains true: both statements become true if the complex conjugate points are added to the set, and the existence theorems of the paper hold (AUDIT.md, Remarks C and D). Bourgain's theorem is not affected. I read the Russian
  original; the English translation (J. Math. Sci. 87 (1997), 3828–3858) was not seen.
* If the γ^n_k are so dense that E_1 has porosity 0 at every e^{iβ_n}, n ≥ 2, then E_1 is a countable closed set in S_3 with infinitely many points of zero porosity. So the converse of Vymenets' Theorem 2 is
  false. (After this theorem, p. 115, he writes: "We do not know whether the converse is true"; my translation.)
* The set used on p. 120 to prove that there are closed null sets outside U ∪ S_3 (his Corollary 2 of Lemma 18; β_n = π/2^n again, all points in the upper half circle) belongs to S_3. The statement itself is true: by Theorem 2 (a) and (c) with b_k = (k + 1)^{−4} there is
  a countable closed E with E ∉ U, E ∉ S_3, and E can be a Beurling–Carleson set (5.6).

**Theorem 3 (topology).** For a closed set E ⊂ T the following are equivalent: (i) E'_b is finite; (ii) h(E) ∈ S_3 for every homeomorphism h of T;
(iii) h(E) ∉ U for every homeomorphism h of T.
So "E'_b finite" cannot be weakened to any other topological condition; what remains is a metric question.

**Theorem 4 (symmetric Cantor sets).** Let E = E(ε_1, ε_2, …) be the Cantor set obtained from an arc of length L_0 < 2π by removing, in step j, from each
of the 2^{j−1} arcs the open middle arc of relative length ε_j ∈ (0,1). Let P_k = ∏_{j≤k}(1 − ε_j) → 0 (that is, |E| = 0).
(a) If Σ ε_j² = ∞, then E ∈ S_3 (so E ∉ U).
(b) If Σ ε_j² < ∞ and limsup_k P_k log(1/η_k) = ∞ with η_k = Σ_{j>k} ε_j², then E ∈ U.
Example for (b): ε_j = 1/N_i on N_i consecutive steps, i = 1, 2, …, with N_i = ⌈exp(5^i)⌉. (Then P_k ≥ 4^{−i} at the end of the i-th block and η_k ≤ 2/N_{i+1}.) This is a
completely explicit null set in U. ([D6] It is not the only explicit one: the set on p. 102 of Vymenets' paper together with its mirror image is in U, see 5.5.) Part (a) gives sets of S_3 that are perfect, not porous and not Beurling–Carleson sets (end of Section 7).

## 1. Reformulation in the disc algebra

A(D) is the disc algebra. For a bounded real function h on T let

  H[h](z) = (1/2π) ∫_T h(θ) (e^{iθ} + z)/(e^{iθ} − z) dθ (z ∈ D),  κ_x(θ) = cot((x − θ)/2),  h̃(x) = (1/2π) p.v.∫_T h(θ) κ_x(θ) dθ.

(e^{iθ} + e^{ix})/(e^{iθ} − e^{ix}) = i κ_x(θ). If h ∈ C^∞(T), then H[h] ∈ A(D) with boundary values h + i h̃. We use

(1.1) |t|/π ≤ |sin(t/2)| ≤ |t|/2 and |cot(t/2)| ≤ 2/|t| for 0 < |t| ≤ π; ∂_θ κ_x(θ) = 1/(2 sin²((x − θ)/2)).

(1.2) If v ∈ C^∞(T) and x ∉ supp v, then (v')~(x) = −(1/4π) ∫ v(θ) / sin²((x − θ)/2) dθ (integration by parts).

(1.3) If Φ ∈ A(D), Φ(0) = 0 and g = Im Φ|_T, then Φ = i H[g] in D, and for *every* x ∈ T the principal value g̃(x) exists and equals −Re Φ(x).

*Proof of (1.3).* Im Φ and Im(iH[g]) = Re H[g] are both the Poisson integral of g, so Φ − iH[g] is a real constant; at 0 it is −i·mean(g) = −i Im Φ(0) = 0. Let r = 1 − ε
≥ 1/2 and let Q_r(t) = 2r sin t/(1 − 2r cos t + r²), so that Im H[g](re^{ix}) = (1/2π)∫ g(x − t) Q_r(t) dt. One has cot(t/2) − Q_r(t) = cot(t/2)(1 − r)²/(1 − 2r cos t + r²),
which is at most π² ε² |t|^{−3} for ε ≤ |t| ≤ π, and |Q_r(t)| ≤ 2|t|/ε² for |t| ≤ ε. All kernels are odd, so g(x − t) may be replaced by g(x − t) − g(x). The integrals of the two
bounds over |t| ≥ ε and |t| ≤ ε are at most π² and 2, and for fixed δ > 0 the integral of the first bound over |t| ≥ δ tends to 0. As g is continuous at x,
(1/2π)∫_{|t|>ε} g(x − t) cot(t/2) dt − Im H[g]((1 − ε)e^{ix}) → 0. Finally Im H[g](re^{ix}) = −Re Φ(re^{ix}) → −Re Φ(x). ∎

For a closed null set E ≠ ∅ let

  J_E = {Φ ∈ A(D) : Φ(0) = 0, ∫_ℓ Im Φ dθ = 0 for every ℓ ∈ 𝓛(E)}, with the norm ‖Φ‖ = max |Φ|.

It is a real Banach space.

**Lemma 1.** Let E be a closed null set, E ≠ ∅.
(a) For u ∈ H¹ let G be analytic in D with Im G = u and Φ_u = izG'. Then u ↦ Φ_u maps {u ∈ H¹ : u|E = 0} bijectively onto J_E, and D_τ u = Im Φ_u, D_n u = −Re Φ_u on T.
(b) E ∈ U ⇔ (Φ ∈ J_E, Re Φ|E = 0 ⇒ Φ = 0).  E ∈ S_3 ⇔ {Re Φ|E : Φ ∈ J_E} = C(E).
(c) If Φ ∈ J_E, then Im Φ = 0 on E'.
(d) If E ∈ S_3, then E ∉ U.
(e) If E is closed and |E| > 0 (this is the only place where E is not null), then E ∈ U and E ∉ S_3.

*Proof.* (a) G' = u_y + i u_x is continuous on the closed disc, so Φ_u ∈ A(D), Φ_u(0) = 0. ∂_θ G(re^{iθ}) = Φ_u and r∂_r G = −iΦ_u; the imaginary parts give D_τ u = Im Φ_u,
D_n u = −Re Φ_u. If u|E = 0, then ∫_ℓ Im Φ_u = ∫_ℓ D_τ u = 0 for ℓ ∈ 𝓛(E). Conversely let Φ ∈ J_E and G(z) = ∫_0^z Φ(ζ)/(iζ) dζ. Then G' = Φ/(iz) ∈ A(D), so u = Im G ∈ H¹,
and for x, y ∈ E the difference u(y) − u(x) is the integral of Im Φ over an arc from x to y, which is the sum of the integrals over the arcs of 𝓛(E) in it, because |E| = 0.
So u is constant on E; subtract this constant. Φ_u = 0 implies u constant, hence u = 0 if u|E = 0.
(b) follows from (a). (c) Let x_n ∈ E tend to x ∈ E' strictly monotonically. Between x_n and x_{n+1} there is an arc of 𝓛(E), and Im Φ has a zero on it. Let n → ∞.
(d) If E ∈ S_3 ∩ U, then r : J_E → C(E), rΦ = Re Φ|E, is a bijection, so an isomorphism of Banach spaces. Let ℓ ∈ 𝓛(E), a ∈ ℓ. The functional Φ ↦ Re Φ(a) is bounded on J_E, so there
is a measure λ on E with Re Φ(a) = ∫ Re Φ dλ for all Φ ∈ J_E. Take Φ = iH[v'] with v ∈ C_c^∞(ℓ∖{a}); it belongs to J_E, and by (1.2) Re Φ = −(v')~ = (1/4π)∫ v / sin²((x − θ)/2) dθ at
x = a and at x ∈ E. Hence sin^{−2}((a − θ)/2) = ∫_E sin^{−2}((x − θ)/2) dλ(x) for θ ∈ ℓ∖{a}. As θ → a the left side is unbounded and the right side is bounded. Contradiction.
(e) If u ∈ H¹, u|E = 0, then D_τ u = 0 on E'; and E∖E' is countable. So if D_n u = 0 on a set A ⊂ E with |A| > 0, then Φ_u = 0 on A ∩ E', |A ∩ E'| > 0, and Φ_u = 0 by the theorem of F. and M. Riesz, so u = 0. With A = E: E ∈ U. If E were in
S_3, choose x_0 ∈ E, an open arc V ∋ x_0 with |E∖V| > 0, and u with u|E = 0, D_n u|E = max(0, δ − |x − x_0|), δ > 0 so small that this function is 0 on E∖V. Then u = 0 by what was just said, a contradiction at x_0. ∎

If E_1 ⊂ E_2 and E_1 ∈ U, then E_2 ∈ U (obvious from the definition). This will be used without comment.

## 2. Whitney arcs and a selection lemma

Let E be a closed null set. For ℓ = (s, s + L) ∈ 𝓛(E) take the arcs (s + L/4, s + 3L/4), (s + 2^{−n−2}L, s + 2^{−n−1}L) and (s + L − 2^{−n−1}L, s + L − 2^{−n−2}L), n ≥ 1. Let W(E) be the
family of all these arcs, for all ℓ ∈ 𝓛(E). They are pairwise disjoint, they cover T∖E up to a countable set, their lengths are ≤ π, and

(2.1) |ω|/2 ≤ dist(ω, E) ≤ |ω| for ω ∈ W(E).

For an arc ω and x ∈ T let |x − ω| be the distance from x to ω and **ρ_x(ω) = |x − ω| + |ω|**.

(2.2) *If x ∈ E, M_E(x) = ∞ and O is open, x ∈ O, then Σ_{ω ∈ W(E), ω ⊂ O} |ω|²/ρ_x(ω)² = ∞.*

*Proof.* For θ ∈ ω ∈ W(E): dist(θ,E) ≤ 2|ω|, and |x − θ| ≥ |x − ω| ≥ ρ_x(ω)/3 by (2.1). So ∫_ω dist(θ,E) sin^{−2}((x − θ)/2) dθ ≤ 18π² |ω|²/ρ_x(ω)², and the sum over all ω ∈ W(E) is infinite.
Let {|θ − x| < δ} ⊂ O. The arcs with |x − ω| ≥ δ/3 contribute at most Σ 9|ω|²/δ² < ∞. If |x − ω| < δ/3, then |ω| ≤ 2|x − ω| < 2δ/3, so ω ⊂ {|θ − x| < δ} ⊂ O. ∎

**Lemma 2 (test functions).** Fix ψ ∈ C_c^∞((0,1)), ψ ≥ 0, supp ψ ⊂ [1/4, 3/4], ∫ψ > 0. For an arc ω = (s, s + |ω|), |ω| ≤ π, let v_ω(θ) = |ω| ψ((θ − s)/|ω|) and R_ω = −(v_ω')~. There are absolute
constants A_1 ≥ 1 ≥ a_1 > 0 with |v_ω'| ≤ A_1, |R_ω(x)| ≤ A_1 |ω|²/ρ_x(ω)² for all x ∈ T, and R_ω(x) ≥ a_1 |ω|²/ρ_x(ω)² for all x ∉ ω.

*Proof.* Let x ∉ ω. For θ ∈ supp v_ω we have ρ_x(ω)/4 ≤ |x − ω| + |ω|/4 ≤ |x − θ| ≤ ρ_x(ω), and ∫ v_ω = |ω|² ∫ψ. Use (1.2) and (1.1). Let x ∈ ω. Then ρ_x(ω) = |ω|, and with w = v_ω', supp w ⊂
{|θ − x| < |ω|}: |w̃(x)| = (1/2π)|∫_{|θ−x|<|ω|} (w(θ) − w(x)) κ_x(θ) dθ| ≤ (1/2π)·2|ω|·(max|ψ''|/|ω|)·2. ∎

**Lemma 3 (selection).** Let 𝓞 be a countable family of pairwise disjoint arcs of T. There is a subfamily 𝓢 ⊂ 𝓞 such that the sums
S(x) = Σ_{ω∈𝓢} |ω|²/ρ_x(ω)² and T(x) = Σ_{ω∈𝓞} |ω|²/ρ_x(ω)² satisfy
(i) S(x) ≤ 13 and (ii) S(x) ≥ min(1/128, T(x)/43), for every x ∈ T. In particular S(x) ≥ 1/128 if T(x) = ∞.

*Proof.* Enumerate 𝓞 = {ω_1, ω_2, …} with |ω_1| ≥ |ω_2| ≥ …; let c_i be the centre of ω_i. Go through the list and select ω_i if and only if the sum of |ω_j|²/ρ_{c_i}(ω_j)² over the
arcs ω_j, j < i, selected before is ≤ 1. Let 𝓢 be the family of selected arcs.
(i) It suffices to bound the sum over a finite subfamily 𝓢_N = 𝓢 ∩ {ω_1, …, ω_N} ≠ ∅. Let ω_m ∈ 𝓢_N minimize ρ := ρ_x(ω_m). The term of ω_m is ≤ 1. For j < m, ω_j ∈ 𝓢_N: ρ_{c_m}(ω_j) ≤ |c_m − x| + ρ_x(ω_j)
≤ ρ_x(ω_m) + ρ_x(ω_j) ≤ 2ρ_x(ω_j), so these terms together are ≤ 4·1. For j > m: |ω_j| ≤ |ω_m| ≤ ρ and ρ_x(ω_j) ≥ ρ. Those with 2^nρ ≤ ρ_x(ω_j) < 2^{n+1}ρ are disjoint and contained in {|θ − x| ≤ 2^{n+1}ρ},
so their total length is ≤ 2^{n+2}ρ and their terms add up to ≤ ρ·2^{n+2}ρ/(4^nρ²) = 4·2^{−n}. Sum over n ≥ 0: ≤ 8. Total 13.
(ii) Suppose S(x) < 1/128. Let ω_i be an arc that was not selected. Then the sum of |ω_j|²/ρ_{c_i}(ω_j)² over selected j < i is > 1. The part of it with ρ_x(ω_j) ≤ 8ρ_{c_i}(ω_j) is ≤ 64 S(x) < 1/2. So the part
with ρ_x(ω_j) > 8ρ_{c_i}(ω_j) is > 1/2; call these j's *close to i*. For such j, ρ_x(ω_j) ≤ |x − c_i| + ρ_{c_i}(ω_j) ≤ ρ_x(ω_i) + ρ_x(ω_j)/8 (|x − c_i| ≤ ρ_x(ω_i) holds for all x), so ρ_x(ω_i) ≥ (7/8)ρ_x(ω_j). Therefore
  Σ_{i not selected} |ω_i|²/ρ_x(ω_i)² ≤ 2 Σ_i Σ_{j close to i} (|ω_i|²/ρ_x(ω_i)²)(|ω_j|²/ρ_{c_i}(ω_j)²) ≤ 2(8/7)² Σ_{j selected} (|ω_j|²/ρ_x(ω_j)²) Σ_{i>j} |ω_i|²/ρ_{c_i}(ω_j)².
In the inner sum |ω_i| ≤ |ω_j|. The ω_i with 2^n|ω_j| ≤ ρ_{c_i}(ω_j) < 2^{n+1}|ω_j| are disjoint and lie within distance 2^{n+1}|ω_j| of ω_j; their total length is ≤ (1 + 2^{n+2})|ω_j| ≤ 2^{n+3}|ω_j|. So the inner sum is
≤ Σ_n 2^{n+3}·4^{−n} = 16. Hence the sum over the arcs that are not selected is ≤ 2·(64/49)·16·S(x) < 42 S(x), and T(x) ≤ 43 S(x). ∎

**Remark 2.4 (connection with Vymenets' function).** For x ∈ E and ℓ ∈ 𝓛(E) with end points c, d he puts F_x^E = |c − d|/(|c − x||d − x|) on ℓ (chordal distances; +∞ if x is an end point). For x ∈ E'_b and δ = dist(x,ℓ) > 0 the
integral of F_x^E over ℓ is comparable to |ℓ|²/(δ(δ + |ℓ|)) if |ℓ| ≤ π/2 [D9] (the at most three longer arcs give a finite contribution), and ∫_ℓ dist(θ,E) sin^{−2}((x − θ)/2) dθ is comparable to |ℓ|²/δ² if |ℓ| ≤ δ and is bounded below by a positive constant if |ℓ| > δ. If one of the two sums over ℓ is
finite, only finitely many ℓ have |ℓ| > δ, so both are finite. Hence E_* = {x ∈ E : F_x^E ∈ L¹(T)}. This remark is not used below.

## 3. Proof of Theorem 1

Let C(T)² carry the norm max_θ (f(θ)² + g(θ)²)^{1/2}. The map Φ ↦ (Re Φ, Im Φ)|_T embeds J_E isometrically into C(T)².

**Proposition 4.** Let E be a closed null set and let μ, ν be finite real measures on T with ∫ Re Φ dμ + ∫ Im Φ dν = 0 for all Φ ∈ J_E. Then |μ|({x ∈ E : M_E(x) = ∞}) = 0.

*Proof.* Let Z = {x ∈ E : M_E(x) = ∞}; it is a Borel set, because M_E is lower semicontinuous (Fatou). Suppose |μ|(Z) > 0. Replacing (μ,ν) by (−μ,−ν) if necessary, and using the Hahn decomposition and inner regularity, we find a
compact set A ⊂ Z such that μ|_A is a positive measure and m := μ(A) > 0. For n ≥ 1 let O = O_n = {x : dist(x,A) < 1/n}. As A is compact and |A| = 0, |O_n| → 0 and (|μ| + |ν|)(O_n∖A) → 0.
Let 𝓞 = {ω ∈ W(E) : ω ⊂ O}, let 𝓢 ⊂ 𝓞 be the family of Lemma 3 and let 𝓢_1 ⊂ 𝓢_2 ⊂ … be finite with union 𝓢. By (2.2) and Lemma 3, S ≥ 1/128 on A and S ≤ 13 on T.
Put v_N = Σ_{ω∈𝓢_N} v_ω and Φ_N = iH[v_N']. As v_N ∈ C_c^∞(T∖E), we have ∫_ℓ v_N' = 0 for every ℓ ∈ 𝓛(E), and Φ_N(0) = i·mean(v_N') = 0. So Φ_N ∈ J_E. Moreover Im Φ_N = v_N' is bounded by A_1, vanishes outside O and on E,
and Re Φ_N = R_N := Σ_{ω∈𝓢_N} R_ω satisfies |R_N| ≤ 13A_1 on T, and on E (which does not meet the arcs ω) it increases with N to a function ≥ a_1 S. By monotone convergence lim_N ∫_A R_N dμ ≥ a_1 m/128.
The hypothesis gives
  ∫_A R_N dμ = −∫_{O∖A} R_N dμ − ∫_{T∖O} R_N dμ − ∫_{O∖A} v_N' dν.
The first and the third term on the right are at most 13A_1 (|μ| + |ν|)(O_n∖A). In the second term, for x ∉ O, |R_N(x)| ≤ A_1 min(13, Σ_{ω⊂O} |ω|²/dist(x,O)²) ≤ A_1 min(13, |O_n|²/dist(x,O_n)²). For fixed x ∉ A this tends to 0 as n → ∞,
so by dominated convergence the second term is ≤ γ_n with γ_n → 0 independent of N. Letting first N → ∞ and then n → ∞ we get a_1 m/128 ≤ 0. Contradiction. ∎

[D7] The scheme of the next corollary and of the proof of Theorem 1 (if the relevant parts of the annihilating measures are carried by a finite set, then E ∈ S_3) is that of ABGHV, 4.5–4.7. New is Proposition 4.

**Corollary 5 (only E_* matters).** Let E be a closed null set and r : J_E → C(E), rΦ = Re Φ|E.
(a) If λ_n are measures on E with ‖λ_n‖ = 1 and ‖r*λ_n‖ → 0 (norm in J_E*), then |λ_n|(E∖E_*) → 0.
(b) E ∈ S_3 if and only if there is γ < ∞ with ‖λ‖ ≤ γ‖r*λ‖ for all measures λ on E that are carried by E_* (that is, |λ|(E∖E_*) = 0).

*Proof.* (a) By the Hahn–Banach theorem the functional r*λ_n on J_E ⊂ C(T)² is given by measures α_n, β_n with ‖α_n‖ + ‖β_n‖ ≤ 2‖r*λ_n‖. So the pair (λ_n − α_n, −β_n) annihilates J_E, and Proposition 4 gives |λ_n − α_n|(E∖E_*) = 0. Hence
|λ_n|(E∖E_*) ≤ ‖α_n‖ → 0.
(b) r is onto if and only if ‖λ‖ ≤ γ‖r*λ‖ for *all* measures λ on E, with some γ. If this fails, take λ_n as in (a) and let λ_n' be the restriction of λ_n to E_*. Then ‖λ_n'‖ → 1 and ‖r*λ_n'‖ ≤ ‖r*λ_n‖ + |λ_n|(E∖E_*) → 0. So the inequality fails also for the measures carried by E_*. ∎

*Proof of Theorem 1.* Let E_* be finite. The space of measures carried by E_* has finite dimension, so by Corollary 5(b) we only have to show that r*λ ≠ 0 if λ = Σ_j c_jδ_{a_j} ≠ 0, a_j ∈ E_* distinct. Suppose Σ_j c_j Re Φ(a_j) = 0 for all Φ ∈ J_E. Insert
Φ = iH[v'], v ∈ C_c^∞(ℓ), ℓ ∈ 𝓛(E). By (1.2) the function Σ_j c_j sin^{−2}((a_j − θ)/2) vanishes for θ ∈ ℓ, so it vanishes identically as a meromorphic function of the complex variable θ; its double poles at the points a_j show that all c_j = 0. So E ∈ S_3, and E ∉ U by Lemma 1(d). ∎

(For E_* = ∅ and E porous this gives another proof of the inclusion Por ⊂ S_3 of ABGHV.)

## 4. Proof of Theorem 2 (a) and (b)

### 4.1 A multiplier that is real on E

Let E be as in Theorem 2. If E'' = ∅, then E' is finite, so E_* is finite, and Theorem 1 applies. Let E'' = {a_1, …, a_n}, n ≥ 1. E' ∖ E'' and E ∖ E' are countable, so E is countable. Each a_i is an end point of exactly one ℓ_i ∈ 𝓛(E). Choose a closed
arc Y_i ⊂ {a_i} ∪ ℓ_i with end points a_i and a_i* ∈ ℓ_i, such that Y_1, …, Y_n are pairwise disjoint. Let Y = ∪Y_i, I = T∖Y. Then Y ∩ E = E''.

The Möbius map m_i(z) = κ_i (z − e^{ia_i})/(z − e^{ia_i*}) with a suitable constant κ_i, |κ_i| = 1, maps T onto R ∪ {∞}, Y_i onto [−∞, 0] and T∖Y_i onto (0,∞). Let w_i = m_i^{1/2} (principal branch, on the complement of the arc Y_i in the
sphere). It is analytic there, with values in the right half plane; it is positive on T∖Y_i; and restricted to D it extends continuously to D ∪ T, with values in {Re w ≥ 0} ∪ {∞}, w_i(a_i) = 0, w_i(a_i*) = ∞. (D is mapped by m_i onto a half plane bounded by R, and by w_i
onto a quadrant.) Near a_i, on T∖Y_i, w_i(e^{iθ}) is comparable to |θ − a_i|^{1/2}.

Let E_* be split into sets B_1, …, B_n, b ∈ B_i if a_i is a nearest point of E'' (ties are broken arbitrarily). As E_* ⊂ E'∖E'' accumulates only at E'', B_i accumulates at most at a_i. Put
  **F = ∏_{i=1}^n [ w_i/(1 + w_i) · ∏_{b∈B_i} (w_i − w_i(b))/(w_i + w_i(b)) ].**
By hypothesis (a), Σ_{b∈B_i} w_i(b) < ∞, so the Blaschke product converges, locally uniformly in {Re w ≥ 0} ∪ {∞} without the point 0, and it is bounded by 1. The factor w_i/(1 + w_i) is bounded by 1 and tends to 0 at a_i. Hence:

(4.1) F ∈ A(D), F ≢ 0; F is real-valued and real-analytic on I; F = 0 on E''; the zeros of F on I are exactly the points of E_*; F(0) ≠ 0.

(The zeros of the i-th product, as a function on the complement of Y_i, are the points e^{ib}, b ∈ B_i.)

### 4.2 Local functions at the points with M_E = ∞

**Lemma 6.** There is an absolute constant A_2 with the following property. Let p ∈ E ∩ I, M_E(p) = ∞ (so p ∉ E_*, F(p) ≠ 0), and let δ > 0. There is a real function h ∈ C^∞(T) such that
(i) supp h is a compact subset of (p − δ, p + δ)∖E; (ii) ∫_ℓ F h dθ = 0 for every ℓ ∈ 𝓛(E); (iii) h̃(p) = 1; (iv) |H[h]| ≤ A_2 on D ∪ T; (v) |H[h](z)| ≤ δ for z ∈ D ∪ T with |z − e^{ip}| ≥ δ.

*Proof.* Let 0 < r < δ/2 be so small that (p − 2r, p + 2r) ⊂ I and F ≠ 0 there; further restrictions on r will follow. By (2.2) and Lemma 3, applied to 𝓞 = {ω ∈ W(E) : ω ⊂ (p − r, p + r)}, there is a finite family 𝓢_0 ⊂ 𝓞 with Σ_{𝓢_0} |ω|²/ρ_p(ω)² ≥ 1/256 and
Σ_{𝓢_0} |ω|²/ρ_x(ω)² ≤ 13 for all x. Let v = Σ_{𝓢_0} v_ω and h_1 = −F(p) v'/F (and h_1 = 0 outside supp v). Then ∫_ℓ F h_1 = −F(p)∫_ℓ v' = 0. Write h_1 = −v' − k with k = v' g_1, g_1 = F(p)/F − 1. By Lemma 2, R := −(v')~ satisfies |R| ≤ 13A_1 on T and R(p) ≥ a_1/256.
There is a constant C_F (depending on F and p, not on r) with |g_1(θ)| ≤ C_F r and |g_1(θ) − g_1(x)| ≤ C_F|θ − x| for θ, x ∈ (p − 2r, p + 2r). For x in this arc k̃(x) = g_1(x)(v')~(x) + (1/2π)∫ v'(θ)(g_1(θ) − g_1(x)) κ_x(θ) dθ, so |k̃(x)| ≤ 13A_1C_F r + (1/2π)·2r·A_1·2C_F. For the
other x we have |κ_x| ≤ 2/r on (p − r, p + r), so |k̃(x)| ≤ (1/2π)·2r·A_1C_F r·2/r. So |k̃| ≤ C'r on T. For small r therefore h̃_1(p) = R(p) − k̃(p) ≥ a_1/512, |h̃_1| ≤ 13A_1 + 1, |h_1| ≤ 2A_1. Put h = h_1/h̃_1(p). Then (i), (ii), (iii) hold, and |h| + |h̃| ≤ A_2 := (512/a_1)(15A_1 + 1),
which gives (iv) by the maximum principle. If |z − e^{ip}| ≥ δ, then |e^{iθ} − z| ≥ δ/2 on supp h, so |H[h](z)| ≤ (1/2π)·2r·A_2·4/δ, which is ≤ δ for small r. ∎

### 4.3 The construction

Let 𝒫 = E∖(E_* ∪ E'') = {p_1, p_2, …}; it consists of points of I with M_E = ∞ and F ≠ 0. Let 𝒫 = 𝒫_0 ∪ 𝒫_1, 𝒫_0 = E∖E' (isolated points of E) and 𝒫_1 = 𝒫 ∩ E' (these are isolated points of E', because they are not in E''). Let ε_0 = 1/(4(1 + A_2)). [D8] In this paragraph distances are chordal distances in the plane. Choose δ_j ∈ (0, ε_0 2^{−j}) so small that the sets
Δ_j = {z ∈ D ∪ T : |z − e^{ip_j}| < δ_j} satisfy:
 * Δ_j ∩ Y = ∅ for all j;
 * if p_j ∈ 𝒫_0, then Δ_j ∩ E = {p_j}; the Δ_j with p_j ∈ 𝒫_0 are pairwise disjoint (take δ_j less than half of the distance from p_j to E∖{p_j});
 * if p_j ∈ 𝒫_1, then Δ_j ∩ E' = {p_j}; the Δ_j with p_j ∈ 𝒫_1 are pairwise disjoint (take δ_j less than half of the distance from p_j to E'∖{p_j}).
Let h_j be the function of Lemma 6 for p = p_j, δ = δ_j. Put m_{ij} = h̃_j(p_i). Then m_{jj} = 1, |m_{ij}| ≤ ε_0 2^{−j} if p_i ∉ Δ_j, and |m_{ij}| ≤ A_2 always. If p_i ∈ Δ_j and i ≠ j, then p_j ∈ 𝒫_1 and p_i ∈ 𝒫_0, and for given i there is at most one such j.

*The matrix (m_{ij}) is invertible on ℓ^∞.* Write it as Id + N + R, where N contains the entries with i ≠ j, p_i ∈ Δ_j. Then ‖N‖ ≤ A_2 and N² = 0, because (Nt)_i ≠ 0 only for p_i ∈ 𝒫_0 and Nt uses only the coordinates t_j with p_j ∈ 𝒫_1. Further ‖R‖ ≤ Σ_j ε_0 2^{−j} ≤ ε_0. As (Id + N)^{−1} = Id − N,
Id + N + R = (Id + N)(Id + (Id − N)R) with ‖(Id − N)R‖ ≤ 1/4.

Let h_0 ∈ C_c^∞(int Y) be real. Let t = t(h_0) ∈ ℓ^∞ be the solution of

(4.2) Σ_j m_{ij} t_j = −h̃_0(p_i) for all i,

and put K = i(H[h_0] + Σ_j t_j H[h_j]), Φ = F·K.

*K is bounded on (D ∪ T)∖(E_* ∪ E'') and continuous there.* Every z lies in at most two of the sets Δ_j, and |H[h_j](z)| ≤ 2^{−j} for z ∉ Δ_j; so |K| ≤ |H[h_0]| + ‖t‖(2A_2 + 1). If z_0 ∉ E', then a neighbourhood of z_0 meets only finitely many Δ_j (δ_j → 0 and the points p_j accumulate only at E'), and the series
converges uniformly there. Let z_0 = e^{iy}, y = p_l ∈ 𝒫_1. Then

(4.3) t_j → 0 as p_j → y, p_j ∈ 𝒫_0.

Indeed by (4.2), t_j = −h̃_0(p_j) − Σ_{i≠j} h̃_i(p_j) t_i. As p_j → y, h̃_i(p_j) → h̃_i(y) = m_{li} for each fixed i; and |h̃_i(p_j)| ≤ 2^{−i} for i ≠ j, i ≠ l (if p_j is so close to y that it lies in no Δ_i with p_i ∈ 𝒫_1, i ≠ l). By dominated convergence lim t_j = −h̃_0(y) − Σ_i m_{li} t_i = 0, by (4.2) with i replaced by l.
[D9] Take a small disc V around z_0 whose closure contains no other point of E' and which (intersected with D ∪ T) lies in Δ_l, so that it meets no other Δ_i with p_i ∈ 𝒫_1; let V' be the disc with half the radius. For large j a set Δ_j that meets V' has p_j ∈ V ∩ 𝒫_0, and an infinite sequence of such p_j can only tend to y. So sup_{V'} Σ_{j≥J} |t_j H[h_j]| ≤ A_2 sup{|t_j| : j ≥ J, p_j ∈ V ∩ 𝒫_0} + ‖t‖ Σ_{j≥J} 2^{−j} → 0 as J → ∞, by (4.3). So K is continuous at z_0.

*Φ ∈ A(D), and Re Φ = 0 on E.* F is continuous and vanishes on E_* ∪ E'', where K is bounded; so Φ extends continuously, with the value 0 there. On I the function F is real, and Re K(p_i) = −h̃_0(p_i) − Σ_j t_j m_{ij} = 0 by (4.2). So Re Φ(p_i) = F(p_i) Re K(p_i) = 0.

*∫_ℓ Im Φ dθ = 0 for every ℓ ∈ 𝓛(E) with ℓ ∩ Y = ∅.* On ℓ ⊂ I we have Im Φ = F Im K = F Σ_j t_j h_j. If supp h_j meets ℓ, then the arc Δ_j ∩ T, whose centre is not in ℓ, contains an end point of ℓ; this happens for at most four j. Now use Lemma 6(ii).

*Choice of h_0.* At most n arcs ℓ ∈ 𝓛(E) meet Y. The map that sends h_0 to Φ(0) ∈ C and to the integrals ∫_ℓ Im Φ dθ over these arcs is linear on the infinite-dimensional space C_c^∞(int Y) and has values in a finite-dimensional space. So there is h_0 ≠ 0 for which all these numbers are 0. For this h_0, Φ ∈ J_E and Re Φ|E = 0. On int Y we have
Im K = h_0, because the supports of the h_j do not meet Y. So K ≢ 0, Φ ≢ 0, and E ∉ U by Lemma 1(b). This proves Theorem 2(a). ∎

(The function u ∈ H¹ that belongs to Φ satisfies even u = D_n u = D_τ u = 0 on E.)

### 4.4 Proof of (b)

Let E'' = {a}; we may assume that a = 0 and that E lies on the side θ > 0 near 0. If E_* is finite, use Theorem 1. Let n = 1, Y, I, w = w_1, F be as in 4.1 (the sum of the |b_k|^{1/2} converges, because the b_k decrease geometrically for large k); here Y is an arc [−y*, 0] and I = (0, 2π − y*). Number the points of E_* so that b_1 > b_2 > … as elements of I (this changes the given numbering only for finitely many
points), and let w_k = w(e^{ib_k}) > 0. As w is strictly increasing on I and w(e^{iθ}) ~ const·θ^{1/2} at 0, all quotients w_{k+1}/w_k are < 1 and their upper limit is < 1; so q := sup_k w_{k+1}/w_k < 1. For Re w ≥ 0 put
  f_k(w) = (B_k(w)/B_k(w_k))·4ww_k/(w + w_k)², B_k(w) = ∏_{j≠k} (w − w_j)/(w + w_j).
Then f_k(w_k) = 1, f_k(w_j) = 0 for j ≠ k, f_k is real for w > 0. |B_k| ≤ 1, |B_k(w_k)| ≥ β := ∏_{n≥1} ((1 − q^n)/(1 + q^n))² > 0. As |w + w_k|² ≥ |w|² + w_k², |f_k(w)| ≤ (4/β) min(|w|/w_k, w_k/|w|), and so Σ_k |f_k(w)| ≤ C_1 with C_1 = C_1(q). The functions f_k∘w belong to A(D) (they tend to 0 at the point 0 ∈ T) and are real on I.

*Claim.* There is C_2 such that for every finite set 𝒦 of indices and all σ_k ∈ [−1,1] (k ∈ 𝒦) there is Φ ∈ J_E with ‖Φ‖ ≤ C_2, Re Φ(b_k) = σ_k for k ∈ 𝒦.
*Proof.* Let Ψ = Σ_{𝒦} σ_k f_k∘w, |Ψ| ≤ C_1. Let Θ = F·(c_0 + c_1 w/(1 + w)), c_0, c_1 ∈ R. It is in A(D), real on I and 0 on E_*. The number w(0) (value at the centre of D) is not real, because w > 0 only on T∖Y; F(0) ≠ 0; so we can choose c_0, c_1 with Θ(0) = Ψ(0) and |c_0| + |c_1| ≤ C_3|Ψ(0)|. Let Φ = Ψ − Θ. Then Φ(0) = 0, Φ is
real on I, so ∫_ℓ Im Φ = 0 for the arcs ℓ ∈ 𝓛(E) that do not meet Y. There is only one other arc, and as ∫_T Im Φ dθ = 2π Im Φ(0) = 0 and |E| = 0, the integral over this arc is 0 too. ∎

[D10] Moreover Re Φ(b_k) = 0 for k ∉ 𝒦, because f_j(w_k) = 0 for j ∈ 𝒦 and F(b_k) = 0.

Let λ be a measure carried by E_* = {b_1, b_2, …}. For a finite set 𝒦 take σ_k = sign λ({b_k}) and Φ from the claim. Then
C_2‖r*λ‖ ≥ ∫ Re Φ dλ = Σ_{k∈𝒦} |λ({b_k})|. Let 𝒦 increase to the set of all indices: ‖λ‖ ≤ C_2‖r*λ‖. By Corollary 5(b), E ∈ S_3. ∎

## 5. Proof of Theorem 2 (c)

Let 0 < c < 2π, b_k ↓ 0 in (0,c). For an arc ℓ ⊂ (0,c) let ρ(ℓ) = dist(ℓ, {0} ∪ {b_j : j ≥ 1}). (For points of [0,c] distances are measured in the interval.) As sin(x/2)/x decreases on (0,2π), |sin((b_k − θ)/2)| ≥ s_c|b_k − θ| for θ ∈ (0,c), s_c = sin(c/2)/c. So for ℓ ⊂ (0,c) with ρ(ℓ) > 0 and midpoint c_ℓ

(5.1) ∫_ℓ |κ_{b_k}(θ) − κ_{b_k}(c_ℓ)| dθ ≤ |ℓ|²/(2s_c²ρ(ℓ)²) for every k.

(5.2) *Construction of sets.* Let (ζ_k)_{k≥1} be positive numbers and Q ⊂ (0,c) a set that has only finitely many points in each [ε, c], Q ∩ {b_k} = ∅. There is a countable closed E with Q ⊂ E ⊂ [0,c], c ∈ E, E' = {0} ∪ {b_k}, such that every ℓ ∈ 𝓛(E) with ℓ ⊂ (b_{k+1}, b_k) satisfies ρ(ℓ) > 0, |ℓ| ≤ ζ_k ρ(ℓ)²; the same for
ℓ ⊂ (b_1, c) with ζ_1. Moreover E'' = {0}, 0 is unilateral, and E_* = {b_k}.

*Proof.* In (b_{k+1}, b_k) choose a two-sided sequence that accumulates exactly at the two end points and whose gaps satisfy the inequality (near an end point, at distance t from it, continue with the point at distance t − min(t/2, ζ_kt²/4)), and add the finitely many points of Q in this interval; adding points only makes gaps smaller and ρ(ℓ) larger.
In (b_1, c] take in the same way a sequence decreasing from c to b_1. E is the union of these sets and {0} ∪ {b_k}. Put ζ_0 = ζ_1. If θ is close to b_k and θ ∈ ℓ ∈ 𝓛(E), then dist(θ,E) ≤ |ℓ| ≤ max(ζ_k, ζ_{k−1})ρ(ℓ)² ≤ max(ζ_k, ζ_{k−1})|θ − b_k|²; so the integrand of M_E(b_k) is bounded, and M_E(b_k) < ∞. All other points of E are isolated or unilateral. ∎

If g = Im Φ, Φ ∈ J_E, |Φ| ≤ 1, x = b_k and s < b_k < s' are points of E with 0 ≤ s, s' ≤ c, then

(5.3) |p.v.∫_s^{s'} g κ_{b_k} dθ| ≤ Σ_{ℓ∈𝓛(E), ℓ⊂(s,s')} ∫_ℓ |κ_{b_k}(θ) − κ_{b_k}(c_ℓ)| dθ,

because ∫_ℓ g = 0 for these ℓ, |E| = 0, and the at most two arcs ℓ that are cut by the truncation at b_k ± ε contribute at most 2|ℓ|·(2/ε) ≤ 4ζ ε → 0 (ρ(ℓ) ≤ ε for them, and |ℓ| ≤ ζ ρ(ℓ)², ζ = max(ζ_k, ζ_{k−1})).

### 5.1 Completeness of the kernels when Σ b_k^{1/2} = ∞

**Lemma 7.** Let Σ b_k^{1/2} = ∞, δ ∈ (0,c)∖{b_k}, Y_δ = [δ, 2π] ⊂ T. The real linear span of the functions κ_{b_k}, b_k < δ, is dense in real L¹(Y_δ).

[D4] This is an L¹ version of a classical theorem of Akhieser: for distinct real a_n ∉ [−1,1], the functions c_0 + Σ_{n≤N} c_n/(x − a_n) are dense in C[−1,1] if and only if Σ (a_n² − 1)^{1/2} = ∞ (read in T. Erdélyi, J. Approx. Theory 131 (2004),
149–156, author's file, p. 2, where Akhieser's book and Corollary 4.3.4 of Borwein–Erdélyi, *Polynomials and Polynomial Inequalities*, are given as sources; I have not seen these two books). A Möbius map takes Y_δ to [−1,1], the b_k to points a_k with
(a_k² − 1)^{1/2} comparable to b_k^{1/2}, and κ_{b_k} to A_k + C_k/(x − a_k). The proof below does not use Akhieser's theorem.

*Proof.* (These functions are bounded on Y_δ.) Let g ∈ L^∞(Y_δ) be real and orthogonal to them; assume |g| ≤ 1, and g = 0 on (0,δ). Let 𝓕(z) = (1/2π)∫_{Y_δ} g(θ)(e^{iθ} + z)/(e^{iθ} − z) dθ for z in Ω = (C ∪ {∞})∖{e^{iθ} : θ ∈ Y_δ}. In D, Re 𝓕 is the Poisson integral of g; and 𝓕(1/z̄) = −conj(𝓕(z)); so |Re 𝓕| ≤ 1 in Ω. On the arc
(0,δ), 𝓕(e^{ix}) = (i/2π)∫ g κ_x dθ, so 𝓕(e^{ib_k}) = 0 for all b_k < δ. If 𝓕 is not constant, then |Re 𝓕| < 1 and f = tan(π𝓕/4) is analytic in Ω and |f| < 1 (tan maps {|Re w| < π/4} into the unit disc). The function w(z) = (κ(z − 1)/(z − e^{iδ}))^{1/2} with suitable κ maps Ω conformally onto {Re w > 0}, with w(e^{ib}) = (sin(b/2)/sin((δ − b)/2))^{1/2} > 0 for
b ∈ (0,δ). So f∘w^{−1} is a bounded analytic function in the right half plane with zeros at w(e^{ib_k}) → 0, and Σ_k w(e^{ib_k}) = ∞, because w(e^{ib_k}) is comparable to b_k^{1/2}. This contradicts the Blaschke condition Σ Re w_k/(1 + |w_k|²) < ∞ unless f ≡ 0. So 𝓕 is constant, 𝓕(e^{ib_k}) = 0 gives 𝓕 = 0, and the boundary values of Re 𝓕 give g = 0 a.e. ∎

### 5.2 A set in U

Let Σ b_k^{1/2} = ∞. Let (α_m) be a sequence in D that contains each point of a countable dense subset of D infinitely often; P_α(θ) = Re((e^{iθ} + α)/(e^{iθ} − α)). Choose δ_m ∈ (0,c)∖{b_k}, δ_m ↓ 0. By Lemma 7 there are finite sets 𝒦_m ⊂ {k : b_k < δ_m} and real numbers c_{m,k} with

(5.4) ∫_{δ_m}^{2π} |P_{α_m} − Σ_{k∈𝒦_m} c_{m,k} κ_{b_k}| dθ ≤ 1/m.

Let C_m = 1 + Σ_{k∈𝒦_m} |c_{m,k}|. For k ≥ 1 let ζ_k = (2s_c²/c)·min{1, 1/(mC_m) : m with δ_m > b_{k+1}}; the minimum is over a finite set, because δ_m → 0; so ζ_k > 0. For ℓ ⊂ (b_1,c) use the constant ζ_1; every m with δ_m > b_1 is also counted in ζ_1. Let E be the set of (5.2) for these ζ_k and Q = {δ_m : m ≥ 1}.

**Claim: E ∈ U.** Let Φ ∈ J_E, Re Φ|E = 0, |Φ| ≤ 1, g = Im Φ. By (1.3) p.v.∫_T g κ_{b_k} = 0 for every k. Fix m. As 0, δ_m ∈ E, (5.3) and (5.1) give for k ∈ 𝒦_m
  |∫_{δ_m}^{2π} g κ_{b_k} dθ| = |p.v.∫_0^{δ_m} g κ_{b_k} dθ| ≤ Σ_{ℓ⊂(0,δ_m)} |ℓ|²/(2s_c²ρ(ℓ)²) ≤ Σ_{ℓ⊂(0,δ_m)} |ℓ|/(c m C_m) ≤ 1/(mC_m);
here we used that an arc ℓ ⊂ (0,δ_m) in (b_{k'+1}, b_{k'}) has δ_m > b_{k'+1}, so |ℓ| ≤ ζ_{k'}ρ(ℓ)² with ζ_{k'} ≤ 2s_c²/(c m C_m). With (5.4):
  |∫_{δ_m}^{2π} g P_{α_m} dθ| ≤ 1/m + Σ_{k∈𝒦_m} |c_{m,k}|/(mC_m) ≤ 2/m, |∫_T g P_{α_m} dθ| ≤ 2/m + δ_m max P_{α_m}.
For a fixed α of the dense set let m → ∞ through the m with α_m = α. We get Im Φ(α) = (1/2π)∫ g P_α = 0. So Im Φ ≡ 0, Φ is constant, Φ = Φ(0) = 0. By Lemma 1(b) E ∈ U. ∎

### 5.3 A set outside S_3

Let sup b_{k+1}/b_k = 1. As all quotients are < 1, there are k_1 < k_2 < … with d_i := b_{k_i} − b_{k_i+1} ≤ b_{k_i+1}/(4i). Write b = b_{k_i}, b* = b_{k_i+1}, and choose s_i ∈ (b* − 2id_i, b* − id_i), s_i' ∈ (b + id_i, b + 2id_i), not in {b_k}; we may assume (omitting some i) that s_i' < c. Then b*/2 ≤ s_i < b* < b < s_i' ≤ 2b*, so for every k only finitely many of the arcs
(s_i, s_i') meet (b_{k+1}, b_k) (respectively (b_1,c)). Choose E by (5.2) with Q = {s_i, s_i'} and ζ_k so small that ζ_k ≤ (2s_c²/c)/i for all i for which (s_i,s_i') meets (b_{k+1},b_k), and for k = 1 also for those for which it meets (b_1,c). (Q has finitely many points in each [ε,c].)

Suppose E ∈ S_3. By the open mapping theorem there is C such that every f ∈ C(E), |f| ≤ 1, is Re Φ|E for some Φ ∈ J_E with ‖Φ‖ ≤ C. Take f_i with f_i(b) = 1, f_i(b*) = 0, and the corresponding Φ_i, g_i = Im Φ_i. By (1.3)
  −2π = p.v.∫_T g_i (κ_b − κ_{b*}) dθ.
Over (s_i, s_i') the integral is at most C·2·Σ_{ℓ⊂(s_i,s_i')} |ℓ|²/(2s_c²ρ(ℓ)²) ≤ 2C/i by (5.3), (5.1). (b and b* are inside (s_i,s_i') and s_i, s_i' ∈ E.) Outside (s_i,s_i'), |κ_b(θ) − κ_{b*}(θ)| = |sin((b − b*)/2)|/|sin((b − θ)/2) sin((b* − θ)/2)|, which is at most π²(d_i/2)/(|θ − b||θ − b*|), where now |·| is the distance on T. For θ ∉ (s_i,s_i') both distances are ≥ id_i ([D11] on the direct way by the choice of s_i and s_i'; the way round through 0 is at least b* ≥ 4id_i long), and their quotient is between 1/2 and 2 if i ≥ 2; so this part is at most C·C'∫_{t≥id_i} d_i t^{−2} dt = C·C'/i.
For i → ∞ we get 2π ≤ 0. Contradiction. So E ∉ S_3. This completes the proof of Theorem 2. ∎

### 5.4 Remark: the bilateral case (Bourgain)

If 0 may be approached from both sides, no condition on (b_k) is needed: *for every sequence b_k ↓ 0 in (0,c), 0 < c < π, there is a countable closed E with E' = {0} ∪ {b_k}, 0 ∈ E'_b, and E ∈ U.* This is a case of ABGHV, Theorem 3. In the present notation: in Lemma 7 replace Y_δ by
[δ, 2π − δ]. Then Ω contains a neighbourhood of 1, 𝓕 is analytic there, and the zeros e^{ib_k} → 1 give 𝓕 = 0 by the identity theorem; no Blaschke condition appears. In 5.2 replace (0,δ_m) by (−δ_m,δ_m), and add to E a sequence of negative numbers that increases to 0, contains all −δ_m, and has gaps
|ℓ| ≤ ζρ(ℓ)², ρ(ℓ) = dist(ℓ,0), where ζ ≤ 2s²/(mC_m) (s = sin(c)/(2c)) for the gaps in (−δ_m,0) (and δ_m ≤ 1) [D9]; the estimate of the integral over (−δ_m,δ_m) is the same up to a constant factor. The one-sided and the two-sided case are really different; this is the point of Theorem 2.

### 5.5 The example of Vymenets

In the proof of the Proposition on p. 101 of the paper of Vymenets (page images read) one has measures τ_j on {b_{j+1}, …, b_{j+m_j}} (b_n = e^{iβ_n}) with small τ̃_j on {β_j ≤ θ ≤ 2π − β_j}; on {|θ| ≤ β_j} he uses a decomposition into a step function p_j' and a function q_j', |q_j'| ≤ C max_n F_{b_n}^{E_1}·var τ_j
(his Lemma 7). The first display on p. 104 computes the maximum of F_{b_n}^{E_1} over {|θ| ≤ β_j} from the arcs between the points γ^n_k. But {−β_j < θ < 0} is a part of the complementary arc ℓ_0 with end points b_1 and 1, on which F_{b_n}^{E_1} = |b_1 − 1|/(|b_1 − b_n||1 − b_n|) ≥ 1/β_n for n ≥ 2. This is not bounded as n → ∞, and
var τ_j ≥ c(b) > 0 (since ∫P_b dτ_j = 1), so on this arc the bound for q_j' is not small. (Also the function p defined there is 0 on one part of ℓ_0 and equal to p_j' on the other part, so in general it is not a step function.) (On p. 120, in the proof of his Lemma 18, the author notes this effect himself: if a is not a bilateral limit point, then F_{a_n}^E → +∞ on the complementary arc with end point a.) By Theorem 2(b) the gap cannot be closed for the sets considered there, which lie on one side of the point 1. 

[D6] *What remains true* (found by the auditor: AUDIT.md, 4.6, Remarks C and D; I have read both proofs as a second reader and compared them with pp. 100–107 and 119–120 of the paper; see `SECOND-READING.md`).
* If (3.1)–(3.5) of the paper hold, the conclusion of the Proposition on p. 101 is true for E_1 ∪ {z̄ : z ∈ E_1}. In particular the set on p. 102 becomes a uniqueness set if the complex conjugate points are added.
* The existence theorems of the paper (Theorem 1, p. 100; Theorem 1', p. 105; the corollary on logarithmic potentials, p. 107), which are deduced there from this Proposition, are true.
The auditor also notes a second point on p. 103, (a): the measure of his Lemma 3 is complex and has S_μ(b) = 1, while P_μ(b) = 1 is used. It has nothing to do with the position of the points, and it can be repaired.

The same arc is overlooked on p. 120: for the set E there, sup_n F_{b_n}^E = +∞ on the arc from e^{iπ/2} to 1, so F^E is not summable and Corollary 1 of Lemma 18 does not apply. The statement for which this set is used is true (5.6); the set itself works if the complex conjugate points are added (AUDIT.md, 4.6).

### 5.6 Sets outside U ∪ S_3

Let b_k = (k + 1)^{−4}, c = 1. As b_{k+1}/b_k → 1, 5.3 gives a countable closed E ⊂ [0,1] with E_* = {b_k}, E ∉ S_3. As Σ b_k^{1/2} < ∞, Theorem 2(a) gives E ∉ U. *E can be chosen to be a Beurling–Carleson set, Σ_{ℓ∈𝓛(E)} |ℓ| log(1/|ℓ|) < ∞:* if (s_i,s_i') ⊂ (b_{k_i+1}/2, 2b_{k_i+1}) meets (b_{k+1},b_k), then b_{k+1} < 2b_{k_i+1},
so i ≤ k_i ≤ C k, and in 5.3 we may take ζ_k = c_1/k with a small constant c_1. Take the gaps of the proof of (5.2): the gap whose farther end point has distance t from the nearest b_j has length min(t/2, ζ_kt²/4). Then the sum of |ℓ| log(1/|ℓ|) over ℓ ⊂ (b_{k+1},b_k) is at most C∫_0^{d_k} log(C/(ζ_kt²)) dt ≤ C'd_k log(k + 1) with
d_k = b_k − b_{k+1}, which is comparable to k^{−5} [D9] (the at most C k points of Q in this interval split gaps; if a gap ℓ is split into n parts, the sum increases by at most |ℓ| log n), and Σ_k d_k log(k + 1) < ∞.

## 6. Proof of Theorem 3

(i) ⇒ (ii). E'_b is defined by topological conditions that a homeomorphism h of T preserves, so h(E)'_b = h(E'_b). An uncountable closed set contains a perfect set P, and all points of P except countably many are bilateral limit points of P. These are also bilateral limit points of E. So if E'_b is finite, E and h(E) are countable, hence null, and h(E)_* ⊂ h(E)'_b is finite. By Theorem 1 h(E) ∈ S_3.
(ii) ⇒ (iii). Lemma 1(e) and (d).
(iii) ⇒ (i). Let E'_b be infinite; we need h with h(E) ∈ U. If E is uncountable, it contains a perfect set P. If P contains an arc, then |E| > 0 and E ∈ U. Otherwise P is a Cantor set and there is a homeomorphism h of T with |h(P)| > 0, so h(E) ∈ U.
Let E be countable. There are distinct y_k ∈ E'_b that converge; after a rotation and, if necessary, the reflection θ ↦ −θ (both preserve U) we may assume y_k ↓ 0, y_k ∈ (0,1). Then 0 ∈ E. Let E_1 be the set of Theorem 2(c) for c = 1, b_k = (k+1)^{−2}; Σ b_k^{1/2} = ∞, so E_1 ∈ U. By construction E_1 ∩ (b_{k+1}, b_k) is ordered like Z and accumulates exactly at both end points, and
E_1 ∩ (b_1, 1] is a sequence that decreases to b_1. As y_k is a bilateral limit point of E, we can choose a subset E_0 ⊂ E that consists of 0, the y_k, a set ordered like Z in each E ∩ (y_{k+1}, y_k) that accumulates exactly at both end points, and a sequence in E that decreases to y_1. E_0 is closed. There is an order preserving bijection E_0 → E_1 with 0 ↦ 0, y_k ↦ b_k; it is a homeomorphism, and it extends
to a homeomorphism h of T (affine on the complementary arcs). Then h(E) ⊃ E_1 ∈ U, so h(E) ∈ U. ∎

If E has no interior points, then E is contained in a Cantor set, so some h(E) is contained in the middle-thirds Cantor set; it is null and has positive porosity at all its points, so h(E)_* = ∅ and h(E) ∈ S_3. If E has interior points, all h(E) are in U.

## 7. Proof of Theorem 4

Let I_j(x) be the component of E_j (the set after j steps) that contains x, L_j = |I_j(x)| its length, L_j = L_{j−1}(1 − ε_j)/2 ≤ L_{j−1}/2, and ℓ_j(x) the arc of length ε_jL_{j−1} that is removed from I_{j−1}(x) in step j. |E_j| = L_0P_j.

(a) Let x ∈ E. For θ ∈ ℓ_j(x), |x − θ| ≤ L_{j−1}, so sin^{−2}((x − θ)/2) ≥ 4/L_{j−1}²; and ∫_{ℓ_j(x)} dist(θ,E) dθ = |ℓ_j(x)|²/4 = ε_j²L_{j−1}²/4. So M_E(x) ≥ Σ_j ε_j² = ∞. Hence E_* = ∅ and E ∈ S_3 by Theorem 1.

(b) C denotes constants that depend only on L_0. Let I_0 be the initial arc. Distances between points of I_0 are measured along I_0; |sin((x − y)/2)| ≥ c_0|x − y| for x, y ∈ I_0 with c_0 = sin(L_0/2)/L_0 (as in Section 5). Let Φ ∈ J_E, Re Φ|E = 0, |Φ| ≤ 1, g = Im Φ. We show Φ = 0. Let k be so large that ε_j ≤ 1/8 for j > k; write η = η_k; q = ⌈log₂(1/η)⌉; ϑ = 1/(16(q + 1)). For large k, η is small and (qη)^{1/2} ≤ 1/8.

*Step 1 (good points).* Let S_k be the set of x ∈ E_{k+q} with dist(x, ∂I_k(x)) ≥ ϑL_k and dist(x, ℓ_j(x)) ≥ ϑL_{j−1} for k < j ≤ k + q. Then |E_k∖S_k| ≤ |E_k|(2ϑ + Σ_{j=k+1}^{k+q}(ε_j + 2ϑ)) ≤ |E_k|((qη)^{1/2} + 2ϑ(q + 1)) ≤ |E_k|/4. For x ∈ S_k let Q_0 = I_{k+q}(x), let Q_1 be the left half of Q_0 (the left one of the two components of Q_0 ∩ E_{k+q+1}), Q_2 the
right half of Q_1, Q_3 the left half of Q_2, and so on, and {b} = ∩Q_i ⊂ E. If Q_i has length L, its halves have length L' ≥ 7L/16, and b is in a half Q_{i+1} of Q_i, in the half Q_{i+2} of Q_{i+1} that is adjacent to the arc removed from Q_i [for i even: left half, then right half; for i odd: right half, then left half], and in the half Q_{i+3} of Q_{i+2} that is farther from that removed arc. So the distance
from b to the removed arc is at least |Q_{i+2}|/2 ≥ (7/32)(7/16)L ≥ L/12, and the distance from b to the end points of Q_i is at least L' − |Q_{i+2}| ≥ L'/2 ≥ L/12. Hence with ϑ_1 = ϑ/24

(7.1) dist(b, ℓ_j(b)) ≥ ϑ_1L_{j−1} for all j > k, dist(b, ∂I_k(b)) ≥ ϑ_1L_k.

For j > k + q this was just shown. For k < j ≤ k + q, ℓ_j(b) = ℓ_j(x): if L_{k+q} ≤ ϑL_{j−1}/2, then dist(b, ℓ_j(b)) ≥ ϑL_{j−1} − L_{k+q} ≥ ϑL_{j−1}/2; otherwise dist(b, ℓ_j(b)) ≥ dist(b, ∂Q_0) ≥ L_{k+q}/12 ≥ ϑL_{j−1}/24. The same argument works for ∂I_k(b).

*Step 2 (small gaps are invisible at b).* Let N(b) = Σ |ℓ|²/dist(b,ℓ)² over all ℓ ∈ 𝓛(E), ℓ ⊂ E_k. For i ≥ k the sum of |ℓ|² over ℓ ⊂ I_i(b) is Σ_{j>i} 2^{j−i−1}(ε_jL_{j−1})² ≤ L_i² Σ_{j>i} 2^{−(j−i−1)} ε_j². The arcs ℓ ⊂ I_i(b) that are not in I_{i+1}(b) have distance ≥ ϑ_1L_i from b by (7.1). Their contribution, summed over i ≥ k, is ≤ 2ϑ_1^{−2}η. The arcs ℓ in the
other components of E_k: the m-th component on either side has distance ≥ (ϑ_1 + m − 1)L_k from b, so the contribution is ≤ 2ηΣ_{m≥1}(ϑ_1 + m − 1)^{−2} ≤ 6ϑ_1^{−2}η. So N(b) ≤ 8ϑ_1^{−2}η ≤ C(q + 1)²η. By (1.3), 0 = p.v.∫_T gκ_b. As ∫_ℓ g = 0 and |∂_θκ_b(θ)| ≤ 1/(2c_0²|b − θ|²) for θ ∈ I_0,
  |∫_{T∖E_k} g κ_b dθ| = |p.v.∫_{E_k} g κ_b dθ| ≤ Σ_{ℓ⊂E_k} |ℓ|·|ℓ| max_ℓ|∂_θκ_b| ≤ C N(b) ≤ C(q + 1)²η.
(The at most two arcs ℓ cut by the truncation at b ± ε have |ℓ|/dist(b,ℓ) → 0 as ε → 0, because N(b) < ∞, and contribute at most 2|ℓ|·2/ε → 0.)

*Step 3.* Let Φ_k = iH[g·1_{T∖E_k}]. On int E_k it extends analytically, Im Φ_k = 0 and Re Φ_k(y) = −φ(y), φ(y) = (1/2π)∫_{T∖E_k} g κ_y dθ. By Step 2 |φ(b)| ≤ C(q + 1)²η. The points y between x and b have distance ≥ ϑ_1L_k from T∖E_k, so |φ'(y)| ≤ C/(ϑ_1L_k) there, and |x − b| ≤ L_{k+q} ≤ 2^{−q}L_k ≤ ηL_k. So

(7.2) |Φ_k| ≤ C(q + 1)²η ≤ η^{1/2} on S_k, |S_k| ≥ (3/4)L_0P_k, if k is large.

*Step 4.* Φ_k ∈ H²(D) with ∫_T |Φ_k|² dθ ≤ 4π. For α ∈ D, by Jensen's inequality for H² functions and log⁺t ≤ t²,
  log|Φ_k(α)| ≤ (1/2π)∫_T P_α log|Φ_k| dθ ≤ (1/2π)( −min P_α·|S_k|·½ log(1/η_k) + 4π max P_α ).
By hypothesis the right side tends to −∞ along a subsequence of k. On the other hand Φ = iH[g] by (1.3), so |Φ(α) − Φ_k(α)| = |H[g·1_{E_k}](α)| ≤ |E_k|/(π(1 − |α|)) → 0. So Φ(α) = 0 for every α ∈ D. By Lemma 1(b) E ∈ U. ∎

*Examples.* For (b): the example in Theorem 4 has Σ ε_j = Σ_i 1 = ∞ and Σ ε_j² = Σ_i 1/N_i < ∞; at the last step k of block i, P_k = ∏_{i'≤i}(1 − 1/N_{i'})^{N_{i'}} ≥ 4^{−i} (as (1 − 1/N)^N ≥ 1/4 for N ≥ 2), η_k = Σ_{i'>i} 1/N_{i'} ≤ 2/N_{i+1}, so P_k log(1/η_k) ≥ 4^{−i}(5^{i+1} − log 2) → ∞.
For (a): let ε_j = 1/(2√i) for j = 4^i, i ≥ 1, and ε_j = 2^{−j} for the other j. Then Σ ε_j² = ∞, so E ∈ S_3. Let x ∈ E have an alternating address (left, right, left, right, …). As in Step 1 above, x has distance ≥ L_i/12 from the complement of I_i(x) and from ℓ_{i+1}(x) for all large i; so for L_{i+1}/12 ≤ r ≤ L_i/12 the arc {|θ − x| < r} lies in I_i(x) and contains no arc free of E that is longer than L_i max_{j>i} ε_j ≤ C r max_{j>i} ε_j.
So E has porosity 0 at x. P_k ≥ c exp(−C(log k)^{1/2}), so Σ_k P_k = ∞, and E is not a Beurling–Carleson set: Σ_{ℓ∈𝓛(E)} |ℓ| log(1/|ℓ|) ≥ c'Σ_k k(P_{k−1} − P_k) − C'' = ∞, because |ℓ| ≤ 2^{−(k−1)}L_0 for the arcs of step k, whose
total length is L_0(P_{k−1} − P_k), and Σ_k k(P_{k−1} − P_k) ≥ Σ_{k<K}(P_k − P_K) for every K. So neither the porosity theorem of ABGHV nor Carleson's theorem applies to it, and it is not countable.

## 8. What this does and does not settle

Settled:
* A new necessary condition for null sets in U, in terms of a classical integral: infinitely many points of finite Marcinkiewicz integral. It replaces "E'_b is infinite" (ABGHV (1), p. 561) for null sets. [D5] It shows that the property which Vymenets found in all examples known to him (F_x^E ∈ L¹(T) at infinitely many points x; end of his §5, p. 118) is necessary, for all null sets,
  countable or not. It is independent of the other known necessary condition, Σ|ℓ| log(1/|ℓ|) = ∞ (Carleson) [D3].
* [D2] For null sets with E'' finite and unilateral: the Blaschke condition on E_* (exponent 1/2) suffices for E ∉ U; if E'' is one point, lacunarity of E_* suffices for E ∈ S_3. Both conditions are best possible for the family of all E with given limit points
  (Theorem 2(c)). This is not a description of the sets of this kind that belong to U or to S_3.
* The exact topological content of the condition "E'_b finite".
* The question of Vymenets (p. 115) whether the converse of his Theorem 2 is true: no. [D6] As printed, his explicit example of a null set in U (p. 102) is not in U; it is in U if the complex conjugate points are added. Theorem 4(b) gives explicit perfect sets.
* Symmetric Cantor sets: explicit conditions on the ratios for S_3 and for U.

Not settled:
* A necessary and sufficient condition for all closed sets. Theorem 2(c) says that *some* set with the given E_* is in U; it does not decide each individual E with Σ dist(b,E'')^{1/2} = ∞. (For such E the size of the gaps matters.)
* E'' finite with bilateral points, or E'' infinite. For a bilateral point a the function F of 4.1 would live in the complement of infinitely many arcs. By ABGHV Theorem 3 no condition on E' alone can work there.
* Symmetric Cantor sets with Σ ε_j² < ∞, Σ P_k = ∞ and limsup P_k log(1/η_k) < ∞.
* The converse of Theorem 1 is false: E_* infinite does not imply E ∉ S_3 (Theorem 2(b)), and E ∉ S_3 does not imply E ∈ U (5.6; stated in ABGHV p. 560 and Vymenets §6).

**Known before / credit.** U, S_3, the facts S_3 ∩ U = ∅, "E'_b finite ⇒ S_3", the scheme "approximate the Poisson kernel by combinations of cot((b_k − θ)/2) away from the limit point and make e so fine that the rest is invisible" (Bourgain, ABGHV §5): ABGHV. The function F_x^E, the theorem on countable sets with finitely many points of zero porosity, and
the necessary condition for S_3 by uniform summability (his Lemma 18): Vymenets. New here, as far as I could find: the use of all points with M_E = ∞ by a selection of arcs (Lemma 3, Proposition 4), the real-valued multiplier (4.1), the Blaschke and Carleson conditions and their sharpness, Theorem 3, Theorem 4.
**Openness.** The sweeps L15 and X2 of this hunt list the 13 papers that cite ABGHV (none after 2017) and no paper that cites Vymenets' POMI paper; none treats the structure of U or S_3. My own searches (22 December 2026, 09:35 UTC) found nothing newer on these classes. The companion paper of Vymenets, Algebra i Analiz 7:4 (1995), 123–156
(fetched from Math-Net.Ru, introduction and survey pp. 123–131 read) says again that a description of U is unknown (p. 124, p. 129); it proves a spectral synthesis theorem and estimates of interpolation constants, not results like Theorems 1–4; on p. 125 it refers to the POMI paper for "concrete examples" of null sets in U. Related but different: [D12] R. Motta
(arXiv:2604.12997, April 2026) studies when a Schwartz function f vanishes if f = 0 on Λ and (−Δ)^{1/2}f = 0 on M, for *discrete* Λ, M ⊂ R; in the present language such sets have one limit point, where C¹ uniqueness always fails by ABGHV. He uses Blaschke products too, for meromorphic inner functions.

**Numerical sanity checks** (`sanity_checks.py`, output in `sanity_checks.txt` [D13]; not part of any proof): Lemma 3 on random and hierarchical families of arcs; the function Φ = FK of Section 4 for a one-sided set with three points in E_* and 70 isolated points (the function u, computed by integration along radii, takes the same value at all points of E
up to 10^{−18}, and D_n u = 0 there, although u is not constant); the estimate L/12 in Section 7, Step 1.

## 9. Where to look first (for the auditor)

1. Theorem 2(b) contradicts a printed example. So check 5.5 against the page images (pp. 101–104 of the POMI paper: do the sets really lie on one side of 1?) and then Section 4.3 or, independently of it, Section 4.4 with Proposition 4. (4.3 and 4.4 are two independent proofs that these sets are not in U: 4.3 constructs the function, 4.4 uses duality and Lemma 1(d).)
2. Lemma 3 (ii) and the use of monotone convergence in Proposition 4.
3. The invertibility of the matrix and (4.3) in Section 4.3.
4. Lemma 7 (Blaschke condition in the complement of an arc) and the choice of the ζ_k in 5.2.
5. The choice of the point b in Section 7, Step 1.

## 10. Corrections after the audit (22 December 2026)

Sources: AUDIT.md, Section 7 (fixes 1–6 and "small points"), and my own list in NOTE.md, Section 7 (numbers 1–6, found 10:26–10:28 UTC; the auditor agrees with all six). No theorem was changed except the wording of "lacunary" in Theorem 2(b); no proof was changed.

| Mark | Place | Change |
|---|---|---|
| D1 | Theorem 2(b); 4.4 | "Lacunary" is now "distinct b_k and limsup \|b_{k+1} − a\|/\|b_k − a\| < 1" (own no. 1, 2; audit fix 1). The proof already covered this |
| D2 | title, status, Theorem 2(c), after Theorem 2, Section 8 | Scope: no characterization; "sharp" = best possible for the family of all E with the given limit points; "is described by two conditions" deleted (fix 2) |
| D3 | after Theorem 1, Section 8 | Carleson's condition is not contained in Theorem 1; the two necessary conditions are independent (fix 3) |
| D4 | Lemma 7 | Akhieser's theorem credited (fix 4) |
| D5 | Section 8 | The sentence of Vymenets on p. 118 is a remark, not a question (fix 5) |
| D6 | Corollary in Section 0, Theorem 4, 5.5, Section 8 | The correction to the literature: "as printed", what remains true, translation not seen, Theorem 4(b) not called the first explicit set (fix 6) |
| D7 | before Corollary 5 | Credit: scheme of ABGHV 4.5–4.7 |
| D8 | 4.3 | Chordal distance in the choice of δ_j |
| D9 | 4.3 (disc V); Remark 2.4; 5.4; 5.6 | Own no. 3–6 |
| D10 | end of 4.4 | The superfluous sum removed |
| D11 | 5.3 | Both reasons for the lower bound id_i |
| D12 | Section 8, Openness | Name of the author of arXiv:2604.12997: Ricardo Motta |
| D13 | sanity checks | Output file renamed to `sanity_checks.txt` (the old name is ignored by git); same content |

*Public sentences:* AUDIT.md, Section 8 (accepted by the auditor), and 4.8 (correction to the literature). The long form in 4.8 needs Remarks C and D; I have checked them (`SECOND-READING.md`).
