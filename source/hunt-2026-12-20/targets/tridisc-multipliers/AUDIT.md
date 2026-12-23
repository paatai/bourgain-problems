# P046, l^1-multipliers of A(D^3): hostile audit of CONSTRUCTOR.md

AI-generated audit, unrefereed, 22 December 2026.

- **Audited file:** `targets/tridisc-multipliers/CONSTRUCTOR.md` (151 lines, 10,250 bytes, file time 09:43 UTC), SHA-256
  `4a9f4bc277870739cc8e919d9d2c360ef0a8b70324f78036a8820f752d84b20a`. Read with it: `NOTE.md`
  (`6629ceb4abdc42966e1a19aa86400a7ce25d6838c0b5e04982734a6ec57ff585`) and `LOG.md`
  (`7554339a215597143a5a5fe9ae5c0f47efe4a6d99db8b93ed02f55679fc14ce4`). All three were unchanged at 11:06 UTC. Another worker is still
  active in this folder; this audit is about exactly these versions.
- **Question:** `problems/p046-l1-multipliers-d3-fold-riesz-projection/problem.tex` (SHA-256
  `330c4aca9a5c7ba93b765ad3ecbd181f4a291dd4892fcb7d5800bfcb18d08347`).
- **My files:** this file and the folder `audit/` (scripts `a1` to `a4` with their outputs; downloads in `audit/refs/`, which
  git ignores). I changed nothing else, committed nothing and posted nothing.

**Notation** (as in the claim). $T=\mathbb R/2\pi\mathbb Z$, $m$ is normalized Haar measure, $R_k$ is the Riesz projection
($n_k\ge0$) in the $k$-th variable, $K=R_1R_2R_3$ on $T^3$, $\|f\|_{1,\infty}=\sup_{s>0}s\,m(|f|>s)$. $M(A(D^3),\ell^1)$ is the set
of the $\ell^1$-multipliers $\lambda=(\lambda_n)_{n\in\mathbb Z_+^3}$, $\lambda_n\ge0$, with norm
$\|\lambda\|_M=\sup\{\sum\lambda_n|\hat f(n)|:f\in A(D^3),\ \|f\|_\infty\le1\}$.

---------------------------------------------------------------------------------------------------------------

## 0. Result

**The mathematics is correct: Theorems A and B and Corollary C are true and proved. They do not answer question (a) and they do
not answer question (b). The result is also cheap: the lemma that carries the proof has been in print since 1984.**

| Statement | Verdict | Was it known? |
|---|---|---|
| **Lemma 1**: the localized double projection $T_{ij}$ is of weak type (1,1) and bounded on $L^q$ | **VALID** | standard Calderón-Zygmund theory; Fournier 1979, Section 6, uses the same kind of multiplier |
| **Lemma 2**: $\Vert R_k\beta\Vert_p\le C\Vert\beta\Vert_{1,\infty}^{\theta}\Vert R_k\beta\Vert_q^{1-\theta}$ on $T^3$ | **VALID** | **known**: Corollary 4.2 of Bourgain 1984 with $\Omega=T^2$ |
| **Theorem A**: the inequality of Proposition 3 if $K[\alpha]$ has its spectrum in $\Lambda_c$ | **VALID** | not found as a statement; for one pair $(i,j)$ it is Corollary 4.2 applied to $T_{ij}\alpha$ |
| **Theorem B**: $\sum_{\Lambda_c}\lambda_n^2\le C(c)\Vert\lambda\Vert_M^2$ | **VALID** | not found as a statement; contains Fournier 1979, Theorem 5, for $N=3$ |
| **Corollary C**: question (a) is reduced to $\Sigma_c$ | **VALID**, with one false sentence in the proof | not found |
| **Questions (a) and (b)** | **NOT ANSWERED** | called open in every source read that speaks about $n\ge3$ |

**The three most serious issues**

