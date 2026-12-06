# bdfkk-sumset: deep status (sharp sumset exponent in {0,...,M-1}^r)

Written 2026-12-05 11:55 PT by the deep-status worker (role: prompts/DEEP_STATUS.md).
Catalog IDs: MEM-002 (catalog/memorial_and_attributions.md) and LD-001 (catalog/attributions_from_abstracts.md).
Both entries currently say "OPEN for M >= 4 (m >= 3)". That is out of date (see Section 0).

## 0. Verdict: SOLVED for every M >= 2 (by a preprint that has not been refereed)

- **Solution.** F. Goncalves and D. Radchenko, "Sharp Lower Bounds for Sumsets in Hypercubes", arXiv:2607.01458,
  v1 of 1 Jul 2026. On 5 Dec 2026 it is still the only version: the abs page shows one entry, "[v1] Wed, 1 Jul 2026
  20:28:24 UTC (24 KB)". It is not withdrawn and has no journal reference. The HTML rendering is dated Aug 24 2026,
  but that is the same v1.
- **What it proves.** For f_j : Z^d -> [0,inf) with supp f_j in [m_j]^d = {0,...,m_j}^d,
  ||f_1 sup* ... sup* f_n||_1 >= prod_j ||f_j||_{p_{M,m_j}}, where M = m_1+...+m_n and
  p_{n,m} := n log(m+1)/(m log(n+1)).
- **Why this answers Bourgain.** Take n = 2 and m_1 = m_2 = m = M-1. Then p_{2m,m} = 2 log(m+1)/log(2m+1) =
  1/tau'_M. With f = 1_A and g = 1_B this gives |A+B| >= (|A||B|)^{tau'_M}, tau'_M = log(2M-1)/(2 log M), for all
  A, B in {0,...,M-1}^r and all r. This is exactly BDFKK's "Likely, inequality (5.1) holds with tau = tau'".
- **Timing.** The paper postdates Hosle (arXiv:2606.07946, 6 Jun 2026) and Hosle-Ivanisvili (arXiv:2606.25350,
  24 Jun 2026). The earlier "open for M >= 4" assessment was based on those two papers.
- **Recommendation.** Mark MEM-002 / LD-001 SOLVED in OPEN_STATUS.md and drop this target from the attack list
  (PROTOCOL: "Never attack a solved problem").
- **Confidence: high.** I read the full TeX source and checked the logical chain of the main proof (Section 3.8).
  The two load-bearing statements also pass floating-point tests (tagged NUMERICAL in Section 3.9). No erratum,
  dispute or counterexample was found anywhere. The only caveats are that the paper is unrefereed and has no
  citing papers yet (Section 4).

Entry for OPEN_STATUS.md (protocol format):

```
### MEM-002 / LD-001  BDFKK sharp sumset exponent in {0,...,M-1}^r  -- STATUS: SOLVED
- Evidence: F. Goncalves, D. Radchenko, "Sharp Lower Bounds for Sumsets in Hypercubes", arXiv:2607.01458
  (v1, 1 Jul 2026; unrefereed). Theorem 1: ||f_1 sup* ... sup* f_n||_1 >= prod_j ||f_j||_{p_{M,m_j}} for
  supp f_j in {0,...,m_j}^d, M = sum m_j, p_{n,m} = n log(m+1)/(m log(n+1)). With n = 2 and m_1 = m_2 = M-1
  this is |A+B| >= (|A||B|)^{log(2M-1)/(2 log M)} for all A, B in {0,...,M-1}^r, i.e. BDFKK (5.1) with
  tau = tau'. Earlier cases: M = 2 Woodall 1977; M = 3 Becker-Ivanisvili-Krachun-Madrid, arXiv:2404.04486,
  Combinatorica 45 (2025) Paper 48; partial results for all M in Hosle arXiv:2606.07946 and
  Hosle-Ivanisvili arXiv:2606.25350.
- What remains: nothing of the BDFKK question. A full characterization of equality cases is not in the
  literature (Section 3.3).
- Searches done: see Section 2 (arXiv API author/abstract/title queries, Semantic Scholar citations of
  1008.4535, 2404.04486, 2606.07946, 2606.25350 and 2607.01458, web search, MathOverflow q/453574).
- Most recent source confirming openness (before the solution): Hosle-Ivanisvili, arXiv:2606.25350
  (24 Jun 2026). It records that BDFKK "suggested that this exponent should be optimal" and that BIKM
  "proved the sharp full-alphabet result for $m=2$", with nothing beyond m = 2. Superseded by
  arXiv:2607.01458 one week later.
```

## 1. Original statement (verbatim, arXiv:1008.4535v3 TeX, Section 5 "A sumset estimate in product sets")

Source: /agent/work/arxiv/txt/1008.4535v3.txt, lines 1171-1192. \numberwithin{equation}{section}, so (A+B) is
(5.1). Published as Duke Math. J. 159 (2011) 145-185, doi:10.1215/00127094-1384809.

