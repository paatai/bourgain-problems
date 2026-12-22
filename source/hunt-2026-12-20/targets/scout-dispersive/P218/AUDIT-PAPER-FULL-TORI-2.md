# P218, paper "Almost-periodic solutions with a full set of frequencies for the nonlinear random Schroedinger equation on the lattice": second referee, Section 10

## 0. Object and rules

- Audited file: v02.tex, sha256 `677d9fdd7243fed32becf69352e0d452afe5f37e0353cac4939379cda272f452`, 2136 lines; v02.pdf, 52 pages, sha256 `df76414e00915405352d319cda7ad0405d60c1f6912d7776bee38425265a4d31`. Frozen copies: `audit-paper-full-torus-2/v02.tex`, `v02.pdf`. All line numbers below belong to this file.
- My part: Section 10 completely (lines 1456–1919: all powers and analytic nonlinearities, Theorem 2), the abstract and the introduction. I read Sections 2–9 as far as Section 10 uses them. Another referee checks Sections 1–9 and Appendix A.
- I made my own derivation first. Sections 1–8 of this report were written before I opened `AUDIT8.md`, `AUDIT8-KAM.md` or the author's form of the proof. The comparison is in Section 9.
- Own scripts with their outputs: `audit-paper-full-torus-2/s1_…` to `s6_…` (Section 10 of the paper) and `s7_…` to `s10_…` (only for Section 11 of this report). One core, no git, no change of other files.

## 1. Verdict

**VALID WITH MINOR FIXES.** I found no gap and no error in Section 10. Theorem 2 follows from Section 10, if Sections 1–9 and the quoted theorem (2.7) (`eq:P5`) of [CP1] are right. The fixes F1–F8 concern only the wording. Four of them correct a statement that is not exactly true (F1, F2, F3, F8); one completes a statement on constants (F4); three are optional (F5, F6, F7).

State at 20:18 UTC: all eight fixes are entered in v04 and v05, and Section 10 has not changed otherwise (Section 10 of this report). In addition I read Theorem 3 and Section 11 of v03–v05, which were not part of my order: no gap, one sentence to be changed (T1 in Section 11 of this report).

## 2. Fixes, in a form for the writer

**F1 (abstract, line 103 of the source; needed).** For f(0) ≠ 0 the frequencies are close to the eigenvalues of H+f(0), not of H.
Old: `The function $f$ is real analytic near $0$ and not constant; the main example is`
New: `The function $f$ is real analytic near $0$ and not constant, and without loss of generality $f(0)=0$; the main example is`
(Or, in the next paragraph, `close to the eigenvalues of~$H+f(0)$` in the place of `close to the eigenvalues of~$H$`.)

**F2 (line 229; needed, same reason).** Statement (b) of Theorem 1 changes for f(0) ≠ 0.
Old: `the bound $D_0$, the eigenfunctions of $H$ and (Loc) do not change, $V_*$ is replaced by $V_*+|f(0)|$,`
New: `the bound $D_0$, the eigenfunctions of $H$ and (Loc) do not change, in (b) the number $\mu_n$ is replaced by $\mu_n+f(0)$, $V_*$ is replaced by $V_*+|f(0)|$,`

**F3 (line 219; exaggeration).** "Every other local nonlinearity" is more than what is proved. In line 203 "local" is explained as "u_x is multiplied by a function of |u_x|²"; the function has to be analytic near 0 and not constant.
Old: `The cubic term can be replaced by every other local nonlinearity.`
New: `The cubic term can be replaced by every other term $f(|u|^2)u$ with a real analytic function $f$ that is not constant.`

**F4 (line 229; constants).** The constants C in (e) and (g) depend for Theorem 2 also on f; comment (4), line 211, lists only the data of Theorem 1.
Old: `How large $L$ has to be, and which set of potentials of measure zero is excluded, depends now also on $f$.`
New: `How large $L$ has to be, the constants $C$ in (e) and (g), and the excluded set of potentials of measure zero depend now also on $f$.`

**F8 (line 243; factual).** [GSW26] does not treat equation (1.2) (`eq:nls`). Its equation is i∂_t u+(ε_nΔ+V)u+δ|u|^{2p}u=0 with |ε_n| ≤ εe^{−ϱ|n|}, that is, the hopping decreases exponentially in the position (abstract of the article, Potential Analysis 65 (2026), doi 10.1007/s11118-026-10279-8, and the review in zbMATH). For [BW08], [LW24] and [GSW23] the sentence is right.
Old: `Quasi-periodic solutions of \eqref{eq:nls} are known: see \cite{BW08} with values of $V$ as parameters, and Liu and Wang \cite{LW24} and Geng, Sun and Wang \cite{GSW23,GSW26} for a fixed potential with the amplitudes as parameters. These papers treat the nonlinearity $\delta|u|^{2p}u$ with small $\delta$ for every integer $p\ge1$.`
New: `Quasi-periodic solutions of \eqref{eq:nls} are known: see \cite{BW08} with values of $V$ as parameters, and Liu and Wang \cite{LW24} and Geng, Sun and Wang \cite{GSW23} for a fixed potential with the amplitudes as parameters. In \cite{GSW26} the hopping term is $\eps_n\Delta$ with $|\eps_n|\le\eps e^{-\varrho|n|}$; so it decreases exponentially in the position. All these papers treat the nonlinearity $\delta|u|^{2p}u$ with small $\delta$ for every integer $p\ge1$.`

