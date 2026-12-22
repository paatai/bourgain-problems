# ti-l1-complemented (P010 = Bourgain 1981, Problem 5): second hostile audit

AI-generated audit, unrefereed. 22 December 2026 (UTC). Status of this file: final report. If the paper changes again, a line is added in 12.7.

**Main object: the paper `papers/p010-translation-invariant-subspaces-isomorphic-l1.tex`, version of 14:56 UTC (sha256 `3f228b40...`). VERDICT: VALID.** (The version of 14:35 UTC was VALID WITH MINOR FIXES: credit and wording. All these fixes are done.)
Verdict lines for Theorems 1-3, Lemmas 4-6, Propositions 7-9, Theorem 10, Remarks 11-14: Section 12.1. Required changes: 12.5. Accepted sentence: Section 9.5.

Sections 1-11 are about the earlier texts (frozen proof, short form, `CONSTRUCTOR-2.md`). They remain useful because they check a second, different proof of the same theorems.

| Object | SHA-256 | Verdict |
|---|---|---|
| **the paper, v2 (14:35 UTC)** | `5195edb7942a7dc39fc52899da9b22c136cdfe368b6560cc9c11028a99c25f63` | **VALID WITH MINOR FIXES** (Section 12) |
| the paper, version of 14:45 UTC (only credit and literature changed) | `fb83d2d66b7aaa5f9df5aa3a251384779273da14a79fde051bf140c2457d502a` | the same |
| **the paper, version of 14:56 UTC (all changes N1-N7 done)** | `3f228b4025529e6e1eb39d992fb511656ed4dcee7a4418a53a82053d444dcac8` | **VALID** (Section 12.7) |
| `audit2/PROOF-frozen-1350.md` (frozen proof) | `d795f6204bd4e9da797a6b5976cb0e45dad8684b8c092ad45f68de40796b8ed5` | **VALID WITH MINOR FIXES** (credit, references, wording; the mathematics is correct as it stands) |
| `audit2/SHORT-SECTIONS-frozen-1415.md` (short form of Sections 3 and 4; the same file as `CONSTRUCTOR-3-short-sections-3-4.md`) | `0b3f4a47929f115f27aae25ce39141ec1afc7005719dc6f96dca3158dbf543f7` | **VALID** (one wording point in a remark) |
| `CONSTRUCTOR-2.md` | `b3b661acbb533f07d45ea939cc4484e39a4b56e1f3b3e99a9d3eea3485abe26f` | **covered by the first verdict** (Section 10 below) |
| `SHEET-TEXT-2.md` (15:00 UTC) | `6cfd24c96b321a633d75dbcfe1906829c851424d389df70c977e5449875f0568` | accepted (Section 12.10) |
| `BYPRODUCTS-2.md` (15:00 UTC; not part of the paper) | `22581cfe7ada1abc3cf14a7cb42fbafdb2f87959f68d374aa296a9cc03061ce2` | VALID, one pass (Section 12.11) |
| `NOTE-2.md`, Section 2.1 (Host and Parreau) | `a4f68cd5f852fb3ed4908e946a802c0ff59a315f5587e588a0c4748311f00a14` | credit right but not complete; **the criterion does give Theorem 1 in about 15 lines** (Section 6 below) |

I did not read `BLIND-2.md` and `BLIND-2B.md` before the verdict on the frozen proof (14:28 UTC). I read them at 14:42 UTC.

**The three most serious issues of the paper** (none of them is an error in the proof): 1. Credit for Theorem 10 (Kwapien and Pelczynski) and for the last step of Proposition 7 (Mela): missing in v2, done in the version of 14:56. 2. The short proof of
Proposition 9 comes from this audit and needs another reader (12.3; the coordinator has read it). 3. The literature check is incomplete (MathSciNet, Kwapien-Pelczynski 1980, printed version of Kislyakov's survey), so "new" must stay "as far as we know".

**The three most serious issues of the frozen proof** (none of them is an error in the proof; all are repaired in the paper):

1. *Credit.* The structural half of the proof (Section 2: a point $p$ of the closure of $\Gamma$ with $1_B(p)\ne1_B(p+m(p-p))$ for all $m\ge1$) is in print since
   1978/1986 (Host-Parreau; Host-Mela-Parreau, Asterisque 135-136, Ch. IV, Lemme 10). With averaged Riesz products it gives Theorem 1 for all compact
   abelian $G$ in a few lines. Remarks 1 and 2 of the frozen text do not say this. They must be replaced.
2. *Credit.* For the Cantor group (all $\Gamma$ of exponent 2) the answer to Problem 5 follows also from Cheung-Hatami-Zhao-Zilberstein (Discrete Analysis 2024:6)
   together with Lust-Piquard and Kalton-Pelczynski. The frozen text does not mention this paper.
3. *References.* (F2) and 5.4 cite an internal file (`AUDIT.md`) for a theorem of the literature; the scalars (complex) are not stated in the frozen text.

**Accepted public sentence:** see Section 9.

---------------------------------------------------------------------------------------------------------------

## 1. Claim as stated

Frozen text: "**Answer: yes.** It is even enough that E is a GT space, that is, every bounded operator from E to a Hilbert space is 1-summing."

*Theorem 1.* $G$ compact abelian, $\Lambda\subset\Gamma$ quasi-Cohen ($\widehat\mu=0$ off $\Lambda$, $|\widehat\mu|\ge1$ on $\Lambda$ for some $\mu\in M(G)$). Then exactly one of: (i) $L^1_\Lambda(G)$ is
complemented in $L^1(G)$; (ii) $L^1(G)/L^1_\Lambda(G)$ contains $c_0$, and even different $x_j\in\Gamma\setminus\Lambda$ such that the classes of the characters $e_{x_j}$ are equivalent to
the unit vector basis of $c_0$.

*Theorem 2.* For $E=L^1_\Lambda(G)$ the following are equivalent: (1) $E$ is complemented in $L^1(G)$; (2) $E$ is a GT space; (3) $\Lambda$ is quasi-Cohen and $E$ is
complemented in $E^{**}$. In particular: if $E$ is isomorphic to $L^1(G)$, then $E$ is complemented.

## 2. Does it answer the question of the sheet?

| Sheet (`problems/p010-*/problem.tex`; Bourgain 1981, p. 142) | Theorem |
|---|---|
| "Let G be an uncountable compact abelian group and E a translation invariant subspace of L^1(G), such that E is isomorphic to L^1(G). Must E be complemented?" | "Let $E$ be a closed translation invariant subspace of $L^1(G)$ [...] if $E$ is isomorphic to $L^1(G)$, then $E$ is complemented in $L^1(G)$" ($G$ any compact abelian group) |

**Yes, it is a complete answer to the question as printed.**

- Every infinite compact group is uncountable. So "uncountable" means "infinite". For finite $G$ there is nothing to prove. The theorem has no hypothesis
  of metrizability; non-separable $L^1(G)$ is included (5.1, 5.2).
- "Isomorphic" is linearly homeomorphic, as in Bourgain's paper. The proof uses only two isomorphic invariants of $E$ (GT property, complementation in
  the bidual). An isomorph of $L^1(G)$ is complete, so $E$ is closed automatically.
- "Complemented" is by any bounded projection; averaging then gives a translation invariant one, (F5).
- Scalars: complex, as usual in this field. The real case follows: if $E\subset L^1_{\mathbb R}(G)$ is isomorphic to $L^1_{\mathbb R}(G)$, then $E+iE$ is isomorphic to $L^1_{\mathbb C}(G)$ and
  translation invariant; if $P$ is a projection onto $E+iE$, then $f\mapsto\operatorname{Re}(Pf)$ is a projection of $L^1_{\mathbb R}(G)$ onto $E$.
