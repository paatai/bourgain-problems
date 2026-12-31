*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 2 of `NOTE-NON-DEGENERACY-ODD-POWERS.md` (Sections 5 and 6). The auditor repaired Remark 2.1a (i) in another way than the author. The other findings are local. All findings, also those which are called not in the author's file, are corrected in the published version. The numbers of corrections in this report refer to a list of corrections of the author to version 2, which is not published; its corrections are made in the published version. In Section 4 the auditor checks those of them that touch his part, in Section 5 the places of Section 7 of the note that use it; there he found one more missing step (F13) and repaired it. In Section 8 three critical steps are derived again in other ways. The programs are in `checks/non-degeneracy-4`. For the display on GitHub many simple formulas are written as plain text here. sha256 of the original report: 0454edcfe8b661887b30bc3d0140494d0c9928f03aa64641b3ccbff88f110378.*

# Fourth audit of [N]: Sections 5 and 6

31 December 2026. The report was written by one AI agent; no human has checked it.

## 0. Object, versions, order of the work

**The verdict holds for version 2** of [N] = `NOTE-NON-DEGENERACY-ODD-POWERS.md`: 135795 bytes, sha256
`91aec7c3cca2b3aba980ef0b463a469179927d17dfe35ed26df5c7821e58a15a`.

- Version 1 (131685 bytes, sha256 `5055f58282386b2f419a6a095ec82bc03b865e27f73c07f38af649217aadfbc7`) was read first. Sections 5, 6 and Remark 2.1a are byte-identical in v1 and v2 (own diff). So v2 repairs none of my findings.
- [C] = `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md`, sha256 `df7455f024108def8ff9d642d3507bcb857e73b8b0e436d46b70f9f10182a94c`: taken for granted; I checked how it is quoted in my part.
- **"v2+corr"** means v2 with the author's list of corrections in the state with 109 entries, 89423 bytes, sha256 `a3356ba19e0dcb420e1db9ad34352cc0ea8790c255d25143da346d891ebffc18`. A later state is covered only if the corrections in the table of Section 4 are unchanged and nothing else in Sections 1 to 6 of [N] is changed. I read Sections 2, 5 and 6 once more as a whole with all corrections inserted.

*Independence.* My table of the findings listed F1 to F9 by number and place before I opened the author's list for the first time (only F1 was written out by then; F10 was not in the table). The first state of his list, with 13 entries, already contained F1, F2, F3 and F9. F7, F8 and F5 (a) came into the author's file later. **F11 and F12 were found by the author; I had overlooked them.** Later the author has read this report: his corrections 83, 84, 101, 102 are my texts for F5 (b), F6, F10, F4; 106 and 107 take up remarks of mine, and so, I think, does the last bracket of 69. So for these the author's file is not an independent confirmation. I read no other report.

## 1. Result

**Sections 5 and 6 as a whole: VALID WITH MINOR FIXES. Proposition 6.1 is correct.** I found no gap that stays open.

* One auxiliary statement is wrong as written: Remark 2.1a (i) (it stands in Section 2 and is used only for Lemma 6.2). A weaker true statement is enough. The repair is complete; there are two independent proofs, the author's and mine (F1).
* One small gap in the proof of Lemma 6.2 (c) (F11). The repair is complete.
* All other findings are local. None of them changes an exponent in a statement.
* With the 109 corrections all findings F1 to F12 are repaired, and I have no open point in Sections 5 and 6.
* One remark concerns Section 7.3, which uses Lemma 6.2 (Section 5 of this report). The published version has my text for it.

## 2. Verdicts

| statement | v2 | v2+corr |
|---|---|---|
| (5.1), (5.2), reset of the low modes, (5.5) | VALID | VALID |
| Lemma 5.1 | VALID | VALID |
| 5.2 finite speed, number $`n_B`$ | VALID | VALID |
| 5.3 Taylor polynomials, $`D_0`$, Hilbert-Schmidt norm | VALID | VALID |
| Lemma 5.2 (a), (b) | VALID | VALID |
| (5.4) | VALID WITH MINOR FIXES (F12) | VALID |
| (6.1), (6.2) | VALID | VALID |
| (6.3), edge windows | VALID WITH MINOR FIXES (F7, F9) | VALID |
| Remark 2.1a (i) (Section 2, used only in Section 6) | INVALID as stated, repaired (F1) | VALID |
| Remark 2.1a (ii) | VALID (not needed) | VALID |
| Lemma 6.2 | VALID WITH MINOR FIXES (F1 and F11 are necessary; F2, F3) | VALID |
| (6.5), (6.7) | VALID | VALID |
| (6.6) | VALID WITH MINOR FIXES (F12) | VALID |
| 6.4, the term $`𝖳_1`$ | VALID WITH MINOR FIXES (F4, F5, F10) | VALID |
| 6.5, the term $`𝖳_2`$, cases (A) to (E) | VALID WITH MINOR FIXES (F6, F8, F9) | VALID |
| **Proposition 6.1** | **VALID WITH MINOR FIXES** | **VALID** |
| use of Proposition 6.1 in Section 9 | VALID | VALID |
| **Sections 5 and 6 as a whole** | **VALID WITH MINOR FIXES** | **VALID** |

All verdicts presuppose the inputs from other sections which I list in Section 10 as "only read".

## 3. Findings

### F1. Remark 2.1a (i) is wrong as stated. Main finding. Repaired completely.

*Place.* Section 2.2; used in the sentence after (6.3) and in the proof of Lemma 6.2 (b), "$`H`$ big, one wave of the same type, first alternative", for $`\Lambda_6^{-1}\le j_0\le1`$.

