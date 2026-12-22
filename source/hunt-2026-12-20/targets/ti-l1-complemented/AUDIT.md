# ti-l1-complemented (P010 = Bourgain 1981, Problem 5): hostile audit of CONSTRUCTOR.md

AI-generated audit, unrefereed, 22 December 2026.

- **Audited file:** `targets/ti-l1-complemented/CONSTRUCTOR.md` (840 lines, 81,385 bytes), SHA-256
  `54f7ae935f5a088b724bca80253599f3e64589b4a6e46d68076e118462cf63fd`.
- **Script audited:** `scripts/sanity_checks.py` (SHA-256 `676bbc44...`) and its recorded output (`9639064f...`).
- **Question:** `problems/p010-translation-invariant-l1-isomorphs-complemented/problem.tex`.
- **My files:** scripts and outputs in `audit/scripts/`, downloads in `audit/refs/`. Git ignores the `.out` files and
  the downloads, so the numbers that matter are repeated here. I ran no git command and posted nothing.

**Notation.** $G$ is a compact abelian group, $\Gamma$ its dual group, $\Lambda\subset\Gamma$. $L^1_\Lambda$ and $M_\Lambda$ are
the integrable functions and the measures on $G$ with spectrum in $\Lambda$.

- *Cohen set*: $1_\Lambda=\widehat\mu$ for some measure $\mu$. Equivalently, $\Lambda$ is in the coset ring of $\Gamma$.
  Equivalently, $L^1_\Lambda$ is complemented in $L^1(G)$.
- *Quasi-Cohen set*: some $\mu\in M_\Lambda$ has $|\widehat\mu|\ge1$ on $\Lambda$.
- *GT space*: every bounded operator from the space into a Hilbert space is 1-summing. Every $L^1(\nu)$ is GT.
- T1, C1.1, P1.2, L2.2, R3.6, ... are the constructor's Theorem 1, Corollary 1.1, and so on. A.1-A.7 are the parts of my
  Appendix.

**Sources, short names.**

- **Orsay**: Dechamps, Piquard, Queffelec (eds.), *Analyse harmonique, groupe de travail sur les espaces de Banach
  invariants par translation*, Publ. Math. Orsay 81-08 (1981). **Orsay 89**: volume 89-02 (1989) of the same series.
  Both read in the scanned pages.
- **KwP**: Kwapien, Pelczynski, Math. Nachr. 94 (1980) 303-340. **Not read** (Section 5.6).
- **HMP**: Host, Mela, Parreau, *Analyse harmonique des mesures*, Asterisque 135-136 (1986). Read in the scanned pages.
- **KaP**: Kalton, Pelczynski, Math. Ann. 309 (1997) 135-158, read as arXiv:math/9610211 (arXiv page numbers).
- **LL**: Lefevre, Li, Colloq. Math. 89 (2001) 169-178.
- **Sp**: Speckhofer, arXiv:2609.16735v2 (25 November 2026). Unrefereed, and written with AI assistance.

---------------------------------------------------------------------------------------------------------------

## 0. Result

**Overall verdict: VALID WITH MINOR FIXES.** I checked every proof line by line and found no mathematical error. The exact
computations of Section 4 found no counterexample to any claimed equivalence. The defects are novelty and wording.
Theorems 1 and 8 are **KNOWN**. The other classes are elementary, or follow in a few lines from known theorems (Appendix).

| Result | Verdict | Was it known? |
|---|---|---|
| Theorem 1, Corollary 1.1 | VALID, **KNOWN** | since 1981: one line from Orsay, Expose 6 (Lust-Piquard), Theoreme IV.1, which credits KwP. Also LL Theorem 2.1 |
| Proposition 1.2 | VALID | immediate from KaP Corollary 5.1 |
| Prop. 2.1, Lemma 2.2, Examples 2.3-2.4, Prop. 2.5 | VALID | routine |
| Theorem 3, Remark 3.6 (radial sets) | VALID | statement not found; short corollary of T1, de Finetti and KaP Cor. 5.1 (A.2) |
| Theorem 4 (products) | VALID WITH MINOR FIXES: the comment after it claims more than it proves | statement not found; elementary (A.5) |
| Theorem 5 (random sets) | VALID | statement not found; follows from T1 and HMP p. 115 (A.6) |
| Theorem 6, Lemma 6.1, Example 6.2 | VALID | statement not found; follows from T1 and HMP p. 115 (A.6), or from (S) in A.4 |
| Theorem 7 (edge criterion) | VALID | criterion not found; its qualitative form is a three-line corollary of the F. and M. Riesz theorem (A.3) |
| Corollary 7.1, Example 7.2 | VALID | statements not found; all follow from (S) in A.4 (Glicksberg, Mela, HMP) |
| Theorem 8 (Haar levels) | VALID, **KNOWN** | Sp Theorem 1.1 and Corollary 3.4 |
| Remark 8.1 | VALID, KNOWN in substance | Pham, arXiv:2611.29017, Prop. 3.1, with Sp Lemma 3.3 |
| Theorem 9, Remark 9.1 | VALID | as Theorem 3 (A.2) |
| Summary and Section 7 of the claim | wording to be corrected | see 6.2 |

**The three most serious issues**

1. **Theorem 8 was already on arXiv, and the claim does not say so.** For $E$ infinite and co-infinite, "the span of the
   Haar levels in $E$ is not isomorphic to $L^1$" is Speckhofer's theorem (v1 15 September 2026, v2 25 November 2026). It
   answers a question of G. Schechtman that was recorded in print in 2005. The constructor tags Theorem 8 PROVED and writes
   (lines 677-678): "I have not searched the literature on Haar subspaces of $L^1$ for Theorem 8."
2. **Theorem 1 follows in one line from a theorem printed in 1981, and the claim misses the theory of quasi-Cohen sets that
   goes with it.** The 1981 theorem is in Lust-Piquard's expose, with the same constant $K^2$ and with credit to Kwapien and
   Pelczynski (Section 5.1). Results of Glicksberg (1971), Mela (1982) and HMP (1986) determine a quasi-Cohen set up to a
   set of density 0 (A.4). HMP also show that $1_\Lambda$ is then a multiplier of $L^p$ for $p$ near 2. With these facts, KaP
   Corollary 5.1 and the F. and M. Riesz theorem, Theorems 3, 5, 6, 7 and 9 are short corollaries of the literature. The
   novelty caveat of the claim does not say this. It names only KwP as a possible source and says that Theorems 7 and 8 "may
   be folklore".
3. **The open core of Problem 5 is not touched, and the wording hides it.** "Positive answer for class X" means here only
   "class X contains no counterexample". Lines 36-37 say that what remains open is "exactly" the class of quasi-Cohen sets
   that are not Cohen sets. This is right as a reformulation of Problem 5, but not as a description of what is left, because
   P1.2, T3 and T9 decide some of these sets. What stays open is the case where no Kalton-Pelczynski obstruction is visible
   (Section 2.3). The comment after Theorem 4 also claims too much. Neither the constructor nor I could read KwP, so more
   could be known than I found.

**Opinion, in one sentence.** The claims are correct, but the new classes are special cases or short corollaries of known
results, not qualitative progress on Problem 5; at most the radial classifications (Theorems 3 and 9) deserve a record, as
modest new statements with full attribution.

**Recommendation** (the coordinator decides). Do not give P010 a half disk on the strength of this file. If anything is
recorded, record only Theorems 3 and 9, and state there how short the derivation is (A.2). The literature section of the
sheet needs a correction in any case (Section 6.3).

---------------------------------------------------------------------------------------------------------------

## 1. Claim as stated

The constructor does not claim to solve Problem 5. The claims, shortened:

- **T1** (tag KNOWN IN SUBSTANCE). If $L^1_\Lambda(G)$ is GT with constant $K$, then $\Lambda$ is quasi-Cohen with constant $K^2$.
  Any compact abelian $G$.
- **C1.1.** "Problem 5 has a positive answer for every $\Lambda$ that is not quasi-Cohen. Every counterexample is quasi-Cohen
  and not Cohen. Infinite Riesz sets are not quasi-Cohen."
- **P1.2.** If $R$ is a Cohen set and $B\subset R$ an infinite Sidon set, then $L^1/L^1_{R\setminus B}$ contains $c_0$ and
  $L^1_{R\setminus B}$ is not GT.
- **T3, R3.6.** In the dual of $\{-1,1\}^I$, $I$ infinite, let $\Lambda_D=\{w_S:|S|\in D\}$. Then $L^1_{\Lambda_D}$ is GT iff it is
  complemented iff $\Lambda_D$ is in the coset ring iff $D\cap2\mathbb N_0\in\{\emptyset,\{0\},2\mathbb N_0\setminus\{0\},2\mathbb N_0\}$
  and $D\cap(2\mathbb N_0+1)\in\{\emptyset,2\mathbb N_0+1\}$.
- **T4.** $\Lambda=\{\gamma\in\bigoplus\widehat H_n:\gamma_n\in A_n\ \forall n\}$ with $0\in A_n$ is not quasi-Cohen if
  $\sum\log(|A_n|/\theta(A_n))=\infty$, where $\theta$ is the Nikolskii constant. This applies if all $A_n=A$, not a subgroup.
- **T5.** Random sets (independent inclusion with probability $p\in(0,1)$) in a countable locally finite $\Gamma$, or in $\mathbb Z$,
  are almost surely not quasi-Cohen.
- **T6.** If $\sup_t|\sum_{|n|\le L}(1_\Lambda(n)-\delta)e^{int}|=o(L)$ with $\delta\in(0,1)$, then $\Lambda\subset\mathbb Z$ is not
  quasi-Cohen. Example: $\{n:\{n^2\alpha\}<\beta\}$, $\alpha$ irrational.
- **T7, C7.1, Ex. 7.2.** If for every $n$ there are $\gamma_0,\gamma_1$ with $\gamma_0-j\gamma_1\in\Lambda$ and
  $\gamma_0+j\gamma_1\notin\Lambda$ for $1\le j\le n$, then $\Lambda$ is not quasi-Cohen. Applications in $\mathbb Z$: Littlewood-Paley
  unions (GT iff $E$ is finite or cofinite iff complemented), linear Bohr sets, squarefree numbers.
- **T8, R8.1.** For $\Lambda_E=\{w_S:\max S\in E\}$, with or without $w_\emptyset$: GT iff quasi-Cohen iff $E$ is finite or
  cofinite iff complemented. The same in $(\mathbb Z/p)^{\mathbb N}$, $p$ prime.
- **T9, R9.1.** Over $\mathbb F_q$, $q\ge3$, for $\Lambda_D=\{\chi:|\mathrm{supp}\,\chi|\in D\}$: GT iff complemented iff
  $D\in\{\emptyset,\{0\},\mathbb N,\mathbb N_0\}$.
- **Summary, lines 36-37.** "No counterexample was found. What remains open of Problem 5 is exactly the class of quasi-Cohen
  sets that are not Cohen sets (Section 7)."

---------------------------------------------------------------------------------------------------------------

## 2. Does it answer the sheet's question

### 2.1 Side by side

| Sheet (verbatim; agrees with Compositio Math. 43 (1981), p. 142) | Claim (typical sentences) |
|---|---|
| "PROBLEM 5: Let G be an uncountable compact abelian group and E a translation invariant subspace of L$^1$(G), such that E is isomorphic to L$^1$(G). Must E be complemented?" | "Problem 5 has a positive answer for every $\Lambda$ that is not quasi-Cohen." "So Problem 5 has a positive answer for all radial $\Lambda$." |

**The question, exactly.** A subspace isomorphic to $L^1(G)$ is closed, so $E=L^1_\Lambda$ for some $\Lambda\subset\Gamma$. An infinite
compact group is uncountable, so "uncountable" only means "infinite". Hence Problem 5 asks:

> If $L^1_\Lambda(G)$ is isomorphic to $L^1(G)$ as a Banach space, must $\Lambda$ be a Cohen set?

The converse is known: if $\Lambda$ is countable, infinite and in the coset ring, then $L^1_\Lambda$ is isomorphic to $L^1(0,1)$
(Section 5.2). Bourgain does not name the scalar field. `refs/scope-clarifications.md` gives an argument that the real and
complex versions are equivalent. I checked it, and it is correct.

**The logic of the claim.** Every theorem goes through the implication "$L^1_\Lambda\cong L^1$ implies $L^1_\Lambda$ is GT". For a
class of sets it shows that GT fails unless $\Lambda$ is Cohen. This is a legitimate way to answer Problem 5 for that class. It
proves more than needed, because it excludes all GT spaces.

### 2.2 What each theorem settles

"Never" means that no $\Lambda$ in the class has $L^1_\Lambda\cong L^1$, so the hypothesis of Problem 5 is never met.

| Result | Sets $\Lambda$ | When is $L^1_\Lambda\cong L^1(G)$? | What is settled |
|---|---|---|---|
| T1, C1.1 | not quasi-Cohen, any $G$ | never | no counterexample in the class |
| P1.2 | $R\setminus B$, $R$ Cohen, $B$ infinite Sidon | never | same (these sets are quasi-Cohen, not Cohen) |
| T3, R3.6 | radial sets in the dual of $\{-1,1\}^I$ | for 6 sets $D$, all with an explicit projection | Problem 5 for radial sets |
| T4 | products $\prod A_n$, $0\in A_n$, divergent sum | never | no counterexample in the class |
| T5 | almost every random set | almost surely never | same |
| T6 | Fourier-uniform sets in $\mathbb Z$, density in $(0,1)$ | never | same |
| T7, C7.1(a), (c), Ex. 7.2 | sets with arbitrarily long edges | never | same |
| C7.1(b) | Littlewood-Paley unions in $\mathbb Z$ | iff $E$ is cofinite; then $L^1_\Lambda$ has finite codimension | Problem 5 for these sets |
| T8, R8.1 | Haar-level (Paley) sets | iff $E$ is cofinite; finite codimension again | Problem 5 for these sets |
| T9, R9.1 | Hamming-radial sets over $\mathbb F_q$, $q\ge3$ | iff $D\in\{\mathbb N,\mathbb N_0\}$; codimension at most 1 | Problem 5 for these sets |

Whenever the hypothesis of Problem 5 is met in these classes, $\Lambda$ is, up to a finite set, a coset of a subgroup of index 1
or 2. So no nontrivial isomorph of $L^1$ is shown to be complemented. The content is always the negative half: the other
sets of the class do not give $L^1$.

### 2.3 What is not settled

Problem 5 itself. By T1 and KaP (Theorem 3.1 with Corollary 4.4), a counterexample $\Lambda$ must be quasi-Cohen and not Cohen,
and $L^1/L^1_\Lambda$ must contain neither $\ell_\infty^n$ uniformly nor, for any $p\in(1,\infty)$, uniformly complemented copies of
$\ell_p^n$. By Dor's theorem of 1975 its Banach-Mazur distance to $L^1(G)$ must be at least $\sqrt2$ (Section 5.2). The file
neither decides one such set nor excludes that one exists. This is the open core.

The quasi-Cohen, non-Cohen sets that the file does decide (P1.2, T3, T9) all have $c_0$ in the quotient. In T3 and T9 they
become co-Sidon sets after restriction to a coset of a subgroup of finite index (A.2). So they are the case treated by KaP
in 1997.

