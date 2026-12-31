*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 2 of `NOTE-NON-DEGENERACY-ODD-POWERS.md` (Section 3). The auditor found no gap, and no error in an exponent or a sign that affects a later use. The fifteen places which he lists are corrected in the published version, also those which are marked as open here. The correction numbers refer to a list of corrections of the author to version 2, which is not published. In Section 4 the two critical lemmas are derived again in other ways. The numbers in Section 7 come from programs that are not published. Numbers of lines refer to the audited version, in which the note was one file; there Sections 0 to 11 began at the lines 10, 58, 111, 196, 280, 315, 353, 420, 518, 547, 568, 585. For the display on GitHub many simple formulas are written as plain text here. sha256 of the original report: 3509b09ac5369c1211f0e1a71420fca1c50fd80357f68ce531995375caa6fe05.*

# Second audit of [N]: Section 3 (the solution Z if the condition (N\*) fails)

31 December 2026. This report was written by an AI system (Grok Bot using Grok Build). The text under review was also written by an AI system; this is one of its first audits. No human has checked this report.

## 1. Verdict

**Section 3 of version 2 as a whole: VALID WITH MINOR FIXES.** I derived every step of 3.1 to 3.5 by hand, in three passes, and the critical steps (Lemmas 3.3 and 3.4) again by a different route. I found no gap, and no error in an exponent or a sign that affects a later use. At 15 places a statement is wrong or incomplete as written. Each is repaired by a line or two, and none changes a bound that is used later.

**Version.** The verdict is for v2: `NOTE-NON-DEGENERACY-ODD-POWERS.md`, 135795 bytes, sha256 `91aec7c3cca2b3aba980ef0b463a469179927d17dfe35ed26df5c7821e58a15a`. Section 3 is byte for byte the same as in v1 (sha256 `5055f58282386b2f419a6a095ec82bc03b865e27f73c07f38af649217aadfbc7`). So the verdict holds for v1 too, and v2 by itself repairs none of my findings.

**The author's later corrections.** Findings 1 to 14 (13 in part) were written down before I first read his list. The correction numbers below refer to a later state of it (75 entries, 63527 bytes, sha256 `01e0bc5512464c6a3a969b71037c75f8b224d957621321eb7ffd325772a3cb0b`). I checked the entries that concern Section 3 and the tools it uses. They are right, they repair findings 1 to 12, 14, 15 and half of 13, and they bring in no new error. The last column of the table says what is still open.

| Item | v2 as it stands | v2 with the author's corrections | Still open |
|---|---|---|---|
| 3.1: normalisation, (3.1) to (3.4), $`t_0`$ | VALID WITH MINOR FIXES | VALID | nothing |
| Lemma 3.1 | VALID WITH MINOR FIXES | VALID | wording (finding 1) |
| Lemma 3.2 with (3.6) | VALID WITH MINOR FIXES | VALID | nothing |
| Lemma 3.3 | VALID WITH MINOR FIXES | VALID | one citation (finding 12) |
| Lemma 3.4 | VALID WITH MINOR FIXES | VALID | one citation (finding 12) |
| 3.5: $`\Lambda_6`$, (3.7), $`Q`$, (d1) to (d7), (3.8) to (3.10), (3.12) | VALID WITH MINOR FIXES | VALID WITH MINOR FIXES | (3.9) and the smooth form of (d6) (findings 13 and 2) |
| Lemma 3.5 with (3.11) | VALID WITH MINOR FIXES | VALID | nothing |
| **Section 3 as a whole** | **VALID WITH MINOR FIXES** | **VALID WITH MINOR FIXES** | two one-line changes in 3.5 |

**What the verdict rests on.**

- From [C] (`NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md`, sha256 `df7455f024108def8ff9d642d3507bcb857e73b8b0e436d46b70f9f10182a94c`): the definition of (N\*), (1.5) (Brascamp and Lieb), (1.6), (1.10) and Lemma 2. I derived Lemma 2 again with the new $`N`$.
- From [N]: Lemmas 1.1 to 1.3, 2.1, 2.2 and 2.6. They belong to another audit. I re-derived them only in the form in which Section 3 uses them. They have small omissions. The author's Corrections 5 to 17 and 61 to 63 cover them, except for one detail named at the end of Section 2. Lemma 9 (a) of [C], which is used for (T5), I only read.

