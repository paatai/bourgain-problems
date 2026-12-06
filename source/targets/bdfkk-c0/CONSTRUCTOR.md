# bdfkk-c0 -- CONSTRUCTOR report (constructor + literature check)

Project BOURGAIN72 (owner and author: Paata Ivanisvili). Worker file, written 2026-12-05 (PT). NOT AUDITED.

Tags used below.
- PROVED: complete proof written in this file from standard facts only. Per PROTOCOL nothing is final until
  targets/bdfkk-c0/AUDIT.md records a hostile audit and a blind reconstruction; read PROVED as "proof written, awaiting audit".
- CONDITIONAL: complete proof written in this file, assuming the incidence theorem
  **(IT) = M. Lewko, arXiv:2609.27023v3, Theorem 1, inequality (main-prime)** (unrefereed, Sep-Oct 2026; quoted in Section 2.1).
- CITED: taken from the literature at the stated location; not re-proved here.
- NUMERICAL: exact computer check (scripts and outputs in targets/bdfkk-c0/code/); evidence, not proof.
- FAILED: attempted, did not succeed.

Notation: p prime, F_p^* = F_p \ {0}, E(X,Y) = #{(x1,x2,y1,y2) in X^2 x Y^2 : x1 + y1 = x2 + y2}, bA = {ba : a in A}.

---------------------------------------------------------------------------------------------------------------

## 0. Results (one page)

**R1 (Theorem 1 + Corollary 1, Section 3) [CONDITIONAL on IT].** For every prime p, every nonempty A in F_p and every
nonempty B in F_p^*,

    sum_{b in B} E(A, bA)  <=  167 |A|^3 |B|^{1/2} + 8 |A|^3 + 2 |A|^2 |B| + 2 |A|^4 |B| / p,

and consequently, with M' := min(|A|, |B|, p/|A|),

    sum_{b in B} E(A, bA)  <=  179 * M'^{-1/2} * |A|^3 |B|.

For |A| >= |B| this is Bourgain's Theorem C (BDFKK Proposition 3) with **c_0 = 1/2 and implied constant 179**. There is
no splitting of B and no size restriction on A, B or p, so the case |B| > p/|A| is covered. The second display is also
BDFKK's extension to |A| < |B| (their display after Proposition 3) with c_0 = 1/2.

**R2 (Theorem 2 + Corollary 2, Section 4) [PROVED, unconditional].** Let m >= 2 and N >= m^2 be integers and p > N m^2 a
prime. Put A = {1, ..., N} and B = {x y^{-1} mod p : 1 <= x, y <= m, gcd(x, y) = 1}. Then 0 is not in B,
|A| >= |B| >= 0.355 m^2, min(p/|A|, |B|) = |B|, and

    sum_{b in B} E(A, bA)  >=  0.0744 |A|^3 |B|^{1/2}.

Hence Theorem C fails for every c_0 > 1/2.

**R1 + R2.** Conditionally on IT, the "best possible value for c_0" asked for in BDFKK Remark 6 is exactly c_0 = 1/2,
and it is attained. Unconditionally, c_0 <= 1/2.

**Dependence on unrefereed inputs.**
- R1 uses only IT. Lewko's arXiv versions are v1 22 Sep 2026, v2 29 Sep 2026 and v3 7 Oct 2026. He states that the
  four inequalities of his Theorem 1, including (main-prime), are formalized in Lean. I did not run that formalization;
  I read the main chain of his proof (Section 2.1).
- Miao-Xie arXiv:2609.35190v2 Theorem 1.2 (also unrefereed) gives R1 with an unspecified absolute constant instead
  of 167/179.
- R2 uses no outside input.

**Novelty (Section 5).**
- No source found that states c_0 = 1/2 over F_p, or sum_b E(A,bA) << |A|^3|B|^{1/2} over F_p, or c_0 <= 1/2.
- The best published exponent is **c_0 = 1/3**: Murphy-Petridis 2017 (Lemma 3 of arXiv:1701.01635), which
  Ford-Kutzarova-Shakan 2022 cite as "[MP, Lemma 13]". It is not 1/10430 as NOTE.md and P252 say. Earlier explicit
  values: 1/4 (Rudnev, reported in Petridis 2016, restricted range), 1/308 (Glibichuk 2011, for |B| >= |A|/4), 1/2240
  (Glibichuk 2011) and 1/10430 (Bourgain-Glibichuk).
- R2 refutes two written speculations. Ford-Kutzarova-Shakan (Acta Math. Hungar. 2022): "It is conceivable that
  $c_0$ may be taken to be any number less than 1." The BDFKK STOC 2011 version: "It is possible that c0 can be taken
  close to 1".
- R1 combines the Murphy-Petridis rich-line argument (the F_p version of Murphy-Roche-Newton-Shkredov over R) with the
  2026 sharp incidence bound. Expect experts to see it as a short observation once IT is accepted.

**Auditor: check these three first (Section 8).**
1. IT and Lemma 2.
2. Lemma 1 and the summation in Theorem 1, including the reduction to 179 M'^{-1/2} when |B| > p/|A|.
3. The example of Theorem 2: no wraparound mod p, distinctness of the ratios, the sizes, and the lower bound for
   E(A, (x/y)A).

---------------------------------------------------------------------------------------------------------------

## 1. Theorem C and BDFKK's question (verbatim)

### 1.1 BDFKK, arXiv:1008.4535v3 (29 May 2011); Duke Math. J. 159 (2011), no. 1, 145-185 [CITED]

Source: v3 TeX at /agent/work/arxiv/txt/1008.4535v3.txt, Section 4 "Some definitions and results from additive
combinatorics" (TeX line 929). TeX macros: `\Fp` = F_p, `\Fps` = F_p^*, `\cml` = c_0.

Definition of energy (TeX lines 960-963; `bA` is defined at line 940 as `$bA=\{ ba: a\in A \}$`):
> If $A,B\subset G$, we define the (additive) energy $E(A,B)$ of the sets $A$ and
> $B$ as the number of solutions of the equation
> $$a_1+b_1=a_2+b_2,\quad a_1,a_2\in A,\,b_1,b_2\in B.$$