*What is wrong.* The remark says that $`\partial_t^nR`$ is $`(M^{-2c''}\Omega)^n`$ times functions of $`𝔊^*`$. This is true for $`n=1`$ and false for $`n\ge2`$: $`\partial_t^2u_y`$ contains $`P_yD𝒩(u)[\partial_tu]`$ with waves up to the frequency $`\theta`$, so it is bounded only by a power of $`\theta`$; also the number of factors exceeds $`8p`$ for large $`n`$. So the conclusion "the part with time frequencies $`\ge c\Omega`$ is $`\le M^{-B}`$" has no proof. It is also not true: numerically the tail is about $`\Omega^{-1.7}`$ (Section 9). What is needed is only the bound $`C\Omega^{-1}𝖻`$, and this is true.

*How serious.* Without a repair Lemma 6.2 is not proved. The bound $`\Omega^{-1}`$ from (1.1) alone is not enough for $`j_0<\Lambda_6^{-1/2}`$.

*My repair.* Let $`\rho=P_{j_0}R`$, $`R`$ a product of at most $`p-1`$ waves $`u_{y_i}^{(\sigma_i)}`$, all $`y_i\le M^{-c''}\Omega^{1/2}`$, $`\Omega\ge M^{3c''}`$, and let $`𝖻=\min(j_0^{1/2},j_0^{-1/2})`$ be the bound (up to $`𝔩`$) which (T1), (T2) give for $`P_{j_0}G`$, $`G\in𝔊^*`$. For $`|\tau|\le M^{c''}\Omega^{-1}`$ let $`R_{\tau,i}`$ be $`R`$ with $`u_{y_l}`$ replaced by $`S(\tau)u_{y_l}`$ ($`l\ne i`$) and $`u_{y_i}`$ by $`S(\tau)P_{y_i}𝒩(u)`$. Since $`y_l^2|\tau|\le1`$, the multipliers $`S(\tau)P_{y_l}`$ have kernels with bounded $`L^1`$ norms; $`\tau`$ runs through a grid of $`\theta^C`$ points and there are at most $`2p-2\le8p`$ factors. So these functions may be put into $`𝔊^*`$, and $`|P_{j_0}R_{\tau,i}|\lesssim_+𝖻`$. With $`\rho^t(t')=P_{j_0}\prod_i[S(t'-t)u_{y_i}(t)]^{(\sigma_i)}`$ Duhamel's formula gives
```math
\rho(t')-\rho^t(t')=\sum_i\int_t^{t'}(\mp i)\,P_{j_0}R_{t'-t'',i}(t'')\,1_{[0,T]}(t'')\,dt''.
```
$`\rho^t`$ has only time frequencies $`\le\sum y_i^2+C\le\frac c4\Omega`$, so a smooth low-pass filter $`\varphi_\Omega`$ (symbol $`1`$ up to $`\frac c2\Omega`$) reproduces it exactly. Hence $`\rho_>=\rho-\varphi_\Omega*\rho`$ satisfies $`|\rho_>|\lesssim_+\Omega^{-1}𝖻+M^{-B}`$, and $`\rho_<=\varphi_\Omega*\rho`$ is $`\lesssim_+𝖻`$ with time frequencies $`\le c\Omega`$. Lemma 2.1 (its proof) applies to $`\rho_<`$, and $`\rho_>`$ is estimated trivially: together $`(\Omega^{-1/2}+\Omega^{-1})𝖻`$ times the other factors. This is what Lemma 6.2 uses. If one wave is $`\ge M^{-c''}\Omega^{1/2}`$ and $`j_0\le1`$, there is a second one of comparable size, and we are in the second alternative of (6.3) with a loss $`M^{Cc''}`$. For $`j_0\ge1`$ Lemma 2.1 with the plain amplitudes is enough.

*The author's repair* (corrections 1 to 4) is different: only the free part of $`\partial_t`$ is iterated, the nonlinear part is used once. I checked it line by line: it is right, and the repair is complete.

*Side remark on Section 0, item 1 of v2* ("Proposition 6.1 would fail"): too pessimistic. The bounds (T2), (T3) themselves are needed, but for Proposition 6.1 their combination with the gain is not. With (1.1) alone the block $`\kappa\sim\Lambda_6`$ of s becomes $`\Lambda_6^{-4/3}`$ instead of $`\Lambda_6^{-3/2}`$, the lower blocks keep $`\Lambda_6^{-3/2}`$, and $`𝖳_1`$ is still $`\lesssim_+\Lambda_6^{-3/2}M^{Cc_5}`$ if (2.2) is used for the blocks $`\kappa\sim\Lambda_6`$ (`weak62.py`). Lemma 6.2 as stated would be lost, and in the proof of Lemma 7.3 the $`𝖿_k`$-terms with s would only be $`\lesssim_+M^{-\frac53+\frac23c_1}`$ (more than the stated $`M^{-7/4}`$, but still less than $`𝖧`$). I did not follow this hypothetical case through the rest of Section 7. Correction 107 takes the remark up.

*With the corrections:* repaired (nos. 1 to 4).

### F2. Lemma 6.2, "In particular": the region is too large.

*What is wrong.* The weight in $`\|\cdot\|_{\rm loc}`$ is of the size $`(|x-x_Q|/\Lambda_6M^{3c''})^{-B}`$ and falls to $`M^{-100}`$. So for $`\Lambda_6M^{3c''}\ll R\le\frac14\Lambda`$ the bounds without a weight do not follow from $`\|s\|_{\rm loc}\lesssim_+\Lambda_6^{-3/2}`$.