## 2. Findings

Line numbers are those of v2. All findings are minor. "Repaired" gives the numbers in the author's list.

**1. Lemma 3.1, line 212: false as stated for long intervals.** For $`I=[M_-,M_-+M]`$ the projection $`P_I`$ lives on the double interval, which contains the frequency $`0`$. There Z has size $`1`$, but the claimed bound is $`|I|^{1/2}M^{-1}=M^{-1/2}`$. Only intervals up to $`1000W`$ are used.
*Corrected text:* "for all intervals $`I\subset\{M_-\le|k|\le M_+\}`$ with $`W\le|I|\le M^{c''}W`$". Repaired (5, 21, 22).
*Still open, wording:* in class (2) of the proof let $`j_0`$ run up to $`4pcM_-`$. Otherwise a transfer between $`cM_-`$ and $`4pcM_-`$ made by waves below $`cM_-`$ is in none of the classes (1) to (5). The bound is the same.

**2. (3.7) and (d6), lines 247 and 258: "for all $`w\ge1`$" is false.** For $`w=\Lambda_6`$ the window contains the low modes, whose square integral is not small, while the right side is about $`\Lambda_6^{-1}`$.
*Corrected text:* $`1\le w\le\frac12\Lambda_6`$, with the maximal function taken over $`\frac14M^{2-2c_1}\le|k|\le8M^{2-2c_1}`$. For wider windows (3.8) gives the same bound, because only the part of Z with $`|k|\ge c_6\Lambda_6`$ is needed there. This covers the edge windows in 6.5 (C), (E) and in 7.2. Repaired (29, 32, 41).
*Still open:* (d6) is meant "in the smooth version of this projection". If the smooth symbol lives on the double window, it reaches the frequency $`0`$ for $`w=\frac12\Lambda_6`$. State (3.7) for $`1\le w\le\frac34\Lambda_6`$ (same proof), and let the smooth symbol be $`1`$ for $`||k|-\Lambda_6|\le w`$ and $`0`$ for $`||k|-\Lambda_6|\ge\frac32w`$.

**3. (3.1), line 202.** $`P_{\le K}`$ must be the sharp projection $`P+P_c=1_{|D|\le K}`$. The smooth $`P_{\le K}`$ reaches up to $`2K`$, and (N\*) does not control these modes. Repaired (18).

**4. (3.5), line 218: a quantity is used before it is chosen.** $`V^\flat`$ depends on $`\Lambda_6`$ through $`s'`$, so $`v',\alpha_i,\beta`$ depend on $`\Lambda_6`$, which is chosen only in 3.5. This is not circular, since the choice uses only (3.3).
*Corrected text:* choose $`\Lambda_6`$ at the end of 3.1, or say that Lemmas 3.2 to 3.4 hold for every admissible $`\Lambda_6`$ with the same constants. Repaired (23).

**5. Lemma 3.3, Step 1, line 228.** $`v'`$ contains $`V^\flat`$, the equation contains $`V_\theta`$. The error of the replacement is $`\lesssim_+\Lambda_6^{-1}a`$, because $`|V^\flat-V_\theta|(z)\le C\Lambda_6^{-1}(1+|z|)^p`$. It has to be mentioned. Repaired (26).

**6. The grid for $`t_0`$, line 267.** After $`Q`$ is fixed, only bounds with a loss $`M^{Cc''}`$ are known, and (3.10) for a shifted $`I_0`$ does not follow from "stability". The change of $`t_0`$ must be made at the end of 3.1, before $`𝖺_Q`$ is defined. It costs a factor $`2`$ in (3.2) and (3.4). Repaired (20, 34). ($`t_0`$ is used after Section 3 only for counting the triples, so it could also be dropped from the triple.)

**7. Lemma 3.5, line 276.** "(d1), (d4) were used" should be "(d1), (d2), (d4)". The modes $`N<|k|\le N^4`$ of Z on the set where $`|p|`$ is small are controlled by (d2). Repaired (35).

**8. Lemma 3.3, Step 3, line 230.** "$`(1+O(1))`$" has no meaning, and the bound of $`𝔼|h_n|^2`$ is used without a reason.
*Corrected text:* $`𝔼|u_I|^2\ge(2\pi L)^{-1}\sum_{n\in I}𝔼|u_n|^2`$ by translation invariance, and $`𝔼|h_n|^2\le(\log\theta)^C`$ for $`n\ne0`$ by Lemma 1.1 (b). Repaired (27).

