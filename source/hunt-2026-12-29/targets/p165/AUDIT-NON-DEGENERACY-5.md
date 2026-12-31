*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 2 of `NOTE-NON-DEGENERACY-ODD-POWERS.md` (Section 7). The auditor found no gap, no missing term and no wrong sign. His findings are local (bounds for neighbouring blocks of frequencies, lengths of windows, further waves in two places, notation, constants); they are corrected in the published version, also those which are marked as open here; F10 (v) needs no change. The numbers in square brackets and in Section 3 refer to a list of corrections of the author to version 2, which is not published; its corrections are made in the published version. In Section 6 the main term and two other critical steps are derived again in other ways. Numbers of lines refer to the audited version, in which the note was one file; there Sections 0 to 11 began at the lines 10, 58, 111, 196, 280, 315, 353, 420, 518, 547, 568, 585. The programs are in `checks/non-degeneracy-5`. sha256 of the original report: 1ac75bed1744030ab64382993bf019239dec95a459da0df21b74ac8c7d6f2070.*

# Fifth audit of [N]: Section 7

31 December 2026. Written by an AI agent. It has not been checked by a human.

**Object.** [N] = `NOTE-NON-DEGENERACY-ODD-POWERS.md`, version 2, 135795 bytes, sha256 `91aec7c3cca2b3aba980ef0b463a469179927d17dfe35ed26df5c7821e58a15a` (checked). My part is Section 7, lines 420 to 516: Proposition 7.1 and 7.1 to 7.7. The first pass was made on v1 (sha256 `5055f58282386b2f419a6a095ec82bc03b865e27f73c07f38af649217aadfbc7`), the second one on v2. In Section 7 the two versions differ only in the last sentence of the proof of (7.7).

**Order of work.** Both passes were finished before I opened the author's list of corrections to version 2, and all findings except F6 were written down before I saw a correction that concerns Section 7. Its first state had no entry in Section 7; in a later state (60 entries, sha256 `3820983c1bd7d59bfdc45ea2232dcfe5668e25ad3efbad898d7874c65ecddbb0`) nos. 46 to 57 are in Section 7. I then checked these twelve texts as well (Section 3 below). The next state (75 entries, sha256 `01e0bc5512464c6a3a969b71037c75f8b224d957621321eb7ffd325772a3cb0b`) adds nos. 61 to 75, none of them in Section 7, and changes no. 50. I did not look at any other report.

## 1. Verdicts (they hold for v2, sha256 `91aec7c3…a15a`, as it stands)

| statement | verdict |
|---|---|
| 7.1: vertex bounds (A), (B), remark on the blocks 𝖿_μ | **VALID WITH MINOR FIXES** (F1) |
| Lemma 7.2: table, (a) to (e), and (7.2) | **VALID WITH MINOR FIXES** (F1, F2, F5, F6) |
| Lemma 7.3 | **VALID** |
| (7.3), the decomposition | **VALID WITH MINOR FIXES** (F4, notation only) |
| (7.4) | **VALID** |
| 7.5 with (7.5), (7.6) | **VALID WITH MINOR FIXES** (F1, F8, F9) |
| (7.7) | **VALID WITH MINOR FIXES** (F3); the sentence added in v2 is correct and was needed |
| 7.6 with (7.8) | **VALID WITH MINOR FIXES** (F1, F2, F7) |
| 7.7: sum of the phases, signs, representative truth | **VALID** |
| **Proposition 7.1, and Section 7 as a whole** | **VALID WITH MINOR FIXES** |

I found no gap, no missing term of the order 𝖧, no wrong sign and no wrong power of n₁ in an entry that is used. All findings are local. Section 2 gives a complete repair for each of them, and no statement that is used later changes. The verdicts are conditional on the statements which Section 7 imports from Sections 1 to 6; Section 9 says which of them I derived and which I only read.

## 2. Findings in v2

Ordered by weight. In brackets: the author's correction that repairs the point, if there is one.

**F1. Neighbouring blocks at M_− and M_+. Places: 7.1 (A), (B); proof of Lemma 7.2 ("The table is stable under 𝖦^\*A by (A) and Lemma 2.2"); 7.5 items 6 and 8; 7.6 item 6.** [nos. 47 to 53, except for the places in C2]
*What is wrong.* The bounds op(A, 𝖭↔𝗌_k) ≲ (Mk)^{-1/2}, op(B, 𝖭↔𝗌_k) ≲ M^{-1}, HS(A, 𝖭↔𝗌_k) ≲ M^{-1/2}, HS(B, 𝖭↔𝗌_k) ≲ M^{-1} are false for a frequency just above M_− and one just below it: Lemma 2.2 gives only k^{-1/4} for k/8 ≤ k' ≤ 8k, and (h1) gives nothing without a distance. The same holds for 𝖭↔𝖿_k at M_+. So the uniform entry M^{-1/2+c₅}n₁^{-1} of ω, ω' in 𝗌_k is correct as a bound, but the table is not stable: the step 𝗌_k → 𝖭 with k ~ M_− would give M^{-3/4+c₅}n₁^{-1}, much more than M^{-1+c₅}.
*How serious.* Small. The weights (2.7) already know this (w(k) is about M^{1-c₅} near M_±), and all states are small there.
*Corrected text (after (B)).* "These bounds are meant for blocks 𝗌_k with k < M_−/16 and 𝖿_k with k > 16M_+. For the neighbours of 𝖭 the small transitions cost M^{-1/4} (A) and M^{-1/2} (B), and there is no Hilbert-Schmidt gain. There all states have, by the same proof, the entries of 𝖭∖U_i (operator norm) and of 𝖭_i' (Hilbert-Schmidt norm) up to a factor M^{Cc''}; in 7.5 and 7.6 these blocks are counted as parts of 𝖭∖U_i." In the table: ω, ω' op in 𝗌_k: M^{-1/2+c₅}(kn₁)^{-1/2} + M^{-1+c₅}. This table is stable (checked by hand and by program). For the neighbouring pairs one uses HS(ω)·sup|ẽ|·op(ξ) ≲ M^{-5/2+Cc₅} in 7.5 and HS(ξ)·op(𝖢^{sm})·op(ζ) ≲ aM^{-2+Cc₅} in 7.6; both are negligible.