*How serious.* Harmless. In 6.4, 6.5 and Section 7 all other factors live in $`|x-x_Q|\le\Lambda_6M^{Cc''}`$.

*Repair.* Correction 42 (region $`R\le\Lambda_6M^{Cc''}`$) is right and enough. The original statement is also true: replace the centre $`x_Q`$ of the weight by any $`x_Q'`$ with $`|x_Q'-x_Q|\le\frac14\Lambda`$; the proof of the lemma, with F11, does not change. *Small remark:* with correction 42 the loss is $`M^{C'c''}`$ with $`C'\sim100C/c_1`$, while v2 defines $`\lesssim_+`$ with constants which depend only on $`p`$. This is harmless because $`c''`$ is chosen after $`c_1`$; correction 106 says so now.

### F3. Lemma 6.2 (b), "the phase is ≥ cΛ<sub>6</sub><sup>2</sup> or there is a third big wave".

The third wave is only known to be $`\ge c\Lambda_6`$ with a constant $`c<c_6`$, so it need not be "big" in the sense of the definition. Its amplitude is still $`\lesssim_+\Lambda_6^{-1/2}`$. Harmless. Correction 43 repairs it; the identity $`N_1^2+N_2^2-N_3^2=-2N_1N_2-2(N_1+N_2)r-r^2`$ and the lower bound are right.

### F4. 6.4, terms with several factors s: "much smaller" is not shown.

The quoted product $`\Lambda_6^{-1/2}\|s\|_{L^4}\|\zeta\|_{L^4}\|Z'\|_{L^2}`$ is only $`\lesssim_+\Lambda_6^{-3/2}`$, because $`\|s_\kappa\|_{L^4}`$ is $`\Lambda_6^{-1}`$ for $`\kappa\sim\Lambda_6`$. This is enough for the proof. The claim is true with another grouping: for $`\mu=M`$, $`\sup|s|\,\|s\|_{L^2}\|Z'\zeta\|_{L^2}\lesssim_+M^{\frac12}\Lambda_6^{-2}=M^{-\frac72+4c_1}`$; for $`\mu\ge M_+`$, $`(\sup|s|)^2M^{-1+3c_5}\lesssim_+\Lambda_6^{-\frac32}M^{-c_1+3c_5}`$ by (6.7). Repaired by correction 102 (my text).

### F5. 6.4 (1), blocks s<sub>κ</sub> of high frequency.

(a) $`\mu=M`$, $`\kappa\ge M_+`$, and s<sub>κ</sub> is balanced only by $`Z'_k`$, $`k\ge c\kappa`$: then $`\|s_\kappa\|_{L^2}\|Z'\zeta\|_{L^2}`$ with $`\|Z'\zeta\|_{L^2}\lesssim_+1`$ gives $`M^{\frac12}\Lambda_6^{-\frac32}`$, too large by $`M^{1/2}`$. The factor $`Z'_k`$ has to be used. Correction 69 does this with (2.2), and with $`L^4\cdot L^4`$ for $`\kappa\le16M_+`$, where (2.2) can not be used. It is right.

(b) $`\mu\ge M_+`$: $`\|s\|_{L^4}\lesssim_+\mu^{\frac12}\Lambda_6^{-\frac32}`$ on the ball of radius $`\bar R_\mu`$ does not follow from Lemma 6.2 for the blocks $`\kappa\gg\mu`$. *Repair:* there is another factor (a wave of $`w`$ or $`Z'_k`$) with a frequency $`\ge c\kappa`$, which gives $`\kappa^{-1/2}`$; with $`\sup|s_\kappa|\lesssim_+\kappa\Lambda_6^{-3/2}`$ and (6.7) the integral is $`\lesssim_+\kappa^{\frac12}\Lambda_6^{-\frac32}M^{-1+3c_5}\lesssim_+\Lambda_6^{-\frac32}M^{-c_1+3c_5}`$. Complete. Repaired by correction 83 (my text).

### F6. 6.5 (E), j<sub>\*</sub> ≤ j<sub>0</sub> ≤ M<sub>−</sub> / 10, second alternative of (6.3).

The factor $`M^{-\frac12+c_5}`$ (a wave which balances $`\zeta_\lambda`$) and the factor $`(j_0\Lambda_6)^{-1/2}`$ (two waves $`\ge c_8(j_0\Lambda_6)^{1/2}`$) may come from the same waves, so they can not both be used. Without the first one the bound is $`\Lambda_6^{-1}(j_0\Lambda_6)^{-\frac12}\le M^{-3+\frac32c_1}`$, which is enough. Harmless. Repaired by correction 84 (my text).

### F7. (6.3), last sentence.

"If both big factors are not conjugated and all the others are small, the phase is ≥ cΛ<sub>6</sub><sup>2</sup>" needs that one of the two is of the size $`\Lambda_6`$ and not only $`\ge c_6\Lambda_6`$ (or that the others are much smaller than $`c_6\Lambda_6`$). In every product of (6.2) one of the two is $`\ge\Lambda_6`$, so the use is right. Repaired by correction 67.

### F8. 6.5, the gain of Lemma 2.1 for products with the slaved part ζ<sub>L</sub>.

