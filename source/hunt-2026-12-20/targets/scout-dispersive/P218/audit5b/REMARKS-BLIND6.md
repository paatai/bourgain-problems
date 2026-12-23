# P218, Theorem A: reading of the second reconstruction (`BLIND6.md`)

Reader: the author of AUDIT5B.md and AUDIT-PAPER-SMALL-HOPPING.md (hostile referee), 22 December 2026, 16:27–16:40 UTC.
Text read: `BLIND6.md`, sha256 `7c36bb3f1785…`, 393 lines, frozen as `audit5b/refs/blind6-7c36bb3f.md`.
Asked for: Sections 3 to 6. Read: Sections 1 to 9 completely, every formula of Sections 2 to 8 recomputed by hand. The algebra was also tested with my own program (`audit5b/b6_algebra_check.py`, output `.out`). No AI or human outside this thread was asked.

## Result

**No gap and no error found.** The text is a complete proof of Theorem A (a)–(d) for all p ≥ 1. It rests on Schwarz' lemma, Weyl's inequality, the McShane extension, Kronecker's theorem, the Lusin–Souslin theorem and Banach's fixed point theorem; localization is proved in it.

It is independent of the audited proof in method, not only in wording:

| | audited proof (paper) | `BLIND6-B.md` | `BLIND6.md` |
|---|---|---|---|
| hint | — | none | one line |
| parameters | local eigenvalues near V_{j_i} | t_i = V_{j_i}, analytic | the frequencies ω_i; V_{j_i} = F_i(ω) are the counterterms |
| step | up to ten KAM steps per new mode | one KAM step per mode | one contraction for the torus and one for the reducibility per mode |
| tangential block | action variables | action variables | constant matrix ½T(1+#), nilpotent; no action variables, no symplectic maps |
| localization input (in all three: fractional moments, then averaging over one V_x) | decay of all eigenfunctions of H in finite sets around their centres | eigenfunction correlator in annuli, for the tails | eigenfunction correlator of H on Λ_n∖J_n, used only through the resolvent (2.2) |

## Table of the steps

| Step | Status | What I checked |
|---|---|---|
| 1.2 scales, (★), (1.1)–(1.3) | OK | γ_n^{-1} = exp(2C_3(n+1) log R_{n-1}) ≤ exp(4C_3 (log R_{n-1})²); each of (1.1)–(1.3) separately; 3M_nℓ_n ≤ R_{n-1}, ∏M_i ≤ R_n |
| Lemma 1 | OK | Schur complement; order of integration (V_x first); constant 2(2D_0)^{1/2} |
| Lemma 2 | OK | map (a,v) → E_a(v) is a bijection onto R minus the zeros of f; the ratio ψ(y)/ψ(x) = (v−v')G_{v'}(y,x;E); averaging over v' is legitimate because ψ^E and v(E) do not depend on V_x |
| (2.1), (2.2) | OK | N_n R_n^{-C_2} = O(R_n^{-4}); 1/2 = 4α |
| Lemma 3 | OK | v_c(E)−v_c(E') = (E−E')(1+gᵗg'); moments 1/2 and 1/4; the set of bad V_c is covered by the image of the complement of 𝒢_c |
| (3.1)–(3.3) | OK | by hand and numerically (errors ≤ 3e-14) |
| charges; mode k = 0 only in LL¹, JJ¹, JJ² | OK | table of the charges of the eight blocks; invariance under ⊤, ~, ∂ |
| 3.4 norms | OK | 𝔴* is submultiplicative because 𝔴 ≥ 1; rank one; Schur test |
| 3.5 linearization | OK | the factors e^{±iθ_i} in the J-rows cancel also in 𝖲² (exponents −(p+1)+(p−1)+1+1 = 0) |
| Lemma 4 | OK | radius h_m/2 in the h_m-neighbourhood of Π_m; both versions |
| Lemma 5 | OK | |g(E)−g(E')|² = (E−E')²⟨εR²𝟙, εR'²𝟙⟩ ≤ (E−E')²|p(E)||p(E')|, for arbitrary distance; (b): supports of f_1, f_2 in |x−j| = ℓ_n+1 |
| (5.1), B_n^{new} | OK | by hand (coefficients −2β+β²t+c² = 0, c−β = ς, −β²+2cβ−c² = −ς²) and numerically (9e-16) |
| (5.2) | OK | 1.01·e²·0.9η_0 < 7η_0; for real E t ≥ 0, so ς ≤ 1/2; |ς−ς'| ≤ 0.13|t−t'| |
| Lemma 6 | OK | (a): four terms; 13/40 < 1/2; (b): the double term with T_∂ vanishes; (c): maximum, not sum |
| 5.4 Π_n | OK | N̄_n ⊂ N*_n; 𝒪_n → 𝒪_{n−1}; Π_n depends on V_{L_n} only |
| Lemma 7 | OK | both representations in LL¹, LL²; distance to σ' and to σ is needed and is imposed; LJ: X = Y¹−Y² first; JJ: 𝔞² = 𝔟² = 0, 𝔞𝔟 = 𝔟𝔞, so (𝔞−𝔟)³ = 0 (numerically 6e-17, while (𝔞−𝔟)² ≠ 0); power count N_n³(nR_n^{C_2})²γ_n^{-4} ≤ γ_n^{-6}/20; complex ω by a Neumann series, γ_n⁹ against Γ_n^{-1} = γ_n⁶ |
| Lemma 8 | OK | sign of each term in (5.3); the fourth term needs a_i ≥ a_n; contraction constant 1/50 + small |
| (5.4), Lemma 9 | OK | derivative of φ; 𝒬(Z)^⊤ = 𝒬(Z^⊤); Y ∈ 𝔤 from uniqueness; (5.4) numerically (error 1e-10 at size 2e-2, 7e-14 at size 1e-2) |
| Lemma 10 | OK | see below |
| 5.8 | OK | the parts of F_n and B_n of size O(1) depend on one coordinate; the other parts by Lemma 4 |
| Lemma 11 | OK | see below |
| Lemma 12 | OK | see below |
| 6.2 measurability | OK | injectivity of (V_{L_n},τ,ω',E) → (V_{L_n},τ,Ψ(ω',E)); Π_n has finitely many values |
| Section 7, Section 8 | OK | residual r_n (three terms), mean values, injectivity ((π/2)/199 < 1/100), Fubini in (V,τ) |

## The four places named in the request

**1. The calculus with #.** The point is that complex conjugation is replaced by U^#(θ) = U(−θ). This is allowed because all Fourier coefficients are real for real ω, and it makes the equation and its linearization C-linear and holomorphic in ω. The sign rule (k·ω)(f^#) = −((k·ω)f)^# gives (k·ω)∘T = ∂T + T~∘(k·ω), so the transformation of k·ω−𝖪 by W is W^⊤(·)W with W^⊤W~ = 1, not W^{-1}(·)W. I recomputed (3.1)–(3.3) in both symbols. The gauge charge puts the mode k = 0 in LL¹ and JJ only. So no lower bound for differences E_a−E_b with k = 0 is needed, and no second Wegner or Minami estimate.

**2. Lemma 7, block JJ.** 𝔞 and 𝔟 have size up to 1/γ_n, so a Neumann series would not converge; the inverse is exact because (𝔞−𝔟)³ = 0. The reason for 𝔞² = 0 is that ∂^{-1} maps operators that are even under # from the left to odd ones; this uses that k·ω is odd in k and that 𝖳 is constant. This also holds for complex ω. The mode k = 0 is excluded in (a) and is treated in (b) with y^w(0) = 0 and the counterterm ν' = −r^w(0). Consistent with 5.5, where ν' has n free components.

**3. Lemma 10.** The matrix M^- = M¹−M² at k = 0 is not removed by the contraction. It is small because the n vectors ∂_{θ_i}U_n are approximate zeros of the operator with −𝖲² (since ∂_i(U^#) = −(∂_iU)^#), which is the ~-conjugate of the operator in (5.5). I checked: the conjugate identity is (3.3) for W_n~ ∈ 𝔊; (W_n~)^{-1} = W_n^⊤; the equation at k = 0 is −M^-η^w(0) = ζ^w(0); the other modes, with ((k·ω)²−M⁺M^-)e = (k·ω)ζ_- + M⁺ζ_+ (numerically 2e-15); the lower bound |𝖤c| ≥ (a_n/2)|c|, which uses that ∂_i kills the mode k = 0, so that only the term −ic_la_l(1+ĥ_l(0)) remains. The loss 2/a_n = 2τ_n^{-1/2}e^{αR_{n-1}/8} is harmless against e^{-3.5R_n}. No twist is used, so the lemma holds for λ = 0 too.

**4. Lemma 11.** For a deterministic selection J_n all of Π_{n−1}, F_{n−1}, B_{n−1}, H'_n, 𝒢_{j_n}, v_{j_n}, B_n^{new} are functions of V_{L_n}, and V_{J_n} is independent of V_{L_n}. The section of the bad event is the image of 𝓑_n under Ψ, which has Lipschitz constant ≤ 5/4 in the sup norm on a set without structure; a cube of side r goes into a cube of side 5r/4, so the factor is (5/4)^n. On each line in direction ω_l the function |f| < 2γ_n is a set of diameter ≤ (16/3)γ_n, because the Lipschitz constants 1/8 (l < n) and 1/16 (l = n) hold between all admissible points of the line. The count (2K_n+1)^n·8N_n² against γ_n = R_n^{-C_3(n+1)} with C_3 = 20d+30 leaves R_n^{-4} with a large reserve. The sites are random, but the union bound over at most R_n selections costs only R_n.
Lemma 12 then uses "good" exactly: V_{j_n} ∈ v_{j_n}(𝒢_{j_n}) gives the start value E_n, and the fixed point lies within 2κ_n ≪ h_n of it.

## Remarks on the wording (no effect on the proof)

1. Lemma 7(a), proof of ‖Y_{LL}‖: the exact power is N_n³ (two sums over eigenvectors and sites, one for the row sum), so N_n⁴ is generous.
2. Lemma 11: one can add that the inequality for (M1) with E' ∈ σ' and l = n is not needed, since σ' does not depend on ω; it is covered by the same bound.
3. 7.1: the potentials at the excited sites in the equation for u_n are F_n(ω|_n), not V_{J_n}; the difference is the second term of r_n. This is said, but only in the formula.
4. The amplitudes are ρ_n = τ_n e^{-R_{n-1}/32} and |j_n| ∈ (2R_{n-1}, 3R_{n-1}]. So ρ_n is about exp(−c|j_n|) with c between 1/96 and 1/64, and |U(θ)_x| ≤ 5e^{-|x|^{1/2}/64}. The paper has better decay of U; the reconstruction does not reproduce that part of the paper, and the statement that was given to its author does not ask for it.

## Sentence for a Provenance section that I would accept

"Theorem A was reconstructed twice from the statement by agents that had not seen the proof: once without any hint, and once with a one-line hint (use the potentials at the excited sites as parameters, open one mode at a time in boxes R_{m+1} = R_m²). Both reconstructions are complete proofs that differ from the proof printed here; the second takes the frequencies as parameters and the potentials at the excited sites as counterterms. One of the auditors read both and found no error in them."