---------------------------------------------------------------------------------------------------------------

## 3. Step-by-step check

### Setting and tools

1. **OK.** Reduction to $L^1_\Lambda$, and "complemented iff Cohen" (`NOTE.md`, items 1-4: averaging over translations, Wendel,
   Cohen's idempotent theorem).
2. **OK.** Density fact and (G1)-(G4), with the constants $K\|J\|\|J^{-1}\|$ in (G2) and $K\|P\|$ in (G3).
3. **OK.** (KP-A) is KaP Theorem 3.1 with Corollary 4.4, (KP-B) is KaP Proposition 2.2. Both are quoted correctly. The
   hypotheses hold: the quotient map of $L^1(G)$ is onto, and Haar measure is finite. The constructor omits the second
   alternative of Corollary 4.4 (uniformly complemented $\ell_p^n$, $1<p<\infty$).

### Theorem 1, Corollary 1.1, Proposition 1.2

4. **OK.** Step 0: $(C(G)/C_{\Gamma\setminus\overline\Lambda})^*=M_\Lambda$ isometrically. The conjugations are right.
5. **OK.** Step 1: $\|\psi\|\le1$, by testing against $\overline{Pf}\,dx\in M_\Lambda$, which has norm at most $\|Pf\|_2$.
6. **OK.** Step 2: $\pi_2(\psi)\le K$. Parseval turns $\sum_i\|\psi y_i\|^2$ into $\sum_{\gamma\in\Lambda}\|T\gamma\|^2$, and the
   characters have weak-2 norm at most 1 in $L^1_\Lambda$ (Bessel).
7. **OK.** Step 3: Pietsch domination on the weak*-compact ball of $M_\Lambda$. Metrizability is not needed.
8. **OK.** Step 4: $\zeta\mapsto\langle f,\zeta*\tilde\zeta\rangle$ is weak* continuous on the ball as a uniform limit. The constant
   $K^2$ is right. A.1 is a shorter proof with the same constant.
9. **OK, attribution incomplete.** LL Theorem 2.1, (iii)$\Rightarrow$(i), is quoted correctly. The older sources are missing
   (Section 5.1).
10. **OK.** C1.1 (a)-(c). Part (c) is the Riemann-Lebesgue lemma.
11. **OK.** P1.2. The argument with the projection $P$ is not needed: the map from $L^1_R/L^1_{R\setminus B}$ into
    $L^1/L^1_{R\setminus B}$ is trivially isometric.

### Section 3 of the claim (finite-subgroup test)

12. **OK.** P2.1: convolution with the Haar measure of $F^\perp$, $f(0)\ge|\Lambda\cap F|$, and the kernel
    $(1-\delta)^{-1}(D_A-\delta D_F)$, which vanishes on $F^\perp$.
13. **OK.** L2.2 (a) duality, (b) with the equality case, (c) products.
14. **OK.** Ex. 2.3: $\theta=2$ and $\theta=3/2$. I recomputed both.
15. **OK.** Ex. 2.4: $|D_N(x)|\le\frac23 3^{m/2}$, hence $C\ge c(2/\sqrt3)^N$.
16. **OK.** P2.5: $V_M=2K_{2M}-K_M$, $\|V_M\|_1\le3$.

### Theorem 3 and Remark 3.6

17. **OK.** L3.1 (Riesz products).
18. **OK.** L3.2: the error is $2P(A^c)\le k(k-1)/N\le k^2/N$, and $\|\nu\|\le\|\mu\|$ survives the weak* limit.
19. **OK.** L3.3: taking real parts is allowed because Walsh functions are real. Averaging keeps both conditions, and the
    limit is invariant.
20. **OK.** L3.4: the lower bound comes from the coefficient functionals, the upper bound from
    $\|w_B\prod(1+a_jr_j)\|_1=1$. The constant is $\|\nu\|$ for real and $2\|\nu\|$ for complex coefficients.
21. **OK.** L3.5: the Gram determinant formula (4.1) and both halves of the Muntz theorem.
22. **OK.** (1)$\Rightarrow$(2): T1 and (KP-A).
23. **OK.** Step A: Hahn-Banach in $C_{\mathbb R}[-1,1]$, the parity projection, restriction to $[0,1]$, then L3.5(b) gives (4.2).
24. **OK.** Step B: L3.5(a) gives $\rho_e=c\delta_0$, hence $D\cap2\mathbb N_0\subset\{0\}$.
25. **OK.** Step C: $\rho_o$ has no mass at 0, hence $D$ has no odd element.
26. **OK.** (3)$\Rightarrow$(4)$\Rightarrow$(5)$\Rightarrow$(1), with explicit measures.
27. **OK.** Isomorphism statement. Eight sets $D$ satisfy (3). $\emptyset$ and $\{0\}$ give dimension at most 1, the other six
    give $L^1$. The positive part is a case of a general fact printed in 1981 (Section 5.2).
28. **OK.** The statement on the failure of (3), and the examples. Two remarks. The set $\mathbb N_0\setminus\{2^m:m\ge1\}$, listed
    as failing through $c_0$, is also not quasi-Cohen (A.2(b)). For finite $D$ the failure is classical: $L^1_{\Lambda_D}$ is
    isomorphic to a Hilbert space. This is in Bourgain, *Walsh subspaces of $L^p$-product spaces*, Seminaire d'analyse
    fonctionnelle (Ecole Polytechnique) 1979-80, exp. 4, Prop. 3 and 4, with a reference to Rosenthal. His Prop. 7, for
    product spaces, covers the finite $D$ in T9.
29. **OK.** R3.6: restriction to countably many coordinates is a norm-one projection, and the quotients embed isometrically.

### Theorem 4

30. **OK.** The theorem and its proof.
31. **GAP, in the comment after the theorem only.** Lines 479-481: "These are the "products of independent pieces" suggested
    as candidates in the kickoff. [...] Theorem 4 shows that none of these is a counterexample." Read as a statement about
    all products of independent pieces, this claims more than the theorem. Theorem 4 covers equal factors, and varying
    factors with a divergent sum. It says nothing if $\sum\log(|A_n|/\theta(A_n))<\infty$ with infinitely many $A_n$ that are
    not subgroups. Such products exist: take $A_n=B_n\cup\{g_n\}$ in $(\mathbb Z/2)^{n+1}$ with $B_n$ a subgroup
    of order $2^n$ and $g_n\notin B_n$. Then $\theta(A_n)\ge\theta(B_n)=2^n$, so $|A_n|/\theta(A_n)\le1+2^{-n}$. The conclusion is still
    true for them (A.5), but the claim does not prove it. Fix: restrict the sentence, or add the argument of A.5.

### Theorem 5

32. **OK.** (a): Hoeffding gives $4e^{-2s^2/n_N}$ per point, the union bound gives $4/n_N$, and $n_N\ge2^{N-1}$ makes this
    summable. The exceptional event does not depend on $C$.
33. **OK.** (b): the grid error is at most $3L^2\cdot\pi/(10L^2)<1$. With $s^2=2(2L+1)\log L$ the failure probability is at most
    $40L^{-2}$.
34. **OK.** The general remark after the proof.

### Theorem 6

35. **OK.** The proof. The limit gives $2\delta\le0$.
36. **OK.** L6.1: $\limsup W(L)/L^2\le16\eta$, uniformly in $\tau$.
37. **OK.** Ex. 6.2: the constant $12\eta$ is right, and the smoothing at the two endpoints is correct.

### Theorem 7, Corollary 7.1, Example 7.2

38. **OK.** The order of $\gamma_1$ is larger than $2n$.
39. **OK.** $\kappa\le1+\pi$ (Abel summation). Numerically $\kappa\le1.93$ for all $n$ tested.
40. **OK.** The pairing of $\mu$ with $\Phi$ gives $\|\mu\|\ge H_n/(2(1+\pi))$.
41. **OK.** C7.1 (a), (b), (c). In (c) the condition $(n+1)\eta<\min(b-a,1-(b-a))$ is what is needed.
42. **OK.** Ex. 7.2: the residue classes for the three kinds of primes, and the sieve count with $X\to\infty$.

### Theorem 8 and Remark 8.1

43. **OK.** The orbits of $U$ are $\{\emptyset\}$ and the sets $\{\max S=n\}$.
44. **OK.** Averaging over $U_N$ and the weak* limit.
45. **OK.** The norm identity $\|\pi_N\mu\|=\sum_{j\le N}|t_j-t_{j+1}|+|t_{N+1}|$ with $t_{j+1}=(t_j+c(j))/2$.
46. **OK.** Each $j\in E$ with $j+1\notin E$ costs at least $1/4$.
47. **OK.** R8.1: $t_{j+1}=(t_j+(p-1)c(j))/p$, and the jump is again at least $1/4$.

### Theorem 9 and Remark 9.1

48. **OK.** (i): $\rho_\epsilon$ is a probability measure exactly for $\epsilon\in[-1/(q-1),1]$.
49. **OK.** (ii): transitivity of $\mathbb F_q^*$ on nontrivial characters, the coupling, and the error $k^2/N$.
50. **OK.** (iii): $c_0$ in the quotient, with constants 2 and $2\|\nu\|$.
51. **OK.** Steps B and C: $|m_k|\le2a^k\|\nu_0\|\to0$ because $a=1/(q-1)<1$.
52. **OK.** R9.1.

### Summary and Section 7

53. **ERROR (wording).** Lines 36-37: what the file leaves open is not "exactly" the class of quasi-Cohen, non-Cohen sets,
    because P1.2, T3 and T9 decide some of them (Section 2.3). The next sentences of the summary partly correct this. Lines
    791-792 use the same word. There the sentence is right as a reformulation of Problem 5 (by C1.1).
54. **OVERSTATED (novelty).** Line 770: "What is new here is reading it as a reduction of Problem 5". HMP p. 112-115 make the
    same reduction for the analogous question on $C(G)$: complemented iff Cohen, quotient of $C(G)$ implies quasi-Cohen, and
    the strengthening to "Cohen" is stated as an open problem. LL p. 173 describe the same results of KwP. For $L^1$ the
    reduction takes one line, because every $L^1(\nu)$ is GT.
55. **OK, and can be upgraded.** Lines 810-813, "$\Lambda$ and $\Gamma\setminus\Lambda$ both quasi-Cohen implies $\Lambda$ Cohen", marked
    second-hand. It is Corollaire 1 in Host-Parreau, Seminaire d'analyse fonctionnelle (Ecole Polytechnique) 1977-78, exp.
    21-22, p. 12, and the Corollaire on HMP p. 163. Both are on Numdam. (LL p. 170 also refers to KwP p. 317.) So, with LL
    Corollary 4.3, $L^1/L^1_\Lambda$ embeds into no $L^1$-space for a counterexample $\Lambda$.
56. **Incomplete.** Lines 792-793: "The only general tool I know for such sets" is $\ell_\infty^n$ in the quotient. KaP Corollary
    4.4 also covers uniformly complemented $\ell_p^n$, $1<p<\infty$. The list of constraints on a counterexample (lines 807-813)
    also omits Dor's theorem, which Bourgain quotes on the first page of the paper that contains Problem 5 (Section 5.2).

---------------------------------------------------------------------------------------------------------------

## 4. Computations rerun

### 4.1 The constructor's script

I reran `sanity_checks.py` on 22 December. The output is identical to `sanity_checks.out` ("ALL OK"). It checks identities only,
and no proof depends on it.

### 4.2 Independent checks (item E: search for a counterexample)

**Method.** For a set $A$ in a finite dual group let $qc(A)$ be the least $\|\mu\|$ with $\widehat\mu\ge1$ on $A$ and $\widehat\mu=0$ off
$A$. This is a linear program. For finite subgroups $F_N$ exhausting $\Gamma$, $\Lambda$ is quasi-Cohen iff $qc(\Lambda\cap F_N)$ stays
bounded, and $\Lambda$ is Cohen iff $I_N=\|\sum_{\gamma\in\Lambda\cap F_N}\gamma\|_1$ stays bounded. A counterexample to one of the
equivalences would therefore show up as boundedness where the theorem predicts growth, or the reverse. Values marked exact
use rational arithmetic. For larger $N$ the lower bounds are exact rational certificates taken from a floating-point dual
solution. Complex moduli are handled by a polygon with relative error below 0.5%.

**Theorems 3 and 9** (`e1_radial.py`, `e6_equivalence_sweep.py`).

- *Averaging step.* For all $D$ and $(q,N)=(2,3..6),(3,2),(3,3),(4,2),(4,3),(5,2)$, the program on the whole group and the
  reduced program with one variable per level agree to $10^{-13}$.
- *Small groups, exact.* For $q=2$, $N\le8$ and all $D$: $qc=1$ exactly for cosets. The next value is $3/2$ for $N\le4$ and $15/8$
  for $5\le N\le8$.
- *Exhaustive sweep, $q=2$.* All 256 sets $D=D_0\cup$ tail with $D_0\subset\{0,\dots,5\}$ and tail from 6 on equal to nothing, the
  even, the odd, or all integers.
  - Condition (3) holds for exactly 8 of them. There $I_N\le2$ for $N\le192$.
  - For the other 248 sets the smallest $I_N$ at $N=12,24,48,96,192$ is $2.71,3.87,5.50,7.80,11.04$.
  - By A.2, 90 sets are quasi-Cohen. For each of them I have an explicit measure that bounds $qc$ for all $N$.
  - For the other 166 sets the smallest exact lower bound for $qc$ at $N=12,24,48$ is $2.71,3.87,5.50$, and each of them grows
    by a factor of at least $1.21$ from $N=24$ to $N=48$.
  - All 82 sets that are quasi-Cohen but fail (3) miss a level $d'\ge1$ in a cofinite parity class, as the theorem says.
- *Exhaustive sweep, $q=3$.* 128 sets. Condition (3) holds for exactly 4, with $I_N\le2$. For the others the smallest $I_N$ at
  $N=12,24,48,96$ is $3.815,5.461,7.770,11.022$. Same dichotomy for quasi-Cohen (34 against 94 sets).
- *Examples, exact lower bounds for $qc$ at $N=6,12,24,48$.* $D=3\mathbb N_0$: $2.5$, $14.4$, $480$, $547058$. $D=\{1\}$: $1.88$, $2.71$,
  $3.87$, $5.50$. Bounded case $D=\mathbb N_0\setminus\{2\}$: $3.34$, $5.34$, $6.94$, $7.88$, with an explicit measure of norm $9.13$
  valid for all $N$.

**Lemma 3.4** (`e5_c0_quotient.py`). Linear programs on $\{-1,1\}^N$, $N\le9$. The quotient norm of $\sum_jy_j$ stays bounded and
below the constant $\|\nu\|$ of the lemma in all six cases tried. For $D'=\{2\}$ it is $1$ for $N=3,\dots,9$, while the $L^1$ norm of
$\sum_jw_{S_j}$ is $2.19$ at $N=9$.

**Theorem 8 and Remark 8.1** (`e2_paley.py`, `e6_equivalence_sweep.py`).

- *Averaging step.* Full and reduced programs agree for all level sets with $(p,N)=(2,2..6),(3,2),(3,3),(5,2)$.
- *All level sets $E\subset\{1,\dots,N\}$, $p=2$, $N\le11$, exact.* $qc\ge\frac14\#\{j\in E:j<N,\ j+1\notin E\}$ always holds. The
  least value with $1,2,3,4,5$ such $j$ is $1,\,3/2,\,17/8,\,89/32,\,441/128$.
- *Even levels.* $qc=1.75,3.11,5.78,11.11$ at $N=4,8,16,32$.
- *Sweep.* 512 sets for each of $p=2,3$. $I_N$ is at most $3.79$ ($p=2$) and $4.88$ ($p=3$) if $E$ is finite or cofinite. Otherwise it
  is at least $30.1$ and $44.8$ at $N=96$.

**Theorem 4 and Lemma 2.2** (`e3_small_groups.py`, `e3b_product_gap.py`). All sets containing 0 in the 12 nontrivial abelian
groups of order at most 9.

- $\theta(A)=|A|$ iff $A$ is a coset, $|A|\le qc(A)\,\theta(A)$, and $qc(A)=1$ iff $A$ is a coset.
- The least $qc$ of a non-coset is $1.2071$, numerically $(1+\sqrt2)/2$.
- $qc$ is multiplicative on 48 random products, to $10^{-13}$.
- For the products of step 31, exact: $|A_n|/\theta(A_n)=3/2,5/4,9/8$ for $n=1,2,3$, but $qc(A_n)=3/2,7/4,15/8,31/16$ for
  $n=1,\dots,4$. So these products are not quasi-Cohen, although Theorem 4 does not apply.

**Theorem 7** (`e4_edge.py`). The edges are verified in exact integer arithmetic for four Bohr sets with $\alpha=\sqrt2$ and
$n=3,10,30$, and for the squarefree numbers with $n\le4$ (for example $n=4$: $B=5042$, $d=4$). The best constant for an edge of
length $n$ on $\mathbb Z/M$ grows from $1.0$ ($n=1$) to $1.88$ ($n=32$), above the proved bound ($0.12$ to $0.49$).

**Example 6.2.** $\varepsilon(L)$ falls from about $0.13$ at $L=2^8$ to $0.007$ at $L=2^{17}$. This is evidence only.

**Appendix A.2** (`e7_coset_restriction.py`). The coset reduction is verified for 208 pairs ($q=2$, $N=9$) and for 14 sets $D$ each
with $q=3,4,5$.

### 4.3 What the computations cannot show

They test conditions (3), (4), (5) and "quasi-Cohen". They do not test the GT property directly. By T1, $qc(\Lambda\cap F_N)$ is a
lower bound for the square of the GT constant, so growth of $qc$ is also growth of that constant. When $qc$ stays bounded, the
programs say nothing about GT. Growth up to a finite $N$ is evidence, not proof. The proofs carry the theorems.

---------------------------------------------------------------------------------------------------------------

## 5. Literature check

### 5.1 Theorem 1 (item B)

**Known since 1981, up to a one-line remark, with the same constant.** The source is F. Lust-Piquard, *Enveloppe inconditionnelle d'un
espace de Banach et factorisation de multiplicateurs*, Orsay, Expose 6, Theoreme IV.1, p. VI.13-15 ($G$ metrizable). For
$B=L^1_\Lambda(G)$ it says that these conditions are equivalent:

- (iii) every multiplier from $L^1_\Lambda$ to $\ell^2$, that is, every $\alpha$ with $(\alpha_\gamma\widehat f(\gamma))_\gamma\in\ell^2$ for all
  $f\in L^1_\Lambda$, belongs to $\ell^2(\Lambda)$;
- (iv) $\Lambda$ is quasi-Cohen (Definition IV.1).

If $L^1_\Lambda$ is GT with constant $K$, then (iii) holds, because $\sum|\alpha_\gamma|^2\le\pi_2(\alpha)^2$ by Bessel's inequality. Her
proof of (iii)$\Rightarrow$(iv) gives a measure of norm at most $K^2$. This is Theorem 1. A.1 repeats her argument.

**The idea is due to Kwapien and Pelczynski.** Lust-Piquard writes, with [8] = KwP, §§2 and 4: "Les principales idées de la
démonstration sont dans [8], pour le cas où $B=L^1_\Lambda(G)$ avec $\mathfrak M(L^1_\Lambda,\ell^2)$ canoniquement isomorphe à $\ell^2$."
That is the case needed here. Two other papers point the same way.

- LL p. 169: Kwapien and Pelczynski "characterized the quasi-Cohen sets Λ by properties of operators acting on the spaces
  $C_Λ(G)$ or $L^p_Λ(G)$, p = 1 or 2 ([K-P], Th. 2.1, 2.2)".
- KaP p. 22: "It is interesting to compare Corollary 5.1 (iii) with the following known fact (cf. [21, Theorem 2.1 and
  Proposition 3.2])", where [21] is KwP. The fact is that, for $S$ Sidon, every bounded $u:L^1_{\Gamma\setminus S}\to H$ is
  Hilbert-Schmidt on $L^2_{\Gamma\setminus S}$.