ζ<sub>L</sub> jumps at the times $`𝗍_j`$ and is not in $`X`$, so Lemma 2.1 can not be quoted. The gain is really used in (E), j<sub>\*</sub> ≤ j<sub>0</sub> ≤ M<sub>−</sub> / 10. *Repair:* for $`\Omega\ge n_1^7`$ the high modulations of ζ<sub>L</sub> are $`\lesssim_+\Omega^{-\frac12}`$ times $`\|𝖮A^\flat_{\bar{𝗎}}\zeta\|_{L^2}`$. Correction 45 does this without a loss. I derived its formula: the sum of the squares of the jumps is $`\le Cn_1^{-6}\|𝖮H\|^2`$, and the kernels $`\kappa_\Omega(\cdot-𝗍_j)`$ are almost orthogonal for $`\Omega\ge n_1^7`$. It is right.

### F9. (3.7), (d6): "for all w ≥ 1".

False for $`w`$ near or above $`\Lambda_6`$, because the window then contains low modes. In 6.5 (C), (E) only frequencies $`\ge c_6\Lambda_6`$ are needed, and for $`w\ge c\Lambda_6`$ (3.8) gives the same bound. Harmless. Repaired by corrections 29, 32 and 41.

### F10. Cosmetic.

$`P^\flat`$ stands once too often in the definition of $`𝖳_1`$ (it is already contained in $`𝒩_0^\flat`$). In (6.2) a term $`s'h^{(\pm)}`$ does not occur, only $`s'|h|^2`$, $`s'h^2`$ and higher ones; the text allows more than there is. The first point is repaired by correction 101.

### F11. Lemma 6.2 (c). Found by the author; I had overlooked it. Repaired completely.

*What is wrong.* In the terms with at least two factors s the text uses $`|s_\lambda|\lesssim_+\Lambda_6^{-1/2}`$. This follows from $`\|s\|_{\rm loc}\le M^{Cc''}\Lambda_6^{-3/2}`$ only where the weight is not small, but these terms have to be estimated for all $`|x-x_Q|\le\frac12\Lambda`$.

*Repair* (correction 44; I derived it). For $`|x-x_Q|\le\Lambda_6M^{3c''}`$ the weight is $`\ge2^{-B}`$. Farther away $`v=O(M^{-B'})`$ by 5.2, so $`s=P^\flat(u'-u_*)+O(M^{-B'})`$ is a difference of two typical functions. The low parts differ by at most $`n_1^{-3}`$ ((4.3), (2.6)), the parts with frequencies $`\ge n_1`$ are $`\lesssim_+n_1^{-1/2}`$ by (T1); so $`|s|\lesssim_+n_1^{-1/2}`$ there. One factor s is estimated in $`L^2`$ by Lemma 2.5, the others by their sup norms; the sum is $`\lesssim_+n_1^{-\frac12}\|s\|_{\rm loc}`$, and $`n_1^{-1/2}M^{Cc''}\ll1`$ since $`c''\ll b`$. The continuity argument then closes.

### F12. Two sentences which say more than is proved. Found by the author; I had not noted them.

(i) (5.4) is stated for all frequencies. Waves with very high frequencies reach $`|x-x_Q|\le\Lambda`$ from far away, and there (d7) bounds $`r'`$ only by $`M^{-500}`$ times a power of $`|x-x_Q|/M`$; $`\theta`$ is not bounded by a power of $`M`$. So the error $`O(M^{-30})`$ is proved only for frequencies $`\le M^C`$. Only frequencies $`\le M^3`$ are used. Correction 66.

(ii) In (6.6) the sign $`\lambda\ll\mu`$ is not explained. The bound is proved for $`\lambda\le8^{-4}\mu`$, but not for $`\lambda=8^{-1}\mu,8^{-2}\mu,8^{-3}\mu`$, because $`m`$ steps between neighbouring blocks cost only $`\mu^{-m/4}`$. In 6.4 and 6.5 the blocks in between are treated like $`\lambda\sim\mu`$, so nothing changes. Correction 68.

Both are harmless.

## 4. The author's corrections which touch my part

The author had asked for a verdict on 1 to 4 and 40 to 45, and had pointed to 66 to 69. The table covers these and all others which touch my part or the statements of Section 7 in Section 5 below.