Proposition 3 = Theorem C (TeX lines 1010-1015):
> \begin{prop}[{\cite[Theorem C]{Bo}}]\label{TheoremC} Assume $A\subset\Fp,
> B\subset \Fps$ with $|A|\ge |B|$. For some $\cml>0$,
> \be\label{bour1}
> \sum_{b\in B} E(A, bA)\ll \( \min(p/|A|,|B| \)^{-\cml}|A|^3|B|.
> \ee
> \end{prop}

[Bo] = J. Bourgain, "Multilinear exponential sums in prime fields under optimal entropy condition on the sources",
Geom. Funct. Anal. 18 (2009), no. 5, 1477-1502.

Remark 5 (TeX lines 1017-1020):
> An explicit version of Proposition \ref{TheoremC}, with $c_0=1/10430$,
> is given in \cite{BGlib}.

Extension to |A| < |B| (TeX lines 1022-1030):
> Note that if $|A|<|B|$, we may decompose $B$ as a disjoint
> union of at most $2|B|/|A|$ sets $B_j$ with $|A|/2< |B_j|\le|A|$ and apply
> \eqref{bour1}
> for each $B_j$. Hence
> \[
> \sum_{b\in B}E(A, bA) \ll
> \Big[\min\Big(|A|,|B|, \frac p{|A|}\Big)\Big]^{-\cml} |A|^3|B|.
> \]

**Remark 6 (TeX lines 1037-1040), the question:**
> \begin{remark} It would be interesting to find best possible value for $\cml$
> in Proposition~\ref{TheoremC}. The example $A=B=\{1,\dots,[\sqrt p]\}$
> shows that $\cml<1$.
> \end{remark}

The numbering was checked. The remark counter is global (`\newtheorem{remark}{Remark}`, TeX line 36), and Remarks 1-6
begin at TeX lines 326, 468, 476, 917, 1017 and 1037. Propositions 1-3 begin at lines 272, 407 and 1010.

### 1.2 STOC 2011 version [CITED]

J. Bourgain, S. J. Dilworth, K. Ford, S. Konyagin, D. Kutzarova, "Breaking the k^2 barrier for explicit RIP matrices",
Proc. STOC 2011, 637-644. Quoted from a text extraction of the paper, with line breaks joined.
> Proposition 1 ([5, Theorem C]). Assume A ⊂ Fp and B ⊂ F∗p, where | A| ≥ | B| . For some c0 > 0,

The display (20) after it is garbled in the extraction; it is the same inequality as (bour1). Then:
> Remark 2. An explicit version of Proposition 1, with c0 = 1/10430, is given in [8].

> Remark 3. It would be interesting to find best possible value for c0 in Proposition 1. The example A = B = { 1, . . . , [√p]} shows that c0 < 1.

From the introduction:
> It is possible that c0 can be taken close to 1, and this would give a much better constant ε ≈ 3 · 10− 7 .

The same paragraph states that this construction gives epsilon = c_0^2/2530000. The exponent of c_0 is garbled in the
extraction; the reading c_0^2 is consistent with 1/10430 giving their stated value epsilon ≈ 3.6·10^{-15}.

### 1.3 Bourgain's own wording of Theorem C: FAILED to read; secondary statements [CITED]

The publisher's page for GAFA 18 (2009) is closed access and blocked automated access. Two open metadata indices list
no open-access copy. **I could not read Bourgain's original statement.** Verbatim secondary statements follow.

(a) BDFKK Proposition 3 (Section 1.1), attributed to `\cite[Theorem C]{Bo}`.

(b) A. Glibichuk, "Average estimate for additive energy in prime field", arXiv:1107.4679 (2011), Section 1:
> In the paper [1] J. Bourgain proved the following result.
>
> **Theorem 1.** Assume $A\subset\mathbb{F}_{p},B\subset\mathbb{F}_{p}$ and $|A|=p^{\alpha},|B|=p^{\beta}$ with $\alpha\geqslant\beta$. Then
> $$\sum_{b\in B}E_{+}(A,bA)<C_{1}p^{c_{2}\gamma}|A|^{3}|B|$$
> where $\gamma=\min(\beta,1-\alpha)$ and $C_{1},c_{2}$ are absolute constants (independent on $\alpha,\beta$).

Two notes. As printed the bound is trivial, so the exponent must be -c_2 gamma (a sign typo). And
p^gamma = min(p^beta, p^{1-alpha}) = min(|B|, p/|A|), which matches BDFKK.

(c) J. Bourgain, A. A. Glibichuk, "Exponential sum estimate over subgroup in an arbitrary finite field". BDFKK's
bibliography lists it as a "preprint, 2010"; Ford-Kutzarova-Shakan list it as "J. d'Analyse Math., to appear".
Transcribed from page 10 of the scanned preprint (image saved at /agent/work/bdfkkc0/bg10crop-10.png):
> The Proposition 2 uses ideas and generalizes Theorem C from the paper of J. Bourgain [1].
>
> **Proposition 2.** Assume that $A \subseteq \mathbb{F}_q$, $B \subseteq \mathbb{F}_q$, $|A| = q^\alpha$, $|B| = q^\beta$, $\alpha \geqslant \beta$ and take an arbitrary $0 < \eta \leqslant 1$. Suppose further that for every nontrivial subfield $S \subset \mathbb{F}_q$ and every element $d \in \mathbb{F}_q$ the set $B$ satisfies the restriction
> $$|B \cap dS| \leqslant 4|B|^{1-\eta}.$$
> Then
> $$\sum_{b\in B} E_+(A, bA) \leqslant 13q^{-\frac{\gamma}{10430}}|A|^3|B|$$
> where $\gamma = \min\left(\beta, \frac{5215}{4}\beta\eta, 1-\alpha\right)$.

For q = p prime the subfield condition is vacuous. Taking eta = 1 gives gamma = min(beta, 1 - alpha), that is
c_0 = 1/10430 with constant 13.

(d) B. Murphy, G. Petridis, "Products of differences over arbitrary finite fields", arXiv:1705.06581, TeX lines 288-291:
> Namely, \cite[Theorem C]{Bourgain2009} states that there exists an absolute constant $\eta>0$ such that for sets $A, X \subseteq \F_p$ satisfying  $|A| |X| < p$, we have
> \[
> \sum_{\xi \in X} E(A, \xi A) \leq |A|^3 |X|^{1-\eta}.
> \]

(e) G. Petridis, "Products of differences in prime order finite fields", arXiv:1602.02142, Section 1:
> By virtue of Bourgain’s Theorem C, where it is further assumed that $|X|\leq|A|$ and the exponent of $|X|$ in the right hand side is $1-\delta$ for some unspecified absolute positive $\delta>0$, one could prove ...

(f) K. Ford, D. Kutzarova, G. Shakan, "Explicit RIP matrices: an update", Acta Math. Hungar. 168 (2022) 509-515,
arXiv:2108.01794v3, TeX lines 337-343:
> \begin{prop}\label{TheoremC}
> For some $c_0$, the following holds.
>  Assume $A,B$ are subsets of residue classes modulo $p$, with $0\not\in B$
>   and $|A|\ge |B|$.  Then
> \begin{equation}\label{bour1}
> \sum_{b\in B} E(A, b\cdot A) = O\( \left( \min(p/|A|,|B| \right)^{-c_0}|A|^3|B| \).
> \end{equation}
> \end{prop}

### 1.4 Normalization (NOTE check L1)

- [PROVED] For b != 0, E(A, bA) = #{(a1,a2,a3,a4) in A^4 : a1 + b a2 = a3 + b a4}. This is Lemma 1(b) below.
- [CITED] The sum runs over b in B, a subset of F_p^*, so 0 is excluded. Including b = 0 would add E(A, {0}) = |A|,
  which is harmless.
- [CITED] The hypothesis is |A| >= |B|. The claim is for all primes p and all such A and B, with c_0 > 0 and the
  implied constant absolute, i.e. independent of p, A and B.
- [PROVED] Since min(p/|A|, |B|) >= 1, any smaller positive exponent is admissible whenever c_0 is. So "best possible
  c_0" means the supremum c* of the admissible exponents. Below we show c* <= 1/2 unconditionally, and that c_0 = 1/2
  is admissible (conditional on IT).

---------------------------------------------------------------------------------------------------------------

## 2. Prime-field Szemerédi-Trotter theorems (verbatim) [CITED]

### 2.1 M. Lewko, "A Szemerédi--Trotter Theorem in Arbitrary Fields", arXiv:2609.27023

Versions: v1 22 Sep 2026, v2 29 Sep 2026, v3 7 Oct 2026. Unrefereed. The source used is the v3 TeX,
/agent/work/bdfkkc0/x_2609.27023v3/incidence-explicit-constants-revised.tex.

Setting (v3 TeX lines 49-54):
> Let $k$ be a field, let $P\subset k^2$ be a finite set of points, and let
> $\LL$ be a finite set of distinct lines in $k^2$, with coordinates $x,y$.
> Write $m:=|P|$, $n:=|\LL|$, and
> \[
>  I(P,\LL):=|\{(q,\ell)\in P\times\LL:q\in\ell\}|.
> \]

Theorem 1 (v3 TeX lines 83-102):
> \begin{theorem}\label{thm:main}
> Let $k$ be a field, let $P\subset k^2$ be a finite set of points, and let
> $\LL$ be a finite set of distinct affine lines in $k^2$. Write
> $m=|P|$ and $n=|\LL|$. If $k$ has characteristic zero, then
> \[
>  I(P,\LL)\le 3(mn)^{2/3}+m+n.
> \]
> If $k$ has characteristic $p>0$, then
> \begin{equation}\label{eq:main}
>  I(P,\LL)\le 3(mn)^{2/3}+m+n+\frac{2mn}{p}.
> \end{equation}
> In positive characteristic, if $mn\le p^3$, then
> \begin{equation}\label{eq:main-subcritical}
>  I(P,\LL)\le 3(mn)^{2/3}+m+n.
> \end{equation}
> If $k=\F_p$ with $p$ prime, then for every $m,n$,
> \begin{equation}\label{eq:main-prime}
>  I(P,\LL)\le 3(mn)^{2/3}+m+n+\frac{mn}{p}.
> \end{equation}
> \end{theorem}

On the formalization (v3 TeX lines 833-847):
> The four incidence bounds of Theorem~\ref{thm:main} have been formalized
> in Lean~\cite{LewLean}: the characteristic-zero bound,
> \eqref{eq:main}, \eqref{eq:main-subcritical}, and \eqref{eq:main-prime}. The statements
> count the cardinality of the set of incident pairs between a finite set
> of points in $k^2$ and a finite set of one-dimensional affine subspaces
> of $k^2$. They allow arbitrary fields in the first three cases; the last
> is over $\mathbb Z/p\mathbb Z$ with $p$ prime. Thus the verified
> characteristic term is $2mn/p$ over arbitrary fields of characteristic
> $p$ and $mn/p$ over $\F_p$, and the linear term is $m+n$ in every case.
> The proofs include the algebraic multiplicity estimate, the change of
> coordinates, the degree choices, and the finite-plane second-moment count.
> Their dependencies use only propositional extensionality, classical choice,
> and quotient soundness, with no unproved proof obligations. The sharpness
> examples in Section~\ref{sec:examples} and the applications in
> Section~\ref{sec:applications} are not part of this formalization.

(TeX lines 848-849 give a public registry identifier for the formalization; it is not reproduced here.)

My reading of the proof, which is not an audit. Main chain:
- Lemma `lem:roots`, the multiplicity bound (TeX 490-612).
- The parametric inequality I <= m + n + 2mn/(d+2) + d^2 for 1 <= d < p (TeX 815-821).
- The degree choice, which yields (main) and (main-subcritical).
- Appendix A (TeX 1767-1829), which derives (main-prime) from (main-subcritical) plus a finite-plane second-moment
  count when mn > p^3 (TeX 828-830).

I found no gap at the level of detail I checked.

### 2.2 C. Miao, R. Xie, "The Szemerédi-Trotter Estimate in Finite Field with its Applications", arXiv:2609.35190v2 (30 Sep 2026)

Unrefereed. Source used: /agent/work/bdfkkc0/x_2609.35190v2/poly.tex. Setting (TeX line 91): "For $\mathbb{F}^2$, where
$\mathbb{F}=\mathbb{F}_p$, $p>2$ is prime, ...". Convention (TeX line 294): "For $A,B\geq 0$, we use $A\lesssim B$ to
denote $A\leq CB$ for absolute (large) constant $C> 0$."

Theorem 1.1 (TeX lines 108-113):
> \begin{theorem}\label{thm:szemereditrotter}
>     For any $A\subset\mathbb{F}^2$ and lines $\mathcal{L}$,
>     \begin{equation}\label{eq:szemereditrotter}
>         \mathcal{I}(A,\mathcal{L})\lesssim \frac{|A||\mathcal{L}|}{p}+|A|^{2/3}|\mathcal{L}|^{2/3}+|A|+|\mathcal{L}|.
>     \end{equation}
> \end{theorem}

Theorem 1.2 (TeX lines 116-123):
> For $A\subset \mathbb{F}^2$ and $2\leq r\leq |A|$, define
> \[\mathcal{L}_r(A):=\{\ell\subset \mathbb{F}^2:\ell\text{ is a line such that }|A\cap\ell|\geq r\}.\]
> \begin{theorem}\label{thm:rrichF}
>     For $A\subset\mathbb{F}^2$.
>     If $r\geq \max\left\{2,\frac{16|A|}{p}\right\}$, then we have
>     \begin{equation}\label{eq:rrichF}
>         |\mathcal{L}_r(A)|\lesssim \frac{|A|^2}{r^3}+\frac{|A|}{r}.
>     \end{equation}
> \end{theorem}

The arXiv comments field says: "After completing this paper, we learned that Prof. Lewko had independently obtained
similar results."

### 2.3 What is used (NOTE check L2)

Only (main-prime), applied with P = A x A and with sub-families of the distinct lines {x + by = c}. The only hypotheses
are that P is finite and the lines are distinct ("for every m,n"). There is no size restriction and no condition such
as |P||L| <= p^3, because the mn/p term is built in. Miao-Xie Theorem 1.2 could replace Lemma 2 below, with an
unspecified constant, threshold r >= max{2, 16|A|^2/p} and p > 2.

---------------------------------------------------------------------------------------------------------------

## 3. Conditional upper bound: Theorem C with c_0 = 1/2

### 3.1 Notation

- p prime; A a subset of F_p with N := |A| >= 1; B a subset of F_p^* with K := |B| >= 1; P := A x A, a subset of
  F_p^2 with |P| = N^2.
- For b in F_p^* and c in F_p, let l_{b,c} := {(x, y) in F_p^2 : x + b y = c}.
- L_B := {l_{b,c} : b in B, c in F_p}, and i(l) := |l ∩ P|.
- For integers j >= 1, n_j := #{l in L_B : i(l) >= j}.

### 3.2 Lemma 1 (line identity) [PROVED]

(a) Each l_{b,c} is an affine line. The lines l_{b,c} (b in F_p^*, c in F_p) are pairwise distinct, so |L_B| = K p.

(b) For b in F_p^*, E(A, bA) = sum_{c in F_p} i(l_{b,c})^2. Hence

    sum_{b in B} E(A, bA) = sum_{l in L_B} i(l)^2.

(c) sum_{l in L_B} i(l) = K N^2, and i(l) <= N for every l in L_B.

(d) sum_{l in L_B} i(l)^2 = sum_{j=1}^{N} (2j - 1) n_j.

*Proof.*

(a) The coefficient vector (1, b) of x + by = c is nonzero, so l_{b,c} is a line, namely {(c - b y, y) : y in F_p}.
Suppose l_{b,c} = l_{b',c'}. The point (c, 0) lies on l_{b',c'}, so c = c'. The point (c - b, 1) lies on l_{b',c'},
so c - b + b' = c', which gives b = b'.

(b) E(A, bA) counts (x1, x2, y1, y2) in A x A x bA x bA with x1 + y1 = x2 + y2. Since b != 0, a -> ba is a bijection
from A to bA, so we may write y1 = b a2 and y2 = b a4. Then E(A, bA) counts (a1, a2, a3, a4) in A^4 with
a1 + b a2 = a3 + b a4. Group these by the common value c. This gives E(A, bA) = sum_c r_b(c)^2, where
r_b(c) := #{(a, a') in A^2 : a + b a' = c} = #{(x, y) in P : x + b y = c} = i(l_{b,c}).
In words, (a1, a2) and (a3, a4) are two points of P on the same line of slope parameter b.

(c) For each b, sum_c r_b(c) = N^2; summing over b in B gives K N^2. For fixed y in A there is at most one x with
x + b y = c, so i(l_{b,c}) <= N.

(d) For every integer k >= 0, k^2 = sum_{j=1}^{k} (2j - 1). Apply this with k = i(l), sum over l and exchange the
order of summation. By (c), n_j = 0 for j > N. ∎

NUMERICAL confirmation is in Section 6.1.

### 3.3 Lemma 2 (rich lines) [CONDITIONAL on IT]

Let P be a finite subset of F_p^2 with m := |P| >= 1, and let t >= 2(1 + m/p) be real. Then every set L' of distinct
lines, each containing at least t points of P, satisfies

    |L'|  <=  1728 m^2 / t^3 + 4 m / t.

*Proof.* L' is finite, since F_p^2 has p^2 + p lines. Put n := |L'| and assume n >= 1. Counting incidences and applying
IT,

    t n <= I(P, L') <= 3 (mn)^{2/3} + m + n + mn/p.

Since t >= 2(1 + m/p), we have n + mn/p = n(1 + m/p) <= t n / 2. Hence t n / 2 <= 3 (mn)^{2/3} + m, so either
3 (mn)^{2/3} >= t n / 4 or m >= t n / 4.
- In the first case n^{1/3} <= 12 m^{2/3} / t, that is n <= 1728 m^2 / t^3.
- In the second case n <= 4 m / t. ∎

### 3.4 Lemma 3 (two summation facts) [PROVED]

(a) For alpha, beta > 0: sum_{j >= 1} min(alpha, beta/j^2) <= 2 sqrt(alpha beta).

(b) For integers k >= 0 and T >= 1: min(k, T)^2 <= T k.

*Proof.*

(a) f(x) = min(alpha, beta/x^2) is non-increasing on (0, ∞), so f(j) <= ∫_{j-1}^{j} f. Summing over j >= 1,
sum f(j) <= ∫_0^∞ f = alpha x0 + beta/x0 with x0 = sqrt(beta/alpha), and this equals 2 sqrt(alpha beta).

(b) min(k, T)^2 <= min(k, T) T <= k T. ∎

### 3.5 Theorem 1 (explicit form) [CONDITIONAL on IT]

For every prime p, every nonempty A in F_p and every nonempty B in F_p^*,

    sum_{b in B} E(A, bA)  <=  2 (1 + |A|^2/p) |A|^2 |B|  +  8 |A|^3  +  167 |A|^3 |B|^{1/2}.

*Proof.* By Lemma 1, S := sum_{b in B} E(A, bA) = sum_{j=1}^{N} (2j - 1) n_j. Let T := ceil(2(1 + N^2/p)), an integer
with T >= 3 and T - 1 < 2(1 + N^2/p). Split the sum at T.

*Low range, 1 <= j <= T - 1.* By Lemma 3(b) and Lemma 1(c),

    sum_{j=1}^{T-1} (2j - 1) n_j = sum_{l in L_B} sum_{j=1}^{min(i(l), T-1)} (2j - 1) = sum_{l in L_B} min(i(l), T-1)^2
                                 <= (T - 1) sum_l i(l) = (T - 1) K N^2 < 2 (1 + N^2/p) K N^2.

*High range, T <= j <= N (empty if T > N).*
- For such j, {l in L_B : i(l) >= j} is a set of distinct lines (Lemma 1(a)). Each contains at least
  j >= 2(1 + N^2/p) points of P. So Lemma 2 with m = N^2 gives n_j <= 1728 N^4/j^3 + 4 N^2/j.
- Also n_j <= K N^2 / j, by Lemma 1(c) and Markov's inequality.
- Hence (2j - 1) n_j <= 2j n_j <= min(2 K N^2, 3456 N^4/j^2 + 8 N^2) <= min(2 K N^2, 3456 N^4/j^2) + 8 N^2.

Sum over the at most N values of j, and apply Lemma 3(a) with alpha = 2 K N^2 and beta = 3456 N^4:

    sum_{j=T}^{N} (2j - 1) n_j <= 8 N^3 + 2 sqrt(6912 K N^6) <= 8 N^3 + 167 K^{1/2} N^3      (2 sqrt(6912) = 166.28...).

Adding the two ranges gives the claim. ∎

*How all regimes are covered.* (This answers the request for "dyadic rich-line counting in all regimes".)
- (i) Poor lines, i(l) < 2(1 + N^2/p). This range contains every line once N^2/p is comparable to N. It contributes
  the "random" terms 2|A|^2|B| + 2|A|^4|B|/p.
- (ii) Moderately rich lines, 2(1 + N^2/p) <= i(l) <= J0 := (1728 N^2/K)^{1/2}. Here Markov's bound K N^2/j is the
  smaller one.
- (iii) Rich lines, i(l) > J0. Here the incidence bound 1728 N^4/j^3 is the smaller one. Ranges (ii) and (iii)
  together give about 2 K N^2 J0 + 2·1728 N^4/J0 = 4 sqrt(1728) K^{1/2} N^3.
- (iv) The linear term 4m/t of Lemma 2, i.e. very rich lines with at most N points each, contributes at most 8 N^3.

The min(·,·) form of Lemma 3(a) also handles J0 < T or J0 > N with no case analysis. A dyadic decomposition gives the
same bound up to constants; the layer-cake identity of Lemma 1(d) avoids losing logarithms.

### 3.6 Corollary 1 (Theorem C with c_0 = 1/2) [CONDITIONAL on IT]

For every prime p and all nonempty A in F_p and B in F_p^*, with M' := min(|A|, |B|, p/|A|),

    sum_{b in B} E(A, bA)  <=  179 · M'^{-1/2} · |A|^3 |B|.

In particular, if |A| >= |B| then M' = min(p/|A|, |B|), so (bour1) holds with **c_0 = 1/2** and implied constant 179.
BDFKK's extension to |A| < |B| (TeX lines 1022-1030) also holds with c_0 = 1/2, without decomposing B.

*Proof.* M' >= 1, because |A| >= 1, |B| >= 1 and |A| <= p. Write the bound of Theorem 1 as |A|^3|B| times

    2 |A|^{-1}  +  2 (p/|A|)^{-1}  +  8 |B|^{-1}  +  167 |B|^{-1/2}.

Each term is at most its coefficient times M'^{-1/2}:
- Since M' <= |A| and |A| >= 1: |A|^{-1} <= |A|^{-1/2} <= M'^{-1/2}.
- Since 1 <= M' <= p/|A|: (p/|A|)^{-1} <= M'^{-1} <= M'^{-1/2}.
- Since M' <= |B|: |B|^{-1} <= |B|^{-1/2} <= M'^{-1/2}.

So the total coefficient is at most (2 + 2 + 8 + 167) M'^{-1/2} = 179 M'^{-1/2}. ∎

*The case |B| > p/|A| (with |A| >= |B|).* Here M' = p/|A|. The only term that needs p/|A| is
2|A|^4|B|/p = 2 (p/|A|)^{-1} |A|^3 |B|, and it is at most 2 M'^{-1/2} |A|^3 |B|. The other terms are bounded using
M' <= |B| and M' <= |A|. No splitting of B is needed (NOTE.md's "split B otherwise" is unnecessary), because IT holds
for all m, n.

### 3.7 Remarks on Theorem 1

- (a) [PROVED] Each term of Theorem 1 is needed, up to constants:
  - E(A, bA) >= |A|^2 (the diagonal solutions), so the sum is at least |A|^2|B|.
  - By Cauchy-Schwarz, E(A, bA) >= |A|^4/|A + bA| >= |A|^4/p, so the sum is at least |A|^4|B|/p.
  - For the sets A, B of Theorem 2 below (available whenever p > |A| m^2, with |B| = Phi(m)), the sum is at least
    0.0744 |A|^3 |B|^{1/2}.
  - The 8|A|^3 term is dominated by 8|A|^3|B|^{1/2}.
- (b) [NUMERICAL] The constants are far from optimal. On all tested configurations, the worst-case left side is at
  most 0.08 times the right side of Theorem 1. The empirical rich-line constant is at most 3, against 1728 in
  Lemma 2 (Section 6.3).
- (c) [CONDITIONAL on Miao-Xie Theorem 1.2] The same proof, with Lemma 2 replaced by their Theorem 1.2 (threshold
  max{2, 16N^2/p}), gives sum_b E(A, bA) << |A|^3|B|^{1/2} + |A|^4|B|/p + |A|^2|B| with an absolute implied constant,
  for p > 2.

---------------------------------------------------------------------------------------------------------------

## 4. Unconditional: no c_0 > 1/2 (NOTE check L4)

### 4.1 Theorem 2 [PROVED]

Let m >= 2 and N >= m^2 be integers, and let p be a prime with p > N m^2. By Bertrand's postulate such a p exists in
(N m^2, 2 N m^2]; any larger prime also works. Put

    A := {1, 2, ..., N} (mod p),      B := {x y^{-1} mod p : 1 <= x, y <= m, gcd(x, y) = 1},

and let Phi(m) := #{(x, y) in {1, ..., m}^2 : gcd(x, y) = 1}. Then:

- (i) |A| = N, 0 is not in B, |B| = Phi(m), and (2 - pi^2/6) m^2 <= Phi(m) <= m^2. Here 2 - pi^2/6 = 0.35506...
- (ii) |A| >= |B| and p/|A| > |B|; hence min(p/|A|, |B|) = |B|.
- (iii) For b = x y^{-1} with gcd(x, y) = 1 and 1 <= x, y <= m,

      E(A, bA) = sum_{s in Z} (N - |s| x)_+ (N - |s| y)_+  >=  N^3 / (8m),

  where (z)_+ := max(z, 0).
- (iv) sum_{b in B} E(A, bA) >= Phi(m) N^3 / (8m) >= (sqrt(2 - pi^2/6)/8) |A|^3 |B|^{1/2} >= 0.0744 |A|^3 |B|^{1/2}.

*Proof.*

(i) Since 1 <= a <= N < p, the N residues of A are distinct. Since 1 <= x <= m < p, x is nonzero mod p, so
x y^{-1} != 0. Suppose x y^{-1} ≡ x' y'^{-1} (mod p). Then x y' ≡ x' y, and both products lie in [1, m^2], so
|x y' - x' y| < m^2 < p. Hence x y' = x' y in Z. Since gcd(x, y) = gcd(x', y') = 1 and all four numbers are positive,
(x, y) = (x', y'). So |B| = Phi(m). A pair that is not coprime has a common divisor d >= 2, so

    m^2 - Phi(m) <= sum_{d=2}^{m} floor(m/d)^2 <= m^2 (pi^2/6 - 1).

(ii) |B| <= m^2 <= N = |A|, and p/|A| = p/N > m^2 >= |B|.

(iii) Multiply a1 + b a2 ≡ a3 + b a4 (mod p) by y, which is invertible mod p. This gives

    E(A, bA) = #{(a1, a2, a3, a4) in {1..N}^4 : y (a1 - a3) + x (a2 - a4) ≡ 0 (mod p)}.

The integer y (a1 - a3) + x (a2 - a4) has absolute value at most (x + y)(N - 1) <= 2m(N - 1) < 2mN <= m^2 N < p, using
m >= 2. So the congruence holds iff y d1 + x d2 = 0 in Z, where d1 := a1 - a3 and d2 := a2 - a4.
- Since gcd(x, y) = 1, x divides d1. Writing d1 = s x gives d2 = -s y, with s in Z.
- The number of (a1, a3) in {1..N}^2 with a1 - a3 = d is (N - |d|)_+, and likewise for (a2, a4).
- This gives the formula.

For the lower bound, take |s| <= N/(2m). Then N - |s| x >= N/2 and N - |s| y >= N/2. The number of such s is
2 floor(N/(2m)) + 1 >= N/(2m), since 2 floor(u) + 1 >= u for all u >= 0. So E(A, bA) >= (N/2)^2 · N/(2m) = N^3/(8m).

(iv) Sum (iii) over the Phi(m) elements of B:

    sum >= Phi(m) N^3/(8m) = (N^3/8) · Phi(m)^{1/2} · (Phi(m)^{1/2}/m) >= (N^3/8) |B|^{1/2} sqrt(2 - pi^2/6).

The constant is sqrt(2 - pi^2/6)/8 = 0.07448... ∎

### 4.2 Corollary 2 [PROVED]

Suppose (bour1) holds with exponent c_0 and implied constant C, for all primes p and all A in F_p, B in F_p^* with
|A| >= |B|. Then c_0 <= 1/2.

*Proof.* Take the pairs of Theorem 2 with any m >= 2, N = m^2 and p in (m^4, 2m^4]. They give
0.0744 |A|^3 |B|^{1/2} <= sum <= C |B|^{-c_0} |A|^3 |B|, so |B|^{c_0 - 1/2} <= C/0.0744 for every m. But
|B| = Phi(m) >= 0.355 m^2 tends to infinity, so c_0 <= 1/2. ∎

Together with Corollary 1 [CONDITIONAL on IT]: c_0 = 1/2 is admissible and no larger exponent is. **This answers BDFKK
Remark 6, conditionally on IT: the best possible value is c_0 = 1/2.**

### 4.3 Remarks on the example

- (a) [PROVED] p may be arbitrarily large compared with A and B (any prime p > N m^2). The left side is then the
  integer count, which does not depend on p, so the obstruction is not an artifact of small p.
- (b) [NUMERICAL; heuristic limit] Exact sums with N = m^2 up to m = 128 give sum / (|A|^3 |B|^{1/2}) increasing to
  1.2896 (Section 6.2). A Riemann-sum heuristic predicts the limit 10/(pi sqrt 6) = 1.2995. It uses
  E(A, (x/y)A) ≈ N^3 X^{-1} (1 - Y/(3X)), with X = max(x, y) and Y = min(x, y), together with the coprime density
  6/pi^2. This is not used in any proof.
- (c) Comparison with BDFKK's example A = B = {1, ..., [sqrt p]}. There E(A, bA) ≈ N^3/b for integers b, so the sum is
  of order |A|^3 log|B|; this rules out only c_0 = 1, through the logarithm. Replacing integer dilates b by ratios
  x/y with x, y <= m gives about m^2 dilates, each with E >~ N^3/m. The total is then |A|^3 |B|^{1/2} instead of
  |A|^3 log|B|.
- (d) [CITED] Real analogue. Murphy-Roche-Newton-Shkredov (arXiv:1312.6438, TeX line 466) remark that their bound
  sum_{x in X} E^+(A, xB) << |A|^{3/2}|B|^{3/2}|X|^{1/2} is sharp "when $A$ and $B$ are the same arithmetic
  progression, for a suitable choice of $X$". The witness there is |(A-A)/(A-A)| >> |A|^2, i.e. the endpoint
  |X| ≈ |A|^2, which lies outside Theorem C's range |B| <= |A|. Theorem 2 is the finite-field version at every scale
  |B| <= |A|, together with the choice p > N m^2 that makes min(p/|A|, |B|) = |B|.

---------------------------------------------------------------------------------------------------------------

## 5. Novelty check (NOTE check L5)

### 5.1 Prior explicit exponents for Theorem C (all unconditional) [CITED]

- **c_0 = 1/10430.** Bourgain-Glibichuk, Proposition 2 (Section 1.3(c)). Covers all A, B in F_p with |A| >= |B|,
  with constant 13. This is the value used by BDFKK and STOC 2011.
- **c_0 = 1/308, for |B| >= |A|/4.** Glibichuk, arXiv:1107.4679, Theorem 3:
  > Assume that $A\subseteq\mathbb{F}_{p},B\subseteq\mathbb{F}_{p}^{*}$, $\frac{1}{4}\leqslant\frac{|B|}{|A|},$ $|A|=p^{\alpha},|B|=p^{\beta}$. Then for $p\geqslant p_{0}(\beta)$
  > $$\sum_{b\in B}E_{+}(A,bA)\leqslant 15p^{-\frac{\min\{\beta,1-\alpha\}}{308}}|A|^{3}|B|.$$
- **c_0 = 1/2240.** Glibichuk, arXiv:1107.4679, Theorem 4:
  > Assume that $A\subseteq\mathbb{F}_{p},B\subseteq\mathbb{F}_{p}^{*}$, $|A|=p^{\alpha},|B|=p^{\beta}$. Then for $p\geqslant p_{0}(\alpha,\beta)$ we have
  > $$\sum_{b\in B}E_{+}(A,bA)\leqslant Cp^{-\frac{\min\{\beta,1-\alpha\}}{2240}}|A|^{3}|B|,$$
  > where $C>0$ is an absolute constant.
- **c_0 = 1/4, in the range |A|^2|X| = O(p^2).** Rudnev's result as reported by Petridis, arXiv:1602.02142,
  Theorem 2. The paper introduces it with "The proof relies on the following explicit version of Bourgain’s Theorem C
  from [4], communicated to us by Misha Rudnev."
  > Let $p$ be a prime and $A\subseteq\mathbb{F}_{p}$ and $X\subseteq\mathbb{F}_{p}\setminus\{0\}$. Suppose that $|A|^{2}|X|=O(p^{2})$. The following inequality is true.
  >
  > $\sum_{x\in X}E_{+}(A,xA)=O(E_{+}(A)^{1/2}(|A|^{3/2}|X|^{3/4}+|A||X|))=O(|A|^{3}|X|^{3/4}+|A|^{5/2}|X|).$
- **c_0 = 1/3, for |A| << p^{2/3} and |X| <= |A|^3.** Murphy-Petridis, "A second wave of expanders in finite
  fields", Combinatorial and Additive Number Theory II, Proc. Math. Stat. 220 (2017) 215-238, arXiv:1701.01635,
  Lemma 3 (TeX lines 903-909):
  > \begin{lem}
  >   \label{lem:3}
  > If $|A|\ll p^{2/3}$, then for any $X\subseteq \F_p$ such that $|X|\leq |A|^3$,
  > \[
  > \sum_{\xi\in X}E^+(A,\xi A) \ll |A|^3|X|^{2/3}.
  > \]
  > \end{lem}

  and TeX lines 948-950:
  > This is an explicit version of Bourgain's Theorem C from \cite{bourgain2009multilinear}.
  > Similar results were proved over $\R$ in \cite{murphy2015variations} by the \ST{} incidence bound.
  > We use the same approach as \cite{murphy2015variations}, but we use the following lemma in place of the \ST{} theorem.

  The lemma referred to is the rich-line bound |L_t| << |A|^5/t^4 for lines with at least t points of A x A (TeX
  lines 951-957). Their proof uses the same line identity l_{xi,y} = {(a,b) : a + xi b = y} and the same dyadic scheme
  as Section 3. The only difference is the weaker rich-line input: |A|^5/t^4 gives |X|^{2/3}, while the sharp
  |A|^4/t^3 gives |X|^{1/2}.
- **c_0 = 1/3, as used downstream.** Ford-Kutzarova-Shakan, arXiv:2108.01794v3, TeX lines 346-353:
  > This theorem, without an explicit $c_0$, was proved by Bourgain \cite{Bo}.
  > The first explicit version of Proposition \ref{TheoremC}, with $c_0=1/10430$,
  > is given in Bourgain and Glibuchuk \cite{BGlib}, and this is the value
  > used in the papers \cite{BDFKK,STOC}.
  > Murphy and Petridis \cite[Lemma 13]{MP} made a great improvement, showing
  > that Proposition \ref{TheoremC} holds with $c_0=1/3$.
  > It is conceivable that $c_0$ may be taken to be any number less than 1.
  > Taking $A=B$ we see that $c_0$ cannot be taken larger than 1.

  Their [MP] is the Murphy-Petridis survey above. Murphy-Petridis's lemma carries the hypotheses |A| << p^{2/3} and
  |X| <= |A|^3. Whether it gives the full Theorem C when |A| > p^{2/3} is not examined here.
- **Hypothetical c_0 = 1/2.** D. G. Mixon, "Explicit matrices with the restricted isometry property: breaking the
  square-root bottleneck", arXiv:1403.3427, Section 4: "For example, if $c_{0}=1/2$, then taking $m=10,000$ leads to
  $\epsilon_{0}$ being on the order of $10^{-12}$." This is a hypothetical, with no claim that c_0 = 1/2 holds.

**Correction to NOTE.md Section 1 and to P252.** The best published exponent is c_0 = 1/3 (with range restrictions),
not 1/10430. R1 improves this to 1/2, conditional on IT, and R2 shows that 1/2 is the limit.

### 5.2 Statements with a |B|^{1/2} (or |X|^{1/2}) factor [CITED]

- **Over R, the analogue of R1.** Murphy-Roche-Newton-Shkredov, "Variations on the sum-product problem",
  arXiv:1312.6438, Lemma 2.3 (TeX lines 252-256):
  > \begin{lemma} \label{sum+} Let $A,B$ and $X$ be finite subsets of $\mathbb{R}$ such that $|X|\leq |A||B|$. Then
  > \[
  > \sum_{x\in X}\E^+(A,xB)\ll |A|^{3/2}|B|^{3/2}|X|^{1/2}.
  > \]
  > \end{lemma}

  It is followed by: "Bourgain formulated a similar theorem (``Theorem C'' of \cite{bourgain}) for subsets of fields
  with prime cardinality."
- **Over F_p, |X|^{1/2} with an extra |A|^{1/4}.** Rudnev-Shkredov-Stevens, "On the energy variant of the sum-product
  conjecture", Rev. Mat. Iberoam. 36(1), 207-232, arXiv:1607.05053, remark after Lemma `inccount` (TeX lines
  851-860):
  > Using methods from \cite{MR-NS} (see the proofs of Lemmas 2.3, 2.4)
  > one can prove another variant of Lemma \ref{inccount}, namely,
  > for any $A\subseteq \mathbb{F}_p$ and $X\subseteq \mathbb{F}_p^*$ with $|A| \leq p^{2/3}$
  > the following holds
  > $$\sum_{x\in X}\E^+(A,xA) \ll |A|^{13/4} |X|^{1/2} \,,$$

  Since |A|^{13/4}|X|^{1/2} = |A|^3 |X| · |A|^{1/4} |X|^{-1/2}, this is nontrivial only for |X| > |A|^{1/2}. At best
  (|X| = |A|) it gives c_0 = 1/4. It is not c_0 = 1/2.
- **Over F_p, |X|^{3/4}.**
  - Rudnev-Shkredov-Stevens, Lemma `inccount`: sum_{x in X} E^+(A, xA) << E^+(A)^{1/2} |A|^{3/2} |X|^{3/4}, under
    |X| = O(|A|^2) and |A|^2|X| = O(p^2).
  - Lund-Pham-Vinh, arXiv:2311.05148, quote the same bound as "[Lemma 21, \cite{Rudnev}]", together with the BKT-type
    bound `$\sum_{y\in Y}E^+(C, yC)\le \frac{|C|^4|Y|}{q}+q|C|^2$` (their Lemma `BKT6`). They also pose the sharp
    incidence conjecture that IT proves, but derive only projection consequences from it (TeX lines 176-191, 360-364).
- **Over F_p, depending on E^x(X).** Shkredov, "On asymptotic formulae in some sum-product questions",
  arXiv:1802.09066, Corollary at TeX lines 2765-2769:
  `$\sum_{x\in X} \E^{+} (A,xA) - \frac{|X| |A|^4}{p} \ll  |A|^{5/4} \E^{+} (A)^{3/4} \E^{\times} (X)^{1/4} \log^{1/2} |A|$`.
  This does not give |A|^3|X|^{1/2}.
- **Möbius expansion paper.** arXiv:2611.26661 cites both incidence papers. Its Lemma `lem:rich` (TeX line 177),
  `\sum_{g\in\mathcal G}i(g)\ll M^{3/2}\card{\mathcal G}^{3/4}+(1+M^2/p)\card{\mathcal G}`, concerns Möbius
  transformations with |G|^{3/4}. It is not Theorem C.

### 5.3 What was searched

1. **Applications sections of the 2026 incidence papers.**
   - Lewko v3, Section 6 "Applications" (TeX 902-1765): additive energy on the paraboloid, projections, Furstenberg
     sets, extractors, sum-product in positive characteristic.
   - Miao-Xie v2, Sections 4-6 (TeX 675-934): applications to incidence estimates (including Furstenberg sets),
     to sum-product estimates, and a restriction estimate in F^3.
   - Neither mentions Theorem C, c_0, or sum_b E(A, bA).
2. **Every paper citing Lewko (11) or Miao-Xie (7).** Citing lists from a public citation index, 2026-12-05:
   2611.34837, 2611.26661, 2611.24034, 2610.34254, 2610.33452, 2610.29664, 2610.10649, 2610.01795, 2609.35190,
   2609.33327, 2609.29784. TeX sources were grepped for "Theorem C", "E(A, xA)"-type dilate energies, "additive
   energy", "dilat" and "c_0". No match, apart from the |G|^{3/4} Möbius lemma above.
3. **Papers citing Bourgain GAFA 2009 (106).** Keyword-filtered. Read or grepped: 1001.1980, 1008.4535, 1107.4679,
   1208.5073, 1312.6438, 1602.02142, 1607.05053, 1701.01635, 1702.01003, 1705.06581, 1707.08268, 1801.09591,
   1802.09066, 1806.07091, 1808.05543, 2108.01794, 2211.02277, 2311.05148, 2609.38244.
4. **Papers citing BDFKK (257)**, keyword-filtered on titles and abstracts. Both papers citing Ford-Kutzarova-Shakan
   were checked: 2405.08608 and 2611.14475. The latter is Kümmerle-Mixon, "Explicit restricted isometries with
   k = m^{2/3-o(1)}", 10 Nov 2026; it has no Theorem C and no c_0.
5. **The named authors.** Stevens-de Zeeuw arXiv:1609.06284 (Bull. LMS 2017) has no dilate-energy sums.
   Murphy-Petridis-Roche-Newton-Rudnev-Shkredov arXiv:1702.01003 has no bound for sum_b E(A, bA).
   Rudnev-Shkredov-Stevens and Murphy-Roche-Newton-Shkredov are covered in Section 5.2.
6. **Web searches** for "Theorem C" with c_0 and 1/2, "energy of dilates" with Szemerédi-Trotter, and "best possible
   c_0" with BDFKK. Nothing beyond the above.

Not done: a full-text search of all 257 BDFKK citers (only titles and abstracts were filtered).

### 5.4 Verdict

- **R1 (c_0 = 1/2, conditional).** Not found stated anywhere as of 2026-12-05. It follows quickly from IT via the
  Murphy-Petridis / Murphy-Roche-Newton-Shkredov argument. So it is new as an explicit statement, but shallow. Its
  value is that, together with R2, it settles BDFKK's question conditionally on IT.
- **R2 (c_0 <= 1/2, unconditional).** Not found stated anywhere. It contradicts two written speculations (STOC 2011;
  Ford-Kutzarova-Shakan 2022). The example itself is elementary: the natural finite-field transplant of the
  arithmetic-progression example.
- **Confidence.** Medium-high that neither statement appears in the sources listed. Absolute absence cannot be
  certified (see the "Not done" line in Section 5.3).

---------------------------------------------------------------------------------------------------------------

## 6. Numerics [NUMERICAL] (targets/bdfkk-c0/code/; Python 3, exact integer arithmetic)

### 6.1 identity_check.py (output: identity_check.out)

Coverage:
- Primes p in {101, 211, 503, 1009}.
- 44 sets A: intervals, random sets, geometric progressions, multiplicative subgroups up to order 504, and unions of
  two arithmetic progressions.
- 545 pairs (A, b).

E(A, bA) is computed in four independent ways:
1. brute force over A^4 (when |A| <= 14);
2. the sumset definition, with the set bA formed explicitly;
3. walking along each line l_{b,c} and counting points of A x A;
4. the difference-function correlation sum_d D(d) D(d/b).

Results:
- All four computations agree for every pair.
- sum_l i(l) = |B||A|^2 and max i(l) <= |A| hold in every case.
- The BKT identity sum_{b in F_p^*} E(A, bA) = |A|^4 - 2|A|^3 + p|A|^2 holds exactly in all 44 cases.
- At p = 101, the 100·101 = 10100 lines l_{b,c} are distinct as point sets.
- The script ends with "ALL CHECKS PASSED".

### 6.2 example_check.py (output: example_check.out)

Checked exactly, using direct F_p computation and the integer formula:
- all size conditions of Theorem 2;
- |B| = Phi(m);
- agreement of the F_p count with the integer formula (iii);
- E >= N^3/(8m) for every b;
- the bound (iv), checked through squares.

Excerpt (S = sum_{b in B} E(A, bA); the last three columns are display-only floats):

    m | N=|A| |    p  | |B| |        S         | S/(N^3|B|^1/2) | S/(N^3|B|^0.4) | S/(N^3|B|^0.25)
    2 |   25  |  101  |  3  |          23475   |     0.8674     |     0.9681     |     1.1416
    3 |   11  |  101  |  7  |           3529   |     1.0021     |     1.2174     |     1.6300
    3 |   23  |  211  |  7  |          31881   |     0.9904     |     1.2031     |     1.6109
    4 |   31  |  503  | 11  |         102893   |     1.0414     |     1.3236     |     1.8965
    5 |   40  | 1009  | 19  |         306324   |     1.0981     |     1.4740     |     2.2925
    8 |   64  | 4099  | 43  |        1994456   |     1.1602     |     1.6900     |     2.9711
   12 |  144  | 20743 | 91  |       34193380   |     1.2004     |     1.8847     |     3.7076
   32 | 1024  | (any p > N m^2) | 647 | 34444755652 | 1.2612   |     2.4091     |     6.3606
  128 | 16384 | (any p > N m^2) | 10043 | 568377207441608 | 1.2896 | 3.2406   |    12.9095

Observations:
- For fixed m = 8 and N = 64, ..., 4096, the ratio S/(N^3|B|^{1/2}) is constant (1.158), as predicted.
- The ratio S/(N^3|B|^{1/2}) stays bounded, while the c_0 = 0.6 and c_0 = 0.75 normalizations grow without bound.
  This illustrates Corollary 2.

### 6.3 upper_bound_scan.py (output: upper_bound_scan.out; uses numpy bincount, compared on exact integers)

Setup:
- 51 sets A, primes p in {101, 211, 503, 1009}.
- For each A: E(A, bA) for all b in F_p^*, and the worst B of every size k (the top-k dilates).

Exact checks, all passed:
- Theorem 1, for every k;
- Corollary 1, for every k <= |A|;
- IT, on every rich-line family L_t = {l : i(l) >= t} of A x A (all p^2 + p lines);
- Lemma 2.

Display-only figures:
- max_k S_k / RHS(Theorem 1) = 0.0797;
- max of S_k / (|A|^3 k^{1/2}) over k <= min(|A|, p/|A|) = 1.53, attained at A = [1, 31], p = 1009;
- max empirical rich-line constant n_t t^3 / m^2 = 3.0, against 1728 in Lemma 2.

### 6.4 fks_epsilon.py (output: fks_epsilon.out)

See Section 7. Exact rational arithmetic, using a rigorous lower bound for log 2.

---------------------------------------------------------------------------------------------------------------

## 7. Side remarks (not part of the claims; CONDITIONAL on IT and CITED frameworks)

- **(a) Consequences for the RIP exponent.**
  - STOC 2011 states epsilon = c_0^2/2530000 (exponent read as above). With c_0 = 1/2 this gives epsilon ≈ 9.9·10^{-8}.
  - Ford-Kutzarova-Shakan's recipe combines their Lemma 3.1 (label `main`), Theorem 2 (`thm2`), Corollary 1
    (`lem3`), the bounds (tau-bounds) and the parameters of Section 2. It gives
    epsilon_1 = (c_0 gamma/8 - (47 alpha - 23 gamma)/(2m)) / (1 + 93/m + c_0/2) and
    epsilon = 2 epsilon_1 - 2 epsilon_1^2, subject to epsilon <= 1/(403m).
  - My exact recomputation reproduces their choice m = 7586 and epsilon >= 3.2621·10^{-7} for c_0 = 1/3; that choice
    is the optimum over even m in [100, 20000].
  - For c_0 = 1/2 the optimum is m = 3948, with epsilon >= 6.2830·10^{-7}. It is admissible: gamma <= 1/(4m) and
    epsilon <= 1/(403m) = 6.2852·10^{-7}.
  - So, conditionally on IT and on their framework, their Theorem 1 (TeX lines 316-321) holds with
    epsilon = 6.28·10^{-7} in place of 3.26·10^{-7}: explicit n x N RIP matrices of order k with
    k >= c n^{1/2 + epsilon/4}, for k^{2-epsilon} <= N <= k^{2+epsilon}.
  - Context: Kümmerle-Mixon (arXiv:2611.14475, unrefereed) announce explicit RIP matrices with k = m^{2/3-o(1)} by a
    different method. If correct, that supersedes the n^{1/2+epsilon} line as a record. Remark (a) concerns only the
    BDFKK/FKS construction.
- **(b) A sum-set consequence of Corollary 1.** For nonempty C in F_p and Y in F_p^*, Cauchy-Schwarz
  (E(C, yC) >= |C|^4/|C + yC|) gives some y in Y with

      |C + yC| >= (1/179) min(|C|^{3/2}, |C||Y|^{1/2}, (p|C|)^{1/2}).

  The example of Theorem 2 shows the |C||Y|^{1/2} term is sharp up to constants. This strengthens the
  Rudnev-lemma-based bounds of the type used by Lund-Pham-Vinh (arXiv:2311.05148, Theorem `C-P-SE`). I have not
  compared it with all of their statements.

---------------------------------------------------------------------------------------------------------------

## 8. Auditor guide

**Check these three first.**

1. **IT and Lemma 2 (Sections 2.1 and 3.3).**
   - Lewko's (main-prime) is stated "for every $m,n$" for a finite point set and a finite set of distinct affine
     lines in F_p^2 (v3 TeX lines 83-102); there is no hidden size condition.
   - The threshold t >= 2(1 + m/p) absorbs n + mn/p.
   - The algebra leading to 1728 m^2/t^3 + 4m/t.
2. **Lemma 1 and the summation (Sections 3.2, 3.5 and 3.6).**
   - E(A, bA) = sum_c i(l_{b,c})^2.
   - The lines l_{b,c} are distinct, so IT applies to every sub-family.
   - The layer-cake identity.
   - The low-range bound (T - 1) K N^2, via min(i, T-1)^2 <= (T-1) i.
   - The integral comparison sum min(alpha, beta/j^2) <= 2 sqrt(alpha beta).
   - The reduction to 179 M'^{-1/2}, including the case |B| > p/|A|.
3. **Theorem 2 (Section 4.1).**
   - No wraparound: |y d1 + x d2| <= 2m(N-1) < p.
   - Distinct ratios: |x y' - x' y| < m^2 < p.
   - The exact count, which uses gcd(x, y) = 1.
   - The count of s giving N^3/(8m).
   - Phi(m) >= (2 - pi^2/6) m^2.
   - min(p/|A|, |B|) = |B| with |A| >= |B|.

**NOTE.md checks.**
- L1 done (Section 1). The original GAFA wording could not be read (FAILED to access); the secondary sources agree
  with one another.
- L2 done (Section 2).
- L3 done (Section 3.2, with NUMERICAL support in Section 6.1).
- L4 done (Section 4, with NUMERICAL support in Section 6.2).
- L5 done (Section 5).

---------------------------------------------------------------------------------------------------------------

## 9. Files

- targets/bdfkk-c0/CONSTRUCTOR.md (this file).
- targets/bdfkk-c0/code/identity_check.py, example_check.py, upper_bound_scan.py and fks_epsilon.py, with outputs
  *.out. Each script is deterministic; run with `python3 <script>`. upper_bound_scan.py needs numpy.
- Downloads (not committed), under /agent/work/bdfkkc0/:
  - Lewko v3 TeX: x_2609.27023v3/
  - Miao-Xie v2 TeX: x_2609.35190v2/
  - Bourgain-Glibichuk scan: Bourgain_Glibichuk.pdf, page image bg10crop-10.png, OCR text BG_ocr.txt
  - literature TeX sources: lit/x_<arXiv id>/
  - citation lists: cites_*.json
