# Hostile audit of `PART1.md` (P128, class S_3: Theorem A and Corollary B)

Auditor: AI agent, the one that wrote `../p128-uniqueness-sets/AUDIT.md`. 22 December 2026.

Audited text: `PART1.md`, saved 14:20 UTC, sha256 `1d461515f9bf480b4db1e83a793d9df195227363131b70bf4690625f65511365`; frozen copy `audit/PART1_frozen.md` (same hash).
Notes and scripts: `audit/`. I had proved the converse half of Corollary B before I saw this file (Section 10 of my other report, Fix 1), so on this point I am a second prover and not a neutral reader.
Numbers of the paper: "Theorem 1", "Lemma 6", "Example 18" etc. are the numbers of the version of 13:25 UTC (sha256 `6ff48ad1…`), which PART1.md uses. In the versions from 14:49 UTC on, Theorem A is Theorem 5, and the old numbers 5 to 22 are larger by one.

## Verdict

**VALID WITH MINOR FIXES.** I could not refute anything. Theorem A, Lemmas 1 and 2, Corollary B and the remark are correct as stated, and the proofs are complete. The fixes concern the credit and the wording.

| Item | Verdict |
|---|---|
| Lemma 1 | VALID; the constant 1/(2π) is right and cannot be improved |
| Theorem A(a) | VALID; it is a special case of a known criterion, so the credit must be changed (F1) |
| Lemma 2 | VALID |
| Theorem A(b) | VALID; Egorov's theorem is not needed (F3); it can also be deduced from Lemma 18 of Vymenets (F1) |
| Corollary B | VALID, for length zero and for positive length |
| Remark after Corollary B | VALID |
| Section 4 | VALID, with F5 |
| Last sentence of Section 1 (what is new) | TOO STRONG, see F1 |

The three most serious points:
1. **Credit.** (a) is the case of the measure δ_x − δ_y of the criterion for S_3 in [ABGHV95, 4.5 and 4.5.2] and [Vy95a, Lemmas 17 and 19]. (b) follows from [Vy95a, Lemma 18] by a countability argument. "New is … the condition (a)" cannot stay.
2. **The proof of (b) is much longer than necessary.** (b) follows from (a) in two lines, because L¹(T) is separable (Section 3).
3. **No known example contradicts Theorem A**, and the statement is consistent with Theorem 2 of the paper. This was the most dangerous possibility, and it is excluded for all examples that I know (Section 5).

## 1. Claim as stated

E ⊂ T closed, |E| = 0, κ_x(θ) = cot((x − θ)/2), κ_x' = ½ sin^{-2}((x − θ)/2), M_E(x) = ∫ dist(θ,E) sin^{-2}((x − θ)/2) dθ, E_* = {x ∈ E: M_E(x) < ∞}, D_E(x,y) = ∫ dist(θ,E)|κ_x' − κ_y'| dθ.

(A)(a) E ∈ S_3 ⇒ inf{D_E(x,y): x ≠ y in E_*} > 0. (A)(b) E_* uncountable ⇒ this infimum is 0, so E ∉ S_3. (B) A symmetric Cantor set with relative gaps ε_j, of any length, is in S_3 if and only if Σ ε_j² = ∞.

## 2. Does it answer the question of the sheet?

Only in part, and the file says so. The question asks for a characterization of U and of S_3. For S_3 the case of a countably infinite E_* stays open. For U the file proves nothing.

## 3. Step-by-step check