| no. | content | verdict |
|---|---|---|
| 1 | Remark 2.1a (i), new proof | right; repairs F1. $`\chi(\lvert D_t\rvert>c\Omega)\partial_t^{-l}`$ has an $`L^1`$ kernel of norm $`C_l\Omega^{-l}`$, the telescoping is right, and $`n=n(c'')`$ is enough because $`\Omega\le CM^4`$; $`P_y𝒩(u)`$ is allowed in $`𝔊^*`$ (multipliers on partial products) |
| 2, 3 | (T2) for $`S(s)`$-shifted factors | right; $`S(s)`$ is unitary, commutes with $`𝒞`$, and (1.5) of [C] holds for all linear functionals. All factors have the same s, which is what the extension to $`t\notin[0,T]`$ needs. (Cosmetic: in 6.2 (b) "the last part of (T2)" now has to read "the second part of (T2)", since correction 2 adds a clause at the end) |
| 4 | use in Lemma 6.2 (b) | right: $`\Omega^{-1/2}𝖻\lesssim_+\Lambda_6^{-1/2}`$ and $`\Omega^{-1}𝖻\le\Lambda_6^{-1/2}`$ for $`j_0\ge\Lambda_6^{-1}`$; the remark on $`j_0<\Lambda_6^{-1/2}`$ is right, too |
| 5, 7, 8, 12, 13, 14 | interval projections; range of s and $`t`$; waves on $`ℝ`$ | right as far as Sections 5, 6 use them ($`L\le\theta^C`$ gives the crude bound for all $`t`$) |
| 15 | mean of $`V^\flat(P^\flat u)`$ differs from $`V_0`$ by $`\le C\Lambda_6^{-1/2}`$ | right; enough in Lemma 6.2 (b) for $`j_0\le\Lambda_6^{-1}`$ |
| 29, 32, 41 | (3.7) for $`w\le\frac34\Lambda_6`$, (d6) for $`w\le\frac12\Lambda_6`$ (smooth), (3.8) for longer windows | right; repair F9. The interval $`\frac14M^{2-2c_1}\le\lvert k\rvert\le8M^{2-2c_1}`$ for the maximal function is large enough |
| 33, 82 | (3.8) for $`R\le M^4`$; factor $`k^{\kappa_0}`$ in (3.9) | right; only $`R\le\Lambda_6M^{Cc''}`$ and $`k\le M^3`$ are used |
| 40 | a third factor $`\ge c\Lambda_6`$ | right |
| 42 | region in Lemma 6.2 | right; repairs F2 (small remark there) |
| 43 | phase with three big factors | right; repairs F3 |
| 44 | terms with two factors s | right; repairs F11 |
| 45 | high modulations of ζ<sub>L</sub> | right; repairs F8 |
| 66 | (5.4) for frequencies $`\le M^3`$ | right; only such frequencies are used |
| 67 | both big factors (un)conjugated | right; repairs F7 |
| 68 | $`\lambda\ll\mu`$ means $`\lambda\le8^{-4}\mu`$ | right, and this reading is needed: $`m`$ steps between neighbouring blocks cost $`\mu^{-m/4}`$, so $`(\lambda\mu)^{-1/2}`$ is not proved for $`\lambda=8^{-1}\mu,8^{-2}\mu,8^{-3}\mu`$ |
| 69 | 6.4 (1), s<sub>κ</sub> with $`Z'_k`$ | right; repairs F5 (a) |
| 76, 77 | Lemma 2.1 for free waves with the weight $`(1+\lvert t\rvert)^{-1}`$ | right; in Lemma 6.2 (b) the slaved part $`s_L`$ needs only $`F=\chi_{4R}`$, and $`\int\lvert F\rvert\lvert H\rvert dx\le CR^{1/2}\lVert H\rVert_{L^2}`$ for all $`t`$ |
| 83, 84, 101, 102 | my texts for F5 (b), F6, F10, F4 | taken over correctly |
| 91, 94, 95 | Section 7: parts which are not localised, the bound of $`d`$, functions built with $`\bar w`$ | right; see Section 5 |
| 104 | Section 9, from $`𝖥`$ to its Taylor polynomial | right: 5.3 gives $`\delta M^{-1}\cdot M^{-10}`$ |
| 106, 107 | constants in $`\lesssim_+`$ which depend on $`c_1`$; Section 0, item 1 | right (my remarks in F2 and F1) |
| 108 | (T4) and Lemma 1.1 (c) are not used | right: after Section 1 of [N] the sign (T4) occurs only in Section 10, item 1, in a list of statements of [C] |

The other 71 corrections belong to other parts. I read them and saw no conflict with Sections 5 and 6; I give no verdict on them.

## 5. Where Section 7 uses Lemma 6.2 (outside of my part)

Section 7 takes these bounds from Lemma 6.2 and its proof, so I checked them.

* $`\|\chi_R\tilde e_\Phi\|_X\lesssim_+R^{\frac12}\Lambda_6^{-\frac32}`$ for $`R\ge R_\lambda`$: right; this is part (b) of the proof for both truths.
* $`\|\chi_R𝖦^*r_\Phi\|_X\lesssim_+(R/M)^{\frac12}\Lambda_6^{-1}`$: right. $`H`$ not big: two other big factors give $`\Lambda_6^{-1}`$. $`H`$ big and one factor of the other type: the gain is $`\Lambda_6^{-1}`$. $`H`$ big and one factor of the same type: $`(1+j_0)^{\frac12}\Lambda_6^{-1}`$ from the edge window, $`(1+j_0)^{-\frac12}`$ from the factor with the frequency $`\ge cj_0`$.
* The resolvents for the parts which are not localised near $`x_Q`$ (correction 91) and the bound of $`d`$ (94): right. The text of v2 needs this addition. The loss $`(R_\lambda/R)^{\frac12}\le(\lambda/M)^{\frac12}`$ against the cost $`(\lambda\lambda')^{-\frac12}`$ leaves $`(M\lambda')^{-\frac12}`$; steps between neighbouring blocks lose nothing.
* The rows of Lemma 7.2 with $`\bar w=w^{(\nu)}-s`$ (95): right.