- Problem 6 of the same paper (Pisier's question on the complement of a Sidon set) was answered by Kalton and Pelczynski in 1997. It is a special case.

## 3. Step-by-step check of the frozen proof

Every item was derived again by hand, twice, without use of the text of the first audit. "Attack" says what I tried.

| No. | Statement | Attack | Result |
|---|---|---|---|
| 1 | $\overline{B(\Gamma)}$ is a closed, translation invariant algebra, invariant under $f\mapsto f^-$ and complex conjugation; $1_E\in\overline{B(\Gamma)}$ for $E\in\mathcal A$; so $A\subset\overline{B(\Gamma)}$ | complement, product, uniform limit | OK |
| 2 | $S$, density of $\dot\Gamma$, sets $[E]$ | every clopen set is a finite union of basic sets; $[E]=\emptyset$ iff $E=\emptyset$ | OK |
| 3 | 1.1 orbits are relatively weakly compact | nets instead of sequences; diagonal over $n$ (Tychonoff for a countable product of weak* compact balls); weak* in $L^\infty(\lvert\mu_n\rvert)$ gives weak in $L^1(\lvert\mu_n\rvert)$ because the measures are finite; $\|\mu_n\|\to\infty$ does no harm | OK |
| 4 | 1.2 $S$ is countable | the weak closure of $\mathcal O$ is weakly compact, so weak = pointwise topology there; Mazur; $\ge1$-separated set in a separable space. For uncountable $\Gamma$ the claim is false in general ($B=\{0\}$), and 5.1, 5.2 avoid this | OK; countability of $\Gamma$ is needed and is enough |
| 5 | 1.3 $f_q\in A$, $p(f_q)=q(f_p)$ | every subnet has a weakly convergent subnet with the pointwise limit $f_q$; the last step needs $f_p\in A$, which is proved | OK |
| 6 | addition: commutative, separately continuous, associative; $x+p$; $-p$; $-(p+q)=(-p)+(-q)$ | associativity by density in three steps; $-p$ is defined because $A$ is invariant under $f\mapsto f^-$ | OK |
| 7 | 1.4 rank | limit ordinals; Baire; the first empty index for $[E]$ is a successor by compactness; points of top rank form a compact discrete set | OK |
| 8 | Lemma 1 (a), (b) | only translations by $y\in\Gamma$ are used as homeomorphisms | OK |
| 9 | Lemma 2 | all four sign patterns; $\Sigma\in\mathcal A$ from the clopen set $\{q:q+p\in U\}$; (2.1); the uniqueness of $p$ in $[H]$ uses commutativity and Lemma 1(b) for the pair $(p,q)$ and then $y\in H$ | OK |
| 10 | Proposition 3 | the minimum of a nonempty set of ordinals; $B\triangle C\ne\emptyset$ because $B\notin\mathcal R(\Gamma)$; $E'\ne\emptyset$ for the same reason, so $\rho(E')$ is defined also if $\alpha=0$; $E\mapsto[E]$ is a Boolean isomorphism | OK |
| 11 | $p\notin\dot\Gamma$ | (2.2) with $x=-y$ | OK |
| 12 | Proposition 4, Case I | induction for all $w$, all signs; (I.1), (I.2); $\widehat P_a(-x_j)=0$ by $\overline{ia_j}=-i\overline{a_j}$; $\widehat P_a(0)=1-i$ | OK |
| 13 | Proposition 4, Case II | $x_0$ exists; $\langle t_1,\dots,t_k\rangle$ finite; both conditions of $(W'_{k+1})$, also for $J=\emptyset$ | OK |
| 14 | (A): all other $\gamma\in E$ have $\widehat P_a(\gamma)=0$ | the spectrum of $P_a$ consists of words; words with two or more letters lie outside $E$ | OK |
| 15 | (B) with constant 3 | $(1+\sqrt2)^{1/2}\le\sqrt3$; $\mathbb E\lvert\sum b_j\epsilon_j\rvert^4\le3(\sum\lvert b_j\rvert^2)^2$ for complex $b_j$; Hoelder | OK |
| 16 | Proposition 5, Step 1 | Weierstrass on $[1,\|\mu\|^2]$ with $q_n(0)=0$ | OK |
| 17 | Step 2, $D=B\setminus C$ | $\nu=\kappa*\mu$; spectrum of $\nu*P_a$; $\sqrt n\le6\|\nu\|$ | OK |
| 18 | Step 3, upper and lower estimate, $M=2(1+\|\kappa\|)+2$ | words in $B\cap C$ are killed by $\delta_0-\kappa$, words outside $B\cup C$ by $Q$; $x_0\in B$ and $x_0\notin B$ | OK |
| 19 | 5.1 (a), (b), (c) | isometric embedding of the quotient: $\|f-m_N*h\|\le\|f-h\|$ | OK |
| 20 | 5.2 | $n(\Gamma_0)$ monotone, bounded (countable union of countable groups), weak* cluster point | OK |
| 21 | 5.3 Theorem 1 | "exactly one": $L^1(G)$ is weakly sequentially complete | OK |
| 22 | 5.4 proof of (F2) | closed graph; $\|T\|^2\le\|\sum c_\gamma e_\gamma\|_Y$; Hahn-Banach; image of $\sigma$ under $t\mapsto-t$ | OK |
| 23 | (F3) = Kalton-Pelczynski, Proposition 2.2 | statement and hypotheses read; both printed proofs checked (Section 4) | OK |
| 24 | (F3') = Kalton-Pelczynski, Theorem 3.1 and Corollary 4.4 | statements read; needed only for (2)$\Rightarrow$(1), not for Problem 5 | OK |
| 25 | 5.5 Theorem 2 and Problem 5 | both invariants pass to complemented subspaces and to isomorphs | OK |

**No error and no gap found.**

## 4. The quoted theorem (F3)

Statement (read in the arXiv version and in the journal version, Math. Ann. 309 (1997) 135-158; the numbers are the same in both): "Let
$Q:L^1(\mu)\to E$ be a surjection. Assume that the measure $\mu$ is finite and $E$ contains a subspace, say $E_1$, isomorphic to $c_0$. Then $\ker Q$ is
uncomplemented in $(\ker Q)^{**}$." The hypotheses are met: Haar measure is finite, $Q$ is onto. Both printed proofs are correct. Blemishes without
consequence: in Proposition A the norm of the extended operator is bounded by $\|p\|+2$ where the argument gives a constant like $1+2\|p\|$; the
proof of Corollary 4.4 quotes Lemma 4.2 where Lemma 4.1 seems to be meant.

**A direct proof in the present case** (this is Kwapien's argument, simplified; I suggest it for the paper, because then Problem 5 needs only
Grothendieck's theorem). Let $X=L^1_\Lambda(G)$, $\|\sum a_jQ(e_{x_j})\|\le M\max|a_j|$, and let $\pi:X^{**}\to X$ be a projection. Take disjoint $I_k\subset\mathbb N$ with $|I_k|=k$,
$u_k=\sum_{j\in I_k}e_{x_j}$ and $T:c_0\to L^1(G)/X$, $T\delta_k=Q(u_k)$; $\|T\|\le M$. By Grothendieck's theorem $T^*:X^\perp\to\ell_1\subset\ell_2$ is 2-summing, so it has a bounded
extension $\tilde T:L^\infty(G)\to\ell_2$. For $\phi\in X^\perp$, $\langle\tilde T^*\delta_k-u_k,\phi\rangle=0$. So $\tilde T^*\delta_k-u_k\in X^{\perp\perp}=X^{**}$, and
$f_k:=u_k+\pi(\tilde T^*\delta_k-u_k)\in L^1(G)$, $f_k-u_k\in X$. For finitely supported $c$ the element $\sum c_kf_k$ does not change if $\sum c_ku_k$ is replaced by another
representative of $T c$; so $\|\sum c_kf_k\|\le C\|c\|_2$. Hence $f_k\to0$ weakly, and $(f_k)$ is equi-integrable. Let $\psi_k=k^{-1}\sum_{j\in I_k}\overline{e_{x_j}}$. Then
$\|\psi_k\|_\infty\le1$, $\|\psi_k\|_2\to0$, so $\int f_k\psi_k\to0$. But $\int f_k\psi_k=k^{-1}\sum_{j\in I_k}\widehat f_k(x_j)=1$, because $x_j\notin\Lambda$. This is a contradiction. $\square$

## 5. The shorter form of Sections 3 and 4 (own verdict: VALID)

| No. | Statement | Attack | Result |
|---|---|---|---|
| S1 | the ultrafilter $\mathcal U$ | exists (density of $\dot\Gamma$); no finite set is in $\mathcal U$ since $p\notin\dot\Gamma$ | OK |
| S2 | $I$, $K_s$, $T\in\mathcal U$ | distinct cosets are disjoint, so $K_s$ is unique; $I=\emptyset$ and $r=0$ ($C=\emptyset$ or $\Gamma$) are allowed | OK |
| S3 | (3.1) | from $(W_k)$, (2.2), separate continuity and $[E]$ closed; $(W_{k+1})$ for all signs | OK |
| S4 | (3.2) | $f\pm H_s$ are cosets of $\Sigma_s$; for $s\notin I$ they are not in $\mathcal U$; finitely many | OK |
| S5 | (a) | largest index; $F_k=-F_k$ | OK |
| S6 | (3.3) | $s\in I$: coefficient sum 1 keeps $w$ in $K_s$; $s\notin I$: both sides false, for both signs of $\varepsilon_{k+1}$ | OK |
| S7 | (b) | $C$ is a Boolean combination of the $H_s$; the cases $D=B\setminus C$ and $D=C\setminus B$ | OK |
| S8 | (3.4) | $\int R_a=c_0(a)=1$ by (a); $c_\varepsilon(e^{i\theta}a)=e^{i\theta\sigma(\varepsilon)}c_\varepsilon(a)$; $\|P_a\|_1\le2$; $\lvert\varepsilon\rvert$ is odd; $x_j\notin W$ | OK. The $x_\varepsilon$ need not be different; this is not used |
| S9 | (3.5) | $g=P_\eta*g_\eta$; $48^{1/2}<7$ | OK |
| S10 | Proposition 5' | $D=C\setminus B$: $\sqrt n\le14\|\mu\|$; $D=B\setminus C$: $g_a\in L^1_\Lambda(G)$, constant 2; lower estimate | OK |
| S11 | Remarks (2), (3) | derived again | OK |
| S12 | combination with Sections 0, 1, 2, 5 | 5.1(b) is isometric, so the constant 2 holds for all $G$ | OK |

The short form is better than the original: no torsion cases, no $x_0$, no $\kappa$, an absolute constant. I recommend it for the paper. The average over $\theta$ is really needed:
in the tests, words with coefficient sum $-3,-2,-1,0,2,3$ lie on the wrong side for many sets.

## 6. The criterion of Host and Parreau (question on `NOTE-2.md`, Section 2.1)

**6.1. Is the credit right?** Yes, but it is not complete. The exact places:

- B. Host, F. Parreau, *Sur les mesures quasi-idempotentes et la fermeture de $\mu*L^1$*, Seminaire sur la geometrie des espaces de Banach (Ecole Polytechnique) 1977-78,
  exposes XXI-XXII (28 April - 5 May 1978), 19 p.: **Proposition 5** (p. 9): for the Fourier spectrum of a quasi-idempotent measure $\mu$ to be a Cohen set it is
  enough that for $\chi\in\overline\Gamma$ and idempotent $\eta$: if $|\chi|^2\mu$ and $|\chi|^2\eta$ have the same Fourier spectrum, then $\widehat\mu(\chi)$ and $\widehat\eta(\chi)$ are both zero or both
  nonzero. **Corollaire 1** (p. 12): if $E$ and $\Gamma\setminus E$ are quasi-Cohen, then $E$ is a Cohen set.
- J.-F. Mela, *Le calcul sur les caracteres de l'algebre M(G) et le probleme "$\mu*L^1$ ferme ?"* [d'apres les travaux de B. Host et F. Parreau], Sem. Bourbaki 1978/79, exp. 534 (February 1979), pp. 151-169:
  **Theoreme 4 ("Lemme du $|\chi|^2$")**, p. 161: the same criterion for $\varepsilon$-quasi-idempotent measures. On pp. 164-165 Riesz products are built from a sequence $\gamma_n\to\chi$.
- B. Host, F. Parreau, *Sur un probleme de I. Glicksberg: les ideaux fermes de type fini de M(G)*, Ann. Inst. Fourier 28 (1978), no. 3, 143-164: Lemmes 1-3, Theoreme 1. Here the
  critical idempotents and **Riesz products over a sequence $\gamma_n\to\chi$** are already combined.
- B. Host, J.-F. Mela, F. Parreau, *Analyse harmonique des mesures*, Asterisque 135-136 (1986): Ch. III (quasi-idempotent measures, quasi-Cohen sets: Definitions 1 and 4,
  pp. 82-83; Lemme 2, p. 88; Theoreme 8, p. 112); Ch. IV, Section 7: **Lemme 10** (Host, Parreau), p. 158, Exercice (7.2.16), p. 161, Theoreme 10, pp. 161-162, Corollaire, p. 163.

I found no statement about $c_0$ in $L^1/L^1_\Lambda$ and no mention of Problem 5 in these texts.

**6.2. Does the criterion with a few lines give Theorem 1? Yes.** Notation: $\overline\Gamma$ is the closure of $\Gamma$ in the spectrum of $M(G)$. Its elements are generalized characters
$\chi=(\chi_\nu)$, $|\chi_\nu|\le1$; products and conjugates of elements of $\overline\Gamma$ are in $\overline\Gamma$, and the multiplication is separately continuous. ($\Gamma$ is written multiplicatively here.)

*Step 1 (the criterion).* Let $\Lambda$ be quasi-Cohen with $\mu$, $B=\Gamma\setminus\Lambda\notin\mathcal R(\Gamma)$. The values of $\widehat\mu$ on $\overline\Gamma$ lie in $\{0\}\cup\{|z|\ge1\}$. By Lemme 10 (here "$\sim0$" is "$=0$") one of
the implications (7.2.9), (7.2.10) fails for some $\chi\in\overline\Gamma$. (7.2.9) cannot fail: if $\widehat\mu(\chi|\chi|^{2m})=0$ for all $m\ge1$, then
$\widehat\mu(\chi)=\lim_n\int\overline{\chi}\,(1-(1-|\chi|^2)^n)\,d\mu=0$ by dominated convergence. So (7.2.10) fails: there is $\chi\in\overline\Gamma$ with
$$\widehat\mu(\chi)=0,\qquad|\widehat\mu(\chi|\chi|^{2m})|\ge1\quad(m\ge1).\tag{6.1}$$
Hence $\chi\notin\Gamma$. (The same $\chi$ comes from Proposition 5 of the seminar: $\widehat\eta(\chi)=\widehat\eta(\chi|\chi|^{2m})$ for idempotent $\eta$.)

*Step 2 (the sequence).* Choose $x_1,x_2,\dots\in\Gamma$ near $\chi$, one after the other, with $x_{k+1}\in B$, $x_{k+1}\notin F_k=\{\prod_{j\le k}x_j^{\varepsilon_j}\}$, such that for all $k\ge0$:

- $(H_k)$ $|\widehat\mu(x_\varepsilon\chi^a\overline\chi^b)|\ge1$ for all $\varepsilon\in\{-1,0,1\}^k$ and all integers $a,b\ge0$ with $\sigma(\varepsilon)+a-b=1$ and $|\varepsilon|+a+b\ge3$.

$(H_0)$ is (6.1). For the step replace one factor $\chi$ or $\overline\chi$ by $x_{k+1}$ or $\overline{x_{k+1}}$: for each $(\varepsilon,a,b)$ this is possible for all $x_{k+1}\in\Gamma$ in a neighbourhood of $\chi$, by
separate continuity and because the values lie in $\{0\}\cup\{|z|\ge1\}$. For fixed $\varepsilon$ the pairs $(a,b)$ are $(a_0+m,b_0+m)$, $m\ge0$; since $|\chi_\mu|^{2m}$ converges in $L^1(|\mu|)$ for $m\to\infty$, the
values for two large $m$ differ by less than $1/2$, uniformly in $x_{k+1}\in\Gamma$, so they are both 0 or both not 0. Hence finitely many $m$ are enough. $x_{k+1}\in B$ and $x_{k+1}\notin F_k$ hold near $\chi$,
because $\widehat\mu(\chi)=0$ and $\chi\notin\Gamma$.

*Step 3.* $(H_k)$ with $a=b=0$ says $W\subset\Lambda$ ($W$ as in the short form), and $x_\varepsilon\ne1$ for $\varepsilon\ne0$. So (3.4) of the short form gives $\|\sum a_jQ(e_{x_j})\|=\|Q(P_a)\|\le2\max|a_j|$. $\square$

This proof holds for every compact abelian $G$. It needs no countability, no Section 1, no 5.1, no 5.2. I also checked the proof of Lemme 10 in the book ((a) to (e), with Theoreme 9 there):
correct. **So Theorem 1 has a second proof that is independent of Sections 1 and 2.** This makes the positive verdict safer. Conversely (2.2) gives (6.1) for the point $p$:
$1_C(p+m(p-p))=1_C(p)$ for $C\in\mathcal R(\Gamma)$, and $p+m(p-p)\notin[E]$, so $1_B(p+m(p-p))\ne1_B(p)$.

**6.3. How should the paper say it?** Not in a remark at the end, but in the introduction, and with the deduction as a remark or short section. Proposed text:

> **Relation to the work of Host and Parreau.** The structural half of Theorem 1 is essentially due to B. Host and F. Parreau. Let $\widehat\mu=0$ on $\Gamma\setminus\Lambda$ and $|\widehat\mu|\ge1$ on $\Lambda$, and let $\overline\Gamma$ be the
> closure of $\Gamma$ in the spectrum of $M(G)$. Their criterion ([HP1, Proposition 5]; [HMP, Ch. IV, Lemme 10, p. 158]) says: if $\Lambda$ is not in the coset ring, then there is $\chi\in\overline\Gamma$ with
> $\widehat\mu(\chi)=0$ and $|\widehat\mu(\chi|\chi|^{2m})|\ge1$ for all $m\ge1$. A sequence $x_j\to\chi$ in $\Gamma$ and the averaged Riesz products of Section 4 then give Theorem 1 for every compact abelian group; we write out this
> short deduction in Section X. Riesz products over such a sequence are already used in [HP2]. We did not find Theorem 1, or a connection with Problem 5, in these papers. The proof in Sections 2-4 is
> self-contained and does not use generalized characters.

In the abstract one clause is enough: "a main step is close to a criterion of Host and Parreau (1978)".

## 7. Does the argument prove too much?

| Test | What happens | Result |
|---|---|---|
| $\Lambda$ a Cohen set | Proposition 3 cannot start ($B\triangle C=\emptyset$ for $C=B$). No other $C$ gives a point with (2.2): if $\emptyset\ne E\in\mathcal A\cap\mathcal R(\Gamma)$ and $p\in[E]$, then $x+p-p\in[E]$ for some $x$ (9.4 of `CONSTRUCTOR-2.md`, checked) | no contradiction |
| complements of Sidon sets | $C=\emptyset$, $c_0$ in the quotient: this is the theorem of Kalton-Pelczynski and Pisier | consistent |
| $\Lambda$ and $\Gamma\setminus\Lambda$ both quasi-Cohen | the proof gives that $\Lambda$ is a Cohen set, as Host and Parreau | consistent |
| $\mathbb N\subset\mathbb Z$ ($H^1$) | $1_{\mathbb N}\notin\overline{B(\mathbb Z)}$ (double limits), $\mathbb N$ is not quasi-Cohen; Section 1 does not apply | consistent |
| $L^1/L^1_\Lambda$ of finite cotype | quasi-Cohen + finite cotype of the quotient $\Rightarrow$ Cohen. No counterexample known; agrees with Lefevre-Li, Corollary 4.3 | consistent |
| $\Lambda=\{w_A:\lvert A\rvert=2\}$ in the Cantor group | $1_\Lambda\in\overline{B(\Gamma)}$, but $p\in[C\setminus B]$ with $C=\Gamma$; $\Lambda$ is not quasi-Cohen; Step 3 does not apply | consistent |
| $1<p<2$ (Bourgain's counterexamples) | the proof breaks at three places: the products $R_a$ are not bounded in $L^p$ (their $L^p$ norms grow exponentially in $n$); (F1), (F2) use the GT property; $c_0$ is never a subspace of a quotient of $L^p$ | uses $p=1$ really |

## 8. Computations

One core, own programs in `audit2/`.

- `t1_types.py`: an executable version of Lemma 1, Lemma 2, Proposition 3 and Proposition 4 for the sets $B=\{x:\text{type}(x)\in D\}$ in $\Gamma=\bigoplus(\mathbb Z/m)$, where $S$ can be computed exactly. 15,512 sets
  (exponents 2, 3, 4, 5, 6, one or two sorts; six families complete). No failure; up to 3 corrections by cosets; both $p\in[B\setminus C]$ and $p\in[C\setminus B]$ occur.
- `t2_quotient.py`: $\|\sum a_jQ(e_{x_j})\|$ in $\{-1,1\}^N$ by linear programming. The norm is 1.0000 for all sequences of Proposition 3 with $p\in[B\setminus C]$ ($N\le10$). It grows in the negative controls (1, 1, 1.5, 1.5, 1.875; up to
  3.27) and in the case $p\in[C\setminus B]$ (1, 1, 1.5), as it must.
- `t3_short.py`: Proposition 4'(b) for 12,277 sets outside the coset ring, no failure; (3.4) in six finite groups with error $\le10^{-15}$, $\max\|P_a\|_1\le1.66$, $\max\|g\|_2/\|g\|_1\le1.29$ (bound 7).

These tests support the proof; they prove nothing.

## 9. Literature check and public wording

**9.1. Earlier answer to Problem 5?** None found. Searched: arXiv (64 queries), OpenAlex (papers that cite Kalton-Pelczynski 1997, Bourgain 1981, Lefevre-Li 2001, Kislyakov 2001), zbMATH ("quasi-Cohen": 8 items), Numdam,
Internet Archive full text, web search. *Caution:* two machine-made search summaries say that Kalton, Odell or Pelczynski "answered Problem 5 negatively in 1997". This is false. They answered Problem 6; in the
introduction Kalton and Pelczynski mention Problem 5 as Bourgain's question and treat only complements of Sidon sets.

*Added at 14:59 UTC* (five more web searches; new texts opened): D. Alspach, A. Matheson, J. Rosenblatt, *Separating sets by Fourier-Stieltjes transforms*, J. Funct. Anal. 84 (1989) 297-311 (zbMATH review only: both sets are assumed to be in the coset ring);
P. Lefevre, D. Li, H. Queffelec, L. Rodriguez-Piazza, *Some translation-invariant Banach function spaces which contain $c_0$*, Studia Math. 163 (2004), arXiv:0912.3133 (subspaces, not quotients of $L^1$); A. Acuaviva, *On complemented subspaces of $L_1[0,1]$*, arXiv:2609.17283
(15 September 2026; answers the question of Lindenstrauss and Rosenthal; no translation invariance, Problem 5 not mentioned). Lefevre-Li 2001 read again: no statement on $c_0$ in $L^1/L^1_\Lambda$ for general quasi-Cohen sets, no mention of Problem 5. Result unchanged: no earlier answer found.

**9.2. Theorem 1 before?** Not found as a statement. All ingredients were in print in 1997: Host-Parreau (1978, 1986), Lust-Piquard (1981) and Kwapien-Pelczynski (1980) for (F2), Kalton-Pelczynski (1997) for (F3). The link
between them seems to be new.

**9.3. Other work that must be cited.** Cheung, Hatami, Zhao, Zilberstein, *Boolean functions with small approximate spectral norm*, Discrete Analysis 2024:6, arXiv:2409.10634 (read: Definition 1, Theorem 2; the extension to all locally
compact abelian groups is left open there, p. 4). `NOTE-2.md` describes it correctly: for $\Gamma$ of exponent 2 it gives $\ell_\infty^n$ uniformly in the quotient, and with (F2), (F3') the answer to Problem 5 for these groups.

**9.4. What is standard in the proof?** Weakly almost periodic functions and the semigroup $S$; the Cantor-Bendixson rank (local rank of stable formulas); Lemma 2 is an elementary form of a folklore fact of stable group theory
(Ziegler, arXiv:math/0608433, Theorem 1); Riesz products; Rudin's inequality (3.5); the reduction to countable subgroups.

**9.5. Accepted public sentence:**

> Problem 5 has the answer yes: if $G$ is a compact abelian group and a translation-invariant subspace $E$ of $L^1(G)$ is isomorphic (linearly homeomorphic) to $L^1(G)$, then $E$ is complemented in $L^1(G)$. (AI-generated proof, checked by AI
> audits, not refereed. We found no earlier source for this statement; a main step is close to a criterion of Host and Parreau, 1978/1986.)

**9.6. Rejected sentences:**

- "Bourgain's complementation problem is solved." (Ambiguous: Problem 5 is one of several; the main problem of the 1981 paper was solved by Bourgain himself.)
- "First proof", "new theorem", "new structure theorem for quasi-Cohen sets" without the words "as far as we found" and without Host and Parreau.
- "Kalton and Pelczynski asked / answered Problem 5." (They answered Problem 6.)
- "If $E$ is isometric to $L^1(G)$ ..." (Much weaker than the theorem.)
- "Verified", "established", "proved" without "AI-generated, not refereed".
- "The answer was unknown even for the Cantor group." (It follows there from the literature of 2024 with a few lines; nobody seems to have said it.)

## 10. Comparison of `CONSTRUCTOR-2.md` with the frozen file

Lines 1-382 of `CONSTRUCTOR-2.md` are identical to `audit2/PROOF-frozen-1350.md` (`diff` shows only additions). Added are Section 8 (where it could fail), Section 9 (sanity checks), Section 10 (quoted theorems). They contain no new step of the
proof. I derived all statements of Sections 8 and 9 again: correct. **The verdict covers the file.** One wording point in Section 10: see fix 8.

## 11. Required fixes (frozen text and `CONSTRUCTOR-2.md`), with exact wording

All of them are corrections of credit, references or wording. If the paper takes their place, it is enough that the paper is right on these points.

1. **(F2), Section 0.** Old: "Known: Lust-Piquard, Publ. Math. Orsay 81-08 (1981), expose 6, Theoreme IV.1 (as reported in `AUDIT.md`); * Lefevre-Li, Colloq. Math. 89 (2001) 169-178, Theorem 2.1. A short proof is in Section 5."
   New: "Known: Lust-Piquard, Publ. Math. Orsay 81-08 (1981), expose 6, Theoreme IV.1 (metrizable $G$; she refers to Kwapien and Pelczynski, Math. Nachr. 94 (1980) 303-340); Lefevre-Li, Colloq. Math. 89 (2001) 169-178, Theorem 2.1. A short
   proof for all $G$ is in Section 5."
2. **5.4, title.** Old: "(for completeness; the argument of Lust-Piquard in the short form of `AUDIT.md`, A.1)". New: "(for completeness; the argument is that of Lust-Piquard)".
3. **Remark 1.** Old: "**What is new.** Theorem 1 and Theorem 2, (2)$\Rightarrow$(1) and (3)$\Rightarrow$(1). [...] No theorem of model theory is used." New: "**What is new, as far as I found.** The statements of Theorem 1 ($c_0$ in the quotient, with
   an absolute constant) and of Theorem 2, (2)$\Rightarrow$(1) and (3)$\Rightarrow$(1), the connection with Problem 5, and the self-contained proof. The structural step (Proposition 3) is not new in substance: it is close to a criterion of Host and
   Parreau (Remark 2). For groups $\Gamma$ of exponent 2 a finite, quantitative form of the dichotomy is due to Cheung, Hatami, Zhao and Zilberstein (Discrete Analysis 2024:6). Lemma 2 is an elementary form of a known fact of stable group theory
   (Ziegler, arXiv:math/0608433). Other ingredients are standard."
4. **Remark 2.** Old: "[...] They prove: if $\Lambda$ and $\Gamma\setminus\Lambda$ are quasi-Cohen, then $\Lambda\in\mathcal R(\Gamma)$. I found no statement about $c_0$ in $L^1/L^1_\Lambda$ there. An auditor should check this again." New: the text of 6.3 above. (The claim on
   the case "both quasi-Cohen" is correct: Corollaire 1, p. 12 of the seminar; Corollaire, p. 163 of the book.)
5. **Section 0, first line.** Add: "All spaces are complex. (The real case of Problem 5 follows by complexification.)"
6. **5.5, Problem 5.** Old: "Then $E$ is closed, $E$ is a GT space, [...]". New: "Then $E$ is complete, hence closed; $E$ is a GT space, [...]".
7. **Remark 4, fourth example.** Old: "Here the factor $\delta_0-\kappa$ in Step 3 is needed." New: "If the $a_j$ are independent and of infinite order, then $x_i+x_j\in A\subset B$, and the factor $\delta_0-\kappa$ in Step 3 is needed." (The author says this himself in 8.7.)
8. **`CONSTRUCTOR-2.md`, Section 10, Theorem 3.1 and Corollary 4.4.** Old: "every twisted sum $\ell_2\oplus E$ splits", "there exists a twisted sum $\ell_2\oplus E$ which does not split". New: "every twisted sum of $\ell_2$ and $E$ (exact sequence $0\to\ell_2\to Y\to E\to0$)
   splits", and in the same way in Corollary 4.4. (The source has a special symbol for twisted sums; with $\oplus$ the quotation has no sense.)
9. **Status line.** Old: "Status: complete proof, checked line by line by its author only. It needs a hostile audit and a blind reconstruction." New: to be written by the coordinator after all checks.
10. **Short form, Remark (1).** Old: "(F4) is still used in 5.3 and in Theorem 1 (i)." New: "(F4) is still used in 5.3."

Optional: replace the quotation of (F3) by the direct proof of Section 4.

## 12. The paper

**12.0 Versions.** v1 (14:09 UTC, sha256 `868908b8...`, copy `audit2/paper-seen-1427.tex`): the frozen Sections 0-2, 5 plus the short form; every proof read, no error; superseded. **v2 (14:35 UTC, sha256
`5195edb7942a7dc39fc52899da9b22c136cdfe368b6560cc9c11028a99c25f63`, copy `audit2/paper-seen-1436.tex`)**: new proof. It works for all $\Gamma$ at once, with the semigroup $T\subset L^\infty(|\mu|)$ and a quotient $S$ of it. It is not covered by the
verdicts on the frozen texts, so I checked it from the beginning: first pass 14:35-14:39, second pass 14:43-14:50, each time all steps derived again by hand. Later versions: see 12.7.

**12.1 Verdict lines (v2).** "Attack" says what I tried.

| Statement | Attack | Verdict |
|---|---|---|
| Section 1, real case | $E_{\mathbb C}=E+iE$ is closed and isomorphic to $L^1_{\mathbb C}(G)$; $f\mapsto\operatorname{Re}(Pf)$ maps $L^1_{\mathbb R}$ into $E$ and is the identity on $E$ | OK |
| Section 2: $T$, $\phi$, (2.1) | two-step argument for $hT\subset T$ (only separate continuity); $\phi$ is weak* continuous because $d\mu/d\lvert\mu\rvert\in L^1(\lvert\mu\rvert)$; $\mu=0$ allowed | OK |
| Section 2: equivalence, $S$, addition, $-p$ | congruence by a net $e_{y_i}\to f$ and the gap, also for conjugates; separating sets are saturated and clopen, so $S$ is Hausdorff; continuity through the quotient map; associativity | OK |
| Section 2: $\mathcal A$, $[E]$, $[B]$, (2.2) | $K$ clopen is the closure of its points $\dot x$; $E\mapsto[E]$ is a Boolean isomorphism; $\dot x\in[B]$ iff $\widehat\mu(x)=0$ iff $x\in B$ | OK |
| **Lemma 4** (a) | decreasing powers, dominated convergence, (2.2) | **VALID** |
| **Lemma 4** (b) | Zorn: $\pi(\bigcap L_i)=K$ for chains by compactness; $N$ is lower semicontinuous (weak* in $L^\infty$ implies weak in $L^2$ for finite measures); points of discontinuity are of first category without metrizability; nets; minimality used once; case $L=W$ | **VALID** |
| Rank | the first $\beta$ with $p\notin S^{(\beta)}$ is a successor; $S^{(\beta)}=\emptyset$ for some $\beta$ by cardinality | OK |
| **Lemma 5** (a), (b), (c) | nets; only the homeomorphisms $p\mapsto y+p$ are used; compactness for the maximum | **VALID** |
| **Lemma 6** | $p=p+e$, $e+e=e$, $\rho(e)=\alpha$, $p=y+e$ each derived; $V$ is open because $q\mapsto q+e$ maps into $S^{(\alpha)}$; $z+q=e=z+e$ for one common $z$ | **VALID** |
| **Proposition 7**, (3.1) | the sets $C\in\mathcal A$ with (3.1) form a Boolean algebra; converse: the cosets $-x+C$ for $\dot x$ near $p$ coincide | OK |
| **Proposition 7**, minimum | $(\alpha,d)$: well-order; $E\triangle H\ne\emptyset$; case $d=1$; $p'=p+p+q$ | OK |
| **Proposition 7**, end | $h=0$ on a set of positive measure; $1-(1-t)^n$ has no constant term; convergence in $L^1(\lvert\mu\rvert)$ | OK; so **Proposition 7 VALID** |
| **Proposition 8** | $Q_0$; finitely many points $q$ although infinitely many $(s,t)$; both signs $\eta$; (a) from the largest index; $p\notin\dot\Gamma$; $x_{n+1}\in B$ | **VALID** |
| Riesz products, (4.2) | $\int R_a=1$ needs only (a); repeated characters do no harm; elements of order 2 | OK |
| **Theorem 2** | only the easy half of Cohen's theorem is used; lower estimate; "exactly one" by weak sequential completeness | **VALID** |
| **Proposition 9** | $F\cap E^{**}=E$; $\tau$ well defined and bounded; $1$-summing, then $2$-summing with values in $\ell^2$, extension; $W^*\delta_k-u_k\in E^{**}$; equi-integrability; $x_j$ different | **VALID** (but see N3: my own argument) |
| **Theorem 10** | closed graph; $\|u\|^2\le\|\sum c_\gamma e_\gamma\|_Y$; separation of an open ball and a convex set; reflection of the measure | **VALID** (credit: N6) |
| **Theorem 3** | (1)$\Rightarrow$(2), (3) and (3)$\Rightarrow$(1) are complete; (2)$\Rightarrow$(1) quotes KP97, Theorem 3.1 and Corollary 4.4 (statements and printed proofs read, see 12.8: correct, relative to standard theorems) | **VALID** |
| **Theorem 1** | uses Grothendieck's theorem, Theorem 10, Proposition 9, Theorem 2; not KP97, not Cohen's theorem; all compact abelian $G$ | **VALID** |
| **Remark 11** | compared with HMP86, Lemme 10 (7.2.9), (7.2.10) and with HP78a, Proposition 5; the claim on $h'$ derived; the notation $\overline\Gamma(\mu)$ is that of HMP86, p. 88 | **VALID** (add Mela: N1) |
| **Remark 12** | derived with $\lvert\mu\rvert+\lvert\nu\rvert$; $\phi_\nu(h)=0$ iff $\phi_\mu(h)\ne0$ on $T$ | **VALID** |
| **Remark 13** | CHZZ24, Definition 1 and Theorem 2 read; finite subgroups, weak* compactness, Khintchine, $\ell_\infty^k$ with constant 4; the quotation from p. 4 is right | **VALID** (relative to CHZZ24 and KP97) |
| **Remark 14** | (1): $S=\{\dot x\}\cup\{\dot y\pm q\}\cup\{e,1+e\}$, ranks 0, 1, 2; pair $(1,1)$ for $C=2\mathbb Z$. (2): Drury, Prop. 2.2 of KP97; last sentence needs a small change (N4) | **VALID**, wording |

**Verdict on the paper, version 2: VALID WITH MINOR FIXES. The mathematics is correct as it stands; the fixes concern credit and wording only.**

**12.2 Programs for the new proof.** One core.

- `t4_paper_v2.py`: Lemma 4(a), Lemma 5(b), Lemma 6, (3.1), the lexicographic minimum of Proposition 7 (the pair must decrease in each step), $p+p+q\notin[E]$, "exactly one of $p$, $p+k(p-p)$ is in $[B]$", and the words of Proposition 8,
  with $S$ and the ranks computed exactly: 13,410 sets $B$ in groups of exponent 2, 3, 4, 5, 6 (six families complete), 12,604 of them outside the coset ring. No failure. Up to 8 corrections by cosets occur.
- `t5_paper_v2b.py`, part 1: the last step of Proposition 7 ($p\in[B]$). In groups of exponent 2, 3, 5, 7 one can decide by hand which sets $\Lambda=\Gamma\setminus B$ of this class are quasi-Cohen. For all 1,863 quasi-Cohen sets outside the coset
  ring, every point $p$ that the proof can choose is in $[B]$. For sets $\Lambda$ that are not quasi-Cohen, points $p\notin[B]$ do occur (the hypothesis is really used).
- part 2: the example of N2. Part 3: (4.2) for $B=2\mathbb Z\cup\{3^j\}$, $\{3^i+3^j\}$, $\{3^i-3^j\}$ in cyclic groups: coefficients right up to $2\cdot10^{-12}$, $\|P_a\|_1\le1.73$.

**12.3 Independence.** Two passages come from my own audit: the end of the proof of Proposition 7 and the proof of Proposition 9. The first one was found independently, with another proof (image measure and Weierstrass), in `BLIND-2B.md`, Lemma 1, and it
follows from a published lemma (N1). For Proposition 9 the statement is published (KP97, Proposition 2.2, two proofs, which I checked), but the short proof in the paper should be read by somebody else than me. The coordinator wrote at 14:43 UTC that he had read all
proofs of v2 line by line and found no gap, and the constructor derived Proposition 9 again at 14:55 UTC (`CHANGES-PAPER.md`, Section 6). So the point is settled.

**12.4 Provenance section.** I have now read `BLIND-2.md` and `BLIND-2B.md`. Both are complete proofs of Theorems 1 and 2 (with the facts (K1)-(K3) as quoted there). I read each of them once and noticed no gap; this was not a line-by-line audit. The attributions in the paper are right: Lemma 6 = Lemmas 7, 8 of the
first one; choice of $C$ = Lemma 9 there; $T$ and Proposition 8 = Section 2 and Proposition 2(b) of the second one. `BLIND-2B.md` contains a further proof of the criterion with idempotents instead of ranks; so there are now three proofs of Proposition 7
(ranks; idempotents; Host-Parreau).

**12.5 Required changes.**

- **N1 (credit).** The end of the proof of Proposition 7 ($\phi(h|h|^{2k})=0$ for all $k\ge1$ implies $\phi(h)=0$) follows from a lemma of Mela: HMP86, Chapitre III, Lemme 2, p. 88 (if $0<\varepsilon<1$, $\|\chi\|_\infty\le1$, $|\int\chi\,d\mu|\ge1$ and
  $|\int\chi|\chi|^{2k}d\mu|\le\varepsilon$ for $k\ge1$, then $\|\mu\|\ge C|\log\varepsilon|$; here it can be used for every $\varepsilon$). Add at the end of the proof: "(This last step also follows from a lemma of M\'ela \cite[Chapitre~III, Lemme~2, p.~88]{HMP86}.)"
- **N3 (Provenance).** Old: "[GATE: This audit found no error in the first version of the proof. It has not yet covered the present text.]" New: "This audit covered the first version of the proof and the present text and found no error; the two passages that it
  proposed itself were also read by the coordinating agent." (The second half only if this is true.)
- **N6 (credit).** Theorem 10 and its proof are due to Kwapien and Pelczynski. S. V. Kislyakov, *Banach spaces and classical harmonic analysis* (Handbook of the Geometry of Banach Spaces, vol. 1, 2001, 871-898; read as preprint ESI 711, 1999), Theorem 19
  (attributed to KwP80): $\Lambda$ is quasi-Cohen iff every multiplier $T_\varphi:L^1_\Lambda(G)\to L^2_\Lambda(G)$ has $\varphi\in\ell^2(\Lambda)$; the proof there is the proof of the paper (multipliers with $\varphi^2=\widehat p$, then Hahn-Banach), and $G$ is any compact
  abelian group. If $L^1_\Lambda(G)$ is a GT space, then $\sum_\gamma|\varphi(\gamma)|^2=\sum_\gamma\|T_\varphi e_\gamma\|^2\le\pi_2(T_\varphi)^2$, so the condition holds.
  *Introduction.* Old: "This is contained in a theorem of Lust-Piquard \cite[Expos\'e~6, Th\'eor\`eme~IV.1]{Or81}, who credits the main ideas to Kwapie\'n and Pe{\l}czy\'nski \cite{KwP80}; see also \cite[Theorem~2.1]{LL01}." New: "This follows at once from a
  characterization of quasi-Cohen sets by Kwapie\'n and Pe{\l}czy\'nski \cite{KwP80}, see \cite[Theorem~19]{Ki01}; see also \cite[Expos\'e~6, Th\'eor\`eme~IV.1]{Or81} and \cite[Theorem~2.1]{LL01}."
  *Title of Theorem 10.* Old: "[Lust-Piquard {\cite[Expos\'e~6, Th\'eor\`eme~IV.1]{Or81}}]". New: "[Kwapie\'n and Pe{\l}czy\'nski \cite{KwP80}; Lust-Piquard {\cite[Expos\'e~6, Th\'eor\`eme~IV.1]{Or81}}]".
  *After Theorem 10.* Old: "In \cite{Or81} and \cite{LL01} the group $G$ is metrizable. We give a short proof for all $G$." New: "In \cite{Or81} and \cite{LL01} the group $G$ is metrizable. For completeness we give the proof for all $G$; it is essentially the proof
  of \cite[Theorem~19]{Ki01}."
- **N7 (literature).** Old: "We had no access to MathSciNet and to Kislyakov's survey \emph{Banach spaces and classical harmonic analysis} (Handbook of the Geometry of Banach Spaces, vol.~1, 2001), and we could not read \cite{Do75}, \cite{KwP80} and
  \cite{Ru62}, which we cite after other sources." New: "We had no access to MathSciNet, and we could not read \cite{Do75}, \cite{KwP80} and \cite{Ru62}, which we cite after other sources. Kislyakov's survey \cite{Ki01} treats complemented spaces
  $L^1_\Lambda(G)$, quasi-Cohen sets and the results of \cite{KP97}, but it does not mention Problem~5; we have read only the preprint of 1999."

*State of these changes:* N6 and N7 are already done in the version of 14:45 UTC (sha256 `fb83d2d6...`, copy `audit2/paper-seen-1445.tex`), in slightly other words; I checked the new sentences against the preprint: right. This version differs from
v2 only in the literature paragraph, in the title and the sentence after Theorem 10, and in the new reference [Ki99]. No proof was changed, so the verdict lines of 12.1 cover it.

**12.6 Recommended changes.**

- **N2 (a stronger true statement).** Old: "The proof gives no bound for the norm of a projection in case (i) of Theorem~\ref{thm:dich} in terms of the norm of $\mu$, and it uses that $G$ is compact and abelian." In case (i) such a bound does not exist: let
  $\Lambda=\mathbb Z\setminus\{3^j:1\le j\le n\}$, let $P$ be the function $P_a$ of Section 4 for $x_j=3^j$ and $a_j=1$, and $\mu=\frac43(\delta_0-P)$. Then $\widehat P=1$ at the points $3^j$ and $|\widehat P|\le\frac14$ elsewhere, so (1.1) holds, and $\|\mu\|\le4$. A
  projection onto $L^1_\Lambda(\mathbb T)$ has norm at least $\|\delta_0-g\|=1+\|g\|_1$, $g=\sum_{j\le n}e_{3^j}$, and $\|g\|_1\ge\|g\|_2^3\|g\|_4^{-2}\ge\sqrt{n/2}$, because $\|g\|_4^4=2n^2-n$. New: "In case (i) of Theorem~\ref{thm:dich} the norm of a projection
  cannot be bounded in terms of the norm of $\mu$: for $\Lambda=\Z\setminus\{3^j:1\le j\le n\}$ there is $\mu$ with \eqref{eq:qc} and $\norm\mu\le4$, but every projection onto $L^1_\Lambda(\T)$ has norm at least $\sqrt{n/2}$. The proof uses that $G$ is compact and
  abelian." (Checked numerically for $n\le10$, `t5_paper_v2b.py`.)
- **N4 (Remark 14(2), last sentence).** Old: "The only place where our proof uses that $\hat\mu$ is exactly $0$ on $\Gamma\setminus\Lambda$ is the end of the proof of Proposition~\ref{prop:hp}." This is not literally true ((2.1) is used in this form everywhere). New:
  "Our proof uses only at the end of the proof of Proposition~\ref{prop:hp} in an essential way that $\hat\mu$ is exactly $0$ on $\Gamma\setminus\Lambda$. Elsewhere a gap between the values of $\abs{\hat\mu}$ on $\Lambda$ and on $\Gamma\setminus\Lambda$ is enough."
- **N5 (small).** Kwapien's argument is on pp. 10-12 of KP97 (arXiv), not only on p. 10. The inequality (2.2) is used in the same way in HMP86, p. 87.

**12.7 Later versions.**

| Version | SHA-256 of the .tex | What changed (complete `diff` read) | Verdict |
|---|---|---|---|
| 14:45 UTC, copy `audit2/paper-seen-1445.tex` | `fb83d2d66b7aaa5f9df5aa3a251384779273da14a79fde051bf140c2457d502a` | N6, N7; new reference [Ki99]. No proof changed | as v2 |
| **14:56 UTC, copy `audit2/paper-seen-1457.tex`** | `3f228b4025529e6e1eb39d992fb511656ed4dcee7a4418a53a82053d444dcac8` | N1, N3, N4, N5 done; N2 done as the new Remark 14(3); one sentence after (2.2) (HMP86, p. 87); short forms in the bibliography. No proof changed except for the added sentence of N1 | **VALID, no required change left** |

Checks for the version of 14:56: Remark 14(3) derived again (different sums, so $\int R_a=1$; coefficients $2^{1-|\varepsilon|}$; $\widehat\mu\in\{0\}\cup[1,\frac43]$; $\|\mu\|\le\frac43(1+2)=4$; $\|g\|_4^4=2n^2-n$; Hoelder): right. HMP86, p. 87 (proof of Lemme 1:
$\int|\gamma'-\gamma''|d|\mu|<1-\varepsilon$ implies that $\gamma\gamma',\gamma\gamma''$ lie in the same set) and p. 88 (Lemme 2) looked up again: right. The file compiles without warnings (9 pages); the text of the PDF in `papers/` is identical to that of my own compilation; no [GATE] is left.
Provenance: "The two passages that it had proposed were also checked by other AI agents" is right: the coordinator wrote at 14:43 UTC that he had read all proofs of v2 line by line, and `CHANGES-PAPER.md`, Section 6, item 8, says that the constructor derived the proof of
Proposition 9 again step by step at 14:55 UTC.
*Fourth complete reading (15:03 to 15:05 UTC), from the final text alone:* every step of Sections 2-5 and of Remarks 11, 12, 14 derived again by hand, without use of the earlier notes; Remark 13 relative to CHZZ24 and KP97. No error, no gap. The points that I tried hardest to break: the
congruence in Section 2 (nets and the gap), Lemma 4(b) without metrizability, the eventual equality of two nets at the same index in Lemma 6, the converse in (3.1), the case $d=1$ and $E\triangle H\ne\emptyset$ in Proposition 7, the finiteness of the set of points $sp-tp$ in
Proposition 8, $\int R_a=1$ with elements of order 2, and $F\cap E^{**}=E$ in Proposition 9.
Optional wording, Remark 12: "we do not claim that this one is simpler" can be read in two ways; better "we do not claim that ours is simpler".

**12.8 The quotation of KP97 in (2)$\Rightarrow$(1) of Theorem 3.** Theorem 3.1 there: for a surjection $Q$ of an $L^1$ space $F$ onto $X$, $\ker Q$ is a GT space iff every twisted sum $0\to\ell_2\to Y\to X\to0$ splits. The direction that is needed: if $\ker Q$ is
GT, then every operator $\ker Q\to\ell_2$ is 2-summing and extends to $F$; lift $Q$ to $\varphi:F\to Y$ (Lindenstrauss), extend $\varphi|_{\ker Q}$ to $v:F\to\ell_2$; then $\varphi-v$ factors through $Q$ and gives a right inverse of $Y\to X$. Correct. Corollary 4.4:
if $X$ contains $\ell_\infty^n$ uniformly, then a non-split twisted sum of $\ell_2$ and $X$ exists. The proof (pull-back of the twisted sums of Enflo-Lindenstrauss-Pisier along quotient maps $\ell_\infty^N\to\ell_2^n$, cotype 2 of $\ell_1^N$, $K$-convexity, Maurey's
extension theorem, then injectivity of $\ell_\infty^n$, Lemma 4.1 and Proposition 3.3) is correct. "Lemma 4.2" in the last line of the printed proof must be Lemma 4.1.

**12.9 Remark on norms (my own, not needed for the paper, not checked by anybody else).** N2 says that $\|\mu\|$ does not control the projection. But the Banach-Mazur distance does, by a compactness argument that gives no explicit bound:

> *There is a function $F:[1,\infty)\to[1,\infty)$ such that for every compact abelian $G$ and every closed translation invariant $E\subset L^1(G)$ that is $D$-isomorphic to a space $L^1(\nu)$ there is a projection of $L^1(G)$ onto $E$ of norm at most $F(D)$.*

*Step 1.* For $M\ge1$ and $k\in\mathbb N$ there is $L(M,k)$ such that for every quasi-Cohen $\Lambda$ with a measure (1.1) of norm $\le M$ either there is a projection onto $L^1_\Lambda(G)$ of norm $\le L(M,k)$, or there are $x_1,\dots,x_k\in\Gamma\setminus\Lambda$ with (a), (b)
of Proposition 8 for $n=k$, hence with (1.2) for $n=k$. Proof: otherwise there are counterexamples $(G_n,\Lambda_n,\mu_n)$ with no projection of norm $\le n$. Let $\Gamma^*,\Lambda^*$ be the ultraproducts for a free ultrafilter $\mathcal U$ on $\mathbb N$. The function $\lim_{\mathcal U}\widehat\mu_n$ on the
discrete group $\Gamma^*$ is the transform of a measure of norm $\le M$ (a limit of points $t_n\in G_n$ is a character of $\Gamma^*$), so $\Lambda^*$ is quasi-Cohen. In the proof of Proposition 7 the hypothesis $\Lambda\notin\mathcal R(\Gamma)$ is used only for $B\triangle C\ne\emptyset$, $C\in\mathcal C$. So either a
point $p$ exists; then Proposition 8 gives $x_1,\dots,x_k\in\Gamma^*\setminus\Lambda^*$ with finitely many conditions, which hold for the coordinates for $\mathcal U$-many $n$: contradiction. Or $B^*\in\mathcal C$, that is, $B^*$ is a Boolean combination of $r$ cosets from $\mathcal A$. Every set in $\mathcal A$ is a
finite Boolean combination of translates of $B^*$ and $-B^*$ (the corresponding clopen sets separate the points of $S$), so these cosets are ultraproducts of cosets in $\Gamma_n$, and for $\mathcal U$-many $n$ the set $\Lambda_n$ is the same Boolean combination of $r$ cosets. Then the
projection has norm at most $4^r$ for $\mathcal U$-many $n$: contradiction.
*Step 2.* If the statement is false for $D$, there are $E_n\subset L^1(G_n)$ with no projection of norm $\le n$. By the proof of Theorem 10 they have measures of norm $\le M(D)$. By Step 1 the quotients contain $\ell_\infty^k$ uniformly along a subsequence. The $\ell_1$-sum of these $E_{n_k}$ is
$D$-isomorphic to an $L^1$ space and is the kernel of a surjection of an $L^1$ space onto a space that contains $\ell_\infty^k$ uniformly. This contradicts KP97, Theorem 3.1 and Corollary 4.4. $\square$

*Consequence for the public texts:* do not list "a bound in terms of the Banach-Mazur distance" as open. Say "no explicit bound".

**12.10 `SHEET-TEXT-2.md` (14:45 UTC, sha256 `c94fd2bb...`).** Read. Label ("answered positively (AI-generated proof, audited by AI, not checked by a human)"), theorems, idea of the proof, credit, corrections of "Previous results" and the YAML lines agree with the paper and with what I checked. One change:
"What stays open", old: "The proof gives no bound for the norm of a projection onto \(E\) in terms of the Banach--Mazur distance of \(E\) and \(L^1(G)\)." New: "The proof gives no explicit bound for the norm of a projection onto \(E\) in terms of the Banach--Mazur distance of \(E\) and
\(L^1(G)\)." The [GATE] for the audit: "A hostile audit by a further AI agent found no error" is right for the paper of 14:56 UTC (12.7).
`NOTE-2.md` in its complete version (14:51 UTC, sha256 `3bb7f28c...`) read once: credit and places agree with what I checked. Its Section 5 asks whether a compactness argument gives the statement for all finite abelian groups with uniform constants: for quasi-Cohen sets
with $\|\mu\|\le M$ yes, by Step 1 of 12.9 (not explicit: $\Lambda$ is a Boolean combination of at most $r(M,k)$ cosets, or $x_1,\dots,x_k$ exist).

*Update 15:03 UTC.* The new version of `SHEET-TEXT-2.md` (sha256 `6cfd24c96b321a633d75dbcfe1906829c851424d389df70c977e5449875f0568`) was compared with the old one: the change above is entered, the [GATE] marks are removed, nothing else was changed in the mathematics. **I accept all
texts in it** (label "answered positively (AI-generated proof, audited by AI, not checked by a human)", YAML lines, README line). `NOTE-2.md` in the version `da18e9a3...`: the additions are right; I derived the remark on Speckhofer's sets again (the means $m_n$ of $1_\Lambda$ over
$\{A:\max A\le n\}$ satisfy $m_n=\frac12m_{n-1}+\frac12 1_S(n)$ and would converge if $1_\Lambda=\widehat\mu$; this is impossible if $S$ and its complement are infinite).

*Optional for the paper (N8, literature).* The paragraph "What was known" does not mention two partial results that are on the sheet: P. Lefevre, E. Matheron, O. Ramare, Acta Math. Hungar. 143 (2014) 75-80 (sets with prime frequencies), and T. Speckhofer, arXiv:2609.16735 (levels of the
Haar system, preprint). In both cases $L^1_\Lambda(G)$ is not isomorphic to $L^1(G)$. Neither paper is needed for the proofs, and the paper claims nothing that conflicts with them. A possible sentence: "For some special sets $\Lambda$ it was known that $L^1_\Lambda(G)$ is not isomorphic to
$L^1(G)$, for example for sets of integers related to the primes \cite{LMR14} and for sets given by levels of the Haar system \cite{Sp26}."

**12.11 `BYPRODUCTS-2.md` (not requested; it is not part of the paper).** Read in the version `22581cfe...` (copy `audit2/BYPRODUCTS-seen-1501.md`), every step derived again by hand once. **Theorems A, B, C and Facts 1-3: VALID** (relative to the paper; Theorem B also relative to KP97, Theorem 3.1 and
Corollary 4.4). This is one pass by one auditor; before publication a second reader should check Theorem C.

| Step | Attack | Result |
|---|---|---|
| Fact 1 (a gap is enough) | $\phi(T)\subset D_0\cup D_1$, distance $1-2\varepsilon_0$; congruence by nets; (2.2) with $1-2\varepsilon_0$; Lemma 4(b) uses only (2.2); Lemmas 5, 6 and (3.1) use only $S$; "exactly one of $p$, $p'$ is in $[B]$" holds for every $k$ with the same $p$, so (2.1) follows with $D=B$ or $D=A$; Proposition 8 with $[D]$ in place of $[B]$ | OK |
| Fact 2 | separating clopen sets, compactness | OK |
| Fact 3 | $\lim_{\mathcal U}e_{y_n}(t_n)$ is a character of the ultraproduct; Hahn-Banach, Riesz | OK |
| Transfer | "coset" is the first order property $K\ne\emptyset$, $x-y+z\in K$; Boolean combinations of internal sets | OK |
| Theorems A, B | the same argument as in 12.9 | OK |
| Theorem C, first part | $A$ is open and closed; $B(H)\subset B(H_{\text{discrete}})$; $\{n:A_n\text{ is a combination of }r\text{ cosets}\}\in\mathcal U$ is infinite; the cosets are open as combinations of translates of $\pm A_n$; tests: groups with fewer than $2^k$ elements, intervals in $\mathbb Z/N$, balls $B_k$ in $\mathbb F_2^k$ | OK |
| Theorem C, second part | no other word is equal to $x_j$ by (b), so $\mu*P=\sum e_{x_j}$; $e^{su}\le\cosh s+u\sinh s$; $\int\prod=(\cosh s)^k$ by (a); Hoelder | OK |
| Definition | agrees with Definition 1 and Remark 1 of CHZZ24 for $\mathbb F_2^n$ up to $k\pm1$ | OK |

Credit: for one infinite group and without uniformity, the statement for approximate idempotents is also in HMP86, Lemme 10 (it is stated for $\varepsilon$-quasi-idempotent measures, with "$\sim0$", "$\sim1$"), and in Mela's Bourbaki talk, Theoreme 4. So the new parts are the uniformity and the
elementary form with $x_1,\dots,x_k$; `BYPRODUCTS-2.md`, Section 7, says this. CHZZ24 ask the question on p. 4 ("with a proper generalization of the notion of affine connectivity") and in Section 4, first item. Six arXiv queries and one web search (15:00 UTC) found no later paper with such an
extension. Allowed wording: "a qualitative form, without explicit bounds, of the extension that they ask for, for abelian groups; as far as we found, new".

## 13. What I could not check

- MathSciNet reviews (no access). Google Scholar and Google Books (no usable answers).
- S. V. Kislyakov, *Banach spaces and classical harmonic analysis*, Handbook of the Geometry of Banach Spaces, vol. 1 (2001), 871-898. **Correction (14:47 UTC):** the first version of this section said that I had no access. The coordinator
  pointed out that the preprint (Erwin Schroedinger Institute, preprint ESI 711, 4 June 1999) is on the disk (`targets/bidisc-cotype/refs/esi711_kislyakov.txt`). I read its Sections 1-4, 7, 8, 11 and 14-17 and its bibliography
  and searched the whole text for "problem", "question", "open", "complemented", "quasi", "$c_0$". Result: **Problem 5 is not mentioned** (Bourgain's Compositio paper is not in the bibliography), and there is **no statement about $c_0$ in
  $L^1/L^1_\Lambda$ for general quasi-Cohen sets.** Relevant are: Theorem 2 ($L^1_E(G)$ is complemented in $L^1(G)$ iff $E$ is in the coset ring); Theorem 15 (Kalton and Pelczynski; "the question about this had been circulating for some time
  before that" is about $L^1_{\Gamma\setminus E}$ for Sidon sets $E$); **Theorem 19 (Kwapien and Pelczynski)**: $E$ is quasi-Cohen iff every multiplier $T_\varphi:L^1_E(G)\to L^2_E(G)$ has $\varphi\in\ell^2(E)$, with a proof for all compact abelian $G$.
  This is the source of (F2) and has consequences for the credit (Section 12, N6). Not checked: the printed chapter, which may differ from the preprint.
- S. Kwapien, A. Pelczynski, Math. Nachr. 94 (1980) 303-340: no access; known to me through Kislyakov's preprint (Theorems 16 and 19 there), Lefevre-Li, Lust-Piquard and Host-Mela-Parreau only.
- I did not check the proofs of standard theorems: Grothendieck's theorem, Sobczyk's theorem, the Lindenstrauss lifting principle, and (only for (2)$\Rightarrow$(1) of Theorem 3 of the paper) the theorems of Enflo-Lindenstrauss-Pisier (a non-split twisted sum of
  $\ell_2$ and $\ell_2$), Dvoretzky, Pisier ($K$-convexity) and Maurey (extension theorem) that Kalton and Pelczynski use.

## 14. Log

- 13:49 hash of the frozen file checked.
- 13:52 first pass through all steps by hand. (F3): both printed proofs checked.
- 13:58 `t1_types.py`; 14:00 `t2_quotient.py`.
- 14:12 `CONSTRUCTOR-2.md` compared with the frozen file; Sections 8 and 9 derived again.
- 14:13 message with the short form; `t3_short.py` finished at 14:14. Second pass through the frozen text finished.
- 14:17 to 14:25 seminar of Host and Parreau (exposes XXI-XXII) and Mela's Bourbaki talk read; third pass through both texts; first version of this report written.
- 14:28 first verdict sent. 14:27 to 14:33 paper v1 read. 14:35 paper v2 installed; first pass until 14:39; citations checked.
- 14:41 `t4_paper_v2.py`; `BLIND-2.md`, `BLIND-2B.md` read. 14:43 to 14:46 Kislyakov's preprint. 14:43 to 14:50 second pass; `t5_paper_v2b.py` at 14:49.
- 14:50 version of 14:45 compared with v2. 14:51 verdict on the paper sent. 14:52 KP97, Sections 3 and 4 checked; 12.9 and 12.10 written.
- 14:54 to 14:56 third complete reading of the paper: no error. 14:57 version of 14:56 compared, compiled and checked; 12.7 written; result sent.
- 14:58 to 15:00 five more web searches, three more texts opened (9.1): no earlier answer.
- 15:00 to 15:03 `BYPRODUCTS-2.md` checked (12.11); new versions of `SHEET-TEXT-2.md`, `NOTE-2.md`, `CHANGES-PAPER.md` compared.
- 15:03 to 15:05 fourth complete reading of the paper from the final text alone (12.7): no error. This report read from the beginning to the end.