1. **Neither question is answered, and the hard region is untouched.** $\Lambda_c$ is only a neighbourhood of three planes: with
   $n_i\approx2^{k_i}$ it is the set where two of the three $k_i$ differ by at most about $\log_2(1/c)$. On the rest,
   $n_1\gg n_2\gg n_3$ and its permutations, nothing is proved. The constant depends on $c$, and the claim does not discuss how.
   A constant independent of $c$ would be equivalent to a positive answer to (a) (Section 4.3).
2. **The novelty is thin, and the decisive source is not cited.** The claim credits Bourgain's one-variable Proposition 12, but the version
   with a parameter, which is Lemma 2, is also in print: Corollary 4.2 of Bourgain, Trans. Amer. Math. Soc. 286 (1984), the paper that the
   sheet itself cites for "Problem 2". With it, inequality (2) is one line, Theorem A is three lines, and Theorem B is Bourgain's own
   formal deduction. An expert would call this a remark. It must not be announced as a new method or as progress on the difficulty that
   Bourgain points at.
3. **Credits, baseline, small errors.** Proposition 3 and Corollary 4 are theorems of Kislyakov (1981); Bourgain says so on p. 282.
   Kislyakov 1981, Theorem 6, and Fournier 1979, Theorem 6, already give the inequality of Theorem B with an additional factor
   $\log N$ on $\max n_i\le N$; the claim does not mention them, so the reader cannot see that the gain is exactly this logarithm.
   One sentence in the proof of Corollary C and one in Remark (1) are false as written; both are harmless.

---------------------------------------------------------------------------------------------------------------

## 1. Claim as stated

```text
Lambda_c = { n in Z_+^3 : there are i != j with n_i >= 1, n_j >= 1 and c <= n_i/n_j <= 1/c }

Theorem A. Let 0 < c <= 1, 1 < p < q < infinity, 1/p = theta + (1-theta)/q. There is C = C(p,q,c) such that for every
alpha in L^q(T^3) for which K[alpha] has its spectrum in Lambda_c,
    ||K[alpha]||_p <= C ||alpha||_1^theta ||K[alpha]||_q^{1-theta}.

Theorem B. Let 0 < c <= 1. There is C = C(c) such that for every lambda in M(A(D^3), l^1)
    sum_{n in Lambda_c} lambda_n^2 <= C ||lambda||_M^2.

Corollary C (reduction of question (a)). For 0 < c <= 1 let Sigma_c be the set of n in Z_+^3 with all n_i >= 1 and with
n_i/n_j < c or n_i/n_j > 1/c for all i != j. If, for one value of c, every lambda in M(A(D^3), l^1) is square summable on
Sigma_c, then M(A(D^3), l^1) is contained in l^2(Z_+^3), i.e. the answer to (a) is yes.
```

The claim labels itself honestly: "PARTIAL-CLAIM ... questions (a) and (b) themselves are NOT settled".

---------------------------------------------------------------------------------------------------------------

## 2. Does it answer the question?

**Source.** Bourgain, "Some results on the bidisc algebra", Astérisque 131 (1985), read on page images. The numbers in the claim are
those of the original: Proposition 3 (p. 282), Corollary 4 (pp. 282-283), Proposition 12 (p. 288, one variable, with
$\|\alpha\|_{1,\infty}$ on the right). The question is on p. 283: "Curiously, the characterization of l^1-multipliers given in Cor. 4
seems unknown for the algebra A(D^3). The validity of Prop. 3 for the 3-fold Riesz-projection is not settled." He asks the same in
Trans. AMS 286 (1984), Section 6, Problem 2, with the names (a) and (b) interchanged; there he also asks whether the inequality holds for
at least one choice of $0<p<q<\infty$ and $\theta>0$.

| Sheet | What the claim proves | Answer? |
|---|---|---|
| (a) "Is every l^1-multiplier of A(D^3) square summable?" | Theorem B: square summable over $\Lambda_c$ only | **No** |
| (b) "Does the inequality hold for the threefold Riesz projection on T^3?" (for all $\alpha\in L^q$) | Theorem A: only if $K[\alpha]$ has no spectrum outside $\Lambda_c$ | **No** |