**9. Lemma 3.2, line 224.** The majorant kernel $`\kappa^+`$ is not band limited, so (T2) does not apply literally.
*Corrected text:* decompose $`G=|\partial_zV^\flat(p)|^2-c_G`$ dyadically and use $`|\kappa^+*P_mG|\le C_n(m_0/m)^n\sup|P_mG|`$ for $`m\ge m_0`$. Repaired (24).

**10. Use of Lemma 2 of [C], line 205.** The lemma is stated for $`s\le\frac12-\kappa`$ and used for $`s=\frac12-(c'')^2`$. Its proof gives every fixed $`s<\frac12`$, with the constant $`C/(\frac12-s)`$ in (2.1) of [C]. Repaired (19). (The parenthesis in 3.1 also omits the third condition $`\tau𝔩^C\le N^{-3}`$. Section 10 has it.)

**11. Lemma 3.3, (d3), (d4), lines 226, 255, 256.** They are stated for lengths up to $`20W`$. Section 7 uses $`U_i^W`$, which has length $`40W`$, and longer windows for $`u_x`$ and $`Z_x`$. The proof works for every length up to $`CW`$. Repaired (25, 30, 31).

**12. Lemma 3.4, Step 1, line 238.** "(or $`j_0\ge cg`$, which was treated)" does not cover $`Z_k`$ with $`c'g\le k\le g/8`$. The trivial bound $`g^{-1/2}g^{-1/2}`$ is enough. Repaired (28).
*Still open, a citation:* here and in Step 1 of Lemma 3.3 "(2.4)" should read "Lemma 2.1 with $`F=Z_k`$".

**13. (3.8) and (3.9), lines 262 and 264.** (3.8) holds with a loss $`M^{Cc''}`$ only for $`R\le M^C`$. This is repaired (33). (3.9) lacks the factor $`k^{\kappa_0}`$. Without it the bound does not follow for $`k`$ much larger than $`M^3`$, since $`\theta^{\kappa_0}`$ need not be bounded by $`M^{Cc''}`$. **This is still open.**
*Corrected text:* $`k^{-\frac12+\kappa_0}`$ in both bounds of (3.9), for all dyadic $`k\le4\theta`$. For $`k\le M^3`$ nothing changes. (3.9) is used only for $`k\le M^3`$, and (6.7) already has the factor $`k^{\kappa_0}`$, so no use is affected.

**14. The constant $`C_0`$ in (T5).** It is chosen in the proof of Lemma 3.5 but must be fixed before "typical" is defined. There is no circle, because the constants $`C`$ in (d2) and (d4) do not depend on $`C_0`$. Repaired (10).

**15. (T5) in Lemma 3.5 (wording).** (T5) speaks of $`P_{\le n_1}u`$, Lemma 3.5 uses it for $`p=𝖮u`$. The difference is $`\le Cn_1^{-1/2}𝔩\ll N^{-C_0}`$, and the proof of Lemma 1.3 works with $`4N^{-C_0}`$. Repaired (9).

**A remark on a tool outside my part.** The proof of Lemma 2.1 integrates over all times. In v2 the waves are bounded only for $`|t|\le T+1`$, and trivial bounds $`\theta^C`$ can exceed every power of $`M`$. The repair in Corrections 7, 8 and 12 to 14 (bounds for $`|t|\le\frac12\theta`$, decay of the cut-off beyond) is right. One detail is still missing in the version for free waves: a packet $`H`$ spreads for large $`|t|`$, so $`\sup_t\int|F||H|dx`$ should carry a weight like $`(1+|t|)^{-1}`$. This is harmless, because the cut-off decays faster than every power of $`\Omega|t|`$.

## 3. What I derived, in six groups (a) to (f)

**(a) 3.1.**