**F2. Lengths of the windows. Places: definition of U_i^W; Lemma 7.2 (e); 7.6 item 1.** [nos. 5, 25, 30, 31]
*What is wrong.* U_i^W has the length 40W, and the windows of u_x, Z_x in 7.6 item 1 have a length of about 50W, but Lemma 3.3 and (d3), (d4) are stated in v2 for lengths up to 20W only.
*How serious.* A slip in constants. The author's extension to lengths up to 1000W repairs it, and I checked that the proofs do not change: Lemma 3.1 holds for all lengths between W and M, and in Lemma 3.3 the length enters only through the amplitude ℓ^{1/2}M^{-1} and the exponent C(ℓ+m₀)m₀ ≲ M^{-c/2}.
*Alternative.* U_i^W = {|k−iM| ≤ 3W}. In both cases ω, Z_x, ΔZ have to be replaced first and u_x by v₂ last, because v₂ contains only |k+2M| ≤ 10W; after the first replacements |k_x+2M| ≤ 4W. In 7.5 the text has this order; in 7.6 one should say it.

**F3. Proof of (7.7), the part ΔZ_𝖫.** [no. 56]
*What is wrong.* The argument treats the product Δ_j F H̄, but the coefficient is R(w^{(1)})ΔZ_𝖫 with further waves u_y in R. A wave with y² ≥ cjM could destroy the phase cjM.
*How serious.* A small omission in the one place where the time jumps of ΔZ_𝖫 matter.
*Corrected text.* "Let Δ_j be the part of RΔZ_𝖫 with frequencies ~ j. If R has two waves with y² ≥ c'jM, their amplitudes give the factor (jM)^{-1/2} in addition. If it has exactly one, then y² ≤ Cc'jM, or y ≥ cM and |u_y| ≲ M^{-1/2}. In the remaining cases the phase is ≥ cjM up to the time frequencies of ΔZ_𝖫, and the high modulations of the waves in R are harmless by (1.1)." I had written an equivalent repair before I saw no. 56; no. 56 is correct. The result is op ≲ aM^{-1/2+c₅}n₁^{-1/2}, better than needed.

**F4. A^{(ν)} is not symmetric as written. Place: first paragraph of Section 7.** [no. 46]
𝒩_0^♭(w) = P^♭[f^♭(w)−V_0w], so D𝒩_0^♭(w) has P^♭ only on the left, while (7.3) and (𝖱𝖦)^\* = 𝖱_\*𝖦^\* need symmetric operators, and Lemma 5.2 (b) has P^♭ on both sides. Notation only. *Corrected text:* A^{(ν)} = D𝒩_0^♭(w^{(ν)})P^♭, B^{(ν)} = D²𝒩_0^♭(w^{(ν)})[Z^{(ν)}, P^♭·], and the same for 𝓜 in the proof of Lemma 7.2.

**F5. Lemma 7.2 (c).** [open] "one needs a small transition of A with |k−k'| ≥ W" should be "≥ cW with c = c(n_B)", because the window can be left in several steps. The gain (cMW)^{-1/2} is the same up to a constant.

**F6. Proof of Lemma 7.2, ΔZ in 𝖭∖U_6.** [no. 54] The product of the conjugated wave ẽ_{U_6} with Z_{≤cM_−}, which leads to −U_6, is not in the list. Its phase is ≥ cM², so it is ≲ M^{-1}a. I had this bound in my own table, but I saw only from no. 54 that the text does not name it.

**F7. 7.6 item 1, terms which are not named.** (i) ẽ_{𝗌,𝖫}Z_b with b ≥ cM_−: its L² norm is ≲ aM^{-1/2+c₅}n₁^{-3/2} (no. 57 has n₁^{-1/2}, which is enough). (ii) If a further wave y ≥ W is present, Z_x lies in a window of length Cy, which (d3) does not cover. [open] Here (3.8) is enough: ‖ẽ_{U_6^W}Z_xu_y‖ ≲ aM^{-1/2}W^{-1/2}, much smaller than a²n₁^{-1/2}.

**F8. 7.5 item 8.** [no. 55] The displayed bound M^{-1/2+2c₅}k^{-3/2} is not what one gets for the pair (𝖫, 𝖿_k). There (h2) gives M^{-1+3c₅}n₁^{-3/2}k^{-1}, which is larger as soon as k > Mn₁³. The final bound M^{-2+4c₅} is correct.

**F9. 7.5 item 1.** [open] Terms of B'\_ẽ with several factors ẽ are not mentioned here (in 7.6 they are). A second ẽ_𝖭 counts as a big wave, and a second factor ẽ_{𝗌,𝖫} gives M^{-1/2+c₅}. Negligible.