**Later sources.** HMP p. 112-114 prove, crediting KwP, that $\Lambda$ is quasi-Cohen if $C_\Lambda(G)$ is a quotient of $C(G)$; the
computation on p. 114 is the same. On strengthening the conclusion to "Cohen" they say (p. 115): "Pour l'instant le problème
reste ouvert." LL Theorem 2.1 (p. 172) contains Theorem 1 as (iii)$\Rightarrow$(i), as the constructor says. The extension to
non-metrizable $G$ is routine.

**What the constructor missed.** Of these sources only LL is named for Theorem 1. The constructor read KaP p. 22 but does not
report the remark. The search note for P010 in `source/OPEN_STATUS.md` lists "a 1981 Orsay seminar", and nobody followed it.

**The method cannot give more.** The proof uses only that every bounded $u:L^1_\Lambda\to\ell_2$ is Hilbert-Schmidt on $L^2_\Lambda$. That
property is equivalent to "quasi-Cohen": A.1 gives one direction, and KaP's proof of Corollary 5.2(a) gives the other.

### 5.2 Problem 5 and its analogues in the older literature

None of this is in the claim. The sheet has only the restatement of Problem 5 in KaP (1997).

- **Problem 5 restated as open.** Orsay, Expose 2 (Dechamps, Queffelec), p. II.6, after Bourgain's uncomplemented copy of $L^1$:
  "Le problème invariant correspondant à 3.3 est ouvert." Again in Orsay 89, Expose 4 (Queffelec), p. IV.44: "Rappelons que
  le cas p = 1 est ouvert dans le théorème 2".