```
\begin{thm}\label{sumset} Let $r,M\in\NN, M\ge2$ and
$\cC=\cC_{M,r}=\{0,\dots,M-1\}^r$. Let $\tau=\tau_M$ be the solution
of the equation
$$\left(\frac1M\right)^{2\tau}+\left(\frac{M-1}M\right)^{\tau}=1.$$
Then for any subsets $A,B\subset\cC$ we have
\be\label{A+B}
|A+B|\ge(|A||B|)^\tau.
\ee
\end{thm}

Observe that for $A=B=\cC$ we have $|A+B|=|A|^{\tau'}|B|^{\tau'}$
where
$$\tau'=\tau'_M=\frac{\log(2M-1)}{2\log M}.$$
By Theorem \ref{sumset}, $\tau\le\tau'$. On the other hand, $\tau>1/2$.
If $M\to\infty$ then
\be\label{asymptau}
u^{2\tau}=1-(1-u)^\tau\sim\frac u2,\quad 2\tau-1\sim\frac{\log2}{\log M}
\sim2\tau'-1.
\ee
So, the asymptotic behavior of $2\tau_M-1$ as $M\to\infty$ is sharp.
Likely, inequality \eqref{A+B} holds with $\tau=\tau'$.  This was proved
in the case $M=2$ by Woodall \cite{Wood}.
```

- **Type:** conjecture ("Likely").
- **Normalization.** Sums are in Z^r, with no wrap-around. The problem asks for the same exponent on |A| and |B|,
  uniformly in the dimension r.
- **Dictionary.** Later papers write m = M-1 and C_m^d = {0,...,m}^d. BDFKK's tau'_M is q_m :=
  log(2m+1)/(2 log(m+1)). BDFKK's tau_M is the tau_m of BIKM and Hosle, defined by 1 + (m(m+1))^tau = (m+1)^{2tau}.

Values (computed here):

| M | m | tau_M (BDFKK) | tau'_M = q_m |
|---|---|---|---|
| 2 | 1 | 0.694242 | 0.792481 |
| 3 | 2 | 0.659684 | 0.732487 |
| 4 | 3 | 0.641997 | 0.701839 |
| 5 | 4 | 0.630756 | 0.682606 |
| 6 | 5 | 0.622787 | 0.669145 |

## 2. Searches done (2026-12-05, 11:30-11:50 PT)

- **arXiv API, author queries** (total hits in brackets): au:Hosle [7], au:Krachun AND au:Ivanisvili [1],
  au:Becker AND au:Ivanisvili [1], au:Ivanisvili [76], au:Madrid_J [19], au:Krachun [21], au:Becker_L [8],
  au:Gaitan [121], au:Radchenko_D [9], au:Radchenko AND au:Goncalves [2].
- **arXiv API, abstract and title queries** (sorted by date; every 2025-2026 hit was screened):
  - abs:"max-convolution" [22], abs:"max convolution" [22], abs:"sup-convolution" [22]
  - abs:BDFKK [1], abs:Bourgain AND abs:Dilworth [3]
  - abs:Woodall [58], abs:Woodall AND abs:cube [0], abs:"Woodall" AND abs:"sumset" [0], abs:"Hajela" AND
    abs:"Seymour" [0]
  - abs:Stolarsky [53], abs:Hosle [2], abs:Becker AND abs:Krachun [2]
  - abs:"geometric block" [22], abs:"geometric blocks" [22], abs:"lattice path norm" [1], abs:"chain-of-cubes" [1]
  - abs:sumset AND abs:hypercube [6], abs:sumsets AND abs:hypercube [6], abs:sumset AND abs:cube [4],
    abs:sumsets AND abs:cube [4], abs:sumset AND abs:"discrete cube" [0], abs:sumset AND abs:"dimension-free" [2],
    abs:sumsets AND abs:"product sets" [19], abs:"sumset inequality" [7], ti:sumset AND ti:cube [1],
    ti:sumsets AND ti:cube [1]
  - abs:"discrete Brunn-Minkowski" [2], ti:Brunn-Minkowski AND abs:cube [3], abs:"Brunn-Minkowski" AND
    abs:"discrete cube" [0], abs:"Minkowski sum" AND abs:"discrete cube" [0]
  - abs:"Prekopa-Leindler" AND abs:sumset [0], abs:"Aleksandrov-Fenchel" AND abs:sumset [0],
    abs:"restricted isometry" AND abs:sumset [1]
  - Query logs: /agent/work/bdfkk/q_*.txt.