**F10. Remarks without consequences.** [open] (i) Lemma 7.3: "op(d) ≲ M^{-1/2}Λ₆^{-1} by (2.2)" needs (2.4) or a second big wave for the part of d with frequencies ~ M. Even the trivial bound Λ₆^{-1} suffices there. (ii) 7.6 item 6: the bound Λ₆^{-1} for ΔZ_{𝖿_k} on |x−x_Q| ≤ R_M uses Lemma 2.5, which is not said. (iii) The error in the equation of ΔZ is O(M^{-30}) by (5.4), not O(M^{-100}). (iv) The restriction to small transitions should be made with smooth cut-offs in k'−k. (v) In 7.5 item 1 one has κ¹(ω) ≲ M^{-1/2}, not only ≲ 1; so the non-resonant pure terms are smaller than claimed.

## 3. The author's corrections 46 to 57

I checked each of these texts in the same way as the original. Nos. 46, 48, 49, 51, 52, 53, 54, 55, 56, 57 are correct. No. 50 needed an addition and has it now; no. 47 still needs one.

**C1. No. 50 (closed).** In the state with 60 entries the new entry for ω, ω' op in 𝗌_k was M^{-1/2+c₅}(kn₁)^{-1/2} alone. For M^{1+2c₅}/n₁ < k ≤ M_− this is smaller than M^{-1}, but the source Bζ_{U_7} → 𝗌_k is bounded only by M^{-1}, so the entry was not proved there. The state with 75 entries has the additional term M^{-1+c₅}. With it the entry is proved and the table is stable; all later uses need only M^{-1/2+c₅}n₁^{-1}.

**C2. No. 47 with 7.5 items 6, 8 and 7.6 item 6 (open).** The remark on neighbours covers the table, but not these three places. In 7.5 item 8 and 7.6 item 6 the text still uses "G contains a factor with a frequency ≥ ck", which is false for 𝖿_k, k ≤ 16M_+, next to 𝖭. In 7.5 item 6 the word "smaller" (𝗌_k → 𝖭∖U_7) needs an argument other than (h1) if k ≥ M_−/16; (h2) gives ≲ ηM^{-3/2+3c₅}n₁^{-3/2}. *Repair for all three:* the last sentence of F1. All these terms are negligible.

## 4. What I derived, point by point

**(a) Vertices.** *(A):* small transitions M^{-1/4} from (T2) for |j| ≤ M^{-1/2} and (Mj)^{-1/2} above; (MW)^{-1/2} for |k−k'| ≥ cW. Large ones: two big waves give M^{-1}; with exactly one big wave b the phase is 2kb, −2k'b, −2kk' or a sum of three squares, so it is ≥ cM_−², which gives M^{-1}M^{-1/2}; the conjugated part with a low coefficient has the phase k²+k'². *(B):* ‖Z_{≤cM_−}F‖\_{L²} ≲ M^{-1/2}‖F‖\_X from (2.2) and (3.8); large transitions M^{-1}; 𝗌_k → 𝗌_{k'}: k^{-1/2}, and max(k,k')^{-1} for separated blocks. *HS:* (h1), with ‖G‖\_{(R_M)} ≲ M^{1/2} (or 1 with a big wave) for A and ≲ 1 (or M^{-1/2}) for B. *Remark on 𝖿_μ:* a visit costs (μM)^{-1/2+c₅}μ^{-1/2}M^{1/2}. The growth (μ/M)^{1/2} of L² norms can enter twice (once from Z, once from a Hilbert-Schmidt vertex); the total is still ≤ M^{-1+Cc₅} ≤ M^{-1/2}. So the remark is correct.

**(b) Lemma 7.2.** I derived every entry twice by hand, and once by a program (`tables.py`), which takes my own vertex costs and computes the fixed point of the Neumann series with exact linear exponents. No entry of v2 is smaller than mine. My values, without the factors M^{Cc₅} ("≤": an upper bound for my value, which is a little smaller):

| | U_i | 𝖭∖U_i | 𝗌_k | 𝖫 | 𝖿_k |
|---|---|---|---|---|---|
| ξ, ζ op | 1 | M^{-1} | (Mk)^{-1/2} | M^{-1/2}n₁^{-3} | (kM)^{-1/2} |
| ξ, ζ HS | | 1; 𝖭_i': M^{-1/2} | ≤ k^{-1/2} | | ≤ k^{-1/2} |
| ω, ω' op | M^{-1/2} | M^{-1} | M^{-1/2}(k^{-1}+n₁^{-3/2}k^{-1/2})+M^{-1} | M^{-1/2}n₁^{-3} | ≤ (kM)^{-1/2} |
| ω, ω' HS | | M^{-1/2}; 𝖭_i': M^{-1} | ≤ min(M^{-1/2}, k^{-1}) | M^{-1/2}n₁^{-5/2} | ≤ (kM)^{-1/2} |
| ẽ | η | ηM^{-1} | η(Mk)^{-1/2} | ηM^{-1/2}n₁^{-3} | η(kM)^{-1/2}+Λ₆^{-1} |
| ΔZ | a | aM^{-1/2}n₁^{-1} | a(k^{-1}+k^{-1/2}n₁^{-1})+aM^{-1/2} | an₁^{-4} | ak^{-1/2}+Λ₆^{-1}(k/M)^{1/2} |