- **The nearly isometric case is true.** If $T:L^1(\mu)\to L^1(\nu)$ is an embedding with $\|T\|\|T^{-1}\|<\sqrt2$, then its range is
  complemented. This is a theorem of L. Dor (Ann. of Math. 102 (1975)). Bourgain quotes it on p. 133, in the introduction of
  the paper that contains Problem 5. The survey of Martinez-Abejon, Odell and Popov (Section 5.4), p. 177, adds the bound
  $(2\lambda^{-2}-1)^{-1}$ for the norm of the projection, where $\lambda<\sqrt2$ is the distance. A second proof, for $L^1[0,1]$, is in
  Godefroy-Kalton-Li, arXiv:math/9902007, Theorem II.3. So Problem 5 has the answer "yes" when the Banach-Mazur distance of
  $L^1_\Lambda$ and $L^1(G)$ is less than $\sqrt2$. This is the only known result I found that proves complementation from an
  isomorphism.
- **The $L^p$ analogue is false for $1<p<2$.** Theoreme 2 of the same expose in Orsay 89 says: for every $p\in(1,2)$ there is
  $E\subset\mathbb Z$ with $L^p_E$ isomorphic to $L^p$ and not complemented in $L^p$. For $p<4/3$ this is already in Orsay, Expose 3
  (Dechamps), Exemple 6, p. III.6. The set is $\{n\le0\}$ together with a $\Lambda(s)$ set of positive integers, $2<s<p'$, that is
  not $\Lambda(p')$. The proof uses the Riesz projection, so it does not work for $p=1$.
- **The converse is true.** Orsay, Expose 3, Exemple 2, p. III.3-4, for $1\le p\le\infty$: if $\Lambda$ is in the coset ring,
  countable and infinite, then $L^p_\Lambda$ is isomorphic to $L^p(0,1)$. The positive isomorphism statements in T3, T8, T9 and
  C7.1(b) are special cases.
- **The $C(G)$ analogue is true.** Pelczynski, 7th Winter School on Abstract Analysis (Prague 1979), p. 49, Theorem 1.1: $\Lambda$ is
  a Cohen set iff $C_\Lambda$ is an $\mathcal L_\infty$-space.

### 5.3 The structure of quasi-Cohen sets (missed by the constructor)

HMP call a measure *quasi-idempotente* if $\widehat\mu(\gamma)=0$ or $|\widehat\mu(\gamma)|\ge1$ for every $\gamma$. Quasi-Cohen sets are the
spectra $E_1(\mu)$ of these measures.

- **p. 86-87, Theoreme 2 (Mela) and Remarque (1.4.1).** For every nontrivial quasi-idempotent $\mu$ there is a compact subgroup
  $H$ such that $\mu_H$, the part of $\mu$ carried by cosets of $H$, is nontrivial and has the same spectrum as an idempotent
  measure $\sum_{j\le n}\gamma_jm_H$. "Dans ce cas le résultat est établi par GLICKSBERG [4]" (Lecture Notes in Math. 266, 1971).
- **p. 94, Corollaire 1.** If the spectrum is infinite, $H$ is not open.
- **p. 85-86, Exercice (1.3.4).** The argument shows that an infinite quasi-Cohen subset of $\mathbb Z$ cannot have arbitrarily
  long gaps (sets bounded on one side are excluded by the F. and M. Riesz theorem).
- **p. 115-116, with Exercice (5.1.3).** If $E$ is quasi-Cohen, $1_E$ is a Fourier multiplier of $L^p(G)$ for $p$ close enough to 2.
- **p. 163, Corollaire.** "Si E et Γ∖E sont des quasi-Cohen, alors E est un ensemble de Cohen." This is already in Host-Parreau
  1977-78 (step 55).
- **p. 211.** The spectrum of a strongly continuous $\varepsilon$-quasi-idempotent measure contains no arbitrarily long arithmetic
  progressions (Host-Parreau, C. R. Acad. Sci. Paris 287 (1978)).

From the first two items one gets statement (S) in A.4: *an infinite quasi-Cohen set agrees, up to a set of density 0, with a
nonempty finite union of cosets of an infinite subgroup.* For $\Gamma=\mathbb Z$ it is a nonempty periodic set up to density 0. I
derived (S) from the cited pages. It is not printed in this form.

### 5.4 Theorem 8

- **The question.** Martinez-Abejon, Odell, Popov, Mat. Stud. 24 (2005), p. 178, record G. Schechtman's question whether the span
  of "half" of the Haar system, $\{h_{2^{2k}+l}\}$, is isomorphic to $L_1$.
- **The answer.** Sp Theorem 1.1: "Let X0 and X1 denote the closed linear spans of the even, respectively odd, levels of the
  Haar system in L1. Then X0 and X1 are not isomorphic to L1." Sp Corollary 3.4: "Let S ⊂ N0, and assume that both S and
  N0 \ S are infinite. Then XS is isomorphic to X0."
- **The proof** gives a bounded operator $X_0\to\ell_2$ of norm at most $\sqrt2$ that is not 2-summing. So $X_0$ is not GT, which is
  exactly (1)$\Rightarrow$(3) of Theorem 8. (The constructor's level $n$ is Speckhofer's level $n-1$.)
- **Status of the source.** Unrefereed. The author states that ChatGPT found the main proof and that the results are formalized
  in Lean 4. I did not check the formalization. I checked the proofs by hand, and they are correct.
- **What Theorem 8 adds.** The statement that $\Lambda_E$ is not even quasi-Cohen, the description of these sets as the invariant
  sets of a group, and the link to Problem 5. The first also follows from (S) (A.7).
- **Remark 8.1.** J. Pham, arXiv:2611.29017 (21 November 2026, unrefereed, AI-assisted), Proposition 3.1, proves the analogous
  statement for constrained martingale spaces on $m$-ary trees. With $m=p^2$ it covers the even and the odd levels, and Sp
  Lemma 3.3 extends this to every infinite, co-infinite $E$ (my deduction).
- **Related.** Dilworth, Kutzarova, Ostrovskii, Speckhofer, arXiv:2609.31542, Theorem 1 (unrefereed, AI-generated proof): $L_1/Y$
  has cotype 2 for the span $Y$ of any set of Haar functions. So the $\ell_\infty^n$ criterion of KaP cannot reach these sets.

### 5.5 Class by class (item D)

| Class | Statement found in print? | Shortest route from the literature |
|---|---|---|
| P1.2 | as KaP Cor. 5.1 for $R=\Gamma$ | the same proof |
| T3, T9 radial | no (only finite $D$, which is classical) | A.2: T1, de Finetti, KaP Cor. 5.1 |
| T4 products | no | A.5: elementary |
| T5 random | no | A.6: T1 and HMP p. 115; for $\mathbb Z$ also (S) |
| T6, Ex. 6.2 | no | A.6, or (S): density $\delta$ in every residue class |
| T7 | no | A.3: F. and M. Riesz |
| C7.1(b), Ex. 7.2 | no | arbitrarily long gaps, excluded by the argument of HMP p. 85-86 |
| C7.1(c) Bohr sets | no | (S): density $b-a$ in every residue class |
| T8 Haar levels | **yes** | Sp, for the statement about GT |
| R8.1 | in substance | Pham and Sp Lemma 3.3 |

**Overlap with KwP (1980).** The results quoted from KwP in Orsay, HMP, KaP and LL are: characterizations of quasi-Cohen sets by
operators and multipliers (Th. 2.1, 2.2), "$C_\Lambda$ a quotient of an $L^\infty$-space implies quasi-Cohen" (Prop. 2.2), and "$E$ is
Sidon iff every subset of $E$ is the complement of a quasi-Cohen set" (Th. 3.2). Pelczynski's note of 1979 (Section 5.2) adds
results on Sidon sets and cotype 2, and on Marcinkiewicz sets. None of these concerns radial, product, random or Haar-level
sets. So I have evidence of overlap for Theorem 1 only. I cannot exclude more.

### 5.6 Not read

- **KwP (1980).** The publisher returns an access error, and OpenAlex lists no open copy. The open zbMATH record (Zbl 0435.43002)
  has no review. Its keywords are "absolutely summing operators", "translation invariant spaces of functions", "Sidon sets" and
  "lambda(2)-sets". If Theorems 3-7 or 9 are in print, this paper is the first place to look.
- Glicksberg, Lecture Notes in Math. 266; Mela, Studia Math. 72 (1982); Host-Parreau, C. R. Acad. Sci. 287 (1978). I use them only
  as quoted by HMP.
- Host-Parreau, Ann. Inst. Fourier 28 (1978): read only p. 143-145.
- Dor, Ann. of Math. 102 (1975): used only as quoted by Bourgain, by the 2005 survey and by Godefroy-Kalton-Li.
- Rosenthal, *Convolution by a biased coin*, The Altgeld Book 1975/76. It is the source of the finite radial case (step 28).
- Hare, Tomczak-Jaegermann, *Some Banach space properties of translation invariant subspaces of $L^p$*, in Analysis at Urbana
  I (1989), 185-195.
- Kislyakov, *Banach spaces and classical harmonic analysis*, in the Handbook of the Geometry of Banach Spaces, vol. 1 (2001).
  Pelczynski, *Four lectures on translation invariant Banach spaces [...]*, Seminaire Choquet 1978-79. Pisier's CBMS book on
  factorization. These could discuss Problem 5 or Theorem 1. I had no access to them.

### 5.7 Searches

- OpenAlex, papers citing KwP (37), Bourgain 1981 (50), KaP (48), Martinez-Abejon-Odell-Popov (3), LL (0): checked by title. None
  settles Problem 5.
- The other volumes of the Orsay series (83-01, 84-01, 1987), searched by keyword: nothing on $p=1$. Volume 83-01 treats the
  case $1<p<\infty$ (Bourgain's characterization of the complemented $L^p_\Lambda$ that are isomorphic to $L^p$).
- The companion paper Kwapien-Pelczynski, Michigan Math. J. 25 (1978) 173-181, read in full: it treats only the disc algebra
  and $L^1/H^1_0$.
- arXiv metadata of November-December 2026 (30,675 records) and the project's local registries: only the preprints of 5.4 are
  related.
- OpenAlex and web searches for "quasi-Cohen", radial or Hoeffding subspaces of $L^1$, and Problem 5 itself: no source states
  Theorems 3, 4, 5, 6, 7 or 9.
- arXiv title and abstract search on 22 December, 25 queries (quasi-Cohen sets, coset ring, translation-invariant and
  complemented subspaces, spans of Walsh and Haar functions, Sidon sets): only KaP and Sp are related.

---------------------------------------------------------------------------------------------------------------

## 6. Verdict

### 6.1 Per theorem

As in the table of Section 0. **Overall: VALID WITH MINOR FIXES, with Theorem 1, Corollary 1.1 and Theorem 8 KNOWN.** No proof has
to change.

### 6.2 Fixes

1. **T8, R8.1:** tag KNOWN. Cite Speckhofer, Martinez-Abejon-Odell-Popov p. 178 and Pham. State what is added (Section 5.4).
2. **T1, C1.1:** tag KNOWN. Cite Orsay, Expose 6, Theoreme IV.1 (with its credit to KwP), HMP p. 112-115 and LL.
3. **T3, T5, T6, T7, T9, C7.1:** say that they follow from T1 with KaP Cor. 5.1, HMP Ch. III, or the F. and M. Riesz theorem.
4. **Lines 36-37 (and 791-792):** do not call the open part "exactly" the quasi-Cohen, non-Cohen sets. Describe the open core
   as in Section 2.3.
5. **Line 770:** do not call the reduction new (step 54).
6. **Lines 479-481 (after T4):** restrict the sentence to products with a divergent sum, or add the argument of A.5.
7. **Lines 810-813:** replace "second-hand" by the two references of step 55.
8. **Section 7:** add the second alternative of KaP Cor. 4.4 and Dor's theorem to the list of tools and constraints (step 56).
9. **Everywhere:** replace "Problem 5 has a positive answer for class X" by "class X contains no counterexample" where the
   hypothesis is never met.
10. **Optional:** cite Orsay, Expose 3, Exemple 2, for the isomorphisms with $L^1$. Drop the projection argument in P1.2. Note
    that $\mathbb N_0\setminus\{2^m:m\ge1\}$ is also not quasi-Cohen.

### 6.3 The sheet and OPEN_STATUS.md

Whatever is decided about the claim, the coordinator should correct the literature record. The sheet says that Problem 5 "is
untouched" by KaP, and `source/OPEN_STATUS.md` (P010) adds "no later progress" in its table and "no partial results exist to build
on" in its text. The two statements of `OPEN_STATUS.md` are wrong, and the sheet is incomplete. The literature contains:

- the positive answer in the nearly isometric case: $L^1_\Lambda$ is complemented if its Banach-Mazur distance to $L^1(G)$ is less
  than $\sqrt2$ (Dor 1975, quoted by Bourgain on p. 133);
- a necessary condition: if $L^1_\Lambda\cong L^1$, then $\Lambda$ is quasi-Cohen (immediate from Orsay 1981 and from LL 2001);
- its consequences (HMP 1986): the structure theorem, $L^p$ multipliers for $p$ near 2, and $\Gamma\setminus\Lambda$ not quasi-Cohen
  unless $\Lambda$ is Cohen;
- the case of Haar levels (Speckhofer 2026, unrefereed);
- the converse (true), and the analogues for $C(G)$ (true) and for $L^p$, $1<p<2$ (false), see Section 5.2;
- explicit statements that Problem 5 is open, in 1981 and 1989. The sheet lists only KaP (1997).

As far as I can see, the problem itself is still open.

### 6.4 Are the new classes qualitative progress?

No. For non-quasi-Cohen sets the obstruction is a published theorem, and the remaining work is to recognise that concrete sets
are not quasi-Cohen. The literature already contains stronger tools for that. For quasi-Cohen, non-Cohen sets, where Problem 5
is really open, Theorems 3 and 9 add sets that are not themselves co-Sidon, for example $\{w_S:|S|\ne2\}$. But a coset restriction
turns them into co-Sidon sets, and the theorem of 1997 applies. No new obstruction to $L^1_\Lambda\cong L^1$ appears anywhere.
Theorems 3 and 9 are clean classifications that I did not find in print. That is their value.

---------------------------------------------------------------------------------------------------------------

## Appendix. Short derivations from known results

They show how close the claims are to the literature. A.1 is Lust-Piquard's proof. The others are my derivations, unrefereed.
The audit of Section 3 does not depend on them.

**A.1 Theorem 1.** Let $\pi_2(u)\le K\|u\|$ for all $u:L^1_\Lambda\to\ell_2$. For finitely many $c_\gamma\ge0$ ($\gamma\in\Lambda$) put
$g=\sum c_\gamma\gamma$ and $Tf=(\sqrt{c_\gamma}\,\widehat f(\gamma))_\gamma$ on $L^1_\Lambda$.

- $\|Tf\|^2=\sum c_\gamma|\widehat f(\gamma)|^2=(g*f*\tilde f)(0)\le\|g\|_{C/C_{\Gamma\setminus\Lambda}}\|f\|_1^2$, because adding to $g$ a
  function with spectrum off $\Lambda$ changes nothing.
- The restriction of $T$ to $L^2_\Lambda$ has Hilbert-Schmidt norm $(\sum c_\gamma)^{1/2}$, which is at most $\pi_2(T)\le K\|T\|$.
- So $\sum c_\gamma\le K^2\|g\|_{C/C_{\Gamma\setminus\Lambda}}$. Hahn-Banach gives $\mu\in M_\Lambda$ with $\|\mu\|\le K^2$ and
  $\mathrm{Re}\,\widehat\mu\ge1$ on $\Lambda$. $\square$

**A.2 Theorems 3 and 9 from Theorem 1 and KaP Corollary 5.1.** Let $L^1_{\Lambda_D}$ be GT, and $a=1/(q-1)$.

- (a) By Theorem 1, averaging over the symmetries, and de Finetti, there is a finite real measure $\nu$ on $[-a,1]$ whose
  moments $g(k)=\int\epsilon^kd\nu$ satisfy $g=0$ off $D$ and $g\ge1$ on $D$.
- (b) By dominated convergence $g(k)=\nu(\{1\})+(-1)^k\nu(\{-1\})+o(1)$. So $D$ is finite or cofinite in each parity class if $q=2$, and
  finite or cofinite in $\mathbb N_0$ if $q\ge3$, because then $a<1$. If a class is finite, all its large moments vanish. Then the
  corresponding image measure is carried by $0$, and $D$ has no level $k\ge1$ in that class. The Muntz theorem is not needed.
- (c) Suppose a class is cofinite but misses a level $\ge1$. Let $d'$ be the largest missing level. For $q=2$ let
  $R=\{w_S:S\supset\{1,\dots,d'-1\},\ |S|\equiv d'\bmod2\}$. This is a coset of a subgroup $\Gamma_1$ of index $2^{d'}$, and
  $R\setminus\Lambda_D=\{w_{\{1,\dots,d'-1,j\}}:j\ge d'\}$. For $q\ge3$ let $R$ be the set of characters with a fixed nontrivial value in
  the coordinates $i<d'$. Then $R\setminus\Lambda_D$ consists of the characters of $R$ with exactly one further coordinate, and
  possibly one more point. In both cases $R\setminus\Lambda_D$ is a translate of an infinite Sidon set in $\Gamma_1$.
- (d) $L^1_{\Lambda_D\cap R}$ is complemented in $L^1_{\Lambda_D}$, so it is GT. It is isometric to $L^1_{\Gamma_1\setminus S}$ with $S$
  infinite Sidon. This contradicts KaP Corollary 5.1. $\square$

Parts (a) and (b) also classify the quasi-Cohen radial sets. For $q=2$: $D\cap2\mathbb N_0$ is contained in $\{0\}$ or cofinite in
$2\mathbb N_0$, and $D\cap(2\mathbb N_0+1)$ is empty or cofinite in $2\mathbb N_0+1$. For $q\ge3$: $D\subset\{0\}$ or $D$ is cofinite. For the
"if" part take a multiple of the measure with moments $\prod_m(r^k-r^m)^2$, $m$ over the missing levels, $0<r<1$ (for $q=2$ in each
parity class separately).

**A.3 Theorem 7, qualitative form.** Let $\mu\in M_\Lambda$, $\widehat\mu\ge1$ on $\Lambda$, and let $\Lambda$ have edges of every length $n$. Let
$\sigma_n$ be the image of $\overline{\gamma_0}\mu$ under $\gamma_1:G\to\mathbb T$. Then $\|\sigma_n\|\le\|\mu\|$ and
$\widehat\sigma_n(j)=\widehat\mu(\gamma_0+j\gamma_1)$. So $\widehat\sigma_n(j)\ge1$ for $-n\le j\le-1$ and $\widehat\sigma_n(j)=0$ for $1\le j\le n$. A weak*
limit $\sigma$ has $\widehat\sigma(j)=0$ for all $j\ge1$ and $\widehat\sigma(j)\ge1$ for all $j\le-1$. By the F. and M. Riesz theorem $\sigma$
is absolutely continuous, so $\widehat\sigma(j)\to0$ as $j\to-\infty$, a contradiction. $\square$ This is the known fact that $\mathbb N$ is not
quasi-Cohen (LL p. 174), made local.

**A.4 Statement (S).** *Let $\Lambda$ be infinite and quasi-Cohen. Then there are an infinite subgroup $A\le\Gamma$ and a nonempty
finite union $P$ of cosets of $A$ such that $\Lambda\triangle P$ has Banach density 0 in every coset of $A$.*

- Take $\mu\in M_\Lambda$ with $|\widehat\mu|\ge1$ on $\Lambda$, and $H$, $\mu_H$ from HMP p. 86-87 and p. 94. Put $A=H^\perp$. It is infinite because
  $H$ is not open. Then $|\widehat\mu_H|\ge1$ on a nonempty finite union $P$ of cosets of $A$, and $\widehat\mu_H=0$ off $P$.
- $\nu=\mu-\mu_H$ gives mass 0 to every coset of $H$. So for each $\gamma$ the function $a\mapsto\widehat\nu(\gamma+a)$ on $A$ is the transform
  of a measure on $G/H$ without atoms. By Wiener's theorem $|\widehat\nu|^2$ has mean 0 on $\gamma+A$.
- On $\Lambda\triangle P$ exactly one of $\widehat\mu$, $\widehat\mu_H$ vanishes, so $|\widehat\nu|\ge1$ there. Hence $\Lambda\triangle P$ has density 0.
  $\square$

Consequences for $\Gamma=\mathbb Z$, where $A=d\mathbb Z$ and $P$ is periodic:

- arbitrarily long gaps are impossible (C7.1(b), Ex. 7.2);
- a density strictly between 0 and 1 in every residue class is impossible (T5(b), T6, C7.1(c));
- $\Lambda\triangle P$ contains no arbitrarily long arithmetic progressions, which implies C7.1(a). To see this, replace $\mu$ by
  $\mu*\tilde\mu$, so that $\widehat\mu$ takes values in $\{0\}\cup[1,\|\mu\|]$. Take a polynomial $p$ with $p(0)=0$ and $p\approx1$ on
  $[1,\|\mu\|]$, and apply HMP p. 211 to the continuous part of $p(\mu)$, whose transform is close to $1_\Lambda-1_P$.

**A.5 Theorem 4 for all products.** If $0\in A_n$, then $\prod A_n$ is quasi-Cohen iff all but finitely many $A_n$ are subgroups.

- By linear programming duality, $qc(A\times B)=qc(A)\,qc(B)$.
- If $A$ is not a coset, $qc(A)\ge1+\frac1{18}$. Indeed let $\|\mu\|\le1+\varepsilon$, $\widehat\mu\ge1$ on $A$, $\mu=h|\mu|$. Then
  $\|\gamma-h\|_{L^2(|\mu|)}\le\sqrt{2\varepsilon}$ for $\gamma\in A$. So
  $|\widehat\mu(\gamma_1-\gamma_2+\gamma_3)|\ge\|\mu\|-3\sqrt{2\varepsilon}\,\|\mu\|^{1/2}>0$ for $\gamma_i\in A$ if $\varepsilon<\frac1{18}$. Then $A$ is
  closed under $\gamma_1-\gamma_2+\gamma_3$, so it is a coset.
- Infinitely many non-subgroups therefore force $qc(\Lambda\cap F_N)\to\infty$. If only finitely many $A_n$ are not subgroups, $\Lambda$ is
  a finite union of cosets. $\square$

**A.6 Theorems 5 and 6 and Example 2.4 from HMP p. 115.** Suppose $1_\Lambda$ is a multiplier of $L^r$ for some $r\in(1,2)$. Let $F_N$ be
finite subgroups (or intervals in $\mathbb Z$), $0<\delta<1$, and $f=\sum_{\gamma\in F_N}(1_\Lambda(\gamma)-\delta)\gamma$. Then
$\|f\|_r\le C\|\sum_{F_N}\gamma\|_r\le C'|F_N|^{1-1/r}$. On the other hand
$c|F_N|\le\|f\|_2^2\le\|f\|_\infty^{2-r}\|f\|_r^r$. If $\|f\|_\infty=o(|F_N|)$, this gives $\|f\|_r^r/|F_N|^{r-1}\to\infty$, a contradiction. So
a set that is Fourier-uniform along $F_N$ is not quasi-Cohen. $\square$

**A.7 Theorem 8, "not quasi-Cohen", from (S).** Let $E$ be infinite and $\Lambda_E$ quasi-Cohen, with $A$, $P$ as in (S). Choose a basis
$a_1,a_2,\dots$ of $A$ with increasing top indices $m_i=\max a_i$. In $\gamma+\mathrm{span}(a_1,\dots,a_n)$ the density of $\Lambda_E$ is
$\sum_{i\le n}2^{i-1-n}1_E(m_i)+o(1)$, the same for every $\gamma$. So $P=\Gamma$, $A$ has finite index, all large integers are among the
$m_i$, and the density tends to 1. This forces $m_n\in E$ for large $n$, so $E$ is cofinite. $\square$