**Lemma 1.**
1. *Φ − iH[g] is a real constant and vanishes:* OK. Both functions have the imaginary part P[g]; Φ(0) = 0, and H[g](0) is real, so the constant is in R ∩ iR = {0}.
2. *Sign and kernel:* OK. Re(iH[g](re^{ix})) = −(1/2π)∫ g(θ) q_r(x − θ) dθ with q_r(s) = 2r sin s/(1 − 2r cos s + r²). I computed it by hand and tested it numerically (10 digits).
3. *Point c and exchange of the integrals:* OK. For t ∈ ℓ on the right of c, the set of θ ∈ ℓ with t between c and θ is the arc from t to the right end of ℓ, of length dist(t, ∂ℓ), because t is in the right half. The same holds on the left. dist(t, ∂ℓ) = dist(t, E), also for a gap longer than π (then the distance in T from t to the nearer end point is still the length of the shorter piece of ℓ, which is less than π). The integrand is continuous on cl ℓ × cl ℓ for r < 1, so Fubini is trivial.
4. *Sum over the gaps:* OK. It uses |E| = 0 only for ∫_E g k_r = 0. Infinitely many gaps are no problem, since g k_r is bounded for fixed r.
5. *Limit r → 1:* OK. On the left, Re Φ is continuous on the closed disc. On the right, |q_r'(s)| ≤ ½ sin^{-2}(s/2) for all r < 1, so |k_r'| ≤ κ_x' + κ_y', and dist(·,E)(κ_x' + κ_y') is integrable **exactly because** M_E(x) and M_E(y) are finite. There is no hidden use of a weaker assumption.
6. *Constant:* 2π|Re Φ(x) − Re Φ(y)| ≤ max|g| D_E(x,y). The constant is right. It is also best possible: if κ_x' − κ_y' does not change its sign on the gaps that carry g, take g = 1 on one half and g = −1 on the other half of each of these gaps (with the right sign, smoothed); the quotient comes as close to 1 as one likes (computed: 1.00000).
7. *Points outside E_\*:* if x ∈ E∖E_*, then the integral of dist(·,E)κ_x' over each neighbourhood of x is ∞, and κ_y' is bounded near x. So D_E(x,y) = ∞ for all y ≠ x. Hence (a) also holds for all pairs x ≠ y of E, if one admits the value ∞. (Not needed.)

**(a).**
8. *Open mapping theorem:* OK. J_E is a closed subspace of the disc algebra, regarded as a real Banach space, and C(E) is the space of real functions; r is real linear and bounded. The set of h with |h| ≤ 1 is the closed unit ball, so one needs any γ larger than the constant of the open mapping theorem. OK.
9. *Norm:* max|Im Φ| ≤ ‖Φ‖ ≤ γ. So 2 ≤ γ D_E(x,y)/2π and D_E(x,y) ≥ 4π/γ. OK.
10. h with h(x) = 1, h(y) = −1, |h| ≤ 1 exists for x ≠ y (Tietze, or a piecewise linear function). OK.
11. If E_* has at most one point, the infimum is over the empty set. The convention inf ∅ = +∞ is needed (F2).

**Lemma 2.**
12. |θ − x_0| < R/2 and |x_n − x_0| < R/4 give |θ − x_n| < 3R/4 < R. On the rest |θ − x_n| ≥ R/2 − R/4 = R/4. Uniform convergence of κ' away from the poles. OK. The integral of dist is finite, so the second part tends to 0. OK.

