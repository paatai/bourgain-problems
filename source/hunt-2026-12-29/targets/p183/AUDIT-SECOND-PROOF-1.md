*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SECOND-PROOF.md`, Sections 0 to 6; the other sections were given to another auditor. Pair 6 is carried out in `SECOND-PROOF.md`. In place of pairs 1 to 3 the text has the remark at the end of Section 11, which gives still smaller exponents, and the heading from the second report (`AUDIT-SECOND-PROOF-2.md`, F1 and F3). Pairs 4 and 5 are carried out in the paper and on the sheet of P183, with this remark in place of pair 1 and together with F5 of the second report. The programs are in `checks/second-proof-audit-1`. sha256 of the original report: 3225cc887cb89595c7a66d5fe7f127b2e4c28ec8735d7cd6d18734ac24328c30.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of the second proof of P183, Sections 0–6

31 December 2026. Written by an AI agent that had no part in the first or the second proof. No human has checked this report.

Object: `SECOND-PROOF.md`, 77974 bytes, sha256 c39fb6ac7a25fbb9189514b3e19996e0f80b7978a7b0f7c83b629edbb3a3e593 (hash checked; the copy in the public repository has the same hash), and the sheet of P183 (`problem.tex`), sha256 7c38a2cbcfb0c52d07937334febd5ffb0fded60ac8a59317c2ef79a21c16fc6f. My part is Sections 0 to 6. I read Sections 7 to 12 for the interface.

## 1. Result

**Part as a whole: VALID WITH MINOR FIXES.** Every numbered statement of Sections 1–6 is VALID, with its proof as written. I found no gap, no hidden assumption and no constant that depends on λ, E or the arithmetic of λ where it must not. The fixes do not touch these proofs. They concern what the file and the sheet say about the *scope* of the second proof:

- The sheet (items 1 and 2) and the paper (its Theorems 1 and 2) state explicit exponents: L² norm at most |λ|^(−2400), L⁴ norm at most |λ|^(−4800), Lipschitz constant at most |λ|^(−4800). The second proof as it stands gives only the exponents 3616, 5424 and 7232. So these three numbers have no second proof at the moment, although the header calls the text a second proof "of the theorems of" the paper.
- The repair is complete and takes one remark: the constant m₀ = 800 in Section 4.1 can be 400. Then the second proof gives 1816, 2724 and 3632, which is better than the sheet in all three places (Finding 1).

Everything else in the answer on the sheet has a second proof: one absolute λ₀, no arithmetic condition, all energies up to and including the band edges, uniqueness of the stationary measure, densities in L^p for every finite p, the Lipschitz bound with a power of 1/|λ|, C¹, and the formula for the derivative. As far as my part goes, there is no reason to take back the green disk of P183 in the README.

## 2. Verdicts

| Item | Verdict |
|---|---|
| Header, sentence "second proof of the theorems of the paper" | VALID WITH MINOR FIXES (Finding 1) |
| Section 0: statements of Theorems 1, 2, conventions | VALID (precise; quantifiers in the right order: λ(p) depends on p only, λ₀ is absolute) |
| Section 1: (1.1)–(1.5) | VALID |
| Lemma 1.1 | VALID |
| Lemma 1.2 | VALID |
| Lemma 2.1 | VALID |
| Lemma 2.2 (a), (b), (c) | VALID |
| Lemma 3.1 | VALID |
| Lemma 3.2 | VALID (own second derivation in Section 5) |
| Theorem of Jeronimo, Perrucci, Tsigaridas | quoted correctly, hypotheses hold where it is used |
| Proposition 3.3 | VALID |
| Lemma 4.2 (Steps A–D) | VALID |
| Section 4.2: (4.1), (4.2), the Claim | VALID |
| Proposition 4.1 | VALID (own second derivation in Section 6) |
| Lemma 5.1 (a), (b), (c) | VALID |
| Lemma 5.2 (a), (b) | VALID |
| Proposition 6.1 | VALID |
| Interface with Sections 7–12 | in order (Section 8) |
| **Part as a whole** | **VALID WITH MINOR FIXES** |

## 3. Findings and corrections

### Finding 1. The explicit exponents of the sheet are not covered (scope; easy and complete repair)

*Place.* First line of the file; items 1 and 2 of "Our progress" on the sheet; the last paragraph of the paper, which says that the agent "found a second proof of Theorems 1, 2 and 3".

*What is wrong.* Proposition 4.1 has C₀ = 2410, so C₂ = 3C₀+1 = 7231. The last formula of the proof of Theorem 1, with p = 10, gives ‖f‖²\_{L²} ≤ (10/9)·λ^(−7231) and ‖f‖⁴\_{L⁴} ≤ (10/7)·λ^(−3·7231). So for small λ the exponents are 3616 (L²), 5424 (L⁴) and 7232 (Lipschitz constant), against 2400, 4800 and 4800. Theorem 3 of the paper is covered as it stands; Theorems 1 and 2 are covered only with other exponents.

*Repair.* Step B of the proof of Lemma 4.2 uses m₀ = 800 only through m₀κ₀/2 ≥ 2, and with κ₀ = 1/100 the choice m₀ = 400 gives exactly 2. I went through all places that depend on m₀:

- Step B: for p ≥ p\* = 400Ω and κ₀Ω ≥ 8 the interval has length at least p(κ₀Ω−4)/Ω² ≥ 2, so it contains integers of both parities; they are at most 3·400/0.99 \< 4m₀.
- Step C: P₁/2 ≥ 1.5p\* ≥ p\*, and exp(−P₁/2) ≤ t^600.
- Step D: with η₁ = 4λ^400, log(100/η₁) ≥ 400·log(1/(2λ)) = p\*.
- Section 4.2: ρ₀ = λ^400, 100 ≤ M₀ ≤ λ^(−1201), and C·M₀·λ^(−7) ≤ λ^(−1210).

An exact test of the windows of Steps A and B with κ₀ = 1/100, m₀ = 400, Ω from 800 to 10^9 and 120012 values of p found no failure. So C₀ = 1210 and C₂ = 3631. The condition 3sΛ₀ ≤ Λ of Section 11 is unchanged in form. The exponents become 1816, 2724 and 3632. The repair is complete.

*Correction, pair 1* (one inserted remark, no change of the proofs). Old text:

~~~text
## 5. The regularity condition, and stopped products
~~~

New text:

~~~text
**Remark (constants).** Step B in the proof of Lemma 4.2 needs only m<sub>0</sub>κ<sub>0</sub>/2 ≥ 2, so m<sub>0</sub> = 400 is enough. Then Lemma 4.2 holds for ‖g−1‖ ≤ λ<sup>400</sup>, one can take ρ<sub>0</sub> = λ<sup>400</sup> and M<sub>0</sub> ≤ λ<sup>−1201</sup>, and Proposition 4.1 holds with C<sub>0</sub> = 1210. With this choice C<sub>2</sub> = 3C<sub>0</sub>+1 = 3631, and the last formula in the proof of Theorem 1 (Section 11), with p = 10 and p′ = 2, 4, gives for small λ and |E| ≤ 2+2λ the bounds ‖f‖<sub>L²</sub> ≤ λ<sup>−1816</sup> and ‖f‖<sub>L⁴</sub> ≤ λ<sup>−2724</sup>, and C′(λ) ≤ λ<sup>−3632</sup> in Theorem 2.

## 5. The regularity condition, and stopped products
~~~

*Correction, pair 2* (header). Old text:

~~~text
by a different and shorter route, and it gives a density in L^p for every finite p.
~~~

New text:

~~~text
by a different and shorter route, and it gives a density in L^p for every finite p (for the explicit exponents 2400 and 4800 of the paper see the remark at the end of Section 4).
~~~

*Correction, pair 3* (header, second paragraph). Old text:

~~~text
The content is unchanged.*
~~~

New text:

~~~text
The content is unchanged, except for the remark on constants at the end of Section 4 and the list of standard facts at the end, which follow an outside audit of 31 December 2026.*
~~~

*Correction, pair 4* (paper, last paragraph of the .tex file; the sentence is true once pair 1 is applied, so this pair is optional). Old text:

~~~text
Independently, another AI agent, who was given only the statements, found a second proof of Theorems~1, 2 and~3 by a different and shorter route
~~~

New text:

~~~text
Independently, another AI agent, who was given only the statements, the open literature and the collection as it was before this paper was added, found a second proof of Theorems~1, 2 and~3 by a different and shorter route (for the exponents $2400$ and $4800$ see the remark on constants at the end of Section~4 there)
~~~

### Finding 2. The sheet's sentence about the second proof is right in substance but incomplete

*Place.* Last paragraph of the sheet: "Another AI agent, who was given only the statement, found a second and shorter proof by a different route".

*What is wrong.* (i) By its own header and Section 14 the author also had the open literature and this repository as it was before the paper. It used them: Lemmas 3.1 and 3.2, with the constants 1250 and 5000/5001, and the quadratic form in Lemma 1.1 come from Section 5 of the note `source/hunt-2026-12-29/lit-checks/P262.md`. The text names this source and proves everything again, so nothing is hidden. (ii) The exponents, see Finding 1.

I checked the independence claim in the git history. The commit b8af74d5 named in the text is of 29 December 2026, 23:23 UTC, and is an ancestor of the commit 0fd2adf0 (30 December, 03:05 UTC) that added the paper. At b8af74d5 the sheet of P183 says "No progress yet" and the repository has no other file with p183 in its name. So the author could not have taken the first proof from the version it cites.

"By a different route" is fair. The plan is the same in both proofs: a window of moderate scales, then an induction over frequency bands that uses entropy at a depth polynomial in n, then the formula for the increments of N. The main steps differ: flattening in L²(G) instead of a spectral gap on the circle, repeated independent trials with a schedule instead of the surplus argument, and closeness in L¹ to a bounded function instead of the reverse Hölder inequality.

*Correction, pair 5* (sheet; use it together with pair 1). Old text:

~~~text
Another AI agent, who was given only the statement, found a second and shorter proof by a different route (\texttt{SECOND-PROOF.md}).
~~~

New text:

~~~text
Another AI agent, who was given only the statement, the open literature and this collection as it was before the paper was added, found a second and shorter proof by a different route (\texttt{SECOND-PROOF.md}). It proves all three items, for \(|E|\le2+2|\lambda|\), with the exponents \(1816\), \(2724\) and \(3632\) in place of \(2400\), \(4800\) and \(4800\).
~~~

If pair 1 is *not* applied, the last sentence must read: "It proves all three items, for $`|E|\le2+2|\lambda|`$, but with the larger exponents $`3616`$, $`5424`$ and $`7232`$ in place of $`2400`$, $`4800`$ and $`4800`$."

The README row ("at most a fixed power of the inverse coupling", "Two different complete proofs") and the line in `project_status.yaml` are covered as they stand.

### Finding 3. Two standard tools are missing in the list of standard facts (cosmetic)

*Place.* Last paragraph of Section 14. Lemma 4.2 uses the Baker–Campbell–Hausdorff formula near 0. Section 4.2 uses Haar measure and Young's inequality on the unimodular group SL₂(R). Both are used correctly.

*Correction, pair 6* (second proof, last paragraph). Old text:

~~~text
the inertia formula for Schur complements, elementary algebraic number theory.
~~~

New text:

~~~text
the inertia formula for Schur complements, elementary algebraic number theory, the Baker–Campbell–Hausdorff formula near 0 (Section 4.1), Haar measure and Young's inequality on the unimodular group SL₂(𝐑) (Section 4.2).
~~~

All six old texts occur exactly once in their files (checked by a program). The corrected sheet compiles.

## 4. Line-by-line check

I re-derived each statement. Below are the points where an error could hide.

**Section 1.** (1.1)–(1.5) are correct (also checked symbolically). In Lemma 1.1 the terms linear in r = √λ add up to (2/√7 + 33.6/√7)·r = 13.46r and the quadratic ones to 2.55r². Since r ≤ 1/10, the factor 1+14r holds. The form P = Q + 8λ|v|² is positive for all |E| ≤ 2+2λ, so the band edges and the energies between 2+λ and 2+2λ need no special treatment.

**Lemma 2.1.** The three sets are disjoint for T ≥ 5. The constants 5/4, 25, 50, 450, 1800 and 14400 are right, and k ≤ 3/λ holds because λ ≤ 1/2. The identity (2.3) holds in every unitary representation. The lemma holds for all real E, because U and L do not depend on E. The rate λ² is weak but is used only to bound a stopping time by N^C.

**Lemma 2.2.** (a) The set F of largest atoms satisfies A\_σF = F, hence UF = F = LF, and the fixed lines of U and L differ. (b) The Borel–Cantelli argument and the comparison of Y(W\_n) with Y(W\_{n+1}) are complete. (c) covers stopping times that are infinite with positive probability. Section 10 needs this.

**Lemma 3.1.** The absolute value with |2t| > 1 (non-Archimedean) or |2t| ≥ 1 (from an embedding) exists for every real t ≠ 0: transcendental t, 2t not an algebraic integer, 2t an algebraic integer. The space 𝒱 = Kx+Ky is the same for g, U^k g and L^k g, so the K-linear map φ\_𝒱 may be chosen for each 𝒱 separately. (x̄,ȳ) ≠ 0 because x and y span 𝒱. In case (b) the factor k/2−1 is 3/2 for k = 5. The numbers 625 = 5(5²+10²) and 1250 are right.

**Lemma 3.2.** m\_{n+2} ≤ (5000/5001)·m\_n, and exp(−(n−1)/20004) ≤ exp(−n/40000) for n ≥ 3. No condition on λ ≠ 0 or E.

**Proposition 3.3.** Degree at most 2n; coefficients at most 4^n·4·(2·3^n)² = 16·36^n; four constraints of degree 1 with coefficients at most 4^(n+1). The theorem gives the exponent k·2^k·d^k = 32n² and a lower bound exp(−Γ₁n³). The square around (λ,E) stays in λ₁ > 0 because 2^(−2n) \< λ/2. The key step is right: a near coincidence at (λ,E) becomes an exact coincidence at *one* nearby point (λ₁,E₁) for all pairs at the same time, because F is a sum of squares, and Lemma 3.2 holds at (λ₁,E₁) whatever its arithmetic is. This is step 5 in the text's own list of delicate steps (depth polynomial in n); it is in order. Steps 1–4 of that list belong to Sections 8–11, see Section 8 below.

**Lemma 4.2.** Brackets, signs and types are right, and τ stays positive.
- *Step A.* p₁ lies in [(1−κ₀)Ω, Ω] because 2·log 2 \< 2. The error grows like C₄^m, but m ≤ 4m₀ is absolute.
- *Step C.* p/2 and p₁ lie in [p\*, P₁]. The number of doublings is O(log q), so lengths and errors grow only like powers of q.
- *Step D.* The sum is at most 0.04η + 0.4η + Cη² ≤ η/2.

The only input is t = 2λ → 0.

**Section 4.2.** The three conditions on the exponents hold with room to spare:
- word length times displacement: λ^(−1/50)·4λ^(1/16) → 0;
- growth: √λ·n₂ → 0, so ‖W\_i‖² ≤ C/λ for i ≤ n₂;
- number of halvings: n₂/n₁ ≈ λ^(−1/8), much larger than log(1/r) = λ^(−c₂).

The same function f\_i is almost invariant under both U and L, because the choice of i controls D\_{i−1}+D\_i. The step from L² to L^∞ uses two independent factors, and Z₂ has the right norm by Lemma 1.2. This gives the exponent 1 in ν(B(x,ρ)) ≤ λ^(−C₀)ρ.

**Lemma 5.1.** (a) gives m^11 ≤ (4Λρ)^10. The trivial cases ρ \< e^(−M) and ρ > 1/2 are covered. (b) and (c) use only radii in [e^(−M), 1].

**Lemma 5.2.** With δ = (100Λ)^(−2) the ball of radius 2δ has measure at most 0.003. The point y is independent of T, and T is finite almost surely, so W\_T·y has law ν. In (b) the union over k ≤ T₀ costs N^C, because λ² ≥ N^(−2/c₂).

**Proposition 6.1.**
- 1/2 − 1/11 = 9/22, and 70·9/22 > 28, so the exponent 26 in the norm works.
- L² bound: the loss 5/11 comes from close pairs x\_B, x\_{B'}; |β′| ≥ δ/2; β′ is piecewise monotone with a bounded number of pieces.
- Supremum: the choice t = |η|^(1/11) balances to |η|^(−4/11) for the square.
- |η| ≥ 10 is needed only so that the arcs I^(+2ρ) are shorter than 1, and the text says so.

**Order of the constants.** κ₀, m₀, C₄, c₃; then c₂ = c₃/2, C₀; then C₂ = 3C₀+1; then C₅ and the exponents in "≲"; then p, C₉, P₀; then λ. No constant is used before it is chosen.

## 5. Critical step 1: own second derivation of Lemma 3.2

This step decides whether exact relations between words for special λ can do harm. Claim: for all real λ ≠ 0, all real E and n ≥ 0, Σ\_g μ^n({g})² ≤ (5000/5001)^⌊n/2⌋.

1. *Algebraic parameters.* Fix n and (λ,E). Consider all entries of A\_w − A\_{w'}, |w| = |w'| = n, as polynomials over Z in two variables, and keep those that vanish at (λ,E). This system together with "first variable ≠ 0" has a real solution, so by the transfer principle of Tarski it has a solution with real algebraic coordinates. There all coincidences between words persist, so the left side can only grow. Let λ, E be algebraic now and F = Q(λ,E).
2. *A place.* If 4λ is not an algebraic integer, |4λ|\_v > 1 at some finite place v of F. Otherwise its norm is a non-zero integer, and |4λ|\_v ≥ 1 at some Archimedean place. Let k = F\_v, a local field.
3. *Spectral gap at v.* SL₂(k) acts unitarily on L²(k²) by (Π(g)F)(ζ) = F(g^(−1)ζ). With D = {|ζ₁| ≤ |ζ₂|} the sets D, U^(k₁)D, U^(k₂)D are disjoint up to 0, with (k₁,k₂) = (1,2) at a finite place and (5,10) at an Archimedean one. As in the text, ‖F‖² ≤ 1250(‖Π(U)F−F‖² + ‖Π(L)F−F‖²). The two-step identities hold in every unitary representation, so ‖S^n F₀‖² ≤ (5000/5001)^⌊n/2⌋·‖F₀‖².
4. *Positivity.* Take F₀ = 1\_B, B the unit ball of k². Then S^n F₀ = Σ\_g μ^n({g})·1\_{gB}, and all scalar products vol(gB ∩ hB) are ≥ 0. So ‖S^n F₀‖² ≥ Σ\_g μ^n({g})²·vol(B). ∎

This gives the same bound as the text without functions on the discrete group and without the maps φ\_𝒱. It also shows why the rate improves from λ² (Lemma 2.1, the given real place) to an absolute constant: the product formula provides a place where 4λ is not small.

## 6. Critical step 2: own second derivation of Proposition 4.1

The text works in L²(G). Here is a derivation in L²(X). It shares with the text only Lemmas 1.1, 1.2 and 4.2 and the two-step identities. Notation of Section 4.2; Π is the unitary representation of Section 2, S = ½(Π(A₊)+Π(A₋)), e\_k(θ) = e^(2ikθ) with norm 1, and P\_{\<K}, P\_{≥K} are the projections to |k| \< K, |k| ≥ K. All words W have at most n₂ letters, so ‖W‖² ≤ C/λ.

*(T1)* ‖P\_{≥K₂} Π(W) P\_{\<K₁}‖ and ‖P\_{\<K₁} Π(W) P\_{≥K₂}‖ are at most (C\_A·K₁/(λK₂))^A for K₁, K₂ ≥ 1 and every A ≥ 1. Reason: with the generator j of the rotations, dΠ(j)^A Π(W) = Π(W)·dΠ(W^(−1)jW)^A, |W^(−1)jW| ≤ C/λ, and dΠ(w) is a first-order operator that raises frequencies by at most one. The second bound is the adjoint of the first.

*(T2)* For a smooth probability density k̄ on B\_{ρ₀} at scale ρ₀: ‖Π(k̄)P\_{≥K}‖ ≤ C\_A(ρ₀K)^(−A) (integrate by parts along right rotations).

*(T3)* ‖Π(h)F−F‖ ≤ CK‖h−1‖‖F‖ if F has frequencies below K ≥ 1 and ‖h−1‖ ≤ 1/2.

*(a) Gap in a window.* Let K₁ = ρ₀^(−1)λ^(−3) and let F have frequencies in [K₁, r^(−2)]. Then ‖S^(n₁)F‖² ≤ ½‖F‖². If not, then as in the text some f = S^i F, 0 \< i \< n₁, satisfies ‖Π(U)f−f‖, ‖Π(L)f−f‖ ≤ 4λ^(1/16)‖f‖ and ‖F‖² ≤ 2‖f‖². By Lemma 4.2 with q = 5λ^(−c₂), and (T3) applied to W\_i^(−1)hW\_i, ‖Π(g)f−f‖ ≤ ‖f‖/5 for all g in B\_{ρ₀}. So ‖Π(k̄)f‖ ≥ (4/5)‖f‖. But with K′ = ρ₀^(−1)λ^(−1), (T2) gives ‖Π(k̄)P\_{≥K′}f‖ ≤ Cλ‖f‖, and (T1) gives ‖P\_{\<K′}f‖ ≤ CK′/(λK₁)·‖F‖ ≤ Cλ‖F‖. This is a contradiction for small λ.

*(b) Single frequencies.* Let K₁λ^(−2) ≤ |k| ≤ r^(−1), j₀ = ⌊n₂/n₁⌋, F\_j = S^(jn₁)e\_k. By (T1), the part of F\_j outside [K₁, r^(−2)] has norm at most δ\_k = (CK₁/(λ|k|))⁴ + (Cr/λ)⁴. With (a), ‖F\_{j+1}‖ ≤ 2^(−1/2)‖F\_j‖ + δ\_k, so ‖S^(n₂)e\_k‖₂ ≤ 2^(−j₀/2) + 4δ\_k. Splitting at the frequency |k|²/λ² and using (T1) with A = 4 again,

sup|S^(n₂)e\_k| ≤ C(|k|/λ)·(2^(−j₀/2) + 4δ\_k) + Cλ³|k|^(−3).

*(c) A bump.* Let r^(1/2) ≤ ρ ≤ 1/10, 0 ≤ φ ≤ 1 smooth, φ = 1 on B(x₀,ρ), φ = 0 outside B(x₀,2ρ), with Fourier coefficients at most Cρ(1+ρ|k|)^(−6), and φ\_J = φ∘J. For |k| \< K₁λ^(−2) and |k| > r^(−1) use |Π(W)e\_k| ≤ ‖W‖ ≤ Cλ^(−1/2), and for the other k use (b). As 2^(−j₀/2) ≤ r³, summation over k gives sup S^(n₂)φ\_J ≤ λ^(−C)ρ.

*(d) Positivity.* By Lemma 1.2, Eφ(W\_n x) = E[|W\_n^(−1)ŷ|·(Π(W\_n)φ\_J)(y)] with y = Jx. As φ ≥ 0 and ‖W\_n‖ ≤ Cλ^(−1/2), this is at most Cλ^(−1/2)(S^n φ\_J)(y). So ν(B(x₀,ρ)) ≤ ∫φ dν = ∫Eφ(W\_{n₂}x) dν(x) ≤ λ^(−C)ρ. ∎

This is Proposition 4.1 (with c₂ slightly smaller) by another way.

## 7. Further questions

**Uniformity as λ → 0. Where powers of λ are lost and regained.**
- Lost: λ^(−1) in Lemma 1.1; λ^(−C₀) in Proposition 4.1; Λ = λ^(−C₂) in (H\_M); factors N^C in Lemma 5.2 and Proposition 6.1, which contain all powers of 1/λ because N ≥ λ^(−c₂).
- Regained: in Sections 6–9 by gains e^(−cD) and e^(−q\_n/2) with D, q\_n ≥ N^(1/10). In Section 9 the probability of failure is N^(−c·λ^(−c₂/12)) with no factor N^C in front; this comes from the ratio of information (c₀n) to growth (log(1/λ)+14√λ·n). In Section 11 by Σ\_{k>N₀} k^(−P₀) ≤ λ^(C₉)/2, with P₀ chosen after C₉.
- The constant Λ does not get worse along the induction: (11.1) is derived at each step from the comparison with the *fixed* function f₀.

**Exact relations between words, for every λ.** They exist for every λ: at E = ±λ one of the two matrices satisfies A² = −1, so many words of length n ≥ 3 give the same matrix. The text does not exclude relations. It measures information by distinct matrices, not by words, and Lemma 3.2 bounds the mass of a single matrix by e^(−c₀n) for every λ ≠ 0 and E. Near coincidences are reduced to exact ones at a nearby parameter (Proposition 3.3).

**Special energies and band edges.** Lemmas 2.1, 3.1, 3.2 and 4.2 depend only on U and L, which do not contain E. Lemma 1.1 is uniform for |E| ≤ 2+2λ. No rotation number and no diagonalization is used, so E = 0, E = ±1, |E| near 2 and the energies just outside the spectrum need no separate argument.

**Information count.** Each of the n letters carries at least c₀ = 1/40000 of information, in the sense of sup μ^n ≤ e^(−c₀n), against a growth of at most log(1/λ)+14√λ·n. For n ≥ N^(1/6) ≥ λ^(−c₂/6) and small λ the first is much larger.

**Proposition 4.1: density of the generated group.** Lemma 4.2 needs only that U = exp(2λe) and L = exp(2λf) are close to 1. For small λ the group is never discrete, and the commutator scheme reaches every element of the ball of radius λ^800 up to e^(−q) with at most λ^(−1/50) factors, uniformly for q ≤ λ^(−c₃). No property of λ other than its size enters.

## 8. Interface with Sections 7–12

| Used in | Statement of my part | Hypotheses there |
|---|---|---|
| 7 | Lemma 5.2 (a), (b); Proposition 6.1 for 2η, b = 1000D | N^(1/10) ≤ D, 1000D ≤ min(M,N); 70·log\|2η\| ≤ 980D+50 ≤ b. In order |
| 8 | (2.4) for T\*; Lemma 5.1 (a), (b) at radius 2e^(−28D); Lemma 5.2 (a) | 2e^(−28D) ≥ e^(−M). In order; only scales ≥ e^(−N/2) of ν are used |
| 9 | Lemma 1.1 as a deterministic bound; Proposition 3.3; (2.4) | n ≥ N^(1/6) ≥ λ^(−c₂/6) ≥ 2·log(2/λ), \|E\| ≤ 3. In order |
| 10 | (1.1), (1.2), Proposition 4.1, Lemma 2.2 (b), (c) with T possibly infinite | In order |
| 11 | definition of (H\_M) with Λ = λ^(−C₂), C₂ = 3C₀+1 | 3sΛ₀ ≤ Λ; p ≥ 10. In order |
| 12 | Lemma 2.2: uniqueness, no atoms, convergence in law | In order |

I also re-derived the displayed estimates of Sections 7–12 once, among them the points named in Section 13 of the text (trials and schedule, no circularity in Section 8, the two cases of Section 10, order of constants). I found no error. This was one reading; the formal verdict on these sections is the other auditor's.

## 9. Comparison with the sheet and the paper

| Answer on the sheet | Second proof |
|---|---|
| absolute λ₀, 0 \< \|λ\| ≤ λ₀, no arithmetic condition, fair signs | yes |
| item 1, \|E\| ≤ 2+\|λ\|: one stationary measure with a density | yes, for \|E\| ≤ 2+2\|λ\| (Lemma 2.2, Theorem 1) |
| item 1: exponents 2400 (L²), 4800 (L⁴) | as it stands no (3616, 5424); with pair 1 yes (1816, 2724) |
| item 2: Lipschitz on R | yes, Theorem 2 (a) |
| item 2: exponent 4800 | as it stands no (7232); with pair 1 yes (3632) |
| item 3: C¹, derivative 0 for \|E\| ≥ 2+\|λ\|, formula | yes. The formulas agree: g\_E(x) = F\_E(−x), substitute t = −x |
| density in L^p for every finite p, \|λ\| small in terms of p | yes, Theorem 1 |

The definitions agree: the same transfer matrices and the same action. The second proof defines N by eigenvalues smaller than E, the paper by the spectral projection of (−∞,E]; both coincide because N is continuous.

**Unpublished sources.** The only external theorem used is that of Jeronimo, Perrucci and Tsigaridas. I compared the quotation with arXiv:1112.0544v1, Theorem 1, p. 2 (the only arXiv version): it is correct, with k for the number of variables. Published in SIAM J. Optim. 23 (2013), 241–255 (checked in Crossref; I did not read the journal version). The proof needs only a bound exp(−Cn^A) with some fixed A. From this collection the text takes Lemmas 3.1 and 3.2 and the quadratic form of Lemma 1.1; it names the note P262.md and proves them in full. The unrefereed texts [H], [KK1], [KK2] are named as sources of ideas, and no statement is quoted from them.

## 10. Numerical tests (evidence, not proof)

- Symbolic check of (1.3), (1.5), Lemma 1.2, the algebra of Lemma 1.1, (2.3) and the brackets of Section 4.1: all correct.
- Lemma 1.1: search over words for λ from 10^(−4) to 10^(−2) and 11 energies, edges included: no violation, the margin was always above 4.
- Lemma 3.2: exact collision numbers for n ≤ 13 and 12 pairs (λ,E) with algebraic λ. With relations, for example (1/2,1/2): 244 different products out of 8192. The bound holds with a wide margin.
- Lemma 3.1: finite balls in the Cayley graphs for 11 values of t, among them 1, 1/2, (√5−1)/2, 1/√2 and √2−1. The lower bounds for the best constant are at most 4.4; the text has 1250.
- Section 5 above: exact computation at the 5-adic place for λ = 1/10 and three energies, n ≤ 8: consistent.
- Lemma 4.2: Steps A–D run literally at high precision with t = e^(−300), κ₀ = 1/10, m₀ = 24. All windows for p, p₁ and τ hold, all errors are below t^0.9, and each of the 146 steps of D at least halves the error.
- Formula of Proposition 12.1 at λ = 1/2, five pairs of energies: agreement within the Monte Carlo error.
- ∫f² at λ = 0.03 and E = 2, 2+λ, 2+2λ, for 2^6 to 2^18 bins: converges (5.28, 15.25 and about 19.5). At λ = 0.25 it keeps growing at E = 2+λ and 2+2λ. This does not contradict the theorem: "λ small" is really needed there (at λ = 0.25, E = 2+2λ the measure lives on a Cantor set).

## 11. What I did not check

- Sections 7–12 beyond one reading with re-derivation of the displayed estimates.
- The proof of the theorem of Jeronimo, Perrucci and Tsigaridas.
- The unrefereed sources [H], [KK1], [KK2], and the claims of novelty and credit in Section 13 of the text, except the credit to P262.md.
- The proofs in the first paper. I read only its abstract, statements, introduction and closing paragraph, after I had formed my opinion on Sections 1–6 (a text search showed me a few single lines of its other sections). I did not open earlier audit reports or the third and fourth proofs.