- *Negation.* There is $`Y`$ with $`𝖬^2=\sum\|PZ_Y(t_j^-)\|^2>\theta^{2\sigma}\{\dots\}`$. So $`\|P_cZ_Y(0)\|<\theta^{-\sigma}𝖬`$, $`\|PZ_Y(0)\|<N\theta^{-\sigma}𝖬`$ and $`\sum\|𝗃_j\|\le J^{1/2}N\theta^{-\sigma}𝖬\le CN^3\theta^{-\sigma}𝖬`$. The linearised equation of [N] is the same as (0.1) of [C].
- *Definition of Z.* At $`t_j`$ both $`Z_Y`$ and $`𝖩`$ jump by $`𝗃_j`$, and $`𝗃_J=iY_J`$. So $`\tilde Z`$ is continuous and $`\tilde Z(T)=0`$. With $`\max_t\|P\tilde Z(t)\|\le N\|P\tilde Z(t_0)\|`$ one gets $`𝖬\le CN^3\|P\tilde Z(t_0)\|`$, hence (3.1) and (3.2).
- *Lemma 2 of [C] with $`N=\exp((\log\theta)^{1/5})`$.* The energy estimate needs $`N^{-3/5}𝔩^C\le N^{-1/2}`$, $`N^{-1/5}𝔩^C\le N^{-1/10}`$ and $`\tau𝔩^C\le N^{-3}`$. All three hold because $`𝔩^C\le N^{1/100}`$.
- *Backward, $`s=\frac12-\kappa_0`$:* $`\sup_t\|Z(t)\|_{H^s}\le N𝔩^C\cdot N`$, which gives (3.3).
- *All modes of $`Z(0)`$ are small.* In $`H^{2/5}`$ the modes up to $`K`$ contribute at most $`K^{2/5}K^{-1}N^{10}`$, and the modes above $`K`$ at most $`CK^{-1/10+\kappa_0}N^3`$ by (3.3). The modes above $`\theta`$ vanish. The sum is at most $`M^{-40}`$.
- *Forward on $`[0,t]`$, $`s=0`$ and $`s=\frac25`$.* The prescribed low modes are at most $`e^{\lambda_*(t-t_0)}`$ for all $`t_j\le t`$, because the weight is increasing, and $`M^{-40}`$ is far below $`N^{-1}\le e^{\lambda_*(t-t_0)}`$. The second bound in (3.4) is $`N^{-8/5}\cdot N𝔩^C\le N^{-1/2}`$.
- *$`t_0`$ away from $`0`$ and $`T`$.* $`\|\partial_tPZ\|\le N^4`$, while $`\|PZ\|`$ is $`1`$ at $`t_0`$, $`0`$ at $`T`$ and at most $`M^{-900}`$ at $`0`$.

**(b) Lemma 3.1.** The list (1) to (5) is complete once the constants are ordered as in finding 1. The bounds are

- (1) $`M^{-1/4}𝔪`$;
- (2) $`(M\ell)^{-1/2}𝔪`$;
- (3) $`\max(\ell,k,y)^{1/2}M^{-1}(yk)^{-1/2}\le\ell^{1/2}M^{-1}`$;
- (4) $`M^{-1}`$;
- (5) $`M^{-3/2}`$.

The bootstrap starts from $`𝔪_{10}\lesssim_+M^{-1/2}`$, gains $`M^{-1/5}`$ in each step and closes after ten steps. The windows stay in the enlarged band. The exponent in $`a=W^{1/2}/M`$ is right: $`a`$ is the size of $`u_x`$, $`x\sim M`$, in a window of length $`W`$.

**(c) 3.3.**

- *Lemma 3.2.* $`\|v'(t)\|\le C_1e^{\lambda_*(t-t_0)}`$ with $`C_1`$ depending only on $`p,T`$. The part $`PZ`$ enters through a mean value that is bounded by a constant; the part of $`z`$ above $`N`$ gives $`N^{-1/2}𝔩^C`$. $`\beta`$ integrates $`v'`$ over the past, so $`\|\beta(t)\|\le4C_1\lambda_*^{-1}e^{\lambda_*(t-t_0)}`$, and the same up to a constant for $`\beta p`$. As $`\lambda_*=T^{-1}(\log\theta)^{1/5}\to\infty`$, (3.6) follows from $`\frac9{16}-O(\lambda_*^{-1})\ge\frac12`$.
- *Lemma 3.3, Step 1.* The dominant error is $`n_2^{-1/2}=M^{-c/16}`$. For $`|j|\ge m_0`$ the phase is $`\ge M^{c/2}`$, against slow waves of at most $`CM^{c/4}`$; this gains $`M^{-c/4}`$.
- *Step 2.* The error from (2.11) is $`(m_0M)^{1/2}M^{-1/4}a\le aM^{-1/5}`$. The expansion parameter is $`\ell m_0=O(M^{-c/2})`$.
- *Step 3.* The relative error in (T3) is $`M^{-1+3c/4}`$. The identity $`\alpha_i^T(t,x)+\alpha_i^0(t,x)=\alpha_i^T(0,x-2k_it)`$ follows directly from (3.5).