**(b).**
13. *M_E is lower semicontinuous on E:* OK, by Fatou's lemma. So K_N is closed, and E_* is an F_σ set.
14. *t_{1/m} is lower semicontinuous:* OK. The set {|θ − x| < 1/m} is **open**, so a θ with |θ − x| < 1/m satisfies |θ − x_n| < 1/m for all large n; for |θ − x| ≥ 1/m the lower bound is 0. With "≤ 1/m" this argument would fail. The text has the strict inequality. Both occurrences of x (in the indicator and in κ') are treated.
15. *Borel measurability, Egorov:* OK. Lower semicontinuous functions are Borel; μ is a finite measure; t_{1/m} is finite on K_N and tends to 0 at each point (absolute continuity of the integral). Egorov gives a Borel set A with μ(A) > ½.
16. *A infinite:* OK, a finite set has measure 0 for a measure without atoms. It exists: an uncountable closed set contains a non-empty perfect set (Cantor–Bendixson), and this contains a homeomorphic copy of the Cantor set.
17. *Passage to the closure:* OK. {t ≤ s} is closed for lower semicontinuous t, so sup over cl A = sup over A. K_N is closed, so cl A ⊂ K_N ⊂ E_*. Therefore the limit point x_0 is in E_*, which Lemma 2 needs. This is the step where a careless version would fail; here it is right.
18. *Conclusion:* D_E(x_n, x_0) → 0 with x_n ≠ x_0 in E_*. OK.

**A much shorter proof of (b).** For x ∈ E put f_x(θ) = dist(θ,E) κ_x'(θ). Then x ∈ E_* if and only if f_x ∈ L¹(T), and D_E(x,y) = ‖f_x − f_y‖_{L¹(T)}. If inf D_E = c > 0, then the balls of radius c/2 around the f_x, x ∈ E_*, are pairwise disjoint. As L¹(T) is separable, E_* is countable. ∎ This needs no Lemma 2, no Fatou, no measure and no Egorov. (The writer of the paper found this proof; it is in the version of 14:49 UTC, and it is right. My own simplification was longer: E_* is the union of the sets {x ∈ E_*: t_{1/m}(x) ≤ ε}, m ≥ 1, so one of them is infinite, and it contains two different points as close as one likes.)

**Corollary B.**
19. *Σ ε_j² = ∞:* OK, then Σ ε_j = ∞ and |E| = 0; Theorem 4(a) of the paper.
20. *|E| > 0:* OK. Lemma 6 of the paper gives E ∈ U, and U ∩ S_3 = ∅. In this case Σ ε_j < ∞, so Σ ε_j² < ∞. This is consistent with the claim. Theorem A is not applied to a set of positive length.
21. *X is uncountable:* OK. Two choices for each i ≥ 1, and different sequences of choices give different points.
22. *(1) for all j ≥ k:* OK. The steps j+1, j+2, j+3 lie beyond k. If j − k is even, then {j+1, j+2} is a pair; if j − k is odd, then {j+2, j+3} is a pair. So there is a step s with j < s ≤ j + 3 with x in the right arc. The left arc of generation s, of length L_s, lies between x and the left end of I_{s−1}(x) ⊂ I_j(x). L_s ≥ (7/16)^{s−j} L_j ≥ (7/16)³ L_j. The case j = k is included. Computed minimum of dist(x, ∂I_j)/L_j over 600 random x ∈ X and all j ≥ k, for four sequences ε_j: 0.151, 0.138, 0.136, 0.133, against (7/16)³ = 0.0837.
23. *dist(x, ℓ_j(x)) ≥ (7/16)⁴ L_{j−1} for j > k:* OK.
24. *Gaps of generation ≤ k and the outer gap:* OK. x is an interior point of I_k(x) by (1) with j = k, so it is not in the closure of any of these gaps. Each contributes a finite amount. The constant depends on x, which does not matter for x ∈ E_*.
25. *The other arcs J of generation j − 1:* OK. The arcs of generation j − 1 have disjoint interiors and the same length, so the m-th to the left is at distance ≥ (m − 1)L_{j−1} from x. The gap in it is at distance L_j ≥ (7/16)L_{j−1} from its end points. (m − 1) + 7/16 = m − 9/16. Σ(m − 9/16)^{−2} < ∞. OK. The factor sin^{-2} ≤ C|x − θ|^{-2} is legitimate because L_0 < 2π; C depends on L_0 only.
26. *Sum:* M_E(x) ≤ C_x + CΣ ε_j² < ∞. OK. Computed (12 random x ∈ X for each of the four sequences): the contribution of generation j is at most 143 ε_j²; the constants of the proof give 1070 ε_j².
27. *Remark:* OK. ε_j = 2/(j + 2) gives P_k = 2/((k+1)(k+2)), ΣP_k = 1, Σ ε_j² < ∞. By Section 8.3 of the paper (label `ss:BC`) E is a Beurling–Carleson set, because ΣP_k < ∞; so E ∉ U by Carleson's theorem, and E ∉ S_3 by Corollary B. (An earlier version of this item named Theorem 4(b), which was wrong.)

## 4. Attack points of the task, short answers

| Point | Answer |
|---|---|
| constant 1/(2π) | right, best possible |
| point c, exchange of integrals | right, also for a gap longer than π |
| majorant | needs x, y ∈ E_*; used |
| semicontinuity | right because the inequality in the indicator is strict |
| measurability, Egorov, atoms | right |
| cl A ⊂ K_N | right, K_N is closed |
| real or complex C(E) | real; r is real linear |
| X uncountable, (1) for all j ≥ k | right |
| gaps of the first k generations | right, x is not an end point |
| 1/(m − 9/16)² | right |
| \|E\| > 0 | right, by Lemma 6 of the paper, not by Theorem A |

## 5. Does (b) contradict a known example?

No. I went through all sets for which membership in S_3 is known to me:
* porous sets, and Cantor sets with Σ ε_j² = ∞: E_* = ∅;
* E'_b finite ([ABGHV95, 4.7]): E_* ⊂ E'_b is finite;
* Vymenets' Theorem 2 and [ABGHV95, 4.9], and Theorem 2 of the paper: E is countable, so E_* is countable.

So no set with an uncountable E_* is known to be in S_3. Two quantitative tests of (a): for Example 18 of the paper (in S_3, E_* infinite) D_E(b_k, b_{k+1}) → 2 log 2 = 1.386 > 0 (computed: 1.5786, 1.3674, 1.3823, 1.3857, 1.3862 for k = 1, 3, 6, 9, 12), as (a) demands. I computed only neighbouring pairs; for other pairs the part of the gap (1,2π) near 0 contributes more. For Example 19 (not in S_3) D_E(b, b*) is about 1/(4i) and tends to 0 (computed: 0.0104 for i = 24). (a) is also consistent with E_1 ⊂ E_2 ∈ S_3 ⇒ E_1 ∈ S_3, since then (E_1)_* ⊂ (E_2)_* and D_{E_1} ≥ D_{E_2}.

For |E| > 0 the set E_* has full measure in E (Marcinkiewicz), and E ∉ S_3 by Lemma 6. So the implication "E_* uncountable ⇒ E ∉ S_3" is true for all closed sets.

## 6. Comparison with my own proof for Cantor sets

Same idea, same result. I used explicit pairs of points b, b* that differ in the letters from some step on, and proved D_E(b, b*) → 0 directly. PART1 replaces this by the general statement (b), so it only has to show that E_* is uncountable. The condition on the letters is nearly the same: X of PART1 is contained in my set "no letter three times in a row". Lower bounds for dist(x, ℓ_j(x))/L_{j−1}: 1/24 = 0.0417 (mine), (7/16)⁴ = 0.0366 (PART1). PART1 is more general and should be used. I had not seen PART1 when I wrote my proof; PART1 says that it was found at 13:40 UTC, that is, before I wrote mine.

## 7. Literature: is Theorem A known? Is the credit right?

* **(a) is a special case of a known criterion.** [ABGHV95, 4.5, inequality (13), p. 558]: var μ_s ≤ γ(∫|dμ/dm| + ∫|dν/dm|) on the annihilator is sufficient for E ∈ S_3; 4.5.2, p. 559: "It is not hard to prove" that it is also necessary. [Vy95a, Lemma 17, p. 116] states the necessity in a similar form, and Lemma 19, p. 122, computes the conjugate measure that is needed. For μ = δ_x − δ_y this gives (a), up to the constant. Vymenets uses this measure in the proof of his Lemma 18 (pp. 120–122).
* **(b) is a short consequence of [Vy95a, Lemma 18, p. 119]:** if E contains infinitely many points a_n for which the functions F_{a_n}^E are uniformly integrable, then E ∉ S_3. Proof of the deduction: by Remark 14 of the paper (label rem:Vy) E_* = {x ∈ E: F_x^E ∈ L¹(T)}. If E_* is uncountable, then, since L¹(T) is separable, some point of L¹(T) has uncountably many x ∈ E_* with F_x^E in each of its neighbourhoods. So there are pairwise different a_n ∈ E_* for which F_{a_n}^E converges in L¹(T), and a convergent sequence is uniformly integrable. ∎
* (b) is **not stated** in [Vy95a], [Vy95b] or [ABGHV95]. For this question I read again [Vy95a], pp. 114–123, and the introduction of [Vy95b], pp. 123–131, and I searched the text layer of all 34 pages of [Vy95b]. In [ABGHV95, 4.9] the sets are countable. [Vy95b] is on interpolation of all Cauchy data (class S, the porous sets) and on spectral synthesis; it has no result on S_3 with uncountable sets.
* The thesis of Vymenets (I. Vymenets, *Sur l'unicité et l'interpolation libre des fonctions harmoniques dans le disque unité*, Bordeaux 1, 1994, theses.fr/1994BOR10548): I read the record and the abstract. The abstract names countable sets of uniqueness, geometric conditions that are sufficient for non-uniqueness, and quantitative estimates for free interpolation. It does not name uncountable sets. The thesis itself was not available.
* Corollary B is not in these papers. In [ABGHV95] and [Vy95a] Cantor sets appear only through porosity.
* Khrushchev (Trudy MIAN 130, 1978), Hruscev–Peller, Garnett–Marshall: I know them only from abstracts, reviews and citations in later papers. In these I found no statement on S_3, on the surjectivity of r or on uncountable E_*. The condition M_E(x) < ∞ is related to the existence of an angular derivative for a sawtooth domain over E (Rodin–Warschawski theorem, Garnett–Marshall, Chapter V); this is an interpretation of E_*, not a result on S_3. The originals were not checked.
* Papers that cite [ABGHV95] (Crossref: 8, OpenAlex: 13; state of the first audit; none after 2017): by title and abstract none is about S_3. No paper in these indexes cites [Vy95a] or [Vy95b].

Result: "as far as we know not stated before" is right for (b) and for Corollary B, if Lemma 18 is named. For (a) it is not right to claim more than the explicit form.

## 8. Fixes for PART1.md

**F1 (necessary, credit).** Section 1, replace the two sentences from "The idea of (a) and (b), two close points" to "which does not need uniform integrability." by:

> The condition (a) is the case of the measure δ_x − δ_y of the known criterion for S_3 in terms of annihilating measures (Aleksandrov, Bourgain, Giesecke, Havin, Vymenets 1995, 4.5 and 4.5.2, pp. 558–559; Vymenets, Zap. Nauchn. Sem. POMI 222 (1995), Lemma 17, p. 116, with Lemma 19, p. 122). New is only its explicit form. Vymenets used this measure for two close points with uniformly small local contributions in the proof of his Lemma 18 (p. 119: if E contains infinitely many points a_n for which the functions F_{a_n}^E are uniformly integrable, then E ∉ S_3). Statement (b) can be deduced from this lemma by a countability argument. As far as we know, (b) and Corollary B have not been stated before.

**F2 (wording).** Theorem A(a): add "(the infimum over the empty set is +∞)".

**F3 (recommended).** Replace Lemma 2 and the proof of (b) by:

> *Proof of (b).* For x ∈ E_* let f_x(θ) = dist(θ,E)κ_x'(θ). Then f_x ∈ L¹(T) and D_E(x,y) = ‖f_x − f_y‖_{L¹(T)}. If the infimum in (a) is c > 0, then the balls of radius c/2 around the points f_x, x ∈ E_*, are pairwise disjoint in L¹(T). This space is separable, so E_* is countable. Hence the infimum is 0 if E_* is uncountable, and then E ∉ S_3 by (a). ∎

**F4 (wording).** Section 3: "so there is a step s ≤ j + 3" → "so there is a step s with j < s ≤ j + 3".

**F5 (reference).** Section 4: "both cases occur (Theorem 2 of the paper)" → "both cases occur (Examples 18 and 19 of the paper)".

**F6 (only if the old proof of (b) stays).** "The functions t_{1/m} are lower semicontinuous on T" → "Define t_R(x) for all x ∈ T by the same formula. The functions t_{1/m} are lower semicontinuous on T".

## 9. Accepted public sentence

> Let E be a closed set of length zero on the unit circle and let E_* be the set of all x in E for which the Marcinkiewicz integral ∫ dist(θ,E) sin^{-2}((x − θ)/2) dθ is finite. If E_* is finite, then E is in S_3; if E_* is uncountable, then E is not in S_3 (this can also be deduced from a lemma of Vymenets of 1995). In particular, a symmetric Cantor set with relative gaps ε_j is in S_3 if and only if Σ ε_j² = ∞. If E_* is countably infinite, both cases occur, and no characterization of S_3 or of U is known to us.

## 10. Computations (one core)

* `audit/a1_checks.py/.txt`: identity and sign in Lemma 1 (10 digits), quotient |Re Φ(x) − Re Φ(y)|·2π/(max|g| D_E) ≤ 1 in all tests and 1.00000 for the extremal g.
* `audit/a2_cantor.py/.txt`: ε_j = 1/(2(j+1)log(j+1)), 1/(j+1), 2/(j+2), and one more sequence; generations ≤ 44, exact formula for each gap: inequality (1) and the contribution of generation j as in items 22 and 26; D_E(x,y) for pairs of X with a common beginning of length n ≤ 34 decreases from 2.20 to 0.0063, from 5.18 to 0.30 and from 6.95 to 1.20 for the first three sequences, and is always 40 to 111 times Σ_{n<j≤44} ε_j²; Examples 18 and 19 as in Section 5.

These are consistency tests. No step of the proofs depends on them.

## 11. Not checked

* The originals of Khrushchev, Hruscev–Peller and Garnett–Marshall; the text of the thesis of Vymenets; the paper "On the Cauchy problem for the Laplace equation in dimension two" that [ABGHV95] cites as to appear; the English translations of [Vy95a] and [Vy95b]. The thesis is the most likely place for an earlier version of (b). The paper should name it as not seen (it does since 14:55 UTC).
* The proofs of Lemmas 17–19 of [Vy95a] line by line. I read the statements and the way in which δ_x − δ_y is used.
* Citation indexes after 2017 beyond Crossref and OpenAlex (state of the morning).
* No statement on countably infinite E_* (Part 2) was in the folder at 15:02 UTC. Whether the condition in (a) is also sufficient is open, as `CONSTRUCTOR.md` and the paper say.

## 12. The new part of the paper (read in the version of 14:57 UTC)

The writer has already put Theorem A and Corollary B into `papers/p128-null-sets-uniqueness-harmonic-functions.tex` (Theorem 5, Theorem 4(a), Section 9). I read this part line by line, too:
version of 14:57 UTC, sha256 `58bfe8a956703d54da918f8112635d166e625c855fbdcaefb6ebbbdf4367743f`. The audited version of 13:25 UTC and the version of 14:49 UTC are in `audit/paper-versions/`; I read all word differences 13:25 → 14:49 → 14:55 → 14:57.

**Result: no error.** In detail:
1. *Normalization:* D_E in the paper has no factor ½, so it is twice the D_E of PART1. Lemma 24 has the constant 1/(4π), and Theorem 5(a) holds with c = 8π/C. Both are right.
2. *Lemma 24 and Theorem 5:* the same proof as in PART1, with the short proof of (b). VALID.
3. *Remark 25, first paragraph:* the criterion is quoted correctly ([ABGHV95, (13), 4.5.2]; [Vy95a, Lemma 17, (5.6)]; compared with the page images). The pair μ = δ_x − δ_y, dν = (k − p)dθ/2π annihilates J_E, the sign is right, and ‖ν‖ ≤ D_E/4π. VALID.
4. *Second paragraph* (Theorem 5(b) from Lemma 18): VALID.
5. *Third paragraph* (Lemma 18 from Theorem 5(a)): VALID. A convex function h satisfies δh(θ) ≤ ½∫_{θ−δ}^{θ+δ} h with δ = dist(θ,E); ½∫_ℓ sin^{-2}((x − t)/2)dt = 2F_x^E on ℓ; Vitali's theorem also gives x_0 ∈ E_*.
6. *Fourth paragraph* (a set to which only Theorem 5(a) applies): VALID. |∂_x sin^{-2}((x − θ)/2)| ≤ π³/τ³ and dist(θ,E) ≤ τ(θ), because b, b* ∈ E.
7. *Proposition 26:* VALID. (7/16)³ = 0.08374 ≥ 1/12; (7/16)/12 = 0.03646 ≥ 1/28; the estimate of the double sum in (8.5) uses only what is said there; 2Σ(m − 9/16)^{−2} = 12.43 ≤ 16. The statement on uniform integrability after the proof is right, because (9.1) holds for all j ≥ k with the same X.
8. *Example 27, and the changed places in the abstract, in Theorem 4(a) and in Sections 1.2 to 1.5, 8.1, 8.3 and 10:* right. The statements of the provenance about me are right (after P1); those about the other agents I cannot check.
9. *`SHEET-TEXT.md`* (sha256 `6fe9c0bdd919901d7cc6ee02116e06712331577367fee145b3e0a7bb8ed58735`): the new statements (4) and (5), the credits, the open cases, the lines for `project_status.yaml` and the README table and the table of checks agree with this report.

Changes that I propose:

**P1 (necessary, because it is no longer true).** Provenance, last part. Replace `The second agent has not read the rest of Section~\ref{sec:necessary} in its present wording.` by:

```latex
The second agent has then read the rest of Section~\ref{sec:necessary} and all other new passages line by line in their present wording and found no error.
```

**P2 (recommended, wording).** Section 1.4. The proof of Theorem 5(a) works for all pairs of points of E_*, not only for close ones. Replace `The idea of its proof, to compare two points of $E$ that are very close to each other and to which the small gaps contribute uniformly little, is that of \cite[Lemma~18]{Vy95a}.` by:

```latex
The idea to compare two points of $E$ is taken from the proof of \cite[Lemma~18]{Vy95a}; there the two points are very close to each other, and the small gaps contribute uniformly little to both.
```

P1 is true for the version named above. If these passages change again, the changed places must be compared once more.

## 13. The corrected file `CONSTRUCTOR.md` (15:00 UTC)

`CONSTRUCTOR.md`, sha256 `835af25ac84fa334bd567c05584a4b3c357714d92320486b59eede59e314c999`, is PART1.md with the fixes F1 to F5. It is not a Part 2. I read it completely.
**VALID**, with one wrong reference:

**C1.** Section 4, Remark: `(part (b) of the same section of the paper)` → `(label ss:BC in the paper: this holds if and only if Σ P_k < ∞)`. Part (b) of the theorem on Cantor sets is about U, not about Beurling–Carleson sets. The mistake probably comes from my item 27, which had the same wrong reference.

F1 to F5 are entered correctly; the credit is now right.