- **Semantic Scholar citations:**
  - arXiv:1008.4535: 257 citing papers. All 2023-2026 titles were screened. The relevant ones are 2404.04486
    (and its journal version), 2507.06115, 2606.07946, 2607.01458 and 2610.07490. The rest concern compressed
    sensing, RIP constructions, coding, control or other unrelated topics.
  - BIKM (arXiv:2404.04486): 7 citing papers, namely 2610.07490, 2607.01458, 2606.07946, 2512.18188, 2507.06115,
    2507.01359 and 2402.18297.
  - arXiv:2606.07946, arXiv:2606.25350 and arXiv:2607.01458: 0 citing papers.
- **Web search:**
  - The title of arXiv:2607.01458 returns arXiv, Radchenko's publication list (entry 52, listed as a 2026
    preprint) and one automated review page (Section 4).
  - A query on the BDFKK exponent wording returns arXiv:2607.01458, Hosle, Hosle-Ivanisvili and the STOC 2011
    version of BDFKK.
  - MathOverflow q/453574 ("Estimate of Minkowski sum", the question BIKM answered): the answer citing BDFKK
    Theorem 5 was last edited on Mar 11 2025. That edit adds an update on BIKM saying they don't settle the
    question for higher d. There is no later update; the last comment is from Oct 31 2025.
- **Papers read in full (TeX sources in /agent/work/bdfkk/):** BIKM 2404.04486v2, Hosle 2606.07946v1,
  Hosle-Ivanisvili 2606.25350v1 (Sections 1-3, 4 partly, 7), Goncalves-Radchenko 2607.01458v1 (all), and the
  literature paragraph of Shao-Sun 2610.07490.