**F5 (Remark (3), line 1929; optional).** The numbers J=1300 and 10^7 belong to the cubic proof only.
Old: `The numbers $J=1300$ and $10^7$ are far from optimal.`
New: `The numbers $J=1300$ and $10^7$ in the proof of Theorem~\ref{thm:F} are far from optimal, and so are the larger ones in Section~\ref{subsec:constp}; for $p=2$, for example, $J=24000$ and $A^\alpha\ge1.5\cdot10^{10}$.`

**F6 (Table 2, line 1486; optional).** Lemma 12 (`lem:mono`) is not replaced; Section 10.8 uses it.
Old: `Lemmas~\ref{lem:mono} and~\ref{lem:open}, Proposition~\ref{prop:Em}&Lemma~\ref{lem:openp}, Proposition~\ref{prop:Emp}&other classes of terms\\`
New: `Lemmas~\ref{lem:mono} and~\ref{lem:open}, Proposition~\ref{prop:Em}&\eqref{eq:mono1p}, Lemma~\ref{lem:openp}, Proposition~\ref{prop:Emp}&Lemma~\ref{lem:mono} is used again for $w\in\{1,w_+\}$, with \eqref{eq:mono1p}; other classes of terms\\`

**F7 (comment (5), line 213; optional).** Add at the end: `For $f(t)=\lambda t^p$ one gets in the same way the coefficient $\delta=\lambda c^{2p}$.` This connects Theorem 2 with the small δ in [BW08].

## 3. Table

| part | lines | result |
|---|---|---|
| Introduction of Section 10, Table 2 | 1456–1493 | OK (F6 optional) |
| 10.1 averaged term, Lemma 19 | 1495–1521 | OK |
| 10.2 constants | 1523–1540 | OK |
| 10.3 divided differences, Lemma 20, KAM step | 1542–1583 | OK |
| 10.4 shell modes, Lemmas 21 and 22 | 1586–1626 | OK |
| 10.5 spread of the weights, Lemma 23 | 1628–1640 | OK |
| 10.6 induction hypothesis (E_m) | 1642–1675 | OK |
| 10.7 normal form, Lemma 24, Proposition 25 | 1678–1770 | OK |
| 10.8 opening and KAM steps, Lemma 26, Proposition 27 | 1772–1861 | OK |
| 10.9 twist and measure, Propositions 28 and 29 | 1863–1910 | OK |
| 10.10 end of the proof of Theorem 2 | 1912–1919 | OK |
| Abstract, Section 1 | 103–111, 205–243 | OK after F1–F4 and F8 |
| Remarks (Section 11) | 1922–1935 | OK (F5 optional) |

## 4. My derivation, step by step

Notation of the paper: ϱ=ϱ_m, ϱ_+=ϱ_{m+1}=ϱ^{A^α}, R_+=R_{m+1}, ℓ_+=ℓ_{m+1}. Powers R_+^C are smaller than every fixed power ϱ^{−c}, c>0, and e^{−cνℓ_m} is smaller than every fixed power of ϱ_+.

**10.1 (OK).**
1. For fixed x the terms with j=j' in |Σa_nq_n|^{2p+2} are ((p+1)!/i!)²∏(a_n²I_n)^{i_n}, |i|=p+1. For i=pe_{n0}+e_n with n≠n0 the number is (p+1)², for i=(p+1)e_{n0} it is 1 and the derivative gives p+1. With the factor λ/(p+1) one gets λ(p+1) and λ. This is (10.2).
2. Hölder with the exponents p+1 and (p+1)/p does not have to be used; for 1=Σ_{x∈B̂}ψ² the power mean inequality gives Σψ^{2p+2} ≥ |B̂|^{−p}. Since |ψ|≤1 and p≥1, Σψ^{2p}≤1.
3. (10.3) follows by exchanging the sums over n and x. For p=1 it is the identity of Section 7.1.

**10.2 (OK).** I checked every inequality between exponents of Sections 10.2–10.10 with exact rational numbers for p=1,…,400 and for A^α equal to 1, 2 and 10 times the minimal value (`s3_exponents.py`). The values are:

| p | β₁ | β₂ | β₃ | J | 2J+2 | A^α ≥ |
|---|---|---|---|---|---|---|
| 1 | 6 | 10 | 600 | 3000 | 6002 | 6.0002·10⁸ |
| 2 | 12 | 16 | 4800 | 24000 | 48002 | 1.536·10¹⁰ |
| 3 | 20 | 24 | 18000 | 90000 | 180002 | 1.296·10¹¹ |

The order of the choices is consistent: first α and p, then A, N, J; then the exponents κ (they depend on p); then L_0 (depends also on f). The theorem from [CP1] is used with M=2J+2, a number that depends only on p. The null set of the potentials depends on ε, α and f. The new exponent −(p+4)d−10 in (2.14) (`eq:psiloc`) and in Lemma 4(c) can be reached, because the constants C in the proof of Lemma 3 do not depend on κ₂. Lemma 7 holds for each pair of fixed exponents, here p and p(p+1).

