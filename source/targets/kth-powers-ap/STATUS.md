# kth-powers-ap: deep status (lower the exponent of d(q) in Bourgain-Demeter's bound for polynomial values in APs)

Written 2026-12-05 12:40 PT by the deep-status worker (role: prompts/DEEP_STATUS.md).
Catalog ID: AX3-061 (catalog/arxiv_part3.md). Related entries: AX3-059 (conjecture Q_k(N) <~ N^{1/k}) and AX3-060
(24n+1 refinement of Rudin's conjecture).

Notation used throughout:
- count(P; N, q, a) := #{t in Z : P(t) in {a+q, a+2q, ..., a+Nq}}, for an integer polynomial P of degree k;
- Q_k(N;q,a) is the number of kth powers in that progression;
- d(q) is the number of divisors of q, and omega(q) the number of distinct prime factors, so omega(q) <= log_2 d(q).

## 0. Verdict: PARTIALLY SOLVED

The literal question is answered, down to exponent 0, by two older papers that Bourgain-Demeter (BD) and every
later paper missed. This run takes one further step: the multiplicative log factor becomes an additive term.
Removing d(q) altogether is BD's conjecture (1), extended to polynomials. That is STILL OPEN, and for k = 2 it is
exactly Rudin's conjecture.

- **Already in the literature, missed by BD and by all 2019-2026 follow-ups.**
  - S. V. Konyagin and T. Steger, Mat. Zametki 55:6 (1994) 73-79 (Math. Notes 55 (1994) 596-600), Theorem 1.
    Combined with Konyagin's 1979 density bound and Polya's sublevel lemma, it gives, for all integer P of
    degree k and all q:
        count(P; N, q, a) <= C_k N^{1/k} + 2 k^{omega(q)+1}.
    This is exactly the "N^{1/k} + C_k^{omega(q)}" bound the coordinator asked about. K-S display the
    corresponding root count, N_n(P,q) << P q^{-1/n} + n^{nu(q)}, on p. 79.
  - P. Letendre, arXiv:1810.11436.
    - Dates: v1 26 Oct 2018, which is one month before BD's v1; v2 24 Dec 2018. It is unpublished.
    - Corollary 2.8, with Polya and a content reduction, gives
          count(P; N, q, a) <= 2(k-1)^2 max(omega(q),1) (4 N^{1/k} + k) <= C_k N^{1/k} log(2 d(q)).
    - For kth powers (Theorem 2.9): Q_k(N;q,a) <= k omega(q) (2N^{1/k} + 1).
    - So every exponent > 0 of d(q) is already available. BD's conjecture (1), with its (log N)^{O(1)} loss, holds
      whenever omega(q) <= (log N)^{O(1)}.
- **New in this run (Section 3.5; hand proof, needs a careful write-up).**
  - Theorem A:
        count(P; N, q, a) <= C_k (N^{1/k} + omega(q)) <= C_k (N^{1/k} + log_2 d(q)).
  - For squares the proof is fully elementary and gives Q_2(N;q,a) <= 32 (sqrt(N) + omega(q)) for q >= 2.
  - Consequences:
    - BD's conjecture (1) holds with no log loss whenever omega(q) <= N^{1/k};
    - Rudin's bound Q_2 = O(sqrt N) holds whenever omega(q) <= sqrt(N).
  - Closest prior result (k = 2 only), Bombieri-Granville-Pintz 1992: by the large sieve,
    Q_2(N;q,a) << sqrt(N) log N unless q is divisible by at least half of the primes up to 3 sqrt(N). Theorem A
    removes the log and replaces that exceptional set by {omega(q) > sqrt(N)}. For k >= 3 the large sieve gives
    nothing near N^{1/k}.
- **What is still open.**
  - The open problem is to remove omega(q), i.e. BD's conjecture (1) for every q. By Theorem A only q with
    omega(q) > c_k N^{1/k} remain, which forces q > exp(c N^{1/k} log N).
  - For k = 2 this residual case is equivalent to Rudin's conjecture.
  - Best bounds in that case:
    - Q_2 << min(omega(q), N^{3/5+o(1)}), from Theorem A and Bombieri-Zannier 2002;
    - C_k (N^{1/k} + omega(q)) for general P.
  - Removing omega(q) would follow from O(1) roots in every interval of length q^{1/k}. That is K-S's closing
    question, and for k = 2 it is Cilleruelo-Granville's Conjecture 9.
- **Most recent sources that treat the question as open, and are unaware of K-S and Letendre:**
  - Croot-Mao-Yip, arXiv:2603.14654 (Mar 2026). Its Prop. 6.5 reuses BD as (4 tau(q))^{k-1} N^{1/k}.
  - Kravatskiy, arXiv:2611.37753 (27 Nov 2026).
  - The Zenodo preprint 10.5281/zenodo.24711079 (1 Dec 2026; AI-assisted, per its disclosure; unrefereed).
- **Recommendation.**
  - Mark AX3-061 PARTIALLY SOLVED.
  - If the project wants a quick deliverable, write up Theorem A (idea 1 in Section 5; well under 40 h).
    Otherwise deprioritize this target, because what remains of BD's question is Rudin-hard.
- **Confidence.**
  - Literature verdict: high. I read K-S in the Russian original (page images, my translation), Letendre in full,
    and BD's TeX source.
  - Theorem A: medium-high.
    - Squares: checked line by line, with an independent elementary proof of the short-interval lemma
      (Section 3.5, Lemma S).
    - General k: relies on Letendre's Theorem 2.7. Its Case 2 has a gap, which I repaired (Section 3.3). It also
      relies on p-adic lemmas proved here (Section 3.5).
    - Novelty of the additive form: 3 targeted web searches and citation scans of BD, K-S and Letendre found
      nothing. This is not exhaustive, since there was no MathSciNet or zbMATH full-text access.

Entry for OPEN_STATUS.md (protocol format):

```
### AX3-061  Lower the exponent of d(q) in Bourgain-Demeter (kth powers / polynomial values in APs) -- STATUS: PARTIALLY SOLVED
- Evidence: Konyagin-Steger, Math. Notes 55 (1994) 596-600, Thm 1 (+ Konyagin 1979, Polya): count <= C_k N^{1/k}
  + 2k^{omega(q)+1}. Letendre, arXiv:1810.11436 (Oct 2018, unpublished), Cor. 2.8: count <= 2(k-1)^2 omega(q)
  (4N^{1/k}+k), i.e. exponent 0 times log d(q). New in this run (hand proof; targets/kth-powers-ap/STATUS.md
  Sec. 3.5): count <= C_k (N^{1/k} + omega(q)), and Q_2(N;q,a) <= 32(sqrt N + omega(q)), so Rudin's O(sqrt N)
  holds whenever omega(q) <= sqrt N. Neither K-S nor Letendre is cited by BD or by any later paper on the topic.
- What remains: removing omega(q) entirely (BD conjecture (1); for k = 2 Rudin's conjecture), i.e. the case
  omega(q) > c_k N^{1/k}. It would follow from O(1) roots in intervals of length q^{1/k} (K-S closing question;
  Cilleruelo-Granville Conjecture 9 for k = 2).
- Searches done: Section 2 of the STATUS file (arXiv API; Semantic Scholar and OpenAlex citations of BD, K-S and
  Letendre; 12 web searches; BGP, BZ, CG, CMY, Kravatskiy, Novakovic and the Dec 2026 Zenodo preprint read).
- Most recent source confirming openness: the Zenodo preprint 10.5281/zenodo.24711079 (1 Dec 2026) and Kravatskiy,
  arXiv:2611.37753 (27 Nov 2026). Both treat the 2^{omega(q)} root count or BD as the state of the art.
```

## 1. Original statement (verbatim, arXiv:1811.11919v2 TeX source, lines 71-78, 90, 93-98 and 118)

```
More precisely, let $\Qc_k(N;q,a)$ denote the number of $k$th powers  in the arithmetic progression $a+q,a+2q,\ldots,a+Nq$. Write
$$\Qc_k(N)=\sup_{a,q\in\N\atop{q\not=0}}\Qc_k(N;q,a).$$
Rudin \cite{Ru} has conjectured that $\Qc_2(N)\sim N^{\frac12}$. We may similarly conjecture that  for each $k\ge 2$
\begin{equation}
\label{ucuycfiedoie}
\Qc_k(N)\les N^{\frac1k},
\end{equation}
where $\les$ denotes logarithmic losses of the form $(\log N)^{O(1)}$. The logarithmic loss here is added for extra safety, it is not clear whether it is really needed.
[...]
We verify the conjectured inequality \eqref{ucuycfiedoie} in the case when the step $q$ of the progression has $O(1)$ divisors. In fact we observe that the argument extends to arbitrary polynomials. It would be of  interest to lower the exponent of $d(q)$ as much as possible.
[...]
\begin{te}
\label{Bonumbersquares}
Let $d(q)$ be the number of divisors of $q$. Then for each polynomial $P_k$ of degree $k\ge 1$ with integer coefficients and each $a,q,N\in\Z$ we have
$$|\{t\in \Z:\;P_k(t)\in\{a+q,a+2q,\ldots,a+Nq\}\}|\lesssim d(q)^{k-1}N^{\frac1k}.$$
The implicit constant depends only on $k$.
\end{te}
[...]
 This argument was discovered after Igor Shparlinski and Houcein el Abdalaoui have informed us of an alternative, equally simple argument. We are grateful to them for alerting us of their argument and for helpful discussions.
```

- **Versions.** v1 29 Nov 2018. v2 7 Dec 2018, with the arXiv comment "This version presents a much simpler argument
  and works for all powers". The quotes above are from v2. There is no journal reference.
- **Type.** A question attached to Theorem 0.1 ("It would be of interest to lower the exponent of $d(q)$ as much as
  possible"). The endpoint, exponent 0, is BD's conjecture (1) extended to polynomials.
- **Normalization.**
  - Theorem 0.1 counts integers t of both signs; Q_k counts kth-power values.
  - Later papers write tau(q) for d(q). CMY make the bound explicit as (4 tau(q))^{k-1} N^{1/k} (Prop. 6.5).
- **The alternative argument in the acknowledgment.** BD credit an alternative argument to Shparlinski and el
  Abdalaoui. I found no written record of it. Speculation, unverified: it may be of K-S type, since Shparlinski's
  1991 short-interval root estimate is K-S's estimate (3).

## 2. Searches done (2026-12-05, this run)

- **Citations of BD, arXiv:1811.11919.** Semantic Scholar [5]; OpenAlex cites:W2903139443 [5]. They are the same
  five works:
  - 2312.14450 (Acta Arith., doi 10.4064/aa240520-24-9);
  - 2504.04354 (J. London Math. Soc., doi 10.1112/jlms.70499);
  - 2603.14654 (Croot-Mao-Yip);
  - 2607.15895 (Novakovic);
  - 2611.37753 (Kravatskiy).
  The first two use BD only as a black box (checked at the citation); the other three were read. In addition, the
  Zenodo preprint 10.5281/zenodo.24711079 (OpenAlex W7241979275) was found by search and read.
- **arXiv API queries** (total hits in brackets):
  - abs:"squares" AND abs:"arithmetic progression" [118];
  - abs:"powers" AND abs:"arithmetic progression" AND abs:"number" [68];
  - abs:"Rudin" AND abs:"squares" [16];
  - abs:"polynomial values" AND abs:"arithmetic progression" [0];
  - au:"Patrick Letendre" [12]: none of the 12 is on powers or polynomial values in APs;
  - au:Letendre [255]: the 60 newest were screened;
  - au:Letendre_P [0]: malformed query, superseded by the exact-name query;
  - id_list for 1811.11919 (version dates), 1810.11436, 1301.5122, 2007.14324 and 2606.14340. The last is
    unrelated: almost perfect powers in APs, under abc.
- **Konyagin-Steger, forward citations.** OpenAlex title search gives W2047163122; cites:W2047163122 [18];
  Semantic Scholar DOI:10.1007/BF02110354 [21]. I screened all of them by title and abstract.
  - The only citer about APs is Cilleruelo-Granville (2006/2007).
  - Two citers are Letendre's papers.
  - The rest are on Coppersmith's method and lattices, exponential sums, character sums, the large sieve for
    polynomial amplitudes, the smallest root of a polynomial congruence (2020), and paucity for polynomial products.
- **Letendre 1810.11436, forward citations.** Semantic Scholar [0]. His companion papers arXiv:1901.10004 (integer
  points close to a polynomial, Budapest 2018) and 1911.00480 (polynomials with integer roots) were checked by
  abstract. Neither concerns APs.
- **OpenAlex keyword search** for BD-type bounds [272]; screened by title.
- **Web searches (12):**
  1. the el Abdalaoui-Shparlinski alternative argument;
  2. Martinez (divisors in residue classes);
  3. Konyagin-Steger;
  4. Stewart and Konyagin on the structure of solutions mod p^e;
  5. Letendre's larger sieve;
  6. improvements of K-S Theorem 3;
  7. "Rudin's conjecture" with few prime factors;
  8. the BGP reduction;
  9. squares in APs with omega(q) of the difference and short-interval roots: this found the Bombieri-Zannier
     large-sieve remark;
  10. Konyagin-Steger together with squares, APs and Rudin: only Cilleruelo-Granville;
  11. BD improvements with omega(q) or log q, 2025-2026: only Novakovic;
  12. the BGP paper itself: author's preprint at dms.umontreal.ca/~andrew/PDF/SquaresinAPs.pdf.
- **Read in full, or in the relevant part.** Files are in /agent/work/kthap/ and /agent/work/arxiv/txt/.
  - BD v2 TeX.
  - K-S: Russian original, mathnet mzm2210, pages rendered as images in img/ks-*.png.
  - Letendre 1810.11436v2.
  - Cilleruelo-Granville, math/0608109.
  - BGP author's preprint pp. 1-3 (page images).
  - Bombieri-Zannier 2002, p. 70 (page image).
  - CMY, Sections 2 and 6.2.
  - Novakovic 2607.15895 and 2606.14340.
  - Kravatskiy 2611.37753.
  - The Zenodo preprint.
  - Granville, arXiv:1708.06951 (Monthly note): background only.
  - Stewart, J. Amer. Math. Soc. 4 (1991), around Theorem 2 and Corollary 3.
- **Result.**
  - No work after 1994 applies K-S, and no work at all applies Letendre, to powers or polynomial values in APs.
  - No work states count << N^{1/k} + omega(q), nor Rudin's bound for omega(q) <= c sqrt(N).

## 3. State of the art (exact)

### 3.0 Ten-line summary

1. BD 2018, Thm 0.1: count <= C_k d(q)^{k-1} N^{1/k} for every integer P of degree k. BD ask to lower the exponent.
2. Konyagin-Steger 1994 (missed): count <= C_k N^{1/k} + 2k^{omega(q)+1}. This is the additive C_k^{omega(q)} form.
3. Letendre Oct 2018 (missed): count <= 2(k-1)^2 omega(q)(4N^{1/k}+k), so exponent 0 up to a log d(q) factor.
4. New here (hand proof): count <= C_k (N^{1/k} + omega(q)), and Q_2(N;q,a) <= 32 (sqrt N + omega(q)).
5. Hence BD's (1) holds without log loss if omega(q) <= N^{1/k}, and Rudin's O(sqrt N) holds if omega(q) <= sqrt N.
6. k = 2 prior art (BGP 1992):
   - by the large sieve, sqrt(N) log N unless q is divisible by at least half of the primes <= 3 sqrt(N);
   - sqrt(8N/3) + o(sqrt N) for q << exp(c log N log log N) with c < 1/(2 log 2).
7. Uniform in q: Q_2 << N^{3/5+o(1)} (Bombieri-Zannier 2002). For odd k I found no unconditional power saving
   (only r_3(N) + 1; Section 3.8).
8. Under abc:
   - Q_k <= N^{1/k} exp(C k log N / log log N) for k >= 4 (CMY 2026);
   - O(N^{1/k}) with exact maxima for k >= 4 (Zenodo, Dec 2026);
   - Q_2 << sqrt N (Kravatskiy, Nov 2026).
   The last two are unrefereed.
9. Open: q with omega(q) > c_k N^{1/k}. For k = 2 this is Rudin's conjecture. It would follow from O(1) roots in
   intervals of length q^{1/k}.
10. No paper after 2018 on this topic cites K-S or Letendre. The 2026 papers quote BD or the 2^{omega(q)} root
    count as the best available.

### 3.1 Three standard reductions

- **(R1) Polya's sublevel lemma.** For a real polynomial h of degree k with leading coefficient c,
  {x in R : |h(x)| <= eps} is a union of at most k intervals of total length <= 4 (eps/(2|c|))^{1/k}.
  Apply it with h = P - a - (N+1)q/2 and eps = (N-1)q/2. The relevant t lie in at most k intervals of total length
  <= 4^{1-1/k} (Nq/|c|)^{1/k}.
- **(R2) Content reduction (no hypothesis on gcd(a,q)).** Let f = P - a and g = prod_{p|q} p^{v_p(cont f)}. Put
  f_1 = f/g and q' = prod_{p|q} p^{max(e_p - v_p(cont f), 0)}, where e_p = v_p(q). Then:
  - q | f(t) if and only if q' | f_1(t);
  - gcd(cont f_1, q') = 1;
  - q/q' <= g <= |c|.
  Hence (Nq/|c|)^{1/k} <= (Nq')^{1/k}, and omega(q') <= omega(q).
- **(R3) gcd(a,q) reduction for kth powers** (BGP preprint p. 3; CMY Lemma 6.6). Q_k(N;q,a) <= Q_k(N;q',a') with
  gcd(a',q') = 1. In CMY's proof, q' is q/p^k, or q with the prime p removed, so omega(q') <= omega(q).

### 3.2 Konyagin-Steger 1994 (translations from the Russian are mine; no quotation)

Citation: S. V. Konyagin, T. Steger, "On polynomial congruences" (Russian title transliterated: "O polinomial'nykh
sravneniyakh"). Mat. Zametki 55:6 (1994) 73-79; Math. Notes 55 (1994) 596-600. DOI 10.1007/BF02110354; MR1296013;
Zbl 0830.11003. Received 25 Nov 1993. Translated content:

- **Notation.**
  - M_n is the set of integer polynomials of degree <= n, and M_n(q) the subset with gcd(a_n,...,a_0,q) = 1.
  - rho(f,P,q) = #{0 <= x < P : f(x) = 0 mod q}; N_n(P,q) = max over f in M_n(q) of rho(f,P,q); N_n(q) = N_n(q,q).
  - D(E,q) = sup_{0<=P<=q} | |E cap [0,P)| - P|E|/q |, and nu(q) is the number of distinct prime factors.
- **(2), due to Konyagin 1979.** N_n(q) << q^{1-1/n}, which cannot be improved.
- **(3), due to Shparlinski 1991.** N_n(P,q) << P^eps (P^{1-1/n+theta_n} + P q^{-1/n}), where
  theta_n = (n-1)/(n(n^3-n^2+1)).
- **Lemma 1.** For q = p^t and f in M_n, the solution set E(f,q) is a union of at most n pairwise disjoint
  p-progressions.
- **Theorem 1.** For every f in M_n, D(E(f,q),q) < n^{nu(q)}. There is no content condition.
- **Theorem 2.** For every n and q > 1 there is f in M_n(q) with D(E(f,q),q) >> n^{nu(q)}. So Theorem 1 is sharp
  in order.
- **(2) with Theorem 1** gives N_n(P,q) << P q^{-1/n} + q^eps, and p. 79 displays N_n(P,q) << P q^{-1/n} + n^{nu(q)}.
- **Theorem 3.** For P >= 1, N_n(P,q) << (1 + ln P)/ln(1 + P^{-1} q^{1/n}).
  - In particular N_n(P,q) << 1 for P <= q^{1/n - eps}. Shparlinski had this for P < q^{1/(n(n+1))}.
  - Corollary (7): N_n(P,q) << P q^{-1/n} + P^eps.
- **Closing remark.** For P of order at most q^{1/n}, Theorem 3 gives << ln q, and the authors say they cannot rule
  out N_n(P,q) << 1 in that range. This is the open question that Cilleruelo-Granville later state as Conjectures
  9-10.
- **Acknowledgment.** The authors thank A. Granville and C. Pomerance.
- **Consequence for BD (my deduction; elementary).** Apply (R1) and (R2), then (2) to f_1 mod q' and Theorem 1 on
  each of the at most k intervals:
      count <= sum_j ( |I_j| rho_{f_1}(q')/q' + 2 k^{omega(q')} ) <= 4 C_k N^{1/k} + 2 k^{omega(q)+1}.
  Theorem 3 likewise gives count << N^{1/k} log q, and Corollary (7) gives count << N^{1/k} + (Nq)^eps.

### 3.3 Letendre 2018 (verbatim from arXiv:1810.11436v2; typeset math transcribed to ASCII)

- Introduction: "It raises the question: How many solutions x of f(x) ≡ 0 (mod q) can we find in an interval I of
  length q^{1/n}? In Theorem 3 of [8], an answer has been given and it is of the shape ≪ log q." Here [8] is K-S.
- Before Theorem 2.7: "It is an improvement of Theorem 3 of [8]."
- Theorem 2.7: "Consider the polynomial P(x) := a_n x^n + · · · + a_1 x + a_0 ∈ Z[x] of degree n and q ≥ 2 be an
  integer satisfying gcd(a_n, . . . , a_0, q) = 1. Let I be an interval of length at most q^{1/n}. The number W of
  solutions to the congruence (2.5) P(x) ≡ 0 (mod q) (x ∈ I) satisfies (2.6) W ≤ 2(n − 1)^2 ω(q)."
- Corollary 2.8: the same with "Let I be an interval of length L", concluding "(2.8) W ≤ 2(n − 1)^2 ω(q)
  (L/q^{1/n} + 1)".
- Theorem 2.9: "Consider the polynomial (2.9) P(x) := x^n + d of degree n ≥ 2 with d ∈ Z. Let q ≥ 2 be an integer
  and I be an interval of length at most q^{1/n}. The number W of solutions to the congruence (2.10)
  P(x) ≡ 0 (mod q) (x ∈ I) satisfies (2.11) W ≤ nω(q)."
- Letendre also quotes Konyagin 1979 in the sharp form N(f,q) <= (n/e + O((log n)^2)) q^{1-1/n}, essentially best
  possible.
- **Status.** Preprint only (v2 24 Dec 2018), with 0 citations. It is listed as a talk abstract at a 2018 regional
  conference.
- **Proof check (this run).**
  - Step 1 reduces to P monic and split modulo q, P = prod_j (x - a_j). The reduction is Lemma 2.5 of his paper in
    Ann. Univ. Sci. Budapest. Sect. Comput. 48 (2018) 81-93. I re-proved it p-adically: for each small root
    alpha_j, take a_j in Z_p closest to alpha_j; then v(x - a_j) >= v(x - alpha_j) for all x in Z_p. Roots with
    |alpha|_p > 1 contribute nothing when the content is prime to p. Combine the primes by CRT.
  - Case 1 (solutions in at least 2 classes modulo the largest prime power p^alpha || q): correct as written. The
    largest class has s <= omega(n-1)(n+1-t)/(t-1) elements, where t is the number of classes, so W <= ts <=
    2(n-1)^2 omega.
  - Case 2 (all solutions in one class l mod p) asserts that all roots a_i are divisible by p after translation.
    That does not follow, because roots in other classes need not carry solutions. **Repair:**
    - For x = l mod p, the factors x - a_j with a_j != l mod p are p-adic units, so p^alpha | P(x) if and only if
      p^alpha | prod_{a_j = l (p)} (x - a_j).
    - Put x = T + p z with T = l mod p. Then prod_{a_j = l (p)} (x - a_j) = p^m prod (z - z_j), with
      m = #{j : a_j = l mod p} >= 1.
    - Combine by CRT: the condition at p, padded by z^{n-m} (this only enlarges the solution set), and
      p^{-n} P(T + p z) modulo q/p^alpha. The result is a monic degree-n congruence in z modulo
      q' = (q/p^alpha) p^{max(alpha-m,0)} < q.
    - The z-interval has length <= q^{1/n}/p <= q'^{1/n}, because q' >= q/p^n. Also omega(q') <= omega(q).
    - Induction on q closes the proof with the same bound 2(n-1)^2 omega(q).
  - For quadratics, Lemma S in Section 3.5 is a self-contained replacement.
- **Consequence for BD (my deduction).** Apply (R1) and (R2), then Corollary 2.8 on the at most k intervals:
      count(P; N, q, a) <= 2(k-1)^2 max(omega(q),1) (4 N^{1/k} + k)   (k >= 2).
  Theorem 2.9 gives, for kth powers, Q_k(N;q,a) <= k omega(q) (2N^{1/k} + 1). The factor 2 can be dropped for even
  k or a >= 0.

### 3.4 What is known for BD's question (table)

| Source | Bound on count(P; N, q, a) (k = deg P) | Form |
|---|---|---|
| BD 2018, Thm 0.1 | C_k d(q)^{k-1} N^{1/k} | the question |
| CMY 2026, Prop. 6.5 | (4 tau(q))^{k-1} N^{1/k} | explicit BD |
| Novakovic 2026, Thm 1.4 | << N^{1/k+eps} if q <= N^r (N > N_0) | via Wigert's divisor bound |
| Novakovic 2026, Thm 1.2 | <~ N^{2/k} if d(q) <~ N^{1/(k(k+1))} (log N)^{O(1)} | BD's induction |
| K-S 1994, Thm 1 + (2) | 4 C_k N^{1/k} + 2 k^{omega(q)+1} | additive k^{omega(q)} |
| K-S 1994, Thm 3 | << N^{1/k} log q | multiplicative log q |
| Letendre 2018, Cor. 2.8 | 2(k-1)^2 omega(q) (4 N^{1/k} + k) | exponent 0, factor log d(q) |
| Letendre 2018, Thm 2.9 (P = x^k) | k omega(q) (2 N^{1/k} + 1) | kth powers |
| Theorem A (this run) | C_k (N^{1/k} + omega(q)) | additive log d(q) |

For monomials with gcd(a,q) = 1, the classical root count gives Q_k <= sigma(q,a) N^{1/k} + R, with R <=
2k^{omega(q)}.
- The Zenodo preprint credits the squares case to Uchiyama, Proc. Japan Acad. 52 (1976) 431-433.
- The same preprint (Lemma 2.1, (2.6)) and Kravatskiy (Section 6, m << 2^{omega(q)}(1 + sqrt(N/q))) use this form.
- It is the monomial special case of the K-S row.

### 3.5 New in this run: Theorem A (hand proof; squares complete, general k sketched)

**Theorem A.** For each k >= 1 there is C_k such that for every integer polynomial P of degree k, every a, every
q >= 1 and every N >= 1:
    count(P; N, q, a) <= C_k (N^{1/k} + omega(q)).
Only "branching" primes count (defined below). For squares, Q_2(N;q,a) <= 32 (sqrt(N) + omega(q)) for q >= 2.

**Lemma S (quadratic short intervals; elementary).** Let F >= 1 be odd, gcd(b,F) = 1, and I an interval of length
<= sqrt(F). Then #{x in I : x^2 = b mod F} <= max(2 omega(F), 2).

Proof, by induction on F:
- F = 1: I contains at most 2 integers.
- Otherwise let p^alpha || F be the largest prime power, so p^alpha >= F^{1/omega(F)}. By Hensel, the roots mod
  p^alpha are +-r, so each class mod p lifts uniquely mod p^alpha.
- Case 1: the solutions in I meet both classes mod p. Let X be the larger class, with s >= W/2 elements.
  - All elements of X agree mod p^alpha, so p^{alpha s(s-1)/2} divides Delta(X) = prod_{i<j} (x_j - x_i).
  - Column operations on the Vandermonde matrix replace x^{2m+r} by x^r (x^2 - b)^m. They show that
    (F/p^alpha)^{floor((s-1)^2/4)} divides Delta(X).
  - Since 0 < Delta(X) <= F^{s(s-1)/4}, we get p^{alpha s(s-1)/2} (F/p^alpha)^{(s^2-2s)/4} <= F^{s(s-1)/4}.
    This simplifies to (p^alpha)^s <= F, so s <= omega(F) and W <= 2 omega(F).
- Case 2: all solutions lie in one class mod p. Then they lie in one class r_alpha mod p^alpha.
  - Write x = r_alpha + p^alpha z, with z in an interval of length <= sqrt(F)/p^alpha <= sqrt(F/p^alpha).
  - Then (z + c)^2 = b p^{-2alpha} mod F/p^alpha for some integer c.
  - Induction applies, since omega(F/p^alpha) = omega(F) - 1.

**Squares.** Assume gcd(a,q) = 1, which (R3) allows. The roots x >= 0 lie in an interval of length
<= sqrt((N-1)q). Let w be the number of odd primes dividing q.
- If w <= 1: x^2 = a mod q has at most 8 roots mod q, so Q_2 <= 8(sqrt(N) + 1).
- If w >= 2: let E = 2^{v_2(q)} p_1^{e_1} p_2^{e_2}, where p_1 > p_2 are the two largest odd primes dividing q.
  Let F = q/E, which is odd with omega(F) = w - 2.
  - There are at most 16 roots c mod E. For each, write x = c + E u. Then u ranges over an interval of length
    sqrt(N/E) sqrt(F), and x^2 = a mod F becomes (u + c')^2 = a E^{-2} mod F.
  - Covering by ceil(sqrt(N/E)) windows and applying Lemma S gives <= 2w (sqrt(N/E) + 1) per class.
  - The j-th odd prime is >= 2j + 1, so p_2 >= 2w - 1 and p_1 >= 2w + 1, hence E >= 4w^2 - 1 >= 3w^2.
  - Therefore Q_2 <= 16 * 2w (sqrt(N)/(sqrt(3) w) + 1) <= 19 sqrt(N) + 32 w.
- In all cases Q_2(N;q,a) <= 32 (sqrt(N) + omega(q)) for q >= 2.
- **Corollary.**
  - Q_2(N;q,a) <= 64 sqrt(N) whenever omega(q) <= sqrt(N), i.e. Rudin's conjecture for such q.
  - The weak form, N^{1/2+eps}, holds whenever omega(q) <= N^{1/2+eps}.
  - In general Q_2(N;q,a) << sqrt(N) + min(omega(q), N^{3/5+o(1)}).

**General k: ingredients.** By (R2), work with f_1 and q', where the content is prime to q'. Write
S_p = {x in Z_p : v_p(f_1(x)) >= e_p}, mu for Haar measure on Z_p, and m_p for the number of maximal balls in S_p.
- (L) Letendre's Theorem 2.7 / Corollary 2.8, with Case 2 repaired as in Section 3.3.
- (B) m_p <= k (K-S Lemma 1). Call p branching if m_p >= 2.
- (P) p-adic Polya, proved here by induction down the Hensel tree. The recursion is
  M(f,T) <= sum_i min(p^{-1}, p^{-T/m_i}), where the m_i are the multiplicities of the roots of f mod p.
  - (i) mu(S_p) <= k p^{-e_p/k} for every p.
  - (ii) mu(S_p) <= p^{-e_p/k} if p >= k^{k/(k-1)}. The key inequality is
    max(p^{-1/n} + p^{-(n-1)/n}, n p^{-(n-1)/n}) <= 1, which holds once n p^{-(n-1)/n} <= 1.
  - (iii) If p is branching and p >= p_1(k), then mu(S_p) <= 2 p^{-(e_p+1)/k}.
  - Sharpness of (iii) up to the constant: f = x^{k-1}(x - p^j) with e = kj + k - 1 has
    mu(S) ~ p^{-(j+1)} = p^{-(e+1)/k}. So a branching prime saves only p^{-1/k} in general. For e_p = 1 it saves
    m_p p^{-(1-1/k)}.

**Splitting lemma (the new step).** Let E || q' be a unitary divisor and F = q'/E. Split t by its ball-class modulo
E; the classes are the CRT products of the maximal balls, so each has the form c + M_c Z with M_c | E. In each class
f_1(c + M_c u) = 0 mod F is a degree-k congruence in u, with content prime to F because M_c is a unit mod F.
Applying (L) to the u-intervals and using sum_c 1/M_c = prod_{p|E} mu(S_p) gives
    count <= 2(k-1)^2 max(omega(F),1) [ 4 N^{1/k} prod_{p|E} p^{e_p/k} mu(S_p) + k prod_{p|E} m_p ].

**Choice of E.** Put into E every non-branching prime power, together with the k+1 largest branching prime powers.
- The factor prod m_p is then <= k^{k+1}.
- The factor prod p^{e_p/k} mu(S_p) is <= k^{pi(p_0)} prod_{top k+1} 2 p^{-1/k}, by (P)(i)-(iii).
- If b, the number of branching primes, is >= b_0(k), each of the top k+1 branching primes is >= b - k. Hence the
  first term is <= C_k N^{1/k} b (b-k)^{-(k+1)/k} <= C_k N^{1/k}, and the second is <= C_k b.
- If b < b_0(k), take E = q' (so F = 1); this gives count <= C_k N^{1/k} + C_k.
- So count <= C_k (N^{1/k} + omega_branch(q')) <= C_k (N^{1/k} + omega(q)).
- For kth powers with gcd(a,q) = 1, a prime p is branching only if x^k = a mod p^{e_p} has at least 2 roots. For
  cubes this means p = 1 mod 3, or p = 3.

**What the method cannot do.** The "+1 per window" term costs R_E omega(F), which no choice of E removes. Beating
omega(q) needs a better short-interval root bound than (L) (Section 3.8).

### 3.6 The rest of the 2018-2026 literature, with exact statements

- **Croot-Mao-Yip, arXiv:2603.14654 (Mar 2026).**
  - Prop. 6.5 (BD made explicit): #{1 <= j <= N : a + jq in P_k(Z)} <= (4 tau(q))^{k-1} N^{1/k}.
  - Lemma 6.6: the gcd reduction (R3).
  - Lemma 6.7 (abc, k >= 4, gcd(a,q) = 1, Q_k >= 3): q <= K N^{60}.
  - Theorem 2.5 (abc, k >= 4): Q_k(N) <= N^{1/k} exp(C k log N / log log N).
  - Verbatim: "It is widely believed that Q_k(N) ≪ N^{1/k+o(1)} for each fixed k ≥ 2, however this conjecture is
    widely open."
- **Novakovic, arXiv:2607.15895 (17 Jul 2026): the "2026 variant note".** Title: "A comment on the number of k-th
  powers inside arithmetic progressions".
  - Abstract, verbatim: "We make the easy observation that the same arguments are still valid if the step does not
    grow too rapidly in relation to the length of the progression. Furthermore, we give sharp bounds for the number
    of k-th powers among the first N terms for N large enough. Both results should be known. Nevertheless, we add to
    the literature."
  - Thm 1.2: if d(q) <~ N^{1/(k(k+1))} log(N)^{O(1)}, then count <~ N^{2/k}.
  - Thm 1.3 quotes Hajdu-Papp (RACSAM 116 (2022) 169): Q <= (1+eps) N^{1/k} for k > k_0(eps) and N > N_0(eps,k,a,q).
    This is not uniform in q.
  - Thm 1.4: if q <~ N^r, then count <~ N^{1/k+eps} for N > N_0.
  - It does not use K-S or Letendre. Its companion arXiv:2606.14340 is unrelated (abc, almost perfect powers).
- **Kravatskiy, arXiv:2611.37753 (27 Nov 2026; AI-assisted, per its disclosure; the eps = 1/4 argument is
  formalized in Lean 4).**
  - Under abc, Q_2(N) << sqrt(N), via circles, Pluecker relations and a weighted-cut argument bounding q
    polynomially.
  - Section 6 uses m << 2^{omega(q)} (1 + sqrt(N/q)).
  - Related-work paragraph, verbatim: "Bourgain and Demeter [3] obtained the square-root bound when the common
    difference has a bounded number of divisors. For polynomially bounded differences, Novaković [8, Theorem 1.4]
    obtained the exponent 1/2 + η for every fixed η > 0."
  - The O(sqrt N) bound for polynomially bounded q is classical (BGP's remark; Cilleruelo-Granville). The paragraph
    therefore shows that the 2026 literature lost track of the older results.
- **Zenodo preprint 10.5281/zenodo.24711079, "Arithmetic progressions with the most kth powers" (1 Dec 2026;
  AI-assisted, per its disclosure; unrefereed).**
  - Thm 1.1: strong and super-strong Rudin, for q with at most (1-eta) log_2 N odd prime factors and N >= N_0(eta).
  - Thm 1.2: exact maxima of Q_k on A_{k,eta}(N) = {q : prod_{p|q} gcd(k,p-1) <= N^{1-eta}}.
  - Thm 1.3: Q_k = rho_k |J_k| + O(N^{1/k-beta}) uniformly on A_{k,eta}(N).
  - Thm 1.4: under abc and k >= 4, the exact maxima hold for all q.
  - Verbatim: "For the monomial x^k the root-kernel count removes the divisor-function loss."
  - Verbatim: "Their loss comes from the Bourgain–Demeter bound. Combining their reduction and difference bound [7,
    Lemmas 6.6 and 6.7] with the count of Lemma 2.1 already gives the order O(N^{1/k})." Here "their" refers to CMY.
  - Its open problem (3), verbatim: "Show unconditionally that Q_k(N;q,a) ≤ ρ_k(q,a)|J_k(N;q,a)| + o(N^{1/k}) also
    when κ_k(d) ≥ N^{1−o(1)}, that is, that the roots of u^k ≡ c (mod d) cannot crowd into an interval of length
    (Nd)^{1/k}."
  - It does not cite K-S or Letendre.
- **Bombieri-Granville-Pintz, Duke Math. J. 66 (1992) 369-385.** Verbatim from the author's preprint, p. 3 (page
  image at 170 dpi; typeset math transcribed); BZ cite it as [1, p. 371]:
  - "We take Z = [3√N] and deduce the bound Q(N; q, a) ≪ √N log N, unless q were divisible by at least half of the
    primes ≦ Z, in which case we would certainly have q ≧ e^{√N} for large N."
  - "It is then easy to see that Q(N; q, a) ≦ √((8/3)N) + o(√N) provided q ≪ exp(c log N log log N) for any fixed
    c < 1/(2 log 2), the maximum being attained only for the progression 24n − 23, provided N is sufficiently
    large."
  - The large-sieve inequality used there is Q(N;q,a) <= (N + Z^2) / sum_{p <= Z, (p,q)=1} (p-1)/(2p).
- **Bombieri-Zannier, Rend. Lincei Mat. Appl. 13 (2002) 69-75, p. 70 (page image), verbatim.** "Indeed, the large
  sieve proves that Q(N; q, a) ≪ √N log N uniformly in q, unless q is divisible by at least half of the primes up
  to 3√N. Therefore, the crux of the matter consists in dealing with very large values of q with many small prime
  factors." Their main theorem is Q(N) <= c_1 N^{3/5} (log N)^{c_2}.
- **Cilleruelo-Granville, CRM Proc. Lecture Notes 43 (2007) 241-262 (arXiv math/0608109).**
  - Theorem 9: for residue sets with at most d residues per prime power, many elements must spread over a length
    b^{alpha}, with an explicit alpha < 1/d that tends to 1/d.
  - Theorem 10, verbatim (math in ASCII): "If x_1 < · · · < x_k are solutions to the equation x_i^2 ≡ a (mod b),
    then x_k − x_1 > b^{1/2 − 1/(2ℓ)}, where ℓ is the largest odd integer ≤ k."
  - The Remark after Theorem 10, verbatim: "There are no more than log 4b/log 2 solutions x to the equation
    x^2 ≡ a (mod b) in any interval of length b^{1/2}."
  - It continues, verbatim: "This result, with ‘1/2’ replaced by ‘1/d’, was proved for the roots of any degree d
    polynomial mod b by Konyagin and Steger in [20]." So K-S Theorem 3 was known to this literature in 2007. No
    later paper connected it to BD.
  - Conjecture 9: O(1) roots of x^2 = a (mod b) in intervals of length b^{1/2}. Theorem 11: Conjecture 9 implies
    Rudin's conjecture.
  - Verbatim: "We strongly believe Conjecture 10 with ‘1−ǫ’ replaced by ‘1/d’, analogous to Conjecture 9."
- **Others.**
  - Gonzalez-Jimenez and Xarles, arXiv:1301.5122 (LMS J. Comput. Math. 17 (2014) 58-76): strong Rudin for
    6 <= N <= 52 and all q; the super-strong form is formulated there.
  - Hulse, Kuan, Lowry-Duda and Walker, arXiv:2007.14324: three-term APs of squares; background only.
  - Martinez, Discrete Math. 350 (2027) 115448, as summarized in the Zenodo preprint (not read): a uniform
    divisors-in-residue-classes bound would give Q_2 <<_eps N^{1/2+eps}.

### 3.7 Structure of {t mod p^e : P(t) = a} (known results)

- **K-S 1994, Lemma 1.** The solution set is a union of at most n disjoint p-progressions. Taking CRT products gives
  at most n^{omega(q)} arithmetic progressions modulo divisors of q, which is the source of Theorem 1.
- **Konyagin 1979, as quoted by Letendre and K-S.** For content prime to q, N(f,q) <= (n/e + O((log n)^2))
  q^{1-1/n}. This is essentially sharp.
- **Monic-split reduction.** Letendre's Step 1 cites Lemma 2.5 of his Budapest paper: for counting roots one may
  replace P by a monic product prod_j (x - a_j). I re-proved this p-adically (Section 3.3).
- **Stewart, J. Amer. Math. Soc. 4 (1991), Theorem 2 and Corollary 3 (my reading; no quotation).**
  - Hypotheses: content prime to p, nonzero discriminant D, l = ord_p D.
  - The solutions mod p^k are given by t <= r congruences x = b_i (mod p^{k-u_i}), with
    p^{u_1} + ... + p^{u_t} <= 2p^{[l/2]} + r - 2. Hence there are at most 2p^{[l/2]} + r - 2 solutions, and
    Stewart shows this is best possible.
  - Corollary 3 is the CRT version, with t <= r^{omega(m)}.
  - The result builds on Bombieri-Schmidt 1987 (Lemma 7), and sharpens the bounds of Nagell and Ore (1921), Sandor
    (1952) and Huxley (1981). The text layer of my copy garbles their exact exponents.
- **Schmidt-Stewart, "Congruences, trees and p-adic integers", Trans. Amer. Math. Soc. (1997).** Which solution
  trees occur.
- **This run (Section 3.5):**
  - maximal-ball decomposition with m_p <= k;
  - p-adic Polya, mu(S_p) <= p^{-e_p/k} for p >= k^{k/(k-1)};
  - the branching saving 2p^{-(e_p+1)/k} and its sharpness;
  - the monic-split reduction.

### 3.8 The hard regime (task 2)

- **"d(q) >= N^c" is not the hard regime.**
  - Prime powers have d(q) = e + 1, which can be arbitrarily large, yet count <= C_k N^{1/k} (K-S with omega = 1).
  - More generally, Theorem A gives O_k(N^{1/k}) whenever omega(q) <= N^{1/k}, so for every d(q) up to
    2^{N^{1/k}}.
- **k = 2.**
  - By Theorem A, Rudin's conjecture is equivalent to its restriction to q with omega(q) > sqrt(N). Such q satisfy
    q > exp(c sqrt(N) log N) and d(q) > 2^{sqrt N}.
  - BGP and BZ had already located the difficulty at "very large values of q with many small prime factors"
    (q > e^{sqrt N}), up to a log factor. Theorem A turns their "<< sqrt(N) log N" into the conjectured O(sqrt N)
    outside {omega(q) > sqrt N}.
- **Best bounds inside the hard regime.**
  - k = 2: Q_2 << min(omega(q), N^{3/5+o(1)}). In addition Q_2 << sqrt(N) log N if q misses half of the primes up
    to 3 sqrt(N) (BGP).
  - Even k: Q_k <= Q_2.
  - Odd k: I found no unconditional power saving. My deduction, not checked in the literature:
    - Darmon-Merel: x^k + z^k = 2y^k with y != 0 has only trivial solutions (k >= 3).
    - So the indices of kth powers, minus the at most one index where the term is 0, contain no 3-term AP.
    - Hence Q_k(N) <= r_3(N) + 1 <= N exp(-c (log N)^{1/9}) for large N, by the Kelley-Meka and Bloom-Sisask
      bounds.
    BGP only expected their method to give N^{3/5+o(1)} for k = 3 (as reported by CMY).
  - General P of degree k >= 3: C_k (N^{1/k} + omega(q)) and the trivial kN.
- **What would close it.** Suppose every degree-k congruence with content prime to F has O_k(1) roots in every
  interval of length F^{1/k}. That is K-S's closing question, and CG's Conjectures 9-10 in the "1/d" form. Then the
  splitting lemma with E = 1 gives count <<_k N^{1/k} for all q. For k = 2 this is CG's Theorem 11.
- **Barrier (heuristic).** Letendre-type Vandermonde arguments, restricted to solutions in j fixed classes modulo j
  prime powers, give bounds of the shape W <~ n^j (n-1)^2 omega/j. These are best at j = 1. Nothing is gained when
  the solutions spread over the classes in proportion to root multiplicities. Beating omega(q) needs a new idea.

### 3.9 Timeline of exact results

| Date | Result | Source |
|---|---|---|
| 1960 | Rudin's conjecture Q_2(N) = O(sqrt N) | Rudin, J. Math. Mech. 9 |
| 1976 | CRT root count for squares: expected number + O(number of roots mod q) | Uchiyama, Proc. Japan Acad. 52 (as credited by the Zenodo preprint) |
| 1979 | N(f,q) <= (n/e + O((log n)^2)) q^{1-1/n} | Konyagin, Mat. Sb. 109 |
| 1991 | short-interval root bound (3) | Shparlinski (quoted by K-S) |
| 1991 | structure of solutions mod p^k, sharp count | Stewart, JAMS 4 |
| 1992 | Q_2 << N^{2/3+o(1)}; large sieve sqrt(N) log N unless q has many small primes; sharp constant for q << exp(c log N log log N) | BGP, Duke 66 |
| 1994 | discrepancy < n^{nu(q)}; << log q roots in q^{1/n}-windows | Konyagin-Steger |
| 2002 | Q_2 << N^{3/5} (log N)^c | Bombieri-Zannier |
| 2007 | <= log 4b/log 2 roots of x^2 = a mod b in b^{1/2}-windows; Conj. 9 implies Rudin | Cilleruelo-Granville |
| 2013 | strong Rudin for 6 <= N <= 52 | Gonzalez-Jimenez-Xarles |
| Oct 2018 | <= 2(n-1)^2 omega(q) roots in q^{1/n}-windows | Letendre, arXiv:1810.11436 |
| Nov-Dec 2018 | count <~ d(q)^{k-1} N^{1/k}; the question | BD, arXiv:1811.11919 |
| Mar 2026 | explicit BD; abc gives N^{1/k+o(1)} for k >= 4 | Croot-Mao-Yip |
| Jul 2026 | N^{1/k+eps} for q <= N^r | Novakovic |
| Nov 2026 | abc gives Q_2 << sqrt N | Kravatskiy (AI-assisted, per its disclosure) |
| Dec 2026 | exact maxima on A_{k,eta}(N); abc gives all q for k >= 4 | Zenodo preprint (AI-assisted, per its disclosure) |
| Dec 2026 | count <= C_k (N^{1/k} + omega(q)); Q_2 <= 32(sqrt N + omega(q)) | this run (hand proof) |

### 3.10 Numerical sanity check (NUMERICAL, evidence only)

Script: /agent/work/kthap/code/test_letendre.py (pure Python, about 514 s). It tests Letendre's window bound.
- Degree 2: all monic x^2 + bx + c mod q, for every q < 400, windows of length sqrt(q), bound 2 omega(q). The maximum
  ratio was 1.0, attained only at primes (2 roots in a window).
- Degree 3: 300 random q in [30, 6000) with omega(q) >= 3, and 400 random monic cubics each, windows of length
  q^{1/3}. The maximum count was 3, against a bound of 8 omega(q) >= 24.
- No violations. As CG's Conjectures 9-10 predict, the observed maxima are O(1), far below the omega(q) bound.

Script: /agent/work/kthap/code/test_padic.py (about 40 s). It tests the p-adic lemmas (B) and (P)(ii)-(iii) of
Section 3.5 by brute force modulo p^e.
- Coverage: random integer polynomials, half of them with clustered roots; k = 2..5; p in {5, 7, 11, 13} with
  p >= p_1(k); e <= 5. That is 4920 (polynomial, e) cases, 2760 of them branching.
- Results:
  - m_p <= k always;
  - max mu(S) p^{e/k} = 1.000 (attained, e.g. x^2 with e even);
  - max mu(S)/(2p^{-(e+1)/k}) = 1.000 for k = 2 (attained by two simple roots, e = 1), and <= 0.79 for k = 3..5.
- No violations.

## 4. Reliability and novelty assessment

- **Literature claims.**
  - K-S: I read the original Russian from page images, and the translations are mine. The Theorem 1 and p. 79
    statements are unambiguous, and Zbl 0830.11003 and MR1296013 exist.
  - Letendre is unrefereed. Case 1 is correct; Case 2 has a gap with the repair in Section 3.3. The quadratic case
    is independently covered by Lemma S.
- **Novelty of the three candidate statements:**
  - (a) count <~_k N^{1/k} + C_k^{omega(q)} (the coordinator's residue-counting bound): NOT NEW. It is K-S 1994
    (Theorem 1 with Konyagin's (2); displayed on p. 79). For monomials with gcd(a,q) = 1 it is the classical CRT
    root count, used in 2026 by the Zenodo preprint and by Kravatskiy.
  - (b) count <~_{k,eps} d(q)^eps N^{1/k}: NOT NEW. It follows from Letendre 2018 (omega(q) N^{1/k}, and
    omega(q) <= log_2 d(q)). K-S Theorem 3 (N^{1/k} log q) does not give it, because log q is not bounded by
    d(q)^eps.
  - (c) count <~_k N^{1/k} + omega(q), and Rudin's O(sqrt N) for omega(q) <= sqrt N: APPARENTLY NEW, i.e. not found
    in the searches of Section 2.
    - It is a short step beyond Letendre (the CRT splitting lemma). For k = 2 it is a log-factor step beyond BGP's
      large-sieve remark.
    - A referee could call it folklore. The documented 2026 literature argues against that: three papers quote BD
      or 2^{omega(q)} as the state of the art.
- **What would upgrade confidence:**
  - a MathSciNet search of K-S citers and of "Rudin" + "prime factors";
  - a second hand-check of (P)(iii) and of the splitting lemma for prime powers.

## 5. What a new result would look like now; top 3 ideas for about 40 h

The literal question is answered, by K-S and Letendre plus Theorem A. A new result must either package Theorem A or
attack the remaining Rudin-hard core.

1. **Write up Theorem A (high feasibility, about 10-15 h; novelty moderate).**
   - Planned title: "Polynomial values in arithmetic progressions and the number of prime factors of the
     difference".
   - Contents:
     - K-S and Letendre attribution, answering BD's question as stated;
     - Lemma S and the squares bound Q_2 <= 32(sqrt N + omega(q)) (constants to optimize);
     - Letendre's Theorem 2.7 with the Case 2 repair;
     - the p-adic lemmas and the splitting lemma;
     - corollaries: Rudin for omega(q) <= sqrt N, weak Rudin for omega(q) <= N^{1/2+eps}, BD's (1) without log
       loss for omega(q) <= N^{1/k}, and the branching-prime refinement (for cubes only p = 1 mod 3 counts).
   - Comparison with BGP's large sieve and with the Dec 2026 preprint's A_{k,eta}(N).
   - Risks:
     - prior art in sources I could not search;
     - the result is a short corollary, so it suits a short note.
   - Do a final MathSciNet check before claiming novelty.
2. **Beat omega(q) in the short-interval root count (the real bottleneck; medium-low feasibility, high value).**
   - Every improvement W(q) of Letendre's 2(k-1)^2 omega(q) for windows of length q^{1/k} immediately gives count
     <= C_k (N^{1/k} + W(q)). That extends Rudin's range for k = 2.
   - Targets:
     - (a) quadratics: W = O(omega/log omega), or W = O(1) when q has no prime factor below q^{c/omega}, using
       several large prime powers jointly in the Vandermonde count;
     - (b) a matching lower-bound construction for cubics by lattice (LLL/Coppersmith-dual) search, which would show
       that Letendre's order is real for degree >= 3 and that new ideas are needed.
   - The 3.10 numerics suggest O(1) is the truth (CG Conjecture 10 in the 1/d form).
3. **Sharp-constant asymptotics for general polynomials (medium feasibility, novelty moderate to low).**
   - Goal: extend the Dec 2026 preprint's monomial results to all integer P of degree k:
     count = sigma(P;q) |J| + O(N^{1/k-beta}) uniformly for q with prod_p m_p <= N^{1-eta}, via root-kernel
     projection plus the balls structure.
   - Use the p^{-1/k} branching example (Section 3.5) to show which q the method must exclude.
   - It is adjacent to Bourgain rather than Bourgain's own question, and depends on an unrefereed preprint.

Recommendation: do idea 1 only if the project wants a quick, citable partial result on a Bourgain question.
Otherwise prefer a target with a genuinely open, non-Rudin-hard core.

## 6. Owner adjacency

None found. Rudin's problem comes from Lambda(p)-sets (Rudin 1960, "Trigonometric series with gaps"), which is
harmonic analysis, and BD is listed in math.NT and math.CA. I did not search the owner's publication list for this
topic.