**Which $n$ are not covered?** After Corollary C exactly the set $\Sigma_c$: all three coordinates positive and no two of them
comparable, that is, six sectors of the type $n_1>n_2/c$, $n_2>n_3/c$. The coordinate planes are covered by the theorem for $A(D^2)$.

**How large is $\Lambda_c$?** Counting lattice points is misleading. $\Sigma_c$ has density $c^3$ in large cubes, so $\Lambda_{1/2}$
contains about 7/8 of all points. But multiplier problems of this type live on dyadic boxes, and among the $(M+1)^3$ boxes of
$[1,2^{M+1})^3$ only $O((1+\log(1/c))M^2)$ meet $\Lambda_c$: for $c=1/2$ this is 37% of the boxes for $M=20$ and 0.9% for $M=1000$
(`a1`). The part with three free scales is $\Sigma_c$.

---------------------------------------------------------------------------------------------------------------

## 3. Step-by-step check

**Lemma 1**

1. $\Psi(\xi)=\psi(\xi_1/\xi_2)$ on the open quadrant, 0 elsewhere, is $C^\infty$ on $\mathbb R^2\setminus\{0\}$ and homogeneous of
   degree 0. **OK.** Its support is a closed cone inside the open quadrant, so it vanishes near both boundary rays.
2. Differences of order $\le2$ of the restriction to $\mathbb Z^2$ are $O((1+|n|)^{-|\gamma|})$. **OK.** For $|n|\ge4$ the points used
   and their convex hull stay at distance $\ge|n|-2\ge|n|/2$ from 0. For $|n|<4$ the bound is trivial. (Seen also in `a2`.)
3. Weak type (1,1) and $L^q$ bounds on $T^2$. **OK.** I read Theorem 2.1 of Ruzhansky-Wirth (arXiv:1102.3988v3, p. 5): the number of
   differences is the smallest even integer larger than $\frac12\dim G$, which is 2 for $T^2$. Remark 2.9 treats tori.
4. (i) and (ii), the version with a free third variable. **OK.** For almost every $x_k$ the operator $T_{ij}$ on $L^q(T^3)$ acts on the
   fibre as the operator on $T^2$ (true for trigonometric polynomials, then by $L^q$ continuity). The weak type inequality may be
   integrated over the fibres because $m(|f|>s)$ is the integral of the fibre measures (Fubini) and the right side is an $L^1$ norm.
5. (iii) $T_{ij}K=R_kT_{ij}$. **OK.** Exact check on a box in `a1`.

**Lemma 2**

6. Formula (1), $\|u\|_1\le B/\Lambda$. **OK.** This is the critical point: $\|\cdot\|_{1,\infty}$ of the torus is not an integral of
   fibre quasi-norms. The proof does not need that. It uses one threshold $\Lambda$ for all fibres and only the distribution function of
   $\beta$ on the whole of $T^3$.
7. Measurability of $\tilde u$ and $\tau$. **OK.** $\tilde u=(I\otimes H)u$ with a bounded operator on $L^2(T^3)$; $u\in L^2$ because
   $\beta\in L^q$. For almost every $x'$ it is the conjugate function on the fibre.
8. $\tau(x',\cdot)\in H^\infty(T)$, $|\tau|=\min(1,\Lambda/|\beta|)$. **OK**, since $u\le0$ and $u(x',\cdot)\in L^2(T)$.
9. Step 1, $g=R_k[\bar\tau\beta]+R_k[(1-\bar\tau)g]$. **OK.** $\bar h\,\tau e_n$ has only positive frequencies for $n\ge0$, so its
   integral is 0. The integrability is there ($h\in L^q$, $\tau e_n\in H^\infty$).