**10.3 (OK).**
1. (a) is the Leibniz rule for divided differences; the norm sums over the orders 0,…,p, so the product of the two sums dominates. All points that occur are in Π.
2. (b) By the recursion Σ_i ≤ a+a|F|*Σ_{i−1}, Σ_0 ≤ a, so Σ_p ≤ a(1+a|F|*)^p. For sup+Lip one has a+a²Lip(F).
3. (c) The h-th divided difference of t^i on [1,2] is at most binom(i,h)2^{i−h}; the sum over h is 3^i.
4. (d) With 2p+1 parts of equal measure, points in the parts 1,3,…,2p+1 have the distance ≥|E|/(2p+1). E may be any measurable set. This is important, because the set of the parameters has no structure.
5. KAM step: 1+aX with a=ϖ^p/γ and X=(2+|k|)Q is at most a·3Q(1+|k|), so the inverse divisor is at most (ϖ^p/γ)^{p+1}(3Q(1+|k|))^p. With γ^{−(p+1)}=ê^{−1/50} one gets ê^{0.98}, and (3Q)^p𝓛≤ê^{−0.08} by the new form of the smallness condition. For p=1 this is the old proposition.

**10.4 (OK).**
1. Lemma 21: the resolvent series converges in the Banach algebra with the norm |·|*, since the entries of (𝔅⁰−E)^{−1} do not depend on τ and b is small. The term of first order of μ_c is Σb_aη_c⁰(a)² (integration by parts on the circle; I checked the signs). The error is R^Cδ².
2. The sign of η_c is fixed by the component a_c, whose modulus stays ≥(2|𝒴|)^{−1/2} up to small errors on the whole cell; so η_c=P_c(·,a_c)P_c(a_c,a_c)^{−1/2} is a smooth function of P_c.
3. Lemma 22(a): for active a the row a of 𝔅 has only small entries outside the diagonal. The resolvent identity gives |P_c(a,a')|* ≤R^Ce^{−2νℓ_m} for all a'≠a. So |η_c(a)|*≤e^{−νℓ_m} if a_c≠a, and exactly one c has a_c=a.
4. Lemma 22(b): in the double sum over a'≠a'' at least one of the two factors is small: by the first estimate if one index is inactive, by (a) if both are active, because then c≠c(a') or c≠c(a'').
5. Lemma 22(c) has the same content as in Section 2.8, in the new norm.

**10.5 (OK).** In a bracket the two monomials have a common value of 𝗁 (the value at n, or 0 for θ_l and y_l). So max−min of the result is at most the sum of the two spreads. The proof of Lemma 6 is a proof with majorants, so it holds for f^{sp}. I tested the first statement on 416826 pairs of monomials (`s5_spread.py`).

**10.6 (OK).** (E_0) is true. For p=1 the statement is that of Section 4 up to the constants. Z_D=0 for odd D. The hypothesis says nothing on terms with |l|≥2, and nothing on them is used.