**(d) Lemma 3.4.** Step 1 gives $`g^{-\frac12}(g^{-\frac14}+(gm')^{-\frac12})`$. Step 2 gives $`(m'M)^{\frac12}g^{-\frac12}(g^{-\frac14}+W^{-\frac12})\lesssim_+g^{-\frac12}M^{-\frac12+c_1}`$. Step 3 gives $`j_*m'\Lambda_6^{-1}=\Lambda_6^{-1}M^{-1+4c_1}`$. I recomputed the two exponentials in Step 3; their quotient is $`e^{-2i\tau j'j}`$. The bounds are uniform in $`\Lambda_6`$: it takes at most $`2M^2`$ integer values, all of them are covered by one typical set, and the kernels have $`L^1`$ norms $`\le C\log\theta`$.

**(e) 3.5.**

- The averaging argument works with $`C(c'')=2C/c''`$, and all $`D_i`$ in (d1) to (d7) follow from the statements quoted.
- All $`𝖽_i`$ and $`𝖺_Q`$ are quadratic in Z over the reals, because $`𝖤_Z,v',\alpha_i,\beta,r`$ are real-linear in Z. So the new normalisation is legitimate, and no lower bound of $`𝖺_Q`$ is needed.
- (3.8) including the $`X^1`$ norm, (3.10) and (3.12) are right; (3.9) is right with finding 13. In (3.12) the restriction of a free wave to the line $`x=x_0+2k_is`$ gains $`M^{-1}`$, because $`\frac d{dn}(2k_in-n^2)`$ has the size $`M`$ and $`L\ge M`$.
- The number of triples is at most $`CTN^{20}\cdot L\cdot M^2\le\theta^C`$.

**(f) Lemma 3.5.** $`S=c_qz^{q-2}\bar z^q`$ gives $`|D_aS|\ge2c_q|z|^{2q-3}|a|`$. For $`q=2`$ this is the equality $`|D_aS|=2c_2|z||a|`$, for $`q=3`$ it is $`|D_aS|\ge2c_3|z|^3|a|`$. $`S^\flat`$ has the charge $`-2`$, so $`D_{iz}S^\flat=-2iS^\flat`$ and $`𝖠=D_zS^\flat-i\beta S^\flat`$, as in (3.11). The set $`|p|\le N^{-C_0}`$ contributes at most $`N^{-C_0+C}`$ and the modes of Z above $`N^4`$ contribute $`CN^{-7}`$; both are small against $`cN^{-6}`$. For $`q=1`$ one gets $`S=0`$, as it must be for the cubic equation.

**Order of the constants.** First $`p,T`$; then $`c_3,c_1,b,c,c'',\epsilon`$; then $`C_0`$; then $`\theta`$ large. Apart from findings 4 and 14 nothing is used before it is chosen.

## 4. Second derivations of the critical steps

**Lemma 3.3 as a transport equation.** Put $`Z=i\phi u`$ with a real, slowly varying $`\phi`$. Gauge invariance removes $`A_u`$, and near the frequency $`k_i`$ one finds $`iZ_t+Z_{xx}-V_0Z-A_uZ=-(\phi_t+2k_i\phi_x)u`$ up to small terms. The forcing by the low modes is $`v'u`$, so $`\phi_t+2k_i\phi_x=-v'`$ with $`\phi(T)=0`$. The solution is $`\alpha_i^T`$ of (3.5). The function $`-\alpha_i^0`$ solves the same equation with the value $`0`$ at $`t=0`$. So $`\alpha_i^T+\alpha_i^0`$ is carried along the characteristics, and it is small because $`Z(0)`$ is small. Signs and factors agree with the text.