*(a), (b):* correct. *(c):* correct with F5; outside of the window ω is even ≲ M^{-1+c/2}. *(d):* S(−τ)e^{ijx}S(τ)e^{ikx} = e^{i(k+j)x}e^{iτ(2kj+j²)}, so 𝖣^\*[v'Sψ] = iα_7^TSψ plus the power series in Wm₀ = M^{-c/2}. The parts with a wave ≥ n₂ cost n₂^{-1/2} = M^{-c/16}. For frequencies j ≥ m₀ the phase is Ω ≥ cjM; the high modulations of F, H give Ω^{-1/2}M^{-1/2} ≤ M^{-1/2-c/4}, those of the slow waves give j^{1/2}Ω^{-1} ≤ M^{-1/2-c/4}. *(e):* follows from (d4) for both truths, the bound n₁^{-2} for the difference of the two α_6^T, (3.12) for the ♯-part, and |P_{U_6^W}ẽ| ≲ a. *(7.2):* correct, because Se' has no part in U and every other step into U is a large transition or a border transition.

**(c) Lemma 7.3.** Terms with s: M^{1/2}·M^{1/2}Λ₆^{-3/2} = M^{-2+3c₁} by (h2). Terms with d: large M^{-1/2}Λ₆^{-1}, small ≤ n₁^{1/2}Λ₆^{-1}; with 𝖿_k ≤ M^{-2+c₁+Cc₅}. All are ≤ M^{-7/4}, and M^{-7/4} is much smaller than M^{-c/40}𝖧. The room is large: ‖χ_Rs‖_X ≲ M^{-9/4} would be enough.

**(d) (7.3).** ξ^{(1)}−ξ^{(0)} = 𝖱^{(1)}𝖦B'\_ẽξ^{(0)}, the same for ζ, and (𝖱𝖦)^\* = 𝖦^\*(1−A𝖦^\*)^{-1} = 𝖱_\*𝖦^\*. So ⟨⟨ζ¹,B¹ξ¹⟩⟩−⟨⟨ζ⁰,B⁰ξ⁰⟩⟩ = 𝖨+𝖨𝖨+𝖨𝖨𝖨 is an identity, not an expansion. All terms with several ẽ are inside of 𝖢 and B'\_ẽ. 𝖢 = D²𝒩(w¹)[ΔZ,·] + (D²𝒩(w¹)−D²𝒩(w⁰))[Z⁰,·] is complete.

**(e) 7.5.** All 25 pairs of blocks are covered. Phases in units of M² (ē = conjugated): (3,6,−2): **0**; (3,6,2̄): 8; (3,6̄,10): −24; (3,6̄,−10 conj.): 176; (3̄,6,4): 6; (3̄,6,−4 conj.): 38; (3̄,6̄,16): −162; (3̄,6̄,−16 conj.): 350. These are the values of the text, 49−41, 49−73, 49+127, 49−43, 49−11, 49−211, 49+301, and only one pattern is resonant. Item 2: the outputs 9, −3, 3 (conj.), −9 have the phases 36, 36, −18, 126; for 𝖨𝖨𝖨 the outputs 13, 1, −1, −13 have 84, −12, 14, 254. *Other resonances:* with two or more further waves there are many exact resonances. But a further big wave costs M^{-1/2} and a further wave y ≥ n₁ costs n₁^{-1/2} without any use of the phase, and both beat the factor η^{-1} = M^{c/2}. *Processes in two steps* (3−2 → 1, then 1+6 → 7; 3+6 → 9, then 9−2 → 7; 6−2 → 4, then 4+3 → 7) are contained in the entries for 𝖭∖U_i and are ≤ M^{-2+Cc₅}, that is M^{-1/2+c+Cc₅}𝖧.

**(f) 7.6.** (7.7): see F3; every contribution is ≲ aM^{-1/2+c₅}. The critical item is 2, small transitions (Section 6 below). The three contributions to (7.8) are +D_zS^♭ (from Z_{≤n₁}), +iα_{−2}^TS^♭ (from Z_x) and +iα_6^TS^♭ (from ΔZ in U_6^W). With −iα_7^T from 𝖨𝖨 and +iα_3^T from 𝖨𝖨𝖨 the sum in 7.7 is D_zS^♭ + i(α_6^T+α_{−2}^T+α_3^T−α_7^T)S^♭. By (d4) α_i^T = −α_i^0 + O(M^{-c/16}) in L²(R_M), so the bracket is −β, and one gets 𝖠 = D_zS^♭ − iβS^♭ of (3.11).

**(h) Representative truth.** Between two times 𝗍_j the difference of two values of p is ≤ M^{-200}+Cn₁^{-6}𝔩^C, that of z is ≲ n₁^{-3} in L²(R_M) by (2.6). v' has a kernel on the scale m₀^{-1} ≪ R_M, and α_i^T, α_i^0 are integrals along lines with a shift ≤ 14MT ≤ R_M; so they differ by ≲ n₁^{-3} in L²(R_M). By (h1) the error is ≲ M^{-1/2}a²n₁^{-3}. The representative truth is chosen independently of g_0^1, g_1^1, g³, and v₂ depends only on ρ. So the last sentence of Proposition 7.1 is correct.

**General points.** *Order of the constants:* B, then n_B = C(B)/b, then J_\*, c_\*, c(n_B), then c''. No constant is used before it is chosen. *Dependence:* the triple (t₀, Q, Λ₆) is the same for both truths and for the representative one; I found no hidden dependence. *Genericity:* none is used in Section 7. *Too strong sentences:* only those in Section 2.

## 5. Table of all terms (point (g))

Exponents of M; b, c, c₁, c₅ are the parameters of the text, c'' is dropped, 1 ≫ c₁ ≫ b ≫ c ≫ c₅. 𝖧 has the exponent −3/2−c. A term is negligible if its ratio to 𝖧 is ≤ −c/20. "–": the text gives no explicit value. Computed with exact linear forms (`items2.py`).

| place | term | claimed exponent | my exponent | claimed/H | mine/H |
|---|---|---|---|---|---|
| 7.3 | ζ·s·Z·ξ, ω·s·ξ (h2) | −2+3c₁ | −2+3c₁ | −1/2+3c₁+c | −1/2+3c₁+c |
| 7.3 | terms with s and 𝖿_k | −2+2c₁ | −2+c₁+2c₅ | −1/2+2c₁+c | −1/2+c₁+c+2c₅ |
| 7.3 | ζ·d·ξ, large (h1) | −5/2+2c₁ | −5/2+2c₁ | −1+2c₁+c | −1+2c₁+c |
| 7.3 | ζ·d·ξ, small (HS(ξ)≲1) | −2+2c₁+b/2 | −2+2c₁+b/2 | −1/2+2c₁+b/2+c | −1/2+2c₁+b/2+c |
| 7.3 | ζ·d·ξ, 𝗌, 𝖫 (h2) | −5/2+2c₁+c₅ | −5/2+2c₁+c₅ | −1+2c₁+c+c₅ | −1+2c₁+c+c₅ |
| 7.3 | terms with d and 𝖿_k | −2+c₁+2c₅ | −2+c₁+2c₅ | −1/2+c₁+c+2c₅ | −1/2+c₁+c+2c₅ |
| 7.5.1 | ẽ_{𝖭∖U6} | −2−c/2+c₅ | −2−c/2+c₅ | −1/2+c/2+c₅ | −1/2+c/2+c₅ |
| 7.5.1 | ẽ_𝗌 u_b | −3/2−3b/2−c/2+c₅ | −2−b/2−c/2+c₅ | −3b/2+c/2+c₅ | −1/2−b/2+c/2+c₅ |
| 7.5.1 | ẽ_𝖫 u_b | −3/2−3b/2−c/2+c₅ | −2−2b−c/2+c₅ | −3b/2+c/2+c₅ | −1/2−2b+c/2+c₅ |
| 7.5.1 | ẽ_{U6} and two big waves | −2−c/2 | −2−c/2 | −1/2+c/2 | −1/2+c/2 |
| 7.5.1 | ẽ_{U6}u_x with ẽ♯, ξ♯ or ω outside U7^W | −7/4−c/2 | −7/4−c/2 | −1/4+c/2 | −1/4+c/2 |
| 7.5.1 | ẽ_{U6}u_x u_y, y≥n1 | −3/2−b/2−c | −3/2−b/2−c | −b/2 | −b/2 |
| 7.5.1 | pure, 7 non-resonant patterns (h3) | −2−c | −2−c | −1/2 | −1/2 |
| 7.5.1 | **pure, resonant: main term (7.5)** | −3/2−c | −3/2−c | 0 | 0 |
| 7.5.1 | error ω → iα_7Sψ | −3/2−17c/16 | −3/2−17c/16 | −c/16 | −c/16 |
| 7.5.1 | error α^{(n)}, n≥1 | −3/2−3c/2 | −3/2−3c/2 | −c/2 | −c/2 |
| 7.5.1 | error u_x → v_2 | −7/4−c | −7/4−c | −1/4 | −1/4 |
| 7.5.2 | large, ẽ_{U6}·(waves ≤c_*M) (h3) | −2+c₅ | −2+c₅ | −1/2+c+c₅ | −1/2+c+c₅ |
| 7.5.2 | large, others (h1) | −2+2c₅ | −2−c/2+c₅ | −1/2+c+2c₅ | −1/2+c/2+c₅ |
| 7.5.2 | small: HS(ω_{N7'})·(7.4) | −3/2−3b/2−c/2+4c₅ | −3/2−3b/2−c/2+4c₅ | −3b/2+c/2+4c₅ | −3b/2+c/2+4c₅ |
| 7.5.3 | U3→𝗌 | −3/2−b−c/2+2c₅ | −3/2−b−c/2+c₅ | −b+c/2+2c₅ | −b+c/2+c₅ |
| 7.5.4 | U3→𝖫 | −3/2−5b/2+3c₅ | −3/2−5b/2−c/2+3c₅ | −5b/2+c+3c₅ | −5b/2+c/2+3c₅ |
| 7.5.5 | 𝖭∖U3→U7, large | −2+c₅ | −2−c/2+c₅ | −1/2+c+c₅ | −1/2+c/2+c₅ |
| 7.5.5 | 𝖭∖U3→U7, small | −3/2−3b/2−c/2+2c₅ | −3/2−3b/2−c/2+2c₅ | −3b/2+c/2+2c₅ | −3b/2+c/2+2c₅ |
| 7.5.5 | 𝖭∖U3→𝖭∖U7, 𝗌, 𝖫 | −2+4c₅ | −2+4c₅ | −1/2+c+4c₅ | −1/2+c+4c₅ |
| 7.5.6 | 𝗌→U7 | −3/2−b/2−c/2+c₅ | −2−b/2−c/2+c₅ | −b/2+c/2+c₅ | −1/2−b/2+c/2+c₅ |
| 7.5.6 | 𝗌→𝖭∖U7 | – | −2−b/2−c/2+2c₅ | – | −1/2−b/2+c/2+2c₅ |
| 7.5.6 | 𝗌→𝗌 | −3/2−b−c/2+4c₅ | −3/2−b−c/2+4c₅ | −b+c/2+4c₅ | −b+c/2+4c₅ |
| 7.5.6 | 𝗌→𝖫 | – | −3/2−7b/2−c/2+4c₅ | – | −7b/2+c/2+4c₅ |
| 7.5.7 | 𝖫→U7 | −3/2−3b/2−c/2+2c₅ | −3/2−3b/2−c/2+c₅ | −3b/2+c/2+2c₅ | −3b/2+c/2+c₅ |
| 7.5.7 | 𝖫→𝖭∖U7 | −3/2−3b/2−c/2+2c₅ | −3/2−3b/2−c/2+2c₅ | −3b/2+c/2+2c₅ | −3b/2+c/2+2c₅ |
| 7.5.7 | 𝖫→𝗌, 𝖫 | −3/2−3b/2+4c₅ | −3/2−3b/2−c/2+3c₅ | −3b/2+c+4c₅ | −3b/2+c/2+3c₅ |
| 7.5.8 | one block 𝖿_k (worst case k=M_+) | −2+2c₅ | −2+2c₅ | −1/2+c+2c₅ | −1/2+c+2c₅ |
| 7.5.8 | two blocks 𝖿_k (k=M_+) | −2+4c₅ | −5/2+5c₅ | −1/2+c+4c₅ | −1+c+5c₅ |
| 7.6.1 | ẽ_{𝖭∖U6}Z, ΔZ_{𝖭∖U6}, (low part)·u_b | −3/2−b/2−c/2+c₅ | −3/2−b/2−c/2+c₅ | −b/2+c/2+c₅ | −b/2+c/2+c₅ |
| 7.6.1 | ẽ_{𝗌,𝖫}Z_b (not named in the text) | – | −3/2−3b/2−c/2+c₅ | – | −3b/2+c/2+c₅ |
| 7.6.1 | U6, big factor, with ♯-part or ΔZ outside U6^W | −7/4−c/2 | −7/4−c/2 | −1/4+c/2 | −1/4+c/2 |
| 7.6.1 | ẽ♯_{U6^W}Z_b, b≈−2M: remainder of (d4) | – | −3/2−17c/16 | – | −c/16 |
| 7.6.1 | ẽ♯_{U6^W}α_{−2}u_b | −7/4−c | −7/4−c | −1/4 | −1/4 |
| 7.6.1 | U6 and two further big factors | – | −2−c/2 | – | −1/2+c/2 |
| 7.6.1 | U6, x and a wave y≥n1 | – | −3/2−b/2−c | – | −b/2 |
| 7.6.1 | pure, non-resonant (h3) | −5/2−c | −5/2−c | −1 | −1 |
| 7.6.1 | **pure, resonant: main term (7.8)** | −3/2−c | −3/2−c | 0 | 0 |
| 7.6.1 | errors of (d4), Lemma 7.2(e) | – | −3/2−17c/16 | – | −c/16 |
| 7.6.1 | error u_x → v_2 | – | −7/4−c | – | −1/4 |
| 7.6.2 | large (h1) | −2−c/2+c₅ | −2−c/2+c₅ | −1/2+c/2+c₅ | −1/2+c/2+c₅ |
| 7.6.2 | small, β=U7, one big wave (h3) | −2−c/2+c₅ | −2−c/2 | −1/2+c/2+c₅ | −1/2+c/2 |
| 7.6.2 | small, β=U7, two big waves (h1) | −2−c/2+c₅ | −2−c/2 | −1/2+c/2+c₅ | −1/2+c/2 |
| 7.6.2 | small, β=𝖭∖(U∪U7), β=U large | −2−c/2+2c₅ | −2−c/2+c₅ | −1/2+c/2+2c₅ | −1/2+c/2+c₅ |
| 7.6.2 | small, border of U | −7/4−c/2+2c₅ | −7/4−c/2+c₅ | −1/4+c/2+2c₅ | −1/4+c/2+c₅ |
| 7.6.2 | small, β=𝗌 | −2−c/2+2c₅ | −2−b/2−c/2+c₅ | −1/2+c/2+2c₅ | −1/2−b/2+c/2+c₅ |
| 7.6.2 | small, β=𝖫 (h2) | −3/2−3b/2−c/2+2c₅ | −3/2−3b/2−c/2+c₅ | −3b/2+c/2+2c₅ | −3b/2+c/2+c₅ |
| 7.6.2 | small, β=𝖿_k | – | −5/2−c/2+2c₅ | – | −1+c/2+2c₅ |
| 7.6.3 | U3→𝗌 (h1) | −3/2−b/2−c/2+c₅ | −2−b/2−c/2+c₅ | −b/2+c/2+c₅ | −1/2−b/2+c/2+c₅ |
| 7.6.3 | U3→𝖫 (h2) | −3/2−3b/2−c/2+2c₅ | −3/2−3b/2−c/2+c₅ | −3b/2+c/2+2c₅ | −3b/2+c/2+c₅ |
| 7.6.4 | 𝖭∖U3→𝖭∖U7, large | −3−c/2+2c₅ | −3−c/2+2c₅ | −3/2+c/2+2c₅ | −3/2+c/2+2c₅ |
| 7.6.4 | 𝖭∖U3→𝖭∖U7, small | −2−c/2+2c₅ | −2−c/2+c₅ | −1/2+c/2+2c₅ | −1/2+c/2+c₅ |
| 7.6.4 | 𝖫→U7 (h2) | – | −3/2−3b/2−c/2+c₅ | – | −3b/2+c/2+c₅ |
| 7.6.4 | 𝗌→U7 (h1) | – | −2−b/2−c/2+c₅ | – | −1/2−b/2+c/2+c₅ |
| 7.6.5 | 𝗌,𝖫→𝗌,𝖫 (h2) | −3/2−b/2−c/2+3c₅ | −3/2−3b/2−c/2+3c₅ | −b/2+c/2+3c₅ | −3b/2+c/2+3c₅ |
| 7.6.5 | 𝗌,𝖫↔𝖭∖U | −2−c/2+2c₅ | −2−c/2+2c₅ | −1/2+c/2+2c₅ | −1/2+c/2+2c₅ |
| 7.6.6 | one block 𝖿_k (k=M_+) | −2−c/2+3c₅ | −5/2−c/2+2c₅ | −1/2+c/2+3c₅ | −1+c/2+2c₅ |
| 7.6.6 | two blocks 𝖿_k (k=M_+) | −2−c/2+4c₅ | −2−c/2+3c₅ | −1/2+c/2+4c₅ | −1/2+c/2+3c₅ |
| 7.7 | α^T → −α^0 (d4) | −3/2−17c/16 | −3/2−17c/16 | −c/16 | −c/16 |
| 7.7 | p, z, β → representative truth | – | −3/2−3b−c | – | −3b |

All 63 terms besides the two main terms are negligible, and in no line is my bound larger than the claim.

**Terms closest to the border (each checked twice).**

1. −c/16 against the threshold −c/20: ω → iα_7Sψ (7.5.1), Z_x → iα_{−2}u_x and ΔZ → iα_6Se₁ (7.6.1), α^T → −α^0 (7.7). The margin M^{-c/80} beats M^{Cc''} because c'' ≪ c. Nothing else in Section 7 is this close.
2. −c/2: the terms α^{(n)}.
3. −b/2: a wave y ≥ n₁ next to the resonant collision (7.5.1, 7.6.1), and −b/2+c/2+c₅: ẽ, ΔZ outside of U_6, 𝗌 → U_7, U_3 → 𝗌. This is the place where n₁^{-1/2} has to beat η^{-1} = M^{c/2}; it does, because c ≪ b.
4. −b+c/2+4c₅: 𝗌 → 𝗌 and U_3 → 𝗌 in 𝖨𝖨.

**How much room is there?** `sens.md`: apart from the entries in the windows U_i, which produce the main term, every entry of Lemma 7.2 could be worse by any factor below n₁^{1/2} and all terms would remain negligible. The tightest one is ΔZ in 𝖭∖U_6.

## 6. Second derivation of the critical steps

**The main term and its signs.** This derivation does not use (7.3). Let 𝖹 solve i𝖹_t+𝖹_{xx}−V₀𝖹 = A_u𝖹 with 𝖹(T) = 0. Then 𝖯_ψ = ⟨i𝖹(0),ψ⟩, and by Duhamel's formula the part of 𝖹(0) near 7M is i∫\_0^TS(−s)[A_u𝖹]\_7ds. So D(𝖯^{(1)}−𝖯^{(0)}) ≈ −𝖡_0 means that the part of it which is trilinear in the hidden waves is i∫\_0^TS(−s)[𝖠u_6u_3u_{−2}]ds. In the two-scale picture 𝖹_i = iα_i^Tu_i for i = 6, 3, −2. The coefficient of the collision is therefore D_zS + i(α_6+α_3+α_{−2})S. The mode u_7 contains −i∫\_0^sS(s−s')[S(p)u_6u_3u_{−2}]ds'; multiplied by v' and integrated from 0 to T it gives −iα_7^TS. The sum is D_zS + i(α_6^T+α_3^T+α_{−2}^T−α_7^T)S, the same as in 7.7. *Test of the signs by symmetries:* the coefficient has to vanish if 𝖹 comes from a symmetry of the equation. Phase rotation 𝖹 = iu: D_{ip}S = −2iS, and 1+1+1−1 = 2. Translation: 6+3−2−7 = 0. Time translation: 36+9+4−49 = 0. All three are satisfied; any other choice of signs violates at least one of them.

**7.6 item 2, small transitions U_3 → 𝖭∖U_7.** The direct estimate HS(ζ_{𝖭_7'})·op(𝖢^{sm}) gives M^{c/2+2c₅}𝖧, which is not negligible. The text avoids this by (7.2): it writes the part of ζ near 3M as the result of the last step A_{Uβ}ζ_β and moves the resolvent to ω^𝖢 = (1−𝖦^\*A^{sm}_{UU})^{-1}𝖦^\*𝖢^{sm}ξ. For β = U_7 with one big wave the phases of 7 → 3 are −56, −24, −42, 158, never 0, and (h3) gives M^{1/2}M^{-2}·aM^{c₅}, that is M^{-1/2+c/2+c₅}𝖧. With two big waves (h1) gives the same. 

*Independent argument, without (7.2).* Take the part of ζ near 3M whose last large step is 7M → 3M with exactly one big wave u_b. The integrand S(−s)[R u_bζ_7](s) oscillates with a frequency ≥ cM². One integration by parts and (h2) bound its Hilbert-Schmidt norm in L^∞\_tL²_x by M^{-2}·M^{1/2}·sup_t‖R u_b‖\_{L²(|x−x_Q| ≤ R_M)} ≲ M^{-3/2}. Each further small step costs at most ≲₊ 1 in this norm, and after n_B steps the remainder is ≤ M^{-B}. The second bound of (7.7) gives ‖𝖢^{sm}ξ‖\_{L²} ≲ aM^{c₅} in the operator norm. The product is aM^{-3/2+c₅}, the same number. With two big waves (h1) gives M^{-1} for this part of ζ in X, and op(𝖢^{sm}) ≲ aM^{-1/2+c₅} gives the same number again. So the item is correct. The entries of the table alone are not enough for it: one has to use that 7M → 3M is non-resonant.

**The jumps of ΔZ_𝖫 in (7.7).** S(−t)ΔZ_𝖫 has at most J₁ ≤ Cn₁^6 jumps of the size aM^{c₅}n₁^{-7/2} and between them a derivative ≲ aM^{c₅}, so its total variation in L²_x is ≲ aM^{c₅}n₁^{5/2}. A function of bounded variation has ‖Q_{>Ω}g‖_{L^1_t} ≤ CΩ^{-1}Var(g). With Ω = cjM the high modulations give j^{1/2}(jM)^{-1}aM^{c₅}n₁^{5/2}, and the trivial bound is j^{1/2}aM^{c₅}n₁^{-7/2}. The minimum of the two is largest at jM = n₁^6 and is there aM^{-1/2+c₅}n₁^{-1/2}. The other factors with high modulation give M^{-1/2}aM^{c₅}n₁^{-7/2}. So (7.7) holds for ΔZ_𝖫 with room n₁^{-1/2}.

## 7. Numerical checks (evidence, not proof)

1. *Main term* (`mainterm.py`, `mainterm.out`). p = 5, waves at 6M, 3M, −2M over a plane wave p (so |p| is constant), and 𝖹 driven only at low frequencies, solved backward with 𝖹(T) = 0. I compared the part of 𝖹(0) near 7M with i∫S(−s)[D_zS+i(α_6^T+α_3^T+α_{−2}^T−α_7^T)S]u_6u_3u_{−2}ds. Relative error 5.0·10⁻², 1.3·10⁻², 3.2·10⁻³, 1.4·10⁻³ for M = 4, 8, 16, 24, that is O(M^{-2}). A least squares fit of the five coefficients at M = 24 gives 0.998, 1.016, 0.996, 1.000, −1.013 in the order D_zS, α_6, α_3, α_{−2}, α_7; expected 1, 1, 1, 1, −1. This confirms all five contributions and signs, and there is no sixth one of the same order in this model.
2. *(7.3)*: random symmetric A, B and non-symmetric 𝖦: residual 4·10⁻¹⁵. *Lemma 5.2 (b)*: finite differences, residual 7·10⁻¹⁰.
3. *Phase list*: a search over all signs and all k_x reproduces the list of the text and finds (3,6,−2) as the only resonance.
4. *Lemma 7.2*: `tables.py`, `tables.out`; *corrections 49 to 51*: `newentries.py`, `newentries.out`; *imports from Sections 2.5 and 3*: `imports.py`, `imports.out`. These programs check exponents, not estimates.

## 8. Points 9 to 11 of the list of critical places in v2

* *Point 9 (powers of n₁).* Verified for every entry and every use. The gains needed are n₁^{-1/2} against M^{c/2+Cc₅}; the margins are in Section 5.
* *Point 10 (forgotten terms).* I found none: the resonance is unique, all pairs of blocks are covered, processes in two steps are ≤ M^{-1/2+c+Cc₅}𝖧, and the numerical test shows no other term.
* *Point 11 (jumps of ΔZ_𝖫).* Correct, with the addition F3.

*v1 and v2.* In Section 7, v2 repairs one omission of v1. The second bound of (7.7) needs ‖ZF‖_{L²} ≲ M^{-1/2}‖F‖_X; with the sup norms of ẽ_𝗌, ẽ_𝖫 alone one gets only M^{-1/2+c₅}, which is larger than aM^{c₅} by the factor M^{c/2}. The added sentence is correct (it is (2.2) with (3.8)). I had not noted this omission in my pass on v1; I confirmed it after v2 had named it. All other findings F1 to F10 hold for v1 and v2 alike.

## 9. What I derived outside of Section 7, and what I only read

*Derived, because Section 7 uses it directly:* (2.2), Lemma 2.1 and (2.4), (h1) to (h3), the exponents of the weights in Lemma 2.3, (3.5), (3.11), Lemma 5.2 (b), and (5.4), (5.5) as equations for ẽ and ΔZ.

*Checked line by line in one additional pass at the end, given (T1) to (T3) and (3.1) to (3.4):* Lemma 2.6; Lemmas 3.1, 3.2 and 3.3 with all steps; the selection of Q with (d1) to (d4); (3.8), (3.9), (3.10), (3.12). I found no error. One imprecision without consequences: in the proof of Lemma 3.1 the classes (1) and (2) are meant for transfers ≤ cM_−; larger ones belong to (3) and (4). (3.12) on the circle needs L ≥ M, as the author's no. 64 says.

*Only read, taken as true:* the typical set (Lemmas 1.1 to 1.3), Lemma 2.5, (3.1) to (3.4) and the lower bound of 𝔼|u_n|² (both from [C]), Lemma 3.4, the choice of Λ₆, (d5) to (d7), Lemma 3.5 apart from (3.11), Section 4, Section 5 apart from the points above, Section 6 with Lemma 6.2 and part (b) of its proof, and the file [C]. I did not audit Sections 8 to 11.

An error in one of these would not be visible from Section 7. The inputs on which Section 7 depends most strongly are (d3), (d4) and (3.12): without the relative error M^{-c/16} in (d4) the phases could not be identified.

## 10. Files

In `checks/non-degeneracy-5`: `tables.py/.out`, `items2.py`, `items.md`, `sens.md`, `newentries.py/.out`, `imports.py/.out`, `checks.py/.out`, `mainterm.py/.out`.