**F13 (Section 7.3, harmless; not in this state of the author's list).** The proof of Lemma 7.3 uses $`\|\chi_RsZ\|_{L^2}\le\|\chi_{2R}s\|_{L^4}\|\chi_{2R}Z\|_{L^4}`$ and the bound of Lemma 6.2 for the first factor. This bound holds only for $`R\ge R_\kappa`$, so the blocks s<sub>κ</sub> with $`\kappa\gg R`$ are missing. With $`\sup|s_\kappa|\lesssim_+\kappa\Lambda_6^{-\frac32}`$ alone the terms with s would only be $`\lesssim_+M^{-\frac32+2c_1}`$, which is not enough. *Repair (complete):* for $`\kappa\gg R`$ there is a second factor with a frequency $`\ge c\kappa`$. If it is $`Z_k`$, the $`L^4`$ norms on the ball of radius $`R_\kappa`$ give $`\|s_\kappa Z_k\|_{L^2}\lesssim_+\kappa^{\frac12}\Lambda_6^{-\frac32}M^{-\frac12}\lesssim_+\Lambda_6^{-1}M^{-\frac12}`$; if it is a wave of $`u`$, its amplitude and (2.2) give at most $`\Lambda_6^{-\frac32}(R/M)^{\frac12}+\Lambda_6^{-1}M^{-\frac12}`$. Both are not larger than the bound $`R^{\frac12}\Lambda_6^{-\frac32}(R/M)^{\frac12}`$ which the text uses, since $`\Lambda_6^{1/2}\le M\le R`$. The published version has my text; exponents in `use73.py`.

## 6. Single points

**(a) Reset, (5.2), Lemma 5.1.**
*Reset.* For two truths of one cell $`u'-u_*=S(t)e+𝖦[𝒩(u')-𝒩(u_*)]+1_{[𝗍_j,𝗍_{j+1})}S(t-𝗍_j)𝖮(u'-u_*)(𝗍_j)`$ is an exact identity, up to the low part of $`S(t)e`$, which is $`O(M^{-B})`$. By (4.3) the last term is $`O(M^{-200})`$ on $`|x-x_Q|\le\Lambda`$. So the model may set it to zero; this uses only that both truths are in the same cell.
*Contraction.* Every nonlinear term has at least one factor $`r_B`$ in addition to the linear one; the others are $`\le M^{2c_3}`$. The factor is $`M^{-\frac12+2c_3}M^{2c_3(p-2)}=M^{-\frac12+2c_3(p-1)}\le M^{-\frac12+\frac1{50}}`$, since $`c_3=1/(100p)`$. The weight $`h`$ costs $`(kM)^{-1/2}`$ for $`k\le M\le k'`$, $`k^{-1}`$ for $`k\ge M`$, $`k^{-1/4}`$ for $`k'\sim k`$; the low modes give $`n_1^{-1}`$ or better. This gives the operator norm $`\le n_1^{-1/5}`$.
*Complexification.* Independent pairs $`(v,v^\natural)`$ are allowed, because all estimates are multilinear and are estimates of absolute values.

**(b) Finite speed.** $`n_B=C(B)/b`$ does not depend on $`M`$, because every application of $`𝖦A^\flat`$ gains $`n_1^{-1/5}=M^{-b/5}`$. The $`n`$-th term lives in $`|x-x_Q|\le Cn\Lambda_6M^{c''}`$. The low modes are no problem: they are propagated only for times $`\le n_1^{-6}`$ with a speed $`\le4n_1`$.

**(c) Cauchy estimates.** The points $`e`$ used later have $`\|e\|\le\delta=M^{-\frac12+c_3}`$, inside of the ball $`M^{-\frac12+\frac32c_3}`$, and the radius of analyticity is $`r_B=M^{-\frac12+2c_3}`$. So the remainder of degree $`D_0`$ is $`\le M^{C-c_3D_0/2}`$, and $`D_0\ge2(C+12)/c_3`$ depends only on $`p`$ and $`c_3`$. The Hilbert-Schmidt norm has at most $`M^C`$ entries.

**(d) Lemma 5.2.** Both identities are right with all signs. The jump is $`\zeta(𝗍_j^-)-\zeta(𝗍_j^+)=𝖮h_j`$; the term $`j=J_1`$ vanishes because $`Z'(T)=0`$; $`\langle iZ'(0),\psi\rangle`$ is $`O(M^{-40})`$ by (d7); replacing $`𝖮Z'(𝗍_j)`$ by $`z_{*,j}`$ costs $`M^{-200+C}`$. A finite-dimensional model with jumps, $`Z'(0)\ne0`$ and $`r'\ne0`$ confirms the signs.

**(e) The number $`s'`$.** Yes, exactly in the order that is needed. $`s'\Delta F_\theta=2s'V_\theta`$, and the second order term is $`\frac12V_\theta|h|^2+\mathrm{Re}(h^2\partial^2F_\theta)`$; with the $`V_0`$ terms this gives $`\frac12(|h|^2-4s')(V_\theta-V_0)`$ up to a constant, and $`𝔼|h|^2=4s'`$ exactly. $`𝔼h^2=0`$, so the term with $`\partial^2F`$ needs no correction. Differentiation in $`w`$ does not change this, because $`s'`$ is a number. The remainders contain $`s'^2`$, or $`s'`$ and at least one more big factor, and count as three big factors. Checked symbolically for $`p=5,7`$.

**(f) (6.3), edges, Lemma 6.2.** (6.3) is right (own proof; also tested with integers of size $`10^{40}`$). The edge windows are right with F9. All products of the source are in the table in Section 7. The sum over the paths and the continuity argument are right with F11: the high part of s is continuous in time because $`S(-t)s_{\rm hi}`$ is Lipschitz, and at $`𝗍_j`$ the low part jumps to $`O(M^{-100})`$.

**(g) 6.3 to 6.5.** The cases are exhaustive: there are 11 types with exactly two big factors (Section 7). The pair $`h,Z'_h`$ with one conjugation occurs only as $`2\mathrm{Re}(\bar hZ'_h)\cdot\frac12D_\zeta V_\theta(w)`$. In $`\mathrm{Re}(h^2\partial^2F_\theta)`$ it occurs as $`hZ'_h`$ without conjugation; this is non-resonant (phase ≥ cΛ<sub>6</sub><sup>2</sup>). Lemma 3.4 and the number $`s'`$ are both really needed: without one of them the bound would be $`M^{-\frac52+2c_1+c_5}`$.

**(h) Use in Section 9.** Right. $`𝖯_\psi`$ is real linear in $`\psi`$, so $`|𝖥(g)|=\sup_{|c|=1}|𝖯_{\sum c_l\psi_l}(e)|\le CM^{-3+4c_1}`$ with $`\|\sum c_l\psi_l\|\le C|c|`$ (almost orthogonality of the $`\phi_k`$). There is no loss from the number of the $`\psi_l`$.

## 7. Products and exponents

$`Z'=Z'_l+Z'_h`$, $`\zeta=\zeta_l+\zeta_h`$ (parts in $`P^\flat`$ and in $`\Pi-P^\flat`$). Second derivatives of (6.2) with possibly only two big factors:

1. $`D^3F_\theta(w)[h,Z'_l,\zeta_l]`$: (D) with a big $`w`$, (E) with $`Z'_l`$, (B) with $`\zeta_l`$.
2. $`\mathrm{Re}\{[(V_\theta-V_0)Z'_h+2\bar\partial^2F_\theta\,\overline{Z'_h}]\,\bar\zeta_l\}`$ (differentiated in $`w`$ in the direction $`\zeta_l`$): (E) with $`w`$, (C) with $`\zeta_l`$.
3. The same with $`Z'`$ and $`\zeta`$ exchanged: (B), (C).
4. $`\frac12(|h|^2-4s')D^2V_\theta(w)[Z'_l,\zeta_l]`$: (D).
5. $`\mathrm{Re}(\bar hZ'_h)D_{\zeta_l}V_\theta(w)`$: (E), Lemma 3.4.
6. $`\mathrm{Re}(\bar h\zeta_h)D_{Z'_l}V_\theta(w)`$: (B), both in the window.
7. $`\mathrm{Re}(Z'_h\bar\zeta_h)(V_\theta-V_0)`$: (C).
8. $`\mathrm{Re}(h^2D^2(\partial^2F_\theta)[Z'_l,\zeta_l])`$: (D), same type.
9. $`2\mathrm{Re}(hZ'_hD_{\zeta_l}\partial^2F_\theta)`$: (E), not conjugated to each other.
10. $`2\mathrm{Re}(h\zeta_hD_{Z'_l}\partial^2F_\theta)`$: (B), different type.
11. $`2\mathrm{Re}(Z'_h\zeta_h\partial^2F_\theta)`$: (C), different type.

Everything else has at least three big factors: (A).

**Lemma 6.2 (b)**, target $`\Lambda_6^{-3/2}`$:

| product | bound |
|---|---|
| three big factors | $`\Lambda_6^{-3/2}`$ |
| two waves, both (un)conjugated | $`\Lambda_6^{-2}`$ |
| $`h\bar w_l`$, difference $`j_0`$ | $`j_0^{3/4}\Lambda_6^{-9/4}\le\Lambda_6^{-3/2}`$ |
| $`\lvert h\rvert^2-4s'`$ | $`j_0^{1/4}\Lambda_6^{-7/4}\le\Lambda_6^{-3/2}`$ |
| $`H`$ big, two waves | $`\Lambda_6^{-2}`$ |
| $`H`$ big, one wave of the other type | $`\Lambda_6^{-3/2}`$ |
| $`H`$ big, one wave of the same type | $`\Lambda_6^{-3/2}`$ in all three cases |

**$`𝖳_1`$:** exponent of $`M`$: $`-3+3c_1+Cc_5`$ for $`\mu=M`$; not larger for $`\mu\ge M_+`$.

**$`𝖳_2`$**, to be compared with $`-3+3c_1+Cc_5`$:

| case | exponent of $`M`$ |
|---|---|
| (A) $`uuu`$, $`uuZ'`$ | $`-3+3c_1`$ |
| (A) $`uu\zeta`$, $`uZ'\zeta`$ | $`-3+2c_1+3c_5`$ |
| (B), (C) different type | $`-4+3c_1+3c_5`$ |
| (B), (C) same type | $`-3+2c_1+3c_5`$ |
| (D) both (un)conjugated | $`-4+4c_1`$ |
| (D) $`\mu\ge M_+`$ | $`-3+2c_1+3c_5`$ |
| (D) $`\mu=M`$, $`j_0\le M_-/10`$ | $`-3+3c_1+Cc_5`$ (worst) |
| (D) $`\mu=M`$, $`j_0\ge M_-/10`$ | $`-4+4c_1`$ |
| (E) not conjugated to each other | $`-4+4c_1`$ ($`\mu=M`$), $`-3+2c_1+3c_5`$ ($`\mu\ge M_+`$) |
| (E) edge pairs | $`\max(-3+2c_1+3c_5,\,-\frac72+4c_1+Cc_5)`$ |
| (E) $`h,Z'_h`$, $`\mu\ge M_+`$ | $`-3+2c_1+3c_5`$ |
| (E) $`h,Z'_h`$, $`\le j_*`$ | $`-3+3c_1+c_5`$ (worst) |
| (E) $`h,Z'_h`$, $`[j_*,M_-/10]`$, first / second alternative | $`-\frac72+\frac32c_1+c_5`$ / $`-3+\frac32c_1`$ |
| (E) $`h,Z'_h`$, $`\ge M_-/10`$ | $`-\frac72+3c_1`$ |

Frequencies $`\ge M^3`$ of the pair are trivial ($`M^{-3+6\kappa_0}`$). The room to $`-3+4c_1`$ is $`M^{c_1-Cc_5-Cc''}`$.

*A point which I checked separately:* in (D), (E) the gain is used for $`Z'_k`$ with $`k\gg M`$ on the small ball $`\bar R_M\ll\Lambda_6`$, where the $`X`$ bound in (3.8) is not available. It is right with (3.9), which holds for all $`R\ge M`$ if $`\Omega\ge kM^{c''}/R`$; here $`\Omega\ge cM^{2+c_1}`$ for $`k\le M^3`$.

## 8. Second derivations of the most critical steps

1. **(5.3) without integration by parts in time.** By (5.4), $`𝖲z'=(1-𝖦^*A)Z'-𝖦^*(A_{u'}-A)Z'`$ with $`A=A^\flat_{\bar{𝗎}}`$. Insert this in (5.2) and use $`\zeta=S\psi+𝖦A\zeta`$. This gives $`𝖯_\psi=\langle\!\langle(A_{u'}-A)Z',\zeta\rangle\!\rangle-\langle\!\langle A_{u'}Z',S\psi\rangle\!\rangle`$, and the last term is $`O(M^{-30})`$ because $`\langle\!\langle A_{u'}Z'+r',S\psi\rangle\!\rangle=-\langle iZ'(0),\psi\rangle`$.
2. **Lemma 6.2 by the variance of the first Picard iterate** for Gaussian free waves, per unit length (heuristic for the full problem, exact for the iterate): edge term with a smooth $`P^\flat`$: $`\Lambda_6^{-3}`$; pair $`|h|^2-4s'`$: $`\Lambda_6^{-4}`$; three big factors: $`\Lambda_6^{-5}`$ up to a logarithm; without $`s'`$: $`\Lambda_6^{-2}`$. So $`s\sim\Lambda_6^{-3/2}`$: the exponent of Lemma 6.2 is right and can not be improved, and without $`s'`$ it would be $`\Lambda_6^{-1}`$.
3. **Case (E) and Lemma 3.4, semiclassically** (heuristic). $`2\mathrm{Re}(\bar hZ_h)`$ is the derivative of the density $`|h|^2`$ in the direction $`Z`$. A slow real potential changes the phase of fast waves, not their density, up to a displacement of the rays of the size $`T^2j'|v_1'|`$. This gives $`\Lambda_6^{-1}M^{-1+4c_1}`$ for the slow part of the potential, $`\Lambda_6^{-1}(\Lambda_6m')^{-1/2}`$ for the fast part, and $`\Lambda_6^{-1}M^{-\frac12+c_1}`$ for the replacement of $`h`$ by a free wave; the last one is the bound in (d5).

## 9. Numerical and symbolic checks (evidence, not proof)

* `sym62.py` (exact, $`p=5,7`$): (6.2) and the list of 11 types; all other monomials have at least three big factors.
* `toy52.py`: Lemma 5.2 (a) to $`6\cdot10^{-13}`$; (b) against finite differences to $`3\cdot10^{-8}`$.
* `chk63.py`: (6.3) with integers of size $`10^{40}`$; the smallest quotient phase/(c<sub>6</sub>j<sub>0</sub>Λ<sub>6</sub>) is $`2.0`$.
* `expo.py`, `weights.py`, `paths66.py`: exponents, weight inequalities, path sums in (6.6).
* `tail21a.py`: the part of the waves $`|k|\le2`$ with time frequencies $`\sim\Omega`$ is about $`\Omega^{-1.7}`$ up to $`\Omega\sim\theta^2`$ ($`\theta=64,128`$): F1.
* `nls62.py`, `edge62.py`, `edgepred.py` (quintic equation, Gibbs data): the size of s falls like $`\Lambda^{-1.7}`$ to $`\Lambda^{-1.9}`$ with $`s'`$ and like $`\Lambda^{-1.0}`$ to $`\Lambda^{-1.1}`$ without it ($`\Lambda=8,\dots,64`$). The edge part agrees with a prediction without free parameters ($`T=0.1`$: predicted 7.5e-3, 2.7e-3, 7.9e-4, 2.3e-4; measured 7.8e-3, 3.1e-3, 9.0e-4, 2.2e-4).
* `pair34.py`: the cancellation in Lemma 3.4: the quotient of the low frequencies of $`2\mathrm{Re}(\bar hZ_h)`$ and $`2\mathrm{Im}(\bar hZ_h)`$ is .111, .065, .030, .009 for $`\Lambda=8,16,32,64`$.
* `use73.py`, `weak62.py`: exponents for F13 and for the side remark in F1.

The frequencies are small; these runs test signs, cancellations and exponents, not the theorem.

## 10. What I derived and what I only read

*Derived by me:* everything in Sections 5 and 6 (F11 and F12 only after the author's hint); Remark 2.1a and its repair; Lemma 2.1, (2.4), Lemma 2.2, the weights of Lemma 2.3, (2.11), (3.8), (3.9), Lemma 3.4, the choice of the block in 3.5, (3.7) in the form of F9; the use of Proposition 6.1 in Section 9; the bounds in Section 5; the corrections in the table of Section 4 (5, 7, 8, 12, 13, 14 only as far as Sections 5 and 6 use them).

*Only read or checked quickly:* (T1) to (T5) with Lemmas 1.1 to 1.3 (I checked the main steps of (T2), (T3)); Lemmas 3.1 to 3.3, 3.5; Section 4 (I used (4.2), (4.3) as stated); Section 7 apart from the places in Section 5; Sections 8 and 10; the other corrections. [C] was taken for granted.

## 11. Files

The programs and their logs are in `checks/non-degeneracy-4`.