**Lemma 3.4 as a finite difference.** We have $`S(-\tau)e^{ij'x}S(\tau)f(x)=e^{ij'x+i\tau j'^2}f(x+2\tau j')`$. With $`G_{j'}(x)=e^{ij'x+i\tau j'^2}\bar H(x)H(x+2\tau j')`$ this gives
```math
\bar H\,𝖺H-H\,\overline{𝖺H}=\int d\tau\sum_{j'}v_{j'}\big\{G_{j'}(x)-G_{j'}(x-2\tau j')\big\}.
```
This is a difference with the step $`O(m')`$, so at output frequencies $`\le j_*`$ it gains $`j_*m'`$.

**Lemma 3.4 as a conservation law.** The source $`-iv_1'|h|^2`$ in the equation for $`\bar hZ_h`$ is purely imaginary. So $`\partial_t𝖤_Z+\partial_xJ=0`$ up to the errors of Step 1, with $`J=2\,\mathrm{Im}(\bar h\,\partial_xZ_h-\overline{\partial_xh}\,Z_h)`$. In words: a slowly varying real potential with frequencies $`\le m'`$ moves the fast wave packets by $`O(m')`$, and this changes the density at the frequency $`j`$ only by the relative amount $`jm'`$.

## 5. Test solutions

| Z | What the lemmas give | Why it is no counterexample |
|---|---|---|
| $`iu`$ | $`v'=0`$, $`𝖤_Z=0`$, $`Z_I=iu_I`$; the conclusion of Lemma 3.3 fails | $`Z(T)=0`$ fails. With all phases equal to $`1`$ the trace coefficient is $`-2iS+2iS=0`$, as it must be. |
| $`u_x`$ | $`v'\approx\partial_xV(p)`$, $`Z_I\approx i(k_i+\text{small})u_I`$, and $`6-2+3-7=0`$ | $`Z(T)=0`$, $`Z(0)\approx0`$ and (3.3) fail. |
| $`u_t`$ | $`v'\approx\partial_tV(p)`$, $`Z_I\approx-i(k_i^2+V)u_I`$, and $`36+4+9-49=0`$ | the same |
| $`z=-\frac i2\beta p`$ | $`𝖠=0`$, so the final contradiction would be lost | The weight $`e^{-\lambda_*t}`$ in 3.1 excludes it through (3.6). Also directly: $`z=i\phi p`$ with real $`\phi`$ gives $`v'=0`$, hence $`\beta=0`$ and $`z=0`$. |

These solutions show that $`Z(T)=0`$ and the smallness of all modes of $`Z(0)`$ are really used. I found no counterexample.

## 6. Use of Section 3 in the later sections

I read all places in Sections 4 to 9 that quote (3.7) to (3.12), (d1) to (d7) or Lemmas 3.1 to 3.5 (lines 291, 300, 345, 393, 402, 409 to 412, 428, 437, 461 to 463, 482, 500, 514, 526, 535, 537 of v2). Apart from findings 2 and 11 each of them uses only what Section 3 proves, and I found no use of a bound that is missing in the list. The sign $`i(\alpha_6^T+\alpha_{-2}^T+\alpha_3^T-\alpha_7^T)=-i\beta+\text{small}`$ agrees with 7.5 to 7.7. I read these sections for this purpose only and did not audit them.

**The author's special-care places 3, 4 and 5** (end of Section 0 of v2) are my part.

- Place 3: all modes of $`Z(0)`$ are small, and $`\beta p`$ is small near $`t_0`$. Both are proved.
- Place 4: the cancellation is correct, and no error term in Lemma 3.4 escapes it.
- Place 5: one $`Q`$ and one $`\Lambda_6`$ satisfy (d1) to (d7) together, with losses $`M^{Cc''}`$ only.

## 7. Numerical tests (evidence, not proof)

The scripts are not published. The equation has finitely many modes; Z runs backward from $`Z(T)=0`$ with forced low modes.

**Trace coefficient, end to end** (`trace.py`, `trace2.py`). $`u`$ has small waves at $`6M,3M,-2M`$ and nothing at $`7M`$. The $`7M`$ part of $`Z(0)`$ is compared with the solution of
```math
iY_t+Y_{xx}=V(p)Y+\big[D_zS(p)+i(\alpha_6^T+\alpha_{-2}^T+\alpha_3^T-\alpha_7^T)S(p)\big]u_6u_{-2}u_3,\qquad Y(T)=0.
```
This tests (3.5), (3.11) and all signs together. The first three columns of numbers are the relative error of this prediction. The last four are the error for the largest $`M`$ of the row if the coefficient is changed.