**10.7 (OK).**
1. Lemma 24. δ≤ϱ^{p−0.05}, so R_+^Cδ²≤ϱ^{2p−0.1}R_+^C≤ϱ^{p+0.8}. This is the point where the last bound in (10.8) is needed. The errors are ϱ^pϱ_{m−1}^{0.55}, Cϱ^pe^{−νℓ_m/2} and ϱ^{p+0.8}; so ϰ=½ is right for the shell modes.
2. Sizes. K_old: the scaling from ϱ/2 to ϱ^{1.1} gives R_+^Cϱ^{0.1}, because all terms have a degree of at least 3. K_new: in the cases h(x)=0 and h(x)>0 without shell modes 𝗌+𝗀≤2νΣ is compensated by e^{−4νΣ}. In the case h(x)>0 with a shell mode 𝗌+𝗀≤3νℓ_+ is compensated by e^{−2νR_+}. In the second case one needs at least 4 factors, which is true, since 2i≥2p+2≥4.
3. Proposition 25(a), first statements of (b) and (c). The divisor bound is (ϖ_k^pϱ^{−p−2})^{p+1}(CQ_m(1+|k|))^p; so the loss is ϱ^{−(p+1)(p+2)}=ϱ^{−β₁}, up to ϱ^{−0.1}. At the radius ϱ^{β₂}r̄_D one has χ_D≤2ϱ^{β₂(D−2)−β₁−0.1}≤2ϱ^{3.9}≤ϱ^{3.5}. The sum of the errors is ≤1. r̄_{2J+3}≥(7/8)ϱ^{2Jβ₂+1.1}≥r_fin and r_fin≥ϱ_+^{1/(10⁴p)}.
4. New terms have a degree ≥D+1, since a bracket of a term of degree D'≥3 with χ_D has the degree D'+D−2≥D+1. So the steps D+1,D+2,… do not destroy what was achieved, and the terms with |l|≥2, which are not removed, can produce terms with |l|≤1 only in higher degrees, where they are treated later.
5. (d): the loss is 4^{2J}ϱ^{−4Jβ₂−1.8}≤r_fin^{−3}≤ϱ_+^{−0.0003}.
6. Degrees up to 2p+2, see also Section 5, point 3. By induction X_D contains only old variables: for D≤2p+1 the generating function χ_D contains only old variables, and a bracket has a degree ≤2p+2 only if the other term has a degree ≤2p+1, and such terms are old, too.
7. Recursion for 𝗑_D: 𝗑_3=0 and 𝗑_{D+1}≤𝗑_D+ϱ^{−β₁−0.4}(ϱ^{β₃/2−0.1}+𝗑_D), so 𝗑_D≤ϱ^{β₃/2−(D−3)(β₁+1)−0.1}. Second bound in (c): the exponent β₃/2−2p(β₁+1)−2pβ₂ is ≥β₃/4, because 4pβ₁+10p≤6pβ₁≤25p²β₁.
8. (e): the coefficients of X_{2p+2} are at most ϱ to the power β₃/2−2p(β₁+1)−4p²β₂, which is 246 for p=1 and 2092 for p=2. So C_{nn0} comes only from (c2), (c3) and K_new. The terms 𝒜₁, 𝒜₂ (a≠a', only active variables) give after the rotation no term with j=j' except with the factor e^{−νℓ_m}, since the c(a) are different. With Lemma 19 one gets (e); the error is ϱ^{0.65}+ϱ^{0.8}≤ϱ^{0.6}.
9. I tested items 6–8 with a complete normal form of a small system for p=2 (`s6_normal_form.py`): no new variable in the degrees ≤5, the terms of degree 6 with new variables are exactly those of K_new, and C_{nn0} agrees with the formula up to 3.16·10^{-3} and 3.16·10^{-4} for errors of size 10^{-4} and 10^{-5} in (c1), so linearly. If (c1) is violated by a non-resonant term of size 1 in degree 4, then the formula is wrong. So (c1) is really needed.

**10.8 (OK).**
1. The classes (A)–(E) are disjoint and complete.
2. (A), (B): 2|l|+j≥4, so the sum is ≤R_+^C(r/r_fin)² and has a degree ≥4 in the new variables.
3. (C): a variable that is not old forces D≥2p+2 by Proposition 25(b); with j≤2p+1 there is also a factor y_l, l∈S_m, or q_c, c∈S^+, with 𝗁=0. So the spread is ≥½νℓ_+. This is the only place where the spread is needed; r^{−2}e^{−νℓ_+/2} is small for r≥ϱ_+^{β₃+10}.
4. (E): D≥2J+3 gives j'≥10β₃−2p and 0.39j'≥3.7β₃. For the two radii one gets ϱ_+^{1.7β₃−20}≤ϱ_+^{β₃+60} and ϱ_+^{3.7β₃−2}≤ϱ_+^{3β₃}.
5. P^{sm,1}: ϱ_+^{4β₃−1−2(β₃+10)}=ϱ_+^{2β₃−21}≤ϱ_+^{β₃+60}.
6. (D): the expansion in y_n, y_c, |z_a|² and its bounds are right; the powers of ϱ_+τ_c have the norm (3ϱ_+)^{g−i} by Lemma 20.
7. (c): the terms with |i|≤p, except τ_{n0}^p, have a degree <p in τ_{n0}; their p-th divided difference is 0. The term with τ_{n0}^p gives exactly ϱ_+^pC_{nn0}, and C_{nn0} does not depend on τ_c, c∈S^+. The terms with |i|≥p+1 give at most ϱ_+^{p+0.9}. For n∈𝒪_+ one has |i|≥p, by the second statement of Proposition 25(b). This gives the bound ϱ_+^{p−0.04}.
8. (b): I checked for each of the classes which of its terms have |l|≤1 and a degree ≤2p+2. The numbers (λ/(p+1))((p+1)!/i!)²=λ(p+1)(p!/i!)² agree. The errors ϱ_+^{0.9} and ϱ_+^{0.75} are right.
9. Proposition 27: ê_N≤ϱ_{m+2}^{9β₃}; the changes in the KAM steps are ≤ϱ_+^{0.84β₃}, and all of them go into Err_D, Err, Err'. ϱ_+^{2β₃}+ϱ_+^{0.84β₃}≤ϱ_+^{β₃/2}. (d) follows with ϰ=0.55 from ϱ^{0.6}+ϱ_+^{0.9}+2ϱ_+^{β₃−p}≤ϱ^{0.55}.

**10.9 (OK).**
1. (10.19): for q''>q one has ϱ_{q''}^{0.9}≤ϱ_q^{p+1}ϱ_{q''}^{1/2}, since A^α≥10⁴p. For q(n)≥q+2 the supports of ψ_n and ψ_{n0} are disjoint. For q''<q nothing depends on τ_{n0}.
2. K_x varies on a cell by at most k_*R_q^{−(p+2)d−1}, which is much smaller than k_*/|B̂_q|^p. So the alternative can be chosen for the whole cell.
3. If all |K_x|≤k_*/(3.9|B̂_q|^p), then the bracket in (10.19) is at least (p−(p+1)/3.9)k_*/|B̂_q|^p, and p−(p+1)/3.9≥0.487 for all p≥1.
4. Measure: γ≤2ϱ_m^{p+2}, because β₃/(50(p+1))=2p²(p+2)≥p+2. By Lemma 20(d) the bad set of τ_{n0} has the measure ≤R_m^Cϱ_m^{2/p}/ϖ_k. The sum over k≠0 of 1/ϖ_k converges. The sections of Borel sets are Borel sets.

**10.10 (OK).**
1. (i) ϱ_m^{0.89β₃}≤ϱ_m^{200}, since 0.89β₃≥534.
2. (ii) β₃/4≥150, and 2(r_*/r_fin)^{2p}≤ϱ_+^{p−0.01}, much smaller than ϱ_m^{120}ϱ_+^{1/2}. So 𝖼_{m+1} is the same number as in Section 8, and all estimates of Section 8 can be repeated.
3. For m=0 there are no old variables, so χ_D=0 for D≤2p+1.
4. The vector field is Lipschitz continuous on a ball of ℓ², since f is analytic near 0 and sup|u_x|≤‖u‖.
5. Statements (a)–(g) of Theorem 1 then follow for Theorem 2. (a) is linear. (b) uses |δ_q(n)|*≤ϱ_q^{0.9}. (c)–(g) use only Proposition 17 and the linear operator. The constants C in (e) and (g) depend then also on f (F4).

## 5. The places that the coordinator wanted to be attacked

1. *Averaged term and Hessian for general p.* Right; see 10.1. Script `s1_lemma19.py`: 96 exact tests with random rational data, p=1,…,4, no failure. In addition I measured the frequencies of a chain with 4 sites from the time series, without any normal form (`s4_…`): the p-th divided difference in one action divided by the predicted value λr^p(p+1−pδ)T^{(p)} tends to 1 for p=1,2,3, with an error of the order r^p.
2. *Divided differences and the loss 1/p for long k.* The loss is repaired in the right way: the condition has ϖ_k^{−p} on the right side, so the root gives exactly 1/ϖ_k, which is summable over all k≠0 with finite support. The price is ϖ_k^{p(p+1)} in the inverse divisors, and this is absorbed by the strips (Lemma 7). Lemma 20(d) does not need that the set of parameters is an interval.
3. *Terms of the degrees 3,…,2p+1.* This was my main candidate for a gap; it is none. By (c1) these terms are functions of the actions up to ϱ^{β₃/2}. The rotation to the shell modes keeps this property up to e^{−νℓ_m}, because each active z_a is one q_{c(a)} up to small terms. So the generating functions χ_D, D≤2p+1, are at most ϱ^{β₃/4}r, that is, the displacement at the radius of the new amplitudes is ≤ϱ^{β₃/4}ϱ_+^{1/2}. The new actions keep their size. The remaining functions of the actions have a degree <p in τ_{n0} and are not seen by Δ^p. They change the frequencies only by ϱ_+^{0.96}. Terms with |l|≥2 are never opened again and are of order (r/r_fin)².
4. *f'(0)=0, or several terms.* p is the order of the first coefficient of f that is not zero. A higher coefficient g_i, i≥p+2, gives terms of a degree ≥2p+4. They occur in two ways. With at least p+1 factors ϱ_+τ_c of the new actions they are in the error ϱ_+^{p+0.9} of Lemma 26(c). With the modes that are opened in one stage and the modes that wait for the next stage they change the coefficients in (c2) and (c3), and so later the coefficient of I_{n0}^p of a shell mode, but only by a factor of the size of an action; this is contained in Err and Err' (proof of Lemma 26(b): the terms with further factors I_c, ≤ϱ_+^{0.9}, and the terms with j'≥2, ≤ϱ_+^{0.75}). The sum over i converges, because |g_i|≤C^i. (The second way was missing in the first version of this item. I added it after reading item 3 of `AUDIT8.md`. The text of v02 treats it.)
5. *Norm with the spread.* Right; it is needed only for class (C) in 10.8.
6. *(E_m) versus what is proved.* I compared each item of (E_{m+1}) with Lemma 26 and Proposition 27: (a), (b), (c1), (c2), (c3), (d) are all proved, including the last bound in (10.8) and the case of inactive n.
7. *Order of the constants.* Right; see 10.2 and F4.
8. *f(0).* Line 229 is right except for (b) (F2); the abstract needs F1.
9. *Radius of analyticity.* All functions are used only for |u_x|≤R_+^Cr_ini or smaller, which tends to 0 with L→∞. So the radius of convergence of f enters only in L_0.
10. *10.10.* All assertions of Theorem 1 follow for Theorem 2.

## 6. Own numerical and exact checks

| script | content | result |
|---|---|---|
| `s1_lemma19.py` | Lemma 19, (10.3) and the coefficients in (c2), exact rational numbers, p=1..4 | 96 tests, 0 failures |
| `s2_divided_differences.py` | Lemma 20(a)–(d), p=1..5 | no violation; largest quotient left/right 0.84 in (b), 0.54 in (d) |
| `s3_exponents.py` | all inequalities between exponents in 10.2–10.10, p=1..400 | 0 failures |
| `s4_frequencies_p2.py`, `s4b_half_size.py` | frequencies of a chain with 4 sites from the time series, p=1,2,3 | measured/predicted → 1; the deviation falls by the factors 2, 4, 8 when the actions are halved |
| `s5_spread.py` | spread of the monomials in a bracket | 416826 tests, 0 failures |
| `s6_normal_form.py` | complete normal form for p=2 with an opened mode, two shell modes and two new modes | Proposition 25(b), (e) confirmed; (c1) is necessary |

## 7. Abstract, introduction, quotations

- *Bourgain's problem (b).* The paper says in the abstract, after Corollary 1 and in line 203 that only the first model (1.1) is treated, not the systems (1.2). This is right. The quotation from [Bo06, p. 184] agrees with the source.
- *Bourgain and Wang.* The three quotations from p. 7 of [BW08] agree word for word with the journal version ("as it stands, does not yet extend to a construction of almost-periodic solutions", "we will need more information on the spectrum …", "not feasible", "no Diophantine property of the eigenvalues seems to be known at present"), also the quotation on [Bo96] in line 239.
- *Small hopping for d≥2.* Said in the abstract, in Corollary 1 and in Remark (1).
- *Typical initial values.* Said in the abstract and in comment (2) that nothing is claimed.
- *Priority.* The reservations on [FSW86] and [CLZZ26] are clear and sufficient.
- *Exaggerations:* only F3. *Statements that are not exact:* F1, F2, F8.
- [XYQ97, Section 1 and Lemma 2.1] and [Ro03, Lemma 1] (line 1573): I read the lemmas; the description is right. In [XYQ97, Lemma 2.1] the bound is c h^{1/m} with c=2(2+3+…+m+d^{−1}), for |g^{(m)}|≥d>0 on an interval.
- [LW24] and [GSW23]: δ|u|^{2p}u with an arbitrary positive integer p; right. [GSW26]: F8.
- The numbers in comment (1), line 205, are right (I recomputed 10^{42}, 10^{−10^{20}} and 3·10^{−7}).
- Layout of pages 35–48: no overfull line, no broken reference; the only open placeholder of the PDF is the one for the result of the referees in the Provenance.

## 8. Not checked

- The theorem (2.7) (`eq:P5`) of [CP1]. It is used here with M=6002, 48002, 180002 for p=1,2,3. It is not refereed.
- Appendix A, and Sections 1–9 beyond what Section 10 uses.
- The full texts of [FSW86], [CLZZ26], [GSW23] and [GSW26] (only abstracts and reviews).
- No human has checked this report. I use the same AI model as the authors, so common errors are possible.

## 9. Comparison with `AUDIT8.md` and `AUDIT8-KAM.md` (opened at 20:01 UTC, after Sections 1–8 and my first message)

Read: `AUDIT8.md`, sha256 `7e718f270508…`, and `AUDIT8-KAM.md`, sha256 `b89756703285…`, both completely. (`AUDIT8-KAM.md` was edited again at 20:02 and 20:07 UTC, now sha256 `de3ec582d543…`. In the new state I looked only at the headings, the verdict and its last section; the verdict is the same.) They audit the author's form of the proof (a list of changes, 159 lines), not the present text.

1. *Verdict.* Both: VALID WITH MINOR FIXES. My verdict on the new text is the same. There is no contradiction in any step. The critical numbers agree: tuples of length 6002, 48002, 180002; p−(p+1)/3.9 ≥ 0.487; second-order error ϱ^{1.85} against ϱ^{1.8} for p=1 in Lemma 24; exponent 246 for the coefficients of X_{2p+2} for p=1; 𝗌+𝗀 ≤ 2νΣ.
2. *Are their required corrections contained in v02?* Yes, all that concern this part:

| correction in the earlier audits | place in v02 |
|---|---|
| measurability of the parameter sets (required in both) | lines 1551 and 1231: the first term of the norm (10.5) is now sup+Lip in all parameters together, so all functions are Lipschitz continuous on Π and all sets are Borel sets |
| length of the tuples in (2.7); dependence of κ₂, L_0 and of the null set | line 1534 |
| exponent −1/1000 in (2.12) not sufficient for p>1000 | line 1534: −1/(1000p) |
| f(0): apply the theorem to V+f(0); ε_0 without V_* | line 229 (F2 is still needed for the eigenvalues) |
| one complete text for general p | Section 10 |
| spread 0 for constants; 𝗀 replaced by max(𝗀,0) | lines 1629 and 1707 |
| nothing is claimed for terms with \|l\|≥2 | line 1676 |
| why \|δ_q(n)\|* ≤ ϱ_q^{p−0.05} for n∈𝒪_q is needed | line 1676 |
| credits to Pyartli, to Xu, You and Qiu, and to Rogers | line 1573 |

3. *The change of the norm.* In the author's form the first term of |·|* compared only points that differ in one parameter. I checked that the stronger first term of v02 is under control in all operations of Section 10: products and brackets (Lemma 20(a)), inverse divisors (a+a²Lip(F)), the powers of τ_c, the contour integrals (the entries of 𝔅⁰ are Lipschitz in V on a cell with a constant R^C) and the root in the opening map.
4. *Taken over from `AUDIT8.md`:* the second way in which the higher coefficients of f occur (Section 5, item 4).
5. *New here against both audits:* F1/F2 (the eigenvalues for f(0) ≠ 0 in the abstract and in (b)), F3, F4, F8, and the scripts `s4_…` and `s6_…`. Both audits knew that the hopping in [GSW26] decreases, but line 243 of the paper does not say it.
6. *Provenance, line 1945.* The sentences agree with the two reports: two audits, independent of each other until the first verdicts, both "valid with minor fixes", the corrections are entered, the list of changes was replaced by a complete text.

## 10. Versions v03, v04 and v05

Copies in my folder (the writer went on while I worked):

| file | written (UTC) | sha256 |
|---|---|---|
| v03.tex | 20:01 | `ef387760053eea9f3372f87e05ea1de0ab89c689dbba00eb33e429166de43e17` |
| v03b.tex (v03, second state) | 20:03 | `c27e2a876603c6e1f8666dad074a35bb2508259285f59c6866d3ff5896da0b02` |
| v04.tex | 20:07 | `d1c40e4dab05d5a7f6690f2cb2ba846cc079ab36a8b807ad7e30b44c4c18c3bd` |
| v05.tex | 20:18 | `23b14213a75a19ef242d4a30bdce382e46e655db17fc05c8ddd54dde28135fce` |

1. *Section 10 of the paper.* Lines 1464–1927 of v03 are equal to lines 1456–1919 of v02. In v04 only one row of Table 2 has changed (F6), in v05 nothing. So this report holds for Section 10 of v05, too.
2. *All eight fixes F1–F8 are entered in v04 and v05* (lines 103, 229, 219, 229, 2058, 1494, 213, 254). I compared them one by one; the new sentences are right. Nothing that is needed remains to be done for Section 10, the abstract and the introduction (T2 below is an optional reference in the introduction).
3. The sharper bound ρ_n in (g), new in v03, is true for Theorem 2 as well: by (i) and (ii) in Section 10.10 the variable q_n of a mode that is not a shell mode moves at most by 8ϱ_{q−1}^{120}ϱ_q+ϱ_q^{199}, and 𝖼_{m+1} is the same number for all p.

## 11. Addition, not part of my order: Theorem 3 and Section 11 of v03–v05 ("Other rates of decay")

I read this section because its proof goes through Sections 2–10 and because its conditions differ from those of the author's form ((S4), and ℓ_m in case (i)). Line numbers of v05; they are the same in v03 and v04. Numbers of the statements as printed: Theorem 3, Proposition 30, Lemma 31.

**Result: the proof is right; no gap and no error in it. One sentence about the density in case (ii) is not right as it stands (T1).** The result is relative to Theorems 1 and 2.

*How I checked Proposition 30.* I did not start from the list in the text. I went through Sections 2–10 with general R_m, ℓ_m and ϱ_m = e^{−Θ_m} and looked for every place where a relation between them is used; then a script listed all formulas with ℓ, A^α, R^α and shifted indices (115 places), and I looked at each of them. Main places:

(In lines 570, 1128, 1233 and 1894 one of the two sides is hidden in h_{m+1}, g_{m+1}, |B̂_q|, K_x or in the smallness condition.)

| relation used | lines | from |
|---|---|---|
| powers R_{m+2}^C against small powers of ϱ_m^{−1}, R_q^C against ϱ_{q−2} and ϱ_{q−1} | 506, 570, 885, 1128, 1226, 1233, 1254, 1339, 1358, 1360, 1362, 1364, 1451, 1713, 1894, 1915 | (S3) |
| ϱ_{m+1} against fixed powers of ϱ_m | 894, 939, 995, 1226, 1288, 1321, 1339, 1358, 1726, 1751, 1783, 1892 | (S2), left inequality |
| end of the KAM steps: ê_N against ϱ_{m+2} | 1113, 1847 | (S2), right inequality |
| e^{−νℓ} against powers of R, ϱ_m and ϱ_{m+1} | 504, 516, 572, 574, 576, 873, 885, 939, 1174, 1326, 1441, 1713, 1763, 1812, 1816, 1840 | (S4) with (S2) |
| distances and layers | 574, 578, 1393, 1406, 1455, 1459, 1461, 1719, 1840 | (S1) |
| variation on a cell | 1217, 1890 | (S1), first estimate |

The product estimate (Lemma `lem:prod`) is used only for the smallness condition of the KAM steps (line 1128) and for `eq:chiboundp` (line 1747); there (S5) replaces it. In case (ii) e^{−νℓ_m} is equal to ϱ_{m+2}; so it is important that e^{−νℓ_m} is never compared with a power of ϱ_{m+2}, only with powers of ϱ_{m+1} and ϱ_m. I found no other place. The two critical places named in the text are the right ones: ½νℓ_m ≥ 4β₃Θ_{m+1} for P^bdy and ¼νℓ_{m+1} ≥ (2β₃+21)Θ_{m+1} for class (C); (11.3) gives νℓ_m ≥ 10⁶β₃Θ_{m+1}.

*Cells.* K_x is a sum over modes with q(n) ≥ q−1. With the exponent −a((p+4)d+10) one gets R_{q−1}^{d−a((p+4)d+10)} ≤ R_q^{−(p+3)d−10}, which is sufficient. κ₂ may depend on a.

*Lemma 31.* Derived again: p+p(p+1) = p(p+2); one mode contributes at most c₁log R_q+c₁log j−σj with c₁ = p(p+2)(d+2); this is negative for σ ≥ 2c₁log R_q, that is, for b_{m−q+1}Θ_q ≥ 20c₁log R_q. Correct.

*Case (i).* (S1)–(S4) are true for L ≥ L_0; Σb_j ≤ (1+δ)/(8N_*) ≤ 1/(4N_*); 𝖰_m is contained in {log R_q ≤ Cm^ϑ} with ϑ = (1+δ)/(κ'−1) < 1, because δ < κ'−2. If 𝖰_m is not empty, then m is large, and exp(Cm^ϑ) is smaller than a^{κ'm}. Correct. The order of the choices (κ', a, δ, N, b_j, κ_i, L_0) is not circular.

*Case (ii).* Θ_{m+2} = νℓ_m exactly; 𝖰_m is contained in {R_q ≤ Cm³}. c = νη/(3A_0²) ≤ 4.7·10^{−20} for p = 1, since ν ≤ 1 and η ≤ 1/20. So "below 10^{−19}" is right.

*Maximum points.* (11.4) is right, also for shell modes; it gives the bounds in (i) and (ii) for all n with q(n) ≥ 3.

*Section 11.3.* The argument for κ > 2 is right: (S2) and (S5) force b_j ≥ cj^{1−κ}, and this is summable only for κ > 2. The three sentences added in v05 (crude count; no claim that κ > 2 is a limit of the method) are right and useful. The sentence on [Po90] agrees with the introduction of [Co24] (arXiv version, p. 4: every σ > 2 for short range couplings, every σ > 1 for couplings of nearest neighbours only).

*Computations.*
- `s7_scales.py`: A_0 ≥ 10⁶β₃ for p ≤ 1000. For p = 1, 2, d = 2, κ' = 2.2, 2.5, 3, 5 and in case (ii): (S1), (S2), (S4) and the first two conditions of (S5) hold if L is large. For log L = 1000 (S4) fails in case (i) at m = 0 or 1; so L_0 is really needed there.
- `s8_scales_large_m.py`: the third condition of (S5) in case (i), with the bound from the proof of Lemma 31 in the place of 𝓛_m, with C = 1 in (S5) and d = 2, for about 360 values of m between 1 and 10^{89}. It holds for log L = 10^{12} if κ' = 3 and for log L = 10^{80} if κ' = 2.2 (p = 1, 2). It fails for κ' = 2 and 1.9 for all L that I tried (log L up to 10^{80}). This agrees with Section 11.3 and shows how large L_0 is.
- `s9_shell_count.py`, `s10_shell_density.py`: see T1.

**T1 (line 2043; should be changed).** The bound in (g) is a bound for the sets S_m, not for all cubes. All modes of B_m with a centre x_n in the inner layer become shell modes, and this layer has the width ℓ_m = ηA_0R_{m−1} with A_0 > 6·10⁸. So for a fixed small η, for example 10^{−3}, almost all modes in the cube of radius R_{m−1}+½ℓ_m are shell modes, and the lower density of S^♭ in the usual sense (all cubes) is close to 0. It is close to one only if η is much smaller than 1/A_0. Also "does not have density one" is not shown in the text: only an upper bound for the number of shell modes is proved. `s10_shell_density.py` counts the modes of random matrices (d = 1, ratio of the radii 100 and 300): for ratio 300 and η = 0.05 the proportion of S^♭ is 0.947 in S_2 and 0.065 among the modes with |x_n| ≤ R_1+ℓ_2; the prediction is 1/(1+15) = 0.0625. Theorem 3 and Proposition 30 are not concerned, because they contain only the bound for S_m. In Theorem 1 and in case (i) S^♭ has density one also for all cubes, because there ℓ_m/R_{m−1} → 0; so line 209 is right.
Old: `So here the set $S^\flat$ does not have density one, but its density is close to one if $\eta$ is small.`
New: `So here we do not get density one for the set $S^\flat$, but a proportion of at least $1-C_d\,\eta$ in each set $S_m$. We do not claim this for all cubes: the inner layer of $B_m$ has the width $\ell_m=\eta A_0R_{m-1}$, which can be much larger than $R_{m-1}$.`

**T2 (line 248; optional, literature).** The result of [Co24] is also known on the torus of every dimension: H. Cong, X. Wu, Y. Wu, arXiv:2106.13160 (cubic equation on 𝕋^d, d ≥ 1, with a convolution potential; actions between two multiples of exp(−2r(log‖n‖)^σ), for every σ > 2 and r ≥ 1). I read the abstract and the introduction up to Theorem 1.1; I found no printed version in zbMATH and Crossref. The present paper is about every d, so the reference is useful.
Old: `$\sigma>2$, by Cong \cite{Co24}`
New: `$\sigma>2$, by Cong \cite{Co24}, and on the torus of any dimension $d\ge1$ by Cong, Wu and Wu \cite{CWW21}`
New item: `\bibitem[CWW21]{CWW21} H.~Cong, X.~Wu and Y.~Wu, \emph{The existence of full dimensional tori for $d$-dimensional nonlinear Schr\"odinger equation}, arXiv:2106.13160, 2021. Preprint.`

**T3 (line 2045 of v05; optional).** The heading "Limits of the method" does not fit the new sentence "We do not claim that κ>2 is a limit of the method".
Old: `\subsection{Limits of the method}`
New: `\subsection{Limits of this proof}`

*Comparison with `AUDIT8-RATES.md`* (19:15 UTC, sha256 `0b8c475ed64377511bd96e1084ae4b6d93d4e9e980e051db57aca2225cf83f2c`; audit of the author's form of this part). When I opened it, my own reading was finished and my result on the proof was written down; before that I had seen only its headings and its verdict. The verdict on the proof is the same (valid), and its list of comparisons of scales contains the same relations as mine; it also finds that e^{−cνℓ_m} is compared only with powers of ϱ_{m+1}. Its required corrections R1–R4 are in v05: explicit numbers for the boundary terms (11.3); the remark that the second estimate in (2.12) is not available for every C; line 209 on what statement (f) says; Section 11.3 with Pöschel's result. T1 is my conclusion from its item 46, which says that in cubes of radius R_{m−1}+ℓ_m almost all modes are shell modes. Before I read it, I had seen only that the lower bound was missing. That report recommended ℓ_m = (η/A)R_m; the paper takes ℓ_m = ηR_m, and therefore the sentence on the density needs the change.

*Not checked here:* the sentences of the Provenance of v05 on the new proofs of Theorems 1 and 3.