10. Step 2. **OK**, constant $p/(p-1)$; $p>1$ is needed and assumed.
11. Step 3 (Kolmogorov). **OK.** $s=pq/(q-p)>1$ because $1/s<1/p<1$; $|1-e^z|\le\min(2,|z|)$ for $\operatorname{Re}z\le0$; the fibre
    bound is linear in $\|v\|_1$, so it can be integrated in $x'$. $C_s=sC_02^{s-1}/(s-1)$.
12. Step 4, exponents. **OK.** Both terms are $B^\theta G^{1-\theta}$ for $\Lambda=(B^{-1/q}G)^{q'}$; 20,000 random rational pairs
    $(p,q)$ in exact arithmetic, no failure (`a1`).

**Theorem A**

13. Step 1, inequality (2). **OK**, for every $\alpha\in L^q(T^3)$, without a condition on the spectrum.
14. Step 2, the union. **OK.** On $\Lambda_c$ one of the symbols is 1, so $(I-T_{12})(I-T_{13})(I-T_{23})g=0$, and the telescoping
    formula follows. The right side is really expressed by $\|\alpha\|_1$ and $\|K[\alpha]\|_q$: Lemma 1 (ii) is applied to $\alpha$
    itself, not to $g$, and $\|T_{ij}g\|_q\le C\|g\|_q$ is Lemma 1 (i). The coefficients of $\alpha$ outside $\mathbb Z_+^3$ are free.
    - *Remark (optional).* The proof gives more than the statement. With $S=I-(I-T_{12})(I-T_{13})(I-T_{23})$ it gives
      $\|SK[\alpha]\|_p\le C\|\alpha\|_1^\theta\|K[\alpha]\|_q^{1-\theta}$ for **every** $\alpha\in L^q$. So (b) is equivalent to the same
      inequality with $(I-S)K[\alpha]$ on the left side, which is the analogue of Corollary C for (b).

**Theorem B**

15. Hahn-Banach, Riesz, complex conjugation. **OK.** $\hat\nu(n)=\varepsilon_n\lambda_n1_F(n)$ on $\mathbb Z_+^3$; no control elsewhere, and
    none is needed.
16. Regularization with the product Poisson kernel. **OK.** $\|\alpha\|_1\le\|\lambda\|_M$, $\alpha$ is bounded, $K[\alpha]$ is a finite sum with
    spectrum in $F$.
17. $p=4/3$, $q=2$, $\theta=1/2$, Khintchine. **OK.** $c_0S^{2/3}\le C\|\lambda\|_M^{2/3}S^{1/3}$ gives $S\le C'\|\lambda\|_M^2$, and $C'$ does
    not depend on $F$. Khintchine is used for complex coefficients, which is fine.

**Corollary C and remarks**

18. Statement of Corollary C. **OK.**
19. First sentence of its proof: "Z_+^3 is the union of Lambda_c, Sigma_c and the set of the n with at most one nonzero coordinate".
    **ERROR (harmless).** For $c=1/2$ the point $(1,10,0)$ is in none of the three sets. The parenthesis that follows says this
    and repairs it; with "the three coordinate planes" the sentence is true (exact check in `a1`).
20. Remark (1), $d\ge3$. **OK.** The product symbol is smooth away from 0, and the multiplier theorem with more differences applies.
    Its last sentence is an **ERROR (harmless)**: for $d=2$ the set $E'=\{n_1\ge1\}$ gives Proposition 3 only for spectra in $n_1\ge1$.
    Bourgain's statement needs $E'=\mathbb Z_+$, $a=1_{[n_1\ge0]}$, which also satisfies the assumptions of the remark.
21. Remark (2). **Imprecise.** Besides the weak type (1,1), the $L^p$ and $L^q$ bounds of $T_{ij}$ are used (in Step 2 of Theorem A, and to
    have $T_{ij}\alpha\in L^q$).
22. The dependence of $C$ on $c$ is **not discussed**. See Section 4.3.

No step is marked GAP.

---------------------------------------------------------------------------------------------------------------

## 4. Is the partial result cheap?

**Yes. It does not follow from the two-dimensional theorem used as a black box, but it follows at once from the published proof.**

**4.1. As a black box: no.** For a fixed ratio $a/b$ in lowest terms, $f(w,z_3)\mapsto f(z_1^az_2^b,z_3)$ embeds $A(D^2)$ isometrically in $A(D^3)$.
So $\sum_{k,l}\lambda_{(ak,bk,l)}^2\le C\|\lambda\|_M^2$, with the constant of $A(D^2)$. For $c=1$ this is all of Theorem B. For $c<1$ there are infinitely
many ratios in $[c,1/c]$, and the sum over them is not controlled. A transference in the direction $(1,1,0)$ gives the inequality for the
half-spaces $\{n_1+n_2\ge0,\ n_3\ge0\}$, but in the duality argument nothing is known about $\hat\nu$ outside $\mathbb Z_+^3$. One has to
cut with $T_{12}$, and $T_{12}$ is not bounded on $L^1$. So one needs the inequality with $\|\cdot\|_{1,\infty}$ on the right.

**4.2. From the published proof: yes.** This inequality is in print. Bourgain, Trans. AMS 286 (1984), Section 4:

> COROLLARY 4.2. Let $\Omega$ be a probability space and $\phi$ be defined on $\Pi\times\Omega$ equipped with the product measure. Denote by
> $R_-^{(1)}$ the $R_-$-projection with respect to the first variable. Then
> $\|R_-^{(1)}[\phi]\|_p\le C\|\phi\|_{1,\infty}^\theta\|R_-^{(1)}[\phi]\|_q^{1-\theta}$.

Here $\Pi$ is the circle and $R_-$ is the projection on the negative frequencies; complex conjugation, and a shift of the frequencies by one if
necessary, gives the statement for $R_k$. Take $\Omega=T^2$ with the variables $x_i,x_j$, and $\phi=T_{ij}\alpha$. Since
$R_k[T_{ij}\alpha]=T_{ij}K[\alpha]$ and $\|T_{ij}\alpha\|_{1,\infty}\le C\|\alpha\|_1$, this is inequality (2) of the claim.

Bourgain uses 4.2 in the same way: with $\Omega=T$ and "the weak-type property of the Riesz projection" for the two-dimensional inequality
(Corollary 4.3), and with another weak type operator $Q_2$ in the second variable in the proof of Proposition 4.4. What is left for the claim is
the choice of $T_{ij}$ (a smooth homogeneous multiplier supported in the quadrant, the device of Fournier 1979, (17)-(19), p. 58) and a
partition for the union of three pairs.

**4.3. Trivial bounds.**
- Kislyakov 1981, Theorem 6 (p. 92), for every $n$: $\big(\sum_{\max k_i\le N}|a_k|^2\big)^{1/2}\le CK(n\log(Nn))^{1/2}$ if
  $\sum|a_k||\hat f(k)|\le K\|f\|_\infty$ on $C_A(T^n)$. The proof is soft ($p$-summing operators) and does not use analyticity. He calls it the
  best that he knows for $n\ge3$.
- Fournier 1979, Theorem 6 (p. 42), is uniform over translated dyadic chains $\bigcup_kJ_{\beta+k\gamma}$. About $(1+\log(1/c))\log N$ of these chains
  cover $\Lambda_c\cap[0,N]^3$, so this also gives Theorem B with a factor $\log N$.

Theorem B removes the factor $\log N$, on $\Lambda_c$ only. That is the whole gain.

- *Dependence on $c$.* $\bigcup_c\Lambda_c$ contains every $n$ with two positive coordinates. So Theorem B with a constant independent of $c$ is
  equivalent to a positive answer to (a). The proof as written gives a constant that grows like a power of $1/c$ (second differences of the
  symbol, `a2`). *My remark, a sketch that nobody has checked:* weak type constants on $\mathbb R^2$ do not change under
  $(\xi_1,\xi_2)\mapsto(2^m\xi_1,\xi_2)$, and restriction to $\mathbb Z^2$ should preserve them. Then each shell
  $2^m\le n_1/n_2\le2^{m+1}$ has a constant independent of $m$, and summation over the shells gives $C(c)=O(1+\log(1/c))$. For $c=1/N$ this is
  again the known bound $C\log N$ on the whole cube. The numbers in `a2` agree with this picture.

---------------------------------------------------------------------------------------------------------------

## 5. Computations

The claim contains no computation, and the verdict does not rest on the following. My scripts ran on one core, in floating point except `a1`.

| Script | What it tests | Outcome |
|---|---|---|
| `a1_exact.py` | exponents; covering in Corollary C; symbol identities; density of $\Sigma_c$ (exact arithmetic) | no failure, except that the union in the first sentence of the proof of Corollary C misses points (step 19) |
| `a2_weak_type.py` | weak $L^1$ quasi-norm of $T_{12}$ applied to Fejér kernels, frequencies up to 1024; differences of the symbol | bounded: 0.533, ..., 0.545 for $c=1/2$; the full $R_1R_2$ grows like $\log N$ (0.70 to 0.99) |
| `a3_l1min.py` | Theorems A and B for $\lambda=1_F$ on finite groups up to $36^3$, by $\ell^1$ minimization with lower bounds | $\lvert F\rvert^{1/2}/\Vert1_F\Vert_M\le1.20,\,1.27,\,1.32$ for $F=\Lambda_{1/2}\cap[0,B]^3$, $B=2,4,8$. No power to see a logarithm |
| `a4_lemma2_thmA.py` | Lemma 2: the decomposition of step 1, steps 2 and 3, and the ratio for one kernel against its exact limit; (2) and Theorem A on random measures | consistent; for $p=4/3$, $q=2$ the ratio grows to 3.40 at the last step and has the exact limit 3.55, so it stays bounded |

The scripts in `num/` are exploratory experiments for the full question (`LOG.md`, 07:22-08:20). I reran `rand3.py` from a copy
($m=3$, $N=3,\dots,9$): identical output. (For about five seconds this script used its default of 8 FFT threads.) They support nothing in
Theorems A to C, and the claim does not say that they do. I did not audit the reductions sketched in `LOG.md`.

---------------------------------------------------------------------------------------------------------------

## 6. Literature

**Is (a) or (b) solved? I found no solution.** Every source below that speaks about $n\ge3$ calls the question, or the related interpolation
problem for Hardy spaces on $T^n$, open; the latest one is from 2023.

**Is Theorem B known? I did not find it as a statement.** Its proof is an application of a published corollary (Section 4.2).

| Source | What I read | What it says |
|---|---|---|
| J. Bourgain, Astérisque 131 (1985), 279-298 | pp. 282-283, 288-289, page images | p. 282: "The following theorem and its consequences were proved by S.V. Kisliakov a few years ago". p. 289: Prop. 12 "clearly does not hold any more if R is replaced by the double Riesz-projection" |
| J. Bourgain, Trans. AMS 286 (1984), 313-337 | Sections 4 and 6, text version | **Corollary 4.2 = Lemma 2 of the claim.** Section 6, Problem 2: both questions |
| S. V. Kislyakov, Trudy MIAN 155 (1981), 77-94 (Russian) | introduction, pp. 87-93 | Theorems 4 and 5 and Lemma 4: the case $n=2$, by weak type in one variable and an outer function in the other. p. 91: unclear for $n\ge3$. pp. 91-92: Aleksandrov's example, why the weak type estimate gives no information for $n=3$. **Theorem 6: the $\log N$ bound** |
| M. Déchamps-Gondim, Sém. Bourbaki 623 (1984), Astérisque 121-122, 171-195 | p. 177 | question (a); "La réponse n'est pas connue pour n ≥ 3" |
| J. J. F. Fournier, Studia Math. 64 (1979), 33-63 | pp. 37-43, 58-59 | Cor. 2 (chains), Thm 5 (proper cones), **Thm 6**; Section 6: weak type (1,1) multipliers that vanish off $\mathbb Z_+^N$ and are $\ge1$ on $W$ |
| S. V. Kislyakov, Ann. Inst. Fourier 38:2 (1988), 147-183 | pp. 149-150, 155, 157 | p. 157: unknown for $(\mathbb Z_+)^n$, $n\ge3$; "for n=2 this inequality was proved by the author" |
| S. V. Kislyakov, Q. Xu, Algebra i Analiz 8:4 (1996), 75-109 (Russian) | introduction, pp. 96-98 | $K$-closedness for $T^2$; p. 77: for $n\ge3$ nothing is known about $(H^p(T^n),H^\infty(T^n))$ |
| S. V. Kislyakov, Oper. Theory Adv. Appl. 113 (2000), 135-149 | abstract, and Rutsky's description | Theorem 1: Hardy spaces in one variable combined with a Calderón-Zygmund **projection** in other variables. The nearest precedent. $T_{ij}$ is not a projection, so it does not contain Theorem A as stated |
| D. S. Anisimov, S. V. Kislyakov, St. Petersburg Math. J. 16 (2005) | Section 0.4 | infinite exponents unclear "even in dimension 3"; hope for "situations where one of the two CZO's that generate a double singular integral is somewhat similar to the Riesz projection" |
| S. V. Kislyakov, I. K. Zlotnikov, arXiv:1903.09959; O. Bakas, arXiv:2001.09368; A. Borovitskiy, S. V. Kislyakov, J. Math. Sci. (2022) | the passages on $n\ge3$ | "an open problem"; "still an open problem when d ≥ 3"; "It is unknown whether a similar statement is true for d > 2" |
| D. V. Rutsky, Zap. POMI 527 (2023), 155-182 (Russian) | complete | p. 158: the polydisc $n\ge3$ remains an open problem. Nothing on {two coordinates comparable} |
| H. Moyart, arXiv:2603.16793 and arXiv:2604.23864 (2026) | searched for several variables | noncommutative results for one circle variable |
| S. K. Ray, arXiv:2612.33651 (20 December 2026, unrefereed) | pp. 1-7 | von Neumann's inequality for three commuting contractions: a different question, no word on multipliers |
| S. V. Kislyakov, Dokl. Akad. Nauk SSSR 292 (1987), 29-33 (Russian); Algebra i Analiz 3:4 (1991), 1-77 (Russian survey); preprints ESI 710 (with T. W. Gamelin) and ESI 711 (1999) | the first one complete, the others by text search | nothing on $\ell^1$-multipliers of $A(D^3)$ or on three Riesz projections found; the scan of the 1991 survey searches badly |
| M. Ruzhansky, J. Wirth, Math. Z. 280 (2015), arXiv:1102.3988v3 | Theorem 2.1, Remark 2.9 | used correctly |

*Other names in the task.* Pisier's work on interpolation of $H^p$ I know only through Rutsky's text; of the book of Kislyakov and Kruglyak
(2013) I saw only the table of contents. Of P. Wojtaszczyk, Ann. Polon. Math. 36 (1979), 55-59 (multipliers from $H_p$ into $\ell_1$), and
R. C. Blei, Ann. Inst. Fourier 29 (1979) ($p$-Sidon sets) I saw only the abstracts; they are about other questions. I found no paper of Beaty,
Hajela or Beatrous on $\ell^1$-multipliers of $A(D^d)$.

*False lead.* One machine-written search summary says that Hajela proved $M(A(D^n),\ell^1)=\ell^2$. None of its links contains this, and it
contradicts every source in the table that speaks about $n\ge3$.

**Not accessible to me, and important:** two short notes of Kislyakov in the problem books, by their titles on exactly this subject:
"A substitute for the weak type (1,1) inequality for multiple Riesz projections", Lecture Notes in Math. 1043 (1984), 322-324, and "Weak type
substitute for Riesz projections on tori", Lecture Notes in Math. 1574 (1994), Problem 10.12, p. 434. Partial results like Theorem A could be
recorded there. Also the full text of Kislyakov 2000. Somebody should look at them before anybody writes "new".

---------------------------------------------------------------------------------------------------------------

## 7. Required fixes

1. Cite Bourgain 1984, Corollary 4.2, for Lemma 2, and present Theorem A as its consequence. (The proof of Lemma 2 may stay.)
2. Credit Proposition 3 and Corollary 4 to Kislyakov 1981; Bourgain 1984/1985 gave another proof.
3. State the known bounds: Kislyakov 1981, Theorem 6, and Fournier 1979, Theorems 5 and 6; say that the gain is the factor $\log N$ on $\Lambda_c$.
   Cite Fournier's Section 6 for the multiplier, and Kislyakov 2000 and Anisimov-Kislyakov 2005 as nearest work.
4. Proof of Corollary C, first sentence: replace "the set of the n with at most one nonzero coordinate" by "the three coordinate planes".
5. Remark (1), last sentence: $E'=\mathbb Z_+$ and $a=1_{[n_1\ge0]}$.
6. Remark (2): add the $L^p$ and $L^q$ bounds of $T_{ij}$.
7. Say that $C$ depends on $c$, and that a constant independent of $c$ would be equivalent to a positive answer to (a).
8. `NOTE.md`: "This is a new class of sets ..., so it is not constant-chasing" is too strong; write "a class of sets that I did not find in the
   literature; the proof is an application of Bourgain 1984, Corollary 4.2". The proof of "(b) implies (a)" is in Section 4 of `CONSTRUCTOR.md`, not in
   Section 5. Add Aleksandrov's example (Kislyakov 1981, pp. 91-92) to the known obstacles.

---------------------------------------------------------------------------------------------------------------

## 8. Label and public sentence

**Label for the sheet: OPEN, unchanged, for both questions.** The result may be recorded under "Our progress". By the wording of the README ("partial
progress by this project") a half disk would be possible; I advise against it, because a reader would take it as a step towards (a) or (b), and
this is a short corollary of a published statement in a region where the difficulty does not appear.

**The exact public sentence that I accept:**

> Both questions remain open; what is proved here is only the part where two of the three frequencies are comparable: for $0<c\le1$ every
> $\ell^1$-multiplier $\lambda$ of $A(D^3)$ satisfies $\sum\lambda_n^2\le C(c)\|\lambda\|^2$, where the sum is over all $n\in\mathbb Z_+^3$ that have two positive
> coordinates with ratio between $c$ and $1/c$ (the third coordinate is arbitrary), and for $1<p<q<\infty$ the inequality in (b) holds, with a constant
> that depends only on $p$, $q$ and $c$, whenever the threefold Riesz projection of $\alpha$ has its spectrum in this set; the proof is a short
> application of Corollary 4.2 in J. Bourgain, Trans. Amer. Math. Soc. 286 (1984), and of the weak type (1,1) of smooth homogeneous multipliers in
> two variables.

It may be followed by: "For (a), what is left is the set of $n$ with three positive coordinates, no two of which are comparable." Not acceptable:
"partially solves", "new method", "new" without the check named at the end of Section 6.

**Also useful for the sheet, independent of the claim:** the list of partial results on (a) lacks Kislyakov 1981, Theorem 6 (the $\log N$ bound on all of
$\mathbb Z_+^n$, the strongest general result that I found) and Fournier 1979, Theorem 6.

---------------------------------------------------------------------------------------------------------------

## 9. Verdict

**VALID WITH MINOR FIXES** (the list in Section 7), as a partial result. Theorems A and B and Corollary C are correct. Questions (a) and (b) of the
sheet are **not answered**, and the status of P046 stays OPEN.