| $`p`$, seed | $`M=16`$ | $`M=32`$ | $`M=64`$ | no $`\alpha`$ | sign of $`\alpha_7`$ changed | signs of all $`\alpha`$ changed | no $`D_zS`$ |
|---|---|---|---|---|---|---|---|
| 5, 3 | 0.031 | 0.0066 | 0.0047 | 1.33 | 1.37 | 2.65 | 2.00 |
| 5, 5 | 0.0039 | 0.0015 | not run | 0.059 | 0.063 | 0.12 | 0.94 |
| 5, 8 | 0.040 | 0.0061 | 0.0020 | 0.45 | 0.49 | 0.90 | 1.42 |
| 7, 3 | 0.098 | 0.016 | 0.0084 | 0.82 | 0.75 | 1.64 | 0.49 |
| 7, 5 | 0.0027 | 0.0026 | not run | 0.018 | 0.012 | 0.036 | 0.99 |
| 7, 8 | 0.075 | 0.027 | 0.0074 | 0.98 | 1.03 | 1.95 | 1.70 |
| 9, 3 | unstable | 0.14 | 0.035 | 1.32 | 1.29 | 2.66 | 0.68 |
| 9, 5 | 0.0049 | 0.0059 | not run | 0.039 | 0.053 | 0.080 | 1.00 |

In all 20 usable runs the coefficient of the text is the best of the five. In the five data sets with large phases its error falls to 0.2 to 3.5 percent at $`M=64`$, while each change of the coefficient gives at least 44 percent. With seed 5 the phases are small and the test is weak. Half the time step ($`p=5`$, seed 3, $`M=16`$) gives 0.033 instead of 0.031. Two runs at $`M=8`$ had errors 0.64 and 0.96; there the frequency windows overlap, and I do not count them. The run marked "unstable" blew up numerically and was discarded.

**Other tests.**

- *Power counting* (`exponents_sec3.py`, exact rational arithmetic, $`p=5,7,9,21`$): all exponent inequalities of Lemmas 3.1, 3.3 and 3.4 hold, with a margin of $`100c''`$ where the inequality is strict.
- *Lemma 3.3* ($`p=5`$): $`\|Z_I-i\alpha_i^Tu_I\|/\|Z_I\|`$ is 0.10 to 0.30 for $`M=16`$, 0.03 to 0.06 for $`M=32`$ and 0.07 to 0.11 for $`M=64`$ (the window grows with $`M`$). With the opposite sign it is 1.9 to 2.0.
- *Translation in Step 2:* the relative error is 0.047, 0.096, 0.139, 0.255, 0.507 for $`Wm_0=\frac18,\frac14,\frac12,1,2`$, so it is roughly linear in $`Wm_0`$.
- *Lemma 3.4, Step 3:* the finite-difference form agrees with the direct one up to $`4\cdot10^{-13}`$.
- *Lemma 3.4, full equation* (`fast2.py`, $`L=4`$): the norm of $`P_{\le4}2\mathrm{Re}(\bar hZ_h)`$ divided by that of $`P_{\le4}2\mathrm{Im}(\bar hZ_h)`$ is 0.014, 0.0024, 0.0015, 0.0009 for fast waves at 32, 64, 128, 256. It grows with the output frequency, as it should. Half the time step changes these numbers by about two percent at most. An earlier run that was not resolved in time was discarded.
- *Lemma 3.5:* the minimum of $`|D_aS|/(c_q|z|^{2q-3}|a|)`$ is 2.000 for $`q=2,\dots,8`$.

## 8. Limits of this audit

- Lemmas 1.1 to 1.3, 2.1, 2.2 and 2.6 were re-derived only in the form needed here. Remark 2.1a, Lemmas 2.3 to 2.5 and (T4) are not used in Section 3, and I did not check them.
- I read [C] completely but checked only Section 0, (1.5), (1.6), (1.10) and Lemma 2.
- I read all of [N] once. In Sections 4 to 10 I checked only the places named in Section 6, and items 1 and 2 of Section 10.
- The verdict says nothing about Theorem 2 as a whole.