- **Abstracts checked and found not relevant to this question:** 2507.06115 (Young's inequality on {0,1}^d),
  2507.01359, 2512.18188 (sup of convolutions on {0,1}^d), 2511.04806 (Ruzsa's discrete Brunn-Minkowski),
  2611.14475 (explicit RIP).
- **Result.** Exactly one paper proves M = 4 or general M: arXiv:2607.01458. No paper proves M = 4 alone. No paper
  disputes or refutes the claim.

## 3. State of the art (exact)

### 3.1 The one-dimensional inequality

For m in N and q_m = log(2m+1)/(2 log(m+1)), the inequality (Hosle's (maxconv), BDFKK's (5.4) with tau = tau') is

  (MC_m)   sum_{k=0}^{2m} ( max_{i+j=k} x_i y_j )^{q_m}  >=  (sum_{i=0}^m x_i)^{q_m} (sum_{j=0}^m y_j)^{q_m}.

Here i, j range over {0,...,m}. The functional form used by BIKM and Goncalves-Radchenko (GR) sets f = x^{q_m},
g = y^{q_m}, with (f sup* g)(k) = max_{i+j=k} f(i)g(j):

  ||f sup* g||_{l^1}  >=  ||f||_{1/q_m} ||g||_{1/q_m},   with supp f, supp g contained in {0,...,m}.

### 3.2 Why (MC_m) implies the conjecture, and in exactly which form

1. **Tensorization (PROVED).** This is BDFKK's proof of Theorem 5, and in functional form BIKM Theorem 2.1
   ("Compressing dimension", valid for any exponents p_1,...,p_n and supports S_j^d; reproduced in the GR
   appendix).
   - Slice A and B in {0,...,m}^r by the last coordinate, giving A_i, B_j in {0,...,m}^{r-1}.
   - Let D = A+B. Its slices satisfy D_k ⊇ ∪_{i+j=k} (A_i + B_j), so |D_k| >= max_{i+j=k} |A_i+B_j|.
   - By induction on r, |A_i+B_j| >= (|A_i||B_j|)^p.
   - Summing over k and applying (MC_m) with x_i = |A_i| and y_j = |B_j| gives |A+B| >= (|A||B|)^p.

   The input needed is (MC_m) for **arbitrary** nonnegative x, y: slice sizes are not monotone and may vanish.
   The full cube shows that p <= q_m is necessary.
2. **Monotonicity is without loss of generality (PROVED; BIKM Lemma 2.2, "perestanovka").**
   - For lambda > 0, {k : max_{i+j=k} x_i y_j >= lambda} = ∪_{ab=lambda} ({i : x_i >= a} + {j : y_j >= b}).
   - After rearranging x and y in nonincreasing order, every level set is an initial segment. The union is then an
     initial segment of length max_{ab=lambda} (|{x>=a}| + |{y>=b}| - 1).
   - For the original sequences the union is at least this long, by Cauchy-Davenport in Z
     (|S+T| >= |S|+|T|-1).
   - By the layer-cake formula with phi(u) = u^p, the left side can only decrease under sorting. The right side is
     unchanged.

   So (MC_m) for nonincreasing sequences (Hosle's formulation) is equivalent to (MC_m) for arbitrary sequences.
3. **BDFKK's own route goes through a stronger, lattice-path form.**
   - Lemma 8 (label unordered, eq. (5.4)) bounds the left side for arbitrary U, V from below by
     sum_n (u_{i_n} v_{j_n})^tau along any UR-path, where u and v are the decreasing rearrangements.
   - Lemma 7 (label ordered, eq. (5.3)) asserts that some UR-path has
     sum_n (u_{i_n} v_{j_n})^tau >= (sum u)^tau (sum v)^tau. It is stated for K L <= M^2, but Lemma 8 uses only
     K = L = M; BDFKK note that varying K, L "was convenient" for the proof.
   - Lemma 7 is proved by induction on K+L, keeping only the corner term. It reduces to
     w^{2tau} + (1-w)^tau - 1 >= 0 for w = (u_0 v_0)^{1/2} in [1/M, 1], and the root at w = 1/M is the defining
     equation of tau_M. This loss in the induction is why tau_M < tau'_M.
   - A UR-path meets each antidiagonal once, so the lattice-path form is stronger than (MC_m). GR prove the
     lattice-path form with the sharp exponent, for unsorted sequences (Section 3.8).

### 3.3 Equality cases

- **One dimension.** Equality holds in (MC_m) when x and y are both constant and positive on {0,...,m}. This is the
  extremal case A = B = C noted by BDFKK. It also holds, trivially, when x and y are both point masses.
- **Sets in dimension d (PROVED by direct count).** Equality holds for A = a + S and B = b + S, where
  S = prod_l S_l with each S_l either {0,...,m} or {0}, the same pattern in both sets. If k coordinates are full,
  |A+B| = (2m+1)^k = ((m+1)^{2k})^{q_m}.
- **Not found in the literature:** a proof that these are the only equality cases, for functions or for sets.
  GR v1 states only "Equality is attained when each $f_j$ is constant on $[m_j]^d$."
- **Limits.** The full cube shows that no exponent above tau'_M is possible, and BDFKK note that
  2tau_M - 1 ~ 2tau'_M - 1 ~ log 2/log M. In GR's unequal-alphabet version, the exponents 1/p_{M,m_j} are attained
  by full boxes. No counterexample to any of the statements in Section 3 is known.

### 3.4 Timeline of exact results

| Range | Result | Source |
|---|---|---|
| m = 1 (M = 2) | sharp exponent log 3/log 4 | Woodall, Mathematika 24 (1977) 60-62; independently Hajela-Seymour, Combinatorica 5 (1985) |
| m = 1, n-fold sums | sharp | Landau-Logan-Shepp (Combinatorica 1985); Brown-Keane-Moran-Pearce (Mathematika 1988); new proof via Descartes' rule in BIKM Theorem 1.4 |
| all M | non-sharp exponent tau_M | BDFKK Theorem 5 (2011); 2tau_M - 1 ~ 2tau'_M - 1 ~ log 2/log M |
| n = 2, all m | non-sharp bounds via Bellman-function methods | Ivanisvili-Volberg, arXiv:1506.03409, as cited by GR (exponent not extracted here) |
| m = 2 (M = 3) | sharp exponent log 5/(2 log 3) = 0.7325 | Becker-Ivanisvili-Krachun-Madrid (BIKM), arXiv:2404.04486 (Apr 2024), Combinatorica 45 (2025) no. 5, Paper No. 48, doi:10.1007/s00493-025-00180-0 |
| geometric blocks and special families, all m | see Section 3.6 | Hosle, arXiv:2606.07946 (6 Jun 2026) |
| mixed alphabet | see Section 3.7 | Hosle-Ivanisvili, arXiv:2606.25350 (24 Jun 2026) |
| **all m, all n, unequal m_j** | **sharp; solves BDFKK** | **Goncalves-Radchenko, arXiv:2607.01458 (1 Jul 2026)** |

BIKM Theorem 1.1, verbatim: "For all $d\geq 1$, and all $f,g : \mathbb{Z}^{d} \to [0, \infty)$ supported on
$\{0,1,2\}^{d}$, we have \| f \bar{*} g\|_{1} \geq \|f\|_{q} \|g\|_{q}, \quad \text{where} \quad
q=\frac{2\log(3)}{\log(5)}." The theorem continues ("In particular, ...") with |A+B| >= |A|^p |B|^p for
A, B in {0,1,2}^d, with best possible p = log(5)/(2 log(3)).

### 3.5 How BIKM proved m = 2 (arXiv:2404.04486v2 numbering)

1. **Reduce to dimension 1 and sort.** Theorem 2.1 (dimension compression) and Lemma 2.2 (sorting) reduce the
   problem to Proposition 2.8, the six-point inequality
   sum_{k=0}^4 max_{i+j=k} x_i^p y_j^p >= (x_0+x_1+x_2)^p (y_0+y_1+y_2)^p with p = log 5/(2 log 3).
2. **Max-tie lemma (Lemma 2.11).** Normalize sum x = sum y = 1 and minimize J over the product of simplices. At a
   minimizer, every coordinate x_i in (0,1) lies in a tie x_i y_{k-i} = x_{i'} y_{k-i'} for some k and i' != i, and
   likewise for y.
   - Proof: otherwise perturb by x_n -> (1+t)x_n for n != i and x_i -> x_i - t(1-x_i).
   - For small |t| every maximizer is unchanged, and J(x(t), y) is a sum of terms c(1+t)^p and
     c(x_i - t(1-x_i))^p. It is therefore concave in t, which contradicts minimality.
   - Hosle (Lemma 7) and Hosle-Ivanisvili (Lemma 7.1, cell/extreme-point version) give the same lemma for all m.
3. **Interior minimizers: enumerate the tie patterns.** Six pairs of tie equations cover x_0, x_1, x_2.
   - Pairs 1, 3 and 6 force x = y.
   - Pairs 2 and 5 also reduce to x = y once a tie involving the remaining y-variable is added.
   - This leaves the two-parameter families x = y = (1, a, ab) or (1, b, ba) with 0 <= a <= b, giving Lemma 2.10's
     inequalities (xeqy1) and (xeqy2).
   - Pair 4 (x_0y_2 = x_1y_1 = x_2y_0) gives x = (1, a, ab), y = (1, b, ab), which is (xneqy).
4. **Boundary minimizers.** BIKM order the sequences nondecreasingly here, so a zero entry must be x_0 or y_0;
   take y_0 = 0.
   - y = (0,0,1) is trivial, and x_0 = 0 reduces to m = 1.
   - Otherwise x_0, x_1, x_2 lie in (0,1), and of the six tie pairs only pair 5 is compatible with y_0 = 0. It gives
     x = (x_0, a x_0, a^2 x_0) and y = (0, y_1, a y_1), which is the one-variable inequality (m2b):
     1 + x^p + x^{2p} + x^{3p} >= (1+x)^p (1+x+x^2)^p.
5. **Two-variable to one-variable (Lemma 2.10).** Along a suitable one-parameter curve (for example h = 1+y+xy
   fixed), the derivative changes sign at most once. This uses weighted AM-GM and Descartes' rule of signs for
   pseudo-polynomials with real exponents. Hence the minimum sits at an endpoint (x = y, x = 0, or x^2 = z), which
   is a geometric block.
6. **Geometric blocks (Lemma 2.9).** The blocks are
   - 1 + x^p >= (1+x)^p,
   - 1 + x^p + x^{2p} >= (1+x)^{2p},
   - 1 + x^p + ... + x^{4p} >= (1+x+x^2)^{2p},
   - 1 + x^p + x^{2p} + x^{3p} >= (1+x)^p (1+x+x^2)^p.

   They follow from Lemma 2.6: F_n(x) = P_n(x^{log(n+1)/n})^{1/log(n+1)} is increasing in n, where
   P_n = 1+x+...+x^n. That lemma is proved with Descartes' rule on a 14-term pseudo-polynomial with 7 sign
   changes, the symmetry F_n(1/x) = F_n(x)/x, and Rolle's theorem. The mixed block also uses a log-derivative sign
   count and point evaluations at x = 0.1 and x = 1.

### 3.6 What Hosle proved (arXiv:2606.07946, 6 Jun 2026), and where the m = 2 argument stops

- **Theorem 1 (geometric blocks, all m).**
  - Statement: for 1 <= r, s <= m and t in [0,1],
    sum_{k=0}^{r+s} t^{k q_m} >= (sum_{i<=r} t^i)^{q_m} (sum_{j<=s} t^j)^{q_m}.
  - The case r = s = m is the Stolarsky-mean comparison H_{(m+1)/q_m, 1/q_m} <= H_{2m+1, 1}. It is checked with
    the Leach-Sholander / Pales criterion: q_m >= (m+2)/(2m+2), and the l-condition holds with equality.
  - General r, s follow because q_m decreases in m (Lemma 5) and N -> G_N(t) is log-concave.
- **Propositions 2 and 3 (perturbed blocks).**
  - x = y = (1, t, ..., t^r, t^r u) with 1 <= r <= m-1 and 0 <= u <= t <= 1.
  - x = y = (1, t, tu, t^2u, ..., t^{r-1}u) with 2 <= r <= m.
- **Theorem 8.** The full inequality, with exponent q_m and for all m, when x has only two nonzero terms. The proof:
  the max-tie lemma forces adjacent ratios y_j/y_{j-1} in {1, t}; plateaus are compressed; the result is compared
  with a geometric vector by majorization and Karamata's inequality; Theorem 1 then applies.
- **Where the m = 2 argument stops.** Hosle writes: "The argument in their work consists of a max-tie analysis, the
  final step being the confirmation of~\eqref{maxconv} for the geometric block case $x = (1, t, ..., t^{r}, 0, ...,
  0)$ and $y = (1, t, ..., t^s, 0, ..., 0)$. Their $m = 2$ proof of this case uses Descartes's rule of signs, and
  does not extend already to $m = 3$."
  - So the step that fails for m = 3 is BIKM's Descartes-rule proof of the geometric-block step. Hosle's Theorem 1
    supplies that step for all m.
  - What Hosle leaves open for m >= 3 is the full max-tie case analysis. The tie patterns on 2m+2 variables are no
    longer enumerated or reduced to blocks; only the families above are done.
  - He does not claim the general inequality (MC_m) for m >= 3.

### 3.7 Hosle-Ivanisvili (arXiv:2606.25350, 24 Jun 2026)

- **Block exponents.** For geometric blocks, p_{r,s} is the largest p with G_{r+s}(t^p) >= G_r(t)^p G_s(t)^p.
  - Theorem 1.1: p_{r,s} = a_{r,s} := log(r+s+1)/(log(r+1)+log(s+1)) if and only if
    a_{r,s} >= b_{r,s} := (r(r+2)+s(s+2))/((r+s)(r+s+2)).
  - Theorem 1.2 (fixed head): C_r = inf_s p_{r,s} = min_{s>=r} a_{r,s}.
  - Corollary 1.3: C_1 = p_{1,2} = log 4/log 6 =: p_0 = 0.7737.
  - Proposition 1.4: lim_{s->inf} p_{1,s} = log 2/log(1+sqrt 2).
- **Two-slice inequality (Theorem 1.5) and its sumset form (Corollary 1.7).** Corollary 1.7: "Let $m,d\ge1$." If
  A ⊂ {0,1}^d and B ⊂ {0,...,m}^d, then |A+B| >= (|A||B|)^{p_0}, and "For every $m\ge2$, the exponent $p_0$ is
  best possible."
- **Historical remarks.** The authors (one of them the project owner) list m = 2 as the only sharp full-alphabet
  case. This is the most recent source stating the pre-July-2026 status (Section 2 of 2606.25350).

### 3.8 Goncalves-Radchenko (arXiv:2607.01458, 1 Jul 2026): the solution

Verbatim (HTML rendering of v1): "In this manuscript we settle (1) in full generality."

**Theorem 1 (TeX):** "Let $f_1,f_2,\ldots,f_n:\z^d \to \r_{\ge0}$ be such that ${\rm supp}(f_j)\subseteq [m_j]^d$.
Then the following inequality holds [...] \|f_1\bar{*}\cdots \bar{*}f_n\|_1 \geq \|f_1\|_{p_{M,m_1}} \cdots
\|f_n\|_{p_{M,m_n}}, [...] where $M=m_1+\dots+m_n$ and $p_{n,m}$ is defined in~\eqref{eq:pdef-intro}. Equality is
attained when each $f_j$ is constant on $[m_j]^d$." Here [...] marks displayed-math wrappers removed, and
p_{n,m} = n log(m+1)/(m log(n+1)).

**Corollary 2:** |A_1+...+A_n| >= prod_j |A_j|^{1/p_{M,m_j}} for A_j ⊂ [m_j]^d. GR introduce it with
"Specializing to indicator functions yields the following sharp sumset lower bound, settling
Conjecture~\ref{conj:sets} in the affirmative." Their Conjecture 1, attributed to BIKM, is the case of equal
m_j = m, which contains BDFKK's question as n = 2. GR also note that "both results above also hold in the case
$\text{supp}(f_j) \subset S_j^d$, for arbitrary $S_j \subset \z$ with $m_j+1$ elements."

**Proof architecture** (GR's summary chain in Section 1):

  ||f_1 sup* ... sup* f_n||_1  >=  ||f_1 ⊗ ... ⊗ f_n||_L  =  V(Q_n(f_1), ..., Q_n(f_n))  >=  prod_j ||f_j||_{p_{M,m_j}}.

1. **Dimension compression** (BIKM Theorem 2.1), reproduced in the GR appendix.
2. **Trivial bound.** A monotone lattice path meets each antidiagonal once, so the sup-convolution sum
   is at least the lattice-path norm ||g||_L = sup over directed lattice paths of the sum of |g| along the path.
   For n = 2 this is BDFKK's UR-path quantity.
3. **Theorem 3.** The lattice-path norm equals a mixed volume, ||f_1 ⊗ ... ⊗ f_n||_L =
   V(Q_n(f_1), ..., Q_n(f_n)). Here Q_n(f) = conv(∪_x [F(x), F(x+1)]^n) with F(x) = sum_{t<x} f(t) is the
   "chain-of-cubes" polytope.
   - Lemma 7: the mixed volume equals the sum along gamma_max, the path obtained by sorting the edge vectors of
     all the Q_2(f_l) by slope.
   - Lemma 8: gamma_max is a maximal path. The proof uses the valuation property of mixed volumes and an induction
     that splits Q_2(f_1) at an internal vertex of its lower boundary.
4. **Exponential parameters (Lemma 9).** Q_2 is encoded by slopes x_1 > ... > x_k and real multiplicities s.
   Then V = prod |I_0| * W(x; s^(1)+...+s^(n)), with
   W(x;s) = 1 + sum_j (1 - x_j^{-s_j})/(1 - x_j^{-1}) prod_{i<=j} x_i^{s_i}.
5. **Corollary 10.** Aleksandrov-Fenchel (Minkowski's mixed-area inequality, for n = 2) gives that s -> W(x;s) is
   log-concave.
6. **Lemma 11.** ||f||_p <= f(0) W(x^p; s)^{1/p} for p >= 1, and sum s <= |supp f| - 1. The proof takes a minimal
   counterexample and moves mass while Q_2 stays fixed; the base case uses Lemma 15 (Karamata).
7. **Theorem 12 ("the most difficult part").** If (1 + r S/alpha)^{1/r} = (1 + p S/beta)^{1/p} with
   alpha <= beta and r, p >= 1, then W(x^alpha; (r/alpha)s)^{1/r} >= W(x^beta; (p/beta)s)^{1/p}.
   - The case k = 1 follows from Lemma 15 (Karamata), or from a theorem of Pales.
   - The general case is reduced to the continuous Theorem 13 for concave u by "a routine approximation of concave
     functions by piecewise linear concave functions".
   - Theorem 13 is proved in steps: unfolding, a flow in the parameters with a Legendre transform, monotonicity in
     the endpoint a, and a one-slope reduction to B(x) >= B(x+y)B(-y), where B(s) = s/(e^s - 1).
8. **Assembly (proof of Theorem 5).** Log-concavity gives W(x; sum_j s^(j)) >= prod_j W(x; s^(j) M/m_j)^{m_j/M}.
   Theorem 12 (with alpha = 1, r = M/m_j, beta = p = q_j) and Lemma 11 then give >= prod ||f_j||_{q_j}. Finally
   q_j <= p_{M,m_j} because S_j <= m_j.

**What I checked by reading.**
- The parameter conditions used in the assembly: alpha = 1 <= q_j, r = M/m_j >= 1, q_j >= 1 by Bernoulli, and
  q_j <= p_{M,m_j} if and only if S_j <= m_j.
- W is unchanged by inserting slopes with s_i = 0, which justifies the common slope list.
- The first interval is I_0 = [0, f(0)].
- Removing zero values of f leaves Q_n(f) unchanged.
- GR contain only two approximation arguments, both routine continuity arguments:
  - Before Lemma 7, a general-position assumption on the f_l is justified because the conditions form closed sets.
  - The piecewise-linear approximation between Theorem 12 and Theorem 13 (above).

  The passage from functions to sets is exact: substitute f_j = 1_{A_j}.
- Not line-checked: the computations in Theorem 13 and the minimal-counterexample argument of Lemma 11.

**Consequences for the BDFKK question.**
- n = 2 with m_1 = m_2 = m gives (MC_m) for arbitrary nonnegative x, y and every m. It even gives the stronger
  UR-path form: BDFKK Lemma 7 with K = L = M holds with tau'_M in place of tau_M, and without sorting.
- GR do not use the max-tie method at all.

### 3.9 Numerical evidence for m = 3 (and nearby m)

- **Literature.** None of the four papers reports numerics for m >= 3. BIKM used numerical point evaluations only
  inside the m = 2 proof (x = 0.1 and x = 1). Hosle, Hosle-Ivanisvili and GR are analytic.
- **This run (NUMERICAL, floating point, evidence only).** Scripts: /agent/work/bdfkk/numcheck.py and
  numcheck2.py. Outputs: /agent/work/bdfkk/numcheck_out.txt and numcheck2_out.txt. These files are not in the
  repo; copy them to targets/bdfkk-sumset/code/ if wanted.
  - *GR Theorem 3 for n = 2.* 3000 random pairs (f, g) with lengths 2-7, unsorted. The mixed area
    (area(K+L) - area(K) - area(L))/2 of the Q_2 polygons, computed from convex hulls, matched the
    dynamic-programming lattice-path maximum. Worst relative difference: 3.7e-8.
  - *Optimizer runs.* (MC_m) and its lattice-path form, for m = 2, 3, 4, 5, with 200 multistart Nelder-Mead runs
    each. The minimum ratio LHS/RHS found was 1.0000000000, reached only at the trivial point-mass equality case.
    No ratio below 1 occurred.
  - *Random sampling.* 40000 samples per m for m = 3, 4, 5, 6 (uniform, sorted, perturbed geometric,
    near-constant, heavy-tailed).

    | m | min ratio, all samples | min ratio, full support (min/max >= 0.05) |
    |---|---|---|
    | 3 | 1.000054 | 1.0039 |
    | 4 | 1.00041 | 1.0076 |
    | 5 | 1.00018 | 1.0091 |
    | 6 | 1.00008 | 1.0135 |

    The full-support minima sit near the constant equality point.

## 4. How reliable is the solution

- **Reasons to trust it.**
  - The authors are established analysts.
  - The proof is complete and self-contained, about 21 pages. The decisive new identity (Theorem 3) and the final
    inequality both pass the numerical tests in Section 3.9.
  - There is no erratum, no v2, no withdrawal, and no counterexample or dispute anywhere.
- **Caveats.**
  - The paper is unrefereed as far as could be determined, and has 0 citing papers in Semantic Scholar.
  - Shao-Sun (arXiv:2610.07490, Oct 2026) still summarize the field as Woodall, BDFKK and BIKM: "More recently,
    Becker, Ivanisvili, Krachun and Madrid \cite{becker-et-al} proved the sharp bound
    $|A+B|\geq(|A||B|)^{\log5/(2\log3)}$ for $A,B\subset\{0,1,2\}^d$." That reads as an omission, not a
    challenge.
  - An automated review page (3 Jul 2026) was found by web search. It was machine-written from the arXiv abstract
    alone: its own record lists the full text as not read and says "not checked by a person". It gives no verdict,
    and the site states that the objections were not checked against the paper. Neither of its two "major"
    objections is substantive:
    - Objection 1 asks for "an explicit discretization or approximation argument" to pass to indicator functions.
      The theorem is proved for functions on Z^d, and the sets corollary is the exact substitution f_j = 1_{A_j}.
    - Objection 2 asks to verify equality at the extremal examples. Full cubes give exact equality by direct
      count.
- **Assessment.** SOLVED, high confidence. If the coordinator wants extra certainty, see idea 1 in Section 5.

## 5. What a new result would look like now; top 3 ideas for about 40 h

All three suggested directions are superseded by GR: a computer-assisted proof of the m = 3 one-dimensional
inequality, a new reduction for it, or partial families. A proof for m = 3 by max-tie analysis plus interval
arithmetic would no longer be new. The ideas below are adjacent questions, not Bourgain's, so they rank below any
genuinely open Bourgain target.

1. **Independent audit of GR (verification only, about 5-10 h; no new result).**
   - Check Lemma 11 and Theorem 12 by hand.
   - Run certified interval-arithmetic checks of Theorem 12 for k <= 3 slopes at the parameters actually used
     (alpha = 1, r = M/m_j, beta = p = q_j).
   - Run the Theorem 3 identity in exact rational arithmetic.
   - Value: it upgrades the SOLVED verdict for the report.
2. **Equality cases, and possibly stability, for n = 2 (new as far as I can tell; modest; feasible).**
   - Conjecture to prove: equality in ||f sup* g||_1 >= ||f||_{1/q_m} ||g||_{1/q_m} holds if and only if f and g
     are both constant on {0,...,m}, or both point masses.
   - For sets in Z^d, the equality cases would then be exactly A = a + S, B = b + S with S a product of copies of
     {0,...,m} and {0} (Section 3.3).
   - Route: track equality through GR's chain and the dimension induction. The ingredients are strictness in
     Theorem 12 away from x = (1,...,1), equality in Minkowski's mixed-area inequality (homothety of Q_2(f) and
     Q_2(g)), equality q_j = p_{M,m_j} (S_j = m_j), and equality of l^q norms for different q (point masses).
   - Risk: GR may add this in a revision.
3. **Exponent region for unequal exponents (novelty check needed; owner-adjacent).**
   - Question: describe all (alpha, beta) with |A+B| >= |A|^alpha |B|^beta for all A in [m_1]^d, B in [m_2]^d.
     The region is convex and down-closed.
   - By BIKM Theorem 2.1, which allows different exponents, sufficiency reduces to dimension 1.
   - Known boundary points: GR's point (1/p_{M,m_1}, 1/p_{M,m_2}); Hosle-Ivanisvili's symmetric point
     p_0 = log 4/log 6 for (m_1, m_2) = (1, m >= 2); and the axis points (1, 2q_m - 1) and (2q_m - 1, 1) when
     m_1 = m_2 = m.
   - Hosle-Ivanisvili leave open a closed form for p_{r,s} when a_{r,s} < b_{r,s}.
   - Plan: test whether the subcube and geometric-block constraints cut out the whole region; numerics first.

## 6. Owner adjacency

The project owner, Paata Ivanisvili, coauthored:
- BIKM, arXiv:2404.04486, which settled the m = 2 case;
- Hosle-Ivanisvili, arXiv:2606.25350 (mixed alphabet);
- Ivanisvili-Volberg, arXiv:1506.03409, which GR cite for non-sharp bounds.

Related cube papers by the owner include de Dios-Greenfeld-Ivanisvili-Madrid (additive energies) and
arXiv:2507.06115. The general case was settled by other authors, GR.
